"""Canonical catalog of Earth's biomes and iconic wild animals.

Each entry specifies a verified Wikipedia page title so the refresh pipeline can
fetch up-to-date, high-resolution, Creative Commons / Public Domain Wikimedia
thumbnails and attribution links in tiny batched requests.
"""

from __future__ import annotations

BIOMES: dict[str, dict[str, str]] = {
    "tropical_rainforest": {
        "name": "Tropical Rainforest",
        "wiki": "Tropical rainforest",
        "description": "Warm, humid forests near the equator with towering green canopies and more species of plants and animals than almost anywhere else on Earth.",
    },
    "amazon_rainforest": {
        "name": "Amazon Rainforest",
        "wiki": "Amazon rainforest",
        "description": "The world's largest tropical rainforest, crossed by the mighty Amazon River and home to millions of insect, bird, and mammal species.",
    },
    "temperate_forest": {
        "name": "Temperate Broadleaf Forest",
        "wiki": "Great Smoky Mountains National Park",
        "description": "Four-season forests filled with oaks, maples, and birches that burst into brilliant reds and golds each autumn.",
    },
    "temperate_rainforest": {
        "name": "Temperate Rainforest",
        "wiki": "Temperate rainforest",
        "description": "Cool, misty coastal forests drenched in heavy rainfall, filled with giant mossy evergreens and lush ferns.",
    },
    "boreal_taiga": {
        "name": "Boreal Forest (Taiga)",
        "wiki": "Taiga",
        "description": "Vast northern evergreen forests of spruce, pine, and fir trees adapted to long, snowy winters and short summers.",
    },
    "arctic_tundra": {
        "name": "Arctic Tundra",
        "wiki": "Tundra",
        "description": "Treeless frozen plains in the far north where the ground stays permanently frozen (permafrost) and hardy mosses bloom in brief summers.",
    },
    "polar_ice": {
        "name": "Polar Ice Cap & Glaciers",
        "wiki": "Ice sheet",
        "description": "Enormous sheets of ancient ice and snow covering the coldest places on Earth, reflecting sunlight and shaping global ocean currents.",
    },
    "alpine_mountains": {
        "name": "Alpine Mountains",
        "wiki": "Alpine climate",
        "description": "High-altitude rocky peaks, glacial valleys, and wildflower meadows above the tree line where air is crisp and thin.",
    },
    "savanna": {
        "name": "Tropical Savanna",
        "wiki": "Savanna",
        "description": "Sun-drenched rolling grasslands dotted with flat-topped acacia trees that experience distinct wet and dry seasons.",
    },
    "temperate_grassland": {
        "name": "Temperate Grasslands & Prairies",
        "wiki": "Prairie",
        "description": "Wide open plains of deep-rooted grasses and fertile soil—often called prairies, steppes, or pampas—ideal for grazing herds and farming.",
    },
    "steppe": {
        "name": "Eurasian Steppe",
        "wiki": "Steppe",
        "description": "Endless, windy, semi-arid grasslands stretching across interior continents with hot summers, cold winters, and vast horizons.",
    },
    "hot_desert": {
        "name": "Hot Desert",
        "wiki": "Sahara",
        "description": "Sun-baked landscapes of sweeping sand dunes, rocky plateaus, and rare oases where plants and animals conserve every drop of water.",
    },
    "arid_desert": {
        "name": "Arid Desert & Canyonlands",
        "wiki": "Sonoran Desert",
        "description": "Dry desert basins and red-rock canyons dotted with towering cacti, sagebrush, and desert wildlife active at dusk and dawn.",
    },
    "cold_desert": {
        "name": "Cold High-Altitude Desert",
        "wiki": "Gobi Desert",
        "description": "Dry inland basins and plateaus where scorching summers give way to freezing, snow-dusted winters.",
    },
    "mediterranean": {
        "name": "Mediterranean Shrubland & Coast",
        "wiki": "Maquis shrubland",
        "description": "Sunny coastal hills covered with olive trees, aromatic herbs, cork oaks, and scrubland built for dry summers and mild rainy winters.",
    },
    "coral_reef": {
        "name": "Tropical Coral Reefs & Lagoons",
        "wiki": "Coral reef",
        "description": "Underwater cities built by tiny coral polyps in clear, warm ocean waters—often called the 'rainforests of the sea.'",
    },
    "mangrove_coast": {
        "name": "Mangrove Swamps & Coastal Wetlands",
        "wiki": "Mangrove",
        "description": "Tangled salt-tolerant trees growing along tropical coastlines that protect shorelines from storms and shelter young fish and birds.",
    },
    "wetlands": {
        "name": "Freshwater Wetlands & Marshes",
        "wiki": "Wetland",
        "description": "Water-soaked floodplains, marshes, and river deltas that act like giant natural sponges and stopovers for migrating birds.",
    },
    "tropical_dry_forest": {
        "name": "Tropical Dry Forest",
        "wiki": "Avenue of the Baobabs",
        "description": "Warm woodlands that stay lush and green during the rainy season and shed their leaves to save water during the dry months.",
    },
    "cloud_forest": {
        "name": "Mountain Cloud Forest",
        "wiki": "Cloud forest",
        "description": "Mysterious highland rainforests wrapped in drifting mist, draped in orchids, moss, and ferns.",
    },
    "outback_scrub": {
        "name": "Arid Outback & Eucalyptus Woodland",
        "wiki": "Outback",
        "description": "Red-earth plains, rocky monoliths, and hardy eucalyptus woodlands adapted to intense sunshine and periodic wildfires.",
    },
    "volcanic_highlands": {
        "name": "Volcanic Highlands & Geothermal Fields",
        "wiki": "Landmannalaugar",
        "description": "Dramatic landscapes sculpted by volcanoes, featuring black lava fields, steaming geysers, waterfalls, and glacier-fed rivers.",
    },
    "island_tropical": {
        "name": "Tropical Island Coast & Palm Forests",
        "wiki": "Tropical island",
        "description": "Warm volcanic or coral islands ringed by sandy beaches, turquoise bays, coconut palms, and sea breezes.",
    },
    "river_valley_oasis": {
        "name": "Fertile River Valley & Delta",
        "wiki": "Nile Delta",
        "description": "Green ribbons of rich farmland and marshland nourished by a major river winding through dry surrounding landscapes.",
    },
    "fjords_coastal": {
        "name": "Glacial Fjords & Rocky Coasts",
        "wiki": "Fjord",
        "description": "Deep, steep-walled sea inlets carved by ancient glaciers, surrounded by waterfalls, pine forests, and dramatic sea cliffs.",
    },
}

ANIMALS: dict[str, dict[str, str]] = {
    # North America
    "bald_eagle": {
        "name": "Bald Eagle",
        "wiki": "Bald eagle",
        "fact": "With a wingspan up to 2.3 meters (7.5 ft), this powerful fish-eating raptor builds the largest tree nests of any bird in North America.",
    },
    "american_bison": {
        "name": "American Bison",
        "wiki": "American bison",
        "fact": "The heaviest land mammal in North America—despite weighing nearly a ton, it can sprint up to 56 km/h (35 mph)!",
    },
    "grizzly_bear": {
        "name": "Grizzly Bear",
        "wiki": "Grizzly bear",
        "fact": "An incredible omnivore that can smell food from miles away and catches leaping salmon in rushing mountain rivers.",
    },
    "beaver": {
        "name": "North American Beaver",
        "wiki": "North American beaver",
        "fact": "Nature's engineer! Beavers chew down trees with iron-strengthened orange teeth to build dams that create whole wetland ecosystems.",
    },
    "moose": {
        "name": "Moose",
        "wiki": "Moose",
        "fact": "The largest member of the deer family—bulls grow massive antlers up to 1.8 meters wide and are great swimmers who dive for water plants.",
    },
    "polar_bear": {
        "name": "Polar Bear",
        "wiki": "Polar bear",
        "fact": "Beneath its clear, light-reflecting fur, a polar bear actually has black skin that helps soak up warmth from the Arctic sun.",
    },
    "jaguar": {
        "name": "Jaguar",
        "wiki": "Jaguar",
        "fact": "The largest big cat in the Americas, with the strongest bite force relative to its size—and unlike most cats, it loves to swim!",
    },
    "monarch_butterfly": {
        "name": "Monarch Butterfly",
        "wiki": "Monarch butterfly",
        "fact": "Every autumn, millions of monarchs migrate up to 4,800 km (3,000 miles) from Canada and the U.S. to mountain forests in central Mexico.",
    },
    "axolotl": {
        "name": "Axolotl",
        "wiki": "Axolotl",
        "fact": "A 'smiling' Mexican salamander that keeps its feathery gills for life and can regenerate lost limbs, organs, and even parts of its brain!",
    },
    "resplendent_quetzal": {
        "name": "Resplendent Quetzal",
        "wiki": "Resplendent quetzal",
        "fact": "A dazzling emerald-and-crimson cloud forest bird with ribbon-like tail feathers longer than its entire body.",
    },
    "three_toed_sloth": {
        "name": "Three-Toed Sloth",
        "wiki": "Three-toed sloth",
        "fact": "Moves so calmly through rainforest treetops that harmless green algae grows in its fur, giving it built-in camouflage!",
    },
    "green_sea_turtle": {
        "name": "Green Sea Turtle",
        "wiki": "Green sea turtle",
        "fact": "Navigates thousands of miles across open ocean using Earth's magnetic field to return to the exact beach where it hatched.",
    },
    "flamingo": {
        "name": "American Flamingo",
        "wiki": "American flamingo",
        "fact": "Born gray and fluffy, flamingos turn bright coral-pink from pigments in the shrimp and algae they filter from salty lagoons.",
    },
    # South America
    "capybara": {
        "name": "Capybara",
        "wiki": "Capybara",
        "fact": "The world's largest rodent—a friendly, semi-aquatic herbivore that lives in big social groups and naps with birds perched on its back.",
    },
    "macaw": {
        "name": "Scarlet Macaw",
        "wiki": "Scarlet macaw",
        "fact": "A brilliant rainbow-colored parrot with a beak strong enough to crack hard Brazil nuts and a lifespan of over 50 years.",
    },
    "giant_anteater": {
        "name": "Giant Anteater",
        "wiki": "Giant anteater",
        "fact": "Has no teeth at all, instead flickering a sticky 60-cm (2-foot) tongue up to 150 times a minute to scoop up ants and termites.",
    },
    "andean_condor": {
        "name": "Andean Condor",
        "wiki": "Andean condor",
        "fact": "One of the world's largest flying birds—with a 3.2-meter (10.5-ft) wingspan, it can glide for hours on mountain wind currents without flapping.",
    },
    "vicuna": {
        "name": "Vicuña",
        "wiki": "Vicuña",
        "fact": "A graceful wild relative of the llama living high in the Andes whose ultra-fine wool was once reserved exclusively for Inca royalty.",
    },
    "spectacled_bear": {
        "name": "Spectacled (Andean) Bear",
        "wiki": "Spectacled bear",
        "fact": "South America's only native bear—famous for the golden rings around its eyes and its love of climbing tall trees to eat bromeliads.",
    },
    "galapagos_tortoise": {
        "name": "Galápagos Giant Tortoise",
        "wiki": "Galápagos tortoise",
        "fact": "Can live over 100 years and weigh more than 250 kg; studying these island reptiles helped inspire Charles Darwin's theory of evolution.",
    },
    "magellanic_penguin": {
        "name": "Magellanic Penguin",
        "wiki": "Magellanic penguin",
        "fact": "Nests in burrows along cool southern coasts and swims hundreds of kilometers through chilly ocean waters to catch anchovies and squid.",
    },
    "guanaco": {
        "name": "Guanaco",
        "wiki": "Guanaco",
        "fact": "A hardy wild camelid of Patagonia and the Andes that thrives in thin mountain air and can sprint over 55 km/h across rocky plains.",
    },
    "poison_dart_frog": {
        "name": "Poison Dart Frog",
        "wiki": "Poison dart frog",
        "fact": "No bigger than a paperclip, its electric neon colors warn predators to stay away—and parents carry tadpoles piggyback up into tree pools!",
    },
    "amazon_river_dolphin": {
        "name": "Amazon River Dolphin",
        "wiki": "Amazon river dolphin",
        "fact": "A freshwater dolphin that turns bubble-gum pink as it grows older and uses echolocation to weave between flooded rainforest trees.",
    },
    # Europe
    "red_fox": {
        "name": "Red Fox",
        "wiki": "Red fox",
        "fact": "Super clever and adaptable—it can hear a mouse moving beneath deep snow and uses Earth's magnetic field to aim its pounce!",
    },
    "european_hedgehog": {
        "name": "European Hedgehog",
        "wiki": "European hedgehog",
        "fact": "Covered in up to 7,000 hollow spines, this nocturnal garden insect-hunter curls into a spiky ball when startled.",
    },
    "gray_wolf": {
        "name": "Gray Wolf",
        "wiki": "Wolf",
        "fact": "Lives in cooperative family packs that communicate over miles using distinct howls, scents, and expressive body language.",
    },
    "alpine_ibex": {
        "name": "Alpine Ibex",
        "wiki": "Alpine ibex",
        "fact": "A fearless mountain goat with curved ridged horns and rubbery hooves that grip near-vertical cliff faces and even steep dam walls!",
    },
    "eurasian_brown_bear": {
        "name": "Eurasian Brown Bear",
        "wiki": "Eurasian brown bear",
        "fact": "Spends autumn feasting on berries, nuts, and roots before curling up in a cozy winter den for months of hibernation.",
    },
    "atlantic_puffin": {
        "name": "Atlantic Puffin",
        "wiki": "Atlantic puffin",
        "fact": "Nicknamed the 'sea parrot,' this seabird dives up to 60 meters underwater and can hold over a dozen tiny fish crosswise in its colorful beak.",
    },
    "arctic_fox": {
        "name": "Arctic Fox",
        "wiki": "Arctic fox",
        "fact": "Changes its coat with the seasons—snow-white in winter for camouflage and warm brown-gray in summer—and has furry paws like snowshoes.",
    },
    "reindeer": {
        "name": "Reindeer (Caribou)",
        "wiki": "Reindeer",
        "fact": "The only deer species where BOTH males and females grow antlers—and their eyes even shift color in winter to see better in dim Arctic light!",
    },
    "iberian_lynx": {
        "name": "Iberian Lynx",
        "wiki": "Iberian lynx",
        "fact": "Recognized by its tufted ears and spotted coat, this wild cat made one of the world's greatest conservation comebacks from near-extinction.",
    },
    "red_deer": {
        "name": "Red Deer",
        "wiki": "Red deer",
        "fact": "One of Europe's largest wild mammals; stags regrow a brand-new set of branching antlers every single year!",
    },
    "european_bison": {
        "name": "European Bison (Wisent)",
        "wiki": "European bison",
        "fact": "Europe's heaviest wild land animal—saved from extinction in the 1920s and now roaming ancient Polish and Eastern European woodlands again.",
    },
    "white_stork": {
        "name": "White Stork",
        "wiki": "White stork",
        "fact": "Builds huge stick nests on rooftops and chimneys across Europe before soaring thousands of miles south to Africa every autumn.",
    },
    "chamois": {
        "name": "Chamois",
        "wiki": "Chamois",
        "fact": "An agile mountain goat-antelope that leaps up to 6 meters across rocky Alpine and Carpathian cliffs.",
    },
    "mediterranean_monk_seal": {
        "name": "Mediterranean Monk Seal",
        "wiki": "Mediterranean monk seal",
        "fact": "One of the rarest marine mammals on Earth, sheltering in hidden sea caves along clear Mediterranean coastlines.",
    },
    "eurasian_lynx": {
        "name": "Eurasian Lynx",
        "wiki": "Eurasian lynx",
        "fact": "A stealthy forest cat with giant snowshoe paws and razor-sharp hearing that lets it detect prey through thick woodland.",
    },
    "golden_eagle": {
        "name": "Golden Eagle",
        "wiki": "Golden eagle",
        "fact": "Soars over high mountain ridges and can dive at speeds over 240 km/h (150 mph) to swoop down on prey.",
    },
    # Africa
    "african_elephant": {
        "name": "African Bush Elephant",
        "wiki": "African bush elephant",
        "fact": "Earth's largest land animal! Its flexible trunk contains over 40,000 muscles and can lift heavy logs or pick up a single peanut.",
    },
    "african_lion": {
        "name": "African Lion",
        "wiki": "Lion",
        "fact": "The only big cat that lives in big family groups called prides—and a lion's roar can be heard up to 8 kilometers (5 miles) away!",
    },
    "giraffe": {
        "name": "Giraffe",
        "wiki": "Giraffe",
        "fact": "The tallest animal on Earth—even with a 2-meter neck, it has only seven neck bones, the exact same number as a human!",
    },
    "cheetah": {
        "name": "Cheetah",
        "wiki": "Cheetah",
        "fact": "The fastest land animal alive, accelerating from 0 to 100 km/h (60 mph) in about 3 seconds—quicker than many sports cars!",
    },
    "zebra": {
        "name": "Plains Zebra",
        "wiki": "Plains zebra",
        "fact": "Every zebra's stripe pattern is as unique as a human fingerprint, and the dazzling stripes help confuse biting flies and predators.",
    },
    "hippopotamus": {
        "name": "Hippopotamus",
        "wiki": "Hippopotamus",
        "fact": "Spends hot days submerged in rivers and even secretes its own natural reddish 'sunscreen' to protect its skin from the sun!",
    },
    "nile_crocodile": {
        "name": "Nile Crocodile",
        "wiki": "Nile crocodile",
        "fact": "A prehistoric-looking ambush reptile that can hold its breath underwater for over an hour—yet mothers gently carry their tiny hatchlings in their mouths.",
    },
    "fennec_fox": {
        "name": "Fennec Fox",
        "wiki": "Fennec fox",
        "fact": "The smallest fox in the world! Its huge bat-like ears radiate away desert heat and hear insects crawling underground.",
    },
    "dromedary_camel": {
        "name": "Dromedary Camel",
        "wiki": "Dromedary",
        "fact": "Its hump stores energy-rich fat (not water!), and double rows of eyelashes plus closable nostrils keep blowing desert sand out.",
    },
    "mountain_gorilla": {
        "name": "Mountain Gorilla",
        "wiki": "Mountain gorilla",
        "fact": "Gentle, intelligent rainforest giants who share about 98% of their DNA with humans and build fresh leafy sleeping nests every night.",
    },
    "okapi": {
        "name": "Okapi",
        "wiki": "Okapi",
        "fact": "Nicknamed the 'forest giraffe,' this shy rainforest mammal has velvety brown fur, zebra-striped legs, and a super-long tongue to clean its own ears!",
    },
    "chimpanzee": {
        "name": "Chimpanzee",
        "wiki": "Chimpanzee",
        "fact": "Clever forest primates that craft tools—like stripping twigs to fish for termites or using stones to crack hard nuts.",
    },
    "ring_tailed_lemur": {
        "name": "Ring-Tailed Lemur",
        "wiki": "Ring-tailed lemur",
        "fact": "Found wild ONLY on the island of Madagascar! They love sunbathing sitting upright with their arms spread wide like tiny yoga masters.",
    },
    "african_penguin": {
        "name": "African Penguin",
        "wiki": "African penguin",
        "fact": "A warm-weather penguin living on sunny southern African beaches—it has pink patches above its eyes that help cool its body.",
    },
    "meerkat": {
        "name": "Meerkat",
        "wiki": "Meerkat",
        "fact": "Lives in bustling underground desert burrows where one sentry always stands tall on hind legs scanning the sky for hawks.",
    },
    "ethiopian_wolf": {
        "name": "Ethiopian Wolf",
        "wiki": "Ethiopian wolf",
        "fact": "Africa's rarest wild dog, trotting across the cool high-altitude grasslands of Ethiopia's mountains hunting giant mole-rats.",
    },
    "barbary_macaque": {
        "name": "Barbary Macaque",
        "wiki": "Barbary macaque",
        "fact": "A clever tailless monkey of North Africa's cedar mountains where fathers famously help groom and carry baby monkeys.",
    },
    "black_rhinoceros": {
        "name": "Black Rhinoceros",
        "wiki": "Black rhinoceros",
        "fact": "Uses its prehensile, finger-like upper lip to pluck twigs and leaves from thorny bushes across African savannas.",
    },
    "oryx": {
        "name": "Gemsbok (Desert Oryx)",
        "wiki": "Gemsbok",
        "fact": "A striking desert antelope with long spear-like horns that can survive weeks without drinking water by getting moisture from desert melons and roots.",
    },
    "pangolin": {
        "name": "Pangolin",
        "wiki": "Pangolin",
        "fact": "The only mammal covered in overlapping keratin scales (like a walking pine cone!) that curls into an armored ball for defense.",
    },
    # Asia & Middle East
    "giant_panda": {
        "name": "Giant Panda",
        "wiki": "Giant panda",
        "fact": "Spends up to 12 hours a day munching bamboo using an extra 'pseudo-thumb' wrist bone evolved just for gripping stalks!",
    },
    "snow_leopard": {
        "name": "Snow Leopard",
        "wiki": "Snow leopard",
        "fact": "Nicknamed the 'ghost of the mountains,' this elusive big cat uses its thick, meter-long tail like a balance pole—and wraps it around its nose like a scarf!",
    },
    "bengal_tiger": {
        "name": "Bengal Tiger",
        "wiki": "Bengal tiger",
        "fact": "An apex forest swimmer whose dark stripes appear not only on its fur, but right on its skin underneath!",
    },
    "indian_elephant": {
        "name": "Asian Elephant",
        "wiki": "Asian elephant",
        "fact": "Highly social and remarkably smart—Asian elephants recognize themselves in mirrors and comfort distressed herd members with their trunks.",
    },
    "indian_peafowl": {
        "name": "Indian Peafowl (Peacock)",
        "wiki": "Indian peafowl",
        "fact": "Males fan out a shimmering emerald-and-blue train of over 150 eye-spotted feathers to dazzle mates during courtship dances.",
    },
    "japanese_macaque": {
        "name": "Japanese Macaque (Snow Monkey)",
        "wiki": "Japanese macaque",
        "fact": "The northernmost-living wild monkey on Earth—famous for soaking in steaming geothermal hot springs during snowy Japanese winters!",
    },
    "red_crowned_crane": {
        "name": "Red-Crowned Crane",
        "wiki": "Red-crowned crane",
        "fact": "A symbol of luck and long life in East Asia, famous for graceful leaping courtship dances in snowy wetlands.",
    },
    "siberian_tiger": {
        "name": "Siberian (Amur) Tiger",
        "wiki": "Siberian tiger",
        "fact": "The largest wild cat species on Earth, wearing a thick pale winter coat to prowl snowy birch and pine forests.",
    },
    "orangutan": {
        "name": "Orangutan",
        "wiki": "Orangutan",
        "fact": "Its name means 'person of the forest' in Malay—these red-haired great apes even use big rainforest leaves as umbrellas in the rain!",
    },
    "komodo_dragon": {
        "name": "Komodo Dragon",
        "wiki": "Komodo dragon",
        "fact": "The world's largest living lizard, growing up to 3 meters (10 ft) long on a handful of rugged Indonesian islands!",
    },
    "red_panda": {
        "name": "Red Panda",
        "wiki": "Red panda",
        "fact": "A rusty-red, fluffy-tailed tree climber of misty Himalayan bamboo forests—actually in its own unique mammal family, not closely related to giant pandas!",
    },
    "philippine_tarsier": {
        "name": "Philippine Tarsier",
        "wiki": "Philippine tarsier",
        "fact": "Tiny enough to fit in your hand, yet each of its giant night-vision eyes is bigger than its entire brain, and its head turns 180 degrees!",
    },
    "saola_water_buffalo": {
        "name": "Asian Water Buffalo",
        "wiki": "Wild water buffalo",
        "fact": "Loves cooling off in muddy rivers and wetlands and sports huge sweeping crescent horns up to 2 meters wide.",
    },
    "przewalski_horse": {
        "name": "Przewalski's Wild Horse",
        "wiki": "Przewalski's horse",
        "fact": "The last truly wild horse subspecies on Earth—sturdy, stocky, and restored to the windswept steppes of Mongolia.",
    },
    "bactrian_camel": {
        "name": "Bactrian Camel",
        "wiki": "Bactrian camel",
        "fact": "This two-humped desert survivor handles extreme temperatures from blazing +40°C summers to freezing -30°C Gobi winters!",
    },
    "arabian_oryx": {
        "name": "Arabian Oryx",
        "wiki": "Arabian oryx",
        "fact": "Its bright white coat reflects blazing desert heat, and it can sense distant desert rainfall from dozens of kilometers away.",
    },
    "caracal": {
        "name": "Caracal",
        "wiki": "Caracal",
        "fact": "A sleek desert wildcat with dramatic black ear tufts that can leap 3 meters straight into the air to swat low-flying birds!",
    },
    "markhor": {
        "name": "Markhor",
        "wiki": "Markhor",
        "fact": "A majestic wild mountain goat with spectacular corkscrew-twisted horns scaling steep rocky cliffs in Central and South Asia.",
    },
    "saiga_antelope": {
        "name": "Saiga Antelope",
        "wiki": "Saiga antelope",
        "fact": "Sports a quirky oversized flexible nose that filters dust during summer migrations and warms icy air in steppe winters!",
    },
    "siberian_water_deer": {
        "name": "Sika Deer",
        "wiki": "Sika deer",
        "fact": "A graceful spotted woodland deer that keeps its bright white spots even as an adult and communicates with melodic whistles.",
    },
    "asiatic_black_bear": {
        "name": "Asiatic Black Bear (Moon Bear)",
        "wiki": "Asian black bear",
        "fact": "Easily recognized by the bright cream-colored crescent 'moon' shape on its chest—and it is a fantastic tree climber!",
    },
    "malayan_tapir": {
        "name": "Malayan Tapir",
        "wiki": "Malayan tapir",
        "fact": "Looks like a black-and-white panda mixed with an anteater! Its flexible little snout works like a snorkel when it swims.",
    },
    "king_cobra": {
        "name": "King Cobra",
        "wiki": "King cobra",
        "fact": "The world's longest venomous snake—and remarkably, the only snake species that builds a leafy nest and guards its eggs.",
    },
    "dugong": {
        "name": "Dugong",
        "wiki": "Dugong",
        "fact": "A gentle 'sea cow' that grazes on underwater seagrass meadows—sailors long ago mistook dugongs for mermaids!",
    },
    "persian_leopard": {
        "name": "Persian Leopard",
        "wiki": "Anatolian leopard",
        "fact": "One of the largest leopard subspecies, prowling rugged mountain ridges and rocky canyons across Western Asia.",
    },
    "turkish_van_wolf": {
        "name": "Anatolian Brown Bear",
        "wiki": "Syrian brown bear",
        "fact": "A lighter-coated mountain bear roaming forested highlands and rocky valleys of Anatolia and the Caucasus.",
    },
    # Oceania & Antarctica
    "red_kangaroo": {
        "name": "Red Kangaroo",
        "wiki": "Red kangaroo",
        "fact": "The largest marsupial on Earth! It bounces over 9 meters (30 ft) in a single leap using springy tendons, and carries joeys in its pouch.",
    },
    "koala": {
        "name": "Koala",
        "wiki": "Koala",
        "fact": "Sleeps up to 20 hours a day in eucalyptus trees to save energy—and has fingerprints nearly indistinguishable from a human's!",
    },
    "platypus": {
        "name": "Platypus",
        "wiki": "Platypus",
        "fact": "One of the few mammals that lays eggs! It hunts underwater with its eyes shut using an electro-sensitive duck-like bill.",
    },
    "kiwi_bird": {
        "name": "Kiwi",
        "wiki": "Kiwi (bird)",
        "fact": "A flightless, nocturnal New Zealand bird with hair-like feathers and nostrils right at the tip of its long beak to sniff out worms!",
    },
    "kea_parrot": {
        "name": "Kea",
        "wiki": "Kea",
        "fact": "The world's only alpine parrot—super curious, playful, and clever enough to solve multi-step puzzles in New Zealand's snowy mountains.",
    },
    "bird_of_paradise": {
        "name": "Bird-of-Paradise",
        "wiki": "Bird-of-paradise",
        "fact": "Rainforest dancers of New Guinea with neon plumes that perform elaborate choreographed routines to impress mates!",
    },
    "manta_ray": {
        "name": "Giant Oceanic Manta Ray",
        "wiki": "Giant oceanic manta ray",
        "fact": "Glides like an underwater spaceship with a wingspan up to 7 meters (23 ft), gently filter-feeding on microscopic plankton.",
    },
    "emperor_penguin": {
        "name": "Emperor Penguin",
        "wiki": "Emperor penguin",
        "fact": "The tallest penguin on Earth—fathers balance a single egg on top of their feet beneath a warm brood pouch right through freezing Antarctic winter!",
    },
    "weddell_seal": {
        "name": "Weddell Seal",
        "wiki": "Weddell seal",
        "fact": "Dives over 600 meters deep under thick Antarctic sea ice and uses its front teeth to gently file open breathing holes.",
    },
    "humpback_whale": {
        "name": "Humpback Whale",
        "wiki": "Humpback whale",
        "fact": "Famous for leaping completely out of the ocean and singing complex underwater songs that travel for dozens of miles.",
    },
    "fruit_bat": {
        "name": "Flying Fox (Fruit Bat)",
        "wiki": "Pteropus",
        "fact": "Gentle fruit-eating island bats that play a vital role pollinating rainforest blossoms and spreading seeds across tropical islands.",
    },
    "clownfish": {
        "name": "Clownfish",
        "wiki": "Amphiprioninae",
        "fact": "Lives safely inside stinging sea anemones thanks to a special mucus coat—the fish gets protection and keeps the anemone clean!",
    },
}

# Subregional fallback defaults so every single country/territory on Earth gets
# geographically authentic biomes, wildlife, and crops even before per-country overrides!
SUBREGION_PROFILES: dict[str, dict] = {
    "North America": {
        "biomes": ["temperate_forest", "temperate_grassland", "boreal_taiga"],
        "animals": ["bald_eagle", "beaver", "grizzly_bear"],
        "crops": ["Corn (Maize)", "Wheat", "Soybeans", "Potatoes", "Apples"],
    },
    "Central America": {
        "biomes": ["tropical_rainforest", "cloud_forest", "coral_reef"],
        "animals": ["jaguar", "three_toed_sloth", "resplendent_quetzal"],
        "crops": ["Coffee", "Bananas", "Sugarcane", "Corn (Maize)", "Cacao"],
    },
    "Caribbean": {
        "biomes": ["island_tropical", "coral_reef", "mangrove_coast"],
        "animals": ["green_sea_turtle", "flamingo", "humpback_whale"],
        "crops": ["Sugarcane", "Bananas", "Coconuts", "Coffee", "Citrus Fruits"],
    },
    "South America": {
        "biomes": ["tropical_rainforest", "alpine_mountains", "temperate_grassland"],
        "animals": ["jaguar", "capybara", "andean_condor"],
        "crops": ["Coffee", "Soybeans", "Corn (Maize)", "Potatoes", "Bananas"],
    },
    "Northern Europe": {
        "biomes": ["boreal_taiga", "fjords_coastal", "temperate_forest"],
        "animals": ["reindeer", "atlantic_puffin", "red_fox"],
        "crops": ["Barley", "Oats", "Wheat", "Potatoes", "Rapeseed (Canola)"],
    },
    "Western Europe": {
        "biomes": ["temperate_forest", "alpine_mountains", "wetlands"],
        "animals": ["red_deer", "red_fox", "european_hedgehog"],
        "crops": ["Wheat", "Grapes", "Sugar Beets", "Potatoes", "Barley"],
    },
    "Southern Europe": {
        "biomes": ["mediterranean", "alpine_mountains", "temperate_forest"],
        "animals": ["mediterranean_monk_seal", "golden_eagle", "red_fox"],
        "crops": ["Olives", "Grapes", "Wheat", "Tomatoes", "Citrus Fruits"],
    },
    "Eastern Europe": {
        "biomes": ["temperate_forest", "steppe", "wetlands"],
        "animals": ["european_bison", "gray_wolf", "white_stork"],
        "crops": ["Wheat", "Sunflowers", "Corn (Maize)", "Potatoes", "Barley"],
    },
    "Central Europe": {
        "biomes": ["temperate_forest", "alpine_mountains", "wetlands"],
        "animals": ["red_deer", "chamois", "white_stork"],
        "crops": ["Wheat", "Barley", "Potatoes", "Sugar Beets", "Apples"],
    },
    "Southeast Europe": {
        "biomes": ["mediterranean", "temperate_forest", "alpine_mountains"],
        "animals": ["eurasian_brown_bear", "golden_eagle", "chamois"],
        "crops": ["Wheat", "Corn (Maize)", "Grapes", "Plums", "Olives"],
    },
    "Northern Africa": {
        "biomes": ["hot_desert", "mediterranean", "river_valley_oasis"],
        "animals": ["fennec_fox", "dromedary_camel", "barbary_macaque"],
        "crops": ["Dates", "Olives", "Wheat", "Citrus Fruits", "Tomatoes"],
    },
    "Western Africa": {
        "biomes": ["savanna", "tropical_rainforest", "mangrove_coast"],
        "animals": ["african_elephant", "chimpanzee", "hippopotamus"],
        "crops": ["Cocoa", "Cassava", "Yams", "Millet", "Cashews"],
    },
    "Middle Africa": {
        "biomes": ["tropical_rainforest", "savanna", "wetlands"],
        "animals": ["mountain_gorilla", "chimpanzee", "african_elephant"],
        "crops": ["Cassava", "Plantains", "Cocoa", "Coffee", "Palm Oil"],
    },
    "Eastern Africa": {
        "biomes": ["savanna", "alpine_mountains", "coral_reef"],
        "animals": ["african_lion", "giraffe", "african_elephant"],
        "crops": ["Coffee", "Tea", "Maize (Corn)", "Bananas", "Sorghum"],
    },
    "Southern Africa": {
        "biomes": ["savanna", "hot_desert", "mediterranean"],
        "animals": ["african_lion", "meerkat", "zebra"],
        "crops": ["Maize (Corn)", "Sugarcane", "Grapes", "Citrus Fruits", "Sorghum"],
    },
    "Western Asia": {
        "biomes": ["hot_desert", "mediterranean", "alpine_mountains"],
        "animals": ["arabian_oryx", "caracal", "dromedary_camel"],
        "crops": ["Dates", "Wheat", "Olives", "Pistachios", "Figs"],
    },
    "Central Asia": {
        "biomes": ["steppe", "cold_desert", "alpine_mountains"],
        "animals": ["snow_leopard", "saiga_antelope", "bactrian_camel"],
        "crops": ["Wheat", "Cotton", "Melons", "Barley", "Apricots"],
    },
    "Southern Asia": {
        "biomes": ["tropical_rainforest", "alpine_mountains", "river_valley_oasis"],
        "animals": ["bengal_tiger", "indian_elephant", "red_panda"],
        "crops": ["Rice", "Wheat", "Tea", "Sugarcane", "Spices"],
    },
    "Eastern Asia": {
        "biomes": ["temperate_forest", "alpine_mountains", "cold_desert"],
        "animals": ["red_crowned_crane", "siberian_water_deer", "asiatic_black_bear"],
        "crops": ["Rice", "Tea", "Soybeans", "Wheat", "Cabbage"],
    },
    "South-Eastern Asia": {
        "biomes": ["tropical_rainforest", "coral_reef", "mangrove_coast"],
        "animals": ["orangutan", "indian_elephant", "malayan_tapir"],
        "crops": ["Rice", "Rubber", "Coconuts", "Coffee", "Mangoes"],
    },
    "Australia and New Zealand": {
        "biomes": ["outback_scrub", "temperate_rainforest", "coral_reef"],
        "animals": ["red_kangaroo", "koala", "platypus"],
        "crops": ["Wheat", "Barley", "Sugarcane", "Grapes", "Kiwifruit"],
    },
    "Melanesia": {
        "biomes": ["tropical_rainforest", "coral_reef", "island_tropical"],
        "animals": ["bird_of_paradise", "green_sea_turtle", "fruit_bat"],
        "crops": ["Taro", "Coconuts", "Cacao", "Coffee", "Sweet Potatoes"],
    },
    "Micronesia": {
        "biomes": ["island_tropical", "coral_reef", "mangrove_coast"],
        "animals": ["manta_ray", "clownfish", "green_sea_turtle"],
        "crops": ["Coconuts", "Breadfruit", "Taro", "Bananas", "Cassava"],
    },
    "Polynesia": {
        "biomes": ["island_tropical", "coral_reef", "volcanic_highlands"],
        "animals": ["humpback_whale", "green_sea_turtle", "manta_ray"],
        "crops": ["Taro", "Coconuts", "Bananas", "Vanilla", "Breadfruit"],
    },
    "Antarctic": {
        "biomes": ["polar_ice", "arctic_tundra"],
        "animals": ["emperor_penguin", "weddell_seal", "humpback_whale"],
        "crops": ["None grown outdoors (hydroponic research station greens only)"],
    },
}
