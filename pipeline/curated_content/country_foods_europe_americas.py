"""Authentic, country-specific national dishes (1 dish per card, each with its own
dedicated photo!) for ALL 56 European and 55 inhabited Americas entities.
Zero generic subregional food fallbacks (no more identical 'Rye Bread, Smoked Fish & Berries'!).
"""

from __future__ import annotations

COUNTRY_FOODS_EUROPE_AMERICAS: dict[str, list[dict]] = {
    # ==================== EUROPE (56) ====================
    "ALA": [
        {"name": "Ålandspannkaka (Cardamom Semolina Pancake)", "type": "Food", "note": "Åland's beloved thick oven-baked pancake scented with cardamom and served warm with stewed plum compote and whipped cream!", "wiki": "Åland pancake"},
        {"name": "Svartbröd (Åland Dark Malted Rye Bread)", "type": "Food", "note": "Sweet, deeply dark archipelago rye bread baked with malt and syrup—a signature island classic!", "wiki": "Rye bread"},
    ],
    "ALB": [
        {"name": "Tavë Kosi (Baked Lamb & Yogurt Casserole)", "type": "Food", "note": "Albania's iconic national dish from Elbasan—tender lamb and rice baked under a golden, tangy whipped yogurt soufflé!", "wiki": "Tavë kosi"},
        {"name": "Byrek (Flaky Layered Pie)", "type": "Food", "note": "Crisp paper-thin phyllo pastry filled with spinach, tangy cottage cheese, or spiced meat—sold fresh on every Albanian corner!", "wiki": "Börek"},
    ],
    "AND": [
        {"name": "Escudella i Carn d'Olla (Pyrenean Winter Stew)", "type": "Food", "note": "Andorra's hearty mountain stew simmered with pasta shells, vegetables, chickpeas, and spiced meatballs!", "wiki": "Escudella i carn d'olla"},
        {"name": "Trinxat de Muntanya (Cabbage & Potato Cake)", "type": "Food", "note": "Golden pan-seared winter cabbage and mashed potatoes topped with crispy garlic and bacon from the high Pyrenees!", "wiki": "Trinxat"},
    ],
    "AUT": [
        {"name": "Wiener Schnitzel", "type": "Food", "note": "Vienna's world-famous thin golden-breaded cutlet served crisp with a wedge of fresh lemon and potato salad!", "wiki": "Wiener schnitzel"},
        {"name": "Apfelstrudel (Austrian Apple Strudel)", "type": "Food", "note": "Paper-thin stretched pastry rolled around warm cinnamon apples and raisins, dusted with powdered sugar!", "wiki": "Apple strudel"},
        {"name": "Sachertorte", "type": "Food", "note": "Vienna's rich dark-chocolate sponge cake layered with apricot jam and glossy chocolate glaze—invented in 1832!", "wiki": "Sachertorte"},
    ],
    "BEL": [
        {"name": "Belgian Waffles (Gaufres)", "type": "Food", "note": "Crisp deep-pocketed Brussels waffles and caramelized pearl-sugar Liège waffles enjoyed warm off street irons!", "wiki": "Belgian waffle"},
        {"name": "Moules-Frites (Mussels & Fries)", "type": "Food", "note": "Steaming pots of North Sea mussels in fragrant herb broth paired with golden twice-fried Belgian fries!", "wiki": "Moules-frites"},
        {"name": "Belgian Praline Chocolates", "type": "Food", "note": "Handcrafted chocolate shells filled with silky hazelnut gianduja, caramel, and cream!", "wiki": "Belgian praline"},
    ],
    "BGR": [
        {"name": "Banitsa (Flaky Cheese Pastry)", "type": "Food", "note": "Bulgaria's beloved spiral phyllo pastry baked with tangy sirene white cheese and yogurt—eaten warm for breakfast!", "wiki": "Banitsa"},
        {"name": "Shopska Salad", "type": "Food", "note": "Crisp diced tomatoes, cucumbers, roasted peppers, and onions crowned with grated white cheese matching the Bulgarian flag's colors!", "wiki": "Shopska salad"},
    ],
    "BIH": [
        {"name": "Ćevapi (Grilled Sausages in Somun Flatbread)", "type": "Food", "note": "Bosnia and Herzegovina's beloved national dish—sizzling minced-meat links tucked into fluffy wood-fired somun bread with chopped onions and kajmak!", "wiki": "Ćevapi"},
        {"name": "Bosnian Burek (Coiled Spiral Pie)", "type": "Food", "note": "Hand-stretched spiral phyllo pastry baked under an iron bell (sač), filled with seasoned beef—locals insist true burek is always meat!", "wiki": "Börek"},
    ],
    "BLR": [
        {"name": "Draniki (Belarusian Potato Pancakes)", "type": "Food", "note": "Belarus's favorite national dish—crispy golden grated-potato pancakes served sizzling hot with cool sour cream!", "wiki": "Potato pancake"},
        {"name": "Machanka (Thick Pork & Mushroom Gravy)", "type": "Food", "note": "Rich spiced stew meant for dipping fluffy yeast blini pancakes during cozy Belarusian family meals!", "wiki": "Machanka"},
    ],
    "CHE": [
        {"name": "Cheese Fondue", "type": "Food", "note": "Melted Gruyère and Emmental cheeses bubbling in a communal clay caquelon pot for dipping crusty bread cubes!", "wiki": "Fondue"},
        {"name": "Rösti (Crispy Alpine Potato Cake)", "type": "Food", "note": "Golden pan-fried shredded potato pancake originally eaten by Swiss farmers in Bern before heading to the fields!", "wiki": "Rösti"},
        {"name": "Raclette", "type": "Food", "note": "Melted Alpine cheese scraped fresh off the wheel onto steaming boiled potatoes, cornichons, and pickled onions!", "wiki": "Raclette"},
    ],
    "CRM": [
        {"name": "Chebureki (Crispy Turnover Pies)", "type": "Food", "note": "Crimean Tatar half-moon dough pockets fried until blistered and golden, filled with juicy spiced meat and herbs!", "wiki": "Chebureki"},
        {"name": "Yantyk (Griddled Flatbread Pie)", "type": "Food", "note": "Traditional Crimean Tatar folded pastry cooked dry on a hot griddle and brushed generously with melted butter!", "wiki": "Qutab"},
    ],
    "CYP": [
        {"name": "Halloumi (Grilled Cypriot Cheese)", "type": "Food", "note": "Cyprus's famous semi-hard sheep-and-goat cheese with a high melting point so it grills to a squeaky golden crust!", "wiki": "Halloumi"},
        {"name": "Souvlaki & Cypriot Meze", "type": "Food", "note": "Charcoal-grilled skewers, creamy dips, and dozens of sharing plates celebrating island hospitality!", "wiki": "Meze"},
    ],
    "CZE": [
        {"name": "Svíčková na Smetaně", "type": "Food", "note": "Czechia's classic braised beef in velvety root-vegetable cream sauce served with fluffy bread dumplings and tart cranberries!", "wiki": "Svíčková"},
        {"name": "Trdelník (Chimney Cake)", "type": "Food", "note": "Sweet spiral dough grilled over hot embers and rolled in cinnamon sugar and crushed walnuts!", "wiki": "Trdelník"},
    ],
    "DEU": [
        {"name": "Brezeln (Bavarian Pretzels)", "type": "Food", "note": "Twisted soft-baked pretzels with a glossy mahogany crust and crunchy coarse salt crystals!", "wiki": "Pretzel"},
        {"name": "Bratwurst", "type": "Food", "note": "Herb-seasoned German grilled sausages served in crisp rolls with tangy mustard across street markets!", "wiki": "Bratwurst"},
        {"name": "Black Forest Cake (Schwarzwälder Kirschtorte)", "type": "Food", "note": "Towering layers of chocolate sponge, whipped cream, sour cherries, and shaved dark chocolate from southwest Germany!", "wiki": "Black Forest gateau"},
    ],
    "DNK": [
        {"name": "Smørrebrød (Open-Faced Rye Sandwiches)", "type": "Food", "note": "Denmark's artistic open-faced dark rye bread layered high with smoked salmon, pickled herring, eggs, and fresh dill!", "wiki": "Smørrebrød"},
        {"name": "Wienerbrød (Danish Pastries)", "type": "Food", "note": "Flaky, buttery laminated pastries swirled with vanilla custard, cardamom, and toasted almonds!", "wiki": "Danish pastry"},
    ],
    "ESP": [
        {"name": "Paella Valenciana", "type": "Food", "note": "Saffron-gold rice cooked in a wide shallow pan over wood fire with seafood or chicken and crispy socarrat crust!", "wiki": "Paella"},
        {"name": "Churros con Chocolate", "type": "Food", "note": "Star-shaped fried dough ridges dusted with sugar and dipped into thick, velvety Spanish hot chocolate!", "wiki": "Churro"},
        {"name": "Tortilla Española (Spanish Potato Omelette)", "type": "Food", "note": "Thick, tender golden omelette layered with slow-cooked olive-oil potatoes and sweet onions—served across Spain!", "wiki": "Spanish omelette"},
    ],
    "EST": [
        {"name": "Mulgikapsad (Estonian Sauerkraut & Pork Stew)", "type": "Food", "note": "Slow-braised tangy sauerkraut simmered with pearl barley and pork—a cozy traditional dish from southern Estonia!", "wiki": "Mulgikapsad"},
        {"name": "Kama (Roasted Grain & Berry Dessert)", "type": "Food", "note": "Estonia's beloved nutty flour of roasted rye, barley, oats, and peas whisked into creamy kefir or yogurt with wild forest berries!", "wiki": "Kama (food)"},
    ],
    "FIN": [
        {"name": "Karjalanpiirakka (Karelian Rice Pies)", "type": "Food", "note": "Crisp hand-crimped rye crusts filled with creamy rice porridge and topped with warm chopped egg butter (munavoi)!", "wiki": "Karelian pasty"},
        {"name": "Lohikeitto (Finnish Creamy Salmon Soup)", "type": "Food", "note": "Comforting Nordic soup brimming with fresh salmon, tender potatoes, sweet leeks, cream, and heaps of fragrant dill!", "wiki": "Lohikeitto"},
    ],
    "FRA": [
        {"name": "French Baguette", "type": "Food", "note": "UNESCO-recognized crisp-crusted, airy artisan loaf baked fresh daily at neighborhood boulangeries across France!", "wiki": "Baguette"},
        {"name": "Croissant", "type": "Food", "note": "Crescent-shaped, honeycomb-layered butter pastry—the flaky star of French breakfasts!", "wiki": "Croissant"},
        {"name": "Crêpes (Sweet & Savory)", "type": "Food", "note": "Paper-thin Breton pancakes folded around melted chocolate, strawberries, or buckwheat-galette cheese and eggs!", "wiki": "Crêpe"},
    ],
    "FRO": [
        {"name": "Skerpikjøt (Wind-Dried Faroese Mutton)", "type": "Food", "note": "Mutton cured naturally for months by salty North Atlantic breezes inside slatted wooden hjallur drying sheds!", "wiki": "Skerpikjøt"},
        {"name": "Ræst (Fermented Faroese Lamb Soup)", "type": "Food", "note": "Deeply savory traditional soup made from wind-fermented Faroese lamb, turnips, and potatoes!", "wiki": "Faroese cuisine"},
    ],
    "GBR": [
        {"name": "Fish and Chips", "type": "Food", "note": "Crispy battered Atlantic cod or haddock served piping hot with thick golden chips and mushy peas!", "wiki": "Fish and chips"},
        {"name": "Sunday Roast & Yorkshire Pudding", "type": "Food", "note": "Britain's classic weekend feast of roast meat, crispy potatoes, gravy, and airy golden Yorkshire pudding popovers!", "wiki": "Sunday roast"},
        {"name": "Afternoon Tea & Scones", "type": "Food", "note": "Warm crumbly scones layered with rich clotted cream and strawberry jam alongside a pot of freshly brewed tea!", "wiki": "Scone"},
    ],
    "GGY": [
        {"name": "Guernsey Gâche (Spiced Fruit Bread)", "type": "Food", "note": "Rich, golden Channel Island sweet bread studded with raisins, sultanas, and candied peel—best toasted with Guernsey butter!", "wiki": "Guernsey Gâche"},
        {"name": "Guernsey Bean Jar", "type": "Food", "note": "Slow-baked earthenware casserole of haricot and butter beans simmered overnight—celebrated every autumn at Guernsey's Viaer Marchi!", "wiki": "Guernsey Bean Jar"},
    ],
    "GIB": [
        {"name": "Calentita (Chickpea Flour Flatbread)", "type": "Food", "note": "Gibraltar's beloved national dish—a crisp-edged, custard-soft baked chickpea pancake inspired by Genoese settlers!", "wiki": "Calentita"},
        {"name": "Rosto (Gibraltarian Pasta Bake)", "type": "Food", "note": "Hearty Sunday feast of penne pasta in rich tomato, mushroom, and herb sauce blended from Mediterranean and British flavors!", "wiki": "Baked ziti"},
    ],
    "GRC": [
        {"name": "Moussaka", "type": "Food", "note": "Layered Mediterranean bake of roasted eggplant, spiced meat sauce, and a thick golden cinnamon-kissed béchamel topping!", "wiki": "Moussaka"},
        {"name": "Souvlaki & Pita Gyros", "type": "Food", "note": "Herb-marinated charcoal skewers wrapped in warm pita with cool cucumber-yogurt tzatziki and ripe tomatoes!", "wiki": "Souvlaki"},
        {"name": "Spanakopita (Spinach & Feta Pie)", "type": "Food", "note": "Crackling layers of olive-oil brushed phyllo pastry stuffed with fresh spinach, dill, and tangy Greek feta cheese!", "wiki": "Spanakopita"},
    ],
    "HRV": [
        {"name": "Štrukli (Zagorski Baked Cheese Pastry)", "type": "Food", "note": "Northern Croatia's beloved pillowy stretched dough filled with fresh cottage cheese and baked bubbling in sweet cream!", "wiki": "Zagorski štrukli"},
        {"name": "Peka (Under-the-Bell Roasted Feast)", "type": "Food", "note": "Adriatic octopus or lamb slow-roasted with potatoes and rosemary beneath a heavy glowing iron bell covered in wood embers!", "wiki": "Peka"},
    ],
    "HUN": [
        {"name": "Gulyás (Hungarian Goulash)", "type": "Food", "note": "Hungary's famous national soup simmered over open fire with tender beef, potatoes, vegetables, and sweet crimson paprika!", "wiki": "Goulash"},
        {"name": "Lángos (Crispy Fried Flatbread)", "type": "Food", "note": "Warm, puffy golden fried dough brushed with garlic oil and piled high with cool sour cream and shredded cheese!", "wiki": "Lángos"},
    ],
    "IMN": [
        {"name": "Manx Kippers (Oak-Smoked Herring)", "type": "Food", "note": "Peel harbor's world-famous whole herring cold-smoked over oak chips in brick smokehouses since the 1880s!", "wiki": "Kipper"},
        {"name": "Manx Queenies (Queen Scallops)", "type": "Food", "note": "Sweet, delicate sea scallops harvested sustainably from the Irish Sea around the Isle of Man—often pan-seared with garlic butter!", "wiki": "Aequipecten opercularis"},
    ],
    "IRL": [
        {"name": "Irish Stew", "type": "Food", "note": "Warming traditional stew of tender lamb, floury potatoes, carrots, and onions simmered slow on rainy Emerald Isle evenings!", "wiki": "Irish stew"},
        {"name": "Irish Soda Bread", "type": "Food", "note": "Crusty quick bread leavened with baking soda and tangy buttermilk, scored with a cross on top before baking!", "wiki": "Soda bread"},
    ],
    "ISL": [
        {"name": "Kjötsúpa (Icelandic Lamb Soup)", "type": "Food", "note": "Steaming broth of free-roaming highland lamb, rutabaga, carrots, and mountain herbs warming explorers after icy winds!", "wiki": "Kjötsúpa"},
        {"name": "Skyr (Creamy Icelandic Cultured Dairy)", "type": "Food", "note": "Thick, protein-rich spoonable dairy eaten in Iceland since Viking times—delicious topped with wild Arctic bilberries!", "wiki": "Skyr"},
    ],
    "ITA": [
        {"name": "Neapolitan Pizza (Pizza Margherita)", "type": "Food", "note": "Wood-fired Naples classic topped with San Marzano tomatoes, fresh buffalo mozzarella, and green basil—honored by UNESCO!", "wiki": "Neapolitan pizza"},
        {"name": "Artisan Pasta (Spaghetti & Lasagna)", "type": "Food", "note": "Hundreds of regional pasta shapes crafted from golden durum wheat and tossed in fresh tomato, pesto, or ragù sauces!", "wiki": "Pasta"},
        {"name": "Italian Gelato", "type": "Food", "note": "Slow-churned, intensely flavorful Italian frozen treat in classic pistachio, stracciatella, and fresh lemon flavors!", "wiki": "Gelato"},
    ],
    "JEY": [
        {"name": "Jersey Royal New Potatoes", "type": "Food", "note": "Nutty, wafer-skinned spring potatoes grown on sunny south-facing Jersey slopes fertilized with sea kelp—famous across Britain!", "wiki": "Jersey Royal"},
        {"name": "Jersey Bean Crock", "type": "Food", "note": "Traditional Norman-island slow-baked earthenware pot of haricot beans and vegetables enjoyed during cozy island gatherings!", "wiki": "Jersey Bean Crock"},
    ],
    "LIE": [
        {"name": "Käsknöpfle (Alpine Cheese Dumplings)", "type": "Food", "note": "Liechtenstein's national dish—soft homemade pasta dumplings layered with sharp melted Alpine cheese, crispy fried onions, and applesauce!", "wiki": "Käsespätzle"},
        {"name": "Ribel (Toasted Alpine Cornmeal)", "type": "Food", "note": "Historic Rhine Valley heritage breakfast made from slow-toasted heirloom cornmeal cooked in butter and served with stewed fruit!", "wiki": "Ribel"},
    ],
    "LTU": [
        {"name": "Šaltibarščiai (Cold Pink Beet Soup)", "type": "Food", "note": "Lithuania's electric-pink summer soup made from grated beets, tangy kefir, crisp cucumber, dill, and boiled egg—served with hot potatoes!", "wiki": "Borscht"},
        {"name": "Cepelinai (Stuffed Potato Dumplings)", "type": "Food", "note": "Lithuania's hearty national dish—giant zeppelin-shaped grated-potato dumplings stuffed with savory meat or curd cheese!", "wiki": "Cepelinai"},
    ],
    "LUX": [
        {"name": "Judd mat Gaardebounen (Smoked Pork & Broad Beans)", "type": "Food", "note": "Luxembourg's unofficial national dish—tender smoked pork collar served with creamy savory broad beans and boiled potatoes!", "wiki": "Judd mat Gaardebounen"},
        {"name": "Gromperekichelcher (Crispy Potato Fritters)", "type": "Food", "note": "Golden spiced potato-and-parsley patties sizzled fresh at Luxembourg's festive markets and served with sweet applesauce!", "wiki": "Gromperekichelcher"},
    ],
    "LVA": [
        {"name": "Rupjmaize (Latvian Dark Rye Bread)", "type": "Food", "note": "Latvia's treasured sourdough dark rye bread scented with caraway seeds and baked on hearth stones—even used in layered rye dessert!", "wiki": "Rupjmaize"},
        {"name": "Pelēkie Zirņi ar Speķi (Grey Peas with Bacon)", "type": "Food", "note": "Latvia's beloved traditional dish of nutty heirloom grey peas tossed with caramelized onions and smoky bacon!", "wiki": "Grey peas"},
    ],
    "MCO": [
        {"name": "Barbagiuan (Crispy Swiss Chard Fritters)", "type": "Food", "note": "Monaco's official national dish—golden fried ravioli pockets stuffed with Swiss chard, ricotta cheese, leeks, and herbs!", "wiki": "Barbagiuan"},
        {"name": "Socca (Wood-Fired Chickpea Crêpe)", "type": "Food", "note": "Crisp, blistered chickpea-flour flatbread baked in copper pans along the Riviera and dusted with cracked black pepper!", "wiki": "Socca"},
    ],
    "MDA": [
        {"name": "Mămăligă (Golden Cornmeal Polenta)", "type": "Food", "note": "Moldova's comforting dome of warm cornmeal sliced with a thread and paired with sheep's cheese (brânză), sour cream, and stew!", "wiki": "Mămăligă"},
        {"name": "Plăcintă (Filled Flaky Pastry)", "type": "Food", "note": "Golden pan-baked Moldovan turnovers stuffed with tangy farmer's cheese, sweet pumpkin, cabbage, or sour cherries!", "wiki": "Plăcintă"},
    ],
    "MKD": [
        {"name": "Tavče Gravče (Clay-Pot Baked Beans)", "type": "Food", "note": "North Macedonia's national dish—creamy Tetovo white beans slow-baked in an earthenware dish with sweet paprika, onions, and mint!", "wiki": "Tavče gravče"},
        {"name": "Ajvar (Roasted Red Pepper Relish)", "type": "Food", "note": "Velvety, smoky autumn spread made from fire-roasted sweet red peppers and eggplant—piled generously onto warm crusty bread!", "wiki": "Ajvar"},
    ],
    "MLT": [
        {"name": "Pastizzi (Flaky Ricotta & Pea Pastries)", "type": "Food", "note": "Malta's favorite diamond-shaped crisp phyllo pockets bursting with warm ricotta cheese or spiced mushy peas!", "wiki": "Pastizz"},
        {"name": "Ftira (Maltese Ring-Shaped Sourdough Sandwich)", "type": "Food", "note": "UNESCO-recognized crusty ring bread rubbed with ripe tomatoes and stuffed with capers, olives, tuna, and fresh herbs!", "wiki": "Ftira"},
    ],
    "MNE": [
        {"name": "Njeguški Pršut (Mountain Smoked Ham)", "type": "Food", "note": "Air-cured beechwood-smoked ham aged in the crisp mountain winds of Njeguši village above Kotor Bay!", "wiki": "Njeguški pršut"},
        {"name": "Kačamak (Creamy Mountain Cornmeal & Cheese)", "type": "Food", "note": "Hearty northern Montenegrin comfort dish of whipped cornmeal, potatoes, and rich melted skorup mountain cheese!", "wiki": "Kačamak"},
    ],
    "NCY": [
        {"name": "Hellim (Grilled Cypriot Cheese)", "type": "Food", "note": "Golden seared sheep-and-goat cheese served warm with sweet watermelon or fresh herbs!", "wiki": "Halloumi"},
        {"name": "Şeftali Kebabı (Herb-Spiced Kebab)", "type": "Food", "note": "Beloved Cypriot charcoal-grilled lamb-and-parsley patties tucked into warm flatbread with crisp salad!", "wiki": "Sheftalia"},
    ],
    "NLD": [
        {"name": "Stroopwafels (Caramel Waffle Cookies)", "type": "Food", "note": "Two paper-thin toasted waffle biscuits glued together with gooey cinnamon-caramel syrup—warmed right on top of a hot mug!", "wiki": "Stroopwafel"},
        {"name": "Gouda & Edam Cheese", "type": "Food", "note": "Iconic wax-coated Dutch cheese wheels aged in historic towns like Gouda and Alkmaar!", "wiki": "Gouda cheese"},
        {"name": "Poffertjes (Fluffy Mini Buckwheat Pancakes)", "type": "Food", "note": "Bite-sized cloud-soft Dutch mini pancakes sizzled in cast-iron dimple pans and snowed with powdered sugar!", "wiki": "Poffertjes"},
    ],
    "NOR": [
        {"name": "Fårikål (Norwegian Lamb & Cabbage Stew)", "type": "Food", "note": "Norway's beloved autumn national dish—tender lamb layered with sweet cabbage and whole black peppercorns, even celebrated on its own national day!", "wiki": "Fårikål"},
        {"name": "Brunost (Caramelized Brown Cheese)", "type": "Food", "note": "Sweet, fudgy Norwegian whey cheese sliced paper-thin with a cheese plane onto crisp waffles and warm bread!", "wiki": "Brunost"},
    ],
    "PMR": [
        {"name": "Borscht (Ruby Beet Soup)", "type": "Food", "note": "Hearty eastern European beet-and-cabbage soup ladled steaming hot with fresh dill and cool sour cream!", "wiki": "Borscht"},
        {"name": "Plăcintă (Filled Golden Pastry)", "type": "Food", "note": "Warm pan-baked layered pies filled with fresh farmer's cheese, potatoes, or sweet orchard cherries!", "wiki": "Plăcintă"},
    ],
    "POL": [
        {"name": "Pierogi (Stuffed Polish Dumplings)", "type": "Food", "note": "Poland's most famous comfort food—half-moon dough pockets stuffed with potato-and-cheese (ruskie), sauerkraut, or sweet summer blueberries!", "wiki": "Pierogi"},
        {"name": "Pączki (Jam-Filled Polish Doughnuts)", "type": "Food", "note": "Fluffy glazed doughnuts burstingly filled with wild rosehip jam—eaten by the millions on Fat Thursday (Tłusty Czwartek)!", "wiki": "Pączki"},
        {"name": "Bigos (Polish Hunter's Stew)", "type": "Food", "note": "Rich, slow-simmered feast of sauerkraut, fresh cabbage, forest mushrooms, and smoky sausage that tastes even better the next day!", "wiki": "Bigos"},
    ],
    "PRT": [
        {"name": "Pastéis de Nata (Portuguese Custard Tarts)", "type": "Food", "note": "Blistered, flaky puff-pastry cups brimming with caramelized vanilla egg custard—first baked by monks in Lisbon's Belém!", "wiki": "Pastel de nata"},
        {"name": "Bacalhau (Salted Atlantic Cod)", "type": "Food", "note": "Portugal's culinary treasure—locals joke there are 365 ways to cook bacalhau, one for every day of the year!", "wiki": "Bacalhau"},
    ],
    "ROU": [
        {"name": "Sarmale (Stuffed Cabbage Rolls)", "type": "Food", "note": "Romania's festive centerpiece—spiced rice and pork rolled inside tangy pickled cabbage leaves and served with golden mămăligă!", "wiki": "Sarma (food)"},
        {"name": "Papanași (Sweet Cheese Doughnuts)", "type": "Food", "note": "Warm fried sweet-cheese doughnuts crowned with thick sour cream and tart blueberry or sour-cherry jam!", "wiki": "Papanași"},
    ],
    "RUS": [
        {"name": "Blini (Russian Crêpe Pancakes)", "type": "Food", "note": "Golden lacy pancakes symbolizing the warm sun during Maslenitsa winter-farewell festivals, topped with jam, honey, or sour cream!", "wiki": "Blini"},
        {"name": "Pelmeni (Siberian Meat Dumplings)", "type": "Food", "note": "Bite-sized ear-shaped dumplings traditionally frozen outdoors in the Siberian snow and boiled fresh in minutes!", "wiki": "Pelmeni"},
    ],
    "SJM": [
        {"name": "Norwegian Vaffel (Heart-Shaped Arctic Waffles)", "type": "Food", "note": "Warm cardamom-scented heart-shaped waffles served with cloudberry jam and brown cheese at Longyearbyen's cozy polar cafés!", "wiki": "Waffle"},
        {"name": "Arctic Char (Fresh Polar Fish)", "type": "Food", "note": "Delicate, vibrant pink cold-water fish prized across the High Arctic and served pan-seared with herbs!", "wiki": "Arctic char"},
    ],
    "SMR": [
        {"name": "Torta Tre Monti (Three Towers Wafer Cake)", "type": "Food", "note": "San Marino's signature dessert—crisp layered chocolate-hazelnut wafer torte named after Mount Titano's three iconic castles!", "wiki": "Torta Tre Monti"},
        {"name": "Piadina Romagnola (Griddled Flatbread)", "type": "Food", "note": "Warm thin flatbread folded around creamy squacquerone cheese, arugula, and savory prosciutto across San Marino and Romagna!", "wiki": "Piadina"},
    ],
    "SRB": [
        {"name": "Pljeskavica (Serbian Spiced Grill Patty)", "type": "Food", "note": "Sizzling charcoal-grilled patty tucked into warm lepinja flatbread with roasted red-pepper ajvar and creamy kajmak!", "wiki": "Pljeskavica"},
        {"name": "Gibanica (Layered Cheese Pastry)", "type": "Food", "note": "Tall, airy multi-layered Serbian phyllo pie baked golden with rich white cheese, eggs, and yogurt!", "wiki": "Gibanica"},
    ],
    "SVK": [
        {"name": "Bryndzové Halušky (Potato Dumplings & Sheep Cheese)", "type": "Food", "note": "Slovakia's beloved national dish—tender little potato dumplings tossed in tangy creamy bryndza sheep cheese and smoky bacon bits!", "wiki": "Bryndzové halušky"},
        {"name": "Trdelník (Skalica Chimney Cake)", "type": "Food", "note": "Historic western Slovak hollow pastry roasted over coals and coated in chopped walnuts and sugar!", "wiki": "Trdelník"},
    ],
    "SVN": [
        {"name": "Potica (Rolled Walnut Holiday Cake)", "type": "Food", "note": "Slovenia's treasured festive spiral yeast bread swirled with sweet ground walnuts, honey, and cinnamon!", "wiki": "Nut roll"},
        {"name": "Kremna Rezina (Bled Cream Cake)", "type": "Food", "note": "Lake Bled's famous tall square of crisp puff pastry sandwiching silky vanilla custard and clouds of whipped cream!", "wiki": "Kremna rezina"},
    ],
    "SWE": [
        {"name": "Köttbullar (Swedish Meatballs)", "type": "Food", "note": "Tender spiced meatballs served with velvety brown gravy, creamy mashed potatoes, and tart red lingonberry jam!", "wiki": "Swedish meatballs"},
        {"name": "Kanelbullar (Swedish Cinnamon-Cardamom Buns)", "type": "Food", "note": "Twisted sweet yeast buns dusted with crunchy pearl sugar—the centerpiece of Sweden's cozy daily 'fika' coffee break!", "wiki": "Cinnamon roll"},
    ],
    "UKR": [
        {"name": "Ukrainian Borscht", "type": "Food", "note": "UNESCO-listed ruby-red beet soup simmered with cabbage, potatoes, and herbs, served with garlic pampushky rolls and sour cream!", "wiki": "Borscht"},
        {"name": "Varenyky (Stuffed Ukrainian Dumplings)", "type": "Food", "note": "Tender crescent dumplings filled with savory mashed potato, cabbage, or juicy sweet sour cherries!", "wiki": "Pierogi"},
    ],
    "VAT": [
        {"name": "Cacio e Pepe (Classic Roman Pasta)", "type": "Food", "note": "Timeless Roman culinary icon enjoyed right around Vatican City—al dente pasta tossed simply with aged Pecorino cheese and cracked black pepper!", "wiki": "Cacio e pepe"},
        {"name": "Italian Espresso & Cornetto", "type": "Food", "note": "Classic morning pairing of flaky apricot-filled Italian pastry and aromatic coffee enjoyed near St. Peter's Square!", "wiki": "Cornetto (pastry)"},
    ],
    "XKX": [
        {"name": "Flija (Layered Sunburst Crêpe Pie)", "type": "Food", "note": "Kosovo's famous celebratory dish—dozens of thin batter rays brushed with cream and slow-baked layer by layer under glowing embers!", "wiki": "Flia"},
        {"name": "Pite & Qebapa", "type": "Food", "note": "Flaky spiral phyllo pies filled with spinach or pumpkin served alongside sizzling grilled qebapa and fresh yogurt!", "wiki": "Börek"},
    ],

    # ==================== AMERICAS (55 inhabited; UMI omitted as uninhabited wildlife refuge) ====================
    "ABW": [
        {"name": "Keshi Yena (Stuffed Gouda Cheese Bake)", "type": "Food", "note": "Aruba's iconic national dish—melted Gouda cheese baked golden around savory spiced chicken, raisins, cashews, and olives!", "wiki": "Keshi yena"},
        {"name": "Pastechi (Crescent Street Pastries)", "type": "Food", "note": "Warm, flaky golden half-moon turnovers filled with melted Gouda cheese or seasoned beef—Aruba's favorite breakfast treat!", "wiki": "Pastechi"},
    ],
    "AIA": [
        {"name": "Grilled Caribbean Crayfish (Spiny Lobster)", "type": "Food", "note": "Anguilla's signature seaside delicacy—fresh reef lobster grilled over coconut husks and brushed with lime-garlic butter!", "wiki": "Panulirus argus"},
        {"name": "Pigeon Peas and Rice with Johnnycakes", "type": "Food", "note": "Fragrant coconut-simmered pigeon peas and rice paired with crisp golden fried Anguillian johnnycakes!", "wiki": "Rice and peas"},
    ],
    "ARG": [
        {"name": "Argentine Asado (Wood-Fired Grill)", "type": "Food", "note": "Argentina's cherished Sunday family gathering grilling cuts slowly over glowing embers with vibrant herb chimichurri sauce!", "wiki": "Asado"},
        {"name": "Empanadas Argentinas", "type": "Food", "note": "Hand-crimped baked or fried golden dough pockets stuffed with spiced beef, olives, sweet corn, or melted cheese!", "wiki": "Empanada"},
        {"name": "Alfajores with Dulce de Leche", "type": "Food", "note": "Melt-in-your-mouth twin butter cookies sandwiching thick caramelized dulce de leche and rolled in coconut or chocolate!", "wiki": "Alfajor"},
    ],
    "ATG": [
        {"name": "Fungee and Pepperpot", "type": "Food", "note": "Antigua and Barbuda's official national dish—silky okra-dotted cornmeal dumplings paired with rich island spinach-and-herb stew!", "wiki": "Cou-cou"},
        {"name": "Ducana (Sweet Potato Dumplings)", "type": "Food", "note": "Grated sweet potato, coconut, and warm cinnamon wrapped in green banana leaves and steamed sweet and tender!", "wiki": "Ducana"},
    ],
    "BES": [
        {"name": "Stoba (Bonaire Slow-Simmered Stew)", "type": "Food", "note": "Comforting Caribbean-Dutch stew simmered with sweet green papaya, goat or beef, and island spices, served with golden funchi!", "wiki": "Goat stew"},
        {"name": "Pastechi (Golden Cheese Turnovers)", "type": "Food", "note": "Crisp half-moon island breakfast pastries stuffed with melted Dutch Gouda cheese or spiced fish!", "wiki": "Pastechi"},
    ],
    "BHS": [
        {"name": "Conch Fritters & Conch Salad", "type": "Food", "note": "The Bahamas' signature seaside treat—fresh queen conch diced with crisp bell peppers, sweet lime, and citrus or fried into golden fritters!", "wiki": "Conch salad"},
        {"name": "Guava Duff", "type": "Food", "note": "Beloved Bahamian swirled tropical guava pastry steamed soft and draped in warm sweet butter sauce!", "wiki": "Guava duff"},
    ],
    "BLM": [
        {"name": "Accras de Morue (Crispy Saltfish Fritters)", "type": "Food", "note": "Light, herb-flecked French-Caribbean salted cod fritters served piping hot with fresh island lime!", "wiki": "Saltfish fritters"},
        {"name": "French-Caribbean Grilled Mahi-Mahi", "type": "Food", "note": "Freshly caught Atlantic mahi-mahi grilled with Creole herbs, tropical mango salsa, and crisp French pastries!", "wiki": "Mahi-mahi"},
    ],
    "BLZ": [
        {"name": "Belizean Rice and Beans with Stew Chicken", "type": "Food", "note": "Belize's beloved everyday classic—red kidney beans and rice simmered in creamy coconut milk with sweet fried plantains and recado-spiced chicken!", "wiki": "Rice and beans"},
        {"name": "Fry Jacks", "type": "Food", "note": "Puffy, golden pillow-shaped fried dough served warm for breakfast with refried beans, eggs, or sweet honey!", "wiki": "Fry jack"},
    ],
    "BMU": [
        {"name": "Bermuda Fish Chowder", "type": "Food", "note": "Bermuda's famous national dish—rich, fragrant local rockfish soup simmered with vegetables and served with spicy sherry-pepper sauce!", "wiki": "Bermuda fish chowder"},
        {"name": "Bermuda Codfish Breakfast", "type": "Food", "note": "Traditional Sunday island breakfast of salted cod, boiled potatoes, sweet banana, creamy avocado, and fresh tomato sauce!", "wiki": "Bacalhau"},
    ],
    "BOL": [
        {"name": "Salteñas (Juicy Baked Bolivian Empanadas)", "type": "Food", "note": "Bolivia's iconic mid-morning snack—golden braided sweet-crust turnovers filled with rich, saucy spiced beef, potatoes, and olives!", "wiki": "Salteña"},
        {"name": "Andean Quinoa Soup (Sopa de Quinua)", "type": "Food", "note": "Warming high-altitude soup crafted from protein-rich heirloom Bolivian royal quinoa and colorful Andean potatoes!", "wiki": "Quinoa"},
    ],
    "BRA": [
        {"name": "Feijoada (Brazilian Black Bean Stew)", "type": "Food", "note": "Brazil's festive national dish—rich slow-simmered black bean stew served with fluffy rice, toasted cassava farofa, and fresh orange slices!", "wiki": "Feijoada"},
        {"name": "Pão de Queijo (Brazilian Cheese Bread)", "type": "Food", "note": "Irresistibly chewy, crisp-shelled baked tapioca-and-cheese puffs from Minas Gerais—naturally gluten-free!", "wiki": "Pão de queijo"},
        {"name": "Açaí na Tigela (Amazonian Açaí Bowl)", "type": "Food", "note": "Chilled deep-purple Amazonian superfruit smoothie bowl crowned with crunchy granola and sweet sliced bananas!", "wiki": "Açaí na tigela"},
    ],
    "BRB": [
        {"name": "Cou-Cou and Flying Fish", "type": "Food", "note": "Barbados's official national dish—silky cornmeal-and-okra cou-cou served with tender steamed flying fish in zesty Bajan herb gravy!", "wiki": "Cou-cou"},
        {"name": "Bajan Macaroni Pie", "type": "Food", "note": "Golden baked casserole of tube pasta, sharp cheddar, mustard, and warm Caribbean spices sliced into hearty squares!", "wiki": "Macaroni pie"},
    ],
    "CAN": [
        {"name": "Poutine", "type": "Food", "note": "Québec's iconic comfort food—crispy golden fries topped with squeaky fresh cheese curds and steaming rich brown gravy!", "wiki": "Poutine"},
        {"name": "Pure Canadian Maple Syrup", "type": "Food", "note": "Tapped every spring from sugar maple trees—Québec produces over 70% of the world's maple syrup, even poured on snow as maple taffy!", "wiki": "Maple syrup"},
        {"name": "Nanaimo Bars", "type": "Food", "note": "Beloved British Columbia no-bake three-layer dessert of chocolate-coconut crumb, creamy vanilla custard, and glossy dark chocolate!", "wiki": "Nanaimo bar"},
    ],
    "CHL": [
        {"name": "Empanadas de Pino", "type": "Food", "note": "Large golden baked Chilean turnovers stuffed with savory cumin-spiced beef, sweet onions, egg, and black olive!", "wiki": "Empanada"},
        {"name": "Pastel de Choclo (Sweet Corn Casserole)", "type": "Food", "note": "Beloved summer comfort bake with a caramelized golden sweet-corn crust over savory chicken and spiced beef!", "wiki": "Pastel de choclo"},
    ],
    "COL": [
        {"name": "Colombian Arepas", "type": "Food", "note": "Griddled golden cornmeal cakes stuffed with stretchy melted cheese—eaten warm for breakfast across every region of Colombia!", "wiki": "Arepa"},
        {"name": "Bandeja Paisa", "type": "Food", "note": "Antioquia's grand sharing platter loaded with red beans, rice, sweet fried plantain, creamy avocado, arepa, and crispy toppings!", "wiki": "Bandeja paisa"},
    ],
    "CRI": [
        {"name": "Gallo Pinto ('Spotted Rooster')", "type": "Food", "note": "Costa Rica's cherished daily breakfast—fluffy rice and black beans pan-tossed with sweet bell pepper, cilantro, and tangy Salsa Lizano!", "wiki": "Gallo pinto"},
        {"name": "Casado (Traditional Costa Rican Plate)", "type": "Food", "note": "Balanced lunchtime favorite pairing rice, black beans, sweet caramelized plantains, fresh cabbage salad, and grilled fish or chicken!", "wiki": "Casado"},
    ],
    "CUB": [
        {"name": "Ropa Vieja (Shredded Beef Stew)", "type": "Food", "note": "Cuba's colorful national dish—tender slow-braised beef ribbons simmered in fragrant tomato, bell pepper, garlic, and cumin sauce!", "wiki": "Ropa vieja"},
        {"name": "Tostones (Twice-Fried Crisp Plantains)", "type": "Food", "note": "Green plantain coins smashed flat and fried until crunchy golden, served warm with garlicky citrus mojo dip!", "wiki": "Tostones"},
    ],
    "CUW": [
        {"name": "Keshi Yena (Stuffed Edam Cheese Casserole)", "type": "Food", "note": "Curaçao's celebrated national specialty—a round of Dutch cheese hollowed and baked bubbling with spiced chicken, capers, and olives!", "wiki": "Keshi yena"},
        {"name": "Funchi & Stoba (Cornmeal & Island Stew)", "type": "Food", "note": "Warm golden cornmeal polenta served alongside rich slow-cooked Curaçaoan stew and sweet fried plantains!", "wiki": "Polenta"},
    ],
    "CYM": [
        {"name": "Cayman-Style Fresh Snapper", "type": "Food", "note": "Reef-caught snapper pan-seared and blanketed in sweet caramelized onions, colorful bell peppers, and zesty island spices!", "wiki": "Red snapper (fish)"},
        {"name": "Heavy Cake (Cassava Pudding)", "type": "Food", "note": "Traditional Caymanian celebration dessert baked dense and fudgy with grated cassava, fresh coconut milk, brown sugar, and nutmeg!", "wiki": "Cassava cake"},
    ],
    "DMA": [
        {"name": "Callaloo Soup (Dasheen Leaf Stew)", "type": "Food", "note": "Dominica's vibrant emerald soup simmered from tender taro leaves, creamy coconut milk, okra, and island herbs!", "wiki": "Callaloo"},
        {"name": "Sancoche (Island Provision & Dumpling Soup)", "type": "Food", "note": "Hearty Nature Island one-pot soup loaded with yams, breadfruit, plantains, and fluffy flour dumplings!", "wiki": "Sancocho"},
    ],
    "DOM": [
        {"name": "La Bandera Dominicana ('The Flag')", "type": "Food", "note": "The Dominican Republic's iconic daily lunch—steamed white rice, savory stewed red beans, braised meat, avocado, and crisp tostones!", "wiki": "Dominican Republic cuisine"},
        {"name": "Mangú (Mashed Plantains with Red Onions)", "type": "Food", "note": "Creamy whipped boiled green plantains crowned with tangy pickled red onions—the heart of a classic Dominican breakfast!", "wiki": "Mangú"},
    ],
    "ECU": [
        {"name": "Ecuadorian Shrimp Ceviche", "type": "Food", "note": "Chilled Pacific shrimp cured in zesty lime and sweet orange-tomato broth—uniquely served with crunchy toasted corn (cancha) and popcorn!", "wiki": "Ceviche"},
        {"name": "Locro de Papa (Andean Potato & Cheese Soup)", "type": "Food", "note": "Quito's velvety golden potato-and-cheese soup crowned with creamy avocado slices and fresh cilantro!", "wiki": "Locro"},
    ],
    "FLK": [
        {"name": "Falkland Islands Roast Lamb", "type": "Food", "note": "Naturally grass-fed South Atlantic island lamb roasted golden with root vegetables—a proud staple of Falklands farm life!", "wiki": "Roast lamb"},
        {"name": "Diddle-Dee Berry Jam & Scones", "type": "Food", "note": "Bright red wild Falklands diddle-dee berries simmered into tart homemade jam and spread on warm tea scones!", "wiki": "Scone"},
    ],
    "GLP": [
        {"name": "Bokits (Crispy Stuffed Guadeloupe Sandwiches)", "type": "Food", "note": "Guadeloupe's beloved street food—golden fried bread puffed light and stuffed with spiced saltfish, chicken, crisp lettuce, and spicy sauce!", "wiki": "Bokit"},
        {"name": "Colombo de Poulet (Creole Curry)", "type": "Food", "note": "Fragrant slow-simmered chicken and vegetable stew spiced with toasted Guadeloupean colombo curry powder and fresh lime!", "wiki": "Colombo (seasoning)"},
    ],
    "GRD": [
        {"name": "Oil Down (Grenada's National One-Pot Feast)", "type": "Food", "note": "Breadfruit, callaloo leaves, dumplings, and spiced meat slow-simmered together in golden turmeric-tinted coconut milk!", "wiki": "Oil down"},
        {"name": "Nutmeg Ice Cream (Spice Isle Treat)", "type": "Food", "note": "Creamy tropical ice cream infused with freshly grated Grenadian nutmeg—grown right on the 'Island of Spice!'", "wiki": "Nutmeg"},
    ],
    "GRL": [
        {"name": "Suaasat (Traditional Greenlandic Soup)", "type": "Food", "note": "Greenland's warming national soup simmered with local Arctic meat or fish, barley, potatoes, and sweet onions!", "wiki": "Suaasat"},
        {"name": "Fresh Greenlandic Cold-Water Shrimp", "type": "Food", "note": "Sweet pink prawns caught straight from icy North Atlantic fjords and enjoyed fresh on crusty bread with lemon!", "wiki": "Pandalus borealis"},
    ],
    "GTM": [
        {"name": "Pepián de Pollo (Maya-Spanish Spice Stew)", "type": "Food", "note": "Guatemala's celebrated national dish—rich roasted pumpkin-seed, sesame, and mild chili sauce simmered with chicken and warm corn tortillas!", "wiki": "Pepián"},
        {"name": "Kak'ik (Q'eqchi' Maya Turkey Soup)", "type": "Food", "note": "Bright crimson heritage turkey soup seasoned with achiote, coriander, and warm mountain spices!", "wiki": "Kak'ik"},
    ],
    "GUF": [
        {"name": "Bouillon d'Awara (Easter Palm-Fruit Stew)", "type": "Food", "note": "French Guiana's legendary slow-simmered stew made from golden Amazonian awara palm fruit, smoked fish, and vegetables!", "wiki": "Bouillon d'awara"},
        {"name": "Poulet Boucané (Smoked Creole Chicken)", "type": "Food", "note": "Juicy chicken marinated in lime and herbs, slow-smoked over sugarcane embers and served with fragrant rice and beans!", "wiki": "Barbecue chicken"},
    ],
    "GUY": [
        {"name": "Guyanese Pepperpot", "type": "Food", "note": "Guyana's national Christmas dish—rich dark stew flavored with Indigenous cassava-root cassareep, cinnamon, and orange peel!", "wiki": "Guyanese pepperpot"},
        {"name": "Cook-Up Rice", "type": "Food", "note": "Beloved one-pot rice cooked in creamy coconut milk with black-eyed peas, thyme, and sweet fried plantains!", "wiki": "Rice and peas"},
    ],
    "HND": [
        {"name": "Baleadas (Warm Flour Tortilla Wraps)", "type": "Food", "note": "Honduras's favorite everyday dish—thick hand-griddled flour tortillas folded around creamy refried red beans, tangy mantequilla cream, and crumbled cheese!", "wiki": "Baleada"},
        {"name": "Sopa de Caracol (Coconut Conch Soup)", "type": "Food", "note": "Fragrant Garifuna-Honduran Caribbean soup brimming with conch, cassava, green plantains, cilantro, and creamy coconut milk!", "wiki": "Sopa de caracol"},
    ],
    "HTI": [
        {"name": "Soup Joumou (Freedom Squash Soup)", "type": "Food", "note": "UNESCO-honored golden pumpkin-and-pasta soup cooked every January 1st to celebrate Haiti's 1804 independence!", "wiki": "Soup joumou"},
        {"name": "Griot with Pikliz & Diri ak Pwa", "type": "Food", "note": "Citrus-marinated crispy pork paired with zesty pickled cabbage slaw (pikliz) and fragrant Haitian rice and beans!", "wiki": "Griot (food)"},
    ],
    "JAM": [
        {"name": "Ackee and Saltfish", "type": "Food", "note": "Jamaica's vibrant official national dish—creamy golden ackee fruit sautéed with salted cod, sweet bell peppers, thyme, and fried dumplings!", "wiki": "Ackee and saltfish"},
        {"name": "Jamaican Jerk Chicken", "type": "Food", "note": "Smoky pimento-wood grilled chicken spiced with fragrant allspice, scallions, thyme, and fiery Scotch bonnet pepper!", "wiki": "Jerk (cooking)"},
        {"name": "Jamaican Beef Patty", "type": "Food", "note": "Flaky turmeric-gold pastry half-moon packed with savory seasoned beef—Jamaica's iconic grab-and-go snack!", "wiki": "Jamaican patty"},
    ],
    "KNA": [
        {"name": "Stewed Saltfish with Spicy Plantains & Coconut Dumplings", "type": "Food", "note": "Saint Kitts and Nevis's official national dish—flaked cod simmered in tangy tomato-herb sauce alongside sweet plantains and fluffy dumplings!", "wiki": "Breadfruit"},
        {"name": "Goat Water (Island Spiced Stew)", "type": "Food", "note": "Rich, aromatic clove-and-thyme Kittitian stew served steaming hot with crusty island bread at community festivals!", "wiki": "Goat water"},
    ],
    "LCA": [
        {"name": "Green Fig and Saltfish", "type": "Food", "note": "Saint Lucia's national dish—tender boiled green bananas ('figs') tossed with savory flaked salted cod, sweet peppers, and fresh island herbs!", "wiki": "Green fig and saltfish"},
        {"name": "Bouyon (Hearty Saint Lucian Soup)", "type": "Food", "note": "Comforting red-bean soup brimming with dasheen, yams, plantains, and chewy hand-rolled flour dumplings!", "wiki": "Sancocho"},
    ],
    "MAF": [
        {"name": "Johnny Cakes & Fresh Island Seafood", "type": "Food", "note": "Golden puffed Saint-Martin cornmeal biscuits served warm alongside grilled Caribbean snapper and fragrant Creole sauces!", "wiki": "Johnnycake"},
        {"name": "French-Caribbean Lobster & Plantains", "type": "Food", "note": "Grand Case's famous beachside 'lolos' grill fresh spiny lobster, ribs, and sweet plantains right over open drums!", "wiki": "Tostones"},
    ],
    "MEX": [
        {"name": "Tacos al Pastor & Street Tacos", "type": "Food", "note": "Warm nixtamalized corn tortillas piled with tender grilled fillings, crisp cilantro, onion, and a squeeze of fresh lime!", "wiki": "Taco"},
        {"name": "Mole Poblano", "type": "Food", "note": "Puebla's celebratory velvety sauce blending roasted mild chilies, warm spices, nuts, and a hint of Mexican dark chocolate!", "wiki": "Mole (sauce)"},
        {"name": "Pozole (Hominy Celebration Soup)", "type": "Food", "note": "Festive Aztec-heritage stew of plump nixtamalized hominy corn topped with crunchy radishes, shredded cabbage, oregano, and lime!", "wiki": "Pozole"},
    ],
    "MSR": [
        {"name": "Goat Water (Montserrat's National Dish)", "type": "Food", "note": "Deeply flavorful spiced stew scented with island cloves, thyme, and breadfruit—celebrated at every Montserrat festival!", "wiki": "Goat water"},
        {"name": "Duckna (Sweet Potato Leaf Dumplings)", "type": "Food", "note": "Sweet grated island potato, fresh coconut, and warm cinnamon steamed inside green sea-grape or banana leaves!", "wiki": "Ducana"},
    ],
    "MTQ": [
        {"name": "Colombo de Poulet (Martinican Curry)", "type": "Food", "note": "Fragrant golden curry brought by Indian heritage cooks and blended with Caribbean thyme, lime, and sweet island vegetables!", "wiki": "Colombo (seasoning)"},
        {"name": "Accras de Morue (Crisp Cod Fritters)", "type": "Food", "note": "Puffy golden salted-cod fritters seasoned with chives and parsley—Martinique's favorite seaside appetizer!", "wiki": "Saltfish fritters"},
    ],
    "NIC": [
        {"name": "Gallo Pinto (Nicaraguan Rice & Red Beans)", "type": "Food", "note": "Nicaragua's comforting everyday staple of fluffy white rice pan-fried with savory red silk beans and sweet onions!", "wiki": "Gallo pinto"},
        {"name": "Nacatamales (Banana-Leaf Corn Tamales)", "type": "Food", "note": "Generous weekend parcels of seasoned masa dough, rice, potatoes, and sweet mint steamed inside aromatic green plantain leaves!", "wiki": "Nacatamal"},
    ],
    "PAN": [
        {"name": "Sancocho de Gallina (Panamanian Chicken Soup)", "type": "Food", "note": "Panama's beloved national soup simmered with velvety yam (ñame), corn on the cob, and fragrant culantro herbs!", "wiki": "Sancocho"},
        {"name": "Patacones con Ceviche", "type": "Food", "note": "Crunchy twice-fried green plantain discs paired with zesty lime-cured Pacific sea bass ceviche!", "wiki": "Tostones"},
    ],
    "PER": [
        {"name": "Peruvian Ceviche", "type": "Food", "note": "UNESCO-honored national dish of fresh ocean fish cured in tangy lime juice ('leche de tigre') with sweet potato and giant Andean choclo corn!", "wiki": "Ceviche"},
        {"name": "Lomo Saltado (Andean-Cantonese Stir-Fry)", "type": "Food", "note": "Sizzling wok-seared beef, ripe tomatoes, red onion, soy sauce, and crispy golden fries served over fluffy rice!", "wiki": "Lomo saltado"},
    ],
    "PRI": [
        {"name": "Mofongo (Garlicky Mashed Plantain)", "type": "Food", "note": "Puerto Rico's signature dish—golden fried green plantains mashed in a wooden pilón mortar with roasted garlic, olive oil, and savory broth!", "wiki": "Mofongo"},
        {"name": "Arroz con Gandules (Festive Rice & Pigeon Peas)", "type": "Food", "note": "Fragrant achiote-gold rice simmered with pigeon peas, olives, and aromatic sofrito—the centerpiece of Puerto Rican celebrations!", "wiki": "Arroz con gandules"},
    ],
    "PRY": [
        {"name": "Sopa Paraguaya (Savory Cornbread)", "type": "Food", "note": "Despite its name ('Paraguayan soup'), it's actually a rich, golden baked cornbread packed with sweet onions and melted Paraguay cheese!", "wiki": "Sopa paraguaya"},
        {"name": "Chipa (Warm Cassava Cheese Rings)", "type": "Food", "note": "Chewy, ring-shaped cassava-flour and anise-seed cheese rolls carried in baskets by street vendors across Asunción!", "wiki": "Chipa"},
    ],
    "SLV": [
        {"name": "Pupusas (Stuffed Griddle Corn Cakes)", "type": "Food", "note": "El Salvador's beloved official national dish—thick hand-patted corn masa cakes filled with melted quesillo cheese and beans, topped with tangy curtido slaw!", "wiki": "Pupusa"},
        {"name": "Yuca Frita con Curtido", "type": "Food", "note": "Crisp golden cassava fries piled high with crunchy pickled cabbage slaw and fresh tomato salsa!", "wiki": "Fried yuca"},
    ],
    "SPM": [
        {"name": "North Atlantic Snow Crab & Scallops", "type": "Food", "note": "Sweet cold-water snow crab and sea scallops landed daily in Saint-Pierre harbor and cooked with classic French butter sauces!", "wiki": "Chionoecetes"},
        {"name": "Fresh French Croissants & Baguettes", "type": "Food", "note": "Authentic French boulangeries right off Canada's coast bake crisp croissants and rustic loaves every morning!", "wiki": "Croissant"},
    ],
    "SUR": [
        {"name": "Pom (Festive Root-Vegetable Casserole)", "type": "Food", "note": "Suriname's beloved celebration bake made from grated golden tayer root, citrus juice, and spiced chicken—a jewel of Creole-Jewish heritage!", "wiki": "Pom (dish)"},
        {"name": "Surinamese Roti", "type": "Food", "note": "Soft split-pea-stuffed flatbreads wrapped around fragrant curried potatoes, yardlong beans, and tender chicken!", "wiki": "Roti"},
    ],
    "SXM": [
        {"name": "Conch and Dumplings", "type": "Food", "note": "Sint Maarten's hearty local favorite—tender braised queen conch in aromatic island gravy served with fluffy boiled dumplings!", "wiki": "Conch"},
        {"name": "Guavaberry Tarts & Island Johnnycakes", "type": "Food", "note": "Sweet-tart wild hillside guavaberry pastries and crisp fried johnnycakes celebrated across Philipsburg!", "wiki": "Johnnycake"},
    ],
    "TCA": [
        {"name": "Cracked Conch & Conch Salad", "type": "Food", "note": "Turks and Caicos's iconic seafood specialty—tenderized fresh queen conch served crisp golden or tossed raw with lime, mango, and peppers!", "wiki": "Conch salad"},
        {"name": "Peas and Grits", "type": "Food", "note": "Traditional island comfort dish of creamy hominy grits simmered with pigeon peas, smoked fish, and fresh island herbs!", "wiki": "Grits"},
    ],
    "TTO": [
        {"name": "Doubles (Curried Chickpea Street Sandwich)", "type": "Food", "note": "Trinidad and Tobago's irresistible national street food—two soft golden bara flatbreads sandwiching spiced channa chickpeas and tangy tamarind chutney!", "wiki": "Doubles (food)"},
        {"name": "Bake and Shark", "type": "Food", "note": "Maracas Bay's famous beachside puffed fried bread stuffed with crisp seasoned fish, pineapple, cilantro chadon beni sauce, and garlic!", "wiki": "Bake and shark"},
    ],
    "URY": [
        {"name": "Chivito (Uruguayan Steak Sandwich)", "type": "Food", "note": "Uruguay's towering national sandwich stacked with tender grilled beef, melted mozzarella, tomatoes, olives, fried egg, and crisp fries!", "wiki": "Chivito (sandwich)"},
        {"name": "Asado con Cuero & Yerba Mate", "type": "Food", "note": "Slow wood-fired Uruguayan barbecue enjoyed alongside warm herbal yerba mate sipped from a gourd through a metal bombilla straw!", "wiki": "Mate (drink)"},
    ],
    "USA": [
        {"name": "American Regional Barbecue", "type": "Food", "note": "Low-and-slow hickory, oak, or mesquite wood-smoked brisket and ribs with beloved regional sauces from Texas, Kansas City, and the Carolinas!", "wiki": "Barbecue in the United States"},
        {"name": "Classic American Apple Pie", "type": "Food", "note": "Flaky lattice-crust orchard apple pie spiced with cinnamon and nutmeg—often served warm 'à la mode' with vanilla ice cream!", "wiki": "Apple pie"},
        {"name": "New England Clam Chowder & Gumbo", "type": "Food", "note": "Regional American soup classics—from creamy Atlantic clam chowder to rich Louisiana okra-and-spice gumbo!", "wiki": "Clam chowder"},
    ],
    "VCT": [
        {"name": "Roasted Breadfruit and Fried Jackfish", "type": "Food", "note": "Saint Vincent and the Grenadines' official national dish—fire-roasted smoky breadfruit paired with crisp lime-seasoned jackfish!", "wiki": "Breadfruit"},
        {"name": "Madongo Dumplings (Arrowroot Fritters)", "type": "Food", "note": "Unique Vincentian sweet-spiced dumplings crafted from native arrowroot starch, fresh coconut, and nutmeg!", "wiki": "Arrowroot"},
    ],
    "VEN": [
        {"name": "Pabellón Criollo", "type": "Food", "note": "Venezuela's colorful national platter combining savory shredded beef, glossy black beans, white rice, and sweet caramelized plantains!", "wiki": "Pabellón criollo"},
        {"name": "Arepas Rellenas (Stuffed Corn Pockets)", "type": "Food", "note": "Crisp-outside, fluffy-inside white corn cakes split open and stuffed with avocado chicken salad (Reina Pepiada) or melted cheese!", "wiki": "Arepa"},
    ],
    "VGB": [
        {"name": "Fish and Fungi (Cornmeal & Okra)", "type": "Food", "note": "The British Virgin Islands' official national dish—freshly caught boiled or grilled reef fish served with golden okra-studded cornmeal fungi!", "wiki": "Cou-cou"},
        {"name": "Caribbean Roti & Johnnycakes", "type": "Food", "note": "Flaky curried roti wraps and crisp golden johnnycakes enjoyed at breezy Tortola and Virgin Gorda beach stands!", "wiki": "Roti"},
    ],
    "VIR": [
        {"name": "Kallaloo (Virgin Islands Greens Stew)", "type": "Food", "note": "Rich emerald stew of leafy greens, okra, fresh seafood, and island herbs served warm with golden fungi dumplings!", "wiki": "Callaloo"},
        {"name": "Pâtés (Golden Half-Moon Turnovers)", "type": "Food", "note": "Crisp fried Virgin Islands street pastries stuffed with spiced saltfish, beef, chicken, or veggies!", "wiki": "Empanada"},
    ],
}
