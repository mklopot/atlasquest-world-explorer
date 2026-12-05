"""Combined curated middle-school educational knowledge base."""

from __future__ import annotations

from .automotive_industry import AUTOMOTIVE_INDUSTRY
from .biome_animal_catalog import (
    ANIMALS,
    BIOMES,
    COUNTRY_BIOME_OVERRIDES,
    COUNTRY_WILDLIFE_NOTES,
    COUNTRY_WILDLIFE_OVERRIDES,
    SUBREGION_PROFILES,
)
from .childrens_tv import CHILDRENS_TV
from .countries_africa_mideast import CURATED_AFRICA_MIDEAST
from .countries_americas_europe import CURATED_AMERICAS_EUROPE
from .countries_asia_oceania import CURATED_ASIA_OCEANIA
from .countries_extra import CURATED_EXTRA, SPECIAL_MAP_ENTITIES
from .country_biomes import COUNTRY_BIOME_PHOTOS
from .country_exports import COUNTRY_EXPORTS, get_country_exports
from .country_foods_africa_asia_oceania import COUNTRY_FOODS_AFRICA_ASIA_OCEANIA
from .country_foods_europe_americas import COUNTRY_FOODS_EUROPE_AMERICAS
from .country_founding import COUNTRY_FOUNDING_EVENTS, build_founding_milestones
from .country_histories import COUNTRY_HISTORIES
from .country_inventions import COUNTRY_INVENTIONS
from .country_traditions_africa_asia_oceania import COUNTRY_TRADITIONS_AFRICA_ASIA_OCEANIA
from .country_traditions_europe_americas import COUNTRY_TRADITIONS_EUROPE_AMERICAS
from .invention_splits import INVENTION_SPLITS
from .currency_catalog import CURRENCY_COMMONS_FILES, CURRENCY_WIKI_PHOTOS, SPECIAL_ENTITY_CURRENCY
from .famous_people_americas_africa import (
    CURATED_PERSON_WIKI_OVERRIDES,
    FAMOUS_PEOPLE_AMERICAS_AFRICA,
    PERSON_COMMONS_FILES,
)
from .famous_people_eurasia import FAMOUS_PEOPLE_EURASIA_OCEANIA
from .historical_event_photos import HISTORICAL_EVENT_WIKI_RULES, resolve_historical_event_wiki
from .iconic_views import (
    CAPITAL_COMMONS_FILES,
    CAPITAL_PHOTO_WIKI_OVERRIDES,
    ICONIC_VIEW_COMMONS_FILES,
    ICONIC_VIEWS,
)
from .international_orgs import INTERNATIONAL_ORGS, ORG_LOGO_FILES, get_country_org_ids
from .leader_titles import resolve_leader_titles
from .languages_catalog import (
    CLDR_NAME_NORMALIZE,
    HERITAGE_SPOKEN_LANGUAGES,
    LANGUAGES_CATALOG,
    infer_language_family,
)
from .media_queries import (
    MEDIA_COMMONS_FILES,
    MEDIA_PHOTO_OVERRIDES,
    SPECIAL_ANTHEMS,
    resolve_media_wiki_title,
)
from .recognition_and_airports import (
    EXPLICIT_AIRPORTS,
    LIMITED_RECOGNITION,
    NO_AIRPORT_NOTES,
    PRIORITY_AIRPORTS_BY_ISO3,
)

CURATED_COUNTRIES: dict[str, dict] = {}
CURATED_COUNTRIES.update(CURATED_AMERICAS_EUROPE)
CURATED_COUNTRIES.update(CURATED_ASIA_OCEANIA)
CURATED_COUNTRIES.update(CURATED_AFRICA_MIDEAST)
CURATED_COUNTRIES.update(CURATED_EXTRA)

FAMOUS_PEOPLE_EXTRA: dict[str, list[dict]] = {}
FAMOUS_PEOPLE_EXTRA.update(FAMOUS_PEOPLE_EURASIA_OCEANIA)
FAMOUS_PEOPLE_EXTRA.update(FAMOUS_PEOPLE_AMERICAS_AFRICA)

COUNTRY_FOODS: dict[str, list[dict]] = {}
COUNTRY_FOODS.update(COUNTRY_FOODS_EUROPE_AMERICAS)
COUNTRY_FOODS.update(COUNTRY_FOODS_AFRICA_ASIA_OCEANIA)

COUNTRY_TRADITIONS: dict[str, list[dict]] = {}
COUNTRY_TRADITIONS.update(COUNTRY_TRADITIONS_EUROPE_AMERICAS)
COUNTRY_TRADITIONS.update(COUNTRY_TRADITIONS_AFRICA_ASIA_OCEANIA)

# Largest city overrides for countries outside the deep-curated set where
# the largest city is NOT the capital (super important for geography accuracy!).
NON_CAPITAL_LARGEST_CITIES: dict[str, str] = {
    "BLZ": "Belize City",
    "BEN": "Cotonou",
    "BDI": "Bujumbura",
    "CMR": "Douala",
    "CIV": "Abidjan",
    "GNQ": "Bata",
    "SWZ": "Manzini",
    "GMB": "Serekunda",
    "LIE": "Schaan",
    "MWI": "Lilongwe",
    "MLT": "St. Paul's Bay",
    "FSM": "Weno",
    "MMR": "Yangon",
    "PLW": "Koror",
    "SMR": "Serravalle",
    "ZAF": "Johannesburg",
    "LKA": "Colombo",
    "SDN": "Omdurman",
    "TTO": "Chaguanas",
    "USA": "New York City",
    "CAN": "Toronto",
    "AUS": "Sydney",
    "NZL": "Auckland",
    "BRA": "São Paulo",
    "IND": "Mumbai",
    "CHN": "Shanghai",
    "PAK": "Karachi",
    "NGA": "Lagos",
    "MAR": "Casablanca",
    "TZA": "Dar es Salaam",
    "TUR": "Istanbul",
    "ARE": "Dubai",
    "VNM": "Ho Chi Minh City",
    "CHE": "Zurich",
    "ECU": "Guayaquil",
    "BOL": "Santa Cruz de la Sierra",
    "KAZ": "Almaty",
    "PHL": "Quezon City",
    "PRI": "San Juan",
}

# Subregional educational fallbacks for countries not yet in the deep-curated catalog
# (combined dynamically with each country's own live Wikipedia extract, capital, elevation,
# languages, GDP, population, head of state, and airports so every country is specific!)
SUBREGION_CULTURE_FALLBACKS: dict[str, dict] = {
    "Caribbean": {
        "inventions": [
            {"name": "The Hammock (Taíno Hamaka)", "year": "Pre-1492", "note": "Indigenous Taíno weavers across the Caribbean invented woven cotton hammocks ('hamaka') to sleep cool above tropical bugs—soon adopted by sailors worldwide!"},
            {"name": "The Steelpan (Winston 'Spree' Simon & Ellie Mannette)", "year": "1930s–1940s", "note": "Caribbean pioneers hammered repurposed 55-gallon oil drums into tuned orchestral steelpans—the only acoustic instrument invented in the 20th century!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Plantains, Rice & Peas, and Fresh Seafood", "type": "Food", "note": "Island kitchens blend African, Indigenous Taíno/Carib, European, and Asian spices with sweet fried plantains and tropical fruit."},
            {"name": "Carnival & Island Music", "type": "Celebration", "note": "Vibrant feathered street parades, soca, reggae, and calypso music celebrate heritage and community pride."},
        ],
    },
    "Central America": {
        "inventions": [
            {"name": "Chocolate & Nixtamalized Corn Tortillas (Olmec & Maya)", "year": "c. 1500 BCE", "note": "Ancient Mesoamericans fermented cacao beans into chocolate and treated maize with mineral lime (nixtamalization) to unlock vital nutrients in tortillas!"},
            {"name": "Vulcanized Rubber Balls (Ancient Mesoamerica)", "year": "c. 1600 BCE", "note": "Indigenous chemists mixed rubber tree latex with morning-glory vine juice to craft bouncy rubber balls over 3,000 years before Charles Goodyear!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Corn Tortillas, Pupusas, Tamales & Plantains", "type": "Food", "note": "Warm handmade corn dough dishes paired with savory black beans, avocado, and tropical fruit drinks."},
            {"name": "Hand-Woven Textiles & Marimba Music", "type": "Craft & Music", "note": "Brightly patterned backstrap-loom cloth and joyful wooden marimba melodies."},
        ],
    },
    "South America": {
        "inventions": [
            {"name": "Freeze-Dried Potatoes (Chuño) & Quipu Knotted Records", "year": "c. 400–1500 CE", "note": "Andean farmers invented freeze-drying potatoes using mountain frost and sun, while Inca accountants recorded census numbers on knotted cotton quipu cords!"},
            {"name": "Quinine Bark Medicine (Quechua Healers)", "year": "1600s", "note": "Indigenous Andean healers discovered that cinchona tree bark ('quina-quina') cured malaria—saving millions of lives worldwide!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Empanadas, Arepas, Ceviche & Yerba Mate", "type": "Food", "note": "Rich regional specialties celebrating fresh corn, Andean grains, tropical fruits, and shared family meals."},
            {"name": "Folk Dances & Soccer Passion", "type": "Culture", "note": "Lively regional folk rhythms and neighborhood soccer games bring towns together every weekend."},
        ],
    },
    "Northern Europe": {
        "inventions": [
            {"name": "Clinker-Built Longships (Nordic Shipwrights)", "year": "c. 700–1000 CE", "note": "Northern European boatbuilders invented overlapping oak-plank hulls flexible enough to cross the stormy North Atlantic yet shallow enough to sail up rivers!"},
            {"name": "Celsius Temperature Scale (Anders Celsius) & Bluetooth", "year": "1742 / 1994", "note": "Swedish astronomer Anders Celsius created the 0°–100° thermometer scale, and Nordic engineers later invented Bluetooth—named after King Harald Bluetooth!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Rye Bread, Smoked Fish & Wild Berries", "type": "Food", "note": "Hearty whole-grain sourdough breads paired with lingonberries, bilberries, and fresh coastal seafood."},
            {"name": "Midsummer & Song Festivals", "type": "Celebration", "note": "Long sun-filled June evenings celebrated with bonfires, flower crowns, and giant outdoor choir festivals."},
        ],
    },
    "Western Europe": {
        "inventions": [
            {"name": "Movable-Type Printing Press (Johannes Gutenberg)", "year": "c. 1440", "note": "Johannes Gutenberg's metal-type press in Mainz sparked Europe's book revolution, making affordable books and schools possible across the continent!"},
            {"name": "The Metric System & Braille (Louis Braille)", "year": "1795 / 1824", "note": "Western European scientists standardized meters and kilograms, and 15-year-old Louis Braille invented raised-dot reading for blind readers!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Artisan Breads, Regional Cheeses & Pastries", "type": "Food", "note": "Local bakery traditions and farm-to-table regional recipes celebrated at weekly open-air town markets."},
            {"name": "Historic Castles & Cycling Culture", "type": "Heritage", "note": "Medieval castles, gothic cathedrals, and scenic bike paths connecting picturesque towns."},
        ],
    },
    "Southern Europe": {
        "inventions": [
            {"name": "Roman Concrete Arches & Aqueducts (Vitruvius)", "year": "c. 200 BCE–100 CE", "note": "Mediterranean engineers mixed volcanic ash with lime to invent self-healing underwater concrete and vaulted aqueducts still standing 2,000 years later!"},
            {"name": "The Magnetic Mariner's Compass Rose & Portolan Charts", "year": "1200s–1300s", "note": "Mediterranean cartographers drew precision wind-rose sea charts and boxed pivot-needle compasses that guided ocean voyages!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Mediterranean Diet (Olive Oil, Seafood & Fresh Vegetables)", "type": "Food", "note": "UNESCO-recognized healthy cooking featuring grilled fish, sun-ripened tomatoes, legumes, and fragrant herbs."},
            {"name": "Evening Plaza Strolls & Coastal Festivals", "type": "Culture", "note": "Families gather in sunlit stone squares for music, games, and summer seaside celebrations."},
        ],
    },
    "Eastern Europe": {
        "inventions": [
            {"name": "The Periodic Table (Dmitri Mendeleev) & Helicopter (Igor Sikorsky)", "year": "1869 / 1939", "note": "Eastern European pioneers organized all chemical elements into the Periodic Table and built the first practical single-rotor helicopter!"},
            {"name": "Kerosene Lamp (Ignacy Łukasiewicz) & Tetris (Alexey Pajitnov)", "year": "1853 / 1984", "note": "Pharmacist Ignacy Łukasiewicz invented the modern kerosene lamp in Lviv, and programmer Alexey Pajitnov coded Tetris—one of history's most beloved games!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Hearty Soups, Stuffed Dumplings & Honey Cakes", "type": "Food", "note": "Warming comfort foods built around rich harvests of wheat, beets, cabbage, berries, and orchard fruits."},
            {"name": "Folk Choirs & Traditional Dances", "type": "Music & Dance", "note": "Vibrant harmonies, violins, accordions, and colorful embroidered festival costumes."},
        ],
    },
    "Central Europe": {
        "inventions": [
            {"name": "Soft Contact Lenses (Otto Wichterle) & Rubik's Cube (Ernő Rubik)", "year": "1961 / 1974", "note": "Czech chemist Otto Wichterle spun the first soft hydrogel contact lenses on a toy erector set, and Hungarian professor Ernő Rubik invented the Rubik's Cube!"},
            {"name": "The Snow Globe (Erwin Perzy) & Ballpoint Pen (László Bíró)", "year": "1900 / 1938", "note": "Central European workshops gave the world swirling miniature snow globes and quick-drying ballpoint pens!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Goulash, Dumplings, Strudel & Pretzels", "type": "Food", "note": "Paprika-spiced stews, pillowy dumplings, and golden flaky fruit pastries."},
            {"name": "Hilltop Castles & Coffeehouse Culture", "type": "Heritage", "note": "Historic stone fortresses overlooking river valleys and welcoming neighborhood cafés."},
        ],
    },
    "Southeast Europe": {
        "inventions": [
            {"name": "Alternating Current Induction Motor (Nikola Tesla)", "year": "1887", "note": "Balkan-born inventor Nikola Tesla pioneered alternating-current motors and transformers that power modern electrical grids!"},
            {"name": "The Cyrillic Alphabet (Saints Cyril, Methodius & Clement of Ohrid)", "year": "863–893 CE", "note": "Scholars at Preslav and Ohrid created the Cyrillic writing system used today across Eastern and Southeastern Europe!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Burek, Ćevapi, Shopska Salad & Baklava", "type": "Food", "note": "Flaky spiral cheese pies, crisp cucumber-tomato salads topped with salty white cheese, and honeyed pastries."},
            {"name": "Circle Folk Dances (Kolo / Oro) & Brass Bands", "type": "Music & Dance", "note": "Energetic hand-in-hand dances celebrating weddings and summer village gatherings."},
        ],
    },
    "Northern Africa": {
        "inventions": [
            {"name": "Al-Qarawiyyin University (Fatima al-Fihri) & Qanat Aqueducts", "year": "859 CE", "note": "Fatima al-Fihri founded the world's oldest continuously operating university in Fez, while Saharan engineers dug gravity-fed underground foggara water channels!"},
            {"name": "The Muqaddimah of Ibn Khaldun", "year": "1377", "note": "North African historian Ibn Khaldun authored the founding treatise of sociology and economic history!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Couscous, Flatbreads, Dates & Mint Tea", "type": "Food", "note": "Aromatic spice blends like cumin, coriander, and saffron bring families together around large shared platters."},
            {"name": "Medina Architecture & Oud Music", "type": "Culture", "note": "Shaded courtyard homes, intricate calligraphy, and melodic lute and drum rhythms."},
        ],
    },
    "Western Africa": {
        "inventions": [
            {"name": "The 21-String Kora Harp & Talking Drum (Dundun)", "year": "1500s–Present", "note": "West African jeli (griot) luthiers crafted the 21-string calabash kora harp and pitch-bending talking drums that mimic spoken language across miles!"},
            {"name": "Kente Strip-Loom Weaving & Lost-Wax Benin Bronzes", "year": "1300s–1600s", "note": "Akan weavers invented multi-shuttle silk strip looms and Edo metalworkers perfected intricate lost-wax brass casting!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Jollof Rice, Peanut Stew (Maafe) & Fried Plantains", "type": "Food", "note": "Bold, colorful West African cooking uniting smoky tomato rice, sweet plantains, and savory stews."},
            {"name": "Kora, Djembe Drumming & Afrobeats", "type": "Music", "note": "Infectious rhythms and 21-string kora harps that shaped modern jazz, blues, and global pop!"},
        ],
    },
    "Middle Africa": {
        "inventions": [
            {"name": "The Ishango Counting Bone", "year": "c. 20,000 BCE", "note": "Discovered along Lake Edward in Central Africa, this notched baboon fibula bone displays prime-number groupings—one of humanity's oldest mathematical tools!"},
            {"name": "Cardiopad Medical Tablet (Arthur Zang)", "year": "2011", "note": "Cameroonian engineer Arthur Zang invented Africa's first touch-screen medical tablet to wirelessly send rural heart ECG readings to city doctors!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Plantains, Cassava, Peanut Sauces & Grilled River Fish", "type": "Food", "note": "Fresh tropical ingredients cooked over glowing embers with aromatic forest herbs and spices."},
            {"name": "Carved Masks & Rainforest Conservation", "type": "Art & Heritage", "note": "Expressive traditional woodcarving and community stewardship of the Congo Basin rainforest."},
        ],
    },
    "Eastern Africa": {
        "inventions": [
            {"name": "M-Pesa Mobile Phone Banking (Kenya & East Africa)", "year": "2007", "note": "East African engineers pioneered sending money safely via simple SMS text messages—leapfrogging traditional bank branches worldwide!"},
            {"name": "Lateen-Sail Swahili Dhows & Zipline Medical Drones", "year": "Ancient / 2016", "note": "Swahili shipwrights sailed triangular-sail dhows on Indian Ocean monsoons, and Rwanda launched the world's first nationwide medical delivery drone network!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Ugali, Chapati, Samosas & Spiced Chai", "type": "Food", "note": "Warm cardamom tea, flaky pan-fried chapati bread, and savory bean and coconut curries."},
            {"name": "Beadwork, Baskets & Distance Running", "type": "Culture", "note": "Colorful woven sisal baskets, patterned textiles, and legendary highland endurance athletes."},
        ],
    },
    "Southern Africa": {
        "inventions": [
            {"name": "CT Medical Scanner (Allan Cormack) & First Heart Transplant (Christiaan Barnard)", "year": "1963 / 1967", "note": "Southern African doctors invented the math behind 3D hospital CT scans and performed humanity's first successful heart transplant!"},
            {"name": "Great Zimbabwe Mortarless Stone Walls & Eastgate Biomimicry Cooling", "year": "1200s / 1996", "note": "Shona masons stacked 11-meter curved granite walls with zero mortar, and architect Mick Pearce copied termite mounds to air-condition buildings naturally!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Sadza / Pap, Grilled Meats & Stewed Greens", "type": "Food", "note": "Comforting maize-meal staples served alongside smoky outdoor barbecues and hearty tomato relishes."},
            {"name": "Mbira (Thumb Piano) & Choral Harmonies", "type": "Music", "note": "Shimmering hand-held metal-key thumb pianos and rich multi-part choir singing."},
        ],
    },
    "Western Asia": {
        "inventions": [
            {"name": "Cuneiform Script, The Wheel & The Phoenician Alphabet", "year": "c. 3200–1050 BCE", "note": "Sumerian scribes in Mesopotamia invented writing and wheeled carts, and Phoenician traders along the Levant created the 22-letter phonetic alphabet!"},
            {"name": "Pinhole Camera Optics (Ibn al-Haytham) & Crankshaft (Al-Jazari)", "year": "1021 / 1206 CE", "note": "Ibn al-Haytham pioneered experimental optics in Basra, and inventor Al-Jazari built programmable water clocks and the mechanical crankshaft!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Hummus, Falafel, Flatbreads, Dates & Spiced Rice", "type": "Food", "note": "Warm pita breads dipped in creamy chickpea hummus, fragrant saffron rice, and sweet pistachio pastries."},
            {"name": "Calligraphy, Oud Music & Hospitality", "type": "Culture", "note": "Flowing artistic script, geometric mosaics, and welcoming guests with cardamom coffee or sweet tea."},
        ],
    },
    "Central Asia": {
        "inventions": [
            {"name": "Algebra & Algorithms (Muhammad ibn Musa al-Khwarizmi)", "year": "c. 820 CE", "note": "Khwarazm-born mathematician al-Khwarizmi wrote the founding book of algebra—and the modern computer word 'algorithm' comes straight from his name!"},
            {"name": "The Canon of Medicine (Ibn Sina) & Portable Felt Yurt", "year": "1025 CE", "note": "Bukhara-born physician Ibn Sina (Avicenna) wrote the medical encyclopedia used across Europe and Asia for 600 years, alongside steppe nomads' storm-proof collapsible yurts!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Plov (Pilaf), Samsa, Non Bread & Sweet Melons", "type": "Food", "note": "Golden carrot-and-spice rice cooked in huge cast-iron cauldrons, stamped tandoor round breads, and ultra-sweet summer melons!"},
            {"name": "Nowruz Spring Festival & Horseback Games", "type": "Culture", "note": "Joyful spring equinox feasts, traditional wrestling, and equestrian skills across wide green steppes."},
        ],
    },
    "Southern Asia": {
        "inventions": [
            {"name": "Zero & Decimal Place Value (Aryabhata & Brahmagupta)", "year": "c. 500–628 CE", "note": "South Asian mathematicians formalized zero (0) and the 0–9 decimal digits used in every math class and computer on Earth!"},
            {"name": "Chess (Chaturanga) & Wootz Crucible Steel", "year": "c. 600 CE", "note": "Ancient South Asian strategists invented chaturanga (ancestor of modern chess) and forged legendary high-carbon crucible steel!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Rice, Lentil Dal, Flatbreads & Fragrant Spices", "type": "Food", "note": "Turmeric, cinnamon, cardamom, cumin, and fresh chilies create thousands of flavorful regional dishes."},
            {"name": "Cricket, Kite Festivals & Classical Dance", "type": "Culture", "note": "Passionate neighborhood cricket games, bright kites filling spring skies, and expressive storytelling dances."},
        ],
    },
    "Eastern Asia": {
        "inventions": [
            {"name": "Papermaking (Cai Lun) & Magnetic Compass", "year": "105 CE", "note": "Han Dynasty official Cai Lun standardized plant-fiber papermaking, and East Asian navigators developed the south-pointing magnetic compass!"},
            {"name": "Shinkansen Bullet Train (Hideo Shima) & QR Codes (Masahiro Hara)", "year": "1964 / 1994", "note": "Engineer Hideo Shima led the world's first high-speed bullet train, and Masahiro Hara invented scannable QR codes inspired by the board game Go!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Noodles, Dumplings, Steamed Rice & Tea", "type": "Food", "note": "Chopstick-friendly dishes balancing fresh vegetables, savory broths, ginger, and soy."},
            {"name": "Lunar New Year & Lantern Festivals", "type": "Celebration", "note": "Glowing paper lanterns, dragon dances, and joyful family reunions."},
        ],
    },
    "South-Eastern Asia": {
        "inventions": [
            {"name": "USB Flash Drive (Henn Tan & Pua Khein-Seng)", "year": "1999–2000", "note": "Engineers in Singapore and Malaysia pioneered the single-chip USB flash drive, replacing bulky floppy disks worldwide!"},
            {"name": "Subak Cooperative Rice Terraces & Bamboo Incubator (Fe del Mundo)", "year": "800s / 1941", "note": "Balinese farmers built UNESCO temple-guided rice terrace canals, and Filipina doctor Fe del Mundo invented an electricity-free bamboo incubator for newborns!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Fragrant Rice, Coconut Curries, Noodle Soups & Tropical Fruit", "type": "Food", "note": "Lemongrass, lime, coconut milk, mangoes, and rambutan create vibrant sweet-savory-zesty flavors."},
            {"name": "Night Markets & Water Festivals", "type": "Culture", "note": "Lively lantern-lit evening food stalls, boat races, and spring New Year celebrations."},
        ],
    },
    "Melanesia": {
        "inventions": [
            {"name": "Kuk Swamp Drainage Canals & Outrigger Sailing Canoes", "year": "c. 7000 BCE", "note": "Highland farmers in Melanesia dug agricultural drainage ditches to domesticate bananas and taro 9,000 years ago, and Lapita boatbuilders engineered swift outrigger canoes!"},
            {"name": "Kundu Hourglass Drums & Tapa Barkcloth", "year": "Traditional", "note": "Island carvers shaped acoustic lizard-skin kundu drums and beat mulberry bark into waterproof geometric cloth."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Taro, Coconut Cream & Earth-Oven Feasts", "type": "Food", "note": "Freshly caught reef fish and root vegetables wrapped in banana leaves and slow-roasted over hot volcanic rocks."},
            {"name": "Island Singing, Drums & Rugby", "type": "Culture", "note": "Rich choral harmonies, bamboo slit-drums, and community sports bring villages together."},
        ],
    },
    "Micronesia": {
        "inventions": [
            {"name": "Marshallese Rebbelib Stick-Chart Wave Maps", "year": "Ancient Pacific", "note": "Micronesian master navigators like Mau Piailug mapped invisible ocean swell reflections between islands using woven coconut-frond stick charts—with zero compasses!"},
            {"name": "Nan Madol Basalt Canal City", "year": "c. 1200 CE", "note": "Pohnpeian engineers stacked giant natural hexagonal basalt stone columns onto 92 artificial coral-reef islets linked by ocean canals!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Breadfruit, Taro, Coconut & Fresh Ocean Tuna", "type": "Food", "note": "Roasted breadfruit, sweet tropical coconut treats, and sashimi-fresh fish caught from turquoise lagoons."},
            {"name": "Outrigger Canoe Racing & Storytelling Dances", "type": "Culture", "note": "Celebrating deep respect for the Pacific Ocean that connects every island community."},
        ],
    },
    "Polynesia": {
        "inventions": [
            {"name": "Polynesian Double-Hulled Voyaging Canoes & Star Compass", "year": "c. 1000 BCE–Present", "note": "Master wayfinders like Tupaia and Nainoa Thompson crossed thousands of miles of open Pacific Ocean guided purely by rising star horizons, swells, and seabirds!"},
            {"name": "Surfing (Heʻe Nalu) & Wooden Paipo/Alaia Boards", "year": "Ancient Polynesia", "note": "Polynesian ocean-riders invented standing wave surfing on hand-shaped koa and breadfruit-wood boards centuries before it became a global Olympic sport!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Poisson Cru / Oka, Taro & Umu Earth-Oven Feasts", "type": "Food", "note": "Fresh fish marinated in lime and creamy pressed coconut milk alongside warm roasted taro and sweet bananas."},
            {"name": "Ukulele, Hula/Siva Dance & Flower Leis", "type": "Culture", "note": "Graceful storytelling hand dances, welcoming fragrant flower garlands, and soaring vocal harmonies!"},
        ],
    },
    "Antarctic": {
        "inventions": [],
        "culturalItemsAndFoods": [
            {"name": "Polar Research & Wildlife Conservation", "type": "Science", "note": "Protected Southern Ocean wildlife sanctuaries and seasonal field-research expeditions studying glaciers, penguins, and global climate."},
        ],
    },
}
