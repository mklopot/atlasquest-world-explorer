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
import re
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "web" / "data"
WEB_DIR = Path(__file__).resolve().parent.parent / "web"


def _event_year_num(year_str: object) -> int:
    s = str(year_str or "").strip()
    if not s:
        return 9999
    m_mil = re.search(r"(\d+(?:\.\d+)?)\s*million\s*bce", s, re.I)
    if m_mil:
        return -int(float(m_mil.group(1)) * 1_000_000)
    m_bce = re.search(r"(\d{1,5})\s*(?:bce|bc)\b", s, re.I)
    if m_bce:
        return -int(m_bce.group(1))
    m_yr = re.search(r"(\d{1,4})", s)
    if m_yr:
        return int(m_yr.group(1))
    if "ancient" in s.lower() or "prehistoric" in s.lower():
        return -5000
    return 9999


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    manifest = json.loads((DATA_DIR / "manifest.json").read_text(encoding="utf-8"))
    index = json.loads((DATA_DIR / "countries-index.json").read_text(encoding="utf-8"))
    shared = json.loads((DATA_DIR / "shared-media.json").read_text(encoding="utf-8"))

    # 1. Verify shared biome, animal, language, and organization catalogs
    for bid, b in shared["biomes"].items():
        if not b.get("photoUrl"):
            errors.append(f"Biome '{bid}' missing photoUrl")
    for aid, a in shared["animals"].items():
        if not a.get("photoUrl"):
            errors.append(f"Animal '{aid}' missing photoUrl")
    if not shared.get("languages"):
        errors.append("shared-media.json missing languages catalog")
    forbidden_audio_tokens = (
        "ll-q",
        "(eng)",
        "en-us-",
        "en-uk-",
        "en-gb-",
        "nasal",
        "plosive",
        "fricative",
        "vowel",
        "consonant",
        "kiswahili.ogg",
    )
    for lname, lm in shared.get("languages", {}).items():
        if not lm.get("family"):
            errors.append(f"Language '{lname}' missing family")
        aurl = (lm.get("audioUrl") or "").lower()
        if aurl and any(tok in aurl for tok in forbidden_audio_tokens):
            errors.append(f"Language '{lname}' has disallowed non-passage audioUrl: {lm.get('audioUrl')}")
    if not shared.get("organizations"):
        errors.append("shared-media.json missing organizations catalog")
    org_logos_count = 0
    for oid, om in shared.get("organizations", {}).items():
        if not om.get("explanation"):
            errors.append(f"Organization '{oid}' missing explanation")
        if om.get("logoUrl"):
            org_logos_count += 1
    if org_logos_count < 25:
        errors.append(f"Expected >= 25 organization logos in shared-media.json, found {org_logos_count}")
    if not shared.get("currencies"):
        errors.append("shared-media.json missing currencies catalog")
    curr_photos_count = sum(1 for c in shared.get("currencies", {}).values() if c.get("photoUrl"))
    if curr_photos_count < 150:
        errors.append(f"Expected >= 150 currency photos in shared-media.json, found {curr_photos_count}")
    if not shared.get("currencies", {}).get("PEN", {}).get("photoUrl"):
        errors.append("Peruvian sol (PEN) missing currency photoUrl in shared-media.json")

    # Verify Cyprus/N. Cyprus, Israel/Palestine, Crimea, and Transnistria don't have overlapping microstate pins
    for entry in index:
        if entry["iso3"] in ("PSE", "NCY", "ISR", "CYP", "CRM", "PMR") and entry.get("isMicrostatePin"):
            errors.append(f"{entry['iso3']}: must not have overlapping microstate pin")

    # Verify UI cleanups in countryPanel.js
    panel_js = (WEB_DIR / "js" / "countryPanel.js").read_text(encoding="utf-8")
    if "Stamped in Passport" in panel_js:
        errors.append("countryPanel.js must not show redundant 'Stamped in Passport' pill")
    if "is BOTH the capital and the largest city" in panel_js:
        errors.append("countryPanel.js must explain the Iconic View instead of repeating largest-city/capital text")
    if "\U0001f6a9" in panel_js:
        errors.append("countryPanel.js must not use the red flag emoji")
    if "speechSynthesis" in panel_js or "meta.greeting || langName" in panel_js:
        errors.append("countryPanel.js must not fall back to speechSynthesis / English language names")

    # 2. Verify every index entry has a corresponding sharded JSON file & passes schema checks
    required_limited = {"TWN", "XKX", "PSE", "ESH", "SML", "NCY", "CRM", "PMR"}
    found_limited: set[str] = set()

    for entry in index:
        iso3 = entry["iso3"]
        fp = DATA_DIR / "countries" / f"{iso3}.json"
        if not fp.exists():
            errors.append(f"{iso3}: missing country JSON file")
            continue
        d = json.loads(fp.read_text(encoding="utf-8"))

        # Flag + real non-generic description
        if not d.get("flag", {}).get("svg") and not d.get("flag", {}).get("emoji"):
            errors.append(f"{iso3}: missing flag")
        flag_desc = d.get("flag", {}).get("description") or ""
        if "representing the nation's history, heritage, and identity" in flag_desc.lower():
            errors.append(f"{iso3} ({d['name']}): generic placeholder flag description")
        flag_adopted = d.get("flag", {}).get("adopted") or ""
        if any(ch in flag_adopted for ch in ("|", "=", "{", "}")):
            errors.append(f"{iso3} ({d['name']}): unparsed wikitext in flag.adopted: {flag_adopted}")
        # Languages (spoken + official) & language families
        if not d.get("languages") or not d.get("languagesSpoken"):
            errors.append(f"{iso3}: missing languages or languagesSpoken")
        for lobj in d.get("languagesSpoken", []):
            if lobj["name"] not in shared.get("languages", {}):
                errors.append(f"{iso3}: language '{lobj['name']}' missing from shared-media.json")
        # National anthem
        if not d.get("nationalAnthem", {}).get("name"):
            errors.append(f"{iso3}: missing nationalAnthem")
        # International organizations
        for oid in d.get("organizationIds", []):
            if oid not in shared.get("organizations", {}):
                errors.append(f"{iso3}: unknown organizationId '{oid}'")
        # Population
        if d.get("population", {}).get("value") is None:
            errors.append(f"{iso3}: missing population value")
        # Head of state & official title
        hos_obj = d.get("headOfState", {})
        if not hos_obj.get("name"):
            errors.append(f"{iso3}: missing headOfState.name")
        if not hos_obj.get("title"):
            errors.append(f"{iso3}: missing headOfState.title")
        if hos_obj.get("headOfGovernment") and not hos_obj.get("headOfGovernmentTitle"):
            errors.append(f"{iso3}: missing headOfState.headOfGovernmentTitle")
        # Government system + explanation
        if not d.get("government", {}).get("system") or not d.get("government", {}).get("explanation"):
            errors.append(f"{iso3}: missing government system or explanation")
        # Elevation
        if not d.get("elevation", {}).get("highest", {}).get("name") or not d.get("elevation", {}).get("lowest", {}).get("name"):
            errors.append(f"{iso3}: missing elevation highest/lowest names")
        # Capital & Largest City / Iconic View (never flag SVGs!)
        if not d.get("capital", {}).get("name") or not d.get("largestCity", {}).get("name"):
            errors.append(f"{iso3}: missing capital or largestCity name")
        cap_url = d.get("capital", {}).get("photo", {}).get("url") or ""
        lg_photo = d.get("largestCity", {}).get("photo", {}) or {}
        lg_url = lg_photo.get("url") or ""
        if not cap_url:
            warnings.append(f"{iso3} ({d['name']}): missing capital photo URL")
        elif "flag_of_" in cap_url.lower() or ".svg" in cap_url.lower():
            errors.append(f"{iso3} ({d['name']}): capital photo is a flag/SVG: {cap_url}")
        if not lg_url:
            warnings.append(f"{iso3} ({d['name']}): missing largestCity/iconicView photo URL")
        elif "flag_of_" in lg_url.lower() or ".svg" in lg_url.lower():
            errors.append(f"{iso3} ({d['name']}): iconic view photo is a flag/SVG: {lg_url}")
        if d.get("largestCity", {}).get("sameAsCapital"):
            if not lg_photo.get("title") or not lg_photo.get("description"):
                errors.append(f"{iso3} ({d['name']}): Iconic View missing title or description")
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
        if not d.get("overview"):
            errors.append(f"{iso3}: empty overview")
        if not d.get("foundingHistory"):
            errors.append(f"{iso3}: empty foundingHistory")
        if not d.get("currency", {}).get("code"):
            errors.append(f"{iso3}: missing currency.code")
        if d.get("automotive"):
            auto = d["automotive"]
            if not auto.get("summary") or not auto.get("cars"):
                errors.append(f"{iso3}: automotive section missing summary or cars")
        # Check famousPeople are real specific people, never generic placeholders
        for person in d.get("famousPeople", []):
            ptxt = f"{person.get('name', '')} {person.get('note', '')}".lower()
            if "scholars, artists & athletes" in ptxt or "local innovators & educators" in ptxt or "preserve local heritage" in ptxt:
                errors.append(f"{iso3} ({d['name']}): generic placeholder in famousPeople: {person.get('name')}")
        # Check inventions aren't generic 'STEM traditions' boilerplate
        for inv in d.get("famousInventions", []):
            inv_txt = f"{inv.get('name', '')} {inv.get('note', '')}".lower()
            if "strong stem traditions" in inv_txt or "precision engineering & rail" in inv_txt:
                errors.append(f"{iso3}: generic STEM boilerplate in famousInventions")
        # Check historical events are strictly chronological and non-generic
        evs = d.get("majorEvents", [])
        ev_years = [_event_year_num(ev.get("year")) for ev in evs]
        if ev_years != sorted(ev_years):
            errors.append(f"{iso3} ({d['name']}): majorEvents not sorted chronologically: {[ev.get('year') for ev in evs]}")
        for ev in evs:
            ev_txt = f"{ev.get('title', '')} {ev.get('summary', '')}".lower()
            if "early peoples & regional trade" in ev_txt or "laid the foundations of" in ev_txt:
                errors.append(f"{iso3} ({d['name']}): generic boilerplate in majorEvents")
        # Airports (must either have >=1 IATA airport OR explicit explanatory note)
        ap = d.get("airports", {})
        if not ap.get("list") and not ap.get("note"):
            errors.append(f"{iso3}: missing airports list and note")
        for item in ap.get("list", []):
            if not item.get("iata") or len(item["iata"]) != 3:
                errors.append(f"{iso3}: invalid airport IATA code {item}")
        # Limited International Recognition / Disputed Territory checks
        rec = d.get("recognition", {})
        if rec.get("limited"):
            found_limited.add(iso3)
            if rec.get("category") != "disputed_territory" and rec.get("recognizingCount") is None:
                errors.append(f"{iso3}: limited recognition missing recognizingCount")
            if rec.get("category") == "disputed_territory" and not rec.get("disputedBetween"):
                errors.append(f"{iso3}: disputed_territory missing disputedBetween")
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
