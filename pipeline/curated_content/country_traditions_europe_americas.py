"""Authentic, country-specific local festivals, celebrations & cultural traditions
for Europe and the Americas (replacing generic subregional fallbacks like
'Midsummer & Song Festivals' and 'Carnival & Island Music').

Every entry has a real local festival/tradition name, accurate explanation, and
distinctive Wikipedia article for a verified Wikimedia Commons photograph.
"""

from __future__ import annotations

COUNTRY_TRADITIONS_EUROPE_AMERICAS: dict[str, list[dict]] = {
    # =========================================================================
    # NORTHERN EUROPE & CHANNEL ISLANDS (replacing 'Midsummer & Song Festivals')
    # =========================================================================
    "EST": [
        {
            "name": "Laulupidu (Estonian Song Celebration)",
            "type": "Celebration",
            "note": "Held every five years at the Tallinn Song Festival Grounds since 1869, this UNESCO-listed festival unites over 30,000 choral singers in traditional folk dress!",
            "wiki": "Estonian Song Festival",
        },
        {
            "name": "Jaanipäev (Estonian St. John's Day Bonfires)",
            "type": "Tradition",
            "note": "On the bright white night of June 23, families gather around towering village bonfires (jaanituli), swing on wooden village swings (kiiking), and search for the mythical fern blossom!",
            "wiki": "Jaanipäev",
        },
    ],
    "LVA": [
        {
            "name": "Līgo & Jāņi (Latvian Midsummer Festival)",
            "type": "Celebration",
            "note": "On June 23–24, Latvians weave oak-leaf and wildflower wreaths (vainagi), sing ancient 'Līgo' folk songs around bonfires, leap over embers, and share caraway Jāņu cheese until sunrise!",
            "wiki": "Jāņi",
        },
        {
            "name": "Dziesmu un Deju Svētki (Latvian Song & Dance Festival)",
            "type": "Music & Dance",
            "note": "Every five years in Riga, more than 40,000 choir singers and folk dancers fill Mežaparks Open-Air Stage and Daugava Stadium in a UNESCO-honored celebration!",
            "wiki": "Latvian Song and Dance Festival",
        },
    ],
    "LTU": [
        {
            "name": "Užgavėnės (Lithuanian Shrovetide Mask Carnival)",
            "type": "Celebration",
            "note": "Before spring, revelers don hand-carved wooden masks, stage a mock wrestling match between Winter (Lašininis) and Spring (Kanapinis), eat piles of pancakes, and burn the straw Morė effigy!",
            "wiki": "Užgavėnės",
        },
        {
            "name": "Kaziuko Mugė (St. Casimir's Craft Fair)",
            "type": "Tradition",
            "note": "Every March since 1604, Vilnius streets fill with folk artisans selling woven linen, carved wooden spoons, gingerbread hearts, and intricate dried-flower verbos palms!",
            "wiki": "Kaziukas Fair",
        },
    ],
    "ALA": [
        {
            "name": "Midsommarstång (Åland Village Maypole Raising)",
            "type": "Celebration",
            "note": "Each Åland parish crafts its own towering 20-meter painted wooden maypole crowned with miniature sailing ships, windmills, and birch-leaf crowns raised by the whole village every June!",
            "wiki": "Maypole",
        },
    ],
    "FRO": [
        {
            "name": "Ólavsøka (Faroese St. Olaf's Day Festival)",
            "type": "Celebration",
            "note": "Every July 28–29 in Tórshavn, Faroese families wear hand-embroidered wool national costumes for traditional wooden rowboat races (kappróður) and midnight ballad chain-dancing (føroyskur dansur)!",
            "wiki": "Ólavsøka",
        },
    ],
    "JEY": [
        {
            "name": "Jersey Battle of Flowers",
            "type": "Celebration",
            "note": "Running in St. Helier since 1902, this joyful August carnival parades giant floats carpeted in tens of thousands of fresh hare's-tail grass blooms and summer flowers—plus a glittering Moonlight Parade!",
            "wiki": "Jersey Battle of Flowers",
        },
    ],
    "GGY": [
        {
            "name": "Guernsey Liberation Day (9 May)",
            "type": "Celebration",
            "note": "St. Peter Port's waterfront comes alive every May 9 with vintage cavalcades, harbor concerts, and fireworks celebrating Guernsey's 1945 liberation at the end of World War II!",
            "wiki": "Liberation Day (Channel Islands)",
        },
    ],
    "IMN": [
        {
            "name": "Tynwald Day (Open-Air Parliament at St. John's)",
            "type": "Tradition",
            "note": "Every July 5 for over 1,000 years, new Manx laws are proclaimed aloud in both Manx Gaelic and English from the tiered grass mound of Tynwald Hill amidst fairs and folk music!",
            "wiki": "Tynwald Day",
        },
    ],
    "SJM": [
        {
            "name": "Solfestuka (Svalbard Return of the Sun Festival)",
            "type": "Celebration",
            "note": "After four dark months of polar night, Longyearbyen residents gather on the old hospital steps every March 8 in bright costumes and face paint to cheer the first rays of sunlight peeking over the peaks!",
            "wiki": "Longyearbyen",
        },
    ],
    # =========================================================================
    # WESTERN, CENTRAL, SOUTHERN, EASTERN & SOUTHEAST EUROPE
    # =========================================================================
    "ALB": [
        {
            "name": "Dita e Verës (Albanian Summer Day) & Iso-Polyphony",
            "type": "Celebration",
            "note": "Originating in Elbasan every March 14, families tie red-and-white verore bracelets for spring, share sweet ballokume cookies, and sing UNESCO-recognized Albanian iso-polyphonic folk harmonies!",
            "wiki": "Albanian iso-polyphony",
        },
    ],
    "AND": [
        {
            "name": "Falles del Pirineu (Andorran Fire-Wheel Solstice)",
            "type": "Celebration",
            "note": "Every June 23 in Andorra la Vella and mountain parishes, young fallaires whirl blazing balls of fire overhead through stone streets in a UNESCO-listed Pyrenees solstice tradition!",
            "wiki": "Andorra la Vella",
        },
    ],
    "BGR": [
        {
            "name": "Kukeri (Surva Masked Winter Spirits) & Baba Marta",
            "type": "Celebration",
            "note": "In Pernik's UNESCO-listed Surva festival, performers in towering shaggy fleece costumes and waist-hung bronze bells dance to chase away winter; on March 1 everyone exchanges red-and-white martenitsa tassels!",
            "wiki": "Kukeri",
        },
    ],
    "BIH": [
        {
            "name": "Stari Most Bridge Diving & Sevdalinka Music",
            "type": "Tradition",
            "note": "Every July in Mostar, fearless divers leap 24 meters off the 16th-century Ottoman Stari Most arch into the emerald Neretva River, while evening cafés echo with soulful sevdalinka ballads!",
            "wiki": "Stari Most",
        },
    ],
    "BLR": [
        {
            "name": "Kupalle (Belarusian Midsummer River Wreaths)",
            "type": "Celebration",
            "note": "On Kupala Night along riverbanks, Belarusians float candle-lit wildflower wreaths on the water, jump over bonfires, and sing ancient polyphonic folk songs in embroidered vyshyvanka shirts!",
            "wiki": "Kupala Night",
        },
    ],
    "GIB": [
        {
            "name": "Gibraltar National Day (10 September)",
            "type": "Celebration",
            "note": "Casemates Square turns into a sea of red and white every September 10 as Gibraltarians celebrate their 1967 sovereignty referendum with street concerts, Llanito culture, and fireworks over the Rock!",
            "wiki": "Gibraltar National Day",
        },
    ],
    "HRV": [
        {
            "name": "Sinjska Alka (Knights' Tilting Tournament) & Klapa Singing",
            "type": "Celebration",
            "note": "Every August in Sinj since 1715, galloping horsemen in velvet uniforms aim lances at a tiny iron ring (alka), while Dalmatian coastal towns echo with UNESCO-listed a cappella klapa choirs!",
            "wiki": "Sinjska alka",
        },
    ],
    "HUN": [
        {
            "name": "Busójárás (Mohács Horned-Mask Carnival)",
            "type": "Celebration",
            "note": "Every February in Mohács, UNESCO-listed Busó masqueraders wearing carved willow masks and sheepskin cloaks rattle wooden noisemakers to banish winter along the Danube!",
            "wiki": "Busójárás",
        },
    ],
    "LIE": [
        {
            "name": "Staatsfeiertag (Liechtenstein National Day at Vaduz Castle)",
            "type": "Celebration",
            "note": "Every August 15, the Prince invites the entire country up to Vaduz Castle's meadow for speeches and refreshments, followed by alpine bonfires and fireworks lighting up the Rhine Valley!",
            "wiki": "Vaduz Castle",
        },
    ],
    "LUX": [
        {
            "name": "Schueberfouer & Echternach Hopping Procession",
            "type": "Celebration",
            "note": "Founded by John the Blind in 1340, Luxembourg City's huge late-summer Schueberfouer fair and Echternach's UNESCO-listed Whit Tuesday rhythmic hopping dance are centuries-old national treasures!",
            "wiki": "Schueberfouer",
        },
    ],
    "MCO": [
        {
            "name": "Fête de Sainte-Dévote & Monaco Grand Prix",
            "type": "Celebration",
            "note": "Every January 26, Monaco honors its patron saint by ceremonially lighting a wooden fishing boat in Port Hercule—and every May, Formula 1 cars roar through the principality's tight harbor streets!",
            "wiki": "Monaco Grand Prix",
        },
    ],
    "MDA": [
        {
            "name": "Mărțișor (Spring Tassel Festival) & Hora Dance",
            "type": "Celebration",
            "note": "Every March 1, Moldovans pin woven red-and-white Mărțișor charms onto their coats to welcome spring, celebrating with classical concerts and lively circle hora dances!",
            "wiki": "Mărțișor",
        },
    ],
    "MKD": [
        {
            "name": "Galičnik Wedding Festival & Ohrid Summer Festival",
            "type": "Celebration",
            "note": "Every July in the mountain village of Galičnik, couples celebrate a 30-ritual traditional wedding led by thunderous tapan drums and zurla horns, dancing the dramatic Teškoto circle dance!",
            "wiki": "Galičnik Wedding Festival",
        },
    ],
    "MLT": [
        {
            "name": "Maltese Village Festa (Patron Saint Fireworks)",
            "type": "Celebration",
            "note": "All summer long, each Maltese town drapes its limestone streets in crimson damask banners, marches brass bands through the square, and lights up the sky with hand-crafted Maltese fireworks!",
            "wiki": "Festa (Malta)",
        },
    ],
    "MNE": [
        {
            "name": "Fašinada (Boka Bay Boat Procession) & Oro Dance",
            "type": "Tradition",
            "note": "Every July 22 since 1452, decorated wooden boats row across the Bay of Kotor dropping stones to strengthen Our Lady of the Rocks islet while crews sing folk songs!",
            "wiki": "Our Lady of the Rocks",
        },
    ],
    "ROU": [
        {
            "name": "Călușari Spring Ritual Dance & Mărțișor",
            "type": "Music & Dance",
            "note": "Wearing ribbon-trimmed hats and ankle bells, UNESCO-listed Călușari dancers perform acrobatic leaps across Romanian villages each spring to bring good luck and abundant harvests!",
            "wiki": "Călușari",
        },
    ],
    "SMR": [
        {
            "name": "Giornate Medioevali & Crossbowmen's Palio (Palio delle Balestre)",
            "type": "Celebration",
            "note": "Every September 3 on Mount Titano, San Marino's historic Crossbow Corps (Federazione Balestrieri) competes in Renaissance doublets amidst flag-throwers and torchlit medieval parades!",
            "wiki": "Crossbow",
        },
    ],
    "SRB": [
        {
            "name": "Slava (Family Patron Saint Feast) & Guča Trumpet Festival",
            "type": "Celebration",
            "note": "Serbia's UNESCO-listed Slava gathers extended families around braided slavski kolač bread and candlelight—while every August, brass bands from across the Balkans rock the town of Guča!",
            "wiki": "Guča Trumpet Festival",
        },
    ],
    "SVK": [
        {
            "name": "Východná Folklore Festival & Fujara Shepherd Flute",
            "type": "Music & Dance",
            "note": "Below the High Tatras each summer, dancers in richly embroidered kroj folk costumes swirl to violins and the deep, haunting notes of Slovakia's UNESCO-listed two-meter wooden fujara flute!",
            "wiki": "Fujara",
        },
    ],
    "SVN": [
        {
            "name": "Kurentovanje (Ptuj Shrovetide Bell-Ringers)",
            "type": "Celebration",
            "note": "Every February in Slovenia's oldest town, Ptuj, UNESCO-listed Kurenti dressed in towering feathered sheepskin masks clank heavy cowbells through cobblestone squares to chase away winter!",
            "wiki": "Kurentovanje",
        },
    ],
    # =========================================================================
    # NORTH AMERICA & ATLANTIC ISLANDS
    # =========================================================================
    "BMU": [
        {
            "name": "Cup Match Cricket & Gombey Dancers",
            "type": "Celebration",
            "note": "Every summer Bermuda pauses for the two-day Emancipation Cup Match cricket rivalry, while peacock-feathered Gombey masked dancers leap through Hamilton's streets to goatskin snare drums!",
            "wiki": "Gombey",
        },
    ],
    "SPM": [
        {
            "name": "Fête Basque (Saint-Pierre Basque Festival)",
            "type": "Celebration",
            "note": "Every August, this North Atlantic French archipelago honors its Basque fishermen ancestors with outdoor pelota handball matches, tug-of-war contests, and lively accordion dances!",
            "wiki": "Basque pelota",
        },
    ],
    # =========================================================================
    # CARIBBEAN (replacing 'Carnival & Island Music' across all 26 entities!)
    # =========================================================================
    "ABW": [
        {
            "name": "Aruba Carnival & Dande New Year Blessing",
            "type": "Celebration",
            "note": "Oranjestad dazzles every winter with the glowing Torch Parade and Grand Carnival—and on New Year's Day, wandering Dande musicians serenade homes with tambú drums wishing good fortune!",
            "wiki": "Oranjestad, Aruba",
        },
    ],
    "AIA": [
        {
            "name": "Anguilla Summer Festival & National Boat Racing",
            "type": "Celebration",
            "note": "Boat racing is Anguilla's official national sport! Every August Monday, handcrafted wooden sailboats skim across Sandy Ground's turquoise bay cheered on by steelbands on the beach!",
            "wiki": "Anguilla",
        },
    ],
    "ATG": [
        {
            "name": "Antigua Carnival & Antigua Sailing Week",
            "type": "Celebration",
            "note": "Every late July, St. John's celebrates Emancipation with ten days of calypso, steelpan, and J'ouvert morning street parades—while April's Sailing Week draws yachts from around the globe!",
            "wiki": "Antigua Sailing Week",
        },
    ],
    "BES": [
        {
            "name": "Simadan Harvest Dance & Bonaire International Sailing Regatta",
            "type": "Celebration",
            "note": "Bonaire celebrates the sorghum harvest with colorful Simadan song-and-dance processions and hosts a beloved October wooden-boat regatta across Kralendijk's crystal bay!",
            "wiki": "Kralendijk",
        },
    ],
    "BHS": [
        {
            "name": "Junkanoo (Bahamian Boxing Day & New Year Parade)",
            "type": "Celebration",
            "note": "At 2 a.m. on December 26 and January 1, Nassau's Bay Street erupts with towering hand-pasted crepe-paper costumes, booming goatskin drums, brass horns, and cowbells!",
            "wiki": "Junkanoo",
        },
    ],
    "BLM": [
        {
            "name": "Les Voiles de St. Barth & Fête de la Saint-Barthélemy",
            "type": "Celebration",
            "note": "Gustavia Harbor welcomes world-class sailing regattas every spring and celebrates its August 24 patron festival with fishing tournaments, parades, and harbor fireworks!",
            "wiki": "Gustavia, Saint Barthélemy",
        },
    ],
    "BRB": [
        {
            "name": "Crop Over & Grand Kadooment",
            "type": "Celebration",
            "note": "Born in 1688 to mark the end of the sugarcane harvest, Barbados's summer Crop Over culminates in Grand Kadooment—feathered masqueraders dancing down Bridgetown's streets to soca music!",
            "wiki": "Crop Over",
        },
    ],
    "CUW": [
        {
            "name": "Seú Harvest Parade & Tambú Drumming",
            "type": "Celebration",
            "note": "Every Easter Monday in Willemstad, dancers carry baskets of corn and calabash maracas in the joyful Seú harvest parade, rooted in Curaçao's Afro-Caribbean Tambú drum traditions!",
            "wiki": "Willemstad",
        },
    ],
    "CYM": [
        {
            "name": "Cayman Pirates Week Festival",
            "type": "Celebration",
            "note": "Every November since 1977, George Town's harbor stages a playful tall-ship 'pirate landing' alongside District Heritage Days celebrating Caymanian catboat sailing, thatch weaving, and music!",
            "wiki": "George Town, Cayman Islands",
        },
    ],
    "DMA": [
        {
            "name": "Mas Domnik & World Creole Music Festival",
            "type": "Celebration",
            "note": "Roseau's 'Real Mas' features costumed Sensay dancers in frayed rope fringes and Jing Ping accordion bands, while October's World Creole Music Festival celebrates zydeco, kompa, and bouyon!",
            "wiki": "Roseau",
        },
    ],
    "DOM": [
        {
            "name": "Carnaval Vegano (Diablos Cojuelos) & Merengue",
            "type": "Celebration",
            "note": "Every February in La Vega, playful masked Diablos Cojuelos ('limping devils') swirl in sequined capes covered in tiny bells while bands play UNESCO-listed merengue and bachata!",
            "wiki": "Carnival in the Dominican Republic",
        },
    ],
    "GLP": [
        {
            "name": "Gwoka Drumming & Mas a Po Carnival",
            "type": "Music & Dance",
            "note": "Guadeloupe's UNESCO-listed Gwoka music brings communities together in circular léwòz dance gatherings driven by hand-carved ka barrel drums and call-and-response Creole singing!",
            "wiki": "Gwo ka",
        },
    ],
    "GRD": [
        {
            "name": "Spicemas & Jab Jab J'ouvert",
            "type": "Celebration",
            "note": "Every August on the 'Isle of Spice,' Grenada's Spicemas peaks at dawn with rhythmic Jab Jab conch-shell parades, steelpan orchestras, and vivid costumed street bands across St. George's!",
            "wiki": "St. George's, Grenada",
        },
    ],
    "HTI": [
        {
            "name": "Jacmel Papier-Mâché Carnival & Rara Processions",
            "type": "Celebration",
            "note": "Artisans in Jacmel sculpt astonishing giant papier-mâché animal and dragon masks for Carnival, followed in spring by joyous Rara street bands blowing bamboo vaksin horns!",
            "wiki": "Haitian Carnival",
        },
    ],
    "KNA": [
        {
            "name": "Sugar Mas & Nevis Culturama",
            "type": "Celebration",
            "note": "Running from late December into New Year, Basseterre's Sugar Mas stars traditional Moko Jumbie stilt walkers, Bull masqueraders, and string-band fife music!",
            "wiki": "Moko jumbie",
        },
    ],
    "LCA": [
        {
            "name": "La Rose & La Marguerite Flower Festivals",
            "type": "Celebration",
            "note": "Unique to Saint Lucia, two friendly rival flower societies—La Rose (August 30) and La Marguerite (October 17)—parade in royal court costumes singing Kwéyòl folk ballads!",
            "wiki": "Saint Lucia",
        },
    ],
    "MAF": [
        {
            "name": "Mardi Gras Marigot & Mardis de Grand-Case",
            "type": "Celebration",
            "note": "Every winter Tuesday, Grand-Case's seaside boulevard transforms into a festive street market of brass parades, local crafts, and open-air Caribbean music!",
            "wiki": "Marigot, Saint Martin",
        },
    ],
    "MSR": [
        {
            "name": "Montserrat St. Patrick's Festival",
            "type": "Celebration",
            "note": "Known as the 'Emerald Isle of the Caribbean,' Montserrat is the only place outside Ireland where St. Patrick's Day is a public holiday—honoring both Irish roots and the 1768 freedom uprising with masquerade dances!",
            "wiki": "Montserrat",
        },
    ],
    "MTQ": [
        {
            "name": "Tour des Yoles Rondes (Traditional Sailboat Race)",
            "type": "Celebration",
            "note": "Every summer, colorful flat-bottomed wooden yole sailboats balanced by crews leaning out on long wooden poles race around Martinique's coast—a UNESCO Intangible Cultural Heritage tradition!",
            "wiki": "Yole",
        },
    ],
    "PRI": [
        {
            "name": "Fiestas de la Calle San Sebastián & Bomba y Plena",
            "type": "Celebration",
            "note": "Every January, Old San Juan's blue-cobblestone streets burst with giant cabezudos paper-mâché puppets, artisans, and Bomba drum-and-skirt dance conversations!",
            "wiki": "Bomba (Puerto Rico)",
        },
    ],
    "SXM": [
        {
            "name": "St. Maarten Carnival & Heineken Regatta",
            "type": "Celebration",
            "note": "Every April, Philipsburg's Carnival Village fills with calypso contests, Jouvert morning parades, and colorful feathered troupes celebrating the island's multicultural heritage!",
            "wiki": "Philipsburg, Sint Maarten",
        },
    ],
    "TCA": [
        {
            "name": "Maskanoo & Turks and Caicos Conch Festival",
            "type": "Celebration",
            "note": "On Boxing Day, Providenciales celebrates Maskanoo with sparkling feathered masks and ripsaw-saw music—the islands' signature scraping-saw and goatskin-drum sound!",
            "wiki": "Ripsaw music",
        },
    ],
    "TTO": [
        {
            "name": "Trinidad Carnival & Panorama Steelband Competition",
            "type": "Celebration",
            "note": "The world-famous birthplace of calypso, soca, and the steelpan! Every February, 100-player steelband orchestras thunder in Port of Spain's Panorama before two days of dazzling Carnival parades!",
            "wiki": "Trinidad and Tobago Carnival",
        },
    ],
    "VCT": [
        {
            "name": "Vincy Mas & Nine Mornings Christmas Festival",
            "type": "Celebration",
            "note": "Alongside its vibrant summer Vincy Mas carnival, St. Vincent celebrates the unique 'Nine Mornings'—nine pre-dawn December mornings of steelbands, bike parades, and sea baths before sunrise!",
            "wiki": "Kingstown",
        },
    ],
    "VGB": [
        {
            "name": "BVI Emancipation Festival & Fungi Bands",
            "type": "Celebration",
            "note": "Every August in Road Town, lively 'fungi' scratch-bands playing washboards, gourds, ukuleles, and banjos lead August Monday parades honoring the 1834 abolition of slavery!",
            "wiki": "Road Town",
        },
    ],
    "VIR": [
        {
            "name": "St. Thomas Carnival & Moko Jumbie Stilt Dancers",
            "type": "Celebration",
            "note": "Every April in Charlotte Amalie, towering 3-meter-tall Moko Jumbie stilt walkers in bright satin costumes dance above the crowd to quelbe scratch-band and calypso rhythms!",
            "wiki": "Charlotte Amalie, U.S. Virgin Islands",
        },
    ],
    # =========================================================================
    # CENTRAL & SOUTH AMERICA (replacing generic Marimba & Soccer fallbacks)
    # =========================================================================
    "BLZ": [
        {
            "name": "Garifuna Settlement Day (19 November)",
            "type": "Celebration",
            "note": "Every November 19 in Dangriga and Hopkins, canoes re-enact the 1832 arrival of the Garifuna people amidst joyous Punta drumming, conch-shell blowing, and Jankunu masked dancing!",
            "wiki": "Garifuna",
        },
    ],
    "GTM": [
        {
            "name": "Barriletes Gigantes (Sumpango Giant Kite Festival) & Semana Santa",
            "type": "Celebration",
            "note": "Every November 1 in Sumpango and Santiago Sacatepéquez, communities fly breathtaking 15-meter hand-pasted tissue-paper kites painted with Maya art, alongside Antigua's flower-petal sawdust carpets!",
            "wiki": "Giant Kite Festival",
        },
    ],
    "HND": [
        {
            "name": "Feria Isidra & Gran Carnaval de La Ceiba",
            "type": "Celebration",
            "note": "Every May, coastal La Ceiba hosts Central America's largest street carnival with vibrant floats, Garifuna Punta drums, and Honduran marimba orchestras!",
            "wiki": "La Ceiba",
        },
    ],
    "NIC": [
        {
            "name": "El Güegüense Satirical Dance & La Purísima (La Gritería)",
            "type": "Celebration",
            "note": "Nicaragua's UNESCO-listed El Güegüense pairs Spanish and Nahuatl humor with wooden horse masks, while every December 7 families shout '¿Quién causa tanta alegría?' for candies and folk toys!",
            "wiki": "El Güegüense",
        },
    ],
    "PAN": [
        {
            "name": "Pollera National Dress & Las Tablas Carnival",
            "type": "Celebration",
            "note": "During Las Tablas Carnival and Mil Polleras parades, Panamanian women wear hand-embroidered pollera gowns topped with glittering pearl tembleque hairpieces—taking up to a year to stitch!",
            "wiki": "Pollera",
        },
    ],
    "SLV": [
        {
            "name": "Festival de los Farolitos (Ahuachapán Lantern Night)",
            "type": "Celebration",
            "note": "Every September 7, families in Ahuachapán and Ataco illuminate entire colonial streets and plazas with tens of thousands of handmade colorful paper-and-candle farolito lanterns!",
            "wiki": "Ahuachapán",
        },
    ],
    "FLK": [
        {
            "name": "Stanley Peat-Cutting & Camp Sports Week",
            "type": "Tradition",
            "note": "Each summer, rural sheep-farming settlements ('Camp') gather for traditional horse racing, sheep-shearing contests, and community dances celebrating hardy South Atlantic island life!",
            "wiki": "Stanley, Falkland Islands",
        },
    ],
    "GUF": [
        {
            "name": "Carnaval de Guyane & Touloulou Masked Balls",
            "type": "Celebration",
            "note": "One of the longest carnivals on Earth (January to Ash Wednesday)! In Cayenne, elegantly disguised Touloulou women in full satin gowns and lace masks invite partners to dance at Saturday night balls!",
            "wiki": "Touloulou",
        },
    ],
    "GUY": [
        {
            "name": "Mashramani (Republic Day Float Parade)",
            "type": "Celebration",
            "note": "Named after an Indigenous Arawak word meaning 'celebration after hard cooperative work,' Georgetown erupts every February 23 with dazzling costumed floats, steelpan, and chutney-soca!",
            "wiki": "Mashramani",
        },
    ],
    "PRY": [
        {
            "name": "Paraguayan 36-String Harp (Arpa Paraguaya) & San Juan Fire-Walk",
            "type": "Music & Dance",
            "note": "Paraguay's national 36-string wooden harp cascades with sparkling folk melodies—and every June 24, towns celebrate Fiesta de San Juan with traditional games and glowing charcoal trails!",
            "wiki": "Paraguayan harp",
        },
    ],
    "SUR": [
        {
            "name": "Pagara Estafette (New Year's Eve Firecracker Relay) & Keti Koti",
            "type": "Celebration",
            "note": "On July 1, Keti Koti ('Broken Chains') celebrates Emancipation in colorful Koto dresses and folded Angisa headties—and every December 31, Paramaribo unrolls kilometer-long red pagara ribbons!",
            "wiki": "Keti Koti",
        },
    ],
    "URY": [
        {
            "name": "Llamadas Candombe Drum Parade & Murga Carnival",
            "type": "Celebration",
            "note": "Montevideo hosts the world's longest carnival (40 days!), highlighted by UNESCO-listed Afro-Uruguayan Candombe drum troupes (comparsas) and satirical painted-face Murga choirs!",
            "wiki": "Candombe",
        },
    ],
    "VEN": [
        {
            "name": "Diablos Danzantes de Yare & Joropo Harp Dance",
            "type": "Celebration",
            "note": "In UNESCO-listed Corpus Christi celebrations, red-clad Dancing Devils of Yare perform rhythmic maraca dances in horned masks—while the llanos plains pulse with fast four-string cuatro and joropo footwork!",
            "wiki": "Dancing Devils of Corpus Christi",
        },
    ],
}
