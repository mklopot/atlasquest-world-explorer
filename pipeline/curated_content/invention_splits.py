"""Expands bundled multi-invention cards into individual, single-invention cards
so EVERY distinct invention gets its own card, year, explanation, and dedicated photo!
"""

from __future__ import annotations

INVENTION_SPLITS: dict[str, list[dict]] = {
    "Cochlear Implant (Bionic Ear) & Google Maps": [
        {"name": "Cochlear Implant (Bionic Ear)", "year": "1978", "note": "Melbourne professor Graeme Clark invented the multi-channel cochlear implant, helping hundreds of thousands of deaf children and adults hear!", "wiki": "Cochlear implant"},
        {"name": "Google Maps", "year": "2004", "note": "Developed in Sydney by brothers Lars and Jens Eilstrup Rasmussen (Where 2 Technologies) before becoming the world's favorite digital map!", "wiki": "Digital mapping"},
    ],
    "Frequency-Hopping Wireless & Postcards": [
        {"name": "Frequency-Hopping Wireless (Hedy Lamarr)", "year": "1941", "note": "Vienna-born actress and inventor Hedy Lamarr co-invented frequency-hopping spread spectrum—a foundation for Wi-Fi, GPS, and Bluetooth!", "wiki": "Spectrum analyzer"},
        {"name": "The Postcard", "year": "1869", "note": "Austria-Hungary issued the world's very first official postal cards (Correspondenz-Karte), revolutionizing quick, affordable mail worldwide!", "wiki": "Postcard"},
    ],
    "Big Bang Theory & World Wide Web Co-Creation": [
        {"name": "Big Bang Theory (Georges Lemaître)", "year": "1927", "note": "Belgian physicist-priest Georges Lemaître proposed that the universe is expanding from a 'primeval atom'—what we now call the Big Bang!", "wiki": "Big Bang"},
        {"name": "World Wide Web Co-Creation (Robert Cailliau)", "year": "1990", "note": "Belgian computer scientist Robert Cailliau collaborated with Tim Berners-Lee at CERN to design the World Wide Web and its first browser!", "wiki": "World Wide Web"},
    ],
    "Praline Filled Chocolates & Belgian Fries": [
        {"name": "Praline Filled Chocolates (Jean Neuhaus)", "year": "1912", "note": "Brussels chocolatier Jean Neuhaus II invented the hollow chocolate shell filled with silky creams and nuts—creating the modern praline!", "wiki": "Belgian praline"},
        {"name": "Belgian Fries (Frites)", "year": "1700s", "note": "Twice-fried crispy golden potato sticks served in paper cones across Belgium's beloved neighborhood frietkots!", "wiki": "French fries"},
    ],
    "Viber Messaging & World of Tanks": [
        {"name": "Viber Messaging App", "year": "2010", "note": "Minsk-engineered voice and messaging app connecting over a billion people worldwide!", "wiki": "Smartphone"},
        {"name": "World of Tanks Video Game", "year": "2010", "note": "Created by Minsk-founded studio Wargaming, becoming one of the world's most popular multiplayer historical strategy games.", "wiki": "Video game"},
    ],
    "Swiss Army Knife & Potato Peeler": [
        {"name": "Swiss Army Knife", "year": "1891", "note": "Karl Elsener in Ibach crafted the compact folding multi-tool with blades, screwdrivers, and openers now carried by campers and astronauts!", "wiki": "Swiss Army knife"},
        {"name": "Rex Vegetable Peeler", "year": "1947", "note": "Zurich inventor Alfred Neweczerzal patented the iconic aluminum Y-shaped Rex peeler—still a staple in kitchens around the world!", "wiki": "Peeler"},
    ],
    "The Four Great Inventions (Paper, Printing, Compass, Gunpowder)": [
        {"name": "Papermaking (Cai Lun)", "year": "105 CE", "note": "Han dynasty official Cai Lun perfected making smooth paper from tree bark, hemp, and rags—transforming books and learning worldwide!", "wiki": "Papermaking"},
        {"name": "Movable-Type Printing (Bi Sheng)", "year": "1040 CE", "note": "Song dynasty artisan Bi Sheng invented reusable baked-clay movable type centuries before printing reached Europe!", "wiki": "Movable type"},
        {"name": "The Magnetic Compass", "year": "c. 200 BCE", "note": "Chinese scholars carved naturally magnetic lodestone into pointing spoons and needles—making open-ocean navigation possible!", "wiki": "Compass"},
        {"name": "Gunpowder & Fireworks", "year": "800s CE", "note": "Tang dynasty alchemists discovered black powder, leading to dazzling celebratory fireworks and rockets!", "wiki": "Fireworks"},
    ],
    "Silk Weaving & Porcelain": [
        {"name": "Silk Weaving (Sericulture)", "year": "c. 3000 BCE", "note": "Ancient Chinese weavers unraveled silkworm cocoons into shimmering thread—giving the legendary Silk Road trade network its name!", "wiki": "Silk"},
        {"name": "Porcelain Ceramics", "year": "c. 600 CE", "note": "Kiln masters in Jingdezhen fired pure white kaolin clay at extreme heat to invent translucent, bell-ringing porcelain ('china')!", "wiki": "Chinese ceramics"},
    ],
    "Seismoscope (Earthquake Detector) & Kites": [
        {"name": "Seismoscope (Zhang Heng)", "year": "132 CE", "note": "Astronomer Zhang Heng built an ornate bronze vessel with eight dragons that dropped a ball pointing toward distant earthquakes!", "wiki": "Seismometer"},
        {"name": "Kites", "year": "c. 500 BCE", "note": "Chinese craftspeople invented bamboo-and-silk kites for wind measurement, signaling, and joyful sky art!", "wiki": "Kite"},
    ],
    "Paper Money & Wheelbarrow": [
        {"name": "Paper Money (Jiaozi)", "year": "1024 CE", "note": "Merchants in Song dynasty Sichuan introduced the world's first government-backed paper banknotes so traders didn't haul heavy coins!", "wiki": "Jiaozi (currency)"},
        {"name": "The Wheelbarrow", "year": "c. 200 CE", "note": "Han dynasty engineers invented the single-wheeled cart, letting one person push heavy loads along narrow paths!", "wiki": "Wheelbarrow"},
    ],
    "The Word 'Robot' & Sugar Cubes": [
        {"name": "The Word 'Robot' (Karel & Josef Čapek)", "year": "1920", "note": "Czech playwright Karel Čapek's sci-fi play 'R.U.R.' gave the entire world the word 'robot' (from the Czech word for forced labor)!", "wiki": "Robot"},
        {"name": "Sugar Cubes (Jakub Kryštof Rad)", "year": "1843", "note": "After his wife cut her finger chipping a giant sugarloaf in Dačice, refinery director Jakub Kryštof Rad invented neat little sugar cubes!", "wiki": "Sugar cube"},
    ],
    "Lightning Rod (Independent) & Ship Propeller": [
        {"name": "Ship Screw Propeller (Josef Ressel)", "year": "1827", "note": "Bohemian-born inventor Josef Ressel designed and tested the first practical marine screw propeller, powering modern ocean vessels!", "wiki": "Propeller"},
        {"name": "Weather-Vane Lightning Rod (Prokop Diviš)", "year": "1754", "note": "Czech scientist-priest Prokop Diviš erected an early grounded lightning conductor in Moravia independently of Benjamin Franklin!", "wiki": "Lightning rod"},
    ],
    "MP3 Digital Audio & Aspirin": [
        {"name": "MP3 Digital Audio Compression", "year": "1993", "note": "Engineers at Germany's Fraunhofer Institute invented the MP3 format, shrinking music files so thousands of songs fit in your pocket!", "wiki": "MP3"},
        {"name": "Aspirin (Felix Hoffmann)", "year": "1897", "note": "German chemist Felix Hoffmann synthesized pure acetylsalicylic acid, creating one of the most widely used medicines in history!", "wiki": "Aspirin"},
    ],
    "Loudspeaker & C++ Programming Language": [
        {"name": "Electrodynamic Loudspeaker (Peter L. Jensen)", "year": "1915", "note": "Danish engineer Peter L. Jensen co-invented the moving-coil loudspeaker that powers concert halls, radios, and home speakers!", "wiki": "Loudspeaker"},
        {"name": "C++ Programming Language (Bjarne Stroustrup)", "year": "1979", "note": "Aarhus-born computer scientist Bjarne Stroustrup created C++, powering video games, web browsers, and Mars rovers!", "wiki": "C++"},
    ],
    "Papyrus Paper & Hieroglyphics": [
        {"name": "Papyrus Writing Scrolls", "year": "c. 3000 BCE", "note": "Ancient Egyptians pressed criss-crossed strips of Nile papyrus reeds into durable writing sheets—the origin of the English word 'paper!'", "wiki": "Papyrus"},
        {"name": "Egyptian Hieroglyphics", "year": "c. 3200 BCE", "note": "One of humanity's earliest writing systems, combining pictorial symbols and phonetic sounds carved onto temples and scrolls!", "wiki": "Egyptian hieroglyphs"},
    ],
    "365-Day Solar Calendar & Shadow Clocks": [
        {"name": "365-Day Solar Calendar", "year": "c. 2500 BCE", "note": "Egyptian astronomers tracked the star Sirius and Nile floods to divide the year into 12 months totaling 365 days!", "wiki": "Egyptian calendar"},
        {"name": "Shadow Clocks & Obelisk Sundials", "year": "c. 1500 BCE", "note": "Ancient Egyptians used sunlit T-shaped shadow clocks and towering obelisks to divide daylight into regular hours!", "wiki": "Sundial"},
    ],
    "Toothpaste, Breath Mints & Ink": [
        {"name": "Ancient Toothpaste & Breath Mints", "year": "c. 3000 BCE", "note": "Egyptians mixed mint, myrrh, rock salt, and iris flowers to clean teeth and freshen breath thousands of years ago!", "wiki": "Toothpaste"},
        {"name": "Carbon Black Ink", "year": "c. 2500 BCE", "note": "Scribes blended soot with water and tree gum to craft permanent black ink still legible on papyrus scrolls millennia later!", "wiki": "Ink"},
    ],
    "Surgical Instruments & Door Locks": [
        {"name": "Pin-Tumbler Door Locks", "year": "c. 2000 BCE", "note": "Ancient Egyptian carpenters built wooden pin-tumbler locks with pegged keys—the direct ancestor of modern house locks!", "wiki": "Pin tumbler lock"},
        {"name": "Ancient Surgical Instruments", "year": "c. 1600 BCE", "note": "Medical texts like the Edwin Smith Papyrus documented bronze scalpels, forceps, and stitches for treating injuries.", "wiki": "Surgical instrument"},
    ],
    "Ge'ez Script & Lalibela Monolithic Architecture": [
        {"name": "Ge'ez Alphabet (Fidel)", "year": "c. 400 CE", "note": "One of the world's oldest continuously used scripts, still writing Amharic and Tigrinya across Ethiopia today!", "wiki": "Geʽez script"},
        {"name": "Lalibela Rock-Hewn Architecture", "year": "1200s", "note": "Ethiopian master stonecutters carved 11 entire monumental churches downward out of solid volcanic bedrock!", "wiki": "Rock-Hewn Churches, Lalibela"},
    ],
    "Linux & Git": [
        {"name": "Linux Operating System Kernel", "year": "1991", "note": "As a 21-year-old student in Helsinki, Linus Torvalds built the open-source Linux kernel that now powers Android phones, cloud servers, and supercomputers!", "wiki": "Linux"},
        {"name": "Git Version Control System", "year": "2005", "note": "Also created by Linus Torvalds, Git lets millions of software developers worldwide collaborate safely on code!", "wiki": "Git"},
    ],
    "SMS Text Messaging & Dish-Drying Cabinets": [
        {"name": "SMS Text Messaging (Matti Makkonen)", "year": "1984", "note": "Finnish engineer Matti Makkonen championed the concept of short text messages over cellular networks—changing how the whole world chats!", "wiki": "SMS"},
        {"name": "Dish-Drying Cabinet (Maiju Gebhard)", "year": "1944", "note": "Finnish inventor Maiju Gebhard put slatted drying racks right inside kitchen cupboards above the sink, saving families hours every week!", "wiki": "Dish drying cabinet"},
    ],
    "Angry Birds & Modern Saunas": [
        {"name": "Angry Birds Video Game", "year": "2009", "note": "Espoo studio Rovio created the slingshot physics game that became one of the first billion-download mobile sensations!", "wiki": "Mobile game"},
        {"name": "Traditional Finnish Sauna", "year": "Ancient–Present", "note": "Wood-heated steam rooms perfected over millennia in Finland—there are over 3 million saunas for 5.6 million Finns!", "wiki": "Sauna"},
    ],
    "Modern Soccer & Rugby Rules": [
        {"name": "Modern Soccer (Football) Rules", "year": "1863", "note": "The Football Association met in London in 1863 to write the Laws of the Game, launching the world's most popular sport!", "wiki": "Wembley Stadium"},
        {"name": "Rugby Football", "year": "1823–1871", "note": "Born at Rugby School in Warwickshire, England, rugby grew into a beloved global team sport!", "wiki": "Rugby union"},
    ],
    "Democracy & The Olympic Games": [
        {"name": "Athenian Democracy", "year": "508 BCE", "note": "Ancient Athens introduced citizen assemblies and voting ('demos' = people, 'kratos' = power), inspiring democratic governments worldwide!", "wiki": "Athenian democracy"},
        {"name": "The Olympic Games", "year": "776 BCE", "note": "Ancient Greek athletes gathered at Olympia every four years for running, discus, and wrestling—inspiring the modern Olympics!", "wiki": "Olympia, Greece"},
    ],
    "Theater, Geometry & Water Mills": [
        {"name": "Classical Amphitheater Drama", "year": "c. 500 BCE", "note": "Greek playwrights invented tragedy, comedy, and acoustically engineered open-air stone theaters like Epidaurus!", "wiki": "Ancient Theatre of Epidaurus"},
        {"name": "Euclidean Geometry", "year": "c. 300 BCE", "note": "Greek mathematicians Euclid, Pythagoras, and Archimedes wrote geometry proofs still taught in every middle-school math class!", "wiki": "Euclid's Elements"},
        {"name": "The Water Mill", "year": "c. 250 BCE", "note": "Greek engineers harnessed flowing rivers with geared waterwheels to grind grain and power workshops!", "wiki": "Watermill"},
    ],
    "The Kayak (Qajaq) & Parka (Anorak)": [
        {"name": "The Kayak (Qajaq)", "year": "Over 4,000 Years Ago", "note": "Inuit builders crafted sleek, waterproof driftwood-and-seal-skin kayaks agile enough to glide silently through icy Arctic waters!", "wiki": "Kayak"},
        {"name": "The Parka (Anorak)", "year": "Over 4,000 Years Ago", "note": "Inuit tailors invented hooded windproof anorak parkas—keeping people warm in sub-zero polar storms!", "wiki": "Parka"},
    ],
    "CAPTCHA & Duolingo Language App": [
        {"name": "CAPTCHA Web Security (Luis von Ahn)", "year": "2000", "note": "Guatemala City-born computer scientist Luis von Ahn co-invented CAPTCHA puzzles to tell humans apart from automated internet bots!", "wiki": "CAPTCHA"},
        {"name": "Duolingo Free Language App", "year": "2011", "note": "Co-founded by Luis von Ahn to make learning over 40 world languages fun, bite-sized, and free for students everywhere!", "wiki": "Duolingo"},
    ],
    "Subak Water-Sharing Terraces & Gamelan Orchestras": [
        {"name": "Subak Cooperative Rice Terraces", "year": "800s", "note": "Balinese farmers engineered UNESCO-listed water-temple irrigation canals sharing mountain spring water fairly across sculpted hillsides!", "wiki": "Subak (irrigation)"},
        {"name": "Gamelan Percussion Orchestras", "year": "Ancient–Present", "note": "Indonesian musicians cast tuned bronze gongs, metallophones, and drums into shimmering interlocking ensembles!", "wiki": "Gamelan"},
    ],
    "Zero (0), Decimal System & Algebra": [
        {"name": "Zero (0) & Decimal Place Value", "year": "c. 500 CE", "note": "Indian mathematicians Aryabhata and Brahmagupta formalized zero as a number and the base-10 decimal place-value system used worldwide!", "wiki": "Abacus"},
        {"name": "Classical Algebra Foundations (Brahmagupta)", "year": "628 CE", "note": "Brahmagupta published rules for solving quadratic equations and working with negative numbers centuries ahead of Europe!", "wiki": "Brahmagupta"},
    ],
    "Chess (Chaturanga) & Snakes and Ladders": [
        {"name": "Chess (Chaturanga)", "year": "c. 600 CE", "note": "Gupta-era India invented chaturanga—a 64-square strategy board game that traveled along trade routes to become modern chess!", "wiki": "Chess"},
        {"name": "Snakes and Ladders (Moksha Patam)", "year": "Ancient India", "note": "Originally a colorful Indian board game teaching kindness (ladders) and avoiding bad habits (snakes)!", "wiki": "Snakes and ladders"},
    ],
    "Shampoo, Buttons & Cotton Spinning": [
        {"name": "Shampoo (Chāmpo)", "year": "Ancient India", "note": "Herbal hair-washing oils and soapberries ('chāmpo') from India introduced shampooing to the wider world!", "wiki": "Shampoo"},
        {"name": "Shell Buttons & Fine Cotton Spinning", "year": "c. 2000 BCE", "note": "Indus Valley artisans carved the earliest known decorative shell buttons and wove prized ultra-fine cotton cloth!", "wiki": "Button"},
    ],
    "Hypodermic Needle & Flavored Potato Chips": [
        {"name": "Hypodermic Needle (Francis Rynd)", "year": "1844", "note": "Dublin physician Francis Rynd invented the hollow medical needle, making safe modern injections and vaccines possible!", "wiki": "Hypodermic needle"},
        {"name": "Flavored Potato Chips (Joe 'Spud' Murphy)", "year": "1954", "note": "Dublin entrepreneur Joe Murphy invented the seasoning technique behind cheese-and-onion and flavored crisps worldwide!", "wiki": "Potato chip"},
    ],
    "Qanat Underground Water Aqueducts & Windcatchers (Badgir)": [
        {"name": "Qanat Underground Desert Aqueducts", "year": "c. 1000 BCE", "note": "Ancient Persian engineers dug gently sloping underground tunnels carrying cool mountain snowmelt miles across scorching deserts without evaporating!", "wiki": "Qanat"},
        {"name": "Windcatchers (Badgir) Natural Cooling", "year": "Ancient Persia", "note": "Tall desert rooftop towers catch cool breezes and channel them down into homes—electricity-free natural air conditioning!", "wiki": "Windcatcher"},
    ],
    "Yakhchāl Ancient Desert Ice-Makers & Windmills": [
        {"name": "Yakhchāl Ancient Desert Ice-Houses", "year": "c. 400 BCE", "note": "Beamed mud-brick domes over deep shaded pits let Persians freeze winter water and store solid ice all summer in the desert!", "wiki": "Yakhchāl"},
        {"name": "Vertical-Axis Windmills (Asbad)", "year": "800s CE", "note": "Persian engineers in Sistan built the world's first practical windmills to grind grain and pump water!", "wiki": "Windmill"},
    ],
    "Cuneiform Writing & The Potter's Wheel": [
        {"name": "Cuneiform Writing", "year": "c. 3400 BCE", "note": "Ancient Sumerian scribes in Uruk pressed wedge-shaped reed marks into clay tablets—humanity's earliest known writing system!", "wiki": "Cuneiform"},
        {"name": "The Potter's Wheel & Wheeled Carts", "year": "c. 3500 BCE", "note": "Mesopotamian artisans invented spinning clay wheels and soon adapted solid wooden wheels onto axles for transport!", "wiki": "Potter's wheel"},
    ],
    "Geothermal District Heating & Carbon-to-Stone Capture": [
        {"name": "Geothermal District Heating", "year": "1930s–Present", "note": "Iceland pipes naturally boiling volcanic groundwater to heat almost 90% of homes, greenhouses, and even snowy sidewalks cleanly!", "wiki": "Geothermal power in Iceland"},
        {"name": "Carbfix Carbon-to-Stone Capture", "year": "2012–Present", "note": "Icelandic scientists pump captured CO₂ dissolved in water into volcanic basalt rock where it permanently turns into solid stone in under 2 years!", "wiki": "Hellisheiði Power Station"},
    ],
    "Waze Navigation & PillCam Swallowable Camera": [
        {"name": "Waze Crowdsourced GPS Navigation", "year": "2008", "note": "Created in Israel to let drivers share real-time traffic jams and fastest routes on their smartphones!", "wiki": "Satellite navigation"},
        {"name": "PillCam Swallowable Medical Camera", "year": "1998", "note": "Israeli engineers shrunk a tiny wireless camera into a vitamin-sized capsule doctors use to examine digestion painlessly!", "wiki": "Capsule endoscopy"},
    ],
    "USB Flash Drive Memory Co-Design & Cherry Tomato Varieties": [
        {"name": "USB Flash Drive (DiskOnKey)", "year": "1999", "note": "Israeli company M-Systems (Dov Moran) patented and launched DiskOnKey, one of the first pocket USB flash drives!", "wiki": "USB flash drive"},
        {"name": "Long-Shelf-Life Cherry Tomatoes", "year": "1970s", "note": "Agricultural scientists at Hebrew University bred sweet, crisp cherry tomatoes that stay fresh on vines and grocery shelves worldwide!", "wiki": "Cherry tomato"},
    ],
    "Eyeglasses & The Radio": [
        {"name": "Eyeglasses (Spectacles)", "year": "c. 1286", "note": "Northern Italian glassmakers riveted two magnifying lenses together to invent wearable eyeglasses—helping millions read clearly!", "wiki": "Glasses"},
        {"name": "Long-Distance Radio (Guglielmo Marconi)", "year": "1895–1901", "note": "Bologna-born Nobel laureate Guglielmo Marconi pioneered wireless radio telegraphy, sending the first radio signal across the Atlantic Ocean!", "wiki": "Radio receiver"},
    ],
    "QR Code & Emoji": [
        {"name": "QR Code (Masahiro Hara)", "year": "1994", "note": "Denso Wave engineer Masahiro Hara invented the scannable 2D square barcode inspired by the black-and-white stones of the board game Go!", "wiki": "QR code"},
        {"name": "Emoji (Shigetaka Kurita)", "year": "1999", "note": "Japanese designer Shigetaka Kurita created the original 176-icon mobile emoji set—now a universal visual language on every phone!", "wiki": "Emoji"},
    ],
    "Blue LEDs & Portable Walkman": [
        {"name": "High-Efficiency Blue LEDs", "year": "1993", "note": "Japanese Nobel Prize physicists Isamu Akasaki, Hiroshi Amano, and Shuji Nakamura invented bright blue LEDs—unlocking energy-saving white LED bulbs and smartphone screens!", "wiki": "Light-emitting diode"},
        {"name": "Sony Walkman Portable Music Player", "year": "1979", "note": "Sony engineers shrunk cassette playback into a pocket-sized player with lightweight headphones, letting people carry music anywhere!", "wiki": "Walkman"},
    ],
    "Turtle Ships (Geobukseon) & Smartphone Tech": [
        {"name": "Turtle Ships (Geobukseon)", "year": "1592", "note": "Admiral Yi Sun-sin's armored, spike-roofed Korean warships featured dragon-head cannons and outmaneuvered vast invasion fleets!", "wiki": "Turtle ship"},
        {"name": "OLED & Foldable Smartphone Displays", "year": "2000s–Present", "note": "South Korean tech engineers pioneered ultra-vivid flexible OLED screens and high-speed memory chips inside phones worldwide!", "wiki": "OLED"},
    ],
    "Tyrian Purple Dye & Glassblowing": [
        {"name": "Tyrian Royal Purple Dye", "year": "c. 1200 BCE", "note": "Ancient Phoenician dyers in Tyre extracted rare, colorfast royal purple dye from Mediterranean murex sea snails!", "wiki": "Tyrian purple"},
        {"name": "Free-Blown Glassblowing", "year": "c. 50 BCE", "note": "Craftspeople along the Lebanese coast invented blowpipes to inflate molten glass into clear bottles and bowls!", "wiki": "Glassblowing"},
    ],
    "Microscope & Telescope Improvements": [
        {"name": "Compound Microscope & Microbiology", "year": "1590–1676", "note": "Dutch lensmakers Zacharias Janssen and Antonie van Leeuwenhoek crafted microscopes that revealed bacteria and living cells for the very first time!", "wiki": "Optical microscope"},
        {"name": "Refracting Telescope (Hans Lippershey)", "year": "1608", "note": "Middelburg spectacle-maker Hans Lippershey filed the earliest recorded patent for a spyglass telescope—soon pointed at the stars!", "wiki": "Refracting telescope"},
    ],
    "Bluetooth & Wi-Fi Technology": [
        {"name": "Bluetooth Wireless Protocol (Jaap Haartsen)", "year": "1994", "note": "Dutch engineer Jaap Haartsen (working for Ericsson) invented the Bluetooth short-range radio specification linking headphones and phones!", "wiki": "Bluetooth"},
        {"name": "Wi-Fi Wireless Networking (Vic Hayes)", "year": "1997", "note": "Dutch engineer Vic Hayes chaired the IEEE 802.11 committee that created global Wi-Fi standards—earning the nickname 'Father of Wi-Fi!'", "wiki": "Wi-Fi"},
    ],
    "Jet Boat & Commercial Bungee Jumping": [
        {"name": "Water-Jet Boat (Bill Hamilton)", "year": "1954", "note": "New Zealand farmer-inventor Bill Hamilton built a propeller-free jet boat able to skim through shallow rocky mountain rivers!", "wiki": "Jetboat"},
        {"name": "Commercial Bungee Jumping (A. J. Hackett)", "year": "1988", "note": "Inspired by Vanuatu's land diving, Kiwi adventurer A. J. Hackett opened the world's first commercial bungee bridge near Queenstown!", "wiki": "Bungee jumping"},
    ],
    "Zorbing & Electric Fences": [
        {"name": "Electric Farm Fencing (Bill Gallagher)", "year": "1936", "note": "New Zealand inventor Bill Gallagher pioneered safe pulsed electric fences helping farmers worldwide rotate livestock pastures!", "wiki": "Electric fence"},
        {"name": "Zorbing (Inflatable Rolling Spheres)", "year": "1994", "note": "Invented in Rotorua, New Zealand—riders roll downhill cushioned inside a giant transparent double-walled air orb!", "wiki": "Zorbing"},
    ],
    "Banana Ketchup & Jeepneys": [
        {"name": "Banana Ketchup (Maria Orosa)", "year": "1942", "note": "Filipina food chemist and WWII heroine Maria Orosa invented tangy sweet banana ketchup when wartime tomatoes were scarce!", "wiki": "Banana ketchup"},
        {"name": "Artistic Passenger Jeepneys", "year": "1940s–Present", "note": "Filipino mechanics transformed surplus WWII jeeps into brightly painted, extended community buses—an icon of Manila streets!", "wiki": "Jeepney"},
    ],
    "Ñandutí 'Spiderweb' Lace & Recycled Orchestra of Cateura": [
        {"name": "Ñandutí 'Spiderweb' Lace", "year": "1700s–Present", "note": "Paraguayan artisans in Itauguá weave delicate radial silk and cotton lace inspired by Guaraní legends of spiderwebs!", "wiki": "Ñandutí"},
        {"name": "Recycled Orchestra of Cateura", "year": "2006–Present", "note": "Musicians and luthiers in Cateura craft playable violins, cellos, and flutes from oil drums and bottle caps—touring stages worldwide!", "wiki": "Violin"},
    ],
    "NEWater Ultra-Clean Recycled Water & Vertical Sky-Forests": [
        {"name": "NEWater Ultra-Clean Recycled Water", "year": "2003", "note": "Singapore pioneered multi-stage microfiltration and UV purification turning used water into ultra-pure drinking water!", "wiki": "NEWater"},
        {"name": "Vertical Sky-Forest Architecture", "year": "2000s–Present", "note": "Singapore integrates lush rooftop gardens and tree-draped Supertree towers into skyscrapers to cool its tropical city naturally!", "wiki": "Supertree Grove"},
    ],
    "Minecraft & Spotify": [
        {"name": "Minecraft Video Game", "year": "2009", "note": "Created in Stockholm by Mojang Studios, this blocky sandbox game became the best-selling video game in history!", "wiki": "Video game"},
        {"name": "Spotify Music Streaming", "year": "2008", "note": "Founded in Stockholm by Daniel Ek and Martin Lorentzon, transforming how hundreds of millions of people listen to music!", "wiki": "Headphones"},
    ],
    "Zipper (Modern Design) & Celsius Scale": [
        {"name": "Modern Tooth Zipper (Gideon Sundback)", "year": "1913", "note": "Swedish-American electrical engineer Gideon Sundback perfected the interlocking-tooth separable fastener we zip every day!", "wiki": "Zipper"},
        {"name": "Celsius Temperature Scale (Anders Celsius)", "year": "1742", "note": "Uppsala astronomer Anders Celsius proposed the 100-degree temperature scale between freezing (0 °C) and boiling water (100 °C)!", "wiki": "Thermometer"},
    ],
    "World's First Minted Coins (Lydia) & Early Agriculture": [
        {"name": "World's First Minted Coins (Lydia)", "year": "c. 600 BCE", "note": "Ancient Kingdom of Lydia in western Anatolia struck the earliest standardized gold-and-silver coins stamped with royal emblems!", "wiki": "Lydian stater"},
        {"name": "Early Anatolian Farming & Çatalhöyük Settlement", "year": "c. 7500 BCE", "note": "Farmers in Anatolia domesticated early einkorn wheat and built Çatalhöyük—one of humanity's very first large farming towns!", "wiki": "Çatalhöyük"},
    ],
    "Turkish Coffee, Yogurt & Tulips": [
        {"name": "Turkish Coffee Brewing (Cezve)", "year": "1500s", "note": "Ottoman coffeehouses perfected finely ground, unfiltered coffee simmered slowly in copper cezve pots—recognized by UNESCO!", "wiki": "Turkish coffee"},
        {"name": "Traditional Cultured Yogurt", "year": "Ancient Anatolia & Central Asia", "note": "Turkic pastoralists pioneered fermenting milk into tangy, nutritious yoğurt—the exact Turkish word adopted worldwide!", "wiki": "Yogurt"},
        {"name": "Ottoman Tulip Cultivation", "year": "1500s", "note": "Ottoman royal gardeners in Istanbul bred hundreds of vibrant tulip varieties centuries before tulips reached the Netherlands!", "wiki": "Tulip"},
    ],
    "Super-Tall Engineering (Burj Khalifa & Masdar City)": [
        {"name": "Burj Khalifa Supertall Engineering", "year": "2010", "note": "Dubai's 828-meter Burj Khalifa pioneered buttressed-core wind engineering to become the tallest human-made structure on Earth!", "wiki": "Skyscraper"},
        {"name": "Masdar City Solar Eco-Urbanism", "year": "2008", "note": "Abu Dhabi engineered shaded wind-tower streets and solar-powered neighborhoods designed to stay cool in the Arabian desert!", "wiki": "Masdar City"},
    ],
    "Cloud Seeding & Solar Desert Parks": [
        {"name": "Desert Cloud-Seeding Rain Enhancement", "year": "1990s–Present", "note": "UAE atmospheric scientists deploy specialized aircraft to seed desert clouds with natural salt crystals, boosting scarce rainfall!", "wiki": "Cumulus cloud"},
        {"name": "Mohammed bin Rashid Al Maktoum Solar Park", "year": "2013–Present", "note": "One of the world's largest single-site desert solar complexes, generating clean electricity for hundreds of thousands of homes!", "wiki": "Mohammed bin Rashid Al Maktoum Solar Park"},
    ],
    "Andean Quinoa & Tiwanaku Raised-Field Farming": [
        {"name": "Domestication of Andean Quinoa", "year": "c. 3000 BCE", "note": "High-altitude farmers around Lake Titicaca domesticated protein-rich quinoa, thriving where few other grains can survive!", "wiki": "Quinoa"},
        {"name": "Tiwanaku Sukakollu Raised-Field Farming", "year": "c. 200–1000 CE", "note": "Ancient Bolivian engineers built water-canal raised beds around Lake Titicaca that stored daytime heat to protect crops from overnight frost!", "wiki": "Tiwanaku"},
    ],
    "Algebra's Name & Early Postal Roads": [
        {"name": "Royal Road Rapid Postal Relay (Chapar Khaneh)", "year": "c. 500 BCE", "note": "Ancient Persia built a 2,700-km paved highway with horse-relay courier stations that delivered messages across the empire in days!", "wiki": "Caravanserai"},
        {"name": "Classical Persian Mathematics & Astronomy", "year": "800s–1100s CE", "note": "Scholars like Omar Khayyam and al-Tusi created ultra-accurate solar calendars, geometric algebra, and planetary models!", "wiki": "Astrolabe"},
    ],
    "Solid-Ink Fountain Pen & Mechanical Pencil": [
        {"name": "Mechanical Pencil (Slavoljub Penkala)", "year": "1906", "note": "Zagreb inventor Eduard Slavoljub Penkala patented the world's first automatic-advance mechanical pencil!", "wiki": "Pencil"},
        {"name": "Solid-Ink Fountain Pen (Slavoljub Penkala)", "year": "1907", "note": "Penkala also invented the first solid-ink fountain pen in Zagreb—building one of Europe's largest pen factories!", "wiki": "Fountain pen"},
    ],
    "Hellim (Halloumi) & Carob Syrup Heritage": [
        {"name": "Traditional Hellim (Halloumi) Cheese Craft", "year": "Medieval–Present", "note": "Cypriot cheesemakers perfected folding boiled sheep-and-goat curds with mint leaves into firm cheese that grills golden without melting!", "wiki": "Halloumi"},
        {"name": "Cypriot Carob Syrup (Harnup Pekmezi)", "year": "Ancient–Present", "note": "Island orchards harvest sweet Mediterranean carob pods and slow-simmer them into dark, mineral-rich natural syrup!", "wiki": "Carob"},
    ],
    "Shared Ancient Korean Heritage (Hangul, Ondol & Celadon)": [
        {"name": "Ondol Underfloor Radiant Heating", "year": "Ancient Korea", "note": "Korean builders channeled warm hearth smoke through stone channels beneath room floors—inventing radiant floor heating millennia ago!", "wiki": "Ondol"},
        {"name": "Goryeo Celadon Glazed Ceramics", "year": "900s–1300s", "note": "Master potters perfected jade-green inlaid celadon stoneware prized across East Asia!", "wiki": "Celadon"},
        {"name": "Korean Hangul Script Heritage", "year": "1443", "note": "A scientific phonetic alphabet designed so every consonant mirrors the shape of the mouth and tongue when speaking!", "wiki": "Hunminjeongeum"},
    ],
    "Bánh Mì & Phở Culinary Fusion": [
        {"name": "Phở Aromatic Noodle Soup Craft", "year": "Early 1900s", "note": "Northern Vietnamese cooks combined star anise, charred ginger, rice noodles, and slow-simmered broth into an iconic global dish!", "wiki": "Pho"},
        {"name": "Bánh Mì Crispy Baguette Fusion", "year": "1950s", "note": "Saigon bakers crafted ultra-airy crisp baguettes layered with pickled daikon, cilantro, chilies, and savory fillings!", "wiki": "Bánh mì"},
    ],
    "Polar Area Statistical Chart & Modern Nursing (Florence Nightingale)": [
        {"name": "Polar Area Statistical Chart (Florence Nightingale)", "year": "1858", "note": "Using field data from the Crimean War, Florence Nightingale invented the radial 'rose diagram' to prove clean sanitation saves lives!", "wiki": "Florence Nightingale"},
        {"name": "Modern Evidence-Based Nursing", "year": "1854–1860", "note": "Nightingale's Crimean War hygiene reforms transformed hospitals worldwide and launched modern professional nursing schools!", "wiki": "Nursing"},
    ],
    "Postal Zip Code Pioneer & X-Ray Tube Research": [
        {"name": "World's First Postal Code System (Kharkiv)", "year": "1932", "note": "Kharkiv introduced the world's first alphanumeric postal zone codes ('Index') to speed up sorting letters across cities!", "wiki": "Postal code"},
        {"name": "X-Ray Tube Pioneering Research (Ivan Puluj)", "year": "1880s–1896", "note": "Ukrainian physicist Ivan Puluj built gas-discharge lamps and produced some of the earliest sharp medical X-ray photographs!", "wiki": "X-ray"},
    ],
    "First Human Heart Transplant & CT Scan Math": [
        {"name": "First Human Heart Transplant (Christiaan Barnard)", "year": "1967", "note": "Cape Town surgeon Dr. Christiaan Barnard and his Groote Schuur Hospital team performed the world's first successful human-to-human heart transplant!", "wiki": "Heart transplantation"},
        {"name": "CT Medical Scanner Math (Allan Cormack)", "year": "1963", "note": "Johannesburg-born physicist Allan Cormack developed the mathematics behind 3D CT medical imaging—winning the 1979 Nobel Prize!", "wiki": "CT scan"},
    ],
    "Kreepy Krauly Pool Cleaner & Pratley Putty": [
        {"name": "Kreepy Krauly Automatic Pool Cleaner", "year": "1974", "note": "South African hydraulics engineer Ferdinand Chauvier invented the self-propelled suction cleaner that scrubs swimming pools automatically!", "wiki": "Swimming pool"},
        {"name": "Pratley Putty (Used on Apollo 11!)", "year": "1969", "note": "Krugersdorp inventor George Pratley created a moldable epoxy adhesive so tough NASA used it on the Apollo 11 Eagle lunar lander!", "wiki": "Apollo Lunar Module"},
    ],
}
