"""Combined curated middle-school educational knowledge base."""

from __future__ import annotations

from .biome_animal_catalog import ANIMALS, BIOMES, SUBREGION_PROFILES
from .countries_africa_mideast import CURATED_AFRICA_MIDEAST
from .countries_americas_europe import CURATED_AMERICAS_EUROPE
from .countries_asia_oceania import CURATED_ASIA_OCEANIA
from .countries_extra import CURATED_EXTRA, SPECIAL_MAP_ENTITIES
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
            {"name": "Caribbean Maritime & Reef Navigation", "year": "Traditional", "note": "Island boatbuilders and fishers developed deep ecological knowledge of trade winds, ocean currents, and coral lagoons."},
            {"name": "Steelpan & Calypso Musical Traditions", "year": "1900s", "note": "Caribbean musicians transformed repurposed steel drums and percussion into joyous orchestral instruments loved worldwide."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Plantains, Rice & Peas, and Fresh Seafood", "type": "Food", "note": "Island kitchens blend African, Indigenous Taíno/Carib, European, and Asian spices with sweet fried plantains and tropical fruit."},
            {"name": "Carnival & Island Music", "type": "Celebration", "note": "Vibrant feathered street parades, soca, reggae, and calypso music celebrate heritage and community pride."},
        ],
    },
    "Central America": {
        "inventions": [
            {"name": "Mesoamerican Cacao & Maize Cultivation", "year": "Ancient", "note": "Indigenous farmers across Central America perfected growing corn, beans, squash, and cacao together sustainably."},
            {"name": "Shade-Grown Mountain Coffee & Eco-Corridors", "year": "Modern", "note": "Farmers preserve bird-friendly rainforest canopies right over highland coffee groves."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Corn Tortillas, Pupusas, Tamales & Plantains", "type": "Food", "note": "Warm handmade corn dough dishes paired with savory black beans, avocado, and tropical fruit drinks."},
            {"name": "Hand-Woven Textiles & Marimba Music", "type": "Craft & Music", "note": "Brightly patterned backstrap-loom cloth and joyful wooden marimba melodies."},
        ],
    },
    "South America": {
        "inventions": [
            {"name": "Andean & Amazonian Botanical Knowledge", "year": "Ancient–Present", "note": "Indigenous cultures domesticated potatoes, cassava, peanuts, pineapples, and medicinal rainforest plants used worldwide today."},
            {"name": "Terrace Farming & Canoe Engineering", "year": "Traditional", "note": "Engineered steep mountain step-fields and sleek dugout canoes to travel vast river systems."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Empanadas, Arepas, Ceviche & Yerba Mate", "type": "Food", "note": "Rich regional specialties celebrating fresh corn, Andean grains, tropical fruits, and shared family meals."},
            {"name": "Folk Dances & Soccer Passion", "type": "Culture", "note": "Lively regional folk rhythms and neighborhood soccer games bring towns together every weekend."},
        ],
    },
    "Northern Europe": {
        "inventions": [
            {"name": "Nordic & Baltic Clean Energy & Digital Governance", "year": "Modern", "note": "Pioneered green hydropower, wind energy, coastal navigation, and modern e-government services."},
            {"name": "Traditional Wooden Shipbuilding", "year": "Medieval–Modern", "note": "Seafaring craftspeople designed sturdy clinker-built boats suited for chilly northern seas."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Rye Bread, Smoked Fish & Wild Berries", "type": "Food", "note": "Hearty whole-grain sourdough breads paired with lingonberries, bilberries, and fresh coastal seafood."},
            {"name": "Midsummer & Song Festivals", "type": "Celebration", "note": "Long sun-filled June evenings celebrated with bonfires, flower crowns, and giant outdoor choir festivals."},
        ],
    },
    "Western Europe": {
        "inventions": [
            {"name": "Precision Engineering & Rail Networks", "year": "1800s–Present", "note": "Centuries of scientific academies, printing, and interconnected high-speed railways."},
            {"name": "Artisan Cheese, Pastry & Architecture", "year": "Medieval–Modern", "note": "Preserved historic town squares alongside modern green urban design."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Artisan Breads, Regional Cheeses & Pastries", "type": "Food", "note": "Local bakery traditions and farm-to-table regional recipes celebrated at weekly open-air town markets."},
            {"name": "Historic Castles & Cycling Culture", "type": "Heritage", "note": "Medieval castles, gothic cathedrals, and scenic bike paths connecting picturesque towns."},
        ],
    },
    "Southern Europe": {
        "inventions": [
            {"name": "Mediterranean Shipbuilding & Stone Architecture", "year": "Ancient–Modern", "note": "Millennia of maritime navigation, vaulted stone plazas, and sun-smart cooling architecture."},
            {"name": "Olive Oil Pressing & Terrace Orchards", "year": "Ancient", "note": "Hillside stone terraces conserved soil and rainfall for olive groves and vineyards across generations."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Mediterranean Diet (Olive Oil, Seafood & Fresh Vegetables)", "type": "Food", "note": "UNESCO-recognized healthy cooking featuring grilled fish, sun-ripened tomatoes, legumes, and fragrant herbs."},
            {"name": "Evening Plaza Strolls & Coastal Festivals", "type": "Culture", "note": "Families gather in sunlit stone squares for music, games, and summer seaside celebrations."},
        ],
    },
    "Eastern Europe": {
        "inventions": [
            {"name": "Mathematics, Physics & Software Innovation", "year": "1800s–Present", "note": "Strong STEM traditions have produced renowned mathematicians, space engineers, and modern tech startups."},
            {"name": "Folk Embroidery & Wooden Architecture", "year": "Traditional", "note": "Detailed hand-carved timber halls and geometric textiles passed down through generations."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Hearty Soups, Stuffed Dumplings & Honey Cakes", "type": "Food", "note": "Warming comfort foods built around rich harvests of wheat, beets, cabbage, berries, and orchard fruits."},
            {"name": "Folk Choirs & Traditional Dances", "type": "Music & Dance", "note": "Vibrant harmonies, violins, accordions, and colorful embroidered festival costumes."},
        ],
    },
    "Central Europe": {
        "inventions": [
            {"name": "Classical Music, Optics & Engineering", "year": "1700s–Present", "note": "Historic universities and workshops pioneered musical instruments, precision glasswork, and clean railways."},
            {"name": "Thermal Spa Architecture", "year": "Roman–Modern", "note": "Natural mineral hot springs transformed into stunning public bathhouses and wellness centers."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Goulash, Dumplings, Strudel & Pretzels", "type": "Food", "note": "Paprika-spiced stews, pillowy dumplings, and golden flaky fruit pastries."},
            {"name": "Hilltop Castles & Coffeehouse Culture", "type": "Heritage", "note": "Historic stone fortresses overlooking river valleys and welcoming neighborhood cafés."},
        ],
    },
    "Southeast Europe": {
        "inventions": [
            {"name": "Crossroads Stone Bridges & Acoustic Craft", "year": "Medieval–Modern", "note": "Graceful arched Ottoman and Roman stone bridges linking mountain valleys across the Balkans."},
            {"name": "Herbal Teas & Orchard Preserves", "year": "Traditional", "note": "Generations of preserving mountain plums, figs, honey, and wild mountain herbs."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Burek, Ćevapi, Shopska Salad & Baklava", "type": "Food", "note": "Flaky spiral cheese pies, crisp cucumber-tomato salads topped with salty white cheese, and honeyed pastries."},
            {"name": "Circle Folk Dances (Kolo / Oro) & Brass Bands", "type": "Music & Dance", "note": "Energetic hand-in-hand dances celebrating weddings and summer village gatherings."},
        ],
    },
    "Northern Africa": {
        "inventions": [
            {"name": "Desert Astronomy, Oasis Irrigation & Geometric Tilework", "year": "Ancient–Medieval", "note": "Clever underground water channels (foggaras/qanats) and star-guided caravan routes sustained thriving desert oases."},
            {"name": "Solar & Wind Clean Energy Projects", "year": "Modern", "note": "Turning abundant Sahara sunshine and coastal winds into renewable electricity."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Couscous, Flatbreads, Dates & Mint Tea", "type": "Food", "note": "Aromatic spice blends like cumin, coriander, and saffron bring families together around large shared platters."},
            {"name": "Medina Architecture & Oud Music", "type": "Culture", "note": "Shaded courtyard homes, intricate calligraphy, and melodic lute and drum rhythms."},
        ],
    },
    "Western Africa": {
        "inventions": [
            {"name": "Griots Oral History & Talking Drums", "year": "Ancient–Present", "note": "Master storytellers (griots) preserve centuries of history through kora harp songs and rhythmic drumming."},
            {"name": "Hand-Woven Indigo & Strip-Loom Textiles", "year": "Traditional", "note": "Rich natural indigo dyeing and woven narrow-strip fabrics admired worldwide."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Jollof Rice, Peanut Stew (Maafe) & Fried Plantains", "type": "Food", "note": "Bold, colorful West African cooking uniting smoky tomato rice, sweet plantains, and savory stews."},
            {"name": "Kora, Djembe Drumming & Afrobeats", "type": "Music", "note": "Infectious rhythms and 21-string kora harps that shaped modern jazz, blues, and global pop!"},
        ],
    },
    "Middle Africa": {
        "inventions": [
            {"name": "Rainforest Botanical Wisdom & Ironworking", "year": "Ancient–Present", "note": "Millennia of skilled iron smelting, woven raffia artistry, and deep knowledge of rainforest ecosystems."},
            {"name": "Acoustic Guitar & Percussion Fusion", "year": "1900s–Present", "note": "Central African rumba, makossa, and soukous rhythms swept across the entire continent!"},
        ],
        "culturalItemsAndFoods": [
            {"name": "Plantains, Cassava, Peanut Sauces & Grilled River Fish", "type": "Food", "note": "Fresh tropical ingredients cooked over glowing embers with aromatic forest herbs and spices."},
            {"name": "Carved Masks & Rainforest Conservation", "type": "Art & Heritage", "note": "Expressive traditional woodcarving and community stewardship of the Congo Basin rainforest."},
        ],
    },
    "Eastern Africa": {
        "inventions": [
            {"name": "Mobile Money & Solar Off-Grid Innovation", "year": "2000s–Present", "note": "East Africa leads the world in mobile banking, pay-as-you-go home solar kits, and youth tech hubs!"},
            {"name": "Swahili Dhow Sailing & Rift Valley Terracing", "year": "Ancient–Modern", "note": "Monsoon-powered wooden sailing vessels connected East Africa across the Indian Ocean for centuries."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Ugali, Chapati, Samosas & Spiced Chai", "type": "Food", "note": "Warm cardamom tea, flaky pan-fried chapati bread, and savory bean and coconut curries."},
            {"name": "Beadwork, Baskets & Distance Running", "type": "Culture", "note": "Colorful woven sisal baskets, patterned textiles, and legendary highland endurance athletes."},
        ],
    },
    "Southern Africa": {
        "inventions": [
            {"name": "Community Wildlife Conservancies", "year": "1980s–Present", "note": "Pioneered partnering with local villages to protect elephants, rhinos, and savannas while funding local schools."},
            {"name": "Ancient Stone-Wall Architecture & Rock Art", "year": "1000s–1400s", "note": "Dry-stone citadels built without mortar and thousands of expressive prehistoric rock paintings."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Sadza / Pap, Grilled Meats & Stewed Greens", "type": "Food", "note": "Comforting maize-meal staples served alongside smoky outdoor barbecues and hearty tomato relishes."},
            {"name": "Mbira (Thumb Piano) & Choral Harmonies", "type": "Music", "note": "Shimmering hand-held metal-key thumb pianos and rich multi-part choir singing."},
        ],
    },
    "Western Asia": {
        "inventions": [
            {"name": "Ancient Writing, Wheel & Mathematical Heritage", "year": "c. 3200 BCE–Medieval", "note": "The Fertile Crescent and Golden Age scholars invented early writing, algebra, optics, and astronomy!"},
            {"name": "Desert Water Conservation & Desalination", "year": "Ancient–Modern", "note": "From underground aqueducts to modern solar desalination turning sea water into fresh drinking water."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Hummus, Falafel, Flatbreads, Dates & Spiced Rice", "type": "Food", "note": "Warm pita breads dipped in creamy chickpea hummus, fragrant saffron rice, and sweet pistachio pastries."},
            {"name": "Calligraphy, Oud Music & Hospitality", "type": "Culture", "note": "Flowing artistic script, geometric mosaics, and welcoming guests with cardamom coffee or sweet tea."},
        ],
    },
    "Central Asia": {
        "inventions": [
            {"name": "Silk Road Astronomy & Portable Yurt Engineering", "year": "Ancient–1400s", "note": "Great Silk Road cities like Samarkand and Bukhara built giant star observatories, libraries, and wind-proof felt yurts."},
            {"name": "Ikat Silk Dyeing & Ceramic Glazes", "year": "Traditional", "note": "Tie-dyed silk threads woven into dazzling rainbow waves and cobalt-blue dome tiles."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Plov (Pilaf), Samsa, Non Bread & Sweet Melons", "type": "Food", "note": "Golden carrot-and-spice rice cooked in huge cast-iron cauldrons, stamped tandoor round breads, and ultra-sweet summer melons!"},
            {"name": "Nowruz Spring Festival & Horseback Games", "type": "Culture", "note": "Joyful spring equinox feasts, traditional wrestling, and equestrian skills across wide green steppes."},
        ],
    },
    "Southern Asia": {
        "inventions": [
            {"name": "Zero, Astronomy & Fine Cotton Weaving", "year": "Ancient", "note": "South Asian mathematicians and weavers shaped modern arithmetic, chess, medicine, and ultra-fine muslin textiles."},
            {"name": "Monsoon Water Tanks & Stepwells", "year": "Ancient–Medieval", "note": "Architectural stone stepwells captured seasonal monsoon rains to keep communities cool and hydrated all year."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Rice, Lentil Dal, Flatbreads & Fragrant Spices", "type": "Food", "note": "Turmeric, cinnamon, cardamom, cumin, and fresh chilies create thousands of flavorful regional dishes."},
            {"name": "Cricket, Kite Festivals & Classical Dance", "type": "Culture", "note": "Passionate neighborhood cricket games, bright kites filling spring skies, and expressive storytelling dances."},
        ],
    },
    "Eastern Asia": {
        "inventions": [
            {"name": "Papermaking, Tea Culture & Precision Electronics", "year": "Ancient–Modern", "note": "Millennia of calligraphy, ceramics, silk, and today's leading high-speed rail and semiconductor breakthroughs."},
            {"name": "Terraced Mountain Farming", "year": "Ancient", "note": "Sculpted hillside rice paddies mirror the sky while conserving mountain rainwater."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Noodles, Dumplings, Steamed Rice & Tea", "type": "Food", "note": "Chopstick-friendly dishes balancing fresh vegetables, savory broths, ginger, and soy."},
            {"name": "Lunar New Year & Lantern Festivals", "type": "Celebration", "note": "Glowing paper lanterns, dragon dances, and joyful family reunions."},
        ],
    },
    "South-Eastern Asia": {
        "inventions": [
            {"name": "Wet-Rice Irrigation & Spice Maritime Routes", "year": "Ancient", "note": "Cooperative village irrigation canals and skilled outrigger sailing connected islands across the Indian and Pacific Oceans."},
            {"name": "Bamboo Architecture & Batik/Ikat Weaving", "year": "Traditional", "note": "Strong, flexible earthquake-smart bamboo construction and vibrant hand-dyed textiles."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Fragrant Rice, Coconut Curries, Noodle Soups & Tropical Fruit", "type": "Food", "note": "Lemongrass, lime, coconut milk, mangoes, and rambutan create vibrant sweet-savory-zesty flavors."},
            {"name": "Night Markets & Water Festivals", "type": "Culture", "note": "Lively lantern-lit evening food stalls, boat races, and spring New Year celebrations."},
        ],
    },
    "Melanesia": {
        "inventions": [
            {"name": "Outrigger Sailing Canoes & Ancient Island Farming", "year": "3000+ Years Ago", "note": "Master navigators engineered swift ocean canoes and sustainable hillside gardens of taro, yams, and bananas."},
            {"name": "Carved Storyboards & Barkcloth Art", "year": "Traditional", "note": "Intricate woodcarving and natural-dye textiles preserving island legends."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Taro, Coconut Cream & Earth-Oven Feasts", "type": "Food", "note": "Freshly caught reef fish and root vegetables wrapped in banana leaves and slow-roasted over hot volcanic rocks."},
            {"name": "Island Singing, Drums & Rugby", "type": "Culture", "note": "Rich choral harmonies, bamboo slit-drums, and community sports bring villages together."},
        ],
    },
    "Micronesia": {
        "inventions": [
            {"name": "Stick-Chart Wave Navigation (No Compass Needed!)", "year": "Ancient Pacific", "note": "Micronesian master navigators mapped subtle ocean swell reflections between islands using woven coconut-frond stick charts and star paths!"},
            {"name": "Atoll Rainwater Harvesting & Stone Architecture", "year": "Ancient", "note": "Built remarkable basalt stone canal cities like Nan Madol and sustainable coral-island fishing practices."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Breadfruit, Taro, Coconut & Fresh Ocean Tuna", "type": "Food", "note": "Roasted breadfruit, sweet tropical coconut treats, and sashimi-fresh fish caught from turquoise lagoons."},
            {"name": "Outrigger Canoe Racing & Storytelling Dances", "type": "Culture", "note": "Celebrating deep respect for the Pacific Ocean that connects every island community."},
        ],
    },
    "Polynesia": {
        "inventions": [
            {"name": "Polynesian Wayfinding (Star & Ocean Navigation)", "year": "c. 1000 BCE–Present", "note": "Master navigators crossed thousands of miles of open Pacific Ocean in double-hulled canoes guided purely by stars, wave patterns, and seabirds!"},
            {"name": "Tapa Barkcloth & Sustainable Lagoon Stewardship", "year": "Traditional", "note": "Hand-beaten mulberry barkcloth painted with bold geometric ocean and plant motifs."},
        ],
        "culturalItemsAndFoods": [
            {"name": "Poisson Cru / Oka, Taro & Umu Earth-Oven Feasts", "type": "Food", "note": "Fresh fish marinated in lime and creamy pressed coconut milk alongside warm roasted taro and sweet bananas."},
            {"name": "Ukulele, Hula/Siva Dance & Flower Leis", "type": "Culture", "note": "Graceful storytelling hand dances, welcoming fragrant flower garlands, and soaring vocal harmonies!"},
        ],
    },
}
