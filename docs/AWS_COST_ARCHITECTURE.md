# AWS Cost-Optimized Architecture — AtlasQuest World Explorer

AtlasQuest is designed from the ground up to serve tens of thousands of middle-school students for **$0.00 / month** within the AWS Always Free Tier (and **under \$1.00 / month** even at heavy district-wide traffic).

## Architecture Overview

```mermaid
flowchart LR
    subgraph AWS["AWS Account (Zero Always-On Servers)"]
        EB["EventBridge Scheduler\nWeekly cron(0 6 ? * SUN *)"]
        LAM["AWS Lambda\nPython 3.12 · arm64 · 512 MB\nZero pip dependencies"]
        S3[("Private Amazon S3\n~2.6 MB Total\nStatic App + /data/countries/*.json")]
        CF["Amazon CloudFront CDN\nOAC · Brotli/Gzip · PriceClass_100"]
    end

    subgraph Sources["Free Open Authoritative APIs"]
        WB["World Bank API\nPopulation & GDP"]
        WD["Wikidata SPARQL\nHeads of State, Gov, Elevation"]
        OA["OurAirports CSV\n8,800+ IATA Airport Codes"]
        WP["Wikipedia / Wikimedia\nVerified Photos & Summaries"]
    end

    Student["Middle School Browser\n(Chromebook / Tablet / Desktop)"]

    EB -->|"1x/week trigger"| LAM
    Sources -->|"Batched polite fetches\n(~25s total)"| LAM
    LAM -->|"SHA-256 diffed S3 PUTs\n(only changed JSONs)"| S3
    LAM -->|"1 wildcard invalidation\n(/data/*)"| CF
    S3 -->|"Private OAC"| CF
    CF -->|"HTTPS + Brotli Edge Cache"| Student
    WP -.->|"Direct lazy-loaded photos\n(0 AWS egress!)" .-> Student
```

## Why This Architecture Costs Almost Nothing

1. **Zero Always-On Compute or Databases**
   - No EC2, no ECS/Fargate, no RDS, no DynamoDB, no NAT Gateway, no API Gateway.
   - All 252 country fact sheets are pre-computed into tiny sharded static JSON files (`~1.4 MB` total raw, `~250 KB` compressed).
2. **Sharded On-Demand JSON Delivery**
   - Opening the map loads only `countries-index.json` (~25 KB gzipped) + `world-50m.topojson` (~180 KB gzipped) + `shared-media.json` (~15 KB gzipped).
   - Clicking a country fetches just that one country's `countries/{ISO3}.json` (~2 KB gzipped), cached both in the browser and at CloudFront edge locations!
3. **Zero S3/CloudFront Egress for High-Res Photographs**
   - All 685+ verified capital, city, biome, and wild animal photographs are validated by the scheduled Lambda and served directly from Wikimedia Commons CDN (`thumb.wikimedia.org`) with `loading="lazy"` and `referrerpolicy="no-referrer"`.
   - Crisp vector country flags load from FlagCDN SVGs (~1 KB each).
4. **Smart Scheduled Refresh Diffing**
   - `pipeline/lambda_handler.py` compares SHA-256 hashes against existing S3 objects and uploads **only files whose data actually changed**.
   - Runs on **Graviton2 (`arm64`)** Python 3.12 with **zero external pip packages** (< 300 KB zip, fast cold start, ~30–45s runtime once per week).
   - Uses a single wildcard CloudFront invalidation (`/data/*`) per run = **4 invalidation paths/month** out of AWS's **1,000 free paths/month**.
   - CloudWatch Logs retention is capped at **14 days** so logs never accumulate silent storage costs.
   - **Graceful Degradation**: If an upstream API transiently throttles (e.g., Wikidata 429), the Lambda preserves the previous known-good S3 values rather than overwriting them with blanks.

## Estimated Monthly AWS Bill

| AWS Service | Expected Usage (50,000 student sessions / month) | AWS Always Free Tier | Estimated Monthly Cost |
|---|---|---|---|
| **Amazon S3 Storage** | ~3 MB total (static app + 252 JSON shards) | — (\$0.023 / GB) | **\$0.0001** |
| **Amazon S3 Requests** | ~1,000 GETs (CloudFront cache misses) + ~400 PUTs/mo | — | **\$0.002** |
| **Amazon CloudFront** | ~500,000 requests, ~25 GB data transfer out | **10M requests + 1 TB / mo FREE** | **\$0.00** |
| **CloudFront Invalidations** | 4 paths / month (`/data/*` weekly) | **1,000 paths / mo FREE** | **\$0.00** |
| **AWS Lambda (arm64, 512 MB)** | 4 runs / mo × 45s = 90 GB-seconds | **1M reqs + 400,000 GB-s / mo FREE** | **\$0.00** |
| **EventBridge Scheduler** | 4 scheduled invocations / month | **14M invocations / mo FREE** | **\$0.00** |
| **CloudWatch Logs (14d)** | < 1 MB / month | **5 GB ingestion FREE** | **\$0.00** |
| **Optional: Route 53 Domain** | Only if attaching a custom domain | — | \$0.50 (optional) |
| **TOTAL (Default CloudFront HTTPS URL)** | | | **~\$0.00 – \$0.01 / month** |

## Customizing the Refresh Schedule

Pass `RefreshScheduleExpression` when deploying `infra/template.yaml`:

- **Weekly (default — recommended for keeping Heads of State & airports fresh)**: `cron(0 6 ? * SUN *)`
- **Bi-weekly**: `rate(14 days)`
- **Monthly (1st of every month)**: `cron(0 6 1 * ? *)`

You can also force an immediate refresh at any time from the AWS CLI:

```powershell
aws lambda invoke --function-name atlasquest-world-explorer-data-refresh out.json
```

## GitHub Actions CI/CD with Keyless AWS OIDC

Instead of storing long-lived AWS Access Keys in GitHub Secrets, [`.github/workflows/deploy.yml`](../.github/workflows/deploy.yml) assumes a short-lived IAM role via **GitHub OIDC (`sts:AssumeRoleWithWebIdentity`)** scoped strictly to `mklopot/atlasquest-world-explorer` (`main` branch & `production` environment):

1. Deploy `infra/github-oidc-bootstrap.yaml` once in your AWS account (`CreateOidcProvider=false` if your account already registers `token.actions.githubusercontent.com`).
2. Store the output `GitHubDeployRoleArn` in GitHub Actions Secrets/Variables as `AWS_DEPLOY_ROLE_ARN`.
3. Every push to `main` runs full CI validation (Python checks, 252-country JSON schema validation, SAM template validation, JS module check, and headless Chromium smoke test) before deploying infrastructure via AWS SAM, syncing frontend assets to S3 (while preserving fresher Lambda-refreshed `/data/*.json` after initial seeding), and issuing a single CloudFront wildcard invalidation.

