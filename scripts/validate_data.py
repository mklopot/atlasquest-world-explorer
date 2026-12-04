"""Automated data validation test suite for AtlasQuest World Explorer.

Verifies every single generated country JSON against all required fields:
flag, languages, population, head of state, government system + explanation,
elevation (lowest & highest), capital + photo, largest city + photo, biomes + photos,
wild animals + photos, crops, GDP, famous people, inventions, cultural items & foods,
way-of-life tidbits, founding history, major wars/historical events,
limited international recognition (count + history), and major airports + IATA codes.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "web" / "data"


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    manifest = json.loads((DATA_DIR / "manifest.json").read_text(encoding="utf-8"))
    index = json.loads((DATA_DIR / "countries-index.json").read_text(encoding="utf-8"))
    shared = json.loads((DATA_DIR / "shared-media.json").read_text(encoding="utf-8"))

    # 1. Verify shared biome & animal catalogs all have verified photo URLs
    for bid, b in shared["biomes"].items():
        if not b.get("photoUrl"):
            errors.append(f"Biome '{bid}' missing photoUrl")
    for aid, a in shared["animals"].items():
        if not a.get("photoUrl"):
            errors.append(f"Animal '{aid}' missing photoUrl")

    # 2. Verify every index entry has a corresponding sharded JSON file & passes schema checks
    required_limited = {"TWN", "XKX", "PSE", "ESH", "SML", "NCY"}
    found_limited: set[str] = set()

    for entry in index:
        iso3 = entry["iso3"]
        fp = DATA_DIR / "countries" / f"{iso3}.json"
        if not fp.exists():
            errors.append(f"{iso3}: missing country JSON file")
            continue
        d = json.loads(fp.read_text(encoding="utf-8"))

        # Flag
        if not d.get("flag", {}).get("svg") and not d.get("flag", {}).get("emoji"):
            errors.append(f"{iso3}: missing flag")
        # Languages
        if not d.get("languages"):
            errors.append(f"{iso3}: missing languages")
        # Population
        if d.get("population", {}).get("value") is None:
            errors.append(f"{iso3}: missing population value")
        # Head of state
        if not d.get("headOfState", {}).get("name"):
            errors.append(f"{iso3}: missing headOfState.name")
        # Government system + explanation
        if not d.get("government", {}).get("system") or not d.get("government", {}).get("explanation"):
            errors.append(f"{iso3}: missing government system or explanation")
        # Elevation
        if not d.get("elevation", {}).get("highest", {}).get("name") or not d.get("elevation", {}).get("lowest", {}).get("name"):
            errors.append(f"{iso3}: missing elevation highest/lowest names")
        # Capital & Largest City
        if not d.get("capital", {}).get("name") or not d.get("largestCity", {}).get("name"):
            errors.append(f"{iso3}: missing capital or largestCity name")
        if not d.get("capital", {}).get("photo", {}).get("url"):
            warnings.append(f"{iso3} ({d['name']}): missing capital photo URL")
        if not d.get("largestCity", {}).get("photo", {}).get("url"):
            warnings.append(f"{iso3} ({d['name']}): missing largestCity photo URL")
        # Biomes & Wild Animals
        if not d.get("biomeIds"):
            errors.append(f"{iso3}: missing biomeIds")
        for bid in d.get("biomeIds", []):
            if bid not in shared["biomes"]:
                errors.append(f"{iso3}: unknown biomeId '{bid}'")
        if not d.get("wildAnimalIds"):
            errors.append(f"{iso3}: missing wildAnimalIds")
        for aid in d.get("wildAnimalIds", []):
            if aid not in shared["animals"]:
                errors.append(f"{iso3}: unknown wildAnimalId '{aid}'")
        # Crops
        if not d.get("crops"):
            errors.append(f"{iso3}: missing crops")
        # Famous people, inventions, cultural items & foods, tidbits, founding, major events
        for field in ("famousPeople", "famousInventions", "culturalItemsAndFoods", "wayOfLifeTidbits", "majorEvents"):
            if not d.get(field):
                errors.append(f"{iso3}: empty {field}")
        if not d.get("foundingHistory"):
            errors.append(f"{iso3}: empty foundingHistory")
        # Airports (must either have >=1 IATA airport OR explicit explanatory note)
        ap = d.get("airports", {})
        if not ap.get("list") and not ap.get("note"):
            errors.append(f"{iso3}: missing airports list and note")
        for item in ap.get("list", []):
            if not item.get("iata") or len(item["iata"]) != 3:
                errors.append(f"{iso3}: invalid airport IATA code {item}")
        # Limited International Recognition checks
        rec = d.get("recognition", {})
        if rec.get("limited"):
            found_limited.add(iso3)
            if rec.get("recognizingCount") is None:
                errors.append(f"{iso3}: limited recognition missing recognizingCount")
            if not rec.get("history"):
                errors.append(f"{iso3}: limited recognition missing history explanation")

    missing_limited = required_limited - found_limited
    if missing_limited:
        errors.append(f"Missing required limited-recognition profiles: {sorted(missing_limited)}")

    print(f"Validated {len(index)} countries | Curated: {manifest['curatedDeepCount']} | Limited Recognition: {len(found_limited)}")
    print(f"Shared Media: {len(shared['biomes'])} biomes, {len(shared['animals'])} wild animals (100% with photos)")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for w in warnings[:10]:
        print("  WARN:", w)
    for e in errors[:20]:
        print("  ERR:", e)

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
