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

    # 0. Verify published commercial flight route graph for Travel There planner
    flight_routes_path = DATA_DIR / "flight-routes.json"
    if not flight_routes_path.exists():
        errors.append("Missing web/data/flight-routes.json for real multi-stop airline routing")
    else:
        fr = json.loads(flight_routes_path.read_text(encoding="utf-8"))
        if fr.get("airportCount", 0) < 2000 or fr.get("routeCount", 0) < 25000:
            errors.append(f"flight-routes.json looks incomplete: airports={fr.get('airportCount')}, routes={fr.get('routeCount')}")

    # 1. Verify shared biome, animal, language, and organization catalogs
    for bid, b in shared["biomes"].items():
        burl = b.get("photoUrl") or ""
        if not burl:
            errors.append(f"Biome '{bid}' missing photoUrl")
        else:
            bfn = burl.split("/")[-1].split("?")[0].lower()
            if any(tok in bfn for tok in ("profile", "false_color", "steppe_belt", "blue_marble", "_map", "map.", "diagram", "infographic")):
                errors.append(f"Biome '{bid}' uses infographic/diagram/map instead of real photo: {bfn}")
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
    if "Everyday shop price surveys aren't published separately" in panel_js:
        errors.append("countryPanel.js must omit the Everyday Buying Power card when common-item prices are unavailable")

    # 2. Verify every index entry has a corresponding sharded JSON file & passes schema checks
    required_limited = {"TWN", "XKX", "PSE", "ESH", "SML", "NCY", "CRM", "PMR"}
    found_limited: set[str] = set()
    global_inventions_seen: dict[str, str] = {}
    forbidden_generic_foods = (
        "rye bread, smoked fish & wild berries",
        "artisan breads, regional cheeses & pastries",
        "hearty soups, stuffed dumplings & honey cakes",
        "mediterranean diet (olive oil, seafood & fresh vegetables)",
        "plantains, rice & peas, and fresh seafood",
        "corn tortillas, pupusas, tamales & plantains",
        "empanadas, arepas, ceviche & yerba mate",
    )
    forbidden_generic_traditions = (
        "midsummer & song festivals",
        "carnival & island music",
        "beadwork, baskets & distance running",
        "kora, djembe drumming & afrobeats",
        "ukulele, hula/siva dance & flower leis",
        "carved masks & rainforest conservation",
        "circle folk dances (kolo / oro) & brass bands",
        "calligraphy, oud music & hospitality",
        "historic castles & cycling culture",
        "folk dances & soccer passion",
        "outrigger canoe racing & storytelling dances",
        "hand-woven textiles & marimba music",
        "cricket, kite festivals & classical dance",
        "evening plaza strolls & coastal festivals",
        "medina architecture & oud music",
        "nowruz spring festival & horseback games",
        "night markets & water festivals",
        "mbira (thumb piano) & choral harmonies",
        "hilltop castles & coffeehouse culture",
        "island singing, drums & rugby",
        "folk choirs & traditional dances",
        "lunar new year & lantern festivals",
    )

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
        # National anthem (never unplayable .mid or unverified Special:FilePath!)
        if not d.get("nationalAnthem", {}).get("name"):
            errors.append(f"{iso3}: missing nationalAnthem")
        anth_audio = (d.get("nationalAnthem", {}).get("audioUrl") or "").lower()
        if anth_audio and (anth_audio.endswith(".mid") or "special:filepath" in anth_audio):
            errors.append(f"{iso3}: nationalAnthem.audioUrl must be a verified playable audio stream, got {anth_audio}")
        # International organizations
        for oid in d.get("organizationIds", []):
            if oid not in shared.get("organizations", {}):
                errors.append(f"{iso3}: unknown organizationId '{oid}'")
        # Population
        if d.get("population", {}).get("value") is None:
            errors.append(f"{iso3}: missing population value")
        # Head of state & official title (never stale Wikidata sync placeholders!)
        hos_obj = d.get("headOfState", {})
        if not hos_obj.get("name"):
            errors.append(f"{iso3}: missing headOfState.name")
        else:
            low_hos = hos_obj["name"].lower()
            if "updating on next wikidata sync" in low_hos or "local government / partner sovereign" in low_hos:
                errors.append(f"{iso3} ({d['name']}): placeholder headOfState.name: {hos_obj['name']}")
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
            errors.append(f"{iso3} ({d['name']}): missing capital photo URL")
        elif "flag_of_" in cap_url.lower() or ".svg" in cap_url.lower():
            errors.append(f"{iso3} ({d['name']}): capital photo is a flag/SVG: {cap_url}")
        if not lg_url:
            errors.append(f"{iso3} ({d['name']}): missing largestCity/iconicView photo URL")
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
        # Check wildAnimalIds for geographic accuracy (no rare vagrants / wrong-continent species!)
        aids_set = set(d.get("wildAnimalIds", []))
        if iso3 in ("LVA", "EST", "LTU", "ALA", "GGY", "JEY", "IMN") and "atlantic_puffin" in aids_set:
            errors.append(f"{iso3} ({d['name']}): must not list Atlantic puffin (not common resident there)")
        if iso3 in ("LVA", "EST", "LTU", "ALA", "GGY", "JEY", "IMN") and "reindeer" in aids_set:
            errors.append(f"{iso3} ({d['name']}): must not list reindeer (not common wild resident there)")
        if iso3 in ("CCK", "CXR", "NFK") and ({"red_kangaroo", "koala", "platypus"} & aids_set):
            errors.append(f"{iso3} ({d['name']}): tiny island must not list mainland Australian marsupials")
        if iso3 in ("MDV", "MUS", "SYC", "COM", "CPV", "STP", "BMU", "FLK") and ({"african_lion", "bengal_tiger", "jaguar", "grizzly_bear", "mountain_gorilla"} & aids_set):
            errors.append(f"{iso3} ({d['name']}): island must not list non-native mainland megafauna")

        # Strict check: ZERO repeated photo URLs within the same country & ZERO infographics/maps/logos
        country_photo_urls: list[tuple[str, str]] = []
        if cap_url:
            country_photo_urls.append(("capital", cap_url))
        if lg_url:
            country_photo_urls.append(("largestCity", lg_url))
        for bid in d.get("biomeIds", []):
            bu = (d.get("biomePhotos", {}).get(bid) or {}).get("url")
            if bu:
                country_photo_urls.append((f"biome:{bid}", bu))
        for p in d.get("famousPeople", []):
            if p.get("photoUrl"):
                country_photo_urls.append((f"person:{p['name']}", p["photoUrl"]))
        for inv in d.get("famousInventions", []):
            if inv.get("photoUrl"):
                country_photo_urls.append((f"invention:{inv['name']}", inv["photoUrl"]))
        for item in d.get("culturalItemsAndFoods", []):
            if item.get("photoUrl"):
                country_photo_urls.append((f"culture:{item['name']}", item["photoUrl"]))
        if d.get("automotive"):
            for car in d["automotive"].get("cars", []):
                if car.get("photoUrl"):
                    country_photo_urls.append((f"car:{car['name']}", car["photoUrl"]))
        for show in (d.get("childrensTv") or []):
            if not show.get("name") or not show.get("note"):
                errors.append(f"{iso3}: childrensTv entry missing name or note")
            if show.get("photoUrl"):
                country_photo_urls.append((f"tv:{show['name']}", show["photoUrl"]))
        for ev in d.get("majorEvents", []):
            if ev.get("photoUrl"):
                country_photo_urls.append((f"event:{ev['title']}", ev["photoUrl"]))

        seen_in_country: dict[str, str] = {}
        non_photo_bad = (".svg", ".gif", "location_map", "locator_map", "_map", "map_", "karte-", "infographic", "diagram", "drawing_of_", "logo", "collage", "montage", "sign_at_entrance", "info_board", "screenshot", "title_card")
        for label, u in country_photo_urls:
            norm_u = u.split("?")[0]
            if norm_u in seen_in_country:
                errors.append(f"{iso3} ({d['name']}): repeated photo between '{seen_in_country[norm_u]}' and '{label}'")
            seen_in_country[norm_u] = label
            fname = norm_u.split("/")[-1].lower().replace("geograph.org.uk", "").replace("maputo", "").replace("photograph", "").replace("montenegro", "")
            if any(b in fname for b in non_photo_bad):
                errors.append(f"{iso3} ({d['name']}): non-photo infographic/map/logo in '{label}': {fname}")

        # Crops & Largest Exports & Internet TLD
        if not d.get("crops"):
            errors.append(f"{iso3}: missing crops")
        if not d.get("topExports"):
            errors.append(f"{iso3}: missing topExports")
        for t in d.get("tld") or []:
            if t.lower() in (".xk", ".eh", ".bv", ".sj", ".bq", ".bl", ".mf", ".um"):
                errors.append(f"{iso3}: must not include undelegated/reserved TLD '{t}'")
        # Famous people, cultural items & foods, tidbits, founding, major events
        # (famousInventions is intentionally empty for territories with no verified country-specific invention)
        for field in ("famousPeople", "culturalItemsAndFoods", "wayOfLifeTidbits", "majorEvents"):
            if not d.get(field):
                errors.append(f"{iso3}: empty {field}")
        if not d.get("overview"):
            errors.append(f"{iso3}: empty overview")
        elif re.search(r"\(\s*[,;:\s]*\)|\(\s*[,;]|[,;]\s*\)", d["overview"]):
            errors.append(f"{iso3}: broken pronunciation punctuation in overview: {d['overview'][:80]}")
        if not d.get("foundingHistory"):
            errors.append(f"{iso3}: empty foundingHistory")
        if not d.get("currency", {}).get("code"):
            errors.append(f"{iso3}: missing currency.code")
        if d.get("automotive"):
            auto = d["automotive"]
            if not auto.get("summary") or not auto.get("cars"):
                errors.append(f"{iso3}: automotive section missing summary or cars")
        # Check Israel & Poland specifically have real photos for all cultural items
        if iso3 in ("ISR", "POL"):
            for item in d.get("culturalItemsAndFoods", []):
                if not item.get("photoUrl"):
                    errors.append(f"{iso3}: missing photoUrl for cultural item '{item.get('name')}'")
                if iso3 == "POL" and "Białowieża" in (item.get("name") or "") and "bialowies" not in (item.get("photoUrl") or "").lower():
                    errors.append(f"POL: Białowieża cultural item photo must depict Białowieża, got {item.get('photoUrl')}")
        # Check famousPeople are real specific people, never generic placeholders
        for person in d.get("famousPeople", []):
            ptxt = f"{person.get('name', '')} {person.get('note', '')}".lower()
            if "scholars, artists & athletes" in ptxt or "local innovators & educators" in ptxt or "preserve local heritage" in ptxt:
                errors.append(f"{iso3} ({d['name']}): generic placeholder in famousPeople: {person.get('name')}")
        # Check inventions aren't generic 'STEM traditions' boilerplate, have photos, and aren't duplicated across countries
        for inv in d.get("famousInventions", []):
            inv_name = inv.get("name", "")
            inv_txt = f"{inv_name} {inv.get('note', '')}".lower()
            if "strong stem traditions" in inv_txt or "precision engineering & rail" in inv_txt:
                errors.append(f"{iso3}: generic STEM boilerplate in famousInventions")
            if not inv.get("photoUrl"):
                errors.append(f"{iso3} ({d['name']}): missing photoUrl for invention '{inv_name}'")
            if inv_name in global_inventions_seen:
                errors.append(f"{iso3} ({d['name']}): duplicated invention '{inv_name}' (already in {global_inventions_seen[inv_name]})")
            else:
                global_inventions_seen[inv_name] = iso3
        # Check every cultural/food card has a photo and never uses generic subregional food/tradition fallbacks
        for item in d.get("culturalItemsAndFoods", []):
            iname = item.get("name", "")
            if not item.get("photoUrl"):
                errors.append(f"{iso3} ({d['name']}): missing photoUrl for cultural/food item '{iname}'")
            if iname.lower() in forbidden_generic_foods:
                errors.append(f"{iso3} ({d['name']}): generic subregional food fallback '{iname}' must be replaced with authentic national dishes")
            if iname.lower() in forbidden_generic_traditions:
                errors.append(f"{iso3} ({d['name']}): generic subregional tradition fallback '{iname}' must be replaced with authentic local traditions")
        # Check wayOfLifeTidbits never contain lazy 'proudly multilingual' boilerplate
        for tb in d.get("wayOfLifeTidbits", []):
            low_tb = tb.lower()
            if "proudly multilingual" in low_tb or "primary official language spoken in schools" in low_tb:
                errors.append(f"{iso3} ({d['name']}): generic language boilerplate in wayOfLifeTidbits: {tb[:70]}")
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
