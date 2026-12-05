"""Authentic, country-specific local festivals, celebrations & cultural traditions
for Africa, Asia, Oceania & Sub-Antarctic islands (replacing all generic
subregional non-food fallbacks).

Every entry has a real local festival/tradition name, accurate explanation, and
distinctive Wikipedia article for a verified Wikimedia Commons photograph.
"""

from __future__ import annotations

COUNTRY_TRADITIONS_AFRICA_ASIA_OCEANIA: dict[str, list[dict]] = {
    # =========================================================================
    # NORTHERN AFRICA
    # =========================================================================
    "DZA": [
        {
            "name": "Yennayer (Amazigh New Year) & Sebeiba Oasis Festival",
            "type": "Celebration",
            "note": "Every January 12, families celebrate the Amazigh New Year with festive seven-vegetable couscous, while Tuareg dancers in Djanet perform the UNESCO-listed Sebeiba drum-and-sword ceremony!",
            "wiki": "Yennayer",
        },
    ],
    "LBY": [
        {
            "name": "Ghadames Autumn Oasis Festival",
            "type": "Celebration",
            "note": "In the UNESCO whitewashed mud-brick oasis of Ghadames, Tuareg and Amazigh communities gather each October for camel races, traditional poetry, and desert folk music!",
            "wiki": "Ghadames",
        },
    ],
    "SDN": [
        {
            "name": "Omdurman Whirling Sufi Dhikr & Nubian Tambour Music",
            "type": "Tradition",
            "note": "Every Friday afternoon at Hamed al-Nil in Omdurman, devotional drummers and chanting circles celebrate peace and community alongside five-string Nubian lyre (kisir) melodies!",
            "wiki": "Omdurman",
        },
    ],
    "TUN": [
        {
            "name": "International Festival of the Sahara (Douz)",
            "type": "Celebration",
            "note": "Known as the 'Gateway to the Sahara,' Douz hosts four days of thrilling Bedouin camel marathons, desert horse riding, Bedouin poetry, and traditional wedding processions every December!",
            "wiki": "Douz",
        },
    ],
    # =========================================================================
    # WESTERN AFRICA
    # =========================================================================
    "BEN": [
        {
            "name": "Vodun Days (Fête du Vodoun in Ouidah)",
            "type": "Celebration",
            "note": "Every January 10 along Ouidah's Atlantic beach, Benin celebrates its official Vodun Heritage Day with twirling rainbow raffia Zangbeto guardians, Egungun masquerades, and royal drumming!",
            "wiki": "Zangbeto",
        },
    ],
    "BFA": [
        {
            "name": "FESPACO African Film Festival & FESTIMA Mask Festival",
            "type": "Celebration",
            "note": "Ouagadougou hosts Africa's largest cinema festival (FESPACO) every two years, while Dédougou's FESTIMA gathers towering carved leaf-and-wood Bwa butterfly masks from across West Africa!",
            "wiki": "FESPACO",
        },
    ],
    "CIV": [
        {
            "name": "Zaouli Mask Dance & Abissa Festival",
            "type": "Music & Dance",
            "note": "Gouro dancers perform the astonishingly fast-footed UNESCO-listed Zaouli mask dance, while Grand-Bassam's weeklong Abissa festival welcomes the N'zima New Year with royal drums!",
            "wiki": "Zaouli",
        },
    ],
    "CPV": [
        {
            "name": "Mindelo Carnival & Morna Music (Cesária Évora's Legacy)",
            "type": "Celebration",
            "note": "São Vicente's port city of Mindelo dazzles every February with elaborate samba-inspired Carnival floats, while evenings echo with UNESCO-listed soulful acoustic Morna ballads!",
            "wiki": "Morna (music)",
        },
    ],
    "GIN": [
        {
            "name": "Dundunba (Dance of the Strong Men) & Balafon Heritage",
            "type": "Music & Dance",
            "note": "Born in Upper Guinea's Malinké villages, energetic Dundunba barrel-drum gatherings and the sacred 800-year-old Sosso Bala xylophone anchor Guinea's legendary percussion heritage!",
            "wiki": "Balafon",
        },
    ],
    "GMB": [
        {
            "name": "Kankurang Bark-Mask Festival & Roots Homecoming",
            "type": "Celebration",
            "note": "In Janjanbureh and Mandinka towns, the UNESCO-listed Kankurang—cloaked in reddish tree-bark strips—dances with protective drums during community rites of passage!",
            "wiki": "Kankurang",
        },
    ],
    "GNB": [
        {
            "name": "Bissau Carnival & Bijagós Vaca Bruto Bull Masks",
            "type": "Celebration",
            "note": "Every February, Bissau's streets fill with papier-mâché floats and dramatic Bijagós archipelago dancers wearing hand-carved horned Vaca Bruto (wild bull) wooden masks!",
            "wiki": "Bissagos Islands",
        },
    ],
    "LBR": [
        {
            "name": "Sande & Poro Masked Dance Heritage",
            "type": "Tradition",
            "note": "Across Liberia's communities, intricately carved wooden ceremonial masks, stilt-walking Gbetu masqueraders, and vibrant hand-woven country cloth honor storytelling and elder wisdom!",
            "wiki": "Country cloth",
        },
    ],
    "MLI": [
        {
            "name": "Festival sur le Niger (Ségou) & Sanké Mô Fishing Festival",
            "type": "Celebration",
            "note": "On the banks of the Niger River in Ségou, West Africa's greatest kora harpists and puppet theater troupes gather each February alongside Dogon cliffside Dama stilt-mask dances!",
            "wiki": "Dogon people",
        },
    ],
    "MRT": [
        {
            "name": "Chinguetti Festival of Ancient Cities & Tidinit Lute",
            "type": "Celebration",
            "note": "Each year, Mauritania's historic desert caravan towns (Chinguetti, Ouadane, Tichitt, Oualata) celebrate centuries-old family manuscript libraries with camel parades and tidinit lute music!",
            "wiki": "Chinguetti",
        },
    ],
    "NER": [
        {
            "name": "Guérewol (Wodaabe Dance Festival) & Cure Salée",
            "type": "Celebration",
            "note": "At the end of the rainy season near Ingall, nomadic Wodaabe communities gather for the colorful Guérewol—a multi-day celebration of intricate face painting, feathered hats, and choral yaake dances!",
            "wiki": "Guérewol",
        },
    ],
    "SEN": [
        {
            "name": "Laamb (Senegalese Wrestling) & Saint-Louis Jazz Festival",
            "type": "Culture",
            "note": "Combining traditional drumming, mystical chants, and athletic arena bouts, Laamb wrestling fills Dakar stadiums—while every May, historic Saint-Louis swings with Africa's top jazz festival!",
            "wiki": "Senegalese wrestling",
        },
    ],
    "SHN": [
        {
            "name": "St. Helena Day (21 May) & Jacob's Ladder Climb",
            "type": "Celebration",
            "note": "Every May 21, Jamestown celebrates its 1502 discovery with parades and street fairs beneath the famous 699-step Jacob's Ladder staircase climbing straight up Ladder Hill!",
            "wiki": "Jacob's Ladder (Saint Helena)",
        },
    ],
    "SLE": [
        {
            "name": "Lantern Parade (Freetown) & Sowei Mask Tradition",
            "type": "Celebration",
            "note": "Every spring, Freetown neighborhoods parade glowing wire-and-paper ship and animal lanterns built by local youth—alongside Mende women's renowned carved black-wood Sowei masks!",
            "wiki": "Sowei mask",
        },
    ],
    "TGO": [
        {
            "name": "Evala Traditional Wrestling (Kara) & Ekpé-Sosso New Year",
            "type": "Celebration",
            "note": "Every July in northern Togo's Kara mountains, Kabiyé youth compete in centuries-old Evala coming-of-age wrestling tournaments accompanied by cheering songs, whistles, and castanets!",
            "wiki": "Kara, Togo",
        },
    ],
    # =========================================================================
    # MIDDLE AFRICA
    # =========================================================================
    "AGO": [
        {
            "name": "Carnaval de Luanda & Semba Dance",
            "type": "Celebration",
            "note": "Along Luanda's palm-lined Marginal bayfront each February, colorful neighborhood dance groups compete to infectious Semba and Kuduro rhythms with whistles and hand-sewn banners!",
            "wiki": "Semba",
        },
    ],
    "CAF": [
        {
            "name": "Aka Polyphonic Singing & Sangha Forest Crafts",
            "type": "Music & Dance",
            "note": "Recognized by UNESCO, the Aka forest communities of southwestern Central African Republic weave interlocking multi-voice choral harmonies without a single conductor!",
            "wiki": "Aka people",
        },
    ],
    "CMR": [
        {
            "name": "Ngondo Water Festival (Douala) & Nguon Festival",
            "type": "Celebration",
            "note": "Every December on the Wouri River, Sawa communities hold thrilling 50-paddler pirogue canoe races and traditional wrestling during Ngondo—while Bamum artisans celebrate the UNESCO-listed Nguon!",
            "wiki": "Ngondo",
        },
    ],
    "COG": [
        {
            "name": "FESPAM Pan-African Music Festival (Brazzaville)",
            "type": "Music & Dance",
            "note": "Brazzaville—co-cradle of UNESCO-listed Congolese Rumba—hosts FESPAM, gathering legendary guitarists, horn sections, and dancers from across the continent along the Congo River!",
            "wiki": "Congolese rumba",
        },
    ],
    "GAB": [
        {
            "name": "Punu White-Mask Stilt Dances (Okuyi) & Ngombi Harp",
            "type": "Tradition",
            "note": "Across Gabon, agile stilt-dancers wearing serene white-kaolin Punu masks perform leaping Okuyi dances to the shimmering eight-string ngombi bow-harp!",
            "wiki": "Punu people",
        },
    ],
    "GNQ": [
        {
            "name": "Balélé Coastal Dance & Fang Mvet Storytelling",
            "type": "Music & Dance",
            "note": "Equatorial Guinea's celebrations unite lively coastal Balélé drum dances on Bioko Island with master Fang storytellers accompanying epic legends on the bamboo-stringed mvet harp-zither!",
            "wiki": "Mvett",
        },
    ],
    "SSD": [
        {
            "name": "Juba Traditional Wrestling & Cattle-Camp Song Traditions",
            "type": "Culture",
            "note": "In Mundari and Dinka communities along the White Nile, joyful rhythmic drum-and-jumping dances and friendly stadium wrestling tournaments bring villages together in celebration!",
            "wiki": "Mundari people",
        },
    ],
    "STP": [
        {
            "name": "Tchiloli Theater & Auto de Floripes",
            "type": "Celebration",
            "note": "Unique to São Tomé and Príncipe, outdoor village theater troupes in dazzling costumes and flutes stage centuries-old musical dramas blending Renaissance tales with African rhythms!",
            "wiki": "Tchiloli",
        },
    ],
    "TCD": [
        {
            "name": "FESTDARY Cultural Festival & Lake Chad Pirogue Races",
            "type": "Celebration",
            "note": "N'Djamena's annual Dary Festival showcases Chad's diverse Sahara, Sahel, and savanna heritages through decorated camel processions, kakaki trumpets, and traditional wrestling!",
            "wiki": "N'Djamena",
        },
    ],
    # =========================================================================
    # EASTERN AFRICA & INDIAN OCEAN
    # =========================================================================
    "BDI": [
        {
            "name": "Karyenda Royal Drummers of Gishora",
            "type": "Music & Dance",
            "note": "Inscribed by UNESCO, Burundi's iconic red-white-green-robed drummers balance heavy hollowed tree-trunk drums on their heads before leaping into thunderous, synchronized dance rhythms!",
            "wiki": "Royal Drummers of Burundi",
        },
    ],
    "COM": [
        {
            "name": "Anda (Comorian Grand Marriage Festival) & Twarab Music",
            "type": "Celebration",
            "note": "Comoros's joyous multi-day Grand Marriage (Anda) unites whole villages with embroidered kofia caps, spiced feasts, and melodic Swahili-Arab Twarab orchestras!",
            "wiki": "Moroni, Comoros",
        },
    ],
    "DJI": [
        {
            "name": "Afar & Somali Poetry & Traditional Sword Dances",
            "type": "Music & Dance",
            "note": "At national celebrations along the Red Sea, Afar and Somali performers showcase rhythmic clapping dances, oral poetry duels, and colorful woven nomad mats!",
            "wiki": "Afar people",
        },
    ],
    "ERI": [
        {
            "name": "Buna (Eritrean Coffee Ceremony) & Krar Lyre Music",
            "type": "Tradition",
            "note": "Hosts roast green coffee beans over glowing embers with frankincense, pouring three ceremonial rounds from a black clay jebena pot while friends share roasted barley (kolo) and krar melodies!",
            "wiki": "Coffee ceremony of Ethiopia and Eritrea",
        },
    ],
    "IOT": [
        {
            "name": "Chagossian Sega Tambour Music & Marine Reserve",
            "type": "Music & Dance",
            "note": "Rooted in the Chagos Archipelago, UNESCO-listed Sega Tambour pairs pulsing flat goatskin frame drums with rhythmic storytelling songs alongside one of Earth's largest coral sanctuaries!",
            "wiki": "Chagos Archipelago",
        },
    ],
    "MOZ": [
        {
            "name": "Timbila Xylophone Orchestras (Chopi Heritage)",
            "type": "Music & Dance",
            "note": "Inhambane's Chopi master musicians build entire orchestras of resonant wooden-key timbila xylophones—recognized by UNESCO for their complex multi-movement symphonies and dances!",
            "wiki": "Timbila",
        },
    ],
    "MUS": [
        {
            "name": "Sega Tipik Dance & Cavadee / Diwali Lantern Festivals",
            "type": "Celebration",
            "note": "Mauritius dances around beach bonfires to UNESCO-listed Sega ravanne drums—and celebrates Cavadee, Diwali, Eid, and Spring Festival together as a proud multicultural island!",
            "wiki": "Sega (genre)",
        },
    ],
    "MWI": [
        {
            "name": "Gule Wamkulu ('The Great Dance') & Lake of Stars Festival",
            "type": "Celebration",
            "note": "UNESCO-listed Chewa Gule Wamkulu masked dances celebrate community milestones, while the Lake of Stars arts festival fills Lake Malawi's golden beaches with music and poetry!",
            "wiki": "Gule Wamkulu",
        },
    ],
    "MYT": [
        {
            "name": "Debaa Sufi Song-Dance & Msinzano Sandalwood Beauty Paste",
            "type": "Tradition",
            "note": "Mahoran women perform graceful seated Debaa choral dances in vibrant salouva wraps and paint artistic golden msinzano sandalwood-paste patterns to protect skin from the tropical sun!",
            "wiki": "Mayotte",
        },
    ],
    "REU": [
        {
            "name": "Maloya Music & Fête Kaf (20 December)",
            "type": "Celebration",
            "note": "Every December 20, Réunion celebrates the 1848 abolition of slavery with UNESCO-listed Maloya music—driven by the kayamb sugarcane rattle and roulèr barrel drum!",
            "wiki": "Maloya",
        },
    ],
    "RWA": [
        {
            "name": "Kwita Izina (Baby Gorilla Naming) & Intore Warrior Dance",
            "type": "Celebration",
            "note": "Every September near Volcanoes National Park, Rwanda celebrates conservation by naming every newborn mountain gorilla alongside leaping Intore dancers in golden sisal headdresses!",
            "wiki": "Intore",
        },
    ],
    "SOM": [
        {
            "name": "Dhaanto Dance & Somali Oral Poetry ('Nation of Poets')",
            "type": "Music & Dance",
            "note": "Known as the 'Nation of Poets,' Somalia prizes intricate alliterative verse (gabay) alongside lively Dhaanto clapping-and-leaping dances performed at weddings and Eid celebrations!",
            "wiki": "Somali poetry",
        },
    ],
    "SYC": [
        {
            "name": "Festival Kreol & Moutya Drum Dance",
            "type": "Celebration",
            "note": "Every October in Victoria, Festival Kreol celebrates Creole art, storytelling, and UNESCO-listed Moutya—where goat-skin drums are warmed over an open fire before sunset beach dancing!",
            "wiki": "Moutya",
        },
    ],
    "UGA": [
        {
            "name": "Nyege Nyege Music Festival & Barkcloth Craft (Olubugo)",
            "type": "Tradition",
            "note": "Baganda artisans hammer mutuba fig-tree bark into soft terracotta UNESCO-listed barkcloth, while lively Bakisimba drum dances and Jinja's Nile music festivals fill the air with joy!",
            "wiki": "Barkcloth",
        },
    ],
    "ZMB": [
        {
            "name": "Kuomboka Royal Barge Ceremony (Barotseland)",
            "type": "Celebration",
            "note": "When the Zambezi floodplain fills each rainy season, Lozi paddlers in red berets row the black-and-white-striped Nalikwanda royal barge to higher ground amidst thunderous maoma drums!",
            "wiki": "Kuomboka",
        },
    ],
    "ZWE": [
        {
            "name": "Mbira Dzavadzimu Thumb Piano & Shona Stone Sculpture",
            "type": "Music & Dance",
            "note": "UNESCO-listed 22-key iron-and-wood mbira thumb pianos shimmer with hypnotic harmonies alongside Zimbabwe's world-renowned serpentine stone carvers!",
            "wiki": "Mbira",
        },
    ],
    # =========================================================================
    # SOUTHERN AFRICA
    # =========================================================================
    "BWA": [
        {
            "name": "Dithubaruba Cultural Festival & Setswana Basket Weaving",
            "type": "Celebration",
            "note": "Every September in Molepolole, Bakwena communities celebrate heritage with traditional polka-inspired tsutsube dances, praise poetry, and hand-coiled Okavango mokola palm baskets!",
            "wiki": "Botswana",
        },
    ],
    "LSO": [
        {
            "name": "Morija Arts & Cultural Festival & Basotho Blankets (Seanamarena)",
            "type": "Celebration",
            "note": "High in the Maloti Mountains, Basotho riders in iconic patterned wool blankets and conical mokorotlo straw hats gather at Morija for choral singing, mokhibo dances, and poetry!",
            "wiki": "Basotho blanket",
        },
    ],
    "SWZ": [
        {
            "name": "Umhlanga (Reed Dance) & Incwala First-Fruits Festival",
            "type": "Celebration",
            "note": "Every late August, tens of thousands of young Swazi women in beaded tassels and ankle rattles march singing with cut river reeds during the vibrant eight-day Umhlanga celebration!",
            "wiki": "Umhlanga (ceremony)",
        },
    ],
    # =========================================================================
    # WESTERN ASIA (MIDDLE EAST)
    # =========================================================================
    "BHR": [
        {
            "name": "Fjiri Pearl-Divers' Songs & Gergaoun Mid-Ramadan Night",
            "type": "Music & Dance",
            "note": "Recognized by UNESCO, Bahrain's hypnotic Fjiri sea-shanties echo centuries of Gulf pearl-diving boats—while children in bright robes sing door-to-door for sweets on Gergaoun night!",
            "wiki": "Fijri",
        },
    ],
    "IRQ": [
        {
            "name": "Iraqi Maqam Classical Music & Al-Mutanabbi Book Street",
            "type": "Music & Dance",
            "note": "Every Friday in Baghdad, historic Al-Mutanabbi Street overflows with open-air bookstalls, poets, and tea cafés echoing with UNESCO-listed Iraqi Maqam santur and oud ensembles!",
            "wiki": "Al-Mutanabbi Street",
        },
    ],
    "KWT": [
        {
            "name": "Hala February Festival & Traditional Diwaniya Gatherings",
            "type": "Celebration",
            "note": "Every February, Kuwait City illuminates with patriotic lights and desert heritage fairs—while year-round, neighborhood diwaniya salons bring friends together for cardamom coffee and debate!",
            "wiki": "Kuwait Towers",
        },
    ],
    "LBN": [
        {
            "name": "Baalbeck International Festival & Dabke Line Dance",
            "type": "Celebration",
            "note": "Every summer inside 2,000-year-old Roman temple columns at Baalbeck, orchestras and dancers perform—while Lebanese weddings burst with energetic hand-in-hand Dabke stomping lines!",
            "wiki": "Dabke",
        },
    ],
    "OMN": [
        {
            "name": "Muscat Festival & Al-Bar'ah Mountain Sword Dance",
            "type": "Celebration",
            "note": "Oman's UNESCO-listed Al-Bar'ah leaping dance, traditional silver khanjar daggers, aromatic Dhofar frankincense, and carved wooden dhow boatbuilding shine at Muscat's winter heritage festival!",
            "wiki": "Khanjar",
        },
    ],
    "QAT": [
        {
            "name": "Qatar Traditional Dhow Festival (Katara) & Garangao",
            "type": "Celebration",
            "note": "Every autumn along Katara's waterfront, wooden pearling dhows unfurl white lateen sails for diving contests and maritime music—while children celebrate Garangao with woven cloth candy bags!",
            "wiki": "Katara Cultural Village",
        },
    ],
    "SYR": [
        {
            "name": "Damascene Rose Harvest (Al-Mrah) & Aleppian Qudud Music",
            "type": "Tradition",
            "note": "Every May in the Qalamoun mountains, families pick fragrant UNESCO-listed Damascene roses at dawn for rosewater and jam, accompanied by Aleppo's beloved classical Qudud melodies!",
            "wiki": "Rosa × damascena",
        },
    ],
    "YEM": [
        {
            "name": "Al-Bar'a Highland Dance & Sana'a Stained-Glass Qamariya",
            "type": "Tradition",
            "note": "In Yemen's terraced mountain villages, agile circles of dancers in traditional jambiya belts perform the rapid Al-Bar'a drum dance beneath towering mud-brick houses glowing with colored qamariya windows!",
            "wiki": "Jambiya",
        },
    ],
    # =========================================================================
    # CENTRAL ASIA
    # =========================================================================
    "KGZ": [
        {
            "name": "World Nomad Games & Manas Epic Recitation",
            "type": "Celebration",
            "note": "Born on the shores of Lake Issyk-Kul, the World Nomad Games showcase thrilling eagle hunting, yurt-building races, and kok-boru horsemanship alongside UNESCO-listed Manas epic storytellers!",
            "wiki": "World Nomad Games",
        },
    ],
    "TJK": [
        {
            "name": "Navruz Spring Festival & Shashmaqom Classical Music",
            "type": "Celebration",
            "note": "On the March equinox, Tajik families cook sweet sprouted-wheat sumalak overnight while singing together, welcoming spring with colorful chakan embroidery and UNESCO-listed Shashmaqom melodies!",
            "wiki": "Samanak",
        },
    ],
    "TKM": [
        {
            "name": "Akhal-Teke Horse Day & Kushtdepdi Circle Dance",
            "type": "Celebration",
            "note": "Every April, Turkmenistan honors its shimmering metallic-coated Akhal-Teke horses with parades and races—alongside UNESCO-listed Kushtdepdi singing-and-whirling coastal dances!",
            "wiki": "Akhal-Teke",
        },
    ],
    "UZB": [
        {
            "name": "Sharq Taronalari (Samarkand Music Festival) & Suzani Embroidery",
            "type": "Celebration",
            "note": "Under the turquoise domes of Samarkand's Registan Square, musicians from 70+ nations gather for Sharq Taronalari alongside master artisans stitching silk ikat and bright floral suzani tapestries!",
            "wiki": "Suzani",
        },
    ],
    # =========================================================================
    # SOUTHERN ASIA
    # =========================================================================
    "AFG": [
        {
            "name": "Gudiparan Bazi (Kite-Flying) & Attan National Dance",
            "type": "Tradition",
            "note": "On breezy Fridays, Afghan skies fill with colorful handmade paper kites soaring above hilltops, while festive gatherings end in the whirling Attan circle dance driven by dhol drums!",
            "wiki": "Attan",
        },
    ],
    "BGD": [
        {
            "name": "Pohela Boishakh (Bengali New Year & Mangal Shobhajatra)",
            "type": "Celebration",
            "note": "Every April 14, millions in red-and-white saris and panjabis welcome the Bengali New Year at dawn with Tagore songs and Dhaka's UNESCO-listed Mangal Shobhajatra giant folk-art parade!",
            "wiki": "Pohela Boishakh",
        },
    ],
    "LKA": [
        {
            "name": "Kandy Esala Perahera (Festival of the Tooth)",
            "type": "Celebration",
            "note": "Every July–August in Kandy, torch-lit streets come alive for ten nights with Kandyan whip-crackers, fire-dancers, thunderous gata bera drummers, and richly caparisoned ceremonial elephants!",
            "wiki": "Kandy Esala Perahera",
        },
    ],
    "MDV": [
        {
            "name": "Bodu Beru (Big-Drum Dance) & Dhoni Boatbuilding",
            "type": "Music & Dance",
            "note": "On moonlit coral beaches, Maldivian drummers beat hollowed coconut-wood bodu beru drums starting slow and accelerating into joyful leaping dances beside curved hand-built wooden dhoni boats!",
            "wiki": "Boduberu",
        },
    ],
    # =========================================================================
    # EASTERN ASIA
    # =========================================================================
    "HKG": [
        {
            "name": "Cheung Chau Bun Festival & Tai Hang Fire Dragon Dance",
            "type": "Celebration",
            "note": "Each spring on Cheung Chau island, athletes race up towering bun-covered bamboo towers—and during Mid-Autumn, 300 performers carry a 67-meter incense-glowing fire dragon through Tai Hang!",
            "wiki": "Cheung Chau Bun Festival",
        },
    ],
    "MAC": [
        {
            "name": "Feast of the Drunken Dragon & Macau Grand Prix",
            "type": "Celebration",
            "note": "Every lunar April 8, Macau's fishmongers parade wooden dragon heads through historic Senado Square sharing longevity rice—uniting Cantonese heritage with Portuguese azulejo tile plazas!",
            "wiki": "Senado Square",
        },
    ],
    # =========================================================================
    # SOUTH-EASTERN ASIA
    # =========================================================================
    "KHM": [
        {
            "name": "Bonn Om Touk (Cambodian Water Festival) & Apsara Dance",
            "type": "Celebration",
            "note": "Every November when the Tonlé Sap River reverses direction, 400+ ornate 70-paddler longboats race past Phnom Penh's Royal Palace alongside graceful classical Khmer Apsara dancers!",
            "wiki": "Bon Om Touk",
        },
    ],
    "LAO": [
        {
            "name": "Pi Mai Lao (Lao New Year Water Blessing) & Baci Ceremony",
            "type": "Celebration",
            "note": "Every April, Luang Prabang welcomes the New Year with scented flower-water blessings, Mekong sand stupas, and warm Baci ceremonies tying white cotton blessing threads around guests' wrists!",
            "wiki": "Lao New Year",
        },
    ],
    "MMR": [
        {
            "name": "Thingyan Water Festival & Taunggyi Hot-Air Balloon Festival",
            "type": "Celebration",
            "note": "In April, joyful Thingyan water splashes wash away the old year—and each November, Shan State's Taunggyi launches giant hand-pasted paper balloons glowing with candles into the starry night sky!",
            "wiki": "Thingyan",
        },
    ],
    "TLS": [
        {
            "name": "Tais Handwoven Cloth & Likurai Welcome Dance",
            "type": "Tradition",
            "note": "Inscribed by UNESCO, Timorese weavers spend months creating patterned cotton tais textiles on backstrap looms—worn proudly during rhythmic Likurai drum-under-the-arm welcome dances!",
            "wiki": "Tais",
        },
    ],
    # =========================================================================
    # OCEANIA: POLYNESIA, MICRONESIA, MELANESIA & TERRITORIES
    # =========================================================================
    "ASM": [
        {
            "name": "Flag Day Fautasi Longboat Races & Siva Samoa",
            "type": "Celebration",
            "note": "Every April 17 in Pago Pago Harbor, 45-rower fautasi outrigger longboats sprint across the volcanic bay while villages compete in graceful siva dances and dazzling fire-knife siva afi!",
            "wiki": "Fautasi",
        },
    ],
    "COK": [
        {
            "name": "Te Maeva Nui (Constitution Week) & Ura Drum Dance",
            "type": "Celebration",
            "note": "Every August on Rarotonga, dancers from all 15 Cook Islands gather in woven pandanus skirts and flower ei crowns for thrilling slit-drum pate beats and ukulele float parades!",
            "wiki": "Cook Islands",
        },
    ],
    "NIU": [
        {
            "name": "Taoga Niue Village Show Days & Vaka Fishing Canoes",
            "type": "Celebration",
            "note": "Each of Niue's 14 villages hosts an annual Show Day with woven hiapo barkcloth displays, coconut-husking contests, traditional takalo dances, and handcrafted outrigger vaka canoes!",
            "wiki": "Hiapo",
        },
    ],
    "PCN": [
        {
            "name": "Bounty Day (23 January) & Miro Wood Carving",
            "type": "Tradition",
            "note": "Every January 23, Pitcairn's ~50 islanders commemorate their 1790 settlement with community feasts, rowing longboats, and crafting smooth hand-carved sharks and whales from Henderson Island miro wood!",
            "wiki": "Pitcairn Islands",
        },
    ],
    "PYF": [
        {
            "name": "Heiva i Tahiti & Hawaiki Nui Va'a Outrigger Race",
            "type": "Celebration",
            "note": "Every July in Papeete since 1881, thousands of Ori Tahiti dancers in woven vegetable-fiber costumes, stone-lifting athletes, and va'a canoe paddlers celebrate Polynesian pride!",
            "wiki": "Heiva i Tahiti",
        },
    ],
    "TKL": [
        {
            "name": "Fatele Song-and-Dance Gatherings",
            "type": "Music & Dance",
            "note": "Across Tokelau's three coral atolls, entire communities unite in the communal meeting house (fale) for joyful Fatele—rhythmic clapping songs played on wooden pokihi boxes that build faster and faster!",
            "wiki": "Fatele",
        },
    ],
    "TON": [
        {
            "name": "Heilala Festival & Lakalaka National Dance",
            "type": "Celebration",
            "note": "Every July in Nuku'alofa, Tonga celebrates with UNESCO-listed Lakalaka—hundreds of dancers standing in rows performing synchronized hand storytelling while singing rich multi-part harmonies!",
            "wiki": "Lakalaka",
        },
    ],
    "TUV": [
        {
            "name": "Te Ano Volleyball-Style Game & Fatele Festival",
            "type": "Celebration",
            "note": "On Funafuti's lagoon shores, Tuvaluans play fast-paced traditional Te Ano using woven pandanus-leaf balls and celebrate national days with spirited Fatele choral dancing!",
            "wiki": "Fatele",
        },
    ],
    "WLF": [
        {
            "name": "Kailao War-Paddle Dance & Siapo Tapa Cloth",
            "type": "Tradition",
            "note": "During royal katoaga feasts on Wallis and Futuna, men perform the synchronized Kailao paddle dance to slit-drum beats while artisans paint geometric brown-and-black siapo mulberry barkcloth!",
            "wiki": "Tapa cloth",
        },
    ],
    "WSM": [
        {
            "name": "Teuila Festival & Siva Afi (Samoan Fire-Knife Dance)",
            "type": "Celebration",
            "note": "Every September in Apia, Samoa's biggest cultural week showcases breathtaking flaming Siva Afi twirling, fautasi longboat races, fine-mat ('ie toga) weaving, and choir harmonies!",
            "wiki": "Fire knife",
        },
    ],
    "FSM": [
        {
            "name": "Yap Day (Stone Money & Bamboo Stick Dances)",
            "type": "Celebration",
            "note": "Every March 1 on Yap, communities gather beside giant carved limestone Rai money discs for synchronized seated and bamboo-stick dances, canoe carving, and traditional navigation demonstrations!",
            "wiki": "Rai stones",
        },
    ],
    "GUM": [
        {
            "name": "Liberation Day Parade & CHamoru Village Night Market",
            "type": "Celebration",
            "note": "Every Wednesday evening in Hagåtña, CHamoru Village comes alive with carved latte-stone crafts, woven coconut-palm baskets, and island dance alongside Guam's colorful July 21 Liberation parade!",
            "wiki": "Latte stone",
        },
    ],
    "KIR": [
        {
            "name": "Te Mwaie (Frigatebird-Inspired Dance) & Maneaba Gatherings",
            "type": "Music & Dance",
            "note": "Under towering thatched maneaba community roofs, I-Kiribati dancers mimic the soaring grace of the frigatebird with crisp outstretched arms, head turns, and ringing choral harmonies!",
            "wiki": "Maneaba",
        },
    ],
    "MHL": [
        {
            "name": "Waan Aelõñ in Majel (Traditional Outrigger Canoe Sailing)",
            "type": "Tradition",
            "note": "In Majuro, master builders teach students to carve swift pandanus-sailed walap and tipñol outrigger canoes while passing down wave-reading ocean navigation!",
            "wiki": "Outrigger canoe",
        },
    ],
    "MNP": [
        {
            "name": "Flame Tree Arts Festival (Saipan)",
            "type": "Celebration",
            "note": "Every April when Saipan's flame trees bloom bright scarlet, Chamorro and Carolinian artists share beaded mwar flower crowns, stick dances, and Pacific canoe voyaging traditions!",
            "wiki": "Delonix regia",
        },
    ],
    "NRU": [
        {
            "name": "Angam Day (26 October) & Frigatebird Catching Heritage",
            "type": "Celebration",
            "note": "Every October 26, Nauru celebrates Angam Day ('homecoming')—marking when the island's population recovered past 1,500 in 1932—with community sports, singing, and reef picnics!",
            "wiki": "Nauru",
        },
    ],
    "PLW": [
        {
            "name": "Palauan Storyboards (Itabori) & Bai Meeting Houses",
            "type": "Tradition",
            "note": "Master woodcarvers paint and carve Palauan legends onto mahogany storyboards inspired by the richly illustrated gable beams of traditional men's Bai meeting houses!",
            "wiki": "Bai (Palau)",
        },
    ],
    "NCL": [
        {
            "name": "Kanak Pilou Dance & Tjibaou Cultural Centre",
            "type": "Tradition",
            "note": "In Nouméa's soaring wooden-ribbed Tjibaou Cultural Centre and tribal villages, Kanak communities celebrate yam harvests with sculpted wooden spires (flèche faîtière) and rhythmic Pilou dances!",
            "wiki": "Jean-Marie Tjibaou Cultural Centre",
        },
    ],
    "SLB": [
        {
            "name": "Panpipe Orchestras ('Are'are Bamboo Music) & Tomoko War Canoes",
            "type": "Music & Dance",
            "note": "Solomon Islands musicians interlock giant tuned bamboo panpipes into shimmering polyphonic ensembles—alongside mother-of-pearl inlaid Tomoko ceremonial canoes!",
            "wiki": "Pan flute",
        },
    ],
    "VUT": [
        {
            "name": "Naghol (Pentecost Land Diving) & Sand Drawing",
            "type": "Celebration",
            "note": "Each spring on Pentecost Island, vine-ankled divers leap from 25-meter wooden towers to bless the yam harvest—while artists trace intricate UNESCO-listed single-line stories in volcanic sand!",
            "wiki": "Land diving",
        },
    ],
    "CCK": [
        {
            "name": "Hari Raya Aidilfitri & Jukong Sailboat Racing",
            "type": "Celebration",
            "note": "Cocos Malay families on Home Island celebrate Hari Raya with glowing oil lamps, traditional zapin dances, and sleek hand-built Jukong outrigger boat races across the turquoise lagoon!",
            "wiki": "Cocos (Keeling) Islands",
        },
    ],
    "CXR": [
        {
            "name": "Lunar New Year Lion Dances & Red Crab Migration Season",
            "type": "Celebration",
            "note": "Christmas Island uniquely celebrates Chinese Lunar New Year, Hari Raya, and Australian holidays side-by-side—while closing roads and building bridges each wet season for 50 million migrating red crabs!",
            "wiki": "Christmas Island red crab",
        },
    ],
    "NFK": [
        {
            "name": "Bounty Day (8 June) & Norf'k Heritage Picnics",
            "type": "Celebration",
            "note": "Every June 8, Norfolk Islanders dress in 19th-century period outfits to re-enact their 1856 Pitcairn ancestors' landing at Kingston Pier, followed by cricket and cliff-top community picnics!",
            "wiki": "Kingston and Arthur's Vale Historic Area",
        },
    ],
    # =========================================================================
    # SUB-ANTARCTIC TERRITORIES (distinct nature/heritage card for each!)
    # =========================================================================
    "ATF": [
        {
            "name": "Port-aux-Français Polar Research & King Penguin Colonies",
            "type": "Science",
            "note": "French meteorologists and marine biologists staff remote sub-Antarctic stations on Kerguelen and Crozet—home to some of the largest King Penguin colonies on Earth!",
            "wiki": "Port-aux-Français",
        },
    ],
    "BVT": [
        {
            "name": "Bouvetøya Glaciated Sub-Antarctic Nature Reserve",
            "type": "Nature & Science",
            "note": "One of the most remote islands on Earth (93% ice-covered!), protected by Norway since 1971 for automated weather stations and undisturbed fur seal and macaroni penguin colonies!",
            "wiki": "Bouvet Island",
        },
    ],
    "HMD": [
        {
            "name": "Mawson Peak (Big Ben) Active Sub-Antarctic Volcano",
            "type": "Nature & Science",
            "note": "This UNESCO World Heritage wilderness preserves Earth's only major sub-Antarctic islands with active volcanism, untouched glaciers, and zero introduced land species!",
            "wiki": "Mawson Peak",
        },
    ],
    "SGS": [
        {
            "name": "Grytviken Heritage Museum & Ernest Shackleton's Rest",
            "type": "Heritage",
            "note": "Visited by polar researchers and heritage ships, historic Grytviken preserves South Georgia's early Antarctic exploration history—including Sir Ernest Shackleton's famous 1916 rescue landing!",
            "wiki": "Grytviken",
        },
    ],
}
