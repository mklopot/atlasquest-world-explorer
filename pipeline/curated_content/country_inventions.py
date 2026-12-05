"""Specific, named inventions, innovations, and real inventors for countries
beyond the core deep-curated catalog, ensuring every country showcases concrete
items and real people rather than generic 'STEM traditions' blurbs.

Each entry maps ISO3 -> list of {"name": ..., "year": ..., "note": ..., "wiki": ...}.
"""

from __future__ import annotations

COUNTRY_INVENTIONS: dict[str, list[dict]] = {
    "LVA": [
        {
            "name": "Minox Subminiature Camera",
            "year": "1936",
            "note": "Invented in Riga by Walter Zapp—a tiny metal camera smaller than a candy bar that became the most famous spy camera of the 20th century!",
            "wiki": "Minox",
        },
        {
            "name": "Copper-Riveted Blue Jeans",
            "year": "1871",
            "note": "Riga-born tailor Jacob W. Davis invented copper-riveted denim work pants and patented them with Levi Strauss—creating modern blue jeans!",
            "wiki": "Jeans",
        },
        {
            "name": "VEF-12 & Spīdola Portable Transistor Radios",
            "year": "1960",
            "note": "Engineers at Riga's VEF factory built the iconic Spīdola, one of Europe's earliest mass-produced portable shortwave transistor radios.",
            "wiki": "Transistor radio",
        },
    ],
    "EST": [
        {
            "name": "Skype Internet Video Calling",
            "year": "2003",
            "note": "Engineered in Tallinn by Estonian programmers Ahti Heinla, Priit Kasesalu, Jaan Tallinn, and Toivo Annus—bringing free voice and video calls worldwide!",
            "wiki": "Skype",
        },
        {
            "name": "Schmidt Wide-Field Astronomical Telescope",
            "year": "1930",
            "note": "Invented by Estonian-born optician Bernhard Schmidt, letting astronomers photograph huge swaths of the night sky without lens distortion.",
            "wiki": "Schmidt camera",
        },
        {
            "name": "Starship Autonomous Delivery Robots",
            "year": "2014",
            "note": "Created in Tallinn by Ahti Heinla and Janus Friis—six-wheeled sidewalk robots that deliver groceries and campus meals around the world!",
            "wiki": "Starship Technologies",
        },
    ],
    "LTU": [
        {
            "name": "Multistage Rocketry Treatise (Artis Magnae Artilleriae)",
            "year": "1650",
            "note": "Lithuanian military engineer Kazimieras Simonavičius published detailed drawings of multistage rockets and delta-wing stabilizers 300 years before Apollo!",
            "wiki": "Multistage rocket",
        },
        {
            "name": "Femtosecond Scientific Lasers",
            "year": "1980s–Present",
            "note": "Physicist Algis Petras Piskarskas and Vilnius University teams built ultrafast optical parametric lasers now used in over half of the world's top physics labs.",
            "wiki": "Laser",
        },
    ],
    "HUN": [
        {
            "name": "The Rubik's Cube",
            "year": "1974",
            "note": "Invented in Budapest by architecture professor Ernő Rubik to help students visualize 3D geometry—now the world's best-selling puzzle toy!",
            "wiki": "Rubik's Cube",
        },
        {
            "name": "Modern Ballpoint Pen",
            "year": "1938",
            "note": "Invented by Hungarian journalist László Bíró using quick-drying newspaper ink and a tiny rolling ball tip—still called a 'biro' in many countries!",
            "wiki": "Ballpoint pen",
        },
        {
            "name": "Holography (3D Holograms)",
            "year": "1947",
            "note": "Invented by Budapest-born physicist Dennis Gabor, who won the 1971 Nobel Prize in Physics for discovering how to record 3D light waves.",
            "wiki": "Holography",
        },
    ],
    "HRV": [
        {
            "name": "Alternating Current (AC) Power & Induction Motor",
            "year": "1887",
            "note": "Born in Smiljan, Croatia, Nikola Tesla invented the AC induction motor and polyphase power system that lights homes across the planet!",
            "wiki": "Induction motor",
        },
        {
            "name": "Solid-Ink Fountain Pen & Mechanical Pencil",
            "year": "1906",
            "note": "Zagreb inventor Slavoljub Eduard Penkala patented the first automatic mechanical pencil and solid-ink fountain pen!",
            "wiki": "Mechanical pencil",
        },
        {
            "name": "The Necktie (Cravat)",
            "year": "1600s",
            "note": "Inspired by knotted silk scarves worn by Croatian cavalry regiments in France—French 'cravate' literally comes from 'Hrvat' (Croat)!",
            "wiki": "Necktie",
        },
    ],
    "SRB": [
        {
            "name": "Tesla Coil & Alternating Current Electricity",
            "year": "1888–1891",
            "note": "Serbian-American inventor Nikola Tesla revolutionized modern electricity, wireless radio transmission, and high-voltage transformers.",
            "wiki": "Tesla coil",
        },
        {
            "name": "Milankovitch Climate Cycles",
            "year": "1920s",
            "note": "Belgrade mathematician Milutin Milanković proved mathematically how slow shifts in Earth's tilt and orbit trigger Ice Ages over tens of thousands of years!",
            "wiki": "Milankovitch cycles",
        },
        {
            "name": "Pupin Loading Coils (Long-Distance Telephone)",
            "year": "1899",
            "note": "Serbian-American physicist Mihajlo Pupin invented inductance coils that multiplied the range of early telephone lines across continents.",
            "wiki": "Loading coil",
        },
    ],
    "ROU": [
        {
            "name": "Coandă-1910 Thermojet Aircraft & Coandă Effect",
            "year": "1910",
            "note": "Bucharest-born aerodynamics pioneer Henri Coandă built an early jet-propelled aircraft and discovered how fluid jets hug curved wing surfaces!",
            "wiki": "Coandă-1910",
        },
        {
            "name": "Patented Fountain Pen",
            "year": "1827",
            "note": "Romanian inventor Petrache Poenaru received the world's first fountain pen patent—an 'endless portable pen' using a swan quill ink reservoir!",
            "wiki": "Fountain pen",
        },
        {
            "name": "Early Pancreine (Insulin) Isolation",
            "year": "1921",
            "note": "Bucharest physiologist Nicolae Paulescu isolated a pancreatic extract that lowered blood sugar, an important step in diabetes research.",
            "wiki": "Insulin",
        },
    ],
    "BGR": [
        {
            "name": "Atanasoff–Berry Electronic Digital Computer",
            "year": "1939",
            "note": "Bulgarian-American physicist John Vincent Atanasoff built the first electronic digital computer using binary arithmetic and vacuum tubes.",
            "wiki": "Atanasoff–Berry computer",
        },
        {
            "name": "First Digital Electronic Wristwatch Prototype",
            "year": "1970",
            "note": "Bulgarian-born engineer Peter Petroff engineered the electronic movement behind the world's first digital LED wristwatch (Pulsar).",
            "wiki": "Digital clock",
        },
        {
            "name": "Lactobacillus bulgaricus Yogurt Discovery",
            "year": "1905",
            "note": "Microbiologist Stamen Grigorov discovered the beneficial bacteria responsible for fermenting traditional tangy Bulgarian yogurt.",
            "wiki": "Yogurt",
        },
    ],
    "SVK": [
        {
            "name": "Military & Aviation Parachute Patent",
            "year": "1913",
            "note": "Slovak inventor Štefan Banič patented an umbrella-like canvas parachute and famously jumped off a 15-story Washington, D.C. building to prove it worked!",
            "wiki": "Parachute",
        },
        {
            "name": "Steam & Gas Turbine Thermodynamics",
            "year": "1903",
            "note": "Liptovský Mikuláš-born engineer Aurel Stodola wrote the classic textbook on steam turbines and collaborated with Albert Einstein on an early heat pump.",
            "wiki": "Steam turbine",
        },
    ],
    "SVN": [
        {
            "name": "Rotating Space Station Blueprint (Noordung)",
            "year": "1929",
            "note": "Slovenian rocket engineer Herman Potočnik (pen name Noordung) published the first technical design for a wheel-shaped artificial-gravity space station!",
            "wiki": "Space station",
        },
        {
            "name": "Elan Parabolic Carving Skis",
            "year": "1993",
            "note": "Engineers Jurij Franko and Pavel Škofic at Slovenia's Elan workshop invented hourglass-shaped SCX carving skis, transforming modern alpine skiing!",
            "wiki": "Alpine skiing",
        },
    ],
    "BLR": [
        {
            "name": "Semiconductor Heterostructure Lasers",
            "year": "1963",
            "note": "Vitebsk-born physicist Zhores Alferov won the 2000 Nobel Prize for heterostructure semiconductors inside barcodes, fiber-optic internet, and smartphones!",
            "wiki": "Laser diode",
        },
        {
            "name": "Viber Messaging & World of Tanks",
            "year": "2010",
            "note": "Software teams in Minsk led by Igor Magazinnik and Victor Kislyi created globally popular internet calling and multiplayer gaming platforms.",
            "wiki": "Video game",
        },
    ],
    "ARM": [
        {
            "name": "MRI Body Scanner",
            "year": "1971",
            "note": "Armenian-American physician Raymond Damadian invented the first Magnetic Resonance Imaging scanner to spot tumors safely without surgery.",
            "wiki": "Magnetic resonance imaging",
        },
        {
            "name": "Early Color Television System",
            "year": "1925",
            "note": "Armenian engineer Hovhannes Adamian patented an early three-color television transmission system decades before color TV entered living rooms.",
            "wiki": "Color television",
        },
        {
            "name": "Automatic Automobile Transmission",
            "year": "1932",
            "note": "Armenian-American engineer Oscar Banker patented the practical semi-automatic transmission and helicopter primary flight controls.",
            "wiki": "Automatic transmission",
        },
    ],
    "GEO": [
        {
            "name": "Qvevri Clay Amphora Winemaking",
            "year": "c. 6000 BCE",
            "note": "Archaeologists near Tbilisi uncovered 8,000-year-old buried clay qvevri jars—the earliest known winemaking technology in human history!",
            "wiki": "Kvevri",
        },
        {
            "name": "Kartveli High-Altitude Aircraft Design",
            "year": "1930s–1940s",
            "note": "Tbilisi-born aerospace engineer Alexander Kartveli pioneered turbosupercharged high-altitude airframes and swept-wing jet design.",
            "wiki": "Aviation",
        },
    ],
    "AZE": [
        {
            "name": "World's First Industrial Drilled Oil Well",
            "year": "1846",
            "note": "Engineers at Bibi-Heybat near Baku drilled the first mechanized oil well in 1846 and later built Neft Daşları, the world's first offshore oil-platform city!",
            "wiki": "Oil platform",
        },
        {
            "name": "Fuzzy Logic Mathematics",
            "year": "1965",
            "note": "Baku-born computer scientist Lotfi A. Zadeh invented 'fuzzy logic,' used today in camera autofocus, washing machines, and subway braking systems!",
            "wiki": "Fuzzy logic",
        },
    ],
    "UZB": [
        {
            "name": "Algebra & Algorithms (al-Khwarizmi)",
            "year": "c. 820 CE",
            "note": "Mathematician Muhammad ibn Musa al-Khwarizmi, born in Khwarazm (modern Uzbekistan), wrote the foundational book of algebra—and the word 'algorithm' comes from his name!",
            "wiki": "Muhammad ibn Musa al-Khwarizmi",
        },
        {
            "name": "Ulugh Beg's Giant Marble Sextant Observatory",
            "year": "1420s",
            "note": "Astronomer-ruler Ulugh Beg built a massive 40-meter underground sextant in Samarkand, calculating Earth's year length accurate to within 58 seconds!",
            "wiki": "Ulugh Beg Observatory",
        },
    ],
    "IRQ": [
        {
            "name": "Cuneiform Writing & The Potter's Wheel",
            "year": "c. 3500–3200 BCE",
            "note": "Ancient Sumerian scribes in Uruk invented reed-stylus cuneiform writing on clay tablets and the earliest known wheels in human history!",
            "wiki": "Cuneiform",
        },
        {
            "name": "Book of Optics & Experimental Scientific Method",
            "year": "1021 CE",
            "note": "Basra-born scholar Ibn al-Haytham (Alhazen) used pinhole cameras (camera obscura) to prove light enters the eye and pioneered controlled lab experiments!",
            "wiki": "Camera obscura",
        },
        {
            "name": "60-Second Minute & 360-Degree Circle",
            "year": "c. 2000 BCE",
            "note": "Babylonian astronomers invented the base-60 number system we STILL use every day to tell time (60 minutes, 60 seconds) and measure angles!",
            "wiki": "Sexagesimal",
        },
    ],
    "LBN": [
        {
            "name": "The Phoenician Phonetic Alphabet",
            "year": "c. 1050 BCE",
            "note": "Ancient Phoenician traders in Byblos and Tyre developed the 22-letter phonetic alphabet that became the ancestor of Greek, Latin, Arabic, and Hebrew scripts!",
            "wiki": "Phoenician alphabet",
        },
        {
            "name": "Tyrian Purple Dye & Glassblowing",
            "year": "c. 1200–50 BCE",
            "note": "Craftspeople along the Lebanese coast extracted royal purple dye from sea snails and pioneered free-blown glass vessels!",
            "wiki": "Glassblowing",
        },
    ],
    "TUN": [
        {
            "name": "The Muqaddimah (Foundations of Sociology & Economics)",
            "year": "1377",
            "note": "Tunis-born scholar Ibn Khaldun wrote the Muqaddimah, pioneering modern sociology, historical analysis, and supply-and-demand economics!",
            "wiki": "Ibn Khaldun",
        },
        {
            "name": "Carthaginian Quinquereme Warships & Cothon Harbor",
            "year": "c. 300 BCE",
            "note": "Ancient Carthaginian shipbuilders invented mass-produced numbered timber ship parts and circular enclosed naval drydocks!",
            "wiki": "Ancient Carthage",
        },
    ],
    "DZA": [
        {
            "name": "Foggara Underground Desert Aqueducts",
            "year": "Ancient–Present",
            "note": "Saharan oasis engineers in Gourara and Touat dug gently sloping underground tunnels to carry groundwater kilometers across the desert without evaporating!",
            "wiki": "Qanat",
        },
        {
            "name": "Algebraic Symbol Notation Pioneer (al-Qalasadi)",
            "year": "1400s",
            "note": "North African mathematician Abu'l-Hasan al-Qalasadi, who studied in Tlemcen, helped introduce written symbols for addition, square roots, and equations!",
            "wiki": "Algebra",
        },
    ],
    "BGD": [
        {
            "name": "Tubular Skyscraper Structural Engineering",
            "year": "1963",
            "note": "Dhaka-born structural engineer Fazlur Rahman Khan invented the 'framed tube' skyscraper design used in Chicago's Willis Tower and modern supertall towers!",
            "wiki": "Willis Tower",
        },
        {
            "name": "Microcredit Banking (Grameen Bank)",
            "year": "1976",
            "note": "Economist Muhammad Yunus founded Grameen Bank (2006 Nobel Peace Prize), pioneering small collateral-free loans helping millions start local businesses.",
            "wiki": "Microcredit",
        },
        {
            "name": "Dhaka Muslin Ultra-Fine Cotton Weaving",
            "year": "1600s–1700s",
            "note": "Master Bengali weavers spun handloom cotton threads so gossamer-thin that a whole 10-meter bolt of Dhaka muslin could pass through a finger ring!",
            "wiki": "Muslin",
        },
    ],
    "LKA": [
        {
            "name": "Monsoon Wind-Powered High-Carbon Steel Furnaces",
            "year": "c. 300 BCE",
            "note": "Ancient Sri Lankan ironworkers at Samanalawewa harnessed mountain monsoon winds to forge prized high-carbon crucible steel traded to Damascus!",
            "wiki": "Crucible steel",
        },
        {
            "name": "Bisokotuwa Valve-Pit Reservoir Engineering",
            "year": "c. 300 BCE–400 CE",
            "note": "Ancient hydraulic engineers built giant rainwater tanks (wewas) with stone sluice valves (bisokotuwa) that safely controlled water pressure for rice irrigation!",
            "wiki": "Sigiriya",
        },
    ],
    "PHL": [
        {
            "name": "Bamboo Medical Incubator",
            "year": "1941",
            "note": "Filipino pediatrician Fe del Mundo designed a low-cost bamboo incubator warmed by hot-water bottles to save premature newborns in off-grid rural clinics!",
            "wiki": "Incubator (neonatal)",
        },
        {
            "name": "First Single-Chip PC Graphics Accelerator",
            "year": "1989",
            "note": "Cagayan-born electrical engineer Diosdado Banatao designed the first single-chip graphical user interface accelerator that sped up personal computers!",
            "wiki": "Graphics processing unit",
        },
        {
            "name": "Modern Yo-Yo Popularization",
            "year": "1928",
            "note": "Pedro Flores brought the traditional Filipino looping string toy ('yo-yo') to California, introducing the slip-string design that lets yo-yos 'sleep'!",
            "wiki": "Yo-yo",
        },
    ],
    "TTO": [
        {
            "name": "The Steelpan (Steel Drum)",
            "year": "1930s–1940s",
            "note": "Invented in Port of Spain by pioneers Winston 'Spree' Simon and Ellie Mannette from hammered oil drums—the ONLY acoustic orchestral instrument invented in the 20th century!",
            "wiki": "Steelpan",
        },
    ],
    "GTM": [
        {
            "name": "CAPTCHA & Duolingo Language App",
            "year": "2000 / 2011",
            "note": "Guatemala City-born computer scientist Luis von Ahn co-invented CAPTCHA web security tests and founded Duolingo so anyone can learn languages for free!",
            "wiki": "Duolingo",
        },
        {
            "name": "Maya Zero & Solar Calendar Mathematics",
            "year": "c. 300–800 CE",
            "note": "Classic Maya astronomers at Tikal independently invented the concept of zero and tracked Venus and solar eclipses with astonishing accuracy!",
            "wiki": "Maya numerals",
        },
    ],
    "URY": [
        {
            "name": "Plan Ceibal (One Laptop Per Public School Student)",
            "year": "2007",
            "note": "Led by engineer Miguel Brechner, Uruguay became the VERY FIRST country on Earth to provide a free laptop and Wi-Fi access to every public primary student!",
            "wiki": "OLPC XO",
        },
        {
            "name": "GeneXus Automated Software Generator",
            "year": "1988",
            "note": "Uruguayan computer scientists Breogán Gonda and Nicolás Jodal created GeneXus, pioneering AI-assisted automatic application code generation.",
            "wiki": "Computer programming",
        },
    ],
    "VEN": [
        {
            "name": "Diamond Scalpel (Microsurgery Knife)",
            "year": "1955",
            "note": "Caracas physician Humberto Fernández-Morán invented the ultra-sharp diamond knife used in delicate eye microsurgery and slicing lunar rock samples for microscopes!",
            "wiki": "Diamond knife",
        },
        {
            "name": "Leprosy Vaccine Research (Jacinto Convit)",
            "year": "1980s",
            "note": "Venezuelan doctor Jacinto Convit developed pioneering immunotherapy vaccines against leprosy and leishmaniasis, earning global public-health honors.",
            "wiki": "Vaccine",
        },
    ],
    "PAN": [
        {
            "name": "Panama Canal Lock & Lake Gatún System",
            "year": "1914",
            "note": "Built an 82-kilometer staircase of gravity-fed ship locks using artificial Lake Gatún, cutting 13,000 kilometers off ocean voyages between the Atlantic and Pacific!",
            "wiki": "Panama Canal",
        },
    ],
    "LUX": [
        {
            "name": "Color Photography (Lippmann Process)",
            "year": "1891",
            "note": "Luxembourg-born physicist Gabriel Lippmann won the 1908 Nobel Prize in Physics for inventing the first interference-based color photography plate!",
            "wiki": "Color photography",
        },
        {
            "name": "Nationwide Free Public Transit",
            "year": "2020",
            "note": "Luxembourg became the world's first country to make every bus, tram, and train completely free for all residents and visitors!",
            "wiki": "Public transport",
        },
    ],
    "MLT": [
        {
            "name": "Ġgantija Free-Standing Megalithic Temples",
            "year": "c. 3600 BCE",
            "note": "Prehistoric Maltese builders hoisted 50-ton limestone slabs using stone ball bearings to erect temples over 1,000 years older than the Pyramids of Giza!",
            "wiki": "Ġgantija",
        },
    ],
    "ALB": [
        {
            "name": "Humanitarian & Global Public Health Legacy (Mother Teresa)",
            "year": "1950",
            "note": "Albanian-born Nobel Peace Prize laureate Mother Teresa (Anjezë Gonxhe Bojaxhiu) pioneered community hospice and mobile clinic models adopted worldwide.",
            "wiki": "Mother Teresa",
        },
        {
            "name": "Iso-Polyphonic A Cappella Harmony",
            "year": "Traditional",
            "note": "Southern Albanian villages perfected UNESCO-listed multi-voice iso-polyphony where solo melodies weave over a continuous humming choral drone.",
            "wiki": "Albanian iso-polyphony",
        },
    ],
    "KHM": [
        {
            "name": "Angkor Hydraulic Baray Reservoir Network",
            "year": "c. 900–1200 CE",
            "note": "Khmer engineers built massive hand-dug reservoirs (like the 8-km West Baray) and canals that irrigated three rice harvests a year for nearly a million residents!",
            "wiki": "Angkor Wat",
        },
    ],
    "MMR": [
        {
            "name": "Inle Lake Floating Hydroponic Gardens",
            "year": "Traditional",
            "note": "Intha farmers anchor thick mats of woven water hyacinths and lake silt with bamboo poles to grow tomatoes and squash right on top of Inle Lake!",
            "wiki": "Inle Lake",
        },
    ],
    "MNG": [
        {
            "name": "Ger (Yurt) Portable Geodesic Lattice Architecture",
            "year": "Ancient–Present",
            "note": "Mongolian nomads perfected collapsible willow-lattice walls and wool-felt insulation that withstand fierce steppe blizzards and pack onto carts in two hours!",
            "wiki": "Yurt",
        },
        {
            "name": "Örtöö Relay Postal Express Network",
            "year": "1200s",
            "note": "The Mongol Empire created the transcontinental Yam/Örtöö horse-relay mail stations spanning Eurasia—delivering messages up to 300 km per day!",
            "wiki": "Yam (route)",
        },
    ],
    "KAZ": [
        {
            "name": "Wild Apple Domestication (Malus sieversii)",
            "year": "Ancient",
            "note": "Geneticists traced EVERY modern orchard apple on Earth back to wild apple forests growing in the Tian Shan foothills around Almaty, Kazakhstan!",
            "wiki": "Malus sieversii",
        },
        {
            "name": "Baikonur Cosmodrome (Birthplace of Human Spaceflight)",
            "year": "1957 / 1961",
            "note": "From Kazakhstan's steppe launched both Sputnik 1 (first satellite) and Yuri Gagarin (first human in space)!",
            "wiki": "Baikonur Cosmodrome",
        },
    ],
    "SEN": [
        {
            "name": "Sabar Percussion & Mbalax Music Innovation",
            "year": "1970s–Present",
            "note": "Musicians like Youssou N'Dour and Doudou N'Diaye Rose fused traditional Wolof sabar talking drums with jazz and funk into internationally acclaimed mbalax.",
            "wiki": "Sabar",
        },
    ],
    "RWA": [
        {
            "name": "Zipline Autonomous Medical Drone Network",
            "year": "2016",
            "note": "Rwanda became the first country in the world to launch a nationwide autonomous drone delivery system flying emergency blood and vaccines to hilltop hospitals in minutes!",
            "wiki": "Zipline (drone delivery company)",
        },
    ],
    "UGA": [
        {
            "name": "Traditional Barkcloth (Lubugo) Textile Craft",
            "year": "c. 1300–Present",
            "note": "Baganda craftspeople harvest inner mutuba fig-tree bark without harming the tree and mallet-beat it into soft, breathable UNESCO-honored cloth.",
            "wiki": "Barkcloth",
        },
    ],
    "ZWE": [
        {
            "name": "Great Zimbabwe Mortarless Stone Architecture",
            "year": "1100–1450 CE",
            "note": "Shona master masons engineered towering 11-meter curved granite walls fitted together cleanly without a single drop of mortar!",
            "wiki": "Great Zimbabwe",
        },
        {
            "name": "Eastgate Centre Termite-Mound Biomimicry Cooling",
            "year": "1996",
            "note": "Harare architect Mick Pearce copied African termite mounds to design a shopping center that stays naturally cool using 90% less air-conditioning energy!",
            "wiki": "Eastgate Centre, Harare",
        },
    ],
    "BWA": [
        {
            "name": "Mokoro Dugout Canoe & Delta Conservation",
            "year": "Traditional–Present",
            "note": "Bayei guides navigate shallow Okavango Delta waterways using silent pole-steered mokoro canoes (now eco-built from fiberglass to save sausage trees!).",
            "wiki": "Mokoro",
        },
    ],
    "OMN": [
        {
            "name": "Aflaj Gravity-Fed Desert Irrigation Canals",
            "year": "c. 500 CE–Present",
            "note": "Omani communities built over 3,000 shared aflaj water channels guided purely by gravity and sundial time-sharing—five are UNESCO World Heritage sites!",
            "wiki": "Aflaj Irrigation Systems of Oman",
        },
        {
            "name": "Sewn-Plank Omani Dhow Sailing Ships",
            "year": "Ancient–Modern",
            "note": "Shipbuilders in Sur stitched teak hulls together with coconut-husk cord (no iron nails!) so dhows flexed safely in monsoon waves across the Indian Ocean.",
            "wiki": "Dhow",
        },
    ],
    "QAT": [
        {
            "name": "Outdoor Solar-Powered Stadium Cooling Technology",
            "year": "2010s–2022",
            "note": "Engineered by mechanical engineer Saud Abdulaziz Abdul Ghani ('Dr. Cool'), solar-powered under-seat air jets cool open-air stadiums in desert heat.",
            "wiki": "Lusail Stadium",
        },
    ],
    "KWT": [
        {
            "name": "Large-Scale Multi-Stage Flash Desalination",
            "year": "1953–1957",
            "note": "Kuwait pioneered large municipal seawater desalination plants in the 1950s, turning Persian Gulf saltwater into fresh drinking water for desert cities!",
            "wiki": "Desalination",
        },
    ],
    "ECU": [
        {
            "name": "Toquilla Straw 'Panama' Hat Weaving",
            "year": "1600s–Present",
            "note": "Despite the nickname 'Panama hat,' these ultra-fine handwoven hats were actually invented by master weavers in Montecristi and Cuenca, Ecuador!",
            "wiki": "Panama hat",
        },
    ],
    "BOL": [
        {
            "name": "Chuño Freeze-Dried Potatoes & Tiwanaku Raised Fields",
            "year": "c. 400 CE",
            "note": "Andean farmers used freezing highland nights and bright mountain sun to invent freeze-dried potatoes (chuño) that stay nutritious for YEARS!",
            "wiki": "Chuño",
        },
    ],
    "PRY": [
        {
            "name": "Ñandutí 'Spiderweb' Lace & Recycled Orchestra of Cateura",
            "year": "1700s / 2006",
            "note": "Itauguá weavers create dazzling sun-burst ñandutí lace, and music teacher Favio Chávez & luthier Nicolás Gómez built violins and cellos from landfill scrap!",
            "wiki": "Ñandutí",
        },
    ],
    "DOM": [
        {
            "name": "Merengue & Bachata Musical Genres",
            "year": "1850s / 1960s",
            "note": "Dominican musicians combined African tambora drums, Taíno güira scrapers, and Spanish guitars into two UNESCO-honored dance rhythms loved worldwide!",
            "wiki": "Merengue music",
        },
    ],
    "MLI": [
        {
            "name": "Timbuktu Astronomical & Legal Manuscripts",
            "year": "1300s–1600s",
            "note": "Scholars at Sankore University in Timbuktu authored and preserved hundreds of thousands of manuscripts on astronomy, medicine, math, and poetry!",
            "wiki": "Timbuktu Manuscripts",
        },
        {
            "name": "Bògòlanfini (Fermented Mud-Cloth Dyeing)",
            "year": "Traditional",
            "note": "Bambara women artists developed intricate chemical dyeing using mineral-rich river mud and plant tannins to paint permanent story patterns on cotton!",
            "wiki": "Bògòlanfini",
        },
    ],
    "CIV": [
        {
            "name": "Kente & Kita Strip-Loom Weaving",
            "year": "1600s–Present",
            "note": "Akan and Baoulé master weavers create geometric silk-and-cotton strips on narrow foot-pedal looms where every color and pattern conveys a proverb.",
            "wiki": "Kente cloth",
        },
    ],
    "CMR": [
        {
            "name": "Cardiopad Medical Tablet (Arthur Zang)",
            "year": "2011",
            "note": "Cameroonian engineer Arthur Zang invented the Cardiopad, Africa's first touch-screen medical tablet that lets rural nurses transmit heart ECGs wirelessly to city cardiologists!",
            "wiki": "Electrocardiography",
        },
    ],
    "MKD": [
        {
            "name": "Cyrillic Script Development (Ohrid Literary School)",
            "year": "886 CE",
            "note": "Saint Clement of Ohrid and disciples of Saints Cyril and Methodius helped develop and spread the Cyrillic alphabet used by over 250 million people today!",
            "wiki": "Cyrillic script",
        },
    ],
    "BIH": [
        {
            "name": "Organic Chemistry Stereochemistry (Vladimir Prelog)",
            "year": "1950s–1975",
            "note": "Sarajevo-born chemist Vladimir Prelog won the 1975 Nobel Prize in Chemistry for explaining how 3D mirror-image ('handed') molecules behave in medicines!",
            "wiki": "Stereochemistry",
        },
    ],
    "MDA": [
        {
            "name": "Mileștii Mici Underground Limestone Vault Engineering",
            "year": "1969",
            "note": "Moldovan engineers transformed 200 kilometers of cool carved limestone tunnels into the world's largest climate-controlled underground cellar network!",
            "wiki": "Mileștii Mici (winery)",
        },
    ],
    "MNE": [
        {
            "name": "Crnojević Printing House (First South Slavic Press)",
            "year": "1493",
            "note": "Ruler Đurađ Crnojević set up one of Europe's earliest Cyrillic printing presses in Cetinje, printing the Oktoih book just decades after Gutenberg!",
            "wiki": "Printing press",
        },
    ],
    "MUS": [
        {
            "name": "Endangered Bird Captive-Breeding Recovery Techniques",
            "year": "1974–Present",
            "note": "Mauritian wildlife biologists (with Gerald Durrell and Carl Jones) brought the Mauritius kestrel back from just FOUR surviving birds on Earth to over 400!",
            "wiki": "Mauritius kestrel",
        },
    ],
    "SYC": [
        {
            "name": "Blue Bonds for Ocean Conservation Finance",
            "year": "2018",
            "note": "Seychelles launched the world's VERY FIRST sovereign 'Blue Bond,' funding sustainable fishing and protecting 30% of its vast ocean waters!",
            "wiki": "Marine protected area",
        },
    ],
    "BRB": [
        {
            "name": "Solar Water Heating Island Pioneer",
            "year": "1974–Present",
            "note": "Inventor James Husbands pioneered affordable rooftop solar water heaters in Barbados—today over half of Barbadian homes heat water with free sunshine!",
            "wiki": "Solar water heating",
        },
    ],
    "CRI": [
        {
            "name": "Plasma Rocket Engine (VASIMR) — Franklin Chang-Díaz",
            "year": "1979–Present",
            "note": "Costa Rican-American NASA astronaut Franklin Chang-Díaz (tied for the record of 7 space shuttle flights!) invented the VASIMR plasma rocket engine for future Mars missions!",
            "wiki": "Variable Specific Impulse Magnetoplasma Rocket",
        },
    ],
    "JEY": [
        {
            "name": "Jersey Knit Fabric (Origin of the Sports 'Jersey')",
            "year": "1500s–1600s",
            "note": "Knitters on the island of Jersey created a famously stretchy, breathable wool knit—so popular worldwide that modern sports jerseys and T-shirt jersey cloth still carry the island's name!",
            "wiki": "Jersey (fabric)",
        },
        {
            "name": "Jersey Dairy Cattle Breed",
            "year": "1700s–Present",
            "note": "Carefully bred on Jersey for centuries (protected by strict import laws since 1789), gentle Jersey cows produce famously rich, creamy milk on farms around the world!",
            "wiki": "Jersey cattle",
        },
    ],
    "GGY": [
        {
            "name": "Guernsey ('Gansey') Fisherman's Sweater",
            "year": "1500s–Present",
            "note": "Knitted tightly from weatherproof wool by Guernsey islanders to resist North Atlantic sea spray—reversible front-to-back so sailors could pull them on in the dark!",
            "wiki": "Guernsey (clothing)",
        },
        {
            "name": "Guernsey Dairy Cattle Breed",
            "year": "1700s–Present",
            "note": "Bred on Guernsey from Norman and Breton stock, known globally for golden beta-carotene-rich milk.",
            "wiki": "Guernsey cattle",
        },
    ],
    "ALA": [
        {
            "name": "Commercial Tall-Ship Grain Fleet (Gustaf Erikson)",
            "year": "1913–1949",
            "note": "Mariehamn's shipowners operated the world's last great ocean-going fleet of wind-powered steel barques—like the preserved Pommern—sailing grain nonstop from Australia around Cape Horn!",
            "wiki": "Pommern (ship)",
        },
    ],
    "IMN": [
        {
            "name": "Tynwald (World's Oldest Continuous Parliament)",
            "year": "c. 979 CE",
            "note": "Founded by Norse-Gaelic settlers over 1,000 years ago, the Isle of Man's Tynwald still gathers outdoors on Tynwald Hill every July 5 to read new laws aloud in Manx and English!",
            "wiki": "Tynwald Day",
        },
    ],
    "FRO": [
        {
            "name": "World's First Undersea Roundabout (Eysturoyartunnilin)",
            "year": "2020",
            "note": "Faroese engineers blasted an 11 km subsea tunnel network beneath the North Atlantic featuring a glowing blue-green jellyfish-lit roundabout 72 meters below the ocean floor!",
            "wiki": "Eysturoyartunnilin",
        },
    ],
    "SJM": [
        {
            "name": "Svalbard Global Seed Vault",
            "year": "2008",
            "note": "Built deep inside Arctic permafrost mountain rock on Spitsbergen, this backup vault safeguards over 1.3 million crop seed samples to protect humanity's food supply!",
            "wiki": "Svalbard Global Seed Vault",
        },
    ],
    "MCO": [
        {
            "name": "Deep-Sea Oceanographic Research & Museum (Prince Albert I)",
            "year": "1885–1910",
            "note": "Prince Albert I led 28 pioneering deep-ocean science expeditions and built Monaco's cliffside Oceanographic Museum to map ocean currents and marine life!",
            "wiki": "Oceanographic Museum of Monaco",
        },
    ],
    "VAT": [
        {
            "name": "The Gregorian Calendar",
            "year": "1582",
            "note": "Introduced from Rome by Pope Gregory XIII with astronomer Luigi Lilio's leap-year math—today the standard international calendar used across the entire planet!",
            "wiki": "Pope Gregory XIII",
        },
        {
            "name": "Vatican Apostolic Library Preservation",
            "year": "1475–Present",
            "note": "One of the world's oldest surviving libraries, preserving over 1.6 million books and ancient manuscripts—now being digitized for scholars worldwide.",
            "wiki": "Vatican Library",
        },
    ],
    "HKG": [
        {
            "name": "Fiber-Optic Communications (Charles K. Kao)",
            "year": "1966",
            "note": "Former Chinese University of Hong Kong Vice-Chancellor Charles K. Kao won the 2009 Nobel Prize for discovering how ultra-pure glass fibers carry high-speed internet light signals!",
            "wiki": "Optical fiber",
        },
    ],
    "BMU": [
        {
            "name": "The Bermuda Rig (Triangular Racing Sail)",
            "year": "1600s",
            "note": "Bermudian shipbuilders perfected the tall triangular fore-and-aft sail that lets boats tack smoothly upwind—now the standard sail plan on almost every modern yacht!",
            "wiki": "Sloop",
        },
    ],
    "CMR": [
        {
            "name": "Cardiopad Medical Tablet (Arthur Zang)",
            "year": "2011",
            "note": "At age 24 in Yaoundé, Cameroonian engineer Arthur Zang invented Africa's first touch-screen medical tablet to send heart ECG scans wirelessly from rural clinics to cardiologists!",
            "wiki": "Tablet computer",
        },
    ],
    "REU": [
        {
            "name": "Hand-Pollination of Vanilla (Edmond Albius)",
            "year": "1841",
            "note": "At JUST 12 YEARS OLD on Réunion, Edmond Albius invented a rapid bamboo-splinter hand-pollination method that made commercial vanilla farming possible worldwide!",
            "wiki": "Vanilla",
        },
    ],
    "MHL": [
        {
            "name": "Marshallese Rebbelib Stick-Chart Wave Maps",
            "year": "Traditional",
            "note": "Master Marshallese navigators wove palm-rib stick charts with cowrie shells showing how ocean swells bend around coral atolls—guiding canoes hundreds of miles without a compass!",
            "wiki": "Marshall Islands stick chart",
        },
    ],
    "FSM": [
        {
            "name": "Nan Madol Basalt Canal City",
            "year": "c. 1200–1500 CE",
            "note": "Ancient Pohnpeian builders stacked massive interlocking volcanic basalt logs atop coral reefs to construct nearly 100 artificial canal islets—known as the 'Venice of the Pacific!'",
            "wiki": "Nan Madol",
        },
    ],
    "TTO": [
        {
            "name": "The Steelpan (Ellie Mannette & Winston 'Spree' Simon)",
            "year": "1930s–1940s",
            "note": "Trinidadian musicians hammered repurposed 55-gallon oil drums into tuned orchestral steelpans—the ONLY acoustic musical instrument invented in the 20th century!",
            "wiki": "Steelpan",
        },
    ],
    "SYR": [
        {
            "name": "Damascus Pattern-Welded Steel",
            "year": "c. 900–1700 CE",
            "note": "Legendary Syrian bladesmiths forged distinctive rippled-water steel prized across Eurasia for its extraordinary strength and razor-sharp edge.",
            "wiki": "Damascus steel",
        },
    ],
    "SDN": [
        {
            "name": "Nubian Pyramids of Meroë & Ancient Iron Furnaces",
            "year": "c. 700 BCE–350 CE",
            "note": "Kingdom of Kush engineers built over 200 steep-sided sandstone pyramids along the Nile—more pyramids than Egypt—and powered one of Africa's earliest major iron-smelting centers!",
            "wiki": "Pyramids of Meroë",
        },
    ],
    "LBY": [
        {
            "name": "Measuring Earth's Circumference & Naming 'Geography' (Eratosthenes)",
            "year": "c. 240 BCE",
            "note": "Born in Cyrene (modern eastern Libya), scholar Eratosthenes measured midday sun shadows in wells to calculate Earth's size with astonishing accuracy—and coined the word 'geography!'",
            "wiki": "Armillary sphere",
        },
    ],
}
