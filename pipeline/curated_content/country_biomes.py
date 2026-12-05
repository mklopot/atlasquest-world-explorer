"""Country-specific biome landscape photos (actual places inside each country!).

Maps ISO3 -> { biome_id: (wikipedia_article_title, in_country_location_label) }.
When a country has a specific entry for a biome, the refresh pipeline fetches a
real Wikimedia Commons photograph taken in that country and displays its exact
location caption instead of a generic global biome photo.
"""

from __future__ import annotations

COUNTRY_BIOME_PHOTOS: dict[str, dict[str, tuple[str, str]]] = {
    "USA": {
        "temperate_forest": ("Great Smoky Mountains National Park", "Great Smoky Mountains, Tennessee / North Carolina"),
        "temperate_grassland": ("Tallgrass Prairie National Preserve", "Flint Hills Tallgrass Prairie, Kansas"),
        "arid_desert": ("Saguaro National Park", "Sonoran Desert, Arizona"),
    },
    "CAN": {
        "boreal_taiga": ("Banff National Park", "Canadian Boreal Forest & Rockies, Alberta"),
        "arctic_tundra": ("Quttinirpaaq National Park", "Arctic Tundra, Nunavut"),
        "alpine_mountains": ("Jasper National Park", "Canadian Rocky Mountains, Alberta"),
    },
    "MEX": {
        "arid_desert": ("Pinacate Peaks", "Sonoran Desert, Sonora"),
        "tropical_rainforest": ("Lacandon Jungle", "Lacandon Rainforest, Chiapas"),
        "cloud_forest": ("El Triunfo Biosphere Reserve", "Sierra Madre Cloud Forest, Chiapas"),
    },
    "BRA": {
        "amazon_rainforest": ("Amazon rainforest", "Amazon Basin, Brazil"),
        "savanna": ("Cerrado", "Cerrado Savanna, Central Brazil"),
        "wetlands": ("Pantanal", "Pantanal Wetlands, Mato Grosso"),
    },
    "ARG": {
        "temperate_grassland": ("Pampas", "Argentine Pampas Plains"),
        "alpine_mountains": ("Aconcagua", "Andes Mountains, Mendoza"),
        "polar_ice": ("Perito Moreno Glacier", "Patagonian Ice Field, Santa Cruz"),
    },
    "PER": {
        "alpine_mountains": ("Huascarán National Park", "Cordillera Blanca Andes, Peru"),
        "amazon_rainforest": ("Manú National Park", "Peruvian Amazon Rainforest"),
        "arid_desert": ("Huacachina", "Coastal Desert Dunes, Ica"),
    },
    "COL": {
        "tropical_rainforest": ("Amacayacu National Natural Park", "Colombian Amazon"),
        "cloud_forest": ("Cocora Valley", "Andean Cloud Forest, Quindío"),
        "coral_reef": ("Tayrona National Natural Park", "Caribbean Coast & Reefs, Colombia"),
    },
    "CHL": {
        "arid_desert": ("Valle de la Luna (Chile)", "Atacama Desert, Northern Chile"),
        "alpine_mountains": ("Torres del Paine National Park", "Patagonian Andes, Chile"),
        "temperate_rainforest": ("Valdivian temperate forests", "Valdivian Temperate Rainforest, Southern Chile"),
    },
    "CRI": {
        "cloud_forest": ("Monteverde Cloud Forest Reserve", "Monteverde Cloud Forest, Costa Rica"),
        "tropical_rainforest": ("Corcovado National Park", "Osa Peninsula Rainforest, Costa Rica"),
        "coral_reef": ("Cahuita National Park", "Caribbean Coral Reef, Costa Rica"),
    },
    "CUB": {
        "island_tropical": ("Varadero", "Tropical Coast, Cuba"),
        "coral_reef": ("Jardines de la Reina", "Caribbean Coral Reefs, Cuba"),
        "mangrove_coast": ("Zapata Swamp", "Zapata Wetlands & Mangroves, Cuba"),
    },
    "JAM": {
        "island_tropical": ("Negril", "Tropical Coastline, Jamaica"),
        "tropical_rainforest": ("Blue and John Crow Mountains National Park", "Blue Mountains Forest, Jamaica"),
        "coral_reef": ("Montego Bay", "Caribbean Reef Coast, Jamaica"),
    },
    "ECU": {
        "alpine_mountains": ("Cotopaxi National Park", "Andean Volcanoes, Ecuador"),
        "amazon_rainforest": ("Yasuni National Park", "Yasuní Amazon Rainforest, Ecuador"),
        "island_tropical": ("Galápagos Islands", "Galápagos Islands, Ecuador"),
    },
    "BOL": {
        "alpine_mountains": ("Sajama National Park", "Bolivian Andes Highlands"),
        "amazon_rainforest": ("Madidi National Park", "Madidi Amazon Rainforest, Bolivia"),
        "cold_desert": ("Eduardo Avaroa Andean Fauna National Reserve", "High-Altitude Altiplano Desert, Bolivia"),
    },
    "GBR": {
        "temperate_forest": ("New Forest", "Ancient Woodland, England"),
        "wetlands": ("The Broads", "Norfolk Broads Wetlands, England"),
        "fjords_coastal": ("Loch Lomond", "Glacial Sea Lochs & Highlands, Scotland"),
    },
    "FRA": {
        "temperate_forest": ("Vosges", "Vosges Woodlands, France"),
        "alpine_mountains": ("Mont Blanc", "French Alps"),
        "mediterranean": ("Calanques National Park", "Mediterranean Coast, Provence"),
    },
    "DEU": {
        "temperate_forest": ("Black Forest", "Black Forest (Schwarzwald), Germany"),
        "alpine_mountains": ("Bavarian Alps", "Bavarian Alps, Southern Germany"),
        "wetlands": ("Wadden Sea", "Wadden Sea Coastal Wetlands, Northern Germany"),
    },
    "ITA": {
        "mediterranean": ("Amalfi Coast", "Mediterranean Coast, Southern Italy"),
        "alpine_mountains": ("Dolomites", "Italian Dolomites Alps"),
        "temperate_forest": ("Abruzzo, Lazio and Molise National Park", "Apennine Forest, Central Italy"),
    },
    "ESP": {
        "mediterranean": ("Sierra Nevada (Spain)", "Andalusian Hills & Sierra Nevada, Spain"),
        "alpine_mountains": ("Picos de Europa", "Picos de Europa Mountains, Northern Spain"),
        "temperate_forest": ("Ordesa y Monte Perdido National Park", "Pyrenees Forest, Spain"),
    },
    "PRT": {
        "mediterranean": ("Algarve", "Sunny Mediterranean-Style Coast, Algarve"),
        "temperate_forest": ("Peneda-Gerês National Park", "Peneda-Gerês Forest, Northern Portugal"),
        "island_tropical": ("Madeira", "Subtropical Laurel Island, Madeira"),
    },
    "NLD": {
        "wetlands": ("De Biesbosch National Park", "Freshwater Wetlands, Netherlands"),
        "temperate_forest": ("De Hoge Veluwe National Park", "Veluwe Woodlands & Heath, Netherlands"),
        "fjords_coastal": ("Texel", "North Sea Dunes & Coast, Netherlands"),
    },
    "CHE": {
        "alpine_mountains": ("Matterhorn", "Swiss Alps"),
        "temperate_forest": ("Swiss National Park", "Engadin Forest, Switzerland"),
        "polar_ice": ("Aletsch Glacier", "Aletsch Glacier, Switzerland"),
    },
    "SWE": {
        "boreal_taiga": ("Sarek National Park", "Northern Boreal Forest, Sweden"),
        "arctic_tundra": ("Abisko National Park", "Arctic Lapland Tundra, Sweden"),
        "temperate_forest": ("Söderåsen National Park", "Beech Forest, Southern Sweden"),
    },
    "NOR": {
        "fjords_coastal": ("Geirangerfjord", "Glacial Fjord, Western Norway"),
        "boreal_taiga": ("Femundsmarka National Park", "Pine Taiga Forest, Norway"),
        "arctic_tundra": ("Hardangervidda", "Arctic Mountain Plateau, Norway"),
    },
    "ISL": {
        "volcanic_highlands": ("Landmannalaugar", "Geothermal Highlands, Iceland"),
        "polar_ice": ("Vatnajökull", "Vatnajökull Ice Cap, Iceland"),
        "arctic_tundra": ("Hornstrandir", "Subarctic Tundra, Westfjords"),
    },
    "FIN": {
        "boreal_taiga": ("Oulanka National Park", "Boreal Forest & Rivers, Finland"),
        "arctic_tundra": ("Urho Kekkonen National Park", "Arctic Fells, Finnish Lapland"),
        "wetlands": ("Saimaa", "Lake Saimaa Wetlands, Finland"),
    },
    "IRL": {
        "temperate_forest": ("Killarney National Park", "Oak Woodlands, County Kerry"),
        "wetlands": ("Connemara National Park", "Peat Bogs & Wetlands, Western Ireland"),
        "fjords_coastal": ("Cliffs of Moher", "Atlantic Sea Cliffs, Ireland"),
    },
    "POL": {
        "temperate_forest": ("Białowieża Forest", "Białowieża Primeval Forest, Poland"),
        "alpine_mountains": ("Tatra National Park, Poland", "Tatra Mountains, Southern Poland"),
        "wetlands": ("Biebrza National Park", "Biebrza Marshes, Poland"),
    },
    "GRC": {
        "mediterranean": ("Crete", "Mediterranean Coast & Hills, Greece"),
        "alpine_mountains": ("Mount Olympus", "Mount Olympus Range, Greece"),
        "island_tropical": ("Santorini", "Aegean Islands, Greece"),
    },
    "UKR": {
        "steppe": ("Askania-Nova", "Pontic Steppe Reserve, Southern Ukraine"),
        "temperate_forest": ("Carpathian National Nature Park", "Carpathian Forest, Western Ukraine"),
        "alpine_mountains": ("Hoverla", "Carpathian Mountains, Ukraine"),
    },
    "RUS": {
        "boreal_taiga": ("Olkhon Island", "Siberian Taiga & Lake Baikal"),
        "arctic_tundra": ("Putorana Plateau", "Russian Arctic Tundra"),
        "steppe": ("Altai Mountains", "Steppe & Foothills, Southern Russia"),
    },
    "LVA": {
        "boreal_taiga": ("Gauja National Park", "Gauja River Pine & Mixed Forest, Latvia"),
        "temperate_forest": ("Slītere National Park", "Coastal Broadleaf Forest, Latvia"),
        "wetlands": ("Ķemeri National Park", "Ķemeri Raised Bog Wetlands, Latvia"),
        "fjords_coastal": ("Cape Kolka", "Baltic Sea Coastline, Latvia"),
    },
    "EST": {
        "boreal_taiga": ("Lahemaa National Park", "Lahemaa Forest & Bogs, Estonia"),
        "temperate_forest": ("Soomaa National Park", "Soomaa Floodplain Forest, Estonia"),
        "fjords_coastal": ("Saaremaa", "Baltic Coast, Estonia"),
    },
    "LTU": {
        "boreal_taiga": ("Aukštaitija National Park", "Lake & Pine Forest, Lithuania"),
        "temperate_forest": ("Dzūkija National Park", "Pine & Mixed Forest, Lithuania"),
        "fjords_coastal": ("Curonian Spit", "Curonian Spit Sand Dunes, Lithuania"),
    },
    "DNK": {
        "temperate_forest": ("Mols Bjerge National Park", "Coastal Woodlands & Hills, Denmark"),
        "wetlands": ("Wadden Sea National Park", "Coastal Marshlands, Denmark"),
        "fjords_coastal": ("Møns Klint", "Chalk Sea Cliffs, Denmark"),
    },
    "AUT": {
        "alpine_mountains": ("Hohe Tauern", "Austrian Alps"),
        "temperate_forest": ("Vienna Woods", "Temperate Woodlands, Austria"),
        "polar_ice": ("Pasterze Glacier", "Alpine Glacier, Austria"),
    },
    "BEL": {
        "temperate_forest": ("Ardennes", "Ardennes Forest, Southern Belgium"),
        "wetlands": ("High Fens", "High Fens Peatlands, Belgium"),
        "fjords_coastal": ("Belgian Coast", "North Sea Dunes, Belgium"),
    },
    "CZE": {
        "temperate_forest": ("Bohemian Switzerland", "Sandstone Forest, Czechia"),
        "alpine_mountains": ("Krkonoše", "Giant Mountains, Czechia"),
        "wetlands": ("Šumava National Park", "Šumava Forest & Peat Bogs, Czechia"),
    },
    "HRV": {
        "mediterranean": ("Dalmatia", "Adriatic Mediterranean Coast, Croatia"),
        "temperate_forest": ("Plitvice Lakes National Park", "Plitvice Forest & Lakes, Croatia"),
        "alpine_mountains": ("Velebit", "Dinaric Alps, Croatia"),
    },
    "JPN": {
        "temperate_forest": ("Nikkō National Park", "Autumn Temperate Forest, Japan"),
        "alpine_mountains": ("Japanese Alps", "Japanese Alps, Honshu"),
        "coral_reef": ("Kerama Islands", "Subtropical Coral Reefs, Okinawa"),
    },
    "CHN": {
        "temperate_forest": ("Jiuzhaigou", "Temperate Mountain Forest, Sichuan"),
        "cold_desert": ("Taklamakan Desert", "Desert Dunes, Western China"),
        "alpine_mountains": ("Zhangjiajie National Forest Park", "Mountain Peaks, Hunan / Tibet"),
    },
    "TWN": {
        "cloud_forest": ("Alishan National Scenic Area", "Alishan Mountain Cloud Forest, Taiwan"),
        "tropical_rainforest": ("Taroko National Park", "Taroko Gorge Forest, Taiwan"),
        "coral_reef": ("Kenting National Park", "Coral Coast, Southern Taiwan"),
    },
    "KOR": {
        "temperate_forest": ("Seoraksan National Park", "Seoraksan Autumn Forest, South Korea"),
        "alpine_mountains": ("Hallasan", "Volcanic Peaks, Jeju Island"),
        "island_tropical": ("Jeju Island", "Volcanic Coast, Jeju Island"),
    },
    "IND": {
        "tropical_rainforest": ("Western Ghats", "Western Ghats Rainforest, India"),
        "alpine_mountains": ("Valley of Flowers National Park", "Himalayan Meadows, Uttarakhand"),
        "hot_desert": ("Thar Desert", "Thar Desert, Rajasthan"),
    },
    "NPL": {
        "alpine_mountains": ("Sagarmatha National Park", "Himalayan Peaks, Nepal"),
        "polar_ice": ("Khumbu Glacier", "Himalayan Glaciers, Nepal"),
        "tropical_rainforest": ("Chitwan National Park", "Subtropical Terai Jungle, Nepal"),
    },
    "THA": {
        "tropical_rainforest": ("Khao Sok National Park", "Khao Sok Ancient Rainforest, Thailand"),
        "coral_reef": ("Ko Lipe", "Andaman Sea Coral Reefs, Thailand"),
        "mangrove_coast": ("Phang Nga Bay", "Mangrove Limestone Coast, Thailand"),
    },
    "VNM": {
        "tropical_rainforest": ("Phong Nha-Kẻ Bàng National Park", "Karst Rainforest, Central Vietnam"),
        "mangrove_coast": ("Mekong Delta", "Mekong Delta Wetlands, Southern Vietnam"),
        "coral_reef": ("Phú Quốc", "Tropical Island Reefs, Vietnam"),
    },
    "IDN": {
        "tropical_rainforest": ("Gunung Leuser National Park", "Sumatran Tropical Rainforest, Indonesia"),
        "coral_reef": ("Misool", "Raja Ampat Coral Reefs, Indonesia"),
        "mangrove_coast": ("Komodo National Park", "Coastal Mangroves & Islands, Indonesia"),
    },
    "PHL": {
        "island_tropical": ("El Nido, Palawan", "Limestone Tropical Islands, Palawan"),
        "coral_reef": ("Tubbataha Reef", "Tubbataha Coral Reefs, Philippines"),
        "tropical_rainforest": ("Mount Apo", "Mountain Rainforest, Mindanao"),
    },
    "SGP": {
        "tropical_rainforest": ("Bukit Timah Nature Reserve", "Primary Rainforest Reserve, Singapore"),
        "mangrove_coast": ("Chek Jawa", "Coastal Wetlands, Singapore"),
        "coral_reef": ("Sisters' Islands Marine Park", "Coral Reef Marine Park, Singapore"),
    },
    "MYS": {
        "tropical_rainforest": ("Taman Negara", "130-Million-Year-Old Rainforest, Malaysia"),
        "coral_reef": ("Sipadan", "Borneo Coral Reefs, Sabah"),
        "mangrove_coast": ("Langkawi", "Mangrove Geopark, Malaysia"),
    },
    "PAK": {
        "alpine_mountains": ("Hunza Valley", "Karakoram Mountains, Northern Pakistan"),
        "hot_desert": ("Cholistan Desert", "Cholistan Desert, Punjab"),
        "river_valley_oasis": ("Indus River", "Fertile Indus River Valley, Pakistan"),
    },
    "BTN": {
        "alpine_mountains": ("Jigme Dorji National Park", "Himalayan Highlands, Bhutan"),
        "temperate_forest": ("Phobjikha Valley", "Pine Forest Valley, Bhutan"),
        "cloud_forest": ("Royal Manas National Park", "Subtropical Cloud Forest, Bhutan"),
    },
    "MNG": {
        "steppe": ("Orkhon Valley", "Mongolian Grasslands Steppe"),
        "cold_desert": ("Gobi Desert", "Gobi Desert Dunes, Southern Mongolia"),
        "alpine_mountains": ("Altai Tavan Bogd National Park", "Altai Mountains, Western Mongolia"),
    },
    "KAZ": {
        "steppe": ("Kazakh Steppe", "Great Kazakh Steppe"),
        "alpine_mountains": ("Ile-Alatau National Park", "Tian Shan Mountains, Kazakhstan"),
        "cold_desert": ("Altyn-Emel National Park", "Singing Sand Dunes, Kazakhstan"),
    },
    "AUS": {
        "outback_scrub": ("Uluru", "Red Centre Outback, Northern Territory"),
        "coral_reef": ("Great Barrier Reef", "Great Barrier Reef, Queensland"),
        "tropical_rainforest": ("Daintree Rainforest", "Daintree Rainforest, Queensland"),
    },
    "NZL": {
        "temperate_rainforest": ("Fiordland National Park", "Temperate Rainforest, South Island"),
        "alpine_mountains": ("Aoraki / Mount Cook National Park", "Southern Alps, New Zealand"),
        "fjords_coastal": ("Milford Sound", "Glacial Fjord, South Island"),
    },
    "FJI": {
        "coral_reef": ("Great Astrolabe Reef", "Soft Coral Reefs, Fiji"),
        "island_tropical": ("Monuriki", "Mamanuca Tropical Islands, Fiji"),
        "tropical_rainforest": ("Bouma National Heritage Park", "Rainforest Waterfalls, Taveuni"),
    },
    "PNG": {
        "tropical_rainforest": ("Mount Wilhelm", "Lush Jungle Highlands, Papua New Guinea"),
        "cloud_forest": ("Mount Wilhelm", "Highland Cloud Forest, Papua New Guinea"),
        "coral_reef": ("Rabaul", "Coral Sea Reefs & Bay, Papua New Guinea"),
    },
    "ATA": {
        "polar_ice": ("Ross Ice Shelf", "Antarctic Ice Sheet & Glaciers"),
        "arctic_tundra": ("Paradise Harbour", "Rocky Polar Coast, Antarctic Peninsula"),
    },
    "EGY": {
        "hot_desert": ("White Desert National Park", "Sahara White Desert, Egypt"),
        "river_valley_oasis": ("Aswan", "Fertile Nile River Valley, Egypt"),
        "coral_reef": ("Ras Muhammad National Park", "Red Sea Coral Reefs, Sinai"),
    },
    "MAR": {
        "hot_desert": ("Erg Chebbi", "Sahara Sand Dunes, Merzouga"),
        "mediterranean": ("Rif", "Mediterranean Hills, Northern Morocco"),
        "alpine_mountains": ("High Atlas", "High Atlas Mountains, Morocco"),
    },
    "KEN": {
        "savanna": ("Maasai Mara", "Maasai Mara Savanna, Kenya"),
        "alpine_mountains": ("Mount Kenya", "Mount Kenya Highlands"),
        "coral_reef": ("Watamu Marine National Park", "Indian Ocean Coral Reefs, Kenya"),
    },
    "TZA": {
        "savanna": ("Serengeti National Park", "Serengeti Savanna Plains, Tanzania"),
        "alpine_mountains": ("Mount Kilimanjaro", "Mount Kilimanjaro, Tanzania"),
        "coral_reef": ("Zanzibar", "Zanzibar Coral Lagoons, Tanzania"),
    },
    "ETH": {
        "alpine_mountains": ("Simien Mountains National Park", "Simien Mountain Highlands, Ethiopia"),
        "savanna": ("Omo National Park", "Southern Savanna, Ethiopia"),
        "hot_desert": ("Dallol (hydrothermal system)", "Danakil Geothermal Desert, Afar"),
    },
    "NGA": {
        "tropical_rainforest": ("Cross River National Park", "Cross River Rainforest, Nigeria"),
        "savanna": ("Yankari Game Reserve", "West African Savanna, Bauchi"),
        "mangrove_coast": ("Lekki Conservation Centre", "Coastal Mangroves & Canopy, Nigeria"),
    },
    "GHA": {
        "tropical_rainforest": ("Kakum National Park", "Kakum Rainforest Canopy, Ghana"),
        "savanna": ("Mole National Park", "Northern Savanna, Ghana"),
        "mangrove_coast": ("Elmina Castle", "Atlantic Coast & Lagoons, Ghana"),
    },
    "ZAF": {
        "savanna": ("Kruger National Park", "Kruger Lowveld Savanna, South Africa"),
        "mediterranean": ("Table Mountain National Park", "Cape Fynbos Shrubland, Cape Town"),
        "hot_desert": ("Augrabies Falls National Park", "Kalahari Semi-Desert, Northern Cape"),
    },
    "MDG": {
        "tropical_rainforest": ("Andasibe-Mantadia National Park", "Eastern Rainforest, Madagascar"),
        "tropical_dry_forest": ("Avenue of the Baobabs", "Western Baobab Dry Forest, Madagascar"),
        "coral_reef": ("Nosy Be", "Indian Ocean Coral Reefs, Madagascar"),
    },
    "COD": {
        "tropical_rainforest": ("Salonga National Park", "Congo Basin Rainforest, DR Congo"),
        "savanna": ("Garamba National Park", "Northern Savanna, DR Congo"),
        "alpine_mountains": ("Rwenzori Mountains", "Rwenzori Peaks, Eastern DR Congo"),
    },
    "NAM": {
        "hot_desert": ("Sossusvlei", "Namib Red Sand Dunes, Namibia"),
        "savanna": ("Etosha National Park", "Etosha Savanna & Salt Pan, Namibia"),
        "fjords_coastal": ("Skeleton Coast", "Atlantic Desert Coast, Namibia"),
    },
    "BWA": {
        "savanna": ("Okavango Delta", "Okavango Inland Delta, Botswana"),
        "hot_desert": ("Makgadikgadi Pan", "Kalahari Salt Pans, Botswana"),
    },
    "TUR": {
        "mediterranean": ("Ölüdeniz", "Turquoise Mediterranean Coast, Turkey"),
        "steppe": ("Cappadocia", "Anatolian Steppe & Valleys, Turkey"),
        "alpine_mountains": ("Kaçkar Mountains", "Black Sea Alpine Peaks, Turkey"),
    },
    "SAU": {
        "hot_desert": ("Rub' al Khali", "Empty Quarter Sand Dunes, Saudi Arabia"),
        "coral_reef": ("Farasan Islands", "Red Sea Coral Reefs, Saudi Arabia"),
        "alpine_mountains": ("Asir Mountains", "Misty Asir Highlands, Southern Saudi Arabia"),
    },
    "ARE": {
        "hot_desert": ("Liwa Oasis", "Arabian Desert Dunes, Abu Dhabi"),
        "coral_reef": ("Fujairah", "Gulf of Oman Reefs, UAE"),
        "mangrove_coast": ("Mangrove National Park, Abu Dhabi", "Coastal Mangroves, Abu Dhabi"),
    },
    "JOR": {
        "hot_desert": ("Wadi Rum", "Wadi Rum Red Sandstone Desert, Jordan"),
        "mediterranean": ("Ajloun Forest Reserve", "Oak & Pistachio Forest, Northern Jordan"),
        "coral_reef": ("Aqaba", "Red Sea Coral Reefs, Aqaba"),
    },
    "IRN": {
        "cold_desert": ("Dasht-e Lut", "Lut Desert, Southeastern Iran"),
        "alpine_mountains": ("Mount Damavand", "Alborz Mountains, Iran"),
        "steppe": ("Zagros Mountains", "Zagros Foothills & Steppe, Iran"),
    },
    "ISR": {
        "mediterranean": ("Mount Carmel", "Mediterranean Woodlands, Northern Israel"),
        "hot_desert": ("Negev", "Negev Desert Canyons, Southern Israel"),
        "coral_reef": ("Eilat", "Red Sea Coral Reef Reserve, Eilat"),
    },
    "PSE": {
        "mediterranean": ("Wadi Qelt", "Mediterranean Hills & Valleys, West Bank"),
        "hot_desert": ("Judaean Desert", "Desert Cliffs near the Dead Sea"),
        "river_valley_oasis": ("Jericho", "Jordan Valley Oasis, Jericho"),
    },
    "XKX": {
        "temperate_forest": ("Rugova Canyon", "Rugova Mountain Forest, Kosovo"),
        "alpine_mountains": ("Šar Mountains", "Šar Alpine Peaks, Southern Kosovo"),
        "temperate_grassland": ("Mirusha Waterfalls", "Hills & Valleys, Central Kosovo"),
    },
    "CYP": {
        "mediterranean": ("Akamas", "Mediterranean Peninsula, Cyprus"),
        "alpine_mountains": ("Troodos Mountains", "Troodos Pine Mountains, Cyprus"),
        "island_tropical": ("Cape Greco", "Turquoise Sea Cliffs, Cyprus"),
    },
    "NCY": {
        "mediterranean": ("Kyrenia Mountains", "Kyrenia Coastal Hills, Northern Cyprus"),
        "island_tropical": ("Golden Beach, Cyprus", "Golden Beaches, Karpas Peninsula"),
    },
    "SML": {
        "hot_desert": ("Berbera", "Arid Coastal Plains, Somaliland"),
        "savanna": ("Daallo Mountain", "Cal Madow Highlands, Somaliland"),
    },
    "ESH": {
        "hot_desert": ("Sahara", "Atlantic Sahara Plains, Western Sahara"),
        "coral_reef": ("Dakhla, Western Sahara", "Dakhla Atlantic Lagoon, Western Sahara"),
    },
    "GRL": {
        "polar_ice": ("Russell Glacier (Greenland)", "Greenland Ice Sheet"),
        "arctic_tundra": ("Ittoqqortoormiit", "Arctic Tundra & Fjords, Greenland"),
        "fjords_coastal": ("Ilulissat Icefjord", "Glacial Fjord, Western Greenland"),
    },
    "PRK": {
        "temperate_forest": ("Mount Kumgang", "Diamond Mountain Forests, North Korea"),
        "alpine_mountains": ("Paektu Mountain", "Mount Paektu Highlands"),
        "boreal_taiga": ("Kaema Plateau", "Northern Conifer Highlands"),
    },
    "CRM": {
        "temperate_grassland": ("Sivash", "Northern Crimean Steppe & Sivash Lagoons"),
        "alpine_mountains": ("Crimean Mountains", "Crimean Mountains & Ai-Petri Cliffs"),
        "mediterranean": ("Yalta", "Sub-Mediterranean Southern Coast, Yalta"),
    },
    "PMR": {
        "temperate_grassland": ("Dniester", "Fertile Dniester Steppe & Farmland, Transnistria"),
        "river_valley_oasis": ("Dniester", "Winding Dniester River Valley, near Tiraspol"),
        "temperate_forest": ("Camenca", "Northern Wooded Hills, Camenca"),
    },
    "VAT": {
        "mediterranean": ("Gardens of Vatican City", "Vatican Gardens, Vatican City"),
    },
    "GEO": {
        "alpine_mountains": ("Kazbegi National Park", "Greater Caucasus Mountains, Kazbegi"),
        "temperate_forest": ("Kakheti", "Caucasus Mountain Forests, Kakheti"),
    },
    "ARM": {
        "temperate_forest": ("Dilijan National Park", "Dilijan Mountain Forests, Armenia"),
    },
    "AZE": {
        "alpine_mountains": ("Shahdag National Park", "Greater Caucasus Peaks, Shahdag"),
    },
    "UGA": {
        "savanna": ("Kidepo Valley National Park", "Kidepo Valley Tropical Savanna, Uganda"),
        "alpine_mountains": ("Rwenzori Mountains", "Rwenzori Mountains ('Mountains of the Moon'), Uganda"),
        "wetlands": ("Queen Elizabeth National Park", "Queen Elizabeth Lakes & Wetlands, Uganda"),
    },
}
