"""International organizations & alliances catalog with middle-school explanations
and accurate 2026 ISO-3 country membership rosters.
"""

from __future__ import annotations

INTERNATIONAL_ORGS: dict[str, dict] = {
    "UN": {
        "id": "UN",
        "shortName": "UN",
        "fullName": "United Nations",
        "category": "Global Diplomacy",
        "explanation": "The world's main international organization (193 member countries), founded in 1945 to keep peace, protect human rights, and cooperate on global challenges like health and climate.",
        # Computed dynamically from world-countries unMember=True
        "dynamicUnMember": True,
    },
    "UN_OBSERVER": {
        "id": "UN_OBSERVER",
        "shortName": "UN Observer",
        "fullName": "United Nations Non-Member Observer State",
        "category": "Global Diplomacy",
        "explanation": "Can participate in UN General Assembly debates and join many UN agencies like UNESCO, though it does not hold a full General Assembly vote.",
        "members": {"VAT", "PSE"},
    },
    "NATO": {
        "id": "NATO",
        "shortName": "NATO",
        "fullName": "North Atlantic Treaty Organization",
        "category": "Defense Alliance",
        "explanation": "A 32-nation defense alliance across North America and Europe based on collective security—meaning an attack on one ally is treated as an attack on all.",
        "members": {
            "ALB", "BEL", "BGR", "CAN", "HRV", "CZE", "DNK", "EST", "FIN", "FRA",
            "DEU", "GRC", "HUN", "ISL", "ITA", "LVA", "LTU", "LUX", "MNE", "NLD",
            "MKD", "NOR", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE", "TUR",
            "GBR", "USA",
        },
    },
    "EU": {
        "id": "EU",
        "shortName": "EU",
        "fullName": "European Union",
        "category": "Economic & Political Union",
        "explanation": "A union of 27 European countries that share open trade, common laws on consumer safety and the environment, and free movement so citizens can live, study, and work across member nations.",
        "members": {
            "AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA",
            "DEU", "GRC", "HUN", "IRL", "ITA", "LVA", "LTU", "LUX", "MLT", "NLD",
            "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE",
        },
    },
    "EUROZONE": {
        "id": "EUROZONE",
        "shortName": "Eurozone",
        "fullName": "Eurozone (€ Currency Union)",
        "category": "Currency Union",
        "explanation": "The group of European Union nations that share the Euro (€) as their official currency and coordinate monetary policy through the European Central Bank.",
        "members": {
            "AUT", "BEL", "HRV", "CYP", "EST", "FIN", "FRA", "DEU", "GRC", "IRL",
            "ITA", "LVA", "LTU", "LUX", "MLT", "NLD", "PRT", "SVK", "SVN", "ESP",
        },
    },
    "COE": {
        "id": "COE",
        "shortName": "Council of Europe",
        "fullName": "Council of Europe",
        "category": "Human Rights & Law",
        "explanation": "A 46-nation European organization dedicated to democracy, the rule of law, and protecting human rights through the European Court of Human Rights.",
        "members": {
            "ALB", "AND", "ARM", "AUT", "AZE", "BEL", "BIH", "BGR", "HRV", "CYP",
            "CZE", "DNK", "EST", "FIN", "FRA", "GEO", "DEU", "GRC", "HUN", "ISL",
            "IRL", "ITA", "LVA", "LIE", "LTU", "LUX", "MLT", "MDA", "MCO", "MNE",
            "NLD", "MKD", "NOR", "POL", "PRT", "ROU", "SMR", "SRB", "SVK", "SVN",
            "ESP", "SWE", "CHE", "TUR", "UKR", "GBR",
        },
    },
    "NORDIC": {
        "id": "NORDIC",
        "shortName": "Nordic Council",
        "fullName": "Nordic Council",
        "category": "Regional Cooperation",
        "explanation": "A close partnership among Northern European countries and autonomous territories cooperating on clean energy, education, culture, and passport-free travel.",
        "members": {"DNK", "FIN", "ISL", "NOR", "SWE", "GRL", "FRO", "ALA"},
    },
    "G7": {
        "id": "G7",
        "shortName": "G7",
        "fullName": "Group of Seven",
        "category": "Economic Forum",
        "explanation": "An annual summit of seven of the world's largest advanced democratic economies who coordinate on global finance, clean energy, technology, and diplomacy.",
        "members": {"CAN", "FRA", "DEU", "ITA", "JPN", "GBR", "USA"},
    },
    "G20": {
        "id": "G20",
        "shortName": "G20",
        "fullName": "Group of Twenty",
        "category": "Economic Forum",
        "explanation": "A major global forum of 19 major countries plus the European Union and African Union representing roughly 85% of the world's economy and two-thirds of Earth's population.",
        "members": {
            "ARG", "AUS", "BRA", "CAN", "CHN", "FRA", "DEU", "IND", "IDN", "ITA",
            "JPN", "MEX", "RUS", "SAU", "ZAF", "KOR", "TUR", "GBR", "USA",
        },
    },
    "BRICS": {
        "id": "BRICS",
        "shortName": "BRICS",
        "fullName": "BRICS Cooperative Group",
        "category": "Economic Forum",
        "explanation": "A grouping of major emerging-market nations collaborating on trade, infrastructure development banking, and amplifying developing countries' voices in global economics.",
        "members": {"BRA", "RUS", "IND", "CHN", "ZAF", "EGY", "ETH", "IRN", "ARE", "IDN"},
    },
    "OECD": {
        "id": "OECD",
        "shortName": "OECD",
        "fullName": "Organisation for Economic Co-operation and Development",
        "category": "Economic & Education Research",
        "explanation": "A club of 38 market-economy democracies that share research and best practices on education (including PISA student surveys!), jobs, environment, and economic growth.",
        "members": {
            "AUS", "AUT", "BEL", "CAN", "CHL", "COL", "CRI", "CZE", "DNK", "EST",
            "FIN", "FRA", "DEU", "GRC", "HUN", "ISL", "IRL", "ISR", "ITA", "JPN",
            "KOR", "LVA", "LTU", "LUX", "MEX", "NLD", "NZL", "NOR", "POL", "PRT",
            "SVK", "SVN", "ESP", "SWE", "CHE", "TUR", "GBR", "USA",
        },
    },
    "COMMONWEALTH": {
        "id": "COMMONWEALTH",
        "shortName": "Commonwealth",
        "fullName": "Commonwealth of Nations",
        "category": "Cultural & Diplomatic Network",
        "explanation": "A voluntary association of 56 independent countries—mostly with historical ties to the UK—working together on democracy, youth education, climate resilience, and the Commonwealth Games.",
        "members": {
            "ATG", "AUS", "BHS", "BGD", "BRB", "BLZ", "BWA", "BRN", "CMR", "CAN",
            "CYP", "DMA", "SWZ", "FJI", "GAB", "GMB", "GHA", "GRD", "GUY", "IND",
            "JAM", "KEN", "KIR", "LSO", "MWI", "MYS", "MDV", "MLT", "MUS", "MOZ",
            "NAM", "NRU", "NZL", "NGA", "PAK", "PNG", "RWA", "KNA", "LCA", "VCT",
            "WSM", "SYC", "SLE", "SGP", "SLB", "ZAF", "LKA", "TZA", "TGO", "TON",
            "TTO", "TUV", "UGA", "GBR", "VUT", "ZMB",
        },
    },
    "AU": {
        "id": "AU",
        "shortName": "AU",
        "fullName": "African Union",
        "category": "Continental Union",
        "explanation": "A continental union of 55 African states headquartered in Addis Ababa promoting African unity, peacekeeping, free trade across Africa, and sustainable development.",
        "members": {
            "DZA", "AGO", "BEN", "BWA", "BFA", "BDI", "CPV", "CMR", "CAF", "TCD",
            "COM", "COG", "COD", "CIV", "DJI", "EGY", "GNQ", "ERI", "SWZ", "ETH",
            "GAB", "GMB", "GHA", "GIN", "GNB", "KEN", "LSO", "LBR", "LBY", "MDG",
            "MWI", "MLI", "MRT", "MUS", "MAR", "MOZ", "NAM", "NER", "NGA", "RWA",
            "ESH", "STP", "SEN", "SYC", "SLE", "SOM", "ZAF", "SSD", "SDN", "TZA",
            "TGO", "TUN", "UGA", "ZMB", "ZWE",
        },
    },
    "ECOWAS": {
        "id": "ECOWAS",
        "shortName": "ECOWAS",
        "fullName": "Economic Community of West African States",
        "category": "Regional Economic Bloc",
        "explanation": "A West African regional bloc encouraging visa-free travel, shared trade markets, and peaceful cooperation among member countries.",
        "members": {"BEN", "CPV", "CIV", "GMB", "GHA", "GIN", "GNB", "LBR", "NGA", "SEN", "SLE", "TGO"},
    },
    "EAC": {
        "id": "EAC",
        "shortName": "EAC",
        "fullName": "East African Community",
        "category": "Regional Economic Bloc",
        "explanation": "An intergovernmental partnership of eight East African nations building a common trade market, shared highways and railways, and cross-border cooperation.",
        "members": {"BDI", "COD", "KEN", "RWA", "SOM", "SSD", "TZA", "UGA"},
    },
    "SADC": {
        "id": "SADC",
        "shortName": "SADC",
        "fullName": "Southern African Development Community",
        "category": "Regional Economic Bloc",
        "explanation": "A 16-nation Southern African community cooperating on cross-border wildlife conservation, clean power grids, trade, and regional stability.",
        "members": {
            "AGO", "BWA", "COM", "COD", "SWZ", "LSO", "MDG", "MWI", "MUS", "MOZ",
            "NAM", "SYC", "ZAF", "TZA", "ZMB", "ZWE",
        },
    },
    "ASEAN": {
        "id": "ASEAN",
        "shortName": "ASEAN",
        "fullName": "Association of Southeast Asian Nations",
        "category": "Regional Union",
        "explanation": "A regional union of Southeast Asian countries working together to boost trade, protect regional peace, share disaster response, and celebrate cultural diversity.",
        "members": {"BRN", "KHM", "IDN", "LAO", "MYS", "MMR", "PHL", "SGP", "THA", "VNM", "TLS"},
    },
    "APEC": {
        "id": "APEC",
        "shortName": "APEC",
        "fullName": "Asia-Pacific Economic Cooperation",
        "category": "Trade Forum",
        "explanation": "A 21-economy forum bordering the Pacific Ocean (including both China and Taiwan as 'Chinese Taipei') that promotes open Pacific trade, clean tech, and supply-chain links.",
        "members": {
            "AUS", "BRN", "CAN", "CHL", "CHN", "HKG", "IDN", "JPN", "KOR", "MYS",
            "MEX", "NZL", "PNG", "PER", "PHL", "RUS", "SGP", "TWN", "THA", "USA", "VNM",
        },
    },
    "SAARC": {
        "id": "SAARC",
        "shortName": "SAARC",
        "fullName": "South Asian Association for Regional Cooperation",
        "category": "Regional Cooperation",
        "explanation": "An eight-nation South Asian organization collaborating on agriculture, rural development, meteorology, science, and regional youth exchanges.",
        "members": {"AFG", "BGD", "BTN", "IND", "MDV", "NPL", "PAK", "LKA"},
    },
    "SCO": {
        "id": "SCO",
        "shortName": "SCO",
        "fullName": "Shanghai Cooperation Organisation",
        "category": "Eurasian Political & Security Bloc",
        "explanation": "A Eurasian political, economic, and security group spanning Central, South, and East Asia focused on regional trade corridors and counter-terrorism.",
        "members": {"BLR", "CHN", "IND", "IRN", "KAZ", "KGZ", "PAK", "RUS", "TJK", "UZB"},
    },
    "OAS": {
        "id": "OAS",
        "shortName": "OAS",
        "fullName": "Organization of American States",
        "category": "Continental Organization",
        "explanation": "The world's oldest regional organization uniting independent nations across North, Central, and South America and the Caribbean to support democracy, human rights, and cooperation.",
        "members": {
            "ATG", "ARG", "BHS", "BRB", "BLZ", "BOL", "BRA", "CAN", "CHL", "COL",
            "CRI", "DMA", "DOM", "ECU", "SLV", "GRD", "GTM", "GUY", "HTI", "HND",
            "JAM", "MEX", "PAN", "PRY", "PER", "KNA", "LCA", "VCT", "SUR", "TTO",
            "USA", "URY",
        },
    },
    "MERCOSUR": {
        "id": "MERCOSUR",
        "shortName": "Mercosur",
        "fullName": "Southern Common Market (Mercosur)",
        "category": "Regional Trade Bloc",
        "explanation": "A South American trade bloc allowing tariff-free commerce and easy citizen travel across major South American neighbors.",
        "members": {"ARG", "BOL", "BRA", "PRY", "URY"},
    },
    "CARICOM": {
        "id": "CARICOM",
        "shortName": "CARICOM",
        "fullName": "Caribbean Community",
        "category": "Regional Union",
        "explanation": "A community of 15 Caribbean nations and territories cooperating on hurricane preparedness, shared university education, climate advocacy, and regional trade.",
        "members": {
            "ATG", "BHS", "BRB", "BLZ", "DMA", "GRD", "GUY", "HTI", "JAM", "MSR",
            "KNA", "LCA", "VCT", "SUR", "TTO",
        },
    },
    "ARAB_LEAGUE": {
        "id": "ARAB_LEAGUE",
        "shortName": "Arab League",
        "fullName": "League of Arab States",
        "category": "Regional Organization",
        "explanation": "A 22-member regional organization across North Africa and the Middle East coordinating diplomacy, cultural heritage, and economic ties among Arabic-speaking nations.",
        "members": {
            "DZA", "BHR", "COM", "DJI", "EGY", "IRQ", "JOR", "KWT", "LBN", "LBY",
            "MRT", "MAR", "OMN", "PSE", "QAT", "SAU", "SOM", "SDN", "SYR", "TUN",
            "ARE", "YEM",
        },
    },
    "GCC": {
        "id": "GCC",
        "shortName": "GCC",
        "fullName": "Gulf Cooperation Council",
        "category": "Regional Economic & Political Bloc",
        "explanation": "A close alliance of six Arabian Peninsula nations sharing a common trade market, electricity grids, and regional diplomacy.",
        "members": {"BHR", "KWT", "OMN", "QAT", "SAU", "ARE"},
    },
    "OPEC": {
        "id": "OPEC",
        "shortName": "OPEC",
        "fullName": "Organization of the Petroleum Exporting Countries",
        "category": "Energy Organization",
        "explanation": "A group of major oil-producing countries that coordinate crude oil production targets to help stabilize global energy markets.",
        "members": {"DZA", "COG", "GNQ", "GAB", "IRN", "IRQ", "KWT", "LBY", "NGA", "SAU", "ARE", "VEN"},
    },
    "PIF": {
        "id": "PIF",
        "shortName": "PIF",
        "fullName": "Pacific Islands Forum",
        "category": "Regional Organization",
        "explanation": "An 18-member Pacific partnership uniting island nations, Australia, and New Zealand to protect ocean fisheries, coral reefs, and island communities from rising seas.",
        "members": {
            "AUS", "COK", "FSM", "FJI", "PYF", "KIR", "NRU", "NCL", "NZL", "NIU",
            "PLW", "PNG", "MHL", "WSM", "SLB", "TON", "TUV", "VUT",
        },
    },
    "WTO": {
        "id": "WTO",
        "shortName": "WTO",
        "fullName": "World Trade Organization",
        "category": "Global Trade",
        "explanation": "A global organization of over 160 members (including both UN states and separate customs territories like Taiwan and Hong Kong) that sets fair rules for international trade and settles trade disputes.",
        "members": {
            "AFG", "ALB", "AGO", "ATG", "ARG", "ARM", "AUS", "AUT", "BHR", "BGD",
            "BRB", "BEL", "BLZ", "BEN", "BOL", "BWA", "BRA", "BRN", "BGR", "BFA",
            "BDI", "CPV", "KHM", "CMR", "CAN", "CAF", "TCD", "CHL", "CHN", "COL",
            "COM", "COG", "CRI", "CIV", "HRV", "CUB", "CYP", "CZE", "COD", "DNK",
            "DJI", "DMA", "DOM", "ECU", "EGY", "SLV", "EST", "SWZ", "FJI", "FIN",
            "FRA", "GAB", "GMB", "GEO", "DEU", "GHA", "GRC", "GRD", "GTM", "GIN",
            "GNB", "GUY", "HTI", "HND", "HKG", "HUN", "ISL", "IND", "IDN", "IRL",
            "ISR", "ITA", "JAM", "JPN", "JOR", "KAZ", "KEN", "KOR", "KWT", "KGZ",
            "LAO", "LVA", "LSO", "LBR", "LIE", "LTU", "LUX", "MAC", "MDG", "MWI",
            "MYS", "MDV", "MLI", "MLT", "MRT", "MUS", "MEX", "MDA", "MNG", "MNE",
            "MAR", "MOZ", "MMR", "NAM", "NPL", "NLD", "NZL", "NIC", "NER", "NGA",
            "MKD", "NOR", "OMN", "PAK", "PAN", "PNG", "PRY", "PER", "PHL", "POL",
            "PRT", "QAT", "ROU", "RUS", "RWA", "KNA", "LCA", "VCT", "WSM", "SAU",
            "SEN", "SYC", "SLE", "SGP", "SVK", "SVN", "SLB", "ZAF", "ESP", "LKA",
            "SUR", "SWE", "CHE", "TWN", "TJK", "TZA", "THA", "TLS", "TGO", "TON",
            "TTO", "TUN", "TUR", "UGA", "UKR", "ARE", "GBR", "USA", "URY", "VUT",
            "VEN", "VNM", "YEM", "ZMB", "ZWE",
        },
    },
    "ANTARCTIC_TREATY": {
        "id": "ANTARCTIC_TREATY",
        "shortName": "Antarctic Treaty",
        "fullName": "Antarctic Treaty System",
        "category": "International Science Treaty",
        "explanation": "A landmark 1959 peaceful treaty signed by 55+ nations reserving the entire Antarctic continent strictly for scientific research and environmental protection.",
        "members": {"ATA"},
    },
}


# Verified Wikimedia Commons official flag / logo filenames for international organizations
# (Informal annual summits G7, G20, and BRICS have no single permanent official flag/logo)
ORG_LOGO_FILES: dict[str, str] = {
    "UN": "File:Flag of the United Nations.svg",
    "UN_OBSERVER": "File:Flag of the United Nations.svg",
    "NATO": "File:Flag of NATO.svg",
    "EU": "File:Flag of Europe.svg",
    "EUROZONE": "File:Euro symbol black.svg",
    "COE": "File:Flag of the Council of Europe.svg",
    "NORDIC": "File:Flag of the Nordic Council 2016.svg",
    "OECD": "File:OECD logo new.svg",
    "COMMONWEALTH": "File:Commonwealth Flag 2013.svg",
    "AU": "File:Flag of the African Union.svg",
    "ECOWAS": "File:ECOWAS Flag.png",
    "EAC": "File:Flag of the East African Community.svg",
    "SADC": "File:Flag of SADC.svg",
    "ASEAN": "File:ASEAN Flag.svg",
    "APEC": "File:APEC logo vertical.svg",
    "SAARC": "File:SAARC Logo.svg",
    "SCO": "File:SCO logo.svg",
    "OAS": "File:Flag of the Organization of American States.svg",
    "MERCOSUR": "File:Flag of Mercosur Mercosul.svg",
    "CARICOM": "File:Flag of CARICOM.svg",
    "ARAB_LEAGUE": "File:Flag of the Arab League.svg",
    "GCC": "File:Flag of the Cooperation Council for the Arab States of the Gulf.svg",
    "OPEC": "File:Flag of OPEC.svg",
    "PIF": "File:Pacific Islands Forum Logo WP.svg",
    "WTO": "File:World Trade Organization (logo and wordmark).svg",
    "ANTARCTIC_TREATY": "File:Flag of the Antarctic Treaty.svg",
}


def get_country_org_ids(iso3: str, is_un_member: bool) -> list[str]:
    """Return ordered list of organization IDs a country belongs to."""
    # Priority display order so major alliances/unions show cleanly at top
    order = [
        "UN", "UN_OBSERVER", "ANTARCTIC_TREATY",
        "NATO", "EU", "EUROZONE", "AU", "ASEAN", "OAS",
        "G7", "G20", "BRICS", "OECD", "COMMONWEALTH",
        "APEC", "ARAB_LEAGUE", "GCC", "OPEC", "PIF",
        "MERCOSUR", "CARICOM", "ECOWAS", "EAC", "SADC",
        "SAARC", "SCO", "COE", "NORDIC", "WTO",
    ]
    out: list[str] = []
    for org_id in order:
        spec = INTERNATIONAL_ORGS[org_id]
        if spec.get("dynamicUnMember"):
            if is_un_member:
                out.append(org_id)
        elif iso3 in spec.get("members", set()):
            out.append(org_id)
    return out
