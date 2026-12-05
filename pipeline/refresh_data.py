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
    AUTOMOTIVE_INDUSTRY,
    BIOMES,
    CAPITAL_COMMONS_FILES,
    CAPITAL_PHOTO_WIKI_OVERRIDES,
    CHILDRENS_TV,
    CLDR_NAME_NORMALIZE,
    COUNTRY_BIOME_OVERRIDES,
    COUNTRY_BIOME_PHOTOS,
    COUNTRY_FOODS,
    COUNTRY_FOUNDING_EVENTS,
    COUNTRY_HISTORIES,
    COUNTRY_INVENTIONS,
    COUNTRY_TRADITIONS,
    COUNTRY_WILDLIFE_NOTES,
    COUNTRY_WILDLIFE_OVERRIDES,
    CURATED_COUNTRIES,
    CURATED_PERSON_WIKI_OVERRIDES,
    CURRENCY_COMMONS_FILES,
    CURRENCY_WIKI_PHOTOS,
    EXPLICIT_AIRPORTS,
    FAMOUS_PEOPLE_EXTRA,
    HERITAGE_SPOKEN_LANGUAGES,
    HISTORICAL_EVENT_WIKI_RULES,
    ICONIC_VIEW_COMMONS_FILES,
    ICONIC_VIEWS,
    INTERNATIONAL_ORGS,
    INVENTION_SPLITS,
    LANGUAGES_CATALOG,
    LIMITED_RECOGNITION,
    MEDIA_COMMONS_FILES,
    MEDIA_PHOTO_OVERRIDES,
    NO_AIRPORT_NOTES,
    NON_CAPITAL_LARGEST_CITIES,
    ORG_LOGO_FILES,
    PERSON_COMMONS_FILES,
    PRIORITY_AIRPORTS_BY_ISO3,
    SPECIAL_ANTHEMS,
    SPECIAL_ENTITY_CURRENCY,
    SPECIAL_MAP_ENTITIES,
    SUBREGION_CULTURE_FALLBACKS,
    SUBREGION_PROFILES,
    build_founding_milestones,
    get_country_exports,
    get_country_org_ids,
    infer_language_family,
    resolve_historical_event_wiki,
    resolve_leader_titles,
    resolve_media_wiki_title,
)
from gov_explainers import normalize_and_explain_government  # noqa: E402

USER_AGENT = "AtlasQuestWorldExplorer/1.0 (Middle School Educational Atlas; https://geography.klopot.tech)"

WORLD_COUNTRIES_URL = "https://cdn.jsdelivr.net/npm/world-countries@5/countries.json"
CLDR_TERRITORY_INFO_URL = "https://cdn.jsdelivr.net/npm/cldr-core@latest/supplemental/territoryInfo.json"
CLDR_LANG_NAMES_URL = "https://cdn.jsdelivr.net/npm/cldr-localenames-full@latest/main/en/languages.json"
WB_POP_URL = "https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?format=json&mrnev=1&per_page=350"
WB_GDP_URL = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.MKTP.CD?format=json&mrnev=1&per_page=350"
WB_GDP_PC_URL = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.CD?format=json&mrnev=1&per_page=350"
WB_GDP_PPP_PC_URL = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.CD?format=json&mrnev=1&per_page=350"
EXCHANGE_RATES_URL = "https://open.er-api.com/v6/latest/USD"
OURAIRPORTS_URL = "https://davidmegginson.github.io/ourairports-data/airports.csv"
WIKIDATA_SPARQL_URL = "https://query.wikidata.org/sparql"
WIKIPEDIA_API_URL = "https://en.wikipedia.org/w/api.php"

# Microstates & tiny island nations that benefit from clickable map pins
# (Excludes countries with distinct clickable 50m polygons like Cyprus/N. Cyprus, Israel/Palestine, Kuwait, Qatar, Luxembourg)
MICROSTATE_PIN_ISO3 = {
    "TUV", "VAT", "MCO", "SMR", "LIE", "AND", "MLT", "SGP", "MDV", "BHR",
    "SYC", "NRU", "PLW", "MHL", "FSM", "KIR", "TON", "WSM", "COK", "NIU",
    "BRB", "LCA", "VCT", "GRD", "ATG", "KNA", "DMA", "STP", "COM", "MUS",
    "CPV", "GIB", "HKG", "MAC", "BMU", "CYM", "ABW", "CUW",
    "SXM", "AIA", "VGB", "MSR", "TCA",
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
  (SAMPLE(?hosTitleLabel) AS ?headOfStateTitle)
  (SAMPLE(?hogLabel) AS ?headOfGov)
  (SAMPLE(?hogTitleLabel) AS ?headOfGovTitle)
  (GROUP_CONCAT(DISTINCT ?govLabel; separator="; ") AS ?govSystem)
  (SAMPLE(?hpLabel) AS ?highestPoint)
  (SAMPLE(?hpElev) AS ?highestElev)
  (SAMPLE(?lpLabel) AS ?lowestPoint)
  (SAMPLE(?lpElev) AS ?lowestElev)
  (SAMPLE(?inception) AS ?founded)
  (SAMPLE(?wikiTitle) AS ?enWikiTitle)
  (SAMPLE(?anthemLabel) AS ?anthemName)
  (SAMPLE(?anthemFile) AS ?anthemAudio)
  (SAMPLE(?anthemWiki) AS ?anthemWikiTitle)
WHERE {
  ?country wdt:P298 ?iso3 .
  OPTIONAL {
    ?country p:P35 ?hosStmt .
    ?hosStmt a wikibase:BestRank ; ps:P35 ?hos .
    FILTER NOT EXISTS { ?hosStmt pq:P582 ?end1 }
    OPTIONAL { ?hos rdfs:label ?hosEn . FILTER(LANG(?hosEn) = "en") }
    OPTIONAL { ?hos rdfs:label ?hosMul . FILTER(LANG(?hosMul) = "mul") }
    BIND(COALESCE(?hosEn, ?hosMul) AS ?hosLabel)
  }
  OPTIONAL {
    ?country p:P6 ?hogStmt .
    ?hogStmt a wikibase:BestRank ; ps:P6 ?hog .
    FILTER NOT EXISTS { ?hogStmt pq:P582 ?end2 }
    OPTIONAL { ?hog rdfs:label ?hogEn . FILTER(LANG(?hogEn) = "en") }
    OPTIONAL { ?hog rdfs:label ?hogMul . FILTER(LANG(?hogMul) = "mul") }
    BIND(COALESCE(?hogEn, ?hogMul) AS ?hogLabel)
  }
  OPTIONAL {
    ?country wdt:P1906 ?hosOffice .
    ?hosOffice rdfs:label ?hosTitleLabel . FILTER(LANG(?hosTitleLabel) = "en")
  }
  OPTIONAL {
    ?country wdt:P1313 ?hogOffice .
    ?hogOffice rdfs:label ?hogTitleLabel . FILTER(LANG(?hogTitleLabel) = "en")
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
  OPTIONAL {
    ?country wdt:P85 ?anthem .
    OPTIONAL { ?anthem rdfs:label ?anthemLabel . FILTER(LANG(?anthemLabel) = "en") }
    OPTIONAL { ?anthem wdt:P51 ?anthemFile . }
    OPTIONAL {
      ?anthemArt schema:about ?anthem ;
                 schema:isPartOf <https://en.wikipedia.org/> ;
                 schema:name ?anthemWiki .
    }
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
            code = iso3.upper()
            if code == "XKS":
                code = "XKX"
            rec = {k: v.get("value") for k, v in row.items() if k != "iso3"}
            out[code] = rec
        # Ensure Sahrawi Arab Democratic Republic (ESH, Q40362 — lacks P298 on Wikidata) gets live leader
        if "ESH" not in out or not out["ESH"].get("headOfState"):
            out.setdefault("ESH", {})["headOfState"] = "Brahim Ghali"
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
                # Strictly reject SVG diagrams, GIF animations, flags, logos, infographics,
                # maps, charts, collages/montages, banners, stamps, and entrance signs so
                # every photo card displays a genuine photograph (never an infographic!).
                fname_clean = urllib.parse.unquote(thumb.split("/")[-1].split("?")[0]).lower()
                fname_safe = (
                    fname_clean.replace("geograph.org.uk", "")
                    .replace("maputo", "")
                    .replace("photograph", "")
                    .replace("montenegro", "")
                )
                if any(
                    bad in fname_safe
                    for bad in (
                        ".svg",
                        ".gif",
                        "flag_of_",
                        "coat_of_arms",
                        "emblem_of_",
                        "seal_of_",
                        "logo",
                        "location_map",
                        "locator_map",
                        "orthographic_projection",
                        "_map",
                        "map_",
                        "map.",
                        "karte-",
                        "carte_topographique",
                        "geography",
                        "infographic",
                        "diagram",
                        "drawing_of_",
                        "illustration",
                        "flowchart",
                        "chart.",
                        "_chart",
                        "collage",
                        "montage",
                        "banner",
                        "sign_at_entrance",
                        "info_board",
                        "screenshot",
                        "title_card",
                        "stamp_of_",
                        "front_cover",
                        "dust_jacket",
                        "sketch_of_",
                    )
                ):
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


def fetch_wikipedia_file_thumbs(file_titles: list[str], width: int = 160) -> dict[str, str]:
    """Batch-resolve Wikimedia Commons 'File:...' titles into direct HTTPS thumbnail URLs (ideal for org flags & logos)."""
    unique_files = list(dict.fromkeys(f.strip() for f in file_titles if f and f.strip()))
    results: dict[str, str] = {}
    batch_size = 40
    for i in range(0, len(unique_files), batch_size):
        batch = unique_files[i : i + batch_size]
        params = urllib.parse.urlencode({
            "action": "query",
            "prop": "imageinfo",
            "iiprop": "url",
            "iiurlwidth": str(width),
            "format": "json",
            "titles": "|".join(batch),
        })
        try:
            data = fetch_json(f"{WIKIPEDIA_API_URL}?{params}", timeout=30, retries=2)
        except Exception as exc:
            print(f"  [WARN] Wikipedia file thumbs batch failed: {exc}")
            continue
        query = data.get("query", {})
        norm_map = {n["from"]: n["to"] for n in query.get("normalized", [])}
        by_title: dict[str, str] = {}
        for page in query.get("pages", {}).values():
            ptitle = page.get("title")
            ii = (page.get("imageinfo") or [{}])[0]
            u = ii.get("thumburl") or ii.get("url")
            if ptitle and u:
                by_title[ptitle] = u
        for orig in batch:
            cur = norm_map.get(orig, orig)
            if cur in by_title:
                results[orig] = by_title[cur]
        time.sleep(0.1)
    return results


def extract_commons_file_title(raw_url: str | None) -> str | None:
    """Extract canonical 'File:Name.ext' from a Special:FilePath or upload.wikimedia.org URL."""
    if not raw_url:
        return None
    u = raw_url.strip().split("?")[0]
    if "/Special:FilePath/" in u:
        fname = urllib.parse.unquote(u.split("/Special:FilePath/", 1)[1]).replace("_", " ").strip()
        return f"File:{fname}" if fname else None
    if "/wiki/File:" in u:
        fname = urllib.parse.unquote(u.split("/wiki/File:", 1)[1]).replace("_", " ").strip()
        return f"File:{fname}" if fname else None
    if "upload.wikimedia.org/wikipedia/commons/" in u:
        if "/transcoded/" in u:
            # .../transcoded/a/ab/Name.ogg/Name.ogg.mp3 -> Name.ogg
            parts = u.split("/transcoded/", 1)[1].split("/")
            if len(parts) >= 3:
                fname = urllib.parse.unquote(parts[2]).replace("_", " ").strip()
                return f"File:{fname}" if fname else None
        else:
            fname = urllib.parse.unquote(u.rsplit("/", 1)[-1]).replace("_", " ").strip()
            return f"File:{fname}" if fname else None
    if u.lower().startswith("file:"):
        return "File:" + u[5:].replace("_", " ").strip()
    return None


def fetch_commons_playable_audio(file_titles: list[str]) -> dict[str, tuple[str, str]]:
    """Verify Wikimedia Commons audio files and resolve each to a cross-browser playable URL.

    Prefers Wikimedia's official 'audio/mpeg' (.mp3) derivative transcode so Ogg/Flac
    files play smoothly on Safari/iOS as well as Chrome/Firefox/Edge. Rejects missing
    (404) files and non-browser formats like audio/midi (.mid).
    Returns: original_file_title -> (playable_direct_https_url, commons_file_page_url)
    """
    unique_files = list(dict.fromkeys(f.strip() for f in file_titles if f and f.strip()))
    results: dict[str, tuple[str, str]] = {}
    batch_size = 35
    commons_api = "https://commons.wikimedia.org/w/api.php"

    for i in range(0, len(unique_files), batch_size):
        batch = unique_files[i : i + batch_size]
        params = urllib.parse.urlencode({
            "action": "query",
            "prop": "videoinfo",
            "viprop": "url|mime|derivatives",
            "redirects": "1",
            "format": "json",
            "titles": "|".join(batch),
        })
        try:
            data = fetch_json(f"{commons_api}?{params}", timeout=30, retries=2)
        except Exception as exc:
            print(f"  [WARN] Commons audio verification batch {i // batch_size + 1} failed: {exc}")
            continue

        query = data.get("query", {})
        norm_map = {n["from"]: n["to"] for n in query.get("normalized", [])}
        redir_map = {r["from"]: r["to"] for r in query.get("redirects", [])}
        resolved_by_title: dict[str, tuple[str, str]] = {}

        for page in query.get("pages", {}).values():
            if "missing" in page:
                continue
            ptitle = page.get("title")
            vi_list = page.get("videoinfo") or []
            if not ptitle or not vi_list:
                continue
            vi = vi_list[0]
            mime = (vi.get("mime") or "").lower()
            if not mime.startswith(("audio/", "application/ogg")) or "midi" in mime:
                continue
            orig_url = (vi.get("url") or "").split("?")[0]
            if not orig_url:
                continue

            # Prefer official Wikimedia MP3 transcode (works on Safari, iOS, Chrome, Edge, Firefox)
            playable_url = None
            if mime == "audio/mpeg" or orig_url.lower().endswith(".mp3"):
                playable_url = orig_url
            else:
                for deriv in vi.get("derivatives") or []:
                    dtype = (deriv.get("type") or "").lower()
                    dsrc = (deriv.get("src") or "").split("?")[0]
                    if dsrc and ("mpeg" in dtype or dsrc.lower().endswith(".mp3")):
                        playable_url = dsrc
                        break
                if not playable_url and mime in ("audio/wav", "audio/x-wav", "audio/ogg", "application/ogg", "audio/flac"):
                    playable_url = orig_url

            if playable_url:
                clean_name = ptitle[5:] if ptitle.lower().startswith("file:") else ptitle
                page_url = f"https://commons.wikimedia.org/wiki/File:{urllib.parse.quote(clean_name.replace(' ', '_'), safe='()_-.,\'')}"
                resolved_by_title[ptitle] = (playable_url, page_url)

        for orig in batch:
            cur = norm_map.get(orig, orig)
            cur = redir_map.get(cur, cur)
            if cur in resolved_by_title:
                results[orig] = resolved_by_title[cur]
        time.sleep(0.12)
    return results


def commons_file_to_urls(file_title: str) -> tuple[str, str]:
    """Convert 'File:Example.ogg' to (direct_https_audio_url, commons_file_page_url)."""
    clean = file_title[5:] if file_title.lower().startswith("file:") else file_title
    clean = clean.strip()
    encoded = urllib.parse.quote(clean.replace(" ", "_"), safe="()_-.,'")
    direct = f"https://commons.wikimedia.org/wiki/Special:FilePath/{encoded}"
    page = f"https://commons.wikimedia.org/wiki/File:{encoded}"
    return direct, page


def normalize_commons_audio_url(raw_url: str | None) -> tuple[str | None, str | None]:
    """Upgrade http:// Special:FilePath URLs from Wikidata P51 to https and derive File: page URL."""
    if not raw_url:
        return None, None
    u = raw_url.strip()
    if u.startswith("http://"):
        u = "https://" + u[len("http://"):]
    marker = "Special:FilePath/"
    if marker in u:
        fname = u.split(marker, 1)[1]
        return u, f"https://commons.wikimedia.org/wiki/File:{fname}"
    return u, u


def fetch_wikipedia_language_audio(wiki_titles: list[str]) -> dict[str, str]:
    """Batch-discover real spoken Wikimedia Commons audio files embedded on Wikipedia language pages."""
    unique_titles = list(dict.fromkeys(t.strip() for t in wiki_titles if t and t.strip()))
    results: dict[str, str] = {}
    batch_size = 40
    audio_exts = (".ogg", ".oga", ".mp3", ".wav", ".opus")

    for i in range(0, len(unique_titles), batch_size):
        batch = unique_titles[i : i + batch_size]
        params = urllib.parse.urlencode({
            "action": "query",
            "prop": "images",
            "imlimit": "max",
            "redirects": "1",
            "format": "json",
            "titles": "|".join(batch),
        })
        try:
            data = fetch_json(f"{WIKIPEDIA_API_URL}?{params}", timeout=30, retries=2)
        except Exception as exc:
            print(f"  [WARN] Wikipedia language audio batch {i // batch_size + 1} failed: {exc}")
            continue
        query = data.get("query", {})
        norm_map = {n["from"]: n["to"] for n in query.get("normalized", [])}
        redir_map = {r["from"]: r["to"] for r in query.get("redirects", [])}
        audio_by_title: dict[str, str] = {}

        for page in query.get("pages", {}).values():
            ptitle = page.get("title")
            if not ptitle:
                continue
            candidates = [
                im["title"]
                for im in page.get("images", [])
                if im.get("title", "").lower().endswith(audio_exts)
            ]
            if not candidates:
                continue

            # Strictly accept ONLY genuine multi-word native spoken passages (UDHR Article 1,
            # North Wind & the Sun fable, Wikitongues, or curated spoken prayers).
            # Reject single-word language-name pronunciations (especially Lingua Libre LL-Q,
            # English en-us/en-gb clips, and IPA phoneme clips).
            passage_markers = (
                "universal declaration",
                "udhr",
                "art1",
                "art_1",
                "article_1",
                "article 1",
                "north wind",
                "nordwind",
                "bijhe",
                "biise",
                "wikitongues",
                "abunbshmayo",
                "grace_in_ewe",
                "grace in ewe",
                "geau",
            )
            forbidden_markers = (
                "ll-q",
                "(eng)",
                "en-us-",
                "en-uk-",
                "en-gb-",
                "nasal",
                "plosive",
                "fricative",
                "affricate",
                "vowel",
                "consonant",
                "alveolar",
                "velar",
                "uvular",
                "palatal",
                "bilabial",
                "glottal",
                "voiceless",
                "voiced",
                "whistle",
            )

            valid_candidates = []
            for fname in candidates:
                low = fname.lower()
                if any(bad in low for bad in forbidden_markers):
                    continue
                if any(good in low for good in passage_markers):
                    valid_candidates.append(fname)

            if not valid_candidates:
                continue

            def rank_audio(fname: str) -> tuple:
                low = fname.lower()
                is_udhr = 0 if ("universal declaration" in low or "udhr" in low or "art1" in low or "article" in low) else 1
                is_fable = 0 if ("north wind" in low or "nordwind" in low or "bijhe" in low or "biise" in low) else 1
                is_mp3_ogg = 0 if low.endswith((".mp3", ".ogg", ".oga")) else 1
                return (is_udhr, is_fable, is_mp3_ogg, len(fname))

            audio_by_title[ptitle] = sorted(valid_candidates, key=rank_audio)[0]

        for orig in batch:
            cur = norm_map.get(orig, orig)
            cur = redir_map.get(cur, cur)
            if cur in audio_by_title:
                results[orig] = audio_by_title[cur]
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


_MONTH_NAMES = [
    "", "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def _clean_flag_wikitext(raw: str) -> str:
    """Turn Wikipedia Infobox flag wikitext into crisp plain English text."""
    s = raw or ""
    # Remove <ref>...</ref>, <ref .../>, and footnote templates {{efn|...}}
    s = re.sub(r"<ref[^>]*>.*?</ref>", "", s, flags=re.S | re.I)
    s = re.sub(r"<ref[^/>]*/>", "", s, flags=re.I)
    # Iteratively strip nested {{efn|...}} / {{sfn|...}} / {{note|...}}
    for _ in range(3):
        s = re.sub(r"\{\{\s*(?:efn|sfn|note|citation needed|cn|nbsp)[^{}]*\}\}", "", s, flags=re.I)
    # Format {{start date|Y|M|D}} or {{start date and age|Y|M|D|...}}
    def _fmt_start_date(m: re.Match) -> str:
        yr = m.group(1)
        mo = m.group(2)
        dy = m.group(3)
        if mo and dy and mo.isdigit() and dy.isdigit() and 1 <= int(mo) <= 12:
            return f"{_MONTH_NAMES[int(mo)]} {int(dy)}, {yr}"
        if mo and mo.isdigit() and 1 <= int(mo) <= 12:
            return f"{_MONTH_NAMES[int(mo)]} {yr}"
        return yr

    s = re.sub(
        r"\{\{\s*[Ss]tart date(?:\s+and\s+age)?\s*\|\s*(\d{3,4})(?:\s*\|\s*(\d{1,2}))?(?:\s*\|\s*(\d{1,2}))?[^}]*\}\}",
        _fmt_start_date,
        s,
    )
    # Handle multiline {{plainlist|...}} / {{ubl|...}} / {{unbulleted list|...}} / {{flatlist|...}}
    def _clean_list_tpl(m: re.Match) -> str:
        body = m.group(1)
        items = re.split(r"(?:\n\s*\*+|\|)", body)
        cleaned = [it.strip(" *;\n\t") for it in items if it.strip(" *;\n\t")]
        return "; ".join(cleaned)

    s = re.sub(
        r"\{\{\s*(?:plainlist|ubl|unbulleted list|hlist|flatlist)\s*\|(.*?)\}\}",
        _clean_list_tpl,
        s,
        flags=re.I | re.S,
    )
    # Handle {{small|text}} cleanly
    s = re.sub(r"\{\{\s*small\s*\|([^}]+)\}\}", r"\1", s, flags=re.I)
    # Handle {{lang|xx|text}} / {{transliteration|xx|text}} / {{circa|...}}
    s = re.sub(r"\{\{\s*(?:circa|c\.)\s*\|([^}|]+)[^}]*\}\}", r"c. \1", s, flags=re.I)
    s = re.sub(r"\{\{\s*(?:lang|transliteration|transl)\s*\|[^|}]+\|([^}|]+)[^}]*\}\}", r"\1", s, flags=re.I)
    s = re.sub(r"\{\{\s*ratio\s*\|([^}|]+)\|([^}|]+)[^}]*\}\}", r"\1:\2", s, flags=re.I)
    # Drop remaining templates (including any multiline ones)
    for _ in range(4):
        s = re.sub(r"\{\{[^{}]*\}\}", "", s, flags=re.S)
    # Turn <br> / <br/> / bulleted newlines into semicolons
    s = re.sub(r"<br\s*/?>", "; ", s, flags=re.I)
    s = re.sub(r"\n\s*\*+\s*", "; ", s)
    s = re.sub(r"<[^>]+>", " ", s)
    # Unwrap [[Target|Label]] -> Label and [[Label]] -> Label
    s = re.sub(r"\[\[(?:[^|\]]+\|)?([^\]]+)\]\]", r"\1", s)
    # Strip any leftover unclosed wiki syntax or parameter markers
    s = re.sub(r"\{\{|\}\}|\[\[|\]\]", "", s)
    s = s.replace("'''", "").replace("''", "")
    s = re.sub(r"\s*;\s*(?:;\s*)+", "; ", s)
    s = re.sub(r"\s+", " ", s).strip(" ;,.-|*")
    return s


def fetch_wikipedia_flag_details(titles: list[str]) -> dict[str, dict]:
    """Batch-fetch full flag visual descriptions and adoption dates from English Wikipedia 'Flag of X' articles."""
    unique_titles = list(dict.fromkeys(t.strip() for t in titles if t and t.strip()))
    results: dict[str, dict] = {}
    batch_size = 20

    for i in range(0, len(unique_titles), batch_size):
        batch = unique_titles[i : i + batch_size]
        params = urllib.parse.urlencode({
            "action": "query",
            "prop": "extracts|revisions",
            "exintro": "1",
            "explaintext": "1",
            "exsentences": "3",
            "exlimit": str(len(batch)),
            "rvprop": "content",
            "rvslots": "main",
            "rvsection": "0",
            "redirects": "1",
            "format": "json",
            "titles": "|".join(batch),
        })
        try:
            data = fetch_json(f"{WIKIPEDIA_API_URL}?{params}", timeout=30, retries=2)
        except Exception as exc:
            print(f"  [WARN] Wikipedia flag details batch {i // batch_size + 1} failed: {exc}")
            continue

        query = data.get("query", {})
        norm_map = {n["from"]: n["to"] for n in query.get("normalized", [])}
        redir_map = {r["from"]: r["to"] for r in query.get("redirects", [])}
        by_title: dict[str, dict] = {}

        for page in query.get("pages", {}).values():
            if "missing" in page:
                continue
            ptitle = page.get("title")
            if not ptitle:
                continue
            ext = (page.get("extract") or "").replace("\n", " ").strip()
            # Clean noisy foreign-script / IPA parentheticals for smooth middle-school reading
            ext = re.sub(r"\s*\([^)]*[/ˌˈː][^)]*\)", "", ext)
            ext = re.sub(r"\s*\([^)]{0,140}?(?:romanized:|lit\.|pronunciation:)[^)]*\)", "", ext)
            ext = re.sub(r"\s{2,}", " ", ext).strip()

            wtxt = (
                (page.get("revisions") or [{}])[0]
                .get("slots", {})
                .get("main", {})
                .get("*", "")
            )
            adopted = None
            design = None
            if wtxt:
                m_ad = re.search(r"^\|\s*adoption[ \t]*=[ \t]*(.*?)(?=\n\s*\||\n\}\}|\Z)", wtxt, re.I | re.M | re.S)
                if m_ad:
                    ad_clean = _clean_flag_wikitext(m_ad.group(1))
                    if ad_clean and len(ad_clean) >= 4 and "=" not in ad_clean and "|" not in ad_clean:
                        # Keep concise (1-2 clean milestones, never cut mid-word or mid-parenthesis!)
                        parts = [p.strip() for p in ad_clean.split(";") if p.strip()]
                        picked = parts[0]
                        if len(parts) > 1 and len(picked) + len(parts[1]) + 2 <= 95:
                            picked = f"{picked}; {parts[1]}"
                        if len(picked) > 95:
                            # Prefer trimming parenthetical footnotes cleanly
                            no_paren = re.sub(r"\s*\([^)]*\)", "", picked).strip()
                            picked = no_paren if 4 <= len(no_paren) <= 95 else picked[:92].rsplit(" ", 1)[0].rstrip(",;(")
                        adopted = picked
                m_des = re.search(r"^\|\s*design[ \t]*=[ \t]*(.*?)(?=\n\s*\||\n\}\}|\Z)", wtxt, re.I | re.M | re.S)
                if m_des:
                    des_clean = _clean_flag_wikitext(m_des.group(1))
                    if des_clean and len(des_clean) >= 12 and "=" not in des_clean:
                        design = des_clean

            # Fallback: extract adoption date from intro extract if infobox lacked |adoption=
            if not adopted and ext:
                m_ed = re.search(
                    r"(?:officially\s+|formally\s+|first\s+|re-?)?adopted(?:\s+on)?\s+((?:\d{1,2}\s+)?(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4}|(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}|\d{1,2}\s+(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}|in\s+\d{4})",
                    ext,
                    re.I,
                )
                if m_ed:
                    adopted = re.sub(r"^in\s+", "", m_ed.group(1).strip(), flags=re.I)

            # Build rich, complete visual description (combine infobox design if extract doesn't describe appearance)
            desc = ext
            if design and (not desc or len(desc) < 60 or not any(w in desc.lower() for w in ("stripe", "band", "field", "cross", "star", "circle", "disc", "triangle", "canton", "tricolour", "tricolor", "color", "colour", "red", "blue", "green", "yellow", "white", "black"))):
                design_sent = design if design.endswith(".") else f"{design}."
                desc = f"{design_sent} {desc}".strip() if desc else design_sent

            # Trim overly long extracts cleanly at sentence boundary (~380 chars max)
            if desc and len(desc) > 380:
                sents = re.split(r"(?<=[.!?])\s+", desc)
                trimmed = ""
                for sent in sents:
                    if len(trimmed) + len(sent) + 1 <= 380 or not trimmed:
                        trimmed = f"{trimmed} {sent}".strip()
                    else:
                        break
                desc = trimmed

            if desc or adopted:
                by_title[ptitle] = {
                    "description": desc,
                    "adopted": adopted,
                    "wikiUrl": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(ptitle.replace(' ', '_'))}",
                }

        for orig in batch:
            cur = norm_map.get(orig, orig)
            cur = redir_map.get(cur, cur)
            if cur in by_title:
                results[orig] = by_title[cur]
        time.sleep(0.12)
    return results


def parse_event_sort_year(year_str: Any) -> int:
    """Convert any historical year label ('c. 3200 BCE', '1914–1918', '1991') to a numeric start year for chronological sorting."""
    s = str(year_str or "").strip()
    if not s:
        return 9999
    m_million = re.search(r"(\d+(?:\.\d+)?)\s*million\s*bce", s, re.I)
    if m_million:
        return -int(float(m_million.group(1)) * 1_000_000)
    m_bce = re.search(r"(\d{1,5})\s*(?:bce|bc)\b", s, re.I)
    if m_bce:
        return -int(m_bce.group(1))
    m_yr = re.search(r"(\d{1,4})", s)
    if m_yr:
        return int(m_yr.group(1))
    if "ancient" in s.lower() or "prehistoric" in s.lower():
        return -5000
    return 9999


def sort_events_chronologically(events: list[dict]) -> list[dict]:
    """Guarantee strict ascending chronological order (oldest -> newest) for all historical event timelines."""
    return sorted(events, key=lambda ev: parse_event_sort_year(ev.get("year")))


def extract_dated_history_events(
    name: str,
    wiki_extract: str | None,
    history_extract: str | None,
    founded_year: str | None,
) -> list[dict]:
    """Extract real, specific, dated historical events from Wikipedia text (never lazy generic boilerplate!)."""
    combined = " ".join(x for x in (history_extract, wiki_extract) if x).strip()
    events: list[dict] = []
    seen_years: set[int] = set()

    if combined:
        # Split into clean sentences
        sents = re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", combined))
        for sent in sents:
            sent = sent.strip()
            if len(sent) < 40 or len(sent) > 360:
                continue
            # Skip population/census/area-only sentences
            low = sent.lower()
            if any(skip in low for skip in ("census", "estimated population", "total area of", "square kilometres", "square miles", "gdp", "per capita", "coordinates")):
                continue
            # Find concrete year(s) mentioned in this sentence
            m_bce = re.search(r"\b(\d{1,4}\s*BCE)\b", sent, re.I)
            m_yr = re.search(r"\b(1[0-9]{3}|20[0-2][0-9]|[5-9]\d{2})\b", sent)
            if not m_bce and not m_yr:
                continue
            yr_label = m_bce.group(1) if m_bce else m_yr.group(1)
            yr_num = parse_event_sort_year(yr_label)
            if yr_num in seen_years or yr_num > 2026:
                continue
            seen_years.add(yr_num)

            # Derive a crisp, informative title based on the sentence's specific milestone
            if any(w in low for w in ("independ", "sovereign", "republic", "self-govern", "autonom")):
                title = f"Independence & Self-Governance ({yr_label})"
            elif any(w in low for w in ("discover", "sighted", "explored", "landed", "arrived", "expedition")):
                title = f"Discovery & Early Voyages ({yr_label})"
            elif any(w in low for w in ("settled", "founded", "colon", "established", "settlement")):
                title = f"Settlement & Founding ({yr_label})"
            elif any(w in low for w in ("treaty", "ceded", "transferred", "annex", "claimed", "protectorate", "territory", "department", "overseas")):
                title = f"Territorial Status & Treaty ({yr_label})"
            elif any(w in low for w in ("war", "battle", "invasion", "occupied", "liberat", "revolt", "uprising", "revolution")):
                title = f"Conflict & Turning Point ({yr_label})"
            elif any(w in low for w in ("abolish", "emancipat", "constitution", "referendum", "vote", "parliament", "election")):
                title = f"Constitutional & Civic Milestone ({yr_label})"
            elif any(w in low for w in ("volcan", "earthquake", "hurricane", "cyclone", "eruption")):
                title = f"Major Natural Event ({yr_label})"
            else:
                title = f"Historical Milestone ({yr_label})"

            events.append({"year": yr_label, "title": title, "summary": sent})
            if len(events) >= 4:
                break

    if not events and founded_year:
        events.append({
            "year": founded_year,
            "title": f"Modern Constitutional & Territorial Status ({founded_year})",
            "summary": f"{name} established its modern administrative and political status around {founded_year}.",
        })

    return sort_events_chronologically(events)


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
    iso3: str,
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
    history_extract: str | None,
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
            + (f"Its modern administrative or statehood status dates to {founded_year}." if founded_year else "")
        ).strip()

    # Country-specific way-of-life tidbits crafted from real geographic & civic data
    # (never generic 'proudly multilingual' or boilerplate language-list filler!)
    tidbits: list[str] = []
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
    if not tidbits:
        tidbits.append(f"{name} is located in {subregion or region}, with its unique landscapes shaped by local climate and geography.")

    # Country-specific, strictly chronological historical events (curated -> real Wikipedia dated sentences!)
    if iso3 in COUNTRY_HISTORIES:
        major_events = sort_events_chronologically(list(COUNTRY_HISTORIES[iso3]))
    else:
        major_events = extract_dated_history_events(
            name=name,
            wiki_extract=wiki_extract,
            history_extract=history_extract,
            founded_year=founded_year,
        )

    # Specific inventions & named inventors — ONLY include verified country-specific inventions
    # (never falsely attribute a neighboring country's invention like Sweden's Bluetooth to Jersey!)
    if iso3 in COUNTRY_INVENTIONS:
        inventions = [
            {"name": inv["name"], "year": inv["year"], "note": inv["note"], "_wiki": inv.get("wiki")}
            for inv in COUNTRY_INVENTIONS[iso3]
        ]
    else:
        inventions = []

    # Specific named famous people (every single country & territory covered!)
    famous_people = [
        {"name": p["name"], "role": p.get("role", ""), "note": p.get("note", ""), "_wiki": p.get("wiki")}
        for p in FAMOUS_PEOPLE_EXTRA.get(iso3, [])
    ]

    return {
        "foundingHistory": build_founding_milestones(iso3, name, major_events, founded_year),
        "wayOfLifeTidbits": tidbits[:4],
        "majorEvents": major_events,
        "famousPeople": famous_people,
        "famousInventions": inventions,
        "culturalItemsAndFoods": sub_cult["culturalItemsAndFoods"],
    }


def fetch_exchange_rates_usd() -> tuple[dict[str, float], str | None]:
    """Fetch live USD exchange rates for ~166 world currencies (free, zero-auth Open ER API)."""
    try:
        data = fetch_json(EXCHANGE_RATES_URL, timeout=20, retries=2)
        rates = data.get("rates") or {}
        updated = data.get("time_last_update_utc") or None
        return {k.upper(): float(v) for k, v in rates.items() if isinstance(v, (int, float))}, updated
    except Exception as exc:
        print(f"  [WARN] Live exchange rates fetch failed ({exc}); using cached/fallback rates.")
        return {}, None


def resolve_single_person_wiki_title(name: str, explicit_wiki: str | None = None) -> str:
    """Return Wikipedia article title for a single famous person's portrait lookup."""
    if explicit_wiki:
        return explicit_wiki
    clean_name = (name or "").strip()
    if clean_name in CURATED_PERSON_WIKI_OVERRIDES:
        return CURATED_PERSON_WIKI_OVERRIDES[clean_name]
    # Strip trailing parentheticals like 'Rainis (Jānis Pliekšāns)' -> 'Rainis'
    base = re.sub(r"\s*\([^)]*\)", "", clean_name).strip()
    if base in CURATED_PERSON_WIKI_OVERRIDES:
        return CURATED_PERSON_WIKI_OVERRIDES[base]
    return base or clean_name


def resolve_person_wiki_titles(person: dict) -> list[tuple[str, str]]:
    """Return [(display_name, wiki_title), ...] supporting BOTH single people and 'A & B' pairs!"""
    explicit = person.get("_wiki") or person.get("wiki")
    name = (person.get("name") or "").strip()
    if not explicit and " & " in name and name not in CURATED_PERSON_WIKI_OVERRIDES:
        parts = [p.strip() for p in name.split(" & ", 1)]
        return [(p, resolve_single_person_wiki_title(p)) for p in parts if p]
    return [(name, resolve_single_person_wiki_title(name, explicit))]


def resolve_person_wiki_title(person: dict) -> str:
    """Return primary Wikipedia article title for a famous person's portrait lookup."""
    pairs = resolve_person_wiki_titles(person)
    return pairs[0][1] if pairs else (person.get("name") or "")


def fetch_cldr_spoken_languages() -> tuple[dict[str, dict], dict[str, str]]:
    """Fetch Unicode CLDR territoryInfo (real spoken languages + % speakers) and English language names."""
    try:
        tinfo = fetch_json(CLDR_TERRITORY_INFO_URL, timeout=30)["supplemental"]["territoryInfo"]
        lnames = fetch_json(CLDR_LANG_NAMES_URL, timeout=30)["main"]["en"]["localeDisplayNames"]["languages"]
        return tinfo, lnames
    except Exception as exc:
        print(f"  [WARN] Unicode CLDR fetch failed ({exc}); using official + heritage languages.")
        return {}, {}


def normalize_cldr_lang_name(code: str, cldr_names: dict[str, str]) -> str | None:
    """Resolve a CLDR language code (e.g. 'ltg', 'zh_Hant', 'ru') to a clean English language name."""
    # Ignore artificial/constructed or script-duplicate noise in CLDR (e.g. 'io', 'jbo', 'und')
    base = code.split("_")[0].split("-")[0]
    if base in ("io", "jbo", "und", "mul", "zxx", "eo", "ia", "vo", "pi"):
        return None
    raw = cldr_names.get(code) or cldr_names.get(base)
    if not raw:
        return None
    # Clean script suffix in CLDR display names like "Chinese (Simplified)" -> "Chinese"
    clean = CLDR_NAME_NORMALIZE.get(raw, raw)
    if clean in CLDR_NAME_NORMALIZE:
        clean = CLDR_NAME_NORMALIZE[clean]
    return clean


def build_country_spoken_languages(
    iso3: str,
    iso2: str,
    official_langs: list[str],
    cldr_tinfo: dict[str, dict],
    cldr_names: dict[str, str],
) -> list[dict]:
    """Merge official languages + Unicode CLDR real spoken languages (% speakers) + heritage/indigenous languages.

    Returns ordered list of {'name': str, 'status': str, 'percent': float|None, 'cldrCode': str|None}.
    """
    entries: dict[str, dict] = {}
    official_low = {l.lower() for l in (official_langs or [])}

    # 1. Start with official languages from world-countries
    for lang in official_langs or []:
        entries[lang.lower()] = {
            "name": lang,
            "status": "Official",
            "percent": None,
            "cldrCode": None,
            "priority": 0,
        }

    # 2. Enrich with Unicode CLDR territoryInfo spoken population percentages
    t_rec = cldr_tinfo.get((iso2 or "").upper(), {})
    lang_pops = t_rec.get("languagePopulation") or {}
    for code, meta in lang_pops.items():
        if not isinstance(meta, dict):
            continue
        name = normalize_cldr_lang_name(code, cldr_names)
        if not name:
            continue
        try:
            pct = float(meta.get("_populationPercent", 0))
        except (ValueError, TypeError):
            pct = 0.0
        off_status = meta.get("_officialStatus", "")

        # Keep if official, regional official, OR spoken by >= 1.0% of the population
        if not off_status and pct < 1.0 and name.lower() not in official_low:
            continue

        if off_status in ("official", "de_facto_official"):
            status_label = "Official"
            prio = 0
        elif off_status == "official_regional":
            status_label = "Regional Official"
            prio = 1
        elif pct >= 15.0:
            status_label = "Widely spoken"
            prio = 2
        else:
            status_label = "Spoken"
            prio = 3

        key = name.lower()
        rounded_pct = round(pct, 1) if pct >= 1.0 else (round(pct, 2) if pct > 0 else None)
        if key in entries:
            # Keep higher percentage if multiple script variants map to same language (e.g. zh_Hans / zh_Hant)
            prev_pct = entries[key].get("percent") or 0
            if rounded_pct and rounded_pct > prev_pct:
                entries[key]["percent"] = rounded_pct
            if not entries[key].get("cldrCode"):
                entries[key]["cldrCode"] = code.split("_")[0]
            if prio < entries[key]["priority"]:
                entries[key]["priority"] = prio
                entries[key]["status"] = status_label
        else:
            entries[key] = {
                "name": name,
                "status": status_label,
                "percent": rounded_pct,
                "cldrCode": code.split("_")[0],
                "priority": prio,
            }

    # 3. Guarantee key indigenous, regional, and historical languages (e.g. Livonian & Latgalian in Latvia!)
    for h_name, h_status in HERITAGE_SPOKEN_LANGUAGES.get(iso3, []):
        key = h_name.lower()
        if key not in entries:
            entries[key] = {
                "name": h_name,
                "status": h_status,
                "percent": None,
                "cldrCode": None,
                "priority": 2 if "Official" in h_status or "Widely" in h_status else 4,
            }
        elif entries[key]["status"] == "Spoken" and h_status:
            entries[key]["status"] = h_status

    if not entries:
        return [{"name": "Local & Regional Languages", "status": "Spoken", "percent": None}]

    # Sort: Official first (highest % first), then Regional Official, then widely spoken by %, then heritage
    ordered = sorted(
        entries.values(),
        key=lambda x: (x["priority"], -(x["percent"] or 0.0), x["name"]),
    )
    # Keep up to 14 top languages per country so ultra-diverse nations remain scannable yet deeply rich
    return [
        {
            "name": x["name"],
            "status": x["status"],
            "percent": x["percent"],
        }
        for x in ordered[:14]
    ]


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

    print("[2/7] Fetching canonical country catalog (world-countries@5) & Unicode CLDR spoken languages...")
    wc_raw = fetch_json(WORLD_COUNTRIES_URL, timeout=30)
    cldr_tinfo, cldr_lang_names = fetch_cldr_spoken_languages()
    print(f"  Loaded {len(wc_raw)} countries & {len(cldr_tinfo)} CLDR spoken-language profiles.")

    print("[3/7] Fetching live World Bank Population, GDP, PPP Buying Power & Exchange Rates...")
    wb_pop, wb_pop_updated = fetch_world_bank_indicator(WB_POP_URL)
    wb_gdp, wb_gdp_updated = fetch_world_bank_indicator(WB_GDP_URL)
    wb_gdp_pc, _ = fetch_world_bank_indicator(WB_GDP_PC_URL)
    wb_gdp_ppp_pc, _ = fetch_world_bank_indicator(WB_GDP_PPP_PC_URL)
    fx_rates, fx_updated = fetch_exchange_rates_usd()
    print(
        f"  World Bank records: pop={len(wb_pop)}, gdp={len(wb_gdp)}, gdp_pc={len(wb_gdp_pc)}, "
        f"ppp_pc={len(wb_gdp_ppp_pc)} | Live FX rates: {len(fx_rates)} currencies (updated {wb_pop_updated})."
    )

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
        currs_dict = c.get("currencies") or {}
        currs = [
            f"{v.get('name', k)} ({v.get('symbol')})" if v.get("symbol") else v.get("name", k)
            for k, v in currs_dict.items()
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
            "currenciesRaw": currs_dict,
            "tldRaw": c.get("tld") or [],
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
            "currenciesRaw": {},
            "tldRaw": [],
            "independent": False,
            "unMember": False,
            "flagSvg": sp["flagSvg"],
            "flagEmoji": sp["flagEmoji"],
            "flagDescription": sp["flagDescription"],
            "topoName": sp["topoName"],
            "special": sp,
        })

    # Collect all Wikipedia titles needed for photos (biomes, country-specific biomes, animals,
    # capitals, largest cities, inventions, cultural items & national foods, and country fallbacks)
    print("[6/7] Batch-fetching verified Wikimedia Commons photos, language audio & summaries...")
    photo_titles: list[str] = []
    for b in BIOMES.values():
        photo_titles.append(b["wiki"])
    for a in ANIMALS.values():
        photo_titles.append(a["wiki"])

    # Gather country-specific biome landscape Wikipedia titles
    for biome_map in COUNTRY_BIOME_PHOTOS.values():
        for wiki_t, _loc in biome_map.values():
            photo_titles.append(wiki_t)

    # Gather Wikipedia photo titles for all curated & subregional inventions, cultural items,
    # famous people portraits (ALL 254 entities!), and local currency banknotes/coins
    for cur_doc in CURATED_COUNTRIES.values():
        for p in cur_doc.get("famousPeople", []):
            for _dn, wt in resolve_person_wiki_titles(p):
                photo_titles.append(wt)
        for inv in cur_doc.get("famousInventions", []):
            photo_titles.append(resolve_media_wiki_title(inv["name"]))
        for item in cur_doc.get("culturalItemsAndFoods", []):
            photo_titles.append(resolve_media_wiki_title(item["name"]))
    for people_list in FAMOUS_PEOPLE_EXTRA.values():
        for p in people_list:
            for _dn, wt in resolve_person_wiki_titles(p):
                photo_titles.append(wt)
    for curr_wiki in CURRENCY_WIKI_PHOTOS.values():
        photo_titles.append(curr_wiki)
    for auto_doc in AUTOMOTIVE_INDUSTRY.values():
        for car in auto_doc.get("cars", []):
            if car.get("wikiTitle"):
                photo_titles.append(car["wikiTitle"])
    for tv_list in CHILDRENS_TV.values():
        for show in tv_list:
            if show.get("wikiTitle"):
                photo_titles.append(show["wikiTitle"])
    for _needle, hist_wiki in HISTORICAL_EVENT_WIKI_RULES:
        photo_titles.append(hist_wiki)
    for override_wiki in MEDIA_PHOTO_OVERRIDES.values():
        photo_titles.append(override_wiki)
    for inv_list in COUNTRY_INVENTIONS.values():
        for inv in inv_list:
            photo_titles.append(inv.get("wiki") or resolve_media_wiki_title(inv["name"]))
    for split_list in INVENTION_SPLITS.values():
        for inv in split_list:
            if inv.get("wiki"):
                photo_titles.append(inv["wiki"])
    for dish_list in COUNTRY_FOODS.values():
        for dish in dish_list:
            if dish.get("wiki"):
                photo_titles.append(dish["wiki"])
    for trad_list in COUNTRY_TRADITIONS.values():
        for trad in trad_list:
            if trad.get("wiki"):
                photo_titles.append(trad["wiki"])
    for sub_doc in SUBREGION_CULTURE_FALLBACKS.values():
        for inv in sub_doc.get("inventions", []):
            photo_titles.append(resolve_media_wiki_title(inv["name"]))
        for item in sub_doc.get("culturalItemsAndFoods", []):
            photo_titles.append(resolve_media_wiki_title(item["name"]))

    FLAG_WIKI_OVERRIDES: dict[str, str] = {
        "ATA": "Flags of Antarctica",
        "BES": "Flag of the Netherlands",
        "BVT": "Flag of Norway",
        "HMD": "Flag of Australia",
        "UMI": "Flag of the United States",
        "SJM": "Flag of Norway",
        "SHN": "Flag of Saint Helena",
        "ESH": "Flag of the Sahrawi Arab Democratic Republic",
        "COD": "Flag of the Democratic Republic of the Congo",
        "COG": "Flag of the Republic of the Congo",
        "CZE": "Flag of the Czech Republic",
        "GEO": "Flag of Georgia (country)",
        "MAF": "Flag of France",
        "MYT": "Flag of France",
        "REU": "Flag of France",
        "GLP": "Flag of France",
        "MTQ": "Flag of Martinique",
        "BLM": "Flag of France",
        "ATF": "Flag of the French Southern and Antarctic Lands",
        "SGS": "Flag of South Georgia and the South Sandwich Islands",
        "IOT": "Flag of the British Indian Ocean Territory",
        "CCK": "Flag of the Cocos (Keeling) Islands",
        "CXR": "Flag of Christmas Island",
        "PCN": "Flag of the Pitcairn Islands",
        "SPM": "Flag of Saint Pierre and Miquelon",
        "WLF": "Flag of Wallis and Futuna",
        "VIR": "Flag of the United States Virgin Islands",
        "VGB": "Flag of the British Virgin Islands",
        "TCA": "Flag of the Turks and Caicos Islands",
        "CYM": "Flag of the Cayman Islands",
        "FLK": "Flag of the Falkland Islands",
        "FRO": "Flag of the Faroe Islands",
        "ALA": "Flag of Åland",
        "MNP": "Flag of the Northern Mariana Islands",
        "MHL": "Flag of the Marshall Islands",
        "FSM": "Flag of the Federated States of Micronesia",
        "SLB": "Flag of the Solomon Islands",
        "COK": "Flag of the Cook Islands",
        "NFK": "Flag of Norfolk Island",
        "GUM": "Flag of Guam",
        "ASM": "Flag of American Samoa",
        "PYF": "Flag of French Polynesia",
        "NCL": "Flags of New Caledonia",
        "TKL": "Flag of Tokelau",
        "SML": "Flag of Somaliland",
        "NCY": "Flag of Northern Cyprus",
        "CRM": "Flag of Crimea",
        "PMR": "Flag of Transnistria",
    }

    extract_titles: list[str] = []
    history_wiki_map: dict[str, str] = {}
    flag_wiki_map: dict[str, str] = {}
    country_wiki_title_map: dict[str, str] = {}
    cap_wiki_map: dict[str, str] = {}
    lg_wiki_map: dict[str, str] = {}
    spoken_langs_by_iso3: dict[str, list[dict]] = {}
    all_spoken_lang_names: dict[str, str] = {}  # lang_name -> region hint

    for ent in entities:
        iso3 = ent["iso3"]
        cur = CURATED_COUNTRIES.get(iso3, {})
        wd = wd_data.get(iso3, {})
        wiki_country = wd.get("enWikiTitle") or ent["name"]
        country_wiki_title_map[iso3] = wiki_country
        photo_titles.append(wiki_country)
        flag_wiki_map[iso3] = FLAG_WIKI_OVERRIDES.get(iso3) or f"Flag of {ent['name']}"

        # For countries without explicit curated biome photos, also fetch in-country nature pages
        if iso3 not in COUNTRY_BIOME_PHOTOS:
            photo_titles.append(f"Geography of {ent['name']}")
            photo_titles.append(f"Wildlife of {ent['name']}")

        # Compute real spoken languages (official + Unicode CLDR + indigenous/regional heritage)
        spoken = build_country_spoken_languages(
            iso3=iso3,
            iso2=ent["iso2"],
            official_langs=ent["languages"],
            cldr_tinfo=cldr_tinfo,
            cldr_names=cldr_lang_names,
        )
        spoken_langs_by_iso3[iso3] = spoken
        for sp_lang in spoken:
            all_spoken_lang_names.setdefault(sp_lang["name"], ent["region"])

        cap_name = ent["capital"]
        lg_name = cur.get("largestCity") or NON_CAPITAL_LARGEST_CITIES.get(iso3) or cap_name or ent["name"]
        same_as_cap_pre = (cap_name or ent["name"]).lower().strip() == (lg_name or ent["name"]).lower().strip()

        cap_wiki = (
            CAPITAL_PHOTO_WIKI_OVERRIDES.get(iso3)
            or cur.get("capitalWiki")
            or CITY_WIKI_DISAMBIG.get(cap_name, cap_name)
            or wiki_country
        )
        if same_as_cap_pre and iso3 in ICONIC_VIEWS:
            lg_wiki = ICONIC_VIEWS[iso3][0]
        elif cur.get("largestCityWiki"):
            lg_wiki = cur["largestCityWiki"]
        elif lg_name and lg_name.lower() != (cap_name or "").lower():
            lg_wiki = CITY_WIKI_DISAMBIG.get(lg_name, lg_name)
        else:
            lg_wiki = wiki_country

        cap_wiki_map[iso3] = cap_wiki
        lg_wiki_map[iso3] = lg_wiki
        photo_titles.append(cap_wiki)
        photo_titles.append(lg_wiki)

        # Always fetch Wikipedia intro extract for every country's Overview card
        extract_titles.append(wiki_country)
        if iso3 not in CURATED_COUNTRIES and iso3 not in COUNTRY_HISTORIES:
            h_title = f"History of {ent['name']}"
            history_wiki_map[iso3] = h_title
            extract_titles.append(h_title)

        # Collect any currency article title not already in CURRENCY_WIKI_PHOTOS
        for c_code, c_meta in (ent.get("currenciesRaw") or {}).items():
            if c_code.upper() not in CURRENCY_WIKI_PHOTOS and c_meta.get("name"):
                photo_titles.append(c_meta["name"])

    wiki_photos = fetch_wikipedia_pageimages(photo_titles, thumb_size=800)
    wiki_extracts = fetch_wikipedia_extracts(extract_titles, sentences=5)
    wiki_flags = fetch_wikipedia_flag_details(list(flag_wiki_map.values()))

    # Auto-discover additional native spoken audio recordings for ALL spoken languages without curated UDHR audio
    lang_wiki_needed: list[str] = []
    for lang_name in all_spoken_lang_names:
        linfo = LANGUAGES_CATALOG.get(lang_name)
        if linfo:
            if not linfo.get("commonsAudio") and not linfo.get("isSign") and linfo.get("wiki"):
                lang_wiki_needed.append(linfo["wiki"])
        else:
            lang_wiki_needed.append(f"{lang_name} language")
    discovered_lang_audio = fetch_wikipedia_language_audio(lang_wiki_needed)
    print(
        f"  Verified Wikimedia photos: {len(wiki_photos)} | Summaries: {len(wiki_extracts)} | "
        f"Spoken languages indexed: {len(all_spoken_lang_names)} | Discovered audio files: {len(discovered_lang_audio)}."
    )

    # Build shared-media.json for biomes, wild animals, ALL spoken languages, international organizations, and world currencies
    shared_media = {
        "generatedAt": now_iso,
        "biomes": {},
        "animals": {},
        "languages": {},
        "organizations": {},
        "currencies": {},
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

    # Include every catalog language + every dynamically discovered CLDR spoken language
    combined_lang_names = set(LANGUAGES_CATALOG.keys()) | set(all_spoken_lang_names.keys())
    # Batch-verify ALL language audio & national anthem audio on Wikimedia Commons
    # and resolve them to cross-browser MP3 / verified direct stream URLs!
    all_audio_file_titles: list[str] = []
    for lang_name in sorted(combined_lang_names):
        linfo = LANGUAGES_CATALOG.get(lang_name)
        af = (linfo.get("commonsAudio") or discovered_lang_audio.get(linfo.get("wiki") or lang_name)) if linfo else discovered_lang_audio.get(f"{lang_name} language")
        if af:
            all_audio_file_titles.append(af)
    for sp_anth in SPECIAL_ANTHEMS.values():
        ft = extract_commons_file_title(sp_anth.get("audioUrl"))
        if ft:
            all_audio_file_titles.append(ft)
    for ent in entities:
        iso3_a = ent["iso3"]
        wd_a = wd_data.get(iso3_a, {})
        prev_a = existing_countries.get(iso3_a, {})
        for raw_u in (wd_a.get("anthemAudio"), prev_a.get("nationalAnthem", {}).get("audioUrl")):
            ft = extract_commons_file_title(raw_u)
            if ft:
                all_audio_file_titles.append(ft)
    all_audio_file_titles.append("File:La Marseillaise.ogg")
    verified_audio_map = fetch_commons_playable_audio(all_audio_file_titles)
    print(f"  Verified cross-browser playable Commons audio streams: {len(verified_audio_map)}")

    for lang_name in sorted(combined_lang_names):
        linfo = LANGUAGES_CATALOG.get(lang_name)
        if linfo:
            wiki_t = linfo.get("wiki") or lang_name
            audio_file = linfo.get("commonsAudio") or discovered_lang_audio.get(wiki_t)
            family = linfo["family"]
            bcp47 = linfo.get("bcp47")
            is_sign = bool(linfo.get("isSign"))
            greeting = linfo.get("greeting")
            meaning = linfo.get("meaning")
        else:
            wiki_t = f"{lang_name} language"
            audio_file = discovered_lang_audio.get(wiki_t)
            family = infer_language_family(lang_name, all_spoken_lang_names.get(lang_name, ""))
            bcp47 = None
            is_sign = "sign language" in lang_name.lower()
            greeting = None
            meaning = None
        if audio_file and audio_file in verified_audio_map:
            audio_url, audio_page_url = verified_audio_map[audio_file]
        else:
            audio_url, audio_page_url = (None, None)
        shared_media["languages"][lang_name] = {
            "name": lang_name,
            "family": family,
            "bcp47": bcp47,
            "isSign": is_sign,
            "greeting": greeting,
            "meaning": meaning,
            "audioUrl": audio_url,
            "audioPageUrl": audio_page_url,
            "wikiUrl": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(wiki_t.replace(' ', '_'))}",
        }
    org_logo_urls = fetch_wikipedia_file_thumbs(list(ORG_LOGO_FILES.values()), width=160)
    for oid, oinfo in INTERNATIONAL_ORGS.items():
        logo_file = ORG_LOGO_FILES.get(oid)
        shared_media["organizations"][oid] = {
            "id": oid,
            "shortName": oinfo["shortName"],
            "fullName": oinfo["fullName"],
            "category": oinfo["category"],
            "explanation": oinfo["explanation"],
            "logoUrl": org_logo_urls.get(logo_file) if logo_file else None,
        }

    # Build shared world currencies catalog (live USD rates + verified Wikimedia Commons banknote/coin photos)
    all_currency_meta: dict[str, tuple[str, str]] = {}
    for ent in entities:
        iso3_c = ent["iso3"]
        if iso3_c in SPECIAL_ENTITY_CURRENCY:
            cc, cname, csym = SPECIAL_ENTITY_CURRENCY[iso3_c]
            all_currency_meta.setdefault(cc, (cname, csym))
        for cc, cm in (ent.get("currenciesRaw") or {}).items():
            all_currency_meta.setdefault(cc.upper(), (cm.get("name") or cc.upper(), cm.get("symbol") or ""))

    currency_commons_urls = fetch_wikipedia_file_thumbs(list(CURRENCY_COMMONS_FILES.values()), width=800)
    tv_commons_files = [
        show["commonsFile"]
        for shows in CHILDRENS_TV.values()
        for show in shows
        if show.get("commonsFile")
    ]
    tv_commons_urls = fetch_wikipedia_file_thumbs(tv_commons_files, width=800)
    media_commons_urls = fetch_wikipedia_file_thumbs(list(MEDIA_COMMONS_FILES.values()), width=800)
    person_commons_urls = fetch_wikipedia_file_thumbs(list(PERSON_COMMONS_FILES.values()), width=600)
    city_commons_urls = fetch_wikipedia_file_thumbs(
        list(CAPITAL_COMMONS_FILES.values()) + list(ICONIC_VIEW_COMMONS_FILES.values()),
        width=800,
    )
    for cc, (cname, csym) in sorted(all_currency_meta.items()):
        c_wiki = CURRENCY_WIKI_PHOTOS.get(cc) or cname
        c_ph = wiki_photos.get(c_wiki) or wiki_photos.get(cname) or {}
        commons_file = CURRENCY_COMMONS_FILES.get(cc)
        commons_url = currency_commons_urls.get(commons_file) if commons_file else None
        final_photo_url = commons_url or c_ph.get("url")
        final_source_url = (
            f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(commons_file.replace(' ', '_'))}"
            if commons_url and commons_file
            else (c_ph.get("sourceUrl") or f"https://en.wikipedia.org/wiki/{urllib.parse.quote(c_wiki.replace(' ', '_'))}")
        )
        shared_media["currencies"][cc] = {
            "code": cc,
            "name": cname,
            "symbol": csym,
            "usdRate": fx_rates.get(cc),
            "rateUpdatedAt": fx_updated,
            "photoUrl": final_photo_url,
            "sourceUrl": final_source_url,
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

        # French overseas departments & regions (technically part of France, separated on the map for clarity!)
        french_dom = iso3 in ("GUF", "GLP", "MTQ", "REU", "MYT")
        sovereign_parent = (
            {"iso3": "FRA", "name": "France", "label": "Overseas Region of France"}
            if french_dom
            else None
        )

        # Head of State & Head of Government (Live Wikidata -> special -> sovereign parent -> previous)
        def _clean_leader(val: str | None) -> str | None:
            if not val:
                return None
            low_v = val.lower()
            if "updating on next wikidata sync" in low_v or "local government / partner sovereign" in low_v:
                return None
            return val

        TERRITORY_SOVEREIGN_ISO3: dict[str, str] = {
            "PRI": "USA", "GUM": "USA", "ASM": "USA", "MNP": "USA", "VIR": "USA", "UMI": "USA",
            "HKG": "CHN", "MAC": "CHN",
            "AIA": "GBR", "VGB": "GBR", "SHN": "GBR", "IOT": "GBR", "SGS": "GBR",
            "CXR": "AUS", "HMD": "AUS", "NFK": "AUS",
            "ATF": "FRA", "BLM": "FRA", "MAF": "FRA", "NCL": "FRA", "PYF": "FRA", "SPM": "FRA", "WLF": "FRA",
            "GUF": "FRA", "GLP": "FRA", "MTQ": "FRA", "REU": "FRA", "MYT": "FRA",
            "BES": "NLD",
            "BVT": "NOR", "SJM": "NOR",
            "ALA": "FIN",
        }

        hos_name = (
            _clean_leader(wd.get("headOfState"))
            or _clean_leader(sp.get("headOfState") if sp else None)
            or _clean_leader(prev.get("headOfState", {}).get("name"))
        )
        hog_name = _clean_leader(wd.get("headOfGov")) or _clean_leader(prev.get("headOfState", {}).get("headOfGovernment"))

        if iso3 == "ATA":
            hos_name = "None (Governed cooperatively by Antarctic Treaty Consultative Parties)"
            hog_name = None
        elif iso3 in TERRITORY_SOVEREIGN_ISO3 and not hos_name:
            parent_iso = TERRITORY_SOVEREIGN_ISO3[iso3]
            parent_hos = _clean_leader(wd_data.get(parent_iso, {}).get("headOfState")) or _clean_leader(
                existing_countries.get(parent_iso, {}).get("headOfState", {}).get("name")
            )
            if parent_hos:
                hos_name = parent_hos
        elif not hos_name and hog_name:
            # During temporary presidential transitions where Wikidata P35 is blank but P6 is live
            hos_name = hog_name
            hog_name = None
        elif not hos_name:
            hos_name = "Local Government" if not ent["independent"] else "Acting National Leadership"
        if hog_name and hos_name and hog_name.lower() == hos_name.lower():
            hog_name = None

        # System of government + kid-friendly explanation
        gov_sys, gov_expl = normalize_and_explain_government(
            raw_system=wd.get("govSystem") or prev.get("government", {}).get("system"),
            override_system=cur.get("govSystem"),
            override_explanation=cur.get("govExplanation"),
        )
        if french_dom:
            gov_sys = "Overseas Department & Region of France"
            gov_expl = (
                f"{ent['name']} is an integral overseas department and region of France—meaning its people are French "
                f"and European Union citizens who vote in French national elections and use the Euro, while an elected "
                f"local assembly manages regional schools, transport, and daily life far from mainland Europe."
            )
        elif not ent["independent"] and iso3 not in CURATED_COUNTRIES and iso3 not in LIMITED_RECOGNITION and not wd.get("govSystem"):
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

        # Capital & Largest City + Verified Wikimedia Photos (never reuse SVG flags as city/landmark photos!)
        def is_clean_photo(ph: Any) -> bool:
            if not isinstance(ph, dict) or not ph.get("url"):
                return False
            low_u = ph["url"].lower()
            return not any(b in low_u for b in (".svg", "flag_of_", "coat_of_arms", "emblem_of_", "seal_of_"))

        cap_name = ent["capital"] or ("None (Research Stations)" if iso3 == "ATA" else ent["name"])
        lg_name = cur.get("largestCity") or NON_CAPITAL_LARGEST_CITIES.get(iso3) or cap_name
        same_as_cap = cap_name.lower().strip() == lg_name.lower().strip()

        cap_wiki = cap_wiki_map[iso3]
        lg_wiki = lg_wiki_map[iso3]
        country_wiki = country_wiki_title_map[iso3]

        prev_cap_ph = prev.get("capital", {}).get("photo")
        cap_cf = CAPITAL_COMMONS_FILES.get(iso3)
        if cap_cf and city_commons_urls.get(cap_cf):
            cap_ph = {
                "url": city_commons_urls[cap_cf],
                "sourceUrl": f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(cap_cf.replace(' ', '_'))}",
            }
        else:
            cap_ph = (
                wiki_photos.get(cap_wiki)
                or wiki_photos.get(country_wiki)
                or (prev_cap_ph if is_clean_photo(prev_cap_ph) else None)
            )

        iconic_entry = ICONIC_VIEWS.get(iso3) if same_as_cap else None
        lg_cf = ICONIC_VIEW_COMMONS_FILES.get(iso3)
        if lg_cf and city_commons_urls.get(lg_cf):
            lg_ph = {
                "url": city_commons_urls[lg_cf],
                "sourceUrl": f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(lg_cf.replace(' ', '_'))}",
            }
        else:
            lg_ph = wiki_photos.get(lg_wiki) or wiki_photos.get(country_wiki)

        # If iconic view page lacked a clean photo (or matched the capital photo),
        # try an unused curated in-country biome photo instead of duplicating the capital photo!
        cap_norm_url = (cap_ph.get("url") or "").split("?")[0] if isinstance(cap_ph, dict) else ""
        lg_norm_url = (lg_ph.get("url") or "").split("?")[0] if isinstance(lg_ph, dict) else ""
        if same_as_cap and (not is_clean_photo(lg_ph) or (cap_norm_url and lg_norm_url == cap_norm_url)):
            lg_ph = None
            for _b_id, (b_wiki_t, _b_loc) in COUNTRY_BIOME_PHOTOS.get(iso3, {}).items():
                cand_ph = wiki_photos.get(b_wiki_t)
                cand_norm = (cand_ph.get("url") or "").split("?")[0] if isinstance(cand_ph, dict) else ""
                if is_clean_photo(cand_ph) and cand_norm != cap_norm_url:
                    lg_ph = cand_ph
                    break
        if not is_clean_photo(cap_ph) and is_clean_photo(lg_ph):
            cap_ph = lg_ph
            lg_ph = None

        cap_photo_obj = {
            "url": cap_ph.get("url") if isinstance(cap_ph, dict) else None,
            "caption": f"{cap_name} — Capital of {ent['name']}" if not same_as_cap else f"{cap_name} — Capital & Largest City of {ent['name']}",
            "sourceUrl": cap_ph.get("sourceUrl") if isinstance(cap_ph, dict) else f"https://en.wikipedia.org/wiki/{urllib.parse.quote(cap_wiki.replace(' ', '_'))}",
            "attribution": "Wikimedia Commons",
        }
        if same_as_cap:
            iv_title = iconic_entry[1] if iconic_entry else (lg_wiki if lg_wiki != cap_wiki else f"Scenic View of {ent['name']}")
            iv_desc = iconic_entry[2] if iconic_entry else f"A renowned landmark and scenic view showcasing the landscape and heritage of {ent['name']}."
            lg_photo_obj = {
                "url": lg_ph.get("url") if isinstance(lg_ph, dict) else None,
                "title": iv_title,
                "description": iv_desc,
                "caption": f"{iv_title} — {iv_desc}",
                "sourceUrl": lg_ph.get("sourceUrl") if isinstance(lg_ph, dict) else f"https://en.wikipedia.org/wiki/{urllib.parse.quote(lg_wiki.replace(' ', '_'))}",
                "attribution": "Wikimedia Commons",
            }
        else:
            lg_photo_obj = {
                "url": lg_ph.get("url") if isinstance(lg_ph, dict) else None,
                "title": lg_name,
                "description": f"Largest city in {ent['name']} — a major center of population, commerce, and daily life.",
                "caption": f"{lg_name} — Largest City of {ent['name']}",
                "sourceUrl": lg_ph.get("sourceUrl") if isinstance(lg_ph, dict) else f"https://en.wikipedia.org/wiki/{urllib.parse.quote(lg_wiki.replace(' ', '_'))}",
                "attribution": "Wikimedia Commons",
            }

        # Biomes (with actual in-country landscape photos whenever available!), Wild Animals, Crops
        sub_prof = pick_subregion_profile(ent["region"], ent["subregion"], ent["landlocked"], ent["areaKm2"])
        biome_ids = COUNTRY_BIOME_OVERRIDES.get(iso3) or cur.get("biomes") or sub_prof["biomes"]
        # If COUNTRY_BIOME_PHOTOS has extra curated biomes for this country (e.g. Latvia), align biome_ids cleanly
        c_biome_map = COUNTRY_BIOME_PHOTOS.get(iso3, {})
        biome_photos: dict[str, dict] = {}
        for bid in biome_ids:
            if bid in c_biome_map:
                b_wiki, b_loc = c_biome_map[bid]
                b_ph = wiki_photos.get(b_wiki)
                if b_ph and b_ph.get("url"):
                    biome_photos[bid] = {
                        "url": b_ph["url"],
                        "location": b_loc,
                        "sourceUrl": b_ph.get("sourceUrl"),
                    }
        # For countries without curated biome entries, try in-country Geography/Wildlife Wikipedia photo on primary biome
        if not biome_photos and biome_ids:
            for cand_title, cand_label in (
                (f"Geography of {ent['name']}", f"Natural Landscape of {ent['name']}"),
                (f"Wildlife of {ent['name']}", f"Nature in {ent['name']}"),
            ):
                b_ph = wiki_photos.get(cand_title)
                if b_ph and b_ph.get("url"):
                    low_fn = (b_ph.get("fileName") or "").lower()
                    # Strictly reject UN/CIA political maps, locator PNGs & satellite/space imagery
                    # when auto-fetching from "Geography of X" so biomes ONLY show real ground landscapes!
                    is_map_or_sat = (
                        low_fn.startswith("un-")
                        or low_fn.endswith(".png")
                        or any(
                            m in low_fn
                            for m in (
                                "map", "topo", "location", "locator", "relief", "atlas", "flag",
                                "sat", "satellite", "nasa", "landsat", "modis", "sentinel",
                                "envisat", "world_wind", "space_image", "from_space", "from_above",
                                "iss0", "250m", "esa", "copernicus", "omc.", "_sm0", "pol98",
                                "1989.jpg", "template", "bare", "archipelago", "cultural_area",
                                "states", "regions", "provinces", "borders", "ecoregions",
                                "diagram", "chart", "outline", "elevation", "terrain", "globe",
                            )
                        )
                    )
                    if not is_map_or_sat:
                        biome_photos[biome_ids[0]] = {
                            "url": b_ph["url"],
                            "location": cand_label,
                            "sourceUrl": b_ph.get("sourceUrl"),
                        }
                        break

        animal_ids = COUNTRY_WILDLIFE_OVERRIDES.get(iso3) or cur.get("animals") or sub_prof["animals"]
        crops_overrides = {
            "VAT": ["None grown commercially (historic Vatican Gardens ornamental flora only)"],
            "GEO": ["Grapes", "Hazelnuts", "Tangerines (Citrus)", "Wheat", "Tea"],
            "ARM": ["Apricots", "Grapes", "Pomegranates", "Wheat", "Potatoes"],
            "AZE": ["Pomegranates", "Hazelnuts", "Tea", "Cotton", "Wheat"],
        }
        crops = crops_overrides.get(iso3) or cur.get("crops") or sub_prof["crops"]
        spoken_langs = spoken_langs_by_iso3.get(iso3) or [
            {"name": l, "status": "Official", "percent": None}
            for l in (ent["languages"] or ["Local & Regional Languages"])
        ]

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

        # Educational narrative sections (curated flagship OR dynamic Wikipedia + country-specific)
        founded_yr = parse_year_from_iso_date(wd.get("founded"))
        if cur:
            curated_count += 1
            famous_people = cur["famousPeople"]
            famous_inventions = cur["famousInventions"]
            cultural_items = cur["culturalItemsAndFoods"]
            tidbits = cur["wayOfLifeTidbits"]
            major_events = sort_events_chronologically(list(cur["majorEvents"]))
            # Keep History of Founding strictly focused on specific dated founding events/treaties!
            founding_history = COUNTRY_FOUNDING_EVENTS.get(iso3) or cur["foundingHistory"]
            data_quality = "curated"
        else:
            fb = build_fallback_educational_sections(
                iso3=iso3,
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
                history_extract=wiki_extracts.get(history_wiki_map.get(iso3, "")),
                highest_pt=highest_pt,
                lowest_pt=lowest_pt,
                borders=ent["borders"],
            )
            famous_people = fb["famousPeople"]
            famous_inventions = fb["famousInventions"]
            cultural_overrides = {
                "VAT": [
                    {
                        "name": "Sistine Chapel & Vatican Museums",
                        "type": "Heritage",
                        "note": "Houses Michelangelo's iconic ceiling frescoes and miles of priceless Renaissance galleries visited by millions each year.",
                    },
                    {
                        "name": "Pontifical Swiss Guard",
                        "type": "Tradition",
                        "note": "Founded in 1506, the world's oldest standing military corps protects Vatican City in colorful Renaissance-style striped uniforms.",
                    },
                ],
                "GEO": [
                    {
                        "name": "Polyphonic Singing & Qvevri Heritage",
                        "type": "Heritage",
                        "note": "UNESCO-listed three-part Georgian polyphonic singing and 8,000-year-old underground clay-jar qvevri traditions shared at lively supra feasts!",
                    },
                ],
                "ARM": [
                    {
                        "name": "Lavash Flatbread, Khorovats & Dolma",
                        "type": "Food",
                        "note": "Paper-thin UNESCO-listed lavash bread baked on hot clay tonir oven walls, served with sizzling grilled khorovats and stuffed grape leaves!",
                    },
                    {
                        "name": "Duduk Flute Music & Khachkar Stone Crosses",
                        "type": "Heritage",
                        "note": "Soulful apricot-wood duduk melodies and intricately carved volcanic-stone khachkar cross-stones—both UNESCO Intangible Cultural Heritage!",
                    },
                ],
                "AZE": [
                    {
                        "name": "Azerbaijani Plov, Dolma & Tea Culture",
                        "type": "Food",
                        "note": "Fragrant saffron rice pilaf (plov), tender herb-stuffed dolma, and pear-shaped glasses of hot black tea shared with sweet pakhlava!",
                    },
                    {
                        "name": "Mugham Music & Azerbaijani Carpet Weaving",
                        "type": "Heritage",
                        "note": "UNESCO-honored classical mugham modal music and hand-knotted wool and silk carpets woven with bold geometric mountain motifs.",
                    },
                ],
                "BRN": [
                    {
                        "name": "Ambuyat & Nasi Katok",
                        "type": "Food",
                        "note": "Brunei's beloved national dish—warm sago palm starch twirled with bamboo chandas sticks and dipped in tangy sambal sauces, alongside crispy Nasi Katok!",
                    },
                    {
                        "name": "Gadong Night Market (Pasar Pelbagai Barangan Gadong)",
                        "type": "Culture",
                        "note": "Bandar Seri Begawan's bustling evening food market glowing with colorful stalls serving grilled satay, fresh tropical fruit, and Bruneian kuih sweets!",
                    },
                ],
                "UMI": [
                    {
                        "name": "Pacific Remote Islands Marine National Monument",
                        "type": "Nature & Science",
                        "note": "Uninhabited coral atolls and seabird sanctuaries protected for reef conservation, green sea turtles, and climate research.",
                        "_wiki": "Midway Atoll",
                    },
                ],
            }
            cultural_items = cultural_overrides.get(iso3) or fb["culturalItemsAndFoods"]
            tidbits = fb["wayOfLifeTidbits"]
            major_events = sort_events_chronologically(list(fb["majorEvents"]))
            founding_history = build_founding_milestones(iso3, ent["name"], major_events, founded_yr)
            data_quality = "standard"

        # Expand any bundled multi-invention cards into individual single-invention cards
        expanded_inventions: list[dict] = []
        for inv in famous_inventions:
            split_cards = INVENTION_SPLITS.get(inv["name"])
            if split_cards:
                for sc in split_cards:
                    expanded_inventions.append({
                        "name": sc["name"],
                        "year": sc["year"],
                        "note": sc["note"],
                        "_wiki": sc.get("wiki"),
                    })
            else:
                expanded_inventions.append(inv)
        famous_inventions = expanded_inventions

        # Replace bundled or generic subregional food & tradition cards with authentic per-country dishes and local traditions
        country_dishes = COUNTRY_FOODS.get(iso3)
        country_traditions = COUNTRY_TRADITIONS.get(iso3)
        if country_dishes or country_traditions:
            food_cards = (
                [
                    {
                        "name": d["name"],
                        "type": "Food",
                        "note": d["note"],
                        "_wiki": d.get("wiki"),
                    }
                    for d in country_dishes
                ]
                if country_dishes
                else [c for c in cultural_items if "food" in (c.get("type") or "").lower()]
            )
            trad_cards = (
                [
                    {
                        "name": t["name"],
                        "type": t.get("type", "Celebration"),
                        "note": t["note"],
                        "_wiki": t.get("wiki"),
                    }
                    for t in country_traditions
                ]
                if country_traditions
                else [c for c in cultural_items if "food" not in (c.get("type") or "").lower()]
            )
            cultural_items = food_cards + trad_cards

        # Country Overview (concise 2-3 sentence summary shown above Quick Country Facts!)
        raw_overview = (wiki_extracts.get(country_wiki) or "").replace("\n", " ").strip()
        if raw_overview:
            # Sanitize punctuation ghosts left behind when Wikipedia strips IPA/audio templates
            raw_overview = re.sub(r"\(\s*[,;:\s]*\)", "", raw_overview)
            raw_overview = re.sub(r"\(\s*(?:[,;:]+\s*)+", "(", raw_overview)
            raw_overview = re.sub(r"\(\s+", "(", raw_overview)
            raw_overview = re.sub(r"(?:\s*[,;:]+)+\s*\)", ")", raw_overview)
            raw_overview = re.sub(r"\b(or|locally|also)\s*,\s*", r"\1 ", raw_overview, flags=re.I)
            raw_overview = re.sub(r"\s*;\s*;", ";", raw_overview)
            raw_overview = re.sub(r"\s+([,;:.])", r"\1", raw_overview)
            raw_overview = re.sub(r"\s*\(\s*\)", "", raw_overview)
            raw_overview = re.sub(r"\s{2,}", " ", raw_overview).strip()
            sents = re.split(r"(?<=[.!?])\s+", raw_overview)
            overview_text = ""
            for sent in sents[:3]:
                if len(overview_text) + len(sent) + 1 <= 480 or not overview_text:
                    overview_text = f"{overview_text} {sent}".strip()
                else:
                    break
        else:
            loc_desc = f"in {ent['subregion']}" if ent["subregion"] else f"in {ent['region']}"
            overview_text = f"{ent['officialName']} is located {loc_desc}, with {cap_name} as its capital."

        # Attach verified Wikimedia Commons portraits to Famous People (including dual portraits for 'A & B' pairs!)
        def lookup_person_portrait(display_name: str, wiki_title: str) -> tuple[str | None, str]:
            cf = PERSON_COMMONS_FILES.get(display_name) or PERSON_COMMONS_FILES.get(wiki_title)
            if cf and person_commons_urls.get(cf):
                return (
                    person_commons_urls[cf],
                    f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(cf.replace(' ', '_'))}",
                )
            p_ph = wiki_photos.get(wiki_title)
            if p_ph and p_ph.get("url"):
                return p_ph["url"], p_ph.get("sourceUrl") or f"https://en.wikipedia.org/wiki/{urllib.parse.quote(wiki_title.replace(' ', '_'))}"
            return None, f"https://en.wikipedia.org/wiki/{urllib.parse.quote(wiki_title.replace(' ', '_'))}"

        enriched_people: list[dict] = []
        for person in famous_people:
            pcopy = dict(person)
            pairs = resolve_person_wiki_titles(pcopy)
            pcopy.pop("_wiki", None)
            pcopy.pop("wiki", None)
            if len(pairs) == 2:
                (n1, w1), (n2, w2) = pairs
                u1, s1 = lookup_person_portrait(n1, w1)
                u2, s2 = lookup_person_portrait(n2, w2)
                if u1 and u2:
                    pcopy["photoUrl"] = u1
                    pcopy["sourceUrl"] = s1
                    pcopy["photoName1"] = n1
                    pcopy["photoUrl2"] = u2
                    pcopy["sourceUrl2"] = s2
                    pcopy["photoName2"] = n2
                elif u1:
                    pcopy["photoUrl"] = u1
                    pcopy["sourceUrl"] = s1
                elif u2:
                    pcopy["photoUrl"] = u2
                    pcopy["sourceUrl"] = s2
                else:
                    pcopy["photoUrl"] = pcopy.get("photoUrl")
                    pcopy["sourceUrl"] = s1
            else:
                dn, wt = pairs[0]
                u1, s1 = lookup_person_portrait(dn, wt)
                pcopy["photoUrl"] = u1 or pcopy.get("photoUrl")
                pcopy["sourceUrl"] = s1
            enriched_people.append(pcopy)
        famous_people = enriched_people

        # Primary local currency + live USD exchange rate + World Bank PPP Buying Power
        if iso3 in SPECIAL_ENTITY_CURRENCY:
            c_code, c_name, c_sym = SPECIAL_ENTITY_CURRENCY[iso3]
        elif ent.get("currenciesRaw"):
            first_code = next(iter(ent["currenciesRaw"].keys()))
            c_code = first_code.upper()
            c_meta = ent["currenciesRaw"][first_code] or {}
            c_name = c_meta.get("name") or c_code
            c_sym = c_meta.get("symbol") or ""
        else:
            c_code, c_name, c_sym = "USD", "United States dollar", "$"

        c_usd_rate = fx_rates.get(c_code)
        if c_code == "USD":
            c_usd_rate = 1.0
        ppp_rec = wb_gdp_ppp_pc.get(iso3)
        gdp_pc_ppp = round(ppp_rec["value"]) if (ppp_rec and ppp_rec.get("value")) else None
        ppp_year = ppp_rec.get("year") if ppp_rec else None
        gdp_pc_nom = gdp.get("perCapitaUsd")
        if iso3 == "USA":
            price_level_ratio = 1.0
        elif gdp_pc_nom and gdp_pc_ppp and gdp_pc_ppp > 0:
            price_level_ratio = round(max(0.15, min(2.2, gdp_pc_nom / gdp_pc_ppp)), 2)
        else:
            price_level_ratio = None
        ten_usd_buying_power = round(10.0 / price_level_ratio, 2) if price_level_ratio else None

        currency_obj = {
            "code": c_code,
            "name": c_name,
            "symbol": c_sym,
            "usdRate": c_usd_rate,
            "rateUpdatedAt": fx_updated,
            "priceLevelRatio": price_level_ratio,
            "tenUsdBuyingPower": ten_usd_buying_power,
            "gdpPerCapitaPpp": gdp_pc_ppp,
            "pppYear": ppp_year,
        }

        # Attach verified Wikimedia Commons photos to Famous Inventions & Iconic Cultural Items / National Foods
        def enrich_media_items(items: list[dict]) -> list[dict]:
            enriched = []
            for item in items:
                copy = dict(item)
                raw_w = copy.pop("_wiki", None)
                cf = MEDIA_COMMONS_FILES.get(copy["name"]) or (MEDIA_COMMONS_FILES.get(raw_w) if raw_w else None)
                if cf and media_commons_urls.get(cf):
                    copy["photoUrl"] = media_commons_urls[cf]
                    copy["sourceUrl"] = f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(cf.replace(' ', '_'))}"
                else:
                    override_w = MEDIA_PHOTO_OVERRIDES.get(copy["name"])
                    wt = override_w or raw_w or resolve_media_wiki_title(copy["name"])
                    ph = wiki_photos.get(wt) or (wiki_photos.get(raw_w) if raw_w else None)
                    if ph:
                        copy["photoUrl"] = ph.get("url")
                        copy["sourceUrl"] = ph.get("sourceUrl")
                    else:
                        copy["photoUrl"] = copy.get("photoUrl")
                        copy["sourceUrl"] = copy.get("sourceUrl") or f"https://en.wikipedia.org/wiki/{urllib.parse.quote(wt.replace(' ', '_'))}"
                enriched.append(copy)
            return enriched

        famous_inventions = enrich_media_items(famous_inventions)
        cultural_items = enrich_media_items(cultural_items)

        # International organizations & alliances
        org_ids = get_country_org_ids(iso3, bool(ent["unMember"]))

        # National Anthem (SPECIAL_ANTHEMS -> French DOM inheritance -> live Wikidata P85/P51 -> previous -> fallback)
        # Every audioUrl is strictly verified against Wikimedia Commons & upgraded to cross-browser MP3!
        def resolve_verified_anthem(raw_url: str | None) -> tuple[str | None, str | None]:
            ft = extract_commons_file_title(raw_url)
            if ft and ft in verified_audio_map:
                return verified_audio_map[ft]
            return None, None

        if iso3 in SPECIAL_ANTHEMS:
            national_anthem = dict(SPECIAL_ANTHEMS[iso3])
            v_audio, v_page = resolve_verified_anthem(national_anthem.get("audioUrl"))
            national_anthem["audioUrl"] = v_audio
            if v_page:
                national_anthem["pageUrl"] = v_page
        else:
            anth_name = wd.get("anthemName") or prev.get("nationalAnthem", {}).get("name")
            anth_audio, anth_page = resolve_verified_anthem(wd.get("anthemAudio"))
            if not anth_audio and prev.get("nationalAnthem", {}).get("audioUrl"):
                anth_audio, anth_page = resolve_verified_anthem(prev["nationalAnthem"]["audioUrl"])
            anth_wiki_title = wd.get("anthemWikiTitle")
            anth_wiki_url = (
                f"https://en.wikipedia.org/wiki/{urllib.parse.quote(anth_wiki_title.replace(' ', '_'))}"
                if anth_wiki_title
                else prev.get("nationalAnthem", {}).get("wikiUrl")
            )
            if french_dom and not anth_audio:
                fra_wd = wd_data.get("FRA", {})
                fra_audio, fra_page = resolve_verified_anthem(fra_wd.get("anthemAudio"))
                if not fra_audio:
                    fra_audio, fra_page = verified_audio_map.get("File:La Marseillaise.ogg", (None, None))
                anth_name = "La Marseillaise (National Anthem of France)"
                anth_audio = fra_audio
                anth_page = fra_page or "https://commons.wikimedia.org/wiki/File:La_Marseillaise.ogg"
                anth_wiki_url = "https://en.wikipedia.org/wiki/La_Marseillaise"
            if not anth_page:
                # Guaranteed direct link to Wikimedia Commons audio search for this anthem/country
                q_term = anth_name or f"National anthem of {ent['name']}"
                anth_page = f"https://commons.wikimedia.org/w/index.php?search={urllib.parse.quote(q_term)}&title=Special:MediaSearch&type=audio"
            national_anthem = {
                "name": anth_name or f"National Anthem of {ent['name']}",
                "audioUrl": anth_audio,
                "pageUrl": anth_page,
                "wikiUrl": anth_wiki_url or f"https://en.wikipedia.org/wiki/{urllib.parse.quote(('National anthem of ' + ent['name']).replace(' ', '_'))}",
            }

        # Full Flag visual description & adoption date (Wikipedia 'Flag of X' -> special -> existing)
        wf = wiki_flags.get(flag_wiki_map[iso3], {})
        flag_desc = wf.get("description") or ent["flagDescription"]
        flag_adopted = wf.get("adopted")
        if not flag_adopted or iso3 == "KHM":
            flag_adopted_fallbacks = {
                "RUS": "22 August 1991 (restored; original 1696)",
                "NCL": "17 July 2010 (Kanaky & French Tricolour co-official)",
                "ATA": "2002 (Antarctic Treaty Emblem; unofficial True South 2018)",
                "GUF": "15 February 1794 (French Tricolour; unofficial banner 1967)",
                "GBR": "1 January 1801 (current Union Jack; original 1606)",
                "PER": "25 February 1825",
                "HND": "9 January 1866 (turquoise shade standardized 2022)",
                "SLV": "17 May 1912",
                "KHM": "20 October 1948 (re-adopted 29 June 1993)",
            }
            if iso3 in flag_adopted_fallbacks:
                flag_adopted = flag_adopted_fallbacks[iso3]
        if iso3 in ("SML", "NCY", "CRM", "PMR") and sp and sp.get("flagDescription"):
            # Keep curated clear description for special territories, enriching with Wikipedia adoption date
            flag_desc = sp["flagDescription"]

        hos_title, hog_title = resolve_leader_titles(
            iso3=iso3,
            gov_system=gov_sys,
            hos_name=hos_name,
            hog_name=hog_name,
            wd_hos_title=wd.get("headOfStateTitle"),
            wd_hog_title=wd.get("headOfGovTitle"),
        )

        # Optional Automotive Industry card (ONLY included for countries that produce/assemble vehicles)
        auto_raw = AUTOMOTIVE_INDUSTRY.get(iso3)
        automotive_obj = None
        if auto_raw:
            enriched_cars = []
            for car in auto_raw.get("cars", []):
                wt = car.get("wikiTitle") or car["name"]
                ph = wiki_photos.get(wt)
                enriched_cars.append({
                    "name": car["name"],
                    "maker": car.get("maker"),
                    "type": car.get("type"),
                    "note": car["note"],
                    "photoUrl": ph.get("url") if ph else None,
                    "sourceUrl": (ph.get("sourceUrl") if ph else None)
                    or f"https://en.wikipedia.org/wiki/{urllib.parse.quote(wt.replace(' ', '_'))}",
                })
            automotive_obj = {
                "summary": auto_raw["summary"],
                "brands": auto_raw.get("brands", []),
                "cars": enriched_cars,
            }

        # Optional Children's TV Programs card (ONLY included for countries with curated kids' TV shows)
        tv_raw = CHILDRENS_TV.get(iso3)
        childrens_tv_list = None
        if tv_raw:
            enriched_tv = []
            for show in tv_raw:
                cf = show.get("commonsFile")
                wt = show.get("wikiTitle") or show["name"]
                lt = show.get("linkTitle") or wt
                ph = wiki_photos.get(wt)
                photo_url = (tv_commons_urls.get(cf) if cf else None) or (ph.get("url") if ph else None)
                src_url = (
                    f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(cf.replace(' ', '_'))}"
                    if cf and tv_commons_urls.get(cf)
                    else f"https://en.wikipedia.org/wiki/{urllib.parse.quote(lt.replace(' ', '_'))}"
                )
                enriched_tv.append({
                    "name": show["name"],
                    "years": show.get("years"),
                    "note": show["note"],
                    "photoUrl": photo_url,
                    "sourceUrl": src_url,
                })
            childrens_tv_list = enriched_tv

        # Enrich Historical Events (majorEvents) with verified Wikimedia Commons photographs
        enriched_events = []
        for ev in major_events:
            ev_copy = dict(ev)
            ev_wiki = resolve_historical_event_wiki(iso3, ev_copy.get("title", ""), ev_copy.get("summary", ""))
            ev_ph = wiki_photos.get(ev_wiki) if ev_wiki else None
            if ev_ph and ev_ph.get("url"):
                ev_copy["photoUrl"] = ev_ph["url"]
                ev_copy["sourceUrl"] = ev_ph.get("sourceUrl") or f"https://en.wikipedia.org/wiki/{urllib.parse.quote(ev_wiki.replace(' ', '_'))}"
            else:
                ev_copy.pop("photoUrl", None)
                ev_copy.pop("sourceUrl", None)
            enriched_events.append(ev_copy)
        major_events = enriched_events

        # Strict In-Country Photo Deduplication: guarantee ZERO repeated photo URLs within the same country!
        seen_country_urls: set[str] = set()

        def claim_url(u: str | None) -> str | None:
            if not u:
                return None
            norm = u.split("?")[0]
            if norm in seen_country_urls:
                return None
            seen_country_urls.add(norm)
            return u

        cap_photo_obj["url"] = claim_url(cap_photo_obj.get("url"))
        lg_photo_obj["url"] = claim_url(lg_photo_obj.get("url"))

        # Reserve shared animal photos first (since they are canonical species photos)
        for aid in animal_ids:
            au = (shared_media["animals"].get(aid) or {}).get("photoUrl")
            if au:
                seen_country_urls.add(au.split("?")[0])

        # Deduplicate country-specific biomePhotos against capital/iconic & other biomes
        dedup_biome_photos: dict[str, dict] = {}
        for bid in biome_ids:
            bp = biome_photos.get(bid)
            if bp and bp.get("url"):
                kept = claim_url(bp["url"])
                if kept:
                    dedup_biome_photos[bid] = bp
            else:
                # Claim the fallback shared biome URL so later sections don't duplicate it
                su = (shared_media["biomes"].get(bid) or {}).get("photoUrl")
                if su:
                    seen_country_urls.add(su.split("?")[0])
        biome_photos = dedup_biome_photos

        for person in famous_people:
            if person.get("photoUrl"):
                person["photoUrl"] = claim_url(person["photoUrl"])
            if person.get("photoUrl2"):
                person["photoUrl2"] = claim_url(person["photoUrl2"])

        if automotive_obj:
            for car in automotive_obj.get("cars", []):
                if car.get("photoUrl"):
                    car["photoUrl"] = claim_url(car["photoUrl"])

        if childrens_tv_list:
            for show in childrens_tv_list:
                if show.get("photoUrl"):
                    show["photoUrl"] = claim_url(show["photoUrl"])

        for inv in famous_inventions:
            if inv.get("photoUrl"):
                inv["photoUrl"] = claim_url(inv["photoUrl"])

        for item in cultural_items:
            if item.get("photoUrl"):
                item["photoUrl"] = claim_url(item["photoUrl"])

        for ev in major_events:
            if ev.get("photoUrl"):
                kept = claim_url(ev["photoUrl"])
                if kept:
                    ev["photoUrl"] = kept
                else:
                    ev.pop("photoUrl", None)
                    ev.pop("sourceUrl", None)

        # Official delegated IANA Internet Top-Level Domain(s) (omit undelegated/reserved codes!)
        NO_DELEGATED_TLD_ISO3 = {"XKX", "ESH", "BVT", "SJM", "UMI", "SML", "NCY", "CRM", "PMR"}
        UNDELEGATED_OR_NON_CCTLD = {".xk", ".eh", ".bv", ".sj", ".bq", ".bl", ".mf", ".um", ".su", ".みんな", ".公司", ".网络"}
        country_tlds: list[str] = []
        if iso3 not in NO_DELEGATED_TLD_ISO3:
            ascii_tlds: list[str] = []
            idn_tlds: list[str] = []
            for raw_t in ent.get("tldRaw") or []:
                t = str(raw_t or "").strip()
                if not t:
                    continue
                # Fix RTL trailing-dot format in world-countries (e.g. 'امارات.' -> '.امارات')
                if t.endswith(".") and not t.startswith("."):
                    t = "." + t[:-1]
                if not t.startswith("."):
                    t = "." + t
                t_low = t.lower()
                if t_low in UNDELEGATED_OR_NON_CCTLD:
                    continue
                if t.isascii():
                    if t_low not in ascii_tlds:
                        ascii_tlds.append(t_low)
                else:
                    if t not in idn_tlds:
                        idn_tlds.append(t)
            country_tlds = ascii_tlds[:2] + idn_tlds[:1]

        country_doc = {
            "iso3": iso3,
            "iso2": iso2,
            "ccn3": ent["ccn3"],
            "name": ent["name"],
            "officialName": ent["officialName"],
            "region": ent["region"],
            "subregion": ent["subregion"],
            "sovereignParent": sovereign_parent,
            "overview": overview_text,
            "flag": {
                "svg": ent["flagSvg"],
                "emoji": ent["flagEmoji"],
                "description": flag_desc,
                "adopted": flag_adopted,
                "wikiUrl": wf.get("wikiUrl"),
            },
            "currency": currency_obj,
            "automotive": automotive_obj,
            "childrensTv": childrens_tv_list,
            "nationalAnthem": national_anthem,
            "languages": [s["name"] for s in spoken_langs],
            "languagesSpoken": spoken_langs,
            "population": population,
            "gdp": gdp,
            "topExports": get_country_exports(iso3, ent["subregion"], crops, bool(automotive_obj)),
            "headOfState": {
                "name": hos_name,
                "title": hos_title,
                "headOfGovernment": hog_name,
                "headOfGovernmentTitle": hog_title,
                "source": "Wikidata" if wd.get("headOfState") else ("Official Profile" if sp else "Reference"),
            },
            "government": {
                "system": gov_sys,
                "explanation": gov_expl,
            },
            "organizationIds": org_ids,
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
            "biomePhotos": biome_photos,
            "wildAnimalIds": animal_ids,
            "wildlifeNote": COUNTRY_WILDLIFE_NOTES.get(iso3),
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
            "tld": country_tlds,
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
            "sovereignParent": sovereign_parent,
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
        "schemaVersion": "1.21",
        "lastRefreshedAt": now_iso,
        "nextScheduledRefresh": next_iso,
        "refreshSchedule": schedule_label,
        "countryCount": len(index_entries),
        "curatedDeepCount": curated_count,
        "limitedRecognitionCount": limited_rec_count,
        "sources": {
            "countryMetadata": "world-countries (ISO 3166)",
            "spokenLanguages": "Unicode CLDR Territory Info + Regional/Indigenous Heritage Catalog",
            "populationAndGdp": f"World Bank Open Data (updated {wb_pop_updated or now_iso[:10]})",
            "leadersAndGeography": "Wikidata Live Knowledge Graph (Leaders, Elevation & Anthems)",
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
