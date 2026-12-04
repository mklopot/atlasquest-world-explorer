"""AWS Lambda entrypoint for AtlasQuest scheduled data refresh.

Triggered automatically by Amazon EventBridge Scheduler (e.g., weekly on Sundays
at 06:00 UTC). Runs on Python 3.12 arm64 Graviton2 within the AWS Free Tier.

Cost optimizations built in:
1. Downloads existing /data/countries/*.json from S3 only to preserve last-known-good
   values if an upstream API transiently throttles.
2. Computes SHA-256 hashes of every generated JSON file and uploads ONLY files whose
   contents actually changed (minimizes S3 PUT requests).
3. Issues at most ONE CloudFront wildcard invalidation (/data/*) per scheduled run
   (counts as 1 path out of AWS's 1,000 free invalidation paths/month!).
"""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
import time
from pathlib import Path
from typing import Any

import boto3
from botocore.exceptions import ClientError

from refresh_data import run_refresh

s3 = boto3.client("s3")
cloudfront = boto3.client("cloudfront")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def download_existing_s3_hashes_and_data(bucket: str, prefix: str, local_dir: Path) -> dict[str, str]:
    """Download existing S3 data files to local_dir and return {s3_key: sha256_hex}."""
    hashes: dict[str, str] = {}
    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=bucket, Prefix=prefix):
        for obj in page.get("Contents", []):
            key = obj["Key"]
            if not key.endswith(".json"):
                continue
            rel = key[len(prefix) :].lstrip("/")
            if not rel:
                continue
            dest = local_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            try:
                resp = s3.get_object(Bucket=bucket, Key=key)
                body = resp["Body"].read()
                dest.write_bytes(body)
                hashes[key] = sha256_bytes(body)
            except ClientError:
                continue
    return hashes


def upload_changed_files(bucket: str, prefix: str, local_dir: Path, existing_hashes: dict[str, str]) -> dict[str, int]:
    """Upload ONLY files whose content SHA-256 changed, with cost-smart Cache-Control headers."""
    uploaded = 0
    skipped = 0
    prefix_clean = prefix.rstrip("/") + "/"

    for fp in sorted(local_dir.rglob("*.json")):
        rel = fp.relative_to(local_dir).as_posix()
        s3_key = f"{prefix_clean}{rel}"
        body = fp.read_bytes()
        digest = sha256_bytes(body)

        if existing_hashes.get(s3_key) == digest:
            skipped += 1
            continue

        # Browser revalidates manifest immediately; CloudFront caches data shards at edge until invalidated
        if rel == "manifest.json":
            cache_control = "public, max-age=0, must-revalidate, s-maxage=3600"
        elif rel in ("countries-index.json", "shared-media.json"):
            cache_control = "public, max-age=300, s-maxage=86400"
        else:
            cache_control = "public, max-age=300, s-maxage=604800"

        s3.put_object(
            Bucket=bucket,
            Key=s3_key,
            Body=body,
            ContentType="application/json; charset=utf-8",
            CacheControl=cache_control,
            Metadata={"sha256": digest},
        )
        uploaded += 1

    return {"uploaded": uploaded, "skippedUnchanged": skipped}


def invalidate_cloudfront(distribution_id: str) -> str | None:
    """Issue a single wildcard invalidation for /data/* (counts as 1 free path!)."""
    if not distribution_id:
        return None
    caller_ref = f"atlasquest-refresh-{int(time.time())}"
    resp = cloudfront.create_invalidation(
        DistributionId=distribution_id,
        InvalidationBatch={
            "Paths": {"Quantity": 1, "Items": ["/data/*"]},
            "CallerReference": caller_ref,
        },
    )
    return resp["Invalidation"]["Id"]


def handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    bucket = os.environ["DATA_BUCKET_NAME"]
    distribution_id = os.environ.get("CLOUDFRONT_DISTRIBUTION_ID", "")
    data_prefix = os.environ.get("DATA_PREFIX", "data/")
    schedule_label = os.environ.get("REFRESH_SCHEDULE_LABEL", "Weekly (Sundays 06:00 UTC via AWS EventBridge)")
    refresh_days = int(os.environ.get("REFRESH_INTERVAL_DAYS", "7"))

    with tempfile.TemporaryDirectory(prefix="atlasquest_") as tmp:
        work_dir = Path(tmp) / "data"
        work_dir.mkdir(parents=True, exist_ok=True)

        print(f"Downloading prior data state from s3://{bucket}/{data_prefix}...")
        existing_hashes = download_existing_s3_hashes_and_data(bucket, data_prefix, work_dir)
        print(f"Loaded {len(existing_hashes)} existing JSON keys from S3.")

        manifest = run_refresh(
            output_dir=work_dir,
            schedule_label=schedule_label,
            next_refresh_days=refresh_days,
        )

        sync_stats = upload_changed_files(bucket, data_prefix, work_dir, existing_hashes)
        print(f"S3 diff sync complete: {sync_stats}")

        invalidation_id = None
        if sync_stats["uploaded"] > 0 and distribution_id:
            invalidation_id = invalidate_cloudfront(distribution_id)
            print(f"Created CloudFront invalidation: {invalidation_id}")

    result = {
        "statusCode": 200,
        "refreshedAt": manifest["lastRefreshedAt"],
        "countryCount": manifest["countryCount"],
        "s3Sync": sync_stats,
        "cloudFrontInvalidationId": invalidation_id,
    }
    print(json.dumps(result))
    return result
