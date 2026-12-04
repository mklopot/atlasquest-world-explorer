"""International recognition records and major international hub airport overrides.

Provides balanced, age-appropriate explanations for countries and territories with
limited international recognition, plus priority hub IATA codes so major nations
always display their busiest international gateways first.
"""

from __future__ import annotations

LIMITED_RECOGNITION: dict[str, dict] = {
    "TWN": {
        "limited": True,
        "category": "non_un_limited",
        "statusLabel": "Limited International Recognition",
        "recognizingCount": 12,
        "totalUnMembers": 193,
        "unStatus": "Not a UN member state (held China's UN seat until 1971)",
        "summary": "Officially recognized by 12 UN member states (plus the Holy See / Vatican City), while maintaining strong unofficial trade and cultural ties with dozens of countries including the United States, Japan, and European nations.",
        "history": (
            "In 1949, at the end of the Chinese Civil War, the Republic of China (ROC) government relocated to the island of Taiwan while the People's Republic of China (PRC) was founded on the mainland. "
            "For decades both governments claimed to represent all of China, until the United Nations voted in 1971 (Resolution 2758) to recognize the PRC as China's sole UN representative. "
            "Today, Taiwan operates as a self-governing democracy with its own constitution, elections, currency, and passport, but because Beijing insists diplomatic partners recognize only one Chinese government, most nations maintain unofficial relations with Taiwan rather than formal embassies."
        ),
    },
    "XKX": {
        "limited": True,
        "category": "non_un_limited",
        "statusLabel": "Limited International Recognition",
        "recognizingCount": 104,
        "totalUnMembers": 193,
        "unStatus": "Not a UN member state (applied for membership; member of IMF & World Bank)",
        "summary": "Officially recognized by over 104 of 193 UN member states (more than half of the world's countries, including the U.S., UK, France, Germany, and Japan).",
        "history": (
            "Kosovo was an autonomous province of Serbia within Yugoslavia until rising ethnic tensions led to the 1998–1999 Kosovo War and a NATO intervention that placed the territory under United Nations administration. "
            "On February 17, 2008, Kosovo's elected parliament declared independence. "
            "Serbia continues to view Kosovo as part of its territory, and countries such as Russia, China, India, Brazil, and Spain have not recognized its independence—preventing Kosovo from gaining a UN Security Council recommendation for UN membership."
        ),
    },
    "PSE": {
        "limited": True,
        "category": "un_observer_limited",
        "statusLabel": "UN Observer State (Limited Recognition)",
        "recognizingCount": 146,
        "totalUnMembers": 193,
        "unStatus": "UN Non-Member Observer State (since 2012)",
        "summary": "Officially recognized as a state by at least 146 of 193 UN member states (about three-quarters of the world's nations), though not yet a full UN member.",
        "history": (
            "Following the end of British rule in 1948, a UN plan to partition the land into separate Jewish and Arab states was never fully implemented, leading to the 1948 Arab–Israeli War and later the 1967 Six-Day War, after which Israel occupied the West Bank and Gaza Strip. "
            "Palestinian leaders proclaimed the State of Palestine in 1988, and the 1990s Oslo Accords created the Palestinian Authority to self-govern parts of these territories while peace talks continued. "
            "Many countries—including the U.S., UK, France, Germany, and Japan—have historically held off on formal recognition in hopes of a negotiated two-state peace agreement with Israel, though more countries (such as Spain, Ireland, and Norway) recognized Palestine in 2024."
        ),
    },
    "ESH": {
        "limited": True,
        "category": "non_un_limited",
        "statusLabel": "Disputed Territory / Limited Recognition",
        "recognizingCount": 45,
        "totalUnMembers": 193,
        "unStatus": "Listed by the UN as a Non-Self-Governing Territory; member of the African Union as the Sahrawi Arab Democratic Republic (SADR)",
        "summary": "The Sahrawi Arab Democratic Republic (SADR) is currently recognized by about 45 UN member states (over 80 have recognized it at some point, though several later suspended or withdrew recognition).",
        "history": (
            "Western Sahara was a Spanish colony until Spain withdrew in 1975. "
            "Immediately afterward, Morocco moved to annex the territory as its 'Southern Provinces,' while the local Polisario Front independence movement declared the Sahrawi Arab Democratic Republic (SADR) in 1976. "
            "A 1991 UN ceasefire promised a referendum letting Sahrawi people vote on independence or joining Morocco, but disagreements over who is eligible to vote have stalled the referendum for decades, leaving Morocco in control of roughly 80% of the land and the SADR in the eastern desert strip."
        ),
    },
    "SML": {
        "limited": True,
        "category": "non_un_limited",
        "statusLabel": "De Facto Independent (Unrecognized by UN States)",
        "recognizingCount": 0,
        "totalUnMembers": 193,
        "unStatus": "Not a UN member state; officially regarded by the UN as part of Somalia",
        "summary": "Officially recognized by 0 UN member states, though it operates as a stable self-governing democracy and maintains informal diplomatic offices or partnerships with countries including Taiwan, Ethiopia, and the United Kingdom.",
        "history": (
            "Somaliland was formerly a British protectorate that briefly gained independence in June 1960 before voluntarily uniting five days later with Italian Somaliland to form the Somali Republic. "
            "After a brutal civil war and the collapse of Somalia's central government in 1991, northern elders and leaders declared the restoration of Somaliland's independence along its 1960 colonial borders. "
            "Even though Somaliland has its own elected government, currency, army, and peaceful elections, the African Union and United Nations have not formally recognized it out of concern that redrawing borders could spark separatism elsewhere in Africa."
        ),
    },
    "NCY": {
        "limited": True,
        "category": "non_un_limited",
        "statusLabel": "Limited International Recognition",
        "recognizingCount": 1,
        "totalUnMembers": 193,
        "unStatus": "Not a UN member state; UN recognizes the Republic of Cyprus over the entire island",
        "summary": "Officially recognized by only 1 UN member state (Turkey), which provides economic, diplomatic, and security support.",
        "history": (
            "Cyprus gained independence from Britain in 1960 with a power-sharing government between its Greek Cypriot majority and Turkish Cypriot minority, but tensions quickly broke out into violence. "
            "In 1974, Greek military officers staged a coup aiming to unite Cyprus with Greece, prompting Turkey to send troops to the northern third of the island and splitting Cyprus along a UN-patrolled 'Green Line.' "
            "Turkish Cypriot leaders declared the Turkish Republic of Northern Cyprus in 1983, which the UN Security Council rejected; decades of reunification talks have not yet produced a final settlement."
        ),
    },
    "CRM": {
        "limited": True,
        "category": "disputed_territory",
        "statusLabel": "Disputed Territory (Ukraine / Russia)",
        "recognizingCount": None,
        "totalUnMembers": 193,
        "unStatus": "Internationally recognized by the UN General Assembly as part of Ukraine; annexed & administered by Russia since 2014",
        "disputedBetween": [
            {"iso3": "UKR", "name": "Ukraine", "role": "Internationally recognized sovereign"},
            {"iso3": "RUS", "name": "Russia", "role": "De facto administering power (since 2014)"},
        ],
        "summary": "Claimed by both Ukraine and Russia. The vast majority of UN member states (affirmed by UN General Assembly Resolution 68/262) recognize Crimea as part of Ukraine, while Russia has controlled and administered it since March 2014.",
        "history": (
            "Crimea was transferred from the Russian SFSR to the Ukrainian SSR within the Soviet Union in 1954 and became an autonomous republic inside independent Ukraine when the USSR dissolved in 1991. "
            "In February–March 2014, following political upheaval in Ukraine, Russian troops took control of the peninsula and Russia annexed Crimea after a disputed local referendum rejected by Ukraine, the EU, the U.S., and the United Nations. "
            "Today only a handful of countries recognize Russia's annexation, while Ukraine and most of the world continue to recognize Crimea as Ukrainian territory."
        ),
    },
    "PMR": {
        "limited": True,
        "category": "non_un_limited",
        "statusLabel": "De Facto Breakaway Region (Unrecognized by UN States)",
        "recognizingCount": 0,
        "totalUnMembers": 193,
        "unStatus": "Not a UN member state; all 193 UN member states recognize Transnistria as part of the Republic of Moldova",
        "disputedBetween": [
            {"iso3": "MDA", "name": "Moldova", "role": "Internationally recognized sovereign"},
        ],
        "summary": "Officially recognized by 0 UN member states (every UN country recognizes it as part of Moldova), though it has governed itself de facto since 1990 with its own parliament, police, and currency.",
        "history": (
            "As the Soviet Union began dissolving in 1990, many Russian- and Ukrainian-speaking residents living east of the Dniester River worried Moldova might unite with Romania and declared the breakaway 'Pridnestrovian Moldavian Republic.' "
            "Fighting broke out between Moldovan forces and separatists backed by the former Soviet 14th Army in 1992 before a ceasefire froze the conflict. "
            "Today Transnistria runs its own daily institutions, but no UN member state—not even Russia—formally recognizes it as an independent country."
        ),
    },
    "COK": {
        "limited": True,
        "category": "free_association",
        "statusLabel": "Self-Governing State in Free Association",
        "recognizingCount": 63,
        "totalUnMembers": 193,
        "unStatus": "Non-UN member (full member of WHO, UNESCO, and other UN agencies)",
        "summary": "Maintains formal diplomatic relations with over 63 countries (including the United States, recognized in 2023) while sharing citizenship and defense arrangements with New Zealand.",
        "history": (
            "Since 1965, the Cook Islands has governed itself completely independently in 'free association' with New Zealand—meaning Cook Islanders make all their own laws and foreign treaties while remaining New Zealand citizens. "
            "Because of this special partnership, some countries treat it as a fully sovereign state while others treat it as linked to New Zealand, and it has not applied for a separate UN General Assembly seat."
        ),
    },
    "NIU": {
        "limited": True,
        "category": "free_association",
        "statusLabel": "Self-Governing State in Free Association",
        "recognizingCount": 27,
        "totalUnMembers": 193,
        "unStatus": "Non-UN member (member of UNESCO and WHO)",
        "summary": "Maintains diplomatic relations with about 27 countries (including the United States, recognized in 2023) while remaining in free association with New Zealand.",
        "history": (
            "Niue became a self-governing Pacific nation in free association with New Zealand in 1974, giving it full control over domestic laws while New Zealand helps with defense and provides shared citizenship. "
            "Because Niue is tiny (under 2,000 residents) and linked with New Zealand, only some UN members have established formal bilateral diplomatic relations with it."
        ),
    },
    # UN Member States with Partial Non-Recognition
    "ISR": {
        "limited": True,
        "category": "un_member_partial",
        "statusLabel": "UN Member State (Partial Non-Recognition)",
        "recognizingCount": 165,
        "totalUnMembers": 193,
        "unStatus": "Full UN Member State (since 1949)",
        "summary": "A full UN member recognized by 165 of 193 UN member states; 28 countries (mostly in the Arab world and Iran) do not formally recognize Israel.",
        "history": (
            "Israel declared independence in 1948 following the UN partition plan for British-mandated Palestine and became a UN member in 1949. "
            "Because of the Arab–Israeli wars and the unresolved Israeli–Palestinian conflict, many Arab and Muslim-majority nations refused diplomatic recognition—though peace treaties and the 2020 Abraham Accords led countries such as Egypt, Jordan, the UAE, Bahrain, and Morocco to establish formal ties."
        ),
    },
    "CYP": {
        "limited": True,
        "category": "un_member_partial",
        "statusLabel": "UN Member State (Partial Non-Recognition)",
        "recognizingCount": 192,
        "totalUnMembers": 193,
        "unStatus": "Full UN Member State (since 1960) & EU Member",
        "summary": "Recognized by 192 of 193 UN member states; only Turkey does not recognize the Republic of Cyprus.",
        "history": (
            "Although the Republic of Cyprus is recognized worldwide as the legitimate government of the entire island, Turkey broke off recognition after the island was divided in 1974 and instead recognizes Northern Cyprus."
        ),
    },
    "PRK": {
        "limited": True,
        "category": "un_member_partial",
        "statusLabel": "UN Member State (Partial Non-Recognition)",
        "recognizingCount": 190,
        "totalUnMembers": 193,
        "unStatus": "Full UN Member State (since 1991)",
        "summary": "Recognized by 190 of 193 UN member states; not formally recognized by South Korea, Japan, or France (and several others lack active embassies).",
        "history": (
            "After World War II, the Korean Peninsula was split into Soviet-backed North Korea and U.S.-backed South Korea in 1948, followed by the 1950–1953 Korean War, which ended in an armistice rather than a formal peace treaty. "
            "Both Koreas historically claimed the whole peninsula, and Japan and France have withheld formal recognition due to the war's legacy, security concerns, and human rights issues."
        ),
    },
    "KOR": {
        "limited": True,
        "category": "un_member_partial",
        "statusLabel": "UN Member State (Partial Non-Recognition)",
        "recognizingCount": 192,
        "totalUnMembers": 193,
        "unStatus": "Full UN Member State (since 1991)",
        "summary": "Recognized by 192 of 193 UN member states; only North Korea does not formally recognize South Korea.",
        "history": (
            "South Korea and North Korea were created as separate states in 1948 following World War II. Although both joined the United Nations in 1991, neither government formally recognizes the other's sovereignty over the divided peninsula."
        ),
    },
    "CHN": {
        "limited": True,
        "category": "un_member_partial",
        "statusLabel": "UN Member State (Partial Non-Recognition)",
        "recognizingCount": 181,
        "totalUnMembers": 193,
        "unStatus": "Full UN Member State & Permanent UN Security Council Member",
        "summary": "Recognized by 181 of 193 UN member states; the 12 UN states that recognize Taiwan (Republic of China) do not maintain formal diplomatic ties with Beijing.",
        "history": (
            "Because both Beijing (PRC) and Taipei (ROC) historically maintained 'One China' diplomatic rules, foreign nations can hold formal embassy relations with only one of the two governments at a time."
        ),
    },
    "ARM": {
        "limited": True,
        "category": "un_member_partial",
        "statusLabel": "UN Member State (Partial Non-Recognition)",
        "recognizingCount": 192,
        "totalUnMembers": 193,
        "unStatus": "Full UN Member State (since 1992)",
        "summary": "Recognized by 192 of 193 UN member states; historically Pakistan did not formally recognize Armenia.",
        "history": (
            "When Armenia became independent from the Soviet Union in 1991, a territorial war erupted with neighboring Azerbaijan over the Nagorno-Karabakh region. "
            "In solidarity with Azerbaijan, Pakistan withheld formal diplomatic recognition of Armenia for decades, though regional peace talks have opened discussions on normalizing relations."
        ),
    },
}

# Priority major international hub IATA codes per ISO3 so large countries always show
# their iconic, busiest international gateways instead of alphabetical regional airports.
PRIORITY_AIRPORTS_BY_ISO3: dict[str, list[str]] = {
    "USA": ["ATL", "LAX", "JFK", "ORD", "DFW", "SFO"],
    "CAN": ["YYZ", "YVR", "YUL", "YYC"],
    "MEX": ["MEX", "CUN", "GDL", "MTY"],
    "BRA": ["GRU", "GIG", "BSB", "CNF"],
    "ARG": ["EZE", "AEP", "COR", "MDZ"],
    "PER": ["LIM", "CUZ", "AQP"],
    "COL": ["BOG", "MDE", "CTG", "CLO"],
    "CHL": ["SCL", "IQQ", "ANF"],
    "CRI": ["SJO", "LIR"],
    "CUB": ["HAV", "VRA", "SCU"],
    "JAM": ["MBJ", "KIN"],
    "ECU": ["UIO", "GYE"],
    "VEN": ["CCS", "MAR", "VLN"],
    "BOL": ["VVI", "LPB", "CBB"],
    "URY": ["MVD", "PDP"],
    "PRY": ["ASU", "AGT"],
    "PAN": ["PTY", "DAV"],
    "GTM": ["GUA", "FRS"],
    "DOM": ["PUJ", "SDQ", "STI"],
    "GBR": ["LHR", "LGW", "MAN", "EDI"],
    "FRA": ["CDG", "ORY", "NCE", "LYS"],
    "DEU": ["FRA", "MUC", "BER", "DUS"],
    "ITA": ["FCO", "MXP", "VCE", "NAP"],
    "ESP": ["MAD", "BCN", "PMI", "AGP"],
    "PRT": ["LIS", "OPO", "FAO"],
    "NLD": ["AMS", "EIN", "RTM"],
    "BEL": ["BRU", "CRL"],
    "CHE": ["ZRH", "GVA", "BSL"],
    "AUT": ["VIE", "SZG", "INN"],
    "SWE": ["ARN", "GOT", "MMX"],
    "NOR": ["OSL", "BGO", "TRD", "TOS"],
    "DNK": ["CPH", "BLL", "AAL"],
    "FIN": ["HEL", "OUL", "RVN"],
    "ISL": ["KEF", "RKV"],
    "IRL": ["DUB", "SNN", "ORK"],
    "POL": ["WAW", "KRK", "GDN"],
    "CZE": ["PRG", "BRQ"],
    "HUN": ["BUD", "DEB"],
    "ROU": ["OTP", "CLJ", "TSR"],
    "GRC": ["ATH", "SKG", "HER", "JTR"],
    "HRV": ["ZAG", "SPU", "DBV"],
    "UKR": ["KBP", "LWO", "ODS"],
    "RUS": ["SVO", "DME", "LED", "AER"],
    "TUR": ["IST", "SAW", "AYT", "ESB"],
    "JPN": ["HND", "NRT", "KIX", "CTS"],
    "CHN": ["PEK", "PKX", "PVG", "CAN", "HKG"],
    "TWN": ["TPE", "KHH", "TSA"],
    "KOR": ["ICN", "GMP", "PUS", "CJU"],
    "PRK": ["FNJ"],
    "IND": ["DEL", "BOM", "BLR", "MAA", "HYD"],
    "PAK": ["ISB", "KHI", "LHE"],
    "BGD": ["DAC", "CGP"],
    "LKA": ["CMB", "HRI"],
    "NPL": ["KTM", "BWA"],
    "BTN": ["PBH"],
    "THA": ["BKK", "DMK", "HKT", "CNX"],
    "VNM": ["SGN", "HAN", "DAD"],
    "IDN": ["CGK", "DPS", "SUB"],
    "PHL": ["MNL", "CEB", "CRK"],
    "MYS": ["KUL", "PEN", "BKI"],
    "SGP": ["SIN"],
    "KHM": ["PNH", "SAI"],
    "MMR": ["RGN", "MDL"],
    "LAO": ["VTE", "LPQ"],
    "MNG": ["UBN"],
    "KAZ": ["ALA", "NQZ"],
    "UZB": ["TAS", "SKD"],
    "SAU": ["JED", "RUH", "DMM", "MED"],
    "ARE": ["DXB", "AUH", "SHJ"],
    "QAT": ["DOH"],
    "KWT": ["KWI"],
    "OMN": ["MCT", "SLL"],
    "BHR": ["BAH"],
    "JOR": ["AMM", "AQJ"],
    "ISR": ["TLV", "ETM"],
    "LBN": ["BEY"],
    "IRQ": ["BGW", "EBL", "BSR"],
    "IRN": ["IKA", "MHD", "SYZ"],
    "EGY": ["CAI", "HRG", "SSH", "LXR"],
    "MAR": ["CMN", "RAK", "AGA", "TNG"],
    "DZA": ["ALG", "ORN", "CZL"],
    "TUN": ["TUN", "DJE", "NBE"],
    "LBY": ["MJI", "BEN"],
    "NGA": ["LOS", "ABV", "KAN"],
    "GHA": ["ACC", "KMS"],
    "SEN": ["DSS"],
    "CIV": ["ABJ"],
    "ETH": ["ADD", "DIR"],
    "KEN": ["NBO", "MBA"],
    "TZA": ["DAR", "JRO", "ZNZ"],
    "UGA": ["EBB"],
    "RWA": ["KGL"],
    "ZAF": ["JNB", "CPT", "DUR"],
    "NAM": ["WDH", "WVB"],
    "BWA": ["GBE", "MUB"],
    "ZWE": ["HRE", "VFA"],
    "ZMB": ["LUN", "LVI"],
    "MDG": ["TNR", "NOS"],
    "COD": ["FIH", "FBM"],
    "AGO": ["LAD", "NBJ"],
    "CMR": ["DLA", "NSI"],
    "SDN": ["KRT", "PZU"],
    "SOM": ["MGQ"],
    "SML": ["HGA", "BBO"],
    "NCY": ["ECN"],
    "XKX": ["PRN"],
    "CYP": ["LCA", "PFO"],
    "AUS": ["SYD", "MEL", "BNE", "PER"],
    "NZL": ["AKL", "CHC", "WLG", "ZQN"],
    "FJI": ["NAN", "SUV"],
    "PNG": ["POM", "LAE"],
    "WSM": ["APW"],
    "TON": ["TBU"],
    "VUT": ["VLI"],
    "SLB": ["HIR"],
    "GRL": ["GOH", "SFJ", "JAV"],
}

# Countries/territories without a commercial international airport inside their borders
NO_AIRPORT_NOTES: dict[str, dict] = {
    "VAT": {
        "note": "Too small for an airport runway! Visitors fly into Rome's Leonardo da Vinci–Fiumicino Airport (FCO) or Ciampino Airport (CIA) in Italy.",
        "nearestAirports": [
            {"iata": "FCO", "name": "Leonardo da Vinci–Fiumicino Airport (Nearest, in Italy)", "city": "Rome, Italy"},
        ],
    },
    "MCO": {
        "note": "No airport fits inside tiny Monaco—travelers fly into Nice Côte d'Azur Airport (NCE) in France and ride a 7-minute helicopter or 30-minute coastal train!",
        "nearestAirports": [
            {"iata": "NCE", "name": "Nice Côte d'Azur Airport (Nearest, in France)", "city": "Nice, France"},
        ],
    },
    "SMR": {
        "note": "San Marino has no commercial airport; travelers use Federico Fellini International Airport (RMI) or Bologna Airport (BLQ) in nearby Italy.",
        "nearestAirports": [
            {"iata": "RMI", "name": "Federico Fellini International Airport (Nearest, in Italy)", "city": "Rimini, Italy"},
            {"iata": "BLQ", "name": "Bologna Guglielmo Marconi Airport (Nearest, in Italy)", "city": "Bologna, Italy"},
        ],
    },
    "LIE": {
        "note": "Alpine Liechtenstein has no airport of its own—visitors fly into Zurich Airport (ZRH) in Switzerland and take a scenic train into the valley.",
        "nearestAirports": [
            {"iata": "ZRH", "name": "Zurich Airport (Nearest, in Switzerland)", "city": "Zurich, Switzerland"},
        ],
    },
    "AND": {
        "note": "Nestled high in the Pyrenees Mountains, Andorra has no airport inside its borders; travelers arrive via Barcelona (BCN) in Spain or Toulouse (TLS) in France.",
        "nearestAirports": [
            {"iata": "BCN", "name": "Josep Tarradellas Barcelona–El Prat Airport (Nearest, in Spain)", "city": "Barcelona, Spain"},
            {"iata": "TLS", "name": "Toulouse–Blagnac Airport (Nearest, in France)", "city": "Toulouse, France"},
        ],
    },
    "PSE": {
        "note": "Palestine currently has no operational commercial airport; international travelers typically fly via Queen Alia International Airport (AMM) in Jordan or Ben Gurion Airport (TLV) in Israel.",
        "nearestAirports": [
            {"iata": "AMM", "name": "Queen Alia International Airport (Nearest gateway, in Jordan)", "city": "Amman, Jordan"},
            {"iata": "TLV", "name": "Ben Gurion Airport (Nearest gateway, in Israel)", "city": "Tel Aviv, Israel"},
        ],
    },
    "ATA": {
        "note": "Antarctica has no commercial passenger airports—researchers arrive on specialized ski-equipped planes landing on blue-ice runways like McMurdo (NZWD) and Troll Airfield from New Zealand, Chile, or South Africa.",
        "nearestAirports": [
            {"iata": "CHC", "name": "Christchurch International Airport (Main Antarctic Gateway)", "city": "Christchurch, New Zealand"},
            {"iata": "PUQ", "name": "Presidente Carlos Ibáñez del Campo Airport (Antarctic Gateway)", "city": "Punta Arenas, Chile"},
        ],
    },
    "PMR": {
        "note": "Transnistria has no operational commercial passenger airport (Tiraspol Airfield is inactive for civilian flights). Travelers fly into Chișinău International Airport (RMO) in Moldova, about an hour's drive west!",
        "nearestAirports": [
            {"iata": "RMO", "name": "Chișinău International Airport (Nearest gateway, in Moldova)", "city": "Chișinău, Moldova"},
        ],
    },
}

# Explicit airport overrides for special polygons / territories where ISO2 isn't in OurAirports
EXPLICIT_AIRPORTS: dict[str, list[dict]] = {
    "SML": [
        {"iata": "HGA", "name": "Egal International Airport", "city": "Hargeisa"},
        {"iata": "BBO", "name": "Berbera Airport", "city": "Berbera"},
    ],
    "NCY": [
        {"iata": "ECN", "name": "Ercan International Airport", "city": "Nicosia (Lefkoşa)"},
    ],
    "ESH": [
        {"iata": "EUN", "name": "Hassan I Airport", "city": "Laayoune"},
        {"iata": "VIL", "name": "Dakhla Airport", "city": "Dakhla"},
    ],
    "XKX": [
        {"iata": "PRN", "name": "Pristina International Airport Adem Jashari", "city": "Pristina"},
    ],
    "CRM": [
        {"iata": "SIP", "name": "Simferopol International Airport (civilian flights suspended since 2022)", "city": "Simferopol"},
    ],
}
