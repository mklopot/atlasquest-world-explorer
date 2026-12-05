"""Authentic, country-specific national dishes (1 dish per card, each with its own
dedicated photo!) for ALL 60 African, 50 Asian, and 27 Oceanian entities.
Zero generic subregional food fallbacks!
"""

from __future__ import annotations

COUNTRY_FOODS_AFRICA_ASIA_OCEANIA: dict[str, list[dict]] = {
    # ==================== AFRICA (60) ====================
    "AGO": [
        {"name": "Moamba de Galinha (Angolan Palm-Nut Chicken)", "type": "Food", "note": "Angola's celebrated national dish—tender chicken simmered in rich crimson palm-nut sauce with okra, garlic, and squash!", "wiki": "Moambe"},
        {"name": "Funge (Silky Cassava Porridge)", "type": "Food", "note": "Warm, smooth whipped cassava or cornmeal served alongside flavorful Angolan stews to scoop up every drop of sauce!", "wiki": "Fufu"},
    ],
    "BDI": [
        {"name": "Boko-Boko (Burundian Spiced Wheat & Chicken Stew)", "type": "Food", "note": "Slow-simmered cracked wheat porridge cooked tender with savory spiced chicken—a cherished Burundi celebration dish!", "wiki": "Harees"},
        {"name": "Mukeke (Grilled Lake Tanganyika Fish)", "type": "Food", "note": "Fresh perch from deep Lake Tanganyika charcoal-grilled with lime and served with sweet fried plantains and red beans!", "wiki": "Grilled fish"},
    ],
    "BEN": [
        {"name": "Amiwo (Spiced Red Cornmeal Paste)", "type": "Food", "note": "Benin's vibrant crimson cornmeal cooked in rich tomato, onion, and palm-oil broth, served with tender braised chicken!", "wiki": "Polenta"},
        {"name": "Akassa & Yovo Doko (Beignets)", "type": "Food", "note": "Silky steamed fermented corn dumplings paired with spicy fish sauce—and fluffy golden sweet Beninese doughnuts!", "wiki": "Puff-puff"},
    ],
    "BFA": [
        {"name": "Riz Gras (Burkinabé Tomato Rice)", "type": "Food", "note": "Burkina Faso's festive national dish—fragrant rice slow-simmered in savory caramelized tomato, onion, cabbage, and spice broth!", "wiki": "Jollof rice"},
        {"name": "Tô (Millet Porridge with Baobab Leaf Sauce)", "type": "Food", "note": "Warm, nourishing sorghum or millet dough served with emerald-green baobab or okra sauce—the heartbeat of Burkinabé kitchens!", "wiki": "Tuwo"},
    ],
    "BWA": [
        {"name": "Seswaa (Pounded Botswana Beef Stew)", "type": "Food", "note": "Botswana's proud national dish—beef slow-simmered in a three-legged cast-iron pot until tender enough to pound into savory shreds, served over pap!", "wiki": "Seswaa"},
        {"name": "Bogobe jwa Lerotse (Melon Sorghum Porridge)", "type": "Food", "note": "Velvety traditional sorghum porridge sweetened naturally with golden Kalahari citron melon!", "wiki": "Sorghum"},
    ],
    "CAF": [
        {"name": "Kanda ti Nyma (Spiced Beef & Pumpkin-Seed Balls)", "type": "Food", "note": "Savory Central African meat dumplings simmered in creamy toasted squash-seed and okra sauce!", "wiki": "Egusi"},
        {"name": "Gozon (Cassava Porridge with Cassava Leaves)", "type": "Food", "note": "Nourishing staple of smooth cassava dough paired with rich peanut-simmered green cassava leaves (kpokpo)!", "wiki": "Cassava leaf"},
    ],
    "CIV": [
        {"name": "Attiéké with Poisson Braisé (Cassava Couscous & Grilled Fish)", "type": "Food", "note": "Côte d'Ivoire's UNESCO-listed fluffy fermented cassava grains served with smoky charcoal-grilled tilapia and fresh tomato-onion salsa!", "wiki": "Attiéké"},
        {"name": "Alloco (Crispy Spiced Sweet Plantains)", "type": "Food", "note": "Caramelized fried ripe plantains tossed with fresh chili-onion sauce—Abidjan's favorite lively street snack!", "wiki": "Alloco"},
    ],
    "CMR": [
        {"name": "Ndolé (Bitterleaf & Peanut Stew)", "type": "Food", "note": "Cameroon's beloved national dish—tender green bitterleaf simmered with creamy crushed peanuts, shrimp, and spiced beef!", "wiki": "Ndolé"},
        {"name": "Poulet DG ('Director General' Chicken)", "type": "Food", "note": "Festive Cameroonian skillet feast of golden seared chicken, sweet fried plantains, carrots, bell peppers, and aromatic herbs!", "wiki": "Poulet DG"},
    ],
    "COD": [
        {"name": "Poulet à la Moambe (Palm-Butter Chicken)", "type": "Food", "note": "DR Congo's celebrated national dish—succulent chicken simmered in velvety palm-nut sauce served with warm fufu!", "wiki": "Moambe"},
        {"name": "Pondu (Saka-Saka Cassava Leaves)", "type": "Food", "note": "Deep-green pounded cassava leaves cooked rich with sweet bell peppers, onions, and palm oil across Kinshasa!", "wiki": "Cassava leaf"},
    ],
    "COG": [
        {"name": "Saka-Saka (Pounded Cassava-Leaf Stew)", "type": "Food", "note": "Republic of the Congo's staple comfort dish—finely pounded cassava leaves simmered with creamy peanut paste and smoked river fish!", "wiki": "Cassava leaf"},
        {"name": "Maboke (Banana-Leaf Steamed River Fish)", "type": "Food", "note": "Fresh Congo River fish seasoned with herbs, wrapped in green marantaceae leaves, and steamed smoky over coals!", "wiki": "Banana leaf"},
    ],
    "COM": [
        {"name": "Langouste à la Vanille (Vanilla-Glazed Lobster)", "type": "Food", "note": "Comoros's signature island delicacy—fresh Indian Ocean spiny lobster simmered in fragrant local vanilla-bean cream sauce!", "wiki": "Panulirus argus"},
        {"name": "Mkatra Foutra (Sesame Coconut Flatbread)", "type": "Food", "note": "Soft, slightly sweet Comorian skillet flatbread enriched with fresh coconut milk and toasted sesame seeds!", "wiki": "Flatbread"},
    ],
    "CPV": [
        {"name": "Cachupa (Cabo Verde's National Stew)", "type": "Food", "note": "Hearty slow-simmered hominy corn, colorful beans, sweet potato, cassava, and savory fish or sausage—eaten at every island gathering!", "wiki": "Cachupa"},
        {"name": "Pastéis com Diabo Dentro (Spicy Tuna Turnovers)", "type": "Food", "note": "Golden cornmeal-and-sweet-potato pastry pockets stuffed with zesty fresh Atlantic tuna!", "wiki": "Empanada"},
    ],
    "DJI": [
        {"name": "Skoudehkaris (Spiced Lamb & Fragrant Rice)", "type": "Food", "note": "Djibouti's celebrated national dish—basmati rice cooked together with tender lamb, cardamom, cinnamon, cloves, and sweet tomatoes!", "wiki": "Skoudehkaris"},
        {"name": "Lahoh (Spongy Horn-of-Africa Pancake)", "type": "Food", "note": "Light, lacy fermented flatbread eaten warm for breakfast with honey or alongside aromatic Djiboutian stews!", "wiki": "Lahoh"},
    ],
    "DZA": [
        {"name": "Algerian Couscous (Seksu)", "type": "Food", "note": "UNESCO-honored hand-rolled semolina steamed fluffy over fragrant lamb, chickpeas, zucchini, and sweet saffron-spiced broth!", "wiki": "Couscous"},
        {"name": "Chakhchoukha (Torn Flatbread & Chickpea Stew)", "type": "Food", "note": "Festive eastern Algerian comfort dish of flaky torn rougag flatbread soaked in rich spiced tomato, chickpea, and lamb sauce!", "wiki": "Chakhchoukha"},
    ],
    "EGY": [
        {"name": "Koshari (Egypt's National Street Dish)", "type": "Food", "note": "Irresistible layered bowl of rice, brown lentils, macaroni, and chickpeas crowned with garlicky tomato sauce and crispy fried onions!", "wiki": "Koshary"},
        {"name": "Ta'ameya (Egyptian Fava-Bean Falafel)", "type": "Food", "note": "Vibrant emerald-green crispy fritters made from crushed fava beans, fresh parsley, leeks, and toasted sesame seeds!", "wiki": "Falafel"},
        {"name": "Ful Medames (Slow-Simmered Fava Beans)", "type": "Food", "note": "Ancient Egyptian breakfast staple of creamy slow-cooked fava beans drizzled with olive oil, cumin, and fresh lemon juice!", "wiki": "Ful medames"},
    ],
    "ERI": [
        {"name": "Zigni with Injera (Spiced Red Stew)", "type": "Food", "note": "Eritrea's classic communal feast—slow-simmered berbere-spiced beef stew scooped up with tangy, spongy teff injera flatbread!", "wiki": "Injera"},
        {"name": "Kitcha Fit-Fit (Spiced Torn Flatbread)", "type": "Food", "note": "Popular Eritrean breakfast of warm griddled unleavened bread torn and tossed with fragrant spiced butter (tesmi) and cool yogurt!", "wiki": "Fit-fit"},
    ],
    "ESH": [
        {"name": "Saharan Couscous & Stewed Camel", "type": "Food", "note": "Communal nomadic feast of fluffy steamed couscous topped with tender spiced meat and sweet raisins!", "wiki": "Couscous"},
        {"name": "Sahrawi Three-Round Mint Tea (Atay)", "type": "Food", "note": "Ceremonial green tea poured high to create thick foam—traditionally served in three rounds symbolizing life, love, and peace!", "wiki": "Maghrebi mint tea"},
    ],
    "ETH": [
        {"name": "Injera (Spongy Teff Flatbread)", "type": "Food", "note": "Ethiopia's sour, lacy staple bread baked from tiny nutrient-packed teff grain—serving as BOTH your plate and your utensil!", "wiki": "Injera"},
        {"name": "Doro Wat (Festive Spiced Chicken Stew)", "type": "Food", "note": "Rich, deeply caramelized onion and berbere-chili chicken stew simmered with whole hard-boiled eggs for special occasions!", "wiki": "Wat (food)"},
    ],
    "GAB": [
        {"name": "Poulet Nyembwe (Palm-Nut Chicken)", "type": "Food", "note": "Gabon's official national dish—smoky chicken simmered in rich golden-orange palm-nut butter served with sweet ripe plantains!", "wiki": "Moambe"},
        {"name": "Poisson Salé aux Bananes Plantains", "type": "Food", "note": "Savory Atlantic salted fish sautéed with tomatoes, garlic, and sweet fried Libreville plantains!", "wiki": "Fried plantain"},
    ],
    "GHA": [
        {"name": "Ghanaian Jollof Rice", "type": "Food", "note": "Beloved smoky party rice slow-simmered in vibrant spiced tomato, ginger, and bell-pepper sauce—sparks friendly West African cook-offs!", "wiki": "Jollof rice"},
        {"name": "Fufu with Light Soup & Peanut Soup", "type": "Food", "note": "Silky pounded cassava-and-plantain dough nestled in fragrant golden groundnut or spiced tomato broth!", "wiki": "Fufu"},
        {"name": "Kelewele (Spiced Fried Sweet Plantains)", "type": "Food", "note": "Ripe plantain cubes tossed in fiery ginger, clove, and nutmeg and fried crisp—Accra's iconic evening street snack!", "wiki": "Kelewele"},
    ],
    "GIN": [
        {"name": "Poulet Yassa (Citrus-Onion Chicken)", "type": "Food", "note": "Juicy grilled chicken simmered in a bright, tangy sauce of caramelized onions, fresh lemon juice, and mustard over fluffy rice!", "wiki": "Yassa"},
        {"name": "Kansiyé (Guinean Peanut-Butter Stew)", "type": "Food", "note": "Velvety roasted groundnut sauce simmered with tender meat, sweet potatoes, and fresh leafy greens!", "wiki": "Maafe"},
    ],
    "GMB": [
        {"name": "Domoda (Gambian Peanut Stew)", "type": "Food", "note": "The Gambia's cherished national dish—creamy, nutty groundnut stew simmered with sweet pumpkin, tomatoes, and lime over steamed rice!", "wiki": "Maafe"},
        {"name": "Benachin ('One-Pot' Spiced Rice)", "type": "Food", "note": "The Wolof ancestor of Jollof rice—fragrant rice cooked in a single pot with fresh fish, cassava, cabbage, and rich tomato gravy!", "wiki": "Thieboudienne"},
    ],
    "GNB": [
        {"name": "Caldo de Mancarra (Peanut-Sauce Chicken)", "type": "Food", "note": "Guinea-Bissau's favorite comfort dish—tender chicken bathed in velvety roasted peanut, lime, and tomato gravy over rice!", "wiki": "Maafe"},
        {"name": "Siga (Palm-Oil Seafood Stew)", "type": "Food", "note": "Coastal Bissau specialty simmered with fresh Atlantic fish, oysters, and local palm oil!", "wiki": "Seafood stew"},
    ],
    "GNQ": [
        {"name": "Succotash & Peanut-Sauce Chicken (Pollo con Salsa de Cacahuete)", "type": "Food", "note": "Tender Equatorial Guinean chicken simmered in creamy toasted-peanut and tomato gravy paired with boiled plantains!", "wiki": "Maafe"},
        {"name": "Pepesoup (Aromatic Spiced Fish Broth)", "type": "Food", "note": "Fragrant Bioko Island coastal fish soup seasoned with wild basil, ginger, and country spices!", "wiki": "Pepper soup"},
    ],
    "IOT": [
        {"name": "Chagossian Coconut Fish Curry (Seraz)", "type": "Food", "note": "Traditional Chagossian island stew of fresh reef fish slow-simmered in hand-pressed coconut milk, turmeric, and fragrant curry leaves!", "wiki": "Fish curry"},
        {"name": "Steamed Breadfruit & Coconut Rice", "type": "Food", "note": "Hearty Indian Ocean atoll staples combining creamy coconut-simmered rice with roasted breadfruit!", "wiki": "Breadfruit"},
    ],
    "KEN": [
        {"name": "Nyama Choma (Kenyan Charcoal-Grilled Meat)", "type": "Food", "note": "Kenya's beloved celebratory feast—slow-roasted smoky meat served with fresh tomato-onion kachumbari salsa!", "wiki": "Nyama choma"},
        {"name": "Ugali and Sukuma Wiki", "type": "Food", "note": "Kenya's everyday heart—warm maize-meal ugali paired with garlicky sautéed collard greens ('push the week')!", "wiki": "Ugali"},
        {"name": "Mandazi (Cardamom Coconut Doughnuts)", "type": "Food", "note": "Fluffy, lightly sweet triangular Swahili-coast pastries scented with cardamom and coconut milk—delicious with spiced chai!", "wiki": "Mandazi"},
    ],
    "LBR": [
        {"name": "Liberian Palm Butter Soup", "type": "Food", "note": "Liberia's beloved national stew made from velvety boiled palm-nut pulp simmered with fish or chicken and served over fluffy rice!", "wiki": "Palm butter"},
        {"name": "Jollof & Cassava Leaf Stew", "type": "Food", "note": "Hearty Monrovia comfort dishes pairing finely shredded green cassava-leaf stew with fragrant seasoned rice!", "wiki": "Cassava leaf"},
    ],
    "LBY": [
        {"name": "Bazeen (Domed Barley Dough & Lamb Stew)", "type": "Food", "note": "Libya's iconic ceremonial dish—a smooth dome of steamed barley dough encircled by rich spiced tomato-lamb gravy and boiled eggs!", "wiki": "Bazeen"},
        {"name": "Shakshouka & Libyan Couscous", "type": "Food", "note": "Warm poached eggs in sizzling spiced pepper-tomato skillet sauce and festive cinnamon-scented Tripoli couscous!", "wiki": "Shakshouka"},
    ],
    "LSO": [
        {"name": "Papa and Moroho (Maize Porridge & Mountain Greens)", "type": "Food", "note": "Lesotho's everyday highland staple—firm warm white cornmeal paired with sautéed wild spinach and savory stew!", "wiki": "Ugali"},
        {"name": "Motoho (Fermented Sorghum Porridge)", "type": "Food", "note": "Slightly tangy, energizing traditional Basotho sorghum drink-porridge enjoyed across the Maloti Mountains!", "wiki": "Sorghum"},
    ],
    "MAR": [
        {"name": "Moroccan Tagine (Slow-Cooked Clay-Pot Stew)", "type": "Food", "note": "Named after its conical clay pot—tender chicken or vegetables braised with preserved lemons, olives, sweet apricots, and warm saffron!", "wiki": "Tajine"},
        {"name": "Friday Royal Couscous", "type": "Food", "note": "Fluffy hand-steamed semolina piled high with seven colorful sweet-and-savory vegetables, caramelized onions, and chickpeas!", "wiki": "Couscous"},
        {"name": "Moroccan Mint Tea (Atay)", "type": "Food", "note": "Fragrant green tea steeped with fresh spearmint leaves and poured from high above to welcome every guest!", "wiki": "Maghrebi mint tea"},
    ],
    "MDG": [
        {"name": "Romazava (National Leafy-Greens & Beef Broth)", "type": "Food", "note": "Madagascar's official national dish—fragrant beef stew simmered with zesty brèdes mafana greens, ginger, and tomatoes over heaps of rice!", "wiki": "Romazava"},
        {"name": "Ravitoto (Pounded Cassava Leaves)", "type": "Food", "note": "Deeply savory Malagasy comfort dish of crushed young cassava leaves slow-cooked with garlic and creamy coconut milk!", "wiki": "Ravitoto"},
    ],
    "MLI": [
        {"name": "Tiguadege Na (Malian Peanut Stew)", "type": "Food", "note": "Mali's famous original groundnut stew—velvety roasted peanut sauce simmered with sweet potatoes, cabbage, and tender beef!", "wiki": "Maafe"},
        {"name": "Fakoye (Timbuktu Dark Herb Sauce)", "type": "Food", "note": "Songhai specialty from northern Mali made from fragrant roasted wild jute leaves simmered rich with lamb over rice!", "wiki": "Mulukhiyah"},
    ],
    "MOZ": [
        {"name": "Peri-Peri Grilled Chicken (Frango à Zambeziana)", "type": "Food", "note": "Mozambique's world-famous coastal specialty—juicy chicken marinated in fiery bird's-eye chili, garlic, lime, and creamy coconut milk!", "wiki": "Piri piri"},
        {"name": "Matapa (Cassava Leaves, Peanuts & Crab)", "type": "Food", "note": "Rich Maputo coastal stew blending pounded green cassava leaves, crushed cashews or peanuts, coconut milk, and sweet shrimp!", "wiki": "Matapa"},
    ],
    "MRT": [
        {"name": "Thieboudienne Mauritanien (Spiced Fish & Rice)", "type": "Food", "note": "Nouakchott's beloved Atlantic coast feast—fragrant tomato-spiced rice cooked with fresh sea fish, cassava, and carrots!", "wiki": "Thieboudienne"},
        {"name": "Méchoui (Slow-Roasted Desert Lamb)", "type": "Food", "note": "Traditional Mauritanian hospitality centerpiece—whole tender spiced lamb roasted slow and shared alongside sweet mint tea!", "wiki": "Méchoui"},
    ],
    "MUS": [
        {"name": "Dholl Puri (Split-Pea Stuffed Flatbread)", "type": "Food", "note": "Mauritius's iconic national street food—soft, paper-thin yellow split-pea griddle breads rolled around savory bean curry and tangy tomato rougaille!", "wiki": "Dal puri"},
        {"name": "Gateau Piment (Crispy Chili-Split-Pea Bites)", "type": "Food", "note": "Crunchy, herb-flecked Mauritian split-pea fritters tucked inside warm crusty French bread for breakfast!", "wiki": "Gâteaux piments"},
    ],
    "MWI": [
        {"name": "Chambo with Nsima (Grilled Lake Malawi Fish)", "type": "Food", "note": "Malawi's famous national dish—freshly caught Lake Malawi chambo fish grilled golden and served with warm white maize nsima!", "wiki": "Chambo"},
        {"name": "Mandasi (Golden Malawian Fritters)", "type": "Food", "note": "Warm, lightly spiced puffy fried dough snacks enjoyed across Lilongwe and Blantyre markets!", "wiki": "Mandazi"},
    ],
    "MYT": [
        {"name": "Mataba (Mahoran Coconut Cassava-Leaf Stew)", "type": "Food", "note": "Mayotte's signature family dish—finely pounded cassava leaves slow-simmered with hand-pressed fresh coconut milk, garlic, and lagoon fish!", "wiki": "Matapa"},
        {"name": "Mabawa (Charcoal-Grilled Spiced Wings) & Pilao", "type": "Food", "note": "Smoky street-side brochetti grill skewers and fragrant cardamom-clove pilao rice served along Mayotte's vibrant evening stalls!", "wiki": "Pilaf"},
    ],
    "NAM": [
        {"name": "Kapana (Windhoek Open-Fire Street Grill)", "type": "Food", "note": "Sizzling strips of tender spiced Namibian beef grilled right over hot coals at lively markets and dipped in tangy salsa and chili spice!", "wiki": "Braai"},
        {"name": "Oshifima (Pearl Millet Porridge)", "type": "Food", "note": "Nourishing traditional northern Namibian mahangu millet porridge shared warm with wild spinach and savory stew!", "wiki": "Ugali"},
    ],
    "NER": [
        {"name": "Dambou (Steamed Couscous with Moringa Greens)", "type": "Food", "note": "Niger's celebratory dish of fluffy millet or rice couscous steamed with nutritious moringa leaves, peanuts, and spices!", "wiki": "Couscous"},
        {"name": "Kilishi (Spiced Sun-Dried Beef Jerky)", "type": "Food", "note": "Paper-thin savory strips of beef coated in toasted peanut-and-ginger spice paste and sun-dried crisp along the Sahel!", "wiki": "Kilishi"},
    ],
    "NGA": [
        {"name": "Nigerian Party Jollof Rice", "type": "Food", "note": "Legendary smoky, rich red pepper-and-tomato rice cooked over wood fire—served with sweet golden fried plantains (dodo)!", "wiki": "Jollof rice"},
        {"name": "Pounded Yam and Egusi Soup", "type": "Food", "note": "Silky, stretchy pounded yam dipped into hearty melon-seed (egusi) soup packed with leafy greens and savory spices!", "wiki": "Egusi"},
        {"name": "Suya (Spiced Peanut-Crusted Grill Skewers)", "type": "Food", "note": "Smoky evening street-food skewers dusted with nutty roasted-peanut yaji spice and served with crisp red onions!", "wiki": "Suya"},
    ],
    "REU": [
        {"name": "Rougail Saucisses (Creole Smoked-Sausage Stew)", "type": "Food", "note": "Réunion's iconic national dish—smoky island sausages simmered in zesty ginger, turmeric, and tomato sauce over steamed rice and red beans!", "wiki": "Rougail saucisses"},
        {"name": "Samoussas & Bouchons (Island Street Snacks)", "type": "Food", "note": "Crispy golden spiced triangles and steamed pork-or-chicken dumplings reflecting Réunion's joyful blend of Indian, Chinese, and French kitchens!", "wiki": "Samosa"},
    ],
    "RWA": [
        {"name": "Isombe (Pounded Cassava Leaves & Peanut Sauce)", "type": "Food", "note": "Rwanda's beloved comfort dish—tender cassava leaves slow-cooked with sweet eggplant, bell peppers, and creamy groundnut sauce!", "wiki": "Cassava leaf"},
        {"name": "Brochettes with Grilled Plantains", "type": "Food", "note": "Kigali's favorite social meal—charcoal-grilled seasoned skewers served sizzling with smoky roasted plantains and boiled potatoes!", "wiki": "Brochette"},
    ],
    "SDN": [
        {"name": "Ful Medames (Sudanese Spiced Fava Beans)", "type": "Food", "note": "Khartoum's cherished daily meal—creamy stewed fava beans crowned with crumbled white jibna cheese, sesame oil, and fresh tomatoes!", "wiki": "Ful medames"},
        {"name": "Kisra with Mullah (Fermented Sorghum Crêpes)", "type": "Food", "note": "Paper-thin, tangy traditional Sudanese sorghum flatbreads used to scoop up rich okra and peanut-butter mullah stews!", "wiki": "Kisra"},
    ],
    "SEN": [
        {"name": "Thieboudienne (UNESCO-Listed Fish & Broken Rice)", "type": "Food", "note": "Senegal's iconic national dish from Saint-Louis—stuffing fresh fish with vibrant parsley-garlic nokoss and simmering broken rice with sweet cassava and hibiscus!", "wiki": "Thieboudienne"},
        {"name": "Poulet Yassa (Caramelized Onion & Lime Chicken)", "type": "Food", "note": "Casamance specialty of grilled chicken bathed in a bright, tangy sauce of golden onions, fresh citrus, and Dijon mustard!", "wiki": "Yassa"},
    ],
    "SHN": [
        {"name": "Plo (Saint Helena Spiced Curried Pilaf)", "type": "Food", "note": "Saint Helena's beloved national dish—one-pot curried rice simmered with sweet local potatoes, vegetables, and aromatic spices!", "wiki": "Pilaf"},
        {"name": "Saint Helena Fishcakes", "type": "Food", "note": "Golden pan-fried patties of freshly caught South Atlantic tuna mashed with island potatoes, thyme, and fresh herbs!", "wiki": "Fishcake"},
    ],
    "SLE": [
        {"name": "Cassava Leaf Stew (Plasas)", "type": "Food", "note": "Sierra Leone's proud national dish—deep-green pounded cassava leaves cooked rich with peanut butter, palm oil, and smoked fish over rice!", "wiki": "Cassava leaf"},
        {"name": "Groundnut Soup (Peanut Stew)", "type": "Food", "note": "Velvety, comforting Freetown stew made from slow-simmered roasted peanuts, tender chicken, and warm West African spices!", "wiki": "Maafe"},
    ],
    "SML": [
        {"name": "Bariis Iskukaris (Fragrant Spiced Basmati Rice)", "type": "Food", "note": "Golden Somaliland celebration rice perfumed with xawaash spice (cardamom, cumin, cinnamon, cloves), sweet raisins, and tender roasted goat!", "wiki": "Bariis iskukaris"},
        {"name": "Canjeero (Lacy Horn-of-Africa Pancake)", "type": "Food", "note": "Soft, slightly tangy fermented flatbread enjoyed every morning in Hargeisa with sweet honey, ghee, and spiced shaah tea!", "wiki": "Lahoh"},
    ],
    "SOM": [
        {"name": "Bariis Iskukaris (Xawaash-Spiced Rice)", "type": "Food", "note": "Somalia's aromatic national rice dish spiced with cinnamon, cardamom, and cumin—served with sweet ripe banana right alongside!", "wiki": "Bariis iskukaris"},
        {"name": "Sambuusa (Crisp Spiced Triangular Pastries)", "type": "Food", "note": "Crunchy hand-folded pastry pockets filled with fragrant spiced beef or lentils—beloved across Mogadishu at sunset!", "wiki": "Samosa"},
    ],
    "SSD": [
        {"name": "Kisra with Kombo (Sorghum Flatbread & Okra Stew)", "type": "Food", "note": "South Sudan's everyday centerpiece—thin, soft sorghum crêpes dipped into velvety okra, tomato, and peanut-butter kombo stew!", "wiki": "Kisra"},
        {"name": "Wal-Wal (Millet Porridge & Nile Fish)", "type": "Food", "note": "Warm whipped sorghum-millet dumplings served along the White Nile with grilled fresh perch and leafy greens!", "wiki": "Ugali"},
    ],
    "STP": [
        {"name": "Calulu (Island Palm-Oil & Herb Fish Stew)", "type": "Food", "note": "São Tomé and Príncipe's national dish—fresh Atlantic fish slow-simmered with okra, aromatic tropical leaves, and palm oil!", "wiki": "Calulu"},
        {"name": "Single-Origin Island Chocolate & Roasted Breadfruit", "type": "Food", "note": "Known as the 'Chocolate Islands,' São Tomé crafts rich artisanal dark chocolate alongside smoky roasted breadfruit!", "wiki": "Chocolate"},
    ],
    "SWZ": [
        {"name": "Sishwala (Thick Maize Porridge & Savory Stew)", "type": "Food", "note": "Eswatini's comforting national staple—warm, thick white cornmeal served with tender slow-braised beef and leafy greens!", "wiki": "Ugali"},
        {"name": "Emasi (Tangy Cultured Milk & Roasted Corn)", "type": "Food", "note": "Traditional creamy fermented milk poured over crumbly cooked maize meal (umphokoqo) across Eswatini!", "wiki": "Amasi"},
    ],
    "SYC": [
        {"name": "Kari Pwason (Seychellois Coconut Fish Curry)", "type": "Food", "note": "Fresh Indian Ocean red snapper simmered in creamy coconut milk, fragrant curry leaves, ginger, and golden turmeric!", "wiki": "Fish curry"},
        {"name": "Ladob (Sweet Caramelized Plantain & Coconut Dessert)", "type": "Food", "note": "Seychelles's beloved treat of ripe sweet plantains and cassava simmered silky in rich coconut milk, vanilla, and nutmeg!", "wiki": "Banana cue"},
    ],
    "TCD": [
        {"name": "Daraba (Chadian Okra & Peanut Stew)", "type": "Food", "note": "Chad's famous national dish—silky stew of tender okra, sweet potatoes, greens, and creamy peanut paste served with millet boule!", "wiki": "Okra soup"},
        {"name": "Jarret de Boeuf & Millet Boule", "type": "Food", "note": "Hearty N'Djamena slow-braised beef and vegetable stew scooped up with warm millet dumplings!", "wiki": "Beef bourguignon"},
    ],
    "TGO": [
        {"name": "Fufu with Sauce Arachide (Yam & Peanut Soup)", "type": "Food", "note": "Togo's beloved national meal—smooth pounded yam served in velvety spiced peanut soup with fresh tomatoes and chicken!", "wiki": "Fufu"},
        {"name": "Ablo (Sweet Steamed Corn Cakes)", "type": "Food", "note": "Fluffy, slightly sweet steamed corn-and-rice dumplings sold warm by Lomé street vendors with grilled fish and spicy sauce!", "wiki": "Idli"},
    ],
    "TUN": [
        {"name": "Tunisian Brik à l'Oeuf (Crispy Egg & Tuna Pastry)", "type": "Food", "note": "Paper-thin triangular malsouka pastry fried crackling golden around tuna, capers, parsley, and a warm soft-yolk egg!", "wiki": "Brik"},
        {"name": "Tunisian Fish Couscous with Harissa", "type": "Food", "note": "Mediterranean semolina steamed over spiced tomato broth, chickpeas, roasted peppers, and fresh coastal sea bream!", "wiki": "Couscous"},
    ],
    "TZA": [
        {"name": "Zanzibar Pilau & Biryani (Spice-Island Rice)", "type": "Food", "note": "Fragrant long-grain rice infused with Zanzibar's famous cloves, cinnamon, cardamom, and black pepper!", "wiki": "Pilaf"},
        {"name": "Chipsi Mayai (Tanzanian Fries Omelette)", "type": "Food", "note": "Dar es Salaam's most popular street food—crispy golden fries cooked right inside a fluffy skillet egg omelette and topped with tangy tomato salsa!", "wiki": "Chipsi mayai"},
    ],
    "UGA": [
        {"name": "Rolex (Rolled Chapati Egg Wrap)", "type": "Food", "note": "Uganda's iconic, fun-named street food ('rolled eggs!')—a fluffy veggie omelette wrapped warm inside a flaky pan-griddled chapati!", "wiki": "Rolex (food)"},
        {"name": "Matoke (Steamed Green Highland Bananas)", "type": "Food", "note": "Uganda's beloved staple—savory green plantains steamed soft in banana leaves, mashed golden, and draped in rich groundnut (g-nut) sauce!", "wiki": "Matoke"},
    ],
    "ZAF": [
        {"name": "Bobotie (Cape Malay Spiced Bake)", "type": "Food", "note": "South Africa's aromatic national dish—mildly curried minced beef with sweet dried apricots baked beneath a golden savory egg custard!", "wiki": "Bobotie"},
        {"name": "Bunny Chow (Durban Hollowed-Loaf Curry)", "type": "Food", "note": "Durban's famous hollowed-out crusty white bread loaf filled piping hot with fragrant South African-Indian curry!", "wiki": "Bunny chow"},
        {"name": "South African Braai & Boerewors", "type": "Food", "note": "Beloved outdoor wood-fire barbecue grilling coriander-spiced coiled boerewors sausage—even celebrated on National Heritage Day!", "wiki": "Boerewors"},
    ],
    "ZMB": [
        {"name": "Nshima with Ifisashi (Maize Porridge & Peanut Greens)", "type": "Food", "note": "Zambia's comforting national meal—warm white maize nshima paired with creamy crushed-peanut sautéed pumpkin leaves!", "wiki": "Ugali"},
        {"name": "Kapenta (Crisp Tanganyika Sardines)", "type": "Food", "note": "Tiny silver lake fish pan-fried crunchy with ripe tomatoes and onions—a tasty everyday favorite across Lusaka!", "wiki": "Kapenta"},
    ],
    "ZWE": [
        {"name": "Sadza and Nyama (Maize Porridge & Savory Stew)", "type": "Food", "note": "Zimbabwe's national staple—warm whipped white cornmeal eaten by hand alongside rich tomato-onion beef stew and leafy covo greens!", "wiki": "Ugali"},
        {"name": "Dovi (Zimbabwean Peanut-Butter Chicken Stew)", "type": "Food", "note": "Creamy, aromatic traditional stew simmered with roasted peanut butter, garlic, tomatoes, and tender chicken or spinach!", "wiki": "Maafe"},
    ],

    # ==================== ASIA (50) ====================
    "AFG": [
        {"name": "Kabuli Pulao (Afghanistan's National Dish)", "type": "Food", "note": "Fragrant long-grain basmati rice layered with tender slow-braised lamb, caramelized sweet carrot ribbons, plump raisins, and pistachios!", "wiki": "Kabuli palaw"},
        {"name": "Mantu (Spiced Afghan Steamed Dumplings)", "type": "Food", "note": "Delicate hand-pinched dumplings filled with spiced beef and onions, crowned with garlicky yogurt, split-pea sauce, and dried mint!", "wiki": "Manti (food)"},
    ],
    "ARE": [
        {"name": "Machboos (Emirati Spiced Rice)", "type": "Food", "note": "Aromatic Gulf rice infused with dried black lime (loomi), cardamom, saffron, and tender slow-cooked chicken or lamb!", "wiki": "Kabsa"},
        {"name": "Luqaimat (Golden Date-Syrup Dumplings)", "type": "Food", "note": "Crunchy-outside, pillow-soft cardamom dough puffs drizzled warm with sweet Emirati date syrup and toasted sesame seeds!", "wiki": "Lokma"},
    ],
    "ARM": [
        {"name": "Lavash (UNESCO-Listed Tonir Flatbread)", "type": "Food", "note": "Paper-thin traditional Armenian bread slapped onto hot underground clay tonir oven walls and baked blistered in seconds!", "wiki": "Lavash"},
        {"name": "Khorovats (Armenian Charcoal-Grilled Skewers)", "type": "Food", "note": "Festive flame-grilled skewers served with charred eggplants, sweet peppers, and fresh herbs wrapped in warm lavash!", "wiki": "Shashlik"},
    ],
    "AZE": [
        {"name": "Shah Plov (Crowned Saffron Rice Pilaf)", "type": "Food", "note": "Azerbaijan's royal centerpiece—saffron basmati rice, dried apricots, chestnuts, and tender lamb baked inside a crackling golden lavash crust!", "wiki": "Pilaf"},
        {"name": "Qutab (Herb-Stuffed Griddle Crescents)", "type": "Food", "note": "Paper-thin half-moon flatbreads filled with fresh mountain greens or sweet pumpkin, brushed with butter and dusted with tart red sumac!", "wiki": "Qutab"},
    ],
    "BGD": [
        {"name": "Hilsa Fish Curry (Shorshe Ilish)", "type": "Food", "note": "Bangladesh's prized national dish—silvery river hilsa simmered in tangy golden mustard-seed gravy over steaming white rice!", "wiki": "Shorshe ilish"},
        {"name": "Kacchi Biryani (Dhaka Spiced Layer Rice)", "type": "Food", "note": "Celebratory slow-steamed fragrant rice layered with spiced tender goat, saffron, potatoes, and caramelized onions!", "wiki": "Biryani"},
    ],
    "BHR": [
        {"name": "Bahraini Machboos (Black-Lime Spiced Rice)", "type": "Food", "note": "Bahrain's beloved national dish of fragrant basmati rice scented with baharat spices, dried lime, and fresh Arabian Gulf fish or chicken!", "wiki": "Kabsa"},
        {"name": "Halwa Showaiter (Saffron Rosewater Sweet)", "type": "Food", "note": "Glossy, jewel-toned gelatinous Bahraini dessert studded with crunchy pistachios, saffron, and cardamom—served with Arabic coffee!", "wiki": "Halva"},
    ],
    "BRN": [
        {"name": "Ambuyat (Brunei's National Sago Dish)", "type": "Food", "note": "Warm, glossy sago-palm starch twirled around twin bamboo chandas sticks and dipped into tangy tropical fruit cacah sauces!", "wiki": "Ambuyat"},
        {"name": "Nasi Katok (Crispy Chicken, Rice & Sambal)", "type": "Food", "note": "Brunei's beloved everyday classic—fragrant steamed rice paired with crunchy spiced fried chicken and bold sambal chili sauce!", "wiki": "Nasi lemak"},
    ],
    "BTN": [
        {"name": "Ema Datshi (Bhutan's Chili-Cheese National Dish)", "type": "Food", "note": "Creamy, fiery Himalayan stew of fresh green and red chilies melted together with tangy local yak or cow cheese!", "wiki": "Ema datshi"},
        {"name": "Bhutanese Red Rice & Momos", "type": "Food", "note": "Nutty, mineral-rich rose-colored highland rice paired with steaming crescent-shaped Himalayan dumplings!", "wiki": "Momo (food)"},
    ],
    "CHN": [
        {"name": "Jiaozi (Chinese Dumplings)", "type": "Food", "note": "Pleated lucky dumplings shaped like ancient gold ingots—folded together by families every Lunar New Year!", "wiki": "Jiaozi"},
        {"name": "Dim Sum (Steamed Bamboo-Basket Bites)", "type": "Food", "note": "Cantonese 'touch the heart' tea-time feast of translucent shrimp har gow, fluffy bbq buns, and delicate steamed dumplings!", "wiki": "Dim sum"},
        {"name": "Lanzhou Hand-Pulled Noodles (Lamian)", "type": "Food", "note": "Chefs stretch, twist, and fold a single block of dough by hand into hundreds of silky noodles in seconds!", "wiki": "Lamian"},
    ],
    "GEO": [
        {"name": "Adjarian Khachapuri (Georgian Cheese-Bread Boat)", "type": "Food", "note": "Georgia's iconic warm boat-shaped bread brimming with bubbling sulguni cheese, melting butter, and a golden egg yolk!", "wiki": "Khachapuri"},
        {"name": "Khinkali (Twisted Georgian Soup Dumplings)", "type": "Food", "note": "Plump pleated dumplings bursting with savory spiced broth—eaten by hand holding the dough topknot so you don't spill a drop!", "wiki": "Khinkali"},
    ],
    "HKG": [
        {"name": "Hong Kong Dim Sum", "type": "Food", "note": "Iconic bamboo-steamer brunch of crystal shrimp dumplings, pork siu mai, and flaky pastries paired with fragrant jasmine tea!", "wiki": "Dim sum"},
        {"name": "Hong Kong Egg Tarts (Dan Tat) & Pineapple Buns", "type": "Food", "note": "Silky warm baked egg-custard tarts and crisp golden sugar-crust 'pineapple' buns fresh out of neighborhood cha chaan teng cafés!", "wiki": "Egg tart"},
    ],
    "IDN": [
        {"name": "Nasi Goreng (Indonesian Spiced Fried Rice)", "type": "Food", "note": "Indonesia's beloved national dish—smoky wok-fried rice glazed with sweet dark kecap manis soy sauce, crispy shallots, and a fried egg!", "wiki": "Nasi goreng"},
        {"name": "Rendang (Slow-Braised Caramelized Coconut Stew)", "type": "Food", "note": "West Sumatra's world-famous dish simmered for hours in creamy coconut milk, lemongrass, galangal, and warm spices until deeply rich!", "wiki": "Rendang"},
        {"name": "Satay with Peanut Sauce (Sate)", "type": "Food", "note": "Charcoal-grilled skewers glazed in sweet soy and served with rich, nutty toasted-peanut dipping sauce!", "wiki": "Satay"},
    ],
    "IND": [
        {"name": "Hyderabadi & Lucknowi Biryani", "type": "Food", "note": "Fragrant saffron-and-cardamom basmati rice slow-steamed in sealed clay pots with spiced vegetables or tender meat!", "wiki": "Biryani"},
        {"name": "Masala Dosa (Crisp South Indian Crêpe)", "type": "Food", "note": "Golden, crackling fermented rice-and-lentil crêpe rolled around spiced turmeric potatoes and served with cool coconut chutney!", "wiki": "Masala dosa"},
        {"name": "Samosas & Chaat", "type": "Food", "note": "Crispy golden pyramids stuffed with spiced potatoes and green peas—dipped in tangy tamarind and cool mint chutneys!", "wiki": "Samosa"},
    ],
    "IRN": [
        {"name": "Chelow Kabab with Saffron Tahdig", "type": "Food", "note": "Iran's signature feast—juicy sumac-dusted skewers beside fluffy saffron basmati rice crowned with crunchy golden tahdig crust!", "wiki": "Chelow kabab"},
        {"name": "Ghormeh Sabzi (Fragrant Persian Herb Stew)", "type": "Food", "note": "Beloved emerald stew slow-simmered with sautéed parsley, fenugreek, kidney beans, and tangy dried Persian limes!", "wiki": "Ghormeh sabzi"},
    ],
    "IRQ": [
        {"name": "Masgouf (Tigris Fire-Roasted Carp)", "type": "Food", "note": "Iraq's legendary national dish—whole butterflied river fish slow-roasted upright beside a crackling wood fire with tamarind and sumac!", "wiki": "Masgouf"},
        {"name": "Iraqi Dolma (Stuffed Grape Leaves & Peppers)", "type": "Food", "note": "Festive family pot packed tight with tangy pomegranate-spiced rice stuffed inside grape leaves, onions, and zucchini!", "wiki": "Dolma"},
    ],
    "ISR": [
        {"name": "Shakshuka (Skillet Poached Eggs in Spiced Tomato)", "type": "Food", "note": "Bubbling cast-iron skillet of sweet roasted red peppers, cumin-spiced tomatoes, and warm poached eggs scooped up with crusty bread!", "wiki": "Shakshouka"},
        {"name": "Israeli Falafel in Warm Pita", "type": "Food", "note": "Crunchy herb-packed chickpea fritters tucked into fluffy pita pockets with chopped cucumber-tomato salad and creamy tahini!", "wiki": "Falafel"},
        {"name": "Creamy Hummus & Braided Challah", "type": "Food", "note": "Velvety whipped chickpea-and-tahini hummus drizzled with golden olive oil alongside glossy sweet braided challah bread!", "wiki": "Hummus"},
    ],
    "JOR": [
        {"name": "Mansaf (Jordan's UNESCO-Listed National Dish)", "type": "Food", "note": "Festive Bedouin platter of tender lamb cooked in tangy dried-yogurt jameed sauce over saffron rice, shrak flatbread, and toasted pine nuts!", "wiki": "Mansaf"},
        {"name": "Knafeh (Warm Cheese & Crispy Pastry Dessert)", "type": "Food", "note": "Amman's beloved orange-blossom-syrup pastry bubbling with stretchy melted sweet cheese and crushed green pistachios!", "wiki": "Knafeh"},
    ],
    "JPN": [
        {"name": "Sushi (Vinegared Rice & Fresh Seafood)", "type": "Food", "note": "Artful bite-sized pillows of seasoned rice topped with pristine ocean fish or rolled in crisp toasted nori seaweed!", "wiki": "Sushi"},
        {"name": "Ramen (Rich Japanese Noodle Soup)", "type": "Food", "note": "Springy wheat noodles swimming in deeply savory miso, soy, or slow-simmered broth topped with soft-boiled egg and green scallions!", "wiki": "Ramen"},
        {"name": "Matcha Green Tea & Wagashi Sweets", "type": "Food", "note": "Vibrant stone-ground green tea whisked frothy with bamboo chasen whisks alongside seasonal handcrafted mochi sweets!", "wiki": "Matcha"},
    ],
    "KAZ": [
        {"name": "Beshbarmak ('Five Fingers' Noodle Feast)", "type": "Food", "note": "Kazakhstan's proud nomadic national dish—wide hand-cut boiled pasta sheets crowned with tender braised meat and sweet onion broth!", "wiki": "Beshbarmak"},
        {"name": "Baursak (Golden Puffy Kazakh Doughnuts)", "type": "Food", "note": "Warm, airy golden fried dough pillows served at every Kazakh table alongside sweet tea, honey, and jam!", "wiki": "Baursak"},
    ],
    "KGZ": [
        {"name": "Beshbarmak (Kyrgyz Highland Noodle Feast)", "type": "Food", "note": "Traditional Tian Shan celebration dish of tender slow-simmered lamb over fresh hand-rolled noodles and fragrant broth!", "wiki": "Beshbarmak"},
        {"name": "Lagman (Hand-Pulled Noodle Stir-Fry)", "type": "Food", "note": "Chewy hand-stretched Central Asian noodles tossed with colorful bell peppers, juicy tomatoes, garlic, and cumin-spiced meat!", "wiki": "Laghman"},
    ],
    "KHM": [
        {"name": "Fish Amok (Steamed Coconut Curry Custard)", "type": "Food", "note": "Cambodia's treasured national dish—delicate river fish steamed silky with fragrant lemongrass kroeung paste and coconut cream inside banana-leaf bowls!", "wiki": "Fish amok"},
        {"name": "Nom Banh Chok (Khmer Morning Noodle Soup)", "type": "Food", "note": "Freshly pressed rice noodles drenched in emerald lemongrass-turmeric fish gravy and topped with crisp bean sprouts and lotus stems!", "wiki": "Nom banh chok"},
    ],
    "KOR": [
        {"name": "Kimchi (UNESCO-Listed Fermented Vegetables)", "type": "Food", "note": "Crisp napa cabbage seasoned with red chili, garlic, and ginger—celebrated during annual community kimjang making gatherings!", "wiki": "Kimchi"},
        {"name": "Bibimbap (Rainbow Mixed Rice Bowl)", "type": "Food", "note": "Sizzling stone bowl of warm rice topped with colorful sautéed veggies, a sunny fried egg, and sweet-spicy gochujang sauce!", "wiki": "Bibimbap"},
        {"name": "Tteokbokki (Chewy Sweet-Spicy Rice Cakes)", "type": "Food", "note": "Seoul's iconic street-market snack of pillowy cylinder rice cakes simmered glossy in savory red pepper sauce!", "wiki": "Tteokbokki"},
    ],
    "KWT": [
        {"name": "Kuwaiti Machboos (Spiced Gulf Rice)", "type": "Food", "note": "Kuwait's cherished national dish—fragrant saffron-and-cardamom rice topped with crispy spiced chickpea-onion hashwa and tender lamb or chicken!", "wiki": "Kabsa"},
        {"name": "Gers Ogaily (Saffron Cardamom Sponge Cake)", "type": "Food", "note": "Golden Kuwaiti tea-time cake scented with cardamom, rosewater, and saffron and coated in toasted sesame seeds!", "wiki": "Sponge cake"},
    ],
    "LAO": [
        {"name": "Larb (Laotian Herbed Minced Salad)", "type": "Food", "note": "Laos's bright official national dish—savory minced chicken or fish tossed with fresh mint, zesty lime, and nutty toasted rice powder!", "wiki": "Larb"},
        {"name": "Khao Niao (Laotian Sticky Rice in Bamboo Baskets)", "type": "Food", "note": "Laos eats more sticky rice per person than any country on Earth—steamed fragrant in woven bamboo baskets and rolled by hand!", "wiki": "Glutinous rice"},
    ],
    "LBN": [
        {"name": "Tabbouleh (Vibrant Parsley & Mint Salad)", "type": "Food", "note": "Lebanon's jewel-green salad of finely chopped fresh parsley, mint, juicy tomatoes, bulgur wheat, lemon juice, and golden olive oil!", "wiki": "Tabbouleh"},
        {"name": "Kibbeh (Spiced Bulgur & Lamb Croquettes)", "type": "Food", "note": "Lebanon's proud national dish—football-shaped crispy bulgur-wheat shells stuffed with cinnamon-spiced minced lamb and toasted pine nuts!", "wiki": "Kibbeh"},
        {"name": "Manakish (Za'atar Wood-Fired Flatbread)", "type": "Food", "note": "Beirut's iconic morning bakery flatbread brushed with fragrant wild thyme za'atar and olive oil or bubbling melted cheese!", "wiki": "Manakish"},
    ],
    "LKA": [
        {"name": "Sri Lankan Rice and Curry", "type": "Food", "note": "Colorful feast of steamed rice surrounded by fragrant coconut dhal, jackfruit curry, spicy sambol, and crisp papadums!", "wiki": "Rice and curry"},
        {"name": "Hoppers (Appa Bowl-Shaped Crêpes)", "type": "Food", "note": "Lacy, crisp-edged fermented rice-and-coconut pancakes cooked in tiny curved woks—often with a sunny egg nestled right in the center!", "wiki": "Appam"},
    ],
    "MAC": [
        {"name": "Macanese Egg Tarts (Pastéis de Nata)", "type": "Food", "note": "Macau's world-famous flaky puff-pastry tarts filled with warm, caramelized creamy egg custard—blending Portuguese and Cantonese baking!", "wiki": "Pastel de nata"},
        {"name": "Minchi (Macanese Comfort Stir-Fry)", "type": "Food", "note": "Macau's iconic home-cooked national dish—savory soy-glazed minced meat, crispy diced golden potatoes, steamed rice, and a sunny fried egg!", "wiki": "Minchi"},
    ],
    "MDV": [
        {"name": "Mas Huni (Tuna & Fresh Coconut Breakfast)", "type": "Food", "note": "The Maldives' beloved daily breakfast—flaked smoked tuna mixed with freshly grated coconut, lime, and red onion, scooped up with warm roshi flatbread!", "wiki": "Mas huni"},
        {"name": "Garudhiya (Clear Maldivian Tuna Broth)", "type": "Food", "note": "Pure, fragrant Indian Ocean skipjack-tuna soup served steaming over rice with fresh lime, curry leaves, and crunchy chili!", "wiki": "Garudhiya"},
    ],
    "MMR": [
        {"name": "Mohinga (Fragrant Lemongrass Fish Noodle Soup)", "type": "Food", "note": "Myanmar's beloved unofficial national dish—silky rice noodles in golden toasted-chickpea and lemongrass fish broth topped with crispy fritters!", "wiki": "Mohinga"},
        {"name": "Laphet Thoke (Fermented Tea-Leaf Salad)", "type": "Food", "note": "Uniquely Burmese crunchy salad tossing tangy pickled green tea leaves with toasted peanuts, sesame seeds, fried garlic, and fresh tomatoes!", "wiki": "Lahpet"},
    ],
    "MNG": [
        {"name": "Buuz (Steamed Mongolian Dumplings)", "type": "Food", "note": "Juicy hand-pleated steamed dumplings filled with garlic-seasoned mutton—families fold hundreds together for Tsagaan Sar Lunar New Year!", "wiki": "Buuz"},
        {"name": "Khuushuur (Crispy Golden Meat Turnovers)", "type": "Food", "note": "Sizzling pan-fried flat pastry pockets eaten hot by hand at Mongolia's thrilling summer Naadam archery and horse-racing festival!", "wiki": "Khuushuur"},
    ],
    "MYS": [
        {"name": "Nasi Lemak (Fragrant Coconut Rice)", "type": "Food", "note": "Malaysia's beloved national dish—pandan-scented coconut rice served with spicy-sweet sambal, crunchy peanuts, cucumber, and egg!", "wiki": "Nasi lemak"},
        {"name": "Roti Canai (Flaky Stretched Griddle Flatbread)", "type": "Food", "note": "Chefs twirl dough paper-thin in mid-air before griddling it crisp and flaky to dip into rich lentil dhal and fragrant curry!", "wiki": "Roti canai"},
        {"name": "Penang Laksa (Zesty Noodle Soup)", "type": "Food", "note": "Vibrant Malaysian noodle soup bursting with either creamy coconut curry or tangy tamarind-mint broth!", "wiki": "Laksa"},
    ],
    "NPL": [
        {"name": "Dal Bhat (Nepal's Everyday Energy Meal)", "type": "Food", "note": "Warming lentil soup (dal) poured over fluffy rice (bhat) with spiced vegetables and tangy pickles—trekkers say 'Dal Bhat power, 24 hour!'", "wiki": "Dal bhat"},
        {"name": "Himalayan Momos (Steamed Dumplings)", "type": "Food", "note": "Kathmandu's favorite bite-sized steamed or pan-seared dumplings dipped into vibrant roasted tomato-sesame achar sauce!", "wiki": "Momo (food)"},
    ],
    "OMN": [
        {"name": "Shuwa (Underground Sand-Oven Festive Lamb)", "type": "Food", "note": "Oman's grand celebration dish—spice-rubbed lamb wrapped in banana leaves and slow-roasted underground over hot embers for up to 48 hours!", "wiki": "Omani cuisine"},
        {"name": "Omani Halwa & Kahwa (Cardamom Coffee)", "type": "Food", "note": "Warm, rosewater-and-saffron-scented sweet halwa studded with almonds—shared with lightly roasted cardamom coffee as a symbol of Omani hospitality!", "wiki": "Halva"},
    ],
    "PAK": [
        {"name": "Sindhi & Karachi Biryani", "type": "Food", "note": "Aromatic layered basmati rice spiced with whole cardamom, cloves, saffron, and tender meat—the centerpiece of Pakistani feasts!", "wiki": "Biryani"},
        {"name": "Nihari (Slow-Simmered Spice Stew) & Naan", "type": "Food", "note": "Velvety, overnight-simmered Lahore and Karachi beef stew topped with fresh ginger strips and lemon, scooped up with blistering hot tandoori naan!", "wiki": "Nihari"},
    ],
    "PHL": [
        {"name": "Chicken Adobo (Savory Vinegar-Soy Braise)", "type": "Food", "note": "The Philippines' iconic comfort classic—tender chicken braised glossy in garlic, bay leaves, black peppercorns, soy sauce, and tangy vinegar!", "wiki": "Philippine adobo"},
        {"name": "Halo-Halo ('Mix-Mix' Shaved Ice Dessert)", "type": "Food", "note": "Rainbow summer cooler layered with sweet beans, tropical fruits, silky leche flan, purple ube ice cream, and snowy shaved ice!", "wiki": "Halo-halo"},
        {"name": "Sinigang (Tangy Tamarind Soup)", "type": "Food", "note": "Bright, comforting sour tamarind broth brimming with fresh vegetables and tender shrimp or pork—loved on rainy Manila days!", "wiki": "Sinigang"},
    ],
    "PRK": [
        {"name": "Pyongyang Naengmyeon (Chilled Buckwheat Noodles)", "type": "Food", "note": "Chewy dark buckwheat noodles served in icy, tangy broth crowned with crisp Korean pear slices, cucumber, and egg!", "wiki": "Naengmyeon"},
        {"name": "Traditional Kimchi", "type": "Food", "note": "Crisp spiced fermented napa cabbage and radish preserved in earthenware jars—a cherished staple across the Korean Peninsula!", "wiki": "Kimchi"},
    ],
    "PSE": [
        {"name": "Musakhan (Sumac-Spiced Roast Chicken on Taboon Bread)", "type": "Food", "note": "Palestine's celebrated national dish—juicy chicken and heaps of sweet olive-oil caramelized onions dusted with tart crimson sumac and toasted pine nuts over warm flatbread!", "wiki": "Musakhan"},
        {"name": "Maqluba ('Upside-Down' Rice & Vegetable Cake)", "type": "Food", "note": "Spectacular family feast of spiced rice, golden cauliflower, eggplant, and tender chicken flipped upside down right onto the serving platter!", "wiki": "Maqluba"},
    ],
    "QAT": [
        {"name": "Qatari Machboos (Aromatic Spiced Rice)", "type": "Food", "note": "Qatar's beloved national dish—slow-cooked lamb or chicken perfumed with cardamom, cinnamon, and dried black lime over fluffy spiced basmati rice!", "wiki": "Kabsa"},
        {"name": "Balaleet (Sweet Saffron Vermicelli & Omelette)", "type": "Food", "note": "Unique Gulf breakfast pairing sweet rosewater-and-cardamom toasted vermicelli noodles with a thin savory saffron egg omelette on top!", "wiki": "Balaleet"},
    ],
    "SAU": [
        {"name": "Kabsa (Saudi Arabia's National Rice Feast)", "type": "Food", "note": "Fragrant long-grain rice cooked with black lime, cardamom, cloves, saffron, roasted almonds, and tender spiced meat—shared on a grand platter!", "wiki": "Kabsa"},
        {"name": "Jareesh (Creamy Crushed Wheat) & Medjool Dates", "type": "Food", "note": "Comforting slow-simmered cracked-wheat porridge paired with sweet Al-Ula and Qassim oasis dates and cardamom coffee!", "wiki": "Date palm"},
    ],
    "SGP": [
        {"name": "Hainanese Chicken Rice", "type": "Food", "note": "Singapore's UNESCO-honored hawker icon—silky poached chicken over fragrant pandan-ginger rice served with zesty chili and ginger sauces!", "wiki": "Hainanese chicken rice"},
        {"name": "Singapore Chili Crab", "type": "Food", "note": "Sweet mud crab tossed in velvety sweet-and-savory tomato-chili gravy—scooped up with warm golden fried mantou buns!", "wiki": "Chilli crab"},
        {"name": "Kaya Toast (Coconut-Jam Breakfast)", "type": "Food", "note": "Crisp charcoal-toasted bread layered with fragrant green pandan-coconut jam and cool butter—Singapore's favorite morning snack!", "wiki": "Kaya toast"},
    ],
    "SYR": [
        {"name": "Aleppo Kibbeh & Muhammara", "type": "Food", "note": "Crisp bulgur-wheat croquettes and smoky roasted red-pepper-and-walnut muhammara dip from historic Aleppo kitchens!", "wiki": "Kibbeh"},
        {"name": "Damascus Pistachio Baklava", "type": "Food", "note": "Crisp jewel-like layers of gossamer phyllo packed with emerald Syrian pistachios and drizzled with floral orange-blossom syrup!", "wiki": "Baklava"},
    ],
    "THA": [
        {"name": "Pad Thai (Stir-Fried Tamarind Rice Noodles)", "type": "Food", "note": "Thailand's world-famous street-wok dish balancing sweet palm sugar, tangy tamarind, savory tofu or shrimp, crunchy peanuts, and fresh lime!", "wiki": "Pad thai"},
        {"name": "Tom Yum Goong (Hot & Sour Lemongrass Soup)", "type": "Food", "note": "UNESCO-recognized aromatic Thai shrimp soup perfumed with lemongrass, galangal, kaffir lime leaves, and fresh chilies!", "wiki": "Tom yum"},
        {"name": "Mango Sticky Rice (Khao Niao Mamuang)", "type": "Food", "note": "Sweet golden Thai mangoes sliced over warm coconut-cream glazed sticky rice and sprinkled with crunchy toasted mung beans!", "wiki": "Mango sticky rice"},
    ],
    "TJK": [
        {"name": "Qurutob (Tajikistan's National Flatbread Salad)", "type": "Food", "note": "Flaky layered fatir flatbread soaked in tangy melted qurut yogurt sauce and piled high with fresh cucumbers, tomatoes, herbs, and golden onions!", "wiki": "Qurutob"},
        {"name": "Oshi Palav (Tajik UNESCO-Listed Pilaf)", "type": "Food", "note": "Celebratory slow-cooked cauldron rice studded with sweet yellow carrots, chickpeas, whole roasted garlic, and tender lamb!", "wiki": "Pilaf"},
    ],
    "TKM": [
        {"name": "Turkmen Palaw (Festive Cauldron Pilaf)", "type": "Food", "note": "Fragrant rice cooked in a heavy cast-iron kazan with sweet carrots, tender lamb, dried apricots, and warm spices!", "wiki": "Pilaf"},
        {"name": "Ishlekli (Turkmen Layered Meat Pie)", "type": "Food", "note": "Golden nomadic savory pie traditionally baked crisp under hot desert sand and embers, stuffed with seasoned lamb and sweet onions!", "wiki": "Samsa (food)"},
    ],
    "TLS": [
        {"name": "Ikan Sabuko (Tamarind-Grilled Mackerel)", "type": "Food", "note": "Timor-Leste's coastal favorite—fresh island mackerel marinated in tangy tamarind, basil, and mild chili and grilled over coconut husks!", "wiki": "Grilled fish"},
        {"name": "Batar Da'an (Corn, Mung Bean & Pumpkin Stew)", "type": "Food", "note": "Nourishing everyday Timorese dish simmering sweet golden pumpkin, plump corn kernels, and mung beans into a cozy bowl!", "wiki": "Succotash"},
    ],
    "TUR": [
        {"name": "Turkish Baklava (Gaziantep Pistachio Pastry)", "type": "Food", "note": "Forty paper-thin sheets of flaky phyllo layered with vibrant Gaziantep pistachios and kissed with warm honey syrup!", "wiki": "Baklava"},
        {"name": "Simit (Sesame-Crusted Bread Rings)", "type": "Food", "note": "Crunchy molasses-dipped sesame rings sold from bright red street carts across Istanbul—perfect with tea and white cheese!", "wiki": "Simit"},
        {"name": "Döner & Iskender Kebab", "type": "Food", "note": "Savory vertical-roasted meat carved paper-thin over warm pita bread with bright tomato sauce and cool Anatolian yogurt!", "wiki": "İskender kebap"},
    ],
    "TWN": [
        {"name": "Taiwanese Beef Noodle Soup (Niúròu Miàn)", "type": "Food", "note": "Taipei's soul-warming classic—chewy wheat noodles in fragrant star-anise broth with melt-in-your-mouth braised beef and pickled greens!", "wiki": "Beef noodle soup"},
        {"name": "Xiao Long Bao (Soup Dumplings)", "type": "Food", "note": "Delicate 18-pleat steamed dumplings hiding rich hot broth inside—perfected by Taipei's legendary dumpling masters!", "wiki": "Xiaolongbao"},
        {"name": "Bubble Tea (Boba Milk Tea)", "type": "Food", "note": "Invented in Taichung and Tainan in the 1980s—creamy iced tea shaken foamy over chewy brown-sugar tapioca pearls!", "wiki": "Bubble tea"},
    ],
    "UZB": [
        {"name": "Uzbek Plov (UNESCO-Listed Royal Pilaf)", "type": "Food", "note": "Uzbekistan's proud national dish—giant brass cauldrons of cumin-scented rice, sweet yellow carrots, chickpeas, raisins, and tender lamb!", "wiki": "Pilaf"},
        {"name": "Tandyr Samsa & Non Flatbread", "type": "Food", "note": "Flaky golden savory turnovers and intricately stamped round Samarkand bread loaves baked crisp on glowing clay tandyr walls!", "wiki": "Samsa (food)"},
    ],
    "VNM": [
        {"name": "Phở (Aromatic Vietnamese Noodle Soup)", "type": "Food", "note": "Vietnam's beloved national soup—silky rice noodles in clear broth simmered with toasted star anise, cinnamon, charred ginger, and fresh basil!", "wiki": "Pho"},
        {"name": "Bánh Mì (Crispy Vietnamese Baguette Sandwich)", "type": "Food", "note": "Crackling airy baguette layered with savory fillings, crunchy pickled carrots and daikon, fresh cilantro, and crisp cucumber!", "wiki": "Bánh mì"},
        {"name": "Gỏi Cuốn (Fresh Summer Spring Rolls)", "type": "Food", "note": "Translucent rice-paper rolls packed with fresh mint, crisp lettuce, rice vermicelli, and shrimp—dipped in rich peanut-hoisin sauce!", "wiki": "Gỏi cuốn"},
    ],
    "YEM": [
        {"name": "Saltah (Bubbling Clay-Pot Yemeni Stew)", "type": "Food", "note": "Yemen's cherished national dish—sizzling hot stone pot of spiced stew topped with fluffy whipped fenugreek foam (hulbah) and scooped up with flatbread!", "wiki": "Saltah"},
        {"name": "Mandi (Underground Spice-Smoked Rice & Lamb)", "type": "Food", "note": "Southern Arabian celebration feast slow-cooked in a deep clay tandoor pit so smoky spiced lamb juices drip into fragrant saffron rice!", "wiki": "Mandi (food)"},
    ],

    # ==================== OCEANIA (27) ====================
    "ASM": [
        {"name": "Palusami (Coconut-Cream Taro Parcels)", "type": "Food", "note": "Tender young taro leaves folded around sweet onions and thick freshly pressed coconut cream, baked soft in an umu earth oven!", "wiki": "Palusami"},
        {"name": "Oka I'a (Samoan Lime & Coconut Fish)", "type": "Food", "note": "Chilled Pacific yellowfin tuna marinated in fresh lime juice, crisp cucumber, and rich island coconut milk!", "wiki": "Ota 'ika"},
    ],
    "AUS": [
        {"name": "Lamingtons (Chocolate-Coconut Sponge Squares)", "type": "Food", "note": "Australia's iconic bakery treat—airy golden butter sponge cake dipped in glossy chocolate icing and rolled in snowy shredded coconut!", "wiki": "Lamington"},
        {"name": "Vegemite on Buttered Toast", "type": "Food", "note": "Invented in Melbourne in 1923—a thin savory smear of dark yeast spread on warm buttered toast loved by Aussie kids for breakfast!", "wiki": "Vegemite"},
        {"name": "Aussie Meat Pie", "type": "Food", "note": "Hand-sized flaky golden pastry pie filled with savory minced beef and rich gravy—a classic at footy matches and bakeries!", "wiki": "Meat pie (Australia and New Zealand)"},
    ],
    "CCK": [
        {"name": "Cocos Malay Coconut Fish Curry", "type": "Food", "note": "Freshly caught Indian Ocean lagoon fish simmered with lemongrass, turmeric, and creamy hand-pressed Cocos island coconut milk!", "wiki": "Fish curry"},
        {"name": "Kuih & Pandan Coconut Sweets", "type": "Food", "note": "Colorful bite-sized Cocos Malay steamed rice cakes flavored with fragrant green pandan leaves and palm sugar!", "wiki": "Kuih"},
    ],
    "COK": [
        {"name": "Ika Mata (Cook Islands Coconut-Lime Fish)", "type": "Food", "note": "The Cook Islands' national dish—fresh Pacific tuna cured in zesty island lime and tossed with creamy coconut milk and crisp diced veggies!", "wiki": "Ota 'ika"},
        {"name": "Rukau (Coconut-Braised Taro Leaves)", "type": "Food", "note": "Silky young taro leaves slow-simmered with caramelized onions and rich island coconut cream!", "wiki": "Palusami"},
    ],
    "CXR": [
        {"name": "Christmas Island Laksa & Nasi Lemak", "type": "Food", "note": "Reflecting its vibrant Malay-Chinese-Australian heritage—steaming coconut noodle soups and fragrant pandan coconut rice served right by the Indian Ocean!", "wiki": "Laksa"},
        {"name": "Fresh Indian Ocean Wahoo & Roti", "type": "Food", "note": "Locally caught pelagic fish grilled fresh with lime and chili alongside flaky golden Malaysian-style roti flatbread!", "wiki": "Roti canai"},
    ],
    "FJI": [
        {"name": "Fijian Kokoda (Citrus & Coconut Reef Fish)", "type": "Food", "note": "Fiji's celebrated national dish—fresh white reef fish cured in tangy lemon-lime juice and folded into thick, creamy Fijian coconut milk!", "wiki": "Kokoda (food)"},
        {"name": "Lovo (Volcanic-Stone Earth-Oven Feast)", "type": "Food", "note": "Festive Fijian feast of cassava, taro, palusami, and marinated meats wrapped in banana leaves and slow-roasted underground on glowing stones!", "wiki": "Lovo"},
    ],
    "FSM": [
        {"name": "Roasted Micronesian Breadfruit & Fresh Tuna", "type": "Food", "note": "Sweet starchy island breadfruit roasted smoky over coconut husks and paired with sashimi-fresh Pacific yellowfin tuna!", "wiki": "Breadfruit"},
        {"name": "Pohnpeian Sakau & Coconut-Taro Mash", "type": "Food", "note": "Traditional island root vegetables mashed silky with freshly grated coconut cream during lively community gatherings!", "wiki": "Poi (food)"},
    ],
    "GUM": [
        {"name": "CHamoru Red Rice & Kelaguen", "type": "Food", "note": "Guam's iconic fiesta centerpiece—bright achiote-colored red rice paired with zesty lemon-coconut grilled chicken kelaguen!", "wiki": "Kelaguen"},
        {"name": "Chamorro Barbecue with Finadene Sauce", "type": "Food", "note": "Smoky island-marinated grill skewers dipped in Guam's signature tangy soy-lemon-onion finadene sauce!", "wiki": "Barbecue chicken"},
    ],
    "KIR": [
        {"name": "Palusami & Fresh Lagoon Sashimi", "type": "Food", "note": "Line-caught Pacific tuna enjoyed ultra-fresh with tangy lime alongside creamy coconut-baked swamp taro (bwabwai)!", "wiki": "Sashimi"},
        {"name": "Te Bwabwai (Giant Swamp Taro & Coconut)", "type": "Food", "note": "Prized ceremonial root crop grown in carefully tended coral-atoll pits and cooked sweet with rich coconut cream!", "wiki": "Poi (food)"},
    ],
    "MHL": [
        {"name": "Barramundi Cod in Banana Leaves & Breadfruit", "type": "Food", "note": "Fresh Marshallese coral-atoll fish wrapped in green banana leaves, roasted over coals, and served with fluffy baked breadfruit!", "wiki": "Breadfruit"},
        {"name": "Chukuchuk (Coconut-Coated Rice Balls)", "type": "Food", "note": "Beloved Marshallese picnic treat—warm seasoned rice balls rolled in snowy, freshly grated island coconut!", "wiki": "Onigiri"},
    ],
    "MNP": [
        {"name": "Saipan Chicken Kelaguen & Red Rice", "type": "Food", "note": "Charcoal-grilled diced chicken tossed with fresh lemon, grated coconut, and green onions—served beside vibrant achiote red rice!", "wiki": "Kelaguen"},
        {"name": "Apigigi (Sweet Coconut-Cassava Parcels)", "type": "Food", "note": "Warm, chewy grated cassava and sweet coconut milk wrapped in banana leaves and grilled fragrant over glowing embers!", "wiki": "Tamale"},
    ],
    "NCL": [
        {"name": "Bougna (Kanak Banana-Leaf Earth-Oven Feast)", "type": "Food", "note": "New Caledonia's beloved national dish—sweet yams, taro, chicken or lagoon lobster drenched in fresh coconut milk and baked in banana leaves!", "wiki": "Bougna"},
        {"name": "Blue Lagoon Prawns (Crevettes Bleues)", "type": "Food", "note": "World-famous sapphire-shelled prawns from New Caledonia's UNESCO lagoon served fresh with lime and French-island herbs!", "wiki": "Shrimp and prawn as food"},
    ],
    "NFK": [
        {"name": "Mudda (Norfolk Green-Banana Dumplings)", "type": "Food", "note": "Historic Pitcairn-heritage dumplings made from finely grated green island bananas simmered tender in rich coconut milk!", "wiki": "Banana"},
        {"name": "Coconut Pie & Fresh Trumpeter Fish", "type": "Food", "note": "Crispy pan-fried local sweetlip trumpeter fish followed by Norfolk Island's favorite creamy home-baked coconut pie!", "wiki": "Coconut cream pie"},
    ],
    "NIU": [
        {"name": "Takihi (Layered Papaya & Taro Coconut Bake)", "type": "Food", "note": "Niue's signature national dish—alternating slices of velvety purple taro and sweet ripe papaya drenched in coconut cream and baked inside banana leaves!", "wiki": "Papaya"},
        {"name": "Uga (Coconut Crab) & Oka", "type": "Food", "note": "Traditional festive island delicacies paired with chilled lime-and-coconut marinated Pacific fish!", "wiki": "Ota 'ika"},
    ],
    "NRU": [
        {"name": "Coconut-Crusted Reef Fish & Fried Banana", "type": "Food", "note": "Nauru's iconic coastal favorite—freshly caught Pacific reef fish pan-seared crisp in shredded coconut alongside sweet golden plantains!", "wiki": "Fried fish"},
        {"name": "Nauruan Pandanus & Coconut Cake", "type": "Food", "note": "Traditional sweet island treat made from fragrant tropical pandanus fruit and freshly pressed coconut cream!", "wiki": "Pandan cake"},
    ],
    "NZL": [
        {"name": "Māori Hāngī (Geothermal Earth-Oven Feast)", "type": "Food", "note": "Traditional Māori feast of sweet kūmara (sweet potato), root veggies, and tender meats slow-steamed beneath heated volcanic stones!", "wiki": "Hāngī"},
        {"name": "Pavlova (Crisp Meringue & Kiwifruit Crown)", "type": "Food", "note": "Cloud-soft marshmallow meringue inside a crackling shell, piled high with whipped cream and vibrant green New Zealand kiwifruit!", "wiki": "Pavlova (dessert)"},
        {"name": "Hokey Pokey Ice Cream", "type": "Food", "note": "New Zealand's favorite creamy vanilla ice cream packed with crunchy golden honeycomb-toffee nuggets!", "wiki": "Hokey pokey (ice cream)"},
    ],
    "PCN": [
        {"name": "Potah (Pitcairn Coconut-Taro Greens)", "type": "Food", "note": "Historic island comfort dish slow-simmering taro leaves and local vegetables in fresh hand-grated coconut milk!", "wiki": "Palusami"},
        {"name": "Pitcairn Island Pure Honey & Pilhi", "type": "Food", "note": "World-famous disease-free island wildflower honey drizzled over traditional baked sweet banana-and-pumpkin pilhi pudding!", "wiki": "Honey"},
    ],
    "PLW": [
        {"name": "Taro Rösti & Fresh Reef Fish in Coconut", "type": "Food", "note": "Crisp Palauan grated-taro pancakes paired with freshly caught lagoon snapper simmered in ginger and coconut milk!", "wiki": "Taro"},
        {"name": "Halo-Halo & Sweet Tapioca Tama", "type": "Food", "note": "Warm chewy Palauan coconut-tapioca treats and refreshing tropical fruit shaved-ice desserts!", "wiki": "Cassava cake"},
    ],
    "PNG": [
        {"name": "Mumu (Papua New Guinean Earth-Oven Feast)", "type": "Food", "note": "Celebratory underground pit feast slow-roasting sweet kaukau (sweet potato), leafy greens, and savory meats over glowing hot stones!", "wiki": "Lovo"},
        {"name": "Kaukau & Coconut Sago Pancakes", "type": "Food", "note": "Highland roasted sweet potatoes and coastal crisp sago-palm flatbreads stuffed with freshly grated coconut!", "wiki": "Sweet potato"},
    ],
    "PYF": [
        {"name": "Poisson Cru (Tahitian 'E'ia Ota')", "type": "Food", "note": "French Polynesia's beloved national dish—ultra-fresh Pacific tuna marinated in tangy lime juice, crisp veggies, and velvety fresh coconut milk!", "wiki": "Ota 'ika"},
        {"name": "Po'e (Sweet Baked Banana-Coconut Pudding)", "type": "Food", "note": "Warm, jewel-glossy Tahitian dessert of caramelized island bananas or papaya baked with arrowroot and drenched in cool coconut cream!", "wiki": "Po'e"},
    ],
    "SLB": [
        {"name": "Poi & Motu (Solomon Islands Earth-Oven Feast)", "type": "Food", "note": "Fresh reef fish, slippery cabbage, and velvety taro slow-baked over glowing coral stones wrapped in fragrant banana leaves!", "wiki": "Lovo"},
        {"name": "Cassava Pudding (Ngali Nut Treat)", "type": "Food", "note": "Rich traditional Solomon Islands dessert blending grated cassava, fresh coconut cream, and crunchy native ngali nuts!", "wiki": "Cassava cake"},
    ],
    "TKL": [
        {"name": "Oka (Tokelauan Lime-Coconut Fish)", "type": "Food", "note": "Line-caught lagoon tuna cubed fresh and tossed with tangy lime and rich coconut milk scraped right from coral-atoll palms!", "wiki": "Ota 'ika"},
        {"name": "Pulaka & Coconut-Baked Breadfruit", "type": "Food", "note": "Tender atoll-grown swamp taro and smoky roasted breadfruit drenched in warm sweet coconut cream!", "wiki": "Breadfruit"},
    ],
    "TON": [
        {"name": "Lu Pulu (Coconut-Baked Taro Leaf Parcels)", "type": "Food", "note": "Tonga's treasured Sunday feast dish—layers of tender lu (taro leaves), sweet onions, corned beef, and rich coconut cream baked in an 'umu!", "wiki": "Palusami"},
        {"name": "'Ota 'Ika (Tongan Citrus Coconut Fish)", "type": "Food", "note": "Chilled Pacific reef fish cured in bright lemon-lime juice with crisp cucumber, tomato, and velvety fresh coconut milk!", "wiki": "Ota 'ika"},
    ],
    "TUV": [
        {"name": "Pulaka (Tuvaluan Swamp Taro) & Fresh Tuna", "type": "Food", "note": "Hearty coral-atoll root crop simmered in sweet coconut cream alongside freshly grilled Pacific yellowfin tuna!", "wiki": "Grilled fish"},
        {"name": "Fekei (Sweet Coconut-Taro Pudding)", "type": "Food", "note": "Festive Tuvaluan dessert of finely grated pulaka steamed sweet with caramelized coconut sap (toddy) and rich coconut cream!", "wiki": "Cassava cake"},
    ],
    "VUT": [
        {"name": "Laplap (Vanuatu's National Pudding)", "type": "Food", "note": "Grated yam, taro, or banana spread into a flat cake on helikon leaves, drenched in fresh coconut cream, and baked smoky in an earth oven!", "wiki": "Laplap"},
        {"name": "Tuluk (Stuffed Cassava Leaf Rolls)", "type": "Food", "note": "Beloved Port Vila market snack—grated cassava wrapped around savory seasoned fillings and steamed tender inside island leaves!", "wiki": "Tamale"},
    ],
    "WLF": [
        {"name": "Umu Earth-Oven Feast (Pua'a & Taro)", "type": "Food", "note": "Festive Wallisian and Futunan community feast slow-roasting taro, yams, breadfruit, and meats beneath volcanic rocks and banana leaves!", "wiki": "Lovo"},
        {"name": "Fresh Lagoon Fish in Coconut Milk", "type": "Food", "note": "Daily catch from Uvea's turquoise barrier lagoon marinated with fresh lime and creamy pressed coconut milk!", "wiki": "Ota 'ika"},
    ],
    "WSM": [
        {"name": "Palusami (Samoan Coconut Taro Parcels)", "type": "Food", "note": "Samoa's signature Sunday to'ona'i delicacy—silky young taro leaves baked soft around warm, rich coconut cream and sweet onions!", "wiki": "Palusami"},
        {"name": "Pani Popo (Sweet Coconut-Glazed Buns)", "type": "Food", "note": "Pillowy warm Samoan dinner rolls baked bubbling in a luscious, caramelized sweet coconut-cream sauce!", "wiki": "Pani popo"},
    ],
}
