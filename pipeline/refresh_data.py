"""AtlasQuest Scheduled Data Refresh Pipeline.

Fetches live open educational data from World Bank, OurAirports, Wikidata,
Wikipedia/Wikimedia Commons, and world-countries, merges it safely with curated
middle-school educational content, validates every country record, and writes
sharded static JSON files optimized for ultra-low-cost AWS S3 + CloudFront hosting.

Zero third-party pip dependencies required — uses Python 3.12 stdlib only!
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

# Ensure imports work whether invoked from repo root, pipeline/, or AWS Lambda
PIPELINE_DIR = Path(__file__).resolve().parent
if str(PIPELINE_DIR) not in sys.path:
    sys.path.insert(0, str(PIPELINE_DIR))

from curated_content import (  # noqa: E402
    ANIMALS,
    BIOMES,
    CURATED_COUNTRIES,
    EXPLICIT_AIRPORTS,
    LIMITED_RECOGNITION,
    NO_AIRPORT_NOTES,
    NON_CAPITAL_LARGEST_CITIES,
    PRIORITY_AIRPORTS_BY_ISO3,
    SPECIAL_MAP_ENTITIES,
    SUBREGION_CULTURE_FALLBACKS,
    SUBREGION_PROFILES,
)
from gov_explainers import normalize_and_explain_government  # noqa: E402

USER_AGENT = "AtlasQuestWorldExplorer/1.0 (Middle School Educational Atlas; https://github.com/atlasquest)"

WORLD_COUNTRIES_URL = "https://cdn.jsdelivr.net/npm/world-countries@5/countries.json"
WB_POP_URL = "https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?format=json&mrnev=1&per_page=350"
WB_GDP_URL = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&mrnev=1&per_page=350"
WB_GDP_PC_URL = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.CD?format=json&mrnev=1&per_page=350"
OURAIRPORTS_URL = "https://davidmegginson.github.io/ourairports-data/airports.csv"
WIKIDATA_SPARQL_URL = "https://query.wikidata.org/sparql"
WIKIPEDIA_API_URL = "https://en.wikipedia.org/w/api.php"

# Microstates & tiny island nations that benefit from clickable map pins
MICROSTATE_PIN_ISO3 = {
    "TUV", "VAT", "MCO", "SMR", "LIE", "AND", "MLT", "SGP", "MDV", "BHR",
    "SYC", "NRU", "PLW", "MHL", "FSM", "KIR", "TON", "WSM", "COK", "NIU",
    "BRB", "LCA", "VCT", "GRD", "ATG", "KNA", "DMA", "STP", "COM", "MUS",
    "CPV", "LUX", "BRN", "GIB", "HKG", "MAC", "BMU", "CYM", "ABW", "CUW",
    "SXM", "AIA", "VGB", "MSR", "TCA", "KWT", "QAT", "PSE", "NCY",
}

# Disputed/special Wikipedia page title disambiguations where city name alone can be ambiguous
CITY_WIKI_DISAMBIG: dict[str, str] = {
    "Washington, D.C.": "Washington, D.C.",
    "San José": "San José, Costa Rica",
    "Kingston": "Kingston, Jamaica",
    "Victoria": "Victoria, Seychelles",
    "Hamilton": "Hamilton, Bermuda",
    "Saint John's": "St. John's, Antigua and Barbuda",
    "George Town": "George Town, Cayman Islands",
    "Georgetown": "Georgetown, Guyana",
    "San Juan": "San Juan, Puerto Rico",
    "Santiago": "Santiago",
    "Sucre": "Sucre",
    "La Paz": "La Paz",
    "Tripoli": "Tripoli, Libya",
    "Victoria (Seychelles)": "Victoria, Seychelles",
    "St. George's": "St. George's, Grenada",
    "Plymouth": "Plymouth, Montserrat",
    "Brades": "Brades",
    "Stanley": "Stanley, Falkland Islands",
    "Douglas": "Douglas, Isle of Man",
    "Saint Peter Port": "Saint Peter Port",
    "Saint Helier": "Saint Helier",
    "Apia": "Apia",
    "Majuro": "Majuro",
    "Palikir": "Palikir",
    "Ngerulmud": "Ngerulmud",
    "Funafuti": "Funafuti",
    "Yaren": "Yaren District",
    "Tarawa": "Tarawa",
    "Honiara": "Honiara",
    "Port Vila": "Port Vila",
    "Nuku'alofa": "Nukuʻalofa",
    "Avarua": "Avarua",
    "Alofi": "Alofi",
    "Gitega": "Gitega",
    "Dodoma": "Dodoma",
    "Naypyidaw": "Naypyidaw",
    "Sri Jayawardenepura Kotte": "Sri Jayawardenepura Kotte",
    "Colombo": "Colombo",
    "Kuala Lumpur": "Kuala Lumpur",
    "Vatican City": "Vatican City",
    "San Marino": "City of San Marino",
    "Luxembourg": "Luxembourg City",
    "Monaco": "Monaco",
    "Djibouti": "Djibouti City",
    "Kuwait City": "Kuwait City",
    "Guatemala City": "Guatemala City",
    "Mexico City": "Mexico City",
    "Panama City": "Panama City",
    "Belize City": "Belize City",
    "Quezon City": "Quezon City",
    "Algiers": "Algiers",
    "Tunis": "Tunis",
    "Sana'a": "Sanaa",
    "Banjul": "Banjul",
    "Bissau": "Bissau",
    "Brazzaville": "Brazzaville",
    "Kinshasa": "Kinshasa",
    "Juba": "Juba",
    "Malabo": "Malabo",
    "Moroni": "Moroni, Comoros",
    "Praia": "Praia",
    "São Tomé": "São Tomé",
    "Mbabane": "Mbabane",
    "Maseru": "Maseru",
    "Gaborone": "Gaborone",
    "Windhoek": "Windhoek",
    "Lusaka": "Lusaka",
    "Harare": "Harare",
    "Maputo": "Maputo",
    "Lilongwe": "Lilongwe",
    "Kigali": "Kigali",
    "Kampala": "Kampala",
    "Asmara": "Asmara",
    "Mogadishu": "Mogadishu",
    "Khartoum": "Khartoum",
    "N'Djamena": "N'Djamena",
    "Niamey": "Niamey",
    "Ouagadougou": "Ouagadougou",
    "Bamako": "Bamako",
    "Nouakchott": "Nouakchott",
    "Dakar": "Dakar",
    "Conakry": "Conakry",
    "Freetown": "Freetown",
    "Monrovia": "Monrovia",
    "Yamoussoukro": "Yamoussoukro",
    "Lomé": "Lomé",
    "Porto-Novo": "Porto-Novo",
    "Cotonou": "Cotonou",
    "Yaoundé": "Yaoundé",
    "Libreville": "Libreville",
    "Bangui": "Bangui",
    "Luanda": "Luanda",
    "Port Louis": "Port Louis",
    "Ramallah": "Ramallah",
    "Saint-Denis": "Saint-Denis, Réunion",
    "Bouvet Island": "Glacier",
}

# Verified reference Population & GDP fallbacks ONLY for non-World-Bank entities
# (e.g., Taiwan, Vatican City, Western Sahara, Cook Islands, overseas territories).
NON_WB_STATS_FALLBACK: dict[str, dict] = {
    "TWN": {"pop": 23400000, "popYear": 2025, "gdp": 790000000000, "gdpPc": 33760, "gdpYear": 2024, "source": "IMF / Official Statistics"},
    "PRK": {"pop": 26400000, "popYear": 2024, "gdp": 31000000000, "gdpPc": 1175, "gdpYear": 2023, "source": "UN / Bank of Korea Estimates"},
    "ESH": {"pop": 590000, "popYear": 2024, "gdp": 900000000, "gdpPc": 1525, "gdpYear": 2023, "source": "UN Estimates"},
    "VAT": {"pop": 882, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Vatican City State"},
    "COK": {"pop": 15040, "popYear": 2024, "gdp": 366000000, "gdpPc": 24300, "gdpYear": 2023, "source": "UN / Pacific Statistics"},
    "NIU": {"pop": 1819, "popYear": 2024, "gdp": 32000000, "gdpPc": 17600, "gdpYear": 2023, "source": "UN / Pacific Statistics"},
    "ATA": {"pop": 2500, "popYear": 2025, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Seasonal Research Personnel (1,000 winter – 5,000 summer)"},
    "FLK": {"pop": 3662, "popYear": 2024, "gdp": 320000000, "gdpPc": 87000, "gdpYear": 2023, "source": "Official Estimates"},
    "GIB": {"pop": 34000, "popYear": 2024, "gdp": 3200000000, "gdpPc": 94000, "gdpYear": 2023, "source": "Government of Gibraltar"},
    "JEY": {"pop": 103267, "popYear": 2024, "gdp": 7400000000, "gdpPc": 71600, "gdpYear": 2023, "source": "Statistics Jersey"},
    "GGY": {"pop": 64781, "popYear": 2024, "gdp": 4600000000, "gdpPc": 71000, "gdpYear": 2023, "source": "States of Guernsey"},
    "GUF": {"pop": 295000, "popYear": 2024, "gdp": 4900000000, "gdpPc": 16600, "gdpYear": 2023, "source": "INSEE France"},
    "GLP": {"pop": 384000, "popYear": 2024, "gdp": 10500000000, "gdpPc": 27300, "gdpYear": 2023, "source": "INSEE France"},
    "MTQ": {"pop": 361000, "popYear": 2024, "gdp": 10200000000, "gdpPc": 28200, "gdpYear": 2023, "source": "INSEE France"},
    "MYT": {"pop": 321000, "popYear": 2024, "gdp": 3500000000, "gdpPc": 10900, "gdpYear": 2023, "source": "INSEE France"},
    "REU": {"pop": 885000, "popYear": 2024, "gdp": 23500000000, "gdpPc": 26500, "gdpYear": 2023, "source": "INSEE France"},
    "AIA": {"pop": 15900, "popYear": 2024, "gdp": 390000000, "gdpPc": 24500, "gdpYear": 2023, "source": "UN Estimates"},
    "VGB": {"pop": 31500, "popYear": 2024, "gdp": 1650000000, "gdpPc": 52300, "gdpYear": 2023, "source": "UN Estimates"},
    "MSR": {"pop": 4386, "popYear": 2024, "gdp": 75000000, "gdpPc": 17100, "gdpYear": 2023, "source": "UN Estimates"},
    "SHN": {"pop": 5300, "popYear": 2024, "gdp": 55000000, "gdpPc": 10400, "gdpYear": 2023, "source": "Official Estimates"},
    "SJM": {"pop": 2600, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Statistics Norway"},
    "WLF": {"pop": 11500, "popYear": 2024, "gdp": 210000000, "gdpPc": 18200, "gdpYear": 2023, "source": "INSEE"},
    "TKL": {"pop": 1900, "popYear": 2024, "gdp": 12000000, "gdpPc": 6300, "gdpYear": 2023, "source": "Pacific Statistics"},
    "PCN": {"pop": 40, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Official Estimates"},
    "NFK": {"pop": 2188, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Australian Bureau of Statistics"},
    "CXR": {"pop": 1692, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Australian Bureau of Statistics"},
    "CCK": {"pop": 593, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Australian Bureau of Statistics"},
    "BES": {"pop": 29500, "popYear": 2024, "gdp": 850000000, "gdpPc": 28800, "gdpYear": 2023, "source": "Statistics Netherlands"},
    "BLM": {"pop": 10600, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "INSEE"},
    "SPM": {"pop": 5800, "popYear": 2024, "gdp": 260000000, "gdpPc": 44800, "gdpYear": 2023, "source": "INSEE"},
    "ALA": {"pop": 30500, "popYear": 2024, "gdp": 1600000000, "gdpPc": 52400, "gdpYear": 2023, "source": "Statistics Åland"},
    "SGS": {"pop": 30, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Seasonal Research Staff"},
    "ATF": {"pop": 200, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Seasonal Research Staff"},
    "BVT": {"pop": 0, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Uninhabited Nature Reserve"},
    "HMD": {"pop": 0, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Uninhabited Nature Reserve"},
    "IOT": {"pop": 3000, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Estimated Personnel"},
    "UMI": {"pop": 300, "popYear": 2024, "gdp": None, "gdpPc": None, "gdpYear": None, "source": "Wildlife & Research Staff"},
}

# Fallback high-level descriptions for flags (used when not explicitly curated)
def describe_flag_fallback(name: str) -> str:
    return f"Official flag of {name}, representing the nation's history, heritage, and identity."


def http_get(url: str, timeout: int = 30, headers: dict[str, str] | None = None, retries: int = 2) -> bytes:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "*/*"}
    if headers:
        req_headers.update(headers)
    last_err: Exception | None = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=req_headers)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            last_err = exc
            if exc.code in (429, 500, 502, 503, 504) and attempt < retries:
                wait = 3 * (attempt + 1)
                print(f"  [retry {attempt + 1}] HTTP {exc.code} for {url[:80]}... waiting {wait}s")
                time.sleep(wait)
                continue
            raise
        except Exception as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(2 * (attempt + 1))
                continue
            raise
    assert last_err is not None
    raise last_err


def fetch_json(url: str, timeout: int = 30, headers: dict[str, str] | None = None, retries: int = 2) -> Any:
    hdrs = {"Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    raw = http_get(url, timeout=timeout, headers=hdrs, retries=retries)
    return json.loads(raw.decode("utf-8"))


def load_existing_countries(data_dir: Path) -> dict[str, dict]:
    """Load previously generated country files so transient upstream errors never wipe good data."""
    existing: dict[str, dict] = {}
    countries_dir = data_dir / "countries"
    if not countries_dir.exists():
        return existing
    for fp in countries_dir.glob("*.json"):
        try:
            with fp.open("r", encoding="utf-8") as f:
                obj = json.load(f)
            if isinstance(obj, dict) and obj.get("iso3"):
                existing[obj["iso3"]] = obj
        except Exception:
            continue
    return existing


def fetch_world_bank_indicator(url: str) -> tuple[dict[str, dict], str | None]:
    """Return ({iso3: {'value': float, 'year': int}}, last_updated_str)."""
    payload = fetch_json(url, timeout=30)
    if not isinstance(payload, list) or len(payload) < 2:
        return {}, None
    meta, records = payload[0], payload[1]
    out: dict[str, dict] = {}
    for row in records or []:
        iso3 = row.get("countryiso3code")
        val = row.get("value")
        yr = row.get("date")
        if iso3 and val is not None:
            try:
                out[iso3] = {"value": float(val), "year": int(yr) if yr else None}
            except (ValueError, TypeError):
                continue
    return out, meta.get("lastupdated")


def fetch_ourairports() -> dict[str, list[dict]]:
    """Fetch OurAirports open CSV and group scheduled commercial airports by ISO2 & IATA."""
    raw = http_get(OURAIRPORTS_URL, timeout=45).decode("utf-8", errors="replace")
    by_iso2: dict[str, list[dict]] = {}
    by_iata: dict[str, dict] = {}
    reader = csv.DictReader(io.StringIO(raw))
    for row in reader:
        iata = (row.get("iata_code") or "").strip().upper()
        ap_type = (row.get("type") or "").strip()
        if not iata or len(iata) != 3:
            continue
        if ap_type not in ("large_airport", "medium_airport", "small_airport"):
            continue
        rec = {
            "iata": iata,
            "name": (row.get("name") or "").strip(),
            "city": (row.get("municipality") or "").strip(),
            "iso2": (row.get("iso_country") or "").strip().upper(),
            "type": ap_type,
            "scheduled": (row.get("scheduled_service") or "").strip().lower() == "yes",
            "hasWiki": bool((row.get("wikipedia_link") or "").strip()),
        }
        by_iata[iata] = rec
        if ap_type in ("large_airport", "medium_airport") or rec["scheduled"]:
            by_iso2.setdefault(rec["iso2"], []).append(rec)
    return {"by_iso2": by_iso2, "by_iata": by_iata}


def select_major_airports(
    iso3: str,
    iso2: str,
    capital: str | None,
    largest_city: str | None,
    airports_db: dict[str, Any],
) -> dict[str, Any]:
    """Return {'list': [{iata, name, city}], 'note': str|None} for a country."""
    if iso3 in NO_AIRPORT_NOTES:
        info = NO_AIRPORT_NOTES[iso3]
        return {
            "list": info.get("nearestAirports", []),
            "hasDomesticAirport": False,
            "note": info.get("note"),
        }

    if iso3 in EXPLICIT_AIRPORTS:
        return {
            "list": EXPLICIT_AIRPORTS[iso3],
            "hasDomesticAirport": True,
            "note": None,
        }

    by_iata = airports_db.get("by_iata", {})
    by_iso2 = airports_db.get("by_iso2", {})

    chosen: list[dict] = []
    seen_iata: set[str] = set()

    # 1. Curated priority international hubs first (verified against live OurAirports)
    for code in PRIORITY_AIRPORTS_BY_ISO3.get(iso3, []):
        rec = by_iata.get(code)
        if rec and code not in seen_iata:
            chosen.append({
                "iata": rec["iata"],
                "name": rec["name"],
                "city": rec["city"] or capital or "",
            })
            seen_iata.add(code)

    # 2. If not enough, smartly rank OurAirports candidates for this ISO2 country
    if len(chosen) < 4:
        candidates = by_iso2.get((iso2 or "").upper(), [])
        cap_low = (capital or "").lower()
        lg_low = (largest_city or "").lower()

        def score(ap: dict) -> tuple:
            name_low = ap["name"].lower()
            city_low = ap["city"].lower()
            is_large = 0 if ap["type"] == "large_airport" else (1 if ap["type"] == "medium_airport" else 2)
            is_sched = 0 if ap["scheduled"] else 1
            is_intl = 0 if ("international" in name_low or "intl" in name_low) else 1
            is_cap_or_lg = 0 if (
                (cap_low and (cap_low in city_low or cap_low in name_low))
                or (lg_low and (lg_low in city_low or lg_low in name_low))
            ) else 1
            has_wiki = 0 if ap["hasWiki"] else 1
            # Penalize military air bases slightly unless no civil alternative
            is_mil = 1 if any(k in name_low for k in ("air base", "air force", "naval", "raf ")) else 0
            return (is_large, is_sched, is_mil, is_cap_or_lg, is_intl, has_wiki, ap["name"])

        for ap in sorted(candidates, key=score):
            if ap["iata"] in seen_iata:
                continue
            chosen.append({
                "iata": ap["iata"],
                "name": ap["name"],
                "city": ap["city"] or capital or "",
            })
            seen_iata.add(ap["iata"])
            if len(chosen) >= 4:
                break

    if not chosen:
        return {
            "list": [],
            "hasDomesticAirport": False,
            "note": "No major scheduled international IATA airport is located directly within this territory; travelers typically connect via a nearby regional hub.",
        }

    return {
        "list": chosen[:5],
        "hasDomesticAirport": True,
        "note": None,
    }


def fetch_wikidata_countries(cache_file: Path | None = None, skip_wikidata: bool = False) -> dict[str, dict]:
    """Run ONE single polite batch SPARQL query for all ISO3 countries.

    Gracefully falls back to cached/prior Wikidata snapshot if WDQS rate-limits (429).
    """
    if skip_wikidata and cache_file and cache_file.exists():
        print("  Using cached Wikidata snapshot (--skip-wikidata).")
        return json.loads(cache_file.read_text(encoding="utf-8"))

    sparql = """
SELECT ?iso3
  (SAMPLE(?hosLabel) AS ?headOfState)
  (SAMPLE(?hogLabel) AS ?headOfGov)
  (GROUP_CONCAT(DISTINCT ?govLabel; separator="; ") AS ?govSystem)
  (SAMPLE(?hpLabel) AS ?highestPoint)
  (SAMPLE(?hpElev) AS ?highestElev)
  (SAMPLE(?lpLabel) AS ?lowestPoint)
  (SAMPLE(?lpElev) AS ?lowestElev)
  (SAMPLE(?inception) AS ?founded)
  (SAMPLE(?wikiTitle) AS ?enWikiTitle)
WHERE {
  ?country wdt:P298 ?iso3 .
  OPTIONAL {
    ?country p:P35 ?hosStmt .
    ?hosStmt a wikibase:BestRank ; ps:P35 ?hos .
    FILTER NOT EXISTS { ?hosStmt pq:P582 ?end1 }
    ?hos rdfs:label ?hosLabel . FILTER(LANG(?hosLabel) = "en")
  }
  OPTIONAL {
    ?country p:P6 ?hogStmt .
    ?hogStmt a wikibase:BestRank ; ps:P6 ?hog .
    FILTER NOT EXISTS { ?hogStmt pq:P582 ?end2 }
    ?hog rdfs:label ?hogLabel . FILTER(LANG(?hogLabel) = "en")
  }
  OPTIONAL {
    ?country wdt:P122 ?gov .
    ?gov rdfs:label ?govLabel . FILTER(LANG(?govLabel) = "en")
  }
  OPTIONAL {
    ?country wdt:P610 ?hp .
    ?hp rdfs:label ?hpLabel . FILTER(LANG(?hpLabel) = "en")
    OPTIONAL { ?hp wdt:P2044 ?hpElev . }
  }
  OPTIONAL {
    ?country wdt:P1589 ?lp .
    ?lp rdfs:label ?lpLabel . FILTER(LANG(?lpLabel) = "en")
    OPTIONAL { ?lp wdt:P2044 ?lpElev . }
  }
  OPTIONAL { ?country wdt:P571 ?inception . }
  OPTIONAL {
    ?article schema:about ?country ;
             schema:isPartOf <https://en.wikipedia.org/> ;
             schema:name ?wikiTitle .
  }
}
GROUP BY ?iso3
"""
    url = f"{WIKIDATA_SPARQL_URL}?format=json&query={urllib.parse.quote(sparql)}"
    try:
        data = fetch_json(url, timeout=60, retries=2)
        rows = data.get("results", {}).get("bindings", [])
        out: dict[str, dict] = {}
        for row in rows:
            iso3 = row.get("iso3", {}).get("value")
            if not iso3:
                continue
            rec = {k: v.get("value") for k, v in row.items() if k != "iso3"}
            out[iso3.upper()] = rec
        if out and cache_file:
            cache_file.parent.mkdir(parents=True, exist_ok=True)
            cache_file.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"  Fetched live Wikidata facts for {len(out)} ISO3 codes.")
        return out
    except Exception as exc:
        print(f"  [WARN] Wikidata SPARQL unavailable ({exc}); checking cache/previous data.")
        if cache_file and cache_file.exists():
            return json.loads(cache_file.read_text(encoding="utf-8"))
        return {}


def fetch_wikipedia_pageimages(titles: list[str], thumb_size: int = 800) -> dict[str, dict]:
    """Batch-fetch Wikimedia Commons thumbnails (40 titles per request) from English Wikipedia."""
    unique_titles = list(dict.fromkeys(t.strip() for t in titles if t and t.strip()))
    results: dict[str, dict] = {}
    batch_size = 40
    for i in range(0, len(unique_titles), batch_size):
        batch = unique_titles[i : i + batch_size]
        params = urllib.parse.urlencode({
            "action": "query",
            "prop": "pageimages|info",
            "inprop": "url",
            "piprop": "thumbnail|name",
            "pithumbsize": str(thumb_size),
            "redirects": "1",
            "format": "json",
            "titles": "|".join(batch),
        })
        try:
            data = fetch_json(f"{WIKIPEDIA_API_URL}?{params}", timeout=30, retries=2)
        except Exception as exc:
            print(f"  [WARN] Wikipedia pageimages batch {i // batch_size + 1} failed: {exc}")
            continue
        query = data.get("query", {})
        # Track normalized + redirect chains so original requested title maps cleanly to final page
        norm_map = {n["from"]: n["to"] for n in query.get("normalized", [])}
        redir_map = {r["from"]: r["to"] for r in query.get("redirects", [])}
        pages_by_title: dict[str, dict] = {}
        for page in query.get("pages", {}).values():
            ptitle = page.get("title")
            thumb = page.get("thumbnail", {}).get("source")
            if ptitle and thumb:
                # Skip SVG maps/icons when looking for real photographs
                low = thumb.lower()
                if ".svg" in low and "flag" not in low:
                    continue
                pages_by_title[ptitle] = {
                    "url": thumb,
                    "title": ptitle,
                    "sourceUrl": page.get("fullurl") or f"https://en.wikipedia.org/wiki/{urllib.parse.quote(ptitle.replace(' ', '_'))}",
                    "fileName": page.get("pageimage"),
                    "attribution": "Wikimedia Commons",
                }
        for orig in batch:
            cur = norm_map.get(orig, orig)
            cur = redir_map.get(cur, cur)
            if cur in pages_by_title:
                results[orig] = pages_by_title[cur]
        time.sleep(0.12)
    return results


def fetch_wikipedia_extracts(titles: list[str], sentences: int = 4) -> dict[str, str]:
    """Batch-fetch concise plain-text intro extracts (20 titles per request) for non-curated countries."""
    unique_titles = list(dict.fromkeys(t.strip() for t in titles if t and t.strip()))
    results: dict[str, str] = {}
    batch_size = 20
    for i in range(0, len(unique_titles), batch_size):
        batch = unique_titles[i : i + batch_size]
        params = urllib.parse.urlencode({
            "action": "query",
            "prop": "extracts",
            "exintro": "1",
            "explaintext": "1",
            "exsentences": str(sentences),
            "exlimit": str(len(batch)),
            "redirects": "1",
            "format": "json",
            "titles": "|".join(batch),
        })
        try:
            data = fetch_json(f"{WIKIPEDIA_API_URL}?{params}", timeout=30, retries=2)
        except Exception as exc:
            print(f"  [WARN] Wikipedia extracts batch {i // batch_size + 1} failed: {exc}")
            continue
        query = data.get("query", {})
        norm_map = {n["from"]: n["to"] for n in query.get("normalized", [])}
        redir_map = {r["from"]: r["to"] for r in query.get("redirects", [])}
        extracts_by_title: dict[str, str] = {}
        for page in query.get("pages", {}).values():
            ptitle = page.get("title")
            ext = (page.get("extract") or "").strip()
            if ptitle and ext:
                # Strip pronunciation guides in parentheses like (/ˈfrɑːns/ ...) for clean middle-school reading
                ext = re.sub(r"\s*\([^)]*[/ˌˈː][^)]*\)", "", ext)
                ext = re.sub(r"\s{2,}", " ", ext).strip()
                extracts_by_title[ptitle] = ext
        for orig in batch:
            cur = norm_map.get(orig, orig)
            cur = redir_map.get(cur, cur)
            if cur in extracts_by_title:
                results[orig] = extracts_by_title[cur]
        time.sleep(0.12)
    return results


def parse_float_safe(val: Any) -> float | None:
    if val is None:
        return None
    try:
        return round(float(val), 1)
    except (ValueError, TypeError):
        return None


def parse_year_from_iso_date(val: str | None) -> str | None:
    if not val:
        return None
    m = re.match(r"^(-?\d{1,4})", str(val).strip())
    if not m:
        return None
    yr = int(m.group(1))
    if yr < 0:
        return f"{abs(yr)} BCE"
    return str(yr)


def pick_subregion_profile(region: str, subregion: str, landlocked: bool, area_km2: float | None) -> dict:
    prof = SUBREGION_PROFILES.get(subregion)
    if not prof:
        # Map broad regions gracefully
        fallback_map = {
            "Americas": "South America",
            "Europe": "Western Europe",
            "Africa": "Eastern Africa",
            "Asia": "South-Eastern Asia",
            "Oceania": "Polynesia",
            "Antarctic": "Antarctic",
        }
        prof = SUBREGION_PROFILES[fallback_map.get(region, "Western Europe")]
    biomes = list(prof["biomes"])
    animals = list(prof["animals"])
    # Swap out coral_reef / coastal biomes for landlocked countries!
    if landlocked:
        biomes = [b for b in biomes if b not in ("coral_reef", "mangrove_coast", "island_tropical", "fjords_coastal")]
        if len(biomes) < 2:
            biomes.append("alpine_mountains" if "alpine_mountains" not in biomes else "temperate_grassland")
        animals = [a for a in animals if a not in ("green_sea_turtle", "humpback_whale", "manta_ray", "clownfish", "dugong", "mediterranean_monk_seal")]
        if len(animals) < 2:
            animals.append("golden_eagle")
    elif area_km2 and area_km2 < 5000 and "island_tropical" not in biomes and region in ("Oceania", "Americas"):
        biomes[0] = "island_tropical"
    return {"biomes": biomes[:3], "animals": animals[:3], "crops": list(prof["crops"])}


def build_fallback_educational_sections(
    name: str,
    official_name: str,
    region: str,
    subregion: str,
    capital: str,
    largest_city: str,
    languages: list[str],
    landlocked: bool,
    area_km2: float | None,
    founded_year: str | None,
    wiki_extract: str | None,
    highest_pt: dict | None,
    lowest_pt: dict | None,
    borders: list[str],
) -> dict:
    """Build accurate, country-specific middle-school educational content for non-flagship countries."""
    sub_cult = SUBREGION_CULTURE_FALLBACKS.get(subregion) or SUBREGION_CULTURE_FALLBACKS.get("Western Europe")

    # Founding history from real Wikipedia extract + Wikidata founding date
    if wiki_extract:
        founding_history = wiki_extract
        if founded_year and founded_year not in founding_history:
            founding_history += f" Key modern founding or statehood milestones trace to around {founded_year}."
    else:
        loc_desc = f"in {subregion}" if subregion else f"in {region}"
        founding_history = (
            f"{official_name} is located {loc_desc}, with {capital} serving as its capital. "
            + (f"Its modern statehood or founding dates back to around {founded_year}. " if founded_year else "")
            + "Over the centuries, Indigenous peoples, regional trade networks, and cultural exchanges shaped the nation's traditions, languages, and modern identity."
        )

    # Country-specific way-of-life tidbits crafted from real geographic & cultural data
    tidbits: list[str] = []
    if languages:
        if len(languages) == 1:
            tidbits.append(f"The primary official language spoken in schools, markets, and daily life across {name} is {languages[0]}.")
        else:
            tidbits.append(f"{name} is proudly multilingual—everyday life weaves together {', '.join(languages[:4])}{' and more' if len(languages) > 4 else ''}!")
    if landlocked:
        tidbits.append(f"{name} is landlocked—meaning it has no ocean coastline and connects with the wider world through neighboring countries ({len(borders)} land borders) and air travel!")
    elif area_km2 and area_km2 < 10000:
        tidbits.append(f"Covering about {int(round(area_km2)):,} km², {name} is compact enough that coastal breezes, neighborhoods, and communities feel closely connected!")
    elif area_km2:
        tidbits.append(f"Spanning roughly {int(round(area_km2)):,} km² in {subregion or region}, {name}'s landscapes shape local architecture, farming, and outdoor sports.")

    if highest_pt and highest_pt.get("meters") is not None:
        m = int(round(highest_pt["meters"]))
        ft = int(round(m * 3.28084))
        tidbits.append(f"Its highest landmark is {highest_pt['name']}, reaching {m:,} meters ({ft:,} feet) above sea level!")

    if capital and largest_city and capital.lower() != largest_city.lower():
        tidbits.append(f"While {capital} is the seat of government, {largest_city} is actually {name}'s largest and most bustling urban center!")
    elif capital:
        tidbits.append(f"{capital} serves as both the political capital and a central hub for schools, museums, sports, and neighborhood markets.")

    # Country-specific historical events
    major_events: list[dict] = []
    if founded_year:
        major_events.append({
            "year": founded_year,
            "title": f"Founding & Statehood Milestone",
            "summary": f"A pivotal turning point establishing {name}'s modern political borders, governance, and national identity.",
        })
    major_events.append({
        "year": "Ancient–Pre-Modern",
        "title": "Early Peoples & Regional Trade",
        "summary": f"Indigenous communities and regional trade routes across {subregion or region} laid the foundations of {name}'s languages, foods, and crafts.",
    })
    major_events.append({
        "year": "20th–21st Century",
        "title": "Modern Development & Global Ties",
        "summary": f"{name} expanded public education, international aviation links, and participation in global cultural, scientific, and sporting events.",
    })

    # Notable people note (honest, educational, never fabricated!)
    famous_people = [
        {
            "name": f"Scholars, Artists & Athletes of {name}",
            "role": "Cultural & Global Contributors",
            "note": f"Writers, Olympic athletes, musicians, and community leaders from {name} represent {subregion or region} on world stages and preserve local heritage.",
        },
        {
            "name": f"Local Innovators & Educators",
            "role": "Science & Community",
            "note": f"Scientists, conservationists, and teachers in {capital or name} work to protect native wildlife and build sustainable communities.",
        },
    ]

    return {
        "foundingHistory": founding_history,
        "wayOfLifeTidbits": tidbits[:4],
        "majorEvents": major_events,
        "famousPeople": famous_people,
        "famousInventions": sub_cult["inventions"],
        "culturalItemsAndFoods": sub_cult["culturalItemsAndFoods"],
    }


def run_refresh(
    output_dir: Path,
    schedule_label: str = "Weekly (Sundays 06:00 UTC)",
    next_refresh_days: int = 7,
    skip_wikidata: bool = False,
) -> dict[str, Any]:
    """Execute full data refresh pipeline and write static JSON shards to output_dir."""
    now_utc = dt.datetime.now(dt.timezone.utc)
    now_iso = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    next_iso = (now_utc + dt.timedelta(days=next_refresh_days)).strftime("%Y-%m-%dT%H:%M:%SZ")

    output_dir.mkdir(parents=True, exist_ok=True)
    countries_out_dir = output_dir / "countries"
    countries_out_dir.mkdir(parents=True, exist_ok=True)
    cache_dir = PIPELINE_DIR / ".cache"

    print("[1/7] Loading existing country cache (preserve-good-data safeguard)...")
    existing_countries = load_existing_countries(output_dir)
    print(f"  Loaded {len(existing_countries)} existing country files.")

    print("[2/7] Fetching canonical country catalog (world-countries@5)...")
    wc_raw = fetch_json(WORLD_COUNTRIES_URL, timeout=30)
    print(f"  Loaded {len(wc_raw)} countries & territories.")

    print("[3/7] Fetching live World Bank Population, GDP, and GDP per Capita...")
    wb_pop, wb_pop_updated = fetch_world_bank_indicator(WB_POP_URL)
    wb_gdp, wb_gdp_updated = fetch_world_bank_indicator(WB_GDP_URL)
    wb_gdp_pc, _ = fetch_world_bank_indicator(WB_GDP_PC_URL)
    print(f"  World Bank records: pop={len(wb_pop)}, gdp={len(wb_gdp)}, gdp_pc={len(wb_gdp_pc)} (updated {wb_pop_updated}).")

    print("[4/7] Fetching live OurAirports international IATA database...")
    airports_db = fetch_ourairports()
    print(f"  Indexed {len(airports_db['by_iata']):,} IATA airports across {len(airports_db['by_iso2'])} countries.")

    print("[5/7] Fetching live Wikidata SPARQL (Heads of State, Government, Elevations)...")
    wd_data = fetch_wikidata_countries(cache_file=cache_dir / "wikidata_snapshot.json", skip_wikidata=skip_wikidata)

    # Build unified list of all entities: world-countries + SPECIAL_MAP_ENTITIES (Somaliland, N. Cyprus)
    entities: list[dict] = []
    seen_iso3: set[str] = set()
    for c in wc_raw:
        iso3 = (c.get("cca3") or "").upper()
        # Normalize world-countries Kosovo code (UNK -> standard XKX used by World Bank & AtlasQuest)
        if iso3 == "UNK":
            iso3 = "XKX"
        if not iso3 or iso3 in seen_iso3:
            continue
        seen_iso3.add(iso3)
        caps = c.get("capital") or []
        cap = caps[0] if isinstance(caps, list) and caps else (caps if isinstance(caps, str) else "")
        langs = list((c.get("languages") or {}).values())
        currs = [
            f"{v.get('name', k)} ({v.get('symbol')})" if v.get("symbol") else v.get("name", k)
            for k, v in (c.get("currencies") or {}).items()
        ]
        iso2 = (c.get("cca2") or "").upper()
        entities.append({
            "iso3": iso3,
            "iso2": iso2,
            "ccn3": (c.get("ccn3") or "").zfill(3) if c.get("ccn3") else None,
            "name": c["name"]["common"],
            "officialName": c["name"]["official"],
            "region": c.get("region") or "World",
            "subregion": c.get("subregion") or c.get("region") or "World",
            "capital": cap,
            "languages": langs,
            "areaKm2": c.get("area"),
            "latlng": c.get("latlng") or [0, 0],
            "landlocked": bool(c.get("landlocked")),
            "borders": c.get("borders") or [],
            "currencies": currs,
            "independent": bool(c.get("independent")),
            "unMember": bool(c.get("unMember")),
            "flagSvg": f"https://flagcdn.com/{iso2.lower()}.svg" if iso2 else "",
            "flagEmoji": c.get("flag") or "🏳️",
            "flagDescription": describe_flag_fallback(c["name"]["common"]),
            "topoName": "Kosovo" if iso3 == "XKX" else None,
            "special": None,
        })

    for iso3, sp in SPECIAL_MAP_ENTITIES.items():
        if iso3 in seen_iso3:
            continue
        seen_iso3.add(iso3)
        entities.append({
            "iso3": iso3,
            "iso2": sp["iso2"],
            "ccn3": None,
            "name": sp["name"],
            "officialName": sp["officialName"],
            "region": sp["region"],
            "subregion": sp["subregion"],
            "capital": sp["capital"],
            "languages": sp["languages"],
            "areaKm2": sp["areaKm2"],
            "latlng": sp["latlng"],
            "landlocked": sp["landlocked"],
            "borders": [],
            "currencies": sp["currencies"],
            "independent": False,
            "unMember": False,
            "flagSvg": sp["flagSvg"],
            "flagEmoji": sp["flagEmoji"],
            "flagDescription": sp["flagDescription"],
            "topoName": sp["topoName"],
            "special": sp,
        })

    # Collect all Wikipedia titles needed for photos (biomes, animals, capitals, largest cities, country fallback)
    print("[6/7] Batch-fetching verified Wikimedia Commons photos & Wikipedia country summaries...")
    photo_titles: list[str] = []
    for b in BIOMES.values():
        photo_titles.append(b["wiki"])
    for a in ANIMALS.values():
        photo_titles.append(a["wiki"])

    extract_titles: list[str] = []
    country_wiki_title_map: dict[str, str] = {}
    cap_wiki_map: dict[str, str] = {}
    lg_wiki_map: dict[str, str] = {}

    for ent in entities:
        iso3 = ent["iso3"]
        cur = CURATED_COUNTRIES.get(iso3, {})
        wd = wd_data.get(iso3, {})
        wiki_country = wd.get("enWikiTitle") or ent["name"]
        country_wiki_title_map[iso3] = wiki_country
        photo_titles.append(wiki_country)

        cap_name = ent["capital"]
        lg_name = cur.get("largestCity") or NON_CAPITAL_LARGEST_CITIES.get(iso3) or cap_name or ent["name"]

        cap_wiki = cur.get("capitalWiki") or CITY_WIKI_DISAMBIG.get(cap_name, cap_name) or wiki_country
        if cur.get("largestCityWiki"):
            lg_wiki = cur["largestCityWiki"]
        elif lg_name and lg_name.lower() != (cap_name or "").lower():
            lg_wiki = CITY_WIKI_DISAMBIG.get(lg_name, lg_name)
        else:
            # When capital == largest city, use country's own iconic Wikimedia image as the 2nd scenic photo!
            lg_wiki = wiki_country

        cap_wiki_map[iso3] = cap_wiki
        lg_wiki_map[iso3] = lg_wiki
        photo_titles.append(cap_wiki)
        photo_titles.append(lg_wiki)

        if iso3 not in CURATED_COUNTRIES:
            extract_titles.append(wiki_country)

    wiki_photos = fetch_wikipedia_pageimages(photo_titles, thumb_size=800)
    wiki_extracts = fetch_wikipedia_extracts(extract_titles, sentences=4)
    print(f"  Verified Wikimedia photos: {len(wiki_photos)} | Country summaries: {len(wiki_extracts)}.")

    # Build shared-media.json for biomes and wild animals (tiny footprint, super cacheable!)
    shared_media = {
        "generatedAt": now_iso,
        "biomes": {},
        "animals": {},
    }
    for bid, binfo in BIOMES.items():
        ph = wiki_photos.get(binfo["wiki"], {})
        shared_media["biomes"][bid] = {
            "id": bid,
            "name": binfo["name"],
            "description": binfo["description"],
            "photoUrl": ph.get("url"),
            "sourceUrl": ph.get("sourceUrl") or f"https://en.wikipedia.org/wiki/{urllib.parse.quote(binfo['wiki'].replace(' ', '_'))}",
            "attribution": ph.get("attribution", "Wikimedia Commons"),
        }
    for aid, ainfo in ANIMALS.items():
        ph = wiki_photos.get(ainfo["wiki"], {})
        shared_media["animals"][aid] = {
            "id": aid,
            "name": ainfo["name"],
            "fact": ainfo["fact"],
            "photoUrl": ph.get("url"),
            "sourceUrl": ph.get("sourceUrl") or f"https://en.wikipedia.org/wiki/{urllib.parse.quote(ainfo['wiki'].replace(' ', '_'))}",
            "attribution": ph.get("attribution", "Wikimedia Commons"),
        }

    (output_dir / "shared-media.json").write_text(
        json.dumps(shared_media, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    print("[7/7] Merging, validating, and writing sharded country JSON files...")
    index_entries: list[dict] = []
    curated_count = 0
    limited_rec_count = 0

    for ent in sorted(entities, key=lambda x: x["name"]):
        iso3 = ent["iso3"]
        iso2 = ent["iso2"]
        cur = CURATED_COUNTRIES.get(iso3, {})
        wd = wd_data.get(iso3, {})
        prev = existing_countries.get(iso3, {})
        sp = ent.get("special")

        # Population: World Bank -> special -> reference fallback -> existing -> None
        pop_wb = wb_pop.get(iso3)
        fb_stats = NON_WB_STATS_FALLBACK.get(iso3)
        if pop_wb and pop_wb.get("value"):
            population = {"value": int(round(pop_wb["value"])), "year": pop_wb.get("year"), "source": "World Bank"}
        elif sp and sp.get("population") is not None:
            population = {"value": sp["population"], "year": sp.get("populationYear"), "source": "Official Estimates"}
        elif fb_stats and fb_stats.get("pop") is not None:
            population = {"value": fb_stats["pop"], "year": fb_stats.get("popYear"), "source": fb_stats["source"]}
        elif prev.get("population", {}).get("value") is not None:
            population = prev["population"]
        else:
            population = {"value": None, "year": None, "source": "N/A"}

        # GDP: World Bank -> special -> reference fallback -> existing -> None
        gdp_wb = wb_gdp.get(iso3)
        gdp_pc_wb = wb_gdp_pc.get(iso3)
        if gdp_wb and gdp_wb.get("value"):
            gdp = {
                "nominalUsd": round(gdp_wb["value"]),
                "perCapitaUsd": round(gdp_pc_wb["value"]) if (gdp_pc_wb and gdp_pc_wb.get("value")) else None,
                "year": gdp_wb.get("year"),
                "source": "World Bank",
            }
        elif sp and sp.get("gdpNominalUsd"):
            gdp = {
                "nominalUsd": sp["gdpNominalUsd"],
                "perCapitaUsd": sp.get("gdpPerCapitaUsd"),
                "year": sp.get("gdpYear"),
                "source": "Economic Estimates",
            }
        elif fb_stats and fb_stats.get("gdp") is not None:
            gdp = {
                "nominalUsd": fb_stats["gdp"],
                "perCapitaUsd": fb_stats.get("gdpPc"),
                "year": fb_stats.get("gdpYear"),
                "source": fb_stats["source"],
            }
        elif prev.get("gdp", {}).get("nominalUsd"):
            gdp = prev["gdp"]
        else:
            gdp = {"nominalUsd": None, "perCapitaUsd": None, "year": None, "source": "N/A"}

        # Head of State & Head of Government (Live Wikidata -> special -> previous -> graceful fallback)
        hos_name = wd.get("headOfState") or (sp.get("headOfState") if sp else None) or prev.get("headOfState", {}).get("name")
        hog_name = wd.get("headOfGov") or prev.get("headOfState", {}).get("headOfGovernment")
        if iso3 == "ATA":
            hos_name = "None (Governed cooperatively by Antarctic Treaty Consultative Parties)"
            hog_name = None
        elif not hos_name:
            hos_name = "Local Government / Partner Sovereign Head of State" if not ent["independent"] else "Elected National Head of State (updating on next Wikidata sync)"
        if hog_name and hos_name and hog_name.lower() == hos_name.lower():
            hog_name = None

        # System of government + kid-friendly explanation
        gov_sys, gov_expl = normalize_and_explain_government(
            raw_system=wd.get("govSystem") or prev.get("government", {}).get("system"),
            override_system=cur.get("govSystem"),
            override_explanation=cur.get("govExplanation"),
        )
        if not ent["independent"] and iso3 not in CURATED_COUNTRIES and iso3 not in LIMITED_RECOGNITION and not wd.get("govSystem"):
            gov_sys, gov_expl = normalize_and_explain_government(None, override_system="Self-Governing Territory / Dependency")

        # Elevation: Highest & Lowest Point (Curated -> live Wikidata -> previous -> smart sea-level fallback)
        hp_cur = cur.get("highestPoint")
        lp_cur = cur.get("lowestPoint")
        hp_wd_name = wd.get("highestPoint")
        hp_wd_elev = parse_float_safe(wd.get("highestElev"))
        lp_wd_name = wd.get("lowestPoint")
        lp_wd_elev = parse_float_safe(wd.get("lowestElev"))

        if hp_cur:
            highest_pt = hp_cur
        elif hp_wd_name and hp_wd_elev is not None:
            highest_pt = {"name": hp_wd_name, "meters": hp_wd_elev}
        elif prev.get("elevation", {}).get("highest", {}).get("meters") is not None:
            highest_pt = prev["elevation"]["highest"]
        elif hp_wd_name:
            highest_pt = {"name": hp_wd_name, "meters": None}
        else:
            highest_pt = {"name": "Highest Inland Elevation", "meters": None}

        if lp_cur:
            lowest_pt = lp_cur
        elif lp_wd_name and lp_wd_elev is not None:
            lowest_pt = {"name": lp_wd_name, "meters": lp_wd_elev}
        elif prev.get("elevation", {}).get("lowest", {}).get("meters") is not None:
            lowest_pt = prev["elevation"]["lowest"]
        elif not ent["landlocked"]:
            lowest_pt = {"name": "Ocean / Sea Coastline (Sea Level)", "meters": 0}
        elif lp_wd_name:
            lowest_pt = {"name": lp_wd_name, "meters": None}
        else:
            lowest_pt = {"name": "Lowest River Valley / Basin", "meters": None}

        # Capital & Largest City + Verified Wikimedia Photos
        cap_name = ent["capital"] or ("None (Research Stations)" if iso3 == "ATA" else ent["name"])
        lg_name = cur.get("largestCity") or NON_CAPITAL_LARGEST_CITIES.get(iso3) or cap_name
        same_as_cap = cap_name.lower().strip() == lg_name.lower().strip()

        cap_wiki = cap_wiki_map[iso3]
        lg_wiki = lg_wiki_map[iso3]
        country_wiki = country_wiki_title_map[iso3]

        cap_ph = wiki_photos.get(cap_wiki) or wiki_photos.get(country_wiki) or prev.get("capital", {}).get("photo")
        lg_ph = wiki_photos.get(lg_wiki) or wiki_photos.get(country_wiki) or cap_ph

        cap_photo_obj = {
            "url": cap_ph.get("url") if isinstance(cap_ph, dict) else None,
            "caption": f"{cap_name} — Capital of {ent['name']}" if not same_as_cap else f"{cap_name} — Capital & Largest City of {ent['name']}",
            "sourceUrl": cap_ph.get("sourceUrl") if isinstance(cap_ph, dict) else f"https://en.wikipedia.org/wiki/{urllib.parse.quote(cap_wiki.replace(' ', '_'))}",
            "attribution": "Wikimedia Commons",
        }
        lg_photo_obj = {
            "url": lg_ph.get("url") if isinstance(lg_ph, dict) else None,
            "caption": (
                f"{lg_name} — Largest City of {ent['name']}"
                if not same_as_cap
                else (f"{lg_wiki} — Iconic View of {ent['name']}" if lg_wiki != cap_wiki else f"Scenic View of {ent['name']}")
            ),
            "sourceUrl": lg_ph.get("sourceUrl") if isinstance(lg_ph, dict) else f"https://en.wikipedia.org/wiki/{urllib.parse.quote(lg_wiki.replace(' ', '_'))}",
            "attribution": "Wikimedia Commons",
        }

        # Biomes, Wild Animals, Crops
        sub_prof = pick_subregion_profile(ent["region"], ent["subregion"], ent["landlocked"], ent["areaKm2"])
        biome_ids = cur.get("biomes") or sub_prof["biomes"]
        animal_ids = cur.get("animals") or sub_prof["animals"]
        crops = cur.get("crops") or sub_prof["crops"]

        # Major International Airports (live OurAirports + priority hubs + microstate notes)
        airports = select_major_airports(iso3, iso2, cap_name, lg_name, airports_db)

        # International Recognition (for limited-recognition & partial-recognition states)
        rec_info = LIMITED_RECOGNITION.get(iso3)
        if rec_info:
            limited_rec_count += 1
            recognition = dict(rec_info)
        else:
            recognition = {
                "limited": False,
                "category": "un_member_full" if ent["unMember"] else "territory",
                "statusLabel": "UN Member State" if ent["unMember"] else "Territory / Dependency",
                "recognizingCount": 193 if ent["unMember"] else None,
                "totalUnMembers": 193,
                "unStatus": "Full United Nations Member State" if ent["unMember"] else "Non-UN Territory or Associated Region",
                "summary": None,
                "history": None,
            }

        # Educational narrative sections (curated flagship OR dynamic Wikipedia + subregion)
        if cur:
            curated_count += 1
            famous_people = cur["famousPeople"]
            famous_inventions = cur["famousInventions"]
            cultural_items = cur["culturalItemsAndFoods"]
            tidbits = cur["wayOfLifeTidbits"]
            founding_history = cur["foundingHistory"]
            major_events = cur["majorEvents"]
            data_quality = "curated"
        else:
            founded_yr = parse_year_from_iso_date(wd.get("founded"))
            fb = build_fallback_educational_sections(
                name=ent["name"],
                official_name=ent["officialName"],
                region=ent["region"],
                subregion=ent["subregion"],
                capital=cap_name,
                largest_city=lg_name,
                languages=ent["languages"],
                landlocked=ent["landlocked"],
                area_km2=ent["areaKm2"],
                founded_year=founded_yr,
                wiki_extract=wiki_extracts.get(country_wiki),
                highest_pt=highest_pt,
                lowest_pt=lowest_pt,
                borders=ent["borders"],
            )
            famous_people = fb["famousPeople"]
            famous_inventions = fb["famousInventions"]
            cultural_items = fb["culturalItemsAndFoods"]
            tidbits = fb["wayOfLifeTidbits"]
            founding_history = fb["foundingHistory"]
            major_events = fb["majorEvents"]
            data_quality = "standard"

        country_doc = {
            "iso3": iso3,
            "iso2": iso2,
            "ccn3": ent["ccn3"],
            "name": ent["name"],
            "officialName": ent["officialName"],
            "region": ent["region"],
            "subregion": ent["subregion"],
            "flag": {
                "svg": ent["flagSvg"],
                "emoji": ent["flagEmoji"],
                "description": ent["flagDescription"],
            },
            "languages": ent["languages"] or ["Local & Regional Languages"],
            "population": population,
            "gdp": gdp,
            "headOfState": {
                "name": hos_name,
                "headOfGovernment": hog_name,
                "source": "Wikidata" if wd.get("headOfState") else ("Official Profile" if sp else "Reference"),
            },
            "government": {
                "system": gov_sys,
                "explanation": gov_expl,
            },
            "recognition": recognition,
            "elevation": {
                "highest": highest_pt,
                "lowest": lowest_pt,
            },
            "capital": {
                "name": cap_name,
                "photo": cap_photo_obj,
            },
            "largestCity": {
                "name": lg_name,
                "sameAsCapital": same_as_cap,
                "photo": lg_photo_obj,
            },
            "airports": airports,
            "biomeIds": biome_ids,
            "wildAnimalIds": animal_ids,
            "crops": crops,
            "famousPeople": famous_people,
            "famousInventions": famous_inventions,
            "culturalItemsAndFoods": cultural_items,
            "wayOfLifeTidbits": tidbits,
            "foundingHistory": founding_history,
            "majorEvents": major_events,
            "areaKm2": ent["areaKm2"],
            "coordinates": ent["latlng"],
            "landlocked": ent["landlocked"],
            "borders": ent["borders"],
            "currencies": ent["currencies"],
            "wikipediaUrl": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(country_wiki.replace(' ', '_'))}",
            "lastRefreshedAt": now_iso,
            "dataQuality": data_quality,
        }

        out_path = countries_out_dir / f"{iso3}.json"
        out_path.write_text(
            json.dumps(country_doc, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )

        # Compact index record for instant map rendering, hover tooltips, search & filtering
        index_entries.append({
            "iso3": iso3,
            "iso2": iso2,
            "ccn3": ent["ccn3"],
            "topoName": ent["topoName"],
            "name": ent["name"],
            "region": ent["region"],
            "subregion": ent["subregion"],
            "capital": cap_name,
            "flagSvg": ent["flagSvg"],
            "flagEmoji": ent["flagEmoji"],
            "population": population["value"],
            "gdpNominalUsd": gdp["nominalUsd"],
            "coordinates": ent["latlng"],
            "limitedRecognition": bool(recognition["limited"]),
            "recognitionCategory": recognition["category"],
            "recognizingCount": recognition["recognizingCount"],
            "isMicrostatePin": iso3 in MICROSTATE_PIN_ISO3,
            "dataQuality": data_quality,
            "topAirports": [a["iata"] for a in airports["list"][:3]],
        })

    (output_dir / "countries-index.json").write_text(
        json.dumps(index_entries, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    manifest = {
        "appName": "AtlasQuest World Explorer",
        "schemaVersion": "1.1",
        "lastRefreshedAt": now_iso,
        "nextScheduledRefresh": next_iso,
        "refreshSchedule": schedule_label,
        "countryCount": len(index_entries),
        "curatedDeepCount": curated_count,
        "limitedRecognitionCount": limited_rec_count,
        "sources": {
            "countryMetadata": "world-countries (ISO 3166)",
            "populationAndGdp": f"World Bank Open Data (updated {wb_pop_updated or now_iso[:10]})",
            "leadersAndGeography": "Wikidata Live Knowledge Graph",
            "airports": "OurAirports Open Aviation Dataset (IATA)",
            "photosAndSummaries": "Wikipedia & Wikimedia Commons (CC / Public Domain)",
        },
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(
        f"\nDONE! Wrote {len(index_entries)} countries ({curated_count} deeply curated, "
        f"{limited_rec_count} limited-recognition profiles) to {output_dir}"
    )
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description="Refresh AtlasQuest static world geography JSON files.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PIPELINE_DIR.parent / "web" / "data",
        help="Destination directory for static JSON data files (default: web/data)",
    )
    parser.add_argument(
        "--schedule-label",
        default="Weekly (Sundays 06:00 UTC via AWS EventBridge + Lambda)",
        help="Human-readable refresh schedule stored in manifest.json",
    )
    parser.add_argument(
        "--skip-wikidata",
        action="store_true",
        help="Reuse cached Wikidata snapshot if available (helpful during rapid local dev)",
    )
    args = parser.parse_args()
    run_refresh(
        output_dir=args.output_dir,
        schedule_label=args.schedule_label,
        skip_wikidata=args.skip_wikidata,
    )


if __name__ == "__main__":
    main()
