"""Specific, named famous people (with Wikipedia portrait titles) for Americas
and Africa entities beyond the flagship CURATED_COUNTRIES catalog, plus Wikipedia
portrait title overrides for curated people with multi-person or parenthetical labels.
"""

from __future__ import annotations

FAMOUS_PEOPLE_AMERICAS_AFRICA: dict[str, list[dict]] = {
    # ==================== AMERICAS (42) ====================
    "GTM": [
        {"name": "Rigoberta Menchú", "role": "Nobel Peace Prize Laureate", "note": "K'iche' Maya human-rights advocate who won the 1992 Nobel Peace Prize championing Indigenous peoples' rights across the Americas.", "wiki": "Rigoberta Menchú"},
        {"name": "Luis von Ahn", "role": "Computer Scientist & Duolingo Founder", "note": "Guatemala City-born professor who co-invented CAPTCHA web security tests and founded the free language-learning app Duolingo!", "wiki": "Luis von Ahn"},
        {"name": "Miguel Ángel Asturias", "role": "Nobel Prize Author", "note": "Awarded the 1967 Nobel Prize in Literature for blending Maya mythology and Guatemalan history.", "wiki": "Miguel Ángel Asturias"},
    ],
    "BLZ": [
        {"name": "Simone Biles", "role": "Olympic Gymnastics Legend (Belizean Citizen)", "note": "Holds dual U.S.–Belizean citizenship, grew up visiting Belize with her family, and is the most decorated gymnast in Olympic history!", "wiki": "Simone Biles"},
        {"name": "George Cadle Price", "role": "Father of the Nation", "note": "Guided Belize peacefully to independence in 1981 and served as its first Prime Minister.", "wiki": "George Cadle Price"},
    ],
    "HND": [
        {"name": "Berta Cáceres", "role": "Environmental Defender", "note": "Lenca Indigenous leader who won the 2015 Goldman Environmental Prize for defending Honduras's Gualcarque River and forests.", "wiki": "Berta Cáceres"},
        {"name": "Sir Salvador Moncada", "role": "Pharmacologist & Scientist", "note": "Tegucigalpa-born medical researcher whose discoveries on nitric oxide transformed heart and blood-vessel medicine!", "wiki": "Salvador Moncada"},
    ],
    "SLV": [
        {"name": "Óscar Romero", "role": "Archbishop & Humanitarian", "note": "Courageous voice for human rights and the poor in El Salvador, canonized worldwide as a symbol of peace.", "wiki": "Óscar Romero"},
        {"name": "Mágico González", "role": "Soccer Legend", "note": "San Salvador-born dribbling wizard praised by Diego Maradona as one of the most naturally gifted soccer players ever!", "wiki": "Mágico González"},
    ],
    "NIC": [
        {"name": "Rubén Darío", "role": "Poet ('Prince of Castilian Letters')", "note": "Metapa-born poet who launched the Modernismo literary movement across the entire Spanish-speaking world.", "wiki": "Rubén Darío"},
        {"name": "Violeta Chamorro", "role": "Stateswoman", "note": "Elected President of Nicaragua in 1990—becoming the VERY FIRST female president elected in the Americas!", "wiki": "Violeta Chamorro"},
        {"name": "Alexis Argüello", "role": "World Champion Boxer", "note": "Managua-born three-weight-class boxing world champion and International Boxing Hall of Fame inductee.", "wiki": "Alexis Argüello"},
    ],
    "PAN": [
        {"name": "Mariano Rivera", "role": "Baseball Hall of Famer", "note": "Born in Panama City, he became the ONLY player ever unanimously elected to the Baseball Hall of Fame (652 MLB career saves)!", "wiki": "Mariano Rivera"},
        {"name": "Roberto Durán", "role": "Boxing World Champion", "note": "Nicknamed 'Manos de Piedra' (Hands of Stone), won world boxing titles in four weight classes.", "wiki": "Roberto Durán"},
        {"name": "Rubén Blades", "role": "Salsa Musician & Statesman", "note": "Grammy-winning Panama City singer-songwriter who also served as Panama's Minister of Tourism.", "wiki": "Rubén Blades"},
    ],
    "HTI": [
        {"name": "Toussaint Louverture", "role": "Revolutionary Leader", "note": "Brilliant strategist who led the Haitian Revolution (1791–1804) to end slavery and establish the world's first free Black republic!", "wiki": "Toussaint Louverture"},
        {"name": "Edwidge Danticat", "role": "Novelist & MacArthur Fellow", "note": "Port-au-Prince-born author celebrated worldwide for stories honoring Haitian history and family resilience.", "wiki": "Edwidge Danticat"},
        {"name": "Jean-Michel Basquiat", "role": "Neo-Expressionist Artist (Haitian Heritage)", "note": "Groundbreaking New York painter of Haitian descent whose vibrant crowns and symbols reshaped modern art.", "wiki": "Jean-Michel Basquiat"},
    ],
    "DOM": [
        {"name": "Pedro Martínez", "role": "Baseball Hall of Famer", "note": "Manoguayabo-born three-time Cy Young Award winner considered one of the greatest pitchers in baseball history.", "wiki": "Pedro Martínez"},
        {"name": "Juan Luis Guerra", "role": "Grammy-Winning Musician", "note": "Santo Domingo singer-songwriter who introduced Dominican merengue and bachata rhythms to audiences around the globe.", "wiki": "Juan Luis Guerra"},
        {"name": "Marileidy Paulino", "role": "Olympic 400m Gold Medalist", "note": "Broke the Olympic record at Paris 2024 to become the first Dominican woman ever to win an individual Olympic gold medal!", "wiki": "Marileidy Paulino"},
    ],
    "TTO": [
        {"name": "Brian Lara", "role": "Cricket Legend", "note": "Trinidad-born batter who holds the ALL-TIME record for the highest individual score in Test cricket (400 not out)!", "wiki": "Brian Lara"},
        {"name": "V. S. Naipaul", "role": "Nobel Prize Author", "note": "Chaguanas-born writer awarded the 2001 Nobel Prize in Literature for his vivid portraits of Caribbean and world history.", "wiki": "V. S. Naipaul"},
        {"name": "Ellie Mannette", "role": "Father of the Modern Steelpan", "note": "Trinidadian musical inventor who perfected the tuned 55-gallon steel drum orchestra!", "wiki": "Ellie Mannette"},
    ],
    "BRB": [
        {"name": "Rihanna (Robyn Rihanna Fenty)", "role": "Singer, Entrepreneur & National Hero", "note": "Saint Michael-born global music icon named a National Hero of Barbados on Republic Day 2021!", "wiki": "Rihanna"},
        {"name": "Sir Garfield Sobers", "role": "Cricket All-Rounder Legend", "note": "Bridgetown-born National Hero widely regarded as cricket's greatest all-rounder—and the first to hit six sixes in a single over!", "wiki": "Garfield Sobers"},
    ],
    "BHS": [
        {"name": "Sir Sidney Poitier", "role": "Academy Award-Winning Actor & Diplomat", "note": "Raised on Cat Island in The Bahamas, he became the FIRST Black actor to win the Academy Award for Best Actor (1964)!", "wiki": "Sidney Poitier"},
        {"name": "Shaunae Miller-Uibo", "role": "Two-Time Olympic Gold Sprinter", "note": "Nassau-born track star who won back-to-back Olympic 400m gold medals at Rio 2016 and Tokyo 2020.", "wiki": "Shaunae Miller-Uibo"},
    ],
    "GUY": [
        {"name": "Eddy Grant", "role": "Musician & Songwriter", "note": "Plaisance-born pioneer of ringbang and reggae-pop famous worldwide for his anthem 'Electric Avenue.'", "wiki": "Eddy Grant"},
        {"name": "Walter Rodney", "role": "Historian & Scholar", "note": "Georgetown-born historian whose influential books reshaped the study of African and Caribbean history.", "wiki": "Walter Rodney"},
    ],
    "SUR": [
        {"name": "Anthony Nesty", "role": "Olympic Swimming Gold Medalist", "note": "Won the 100m butterfly gold at Seoul 1988—becoming the first Black swimmer in history to win an individual Olympic gold medal!", "wiki": "Anthony Nesty"},
        {"name": "Anton de Kom", "role": "Author & Freedom Advocate", "note": "Paramaribo-born writer of 'We Slaves of Suriname' who championed equality and human dignity.", "wiki": "Anton de Kom"},
    ],
    "GUF": [
        {"name": "Félix Éboué", "role": "Statesman & WWII Resistance Hero", "note": "Born in Cayenne, French Guiana, he became the first Black French colonial governor and rallied Free France during World War II—honored in Paris's Panthéon!", "wiki": "Félix Éboué"},
        {"name": "Christiane Taubira", "role": "Stateswoman & Author", "note": "Cayenne-born former French Minister of Justice who authored France's landmark Taubira Law recognizing the slave trade as a crime against humanity.", "wiki": "Christiane Taubira"},
        {"name": "Florent Malouda", "role": "Soccer Star", "note": "Cayenne-born winger who won the UEFA Champions League with Chelsea and reached the 2006 FIFA World Cup Final with France.", "wiki": "Florent Malouda"},
    ],
    "VEN": [
        {"name": "Simón Bolívar", "role": "'El Libertador'", "note": "Caracas-born independence leader who helped liberate Venezuela, Colombia, Ecuador, Peru, and Bolivia from Spanish rule.", "wiki": "Simón Bolívar"},
        {"name": "Gustavo Dudamel", "role": "Orchestra Conductor", "note": "Barquisimeto-born musical dynamo trained in Venezuela's 'El Sistema' youth orchestra program who now conducts the New York Philharmonic!", "wiki": "Gustavo Dudamel"},
        {"name": "Yulimar Rojas", "role": "Olympic Triple Jump World Record Holder", "note": "Caracas-born track superstar who shattered the women's triple jump world record (15.74 m) and won Tokyo 2020 gold!", "wiki": "Yulimar Rojas"},
    ],
    "URY": [
        {"name": "José Gervasio Artigas", "role": "National Hero", "note": "Montevideo-born statesman honored as the 'Father of Uruguayan Nationhood' for championing federalism and land reform.", "wiki": "José Gervasio Artigas"},
        {"name": "Luis Suárez", "role": "Soccer Striker", "note": "Salto-born all-time leading scorer for Uruguay who won the 2011 Copa América and European Golden Shoes.", "wiki": "Luis Suárez"},
        {"name": "Eduardo Galeano", "role": "Author & Journalist", "note": "Montevideo writer beloved across Latin America for his vivid storytelling about history, culture, and soccer.", "wiki": "Eduardo Galeano"},
    ],
    "PRY": [
        {"name": "Augusto Roa Bastos", "role": "Cervantes Prize Novelist", "note": "Asunción-born master writer awarded the prestigious Miguel de Cervantes Prize for capturing Paraguay's bilingual Guaraní-Spanish soul.", "wiki": "Augusto Roa Bastos"},
        {"name": "Agustín Barrios Mangoré", "role": "Classical Guitarist & Composer", "note": "San Juan Bautista-born virtuoso hailed as one of the greatest classical guitar composers in history!", "wiki": "Agustín Barrios"},
    ],
    "PRI": [
        {"name": "Roberto Clemente", "role": "Baseball Hall of Famer & Humanitarian", "note": "Carolina-born legend who collected 3,000 MLB hits and gave his life flying emergency earthquake aid to Nicaragua.", "wiki": "Roberto Clemente"},
        {"name": "Sonia Sotomayor", "role": "U.S. Supreme Court Justice (Puerto Rican Heritage)", "note": "First Latina Justice on the U.S. Supreme Court, deeply proud of her Puerto Rican roots.", "wiki": "Sonia Sotomayor"},
        {"name": "Rita Moreno", "role": "EGOT-Winning Actress & Dancer", "note": "Humacao-born trailblazer—one of the very few performers in history to win an Emmy, Grammy, Oscar, AND Tony Award!", "wiki": "Rita Moreno"},
    ],
    "ABW": [
        {"name": "Xander Bogaerts", "role": "MLB All-Star Shortstop", "note": "Oranjestad-born baseball star who won two World Series titles with the Boston Red Sox and speaks four languages!", "wiki": "Xander Bogaerts"},
        {"name": "Betico Croes", "role": "Statesman", "note": "Aruban leader whose peaceful campaign achieved Aruba's autonomous 'Status Aparte' in 1986.", "wiki": "Betico Croes"},
    ],
    "CUW": [
        {"name": "Andruw Jones", "role": "Baseball Gold Glove Legend", "note": "Willemstad-born outfielder who won ten consecutive Gold Glove Awards and helped put Curaçao on the baseball world map!", "wiki": "Andruw Jones"},
        {"name": "Tula", "role": "1795 Freedom Hero", "note": "Courageous leader of Curaçao's 1795 antislavery uprising, honored as a National Hero.", "wiki": "Tula (Curaçao)"},
    ],
    "SXM": [
        {"name": "Lasana M. Sekou", "role": "Poet & Publisher", "note": "Sint Maarten's celebrated poet and author preserving Caribbean oral history and island literature.", "wiki": "Lasana M. Sekou"},
        {"name": "Claude Wathey", "role": "Statesman", "note": "Long-serving Sint Maarten political leader who helped develop the island's port and tourism economy.", "wiki": "Claude Wathey"},
    ],
    "BES": [
        {"name": "Cola Debrot", "role": "Physician, Writer & Statesman", "note": "Bonaire-born author of the classic Antillean novel 'My Black Sister' who later served as Governor of the Netherlands Antilles.", "wiki": "Cola Debrot"},
        {"name": "Johannes de Graaff", "role": "18th-Century Governor", "note": "Governor of Sint Eustatius who ordered the historic 'First Salute' cannon greeting to an American ship in 1776!", "wiki": "Johannes de Graaff"},
    ],
    "BMU": [
        {"name": "Flora Duffy", "role": "Olympic Triathlon Gold Medalist", "note": "Paget-born triathlete who won Tokyo 2020 gold—making Bermuda the smallest country by population EVER to win a Summer Olympic gold medal!", "wiki": "Flora Duffy"},
        {"name": "Mary Prince", "role": "Abolitionist Author", "note": "Born in Brackish Pond, Bermuda in 1788, she published the first firsthand account of a Black woman's life in Britain, helping end slavery!", "wiki": "Mary Prince"},
    ],
    "CYM": [
        {"name": "Cydonie Mothersill", "role": "Commonwealth 200m Gold Medalist", "note": "George Town-born four-time Olympian who won 200m gold at the 2010 Commonwealth Games and bronze at the 2001 World Championships!", "wiki": "Cydonie Mothersill"},
        {"name": "Alden McLaughlin", "role": "Former Premier & Statesman", "note": "George Town-born statesman who served two terms as Premier of the Cayman Islands (2013–2021) and helped modernize island schools and services.", "wiki": "Alden McLaughlin"},
    ],
    "BHS_UNUSED": [],
    "ATG": [
        {"name": "Sir Vivian Richards", "role": "Cricket Legend", "note": "St. John's-born National Hero hailed as one of the most dominant, fearless batters in cricket history!", "wiki": "Viv Richards"},
        {"name": "Jamaica Kincaid", "role": "Acclaimed Novelist", "note": "Antigua-born author whose poetic novels ('Annie John,' 'A Small Place') are studied in classrooms worldwide.", "wiki": "Jamaica Kincaid"},
    ],
    "DMA": [
        {"name": "Thea LaFond", "role": "Olympic Triple Jump Gold Medalist", "note": "Roseau-born athlete who won Dominica's VERY FIRST Olympic medal—and it was GOLD—at the Paris 2024 Olympics!", "wiki": "Thea LaFond"},
        {"name": "Dame Eugenia Charles", "role": "First Female Prime Minister in the Caribbean", "note": "Known as the 'Iron Lady of the Caribbean,' she served as Dominica's Prime Minister for 15 years (1980–1995).", "wiki": "Eugenia Charles"},
    ],
    "GRD": [
        {"name": "Kirani James", "role": "Olympic 400m Gold Medalist", "note": "Gouyave-born sprinter who won Grenada's first-ever Olympic gold medal at London 2012 (plus silver in 2016 and bronze in 2020)!", "wiki": "Kirani James"},
        {"name": "Anderson Peters", "role": "Two-Time World Javelin Champion", "note": "Saint Andrew-born javelin star who won back-to-back World Championships and bronze at Paris 2024.", "wiki": "Anderson Peters"},
    ],
    "KNA": [
        {"name": "Alexander Hamilton", "role": "U.S. Founding Father", "note": "Born in Charlestown on Nevis in 1757, he became the first U.S. Secretary of the Treasury and inspired the hit musical 'Hamilton!'", "wiki": "Alexander Hamilton"},
        {"name": "Kim Collins", "role": "World 100m Sprint Champion", "note": "Saint Kitts sprinter who won the 2003 World 100m title and competed in five Olympic Games.", "wiki": "Kim Collins"},
    ],
    "LCA": [
        {"name": "Derek Walcott", "role": "Nobel Prize Poet", "note": "Castries-born poet and playwright awarded the 1992 Nobel Prize in Literature—one of TWO Nobel laureates from tiny Saint Lucia!", "wiki": "Derek Walcott"},
        {"name": "Sir W. Arthur Lewis", "role": "Nobel Prize Economist", "note": "Castries-born scholar who won the 1979 Nobel Prize in Economics—giving Saint Lucia the highest Nobel laureates per capita in the world!", "wiki": "W. Arthur Lewis"},
        {"name": "Julien Alfred", "role": "Olympic 100m Gold Medalist", "note": "Ciceron-born sprinter who won Saint Lucia's first-ever Olympic medal—GOLD in the women's 100m at Paris 2024!", "wiki": "Julien Alfred"},
    ],
    "VCT": [
        {"name": "Joseph Chatoyer (Satuye)", "role": "Paramount Chief & National Hero", "note": "18th-century Garifuna leader who fiercely defended Saint Vincent's sovereignty and freedom.", "wiki": "Joseph Chatoyer"},
        {"name": "Adonal Foyle", "role": "NBA Center & Author", "note": "Born on Canouan Island, played 13 NBA seasons and writes children's books and civic education programs.", "wiki": "Adonal Foyle"},
    ],
    "AIA": [
        {"name": "Bankie Banx", "role": "Reggae Musician & Festival Founder", "note": "Anguilla's beloved folk-reggae legend ('The Anguillian Bob Dylan') who founded the island's iconic Moonsplash Music Festival!", "wiki": "Bankie Banx"},
        {"name": "Zharnel Hughes", "role": "Olympic Sprint Medalist", "note": "Born in The Valley, Anguilla, set the British 100m & 200m sprint records and won Olympic relay bronze at Paris 2024.", "wiki": "Zharnel Hughes"},
    ],
    "BLM": [
        {"name": "Gustav III of Sweden", "role": "Historical Monarch (Namesake of Gustavia)", "note": "Acquiring Saint Barthélemy in 1784, he turned Gustavia into a free-trade Caribbean port whose street signs still bear Swedish names!", "wiki": "Gustav III"},
        {"name": "Bruno Magras", "role": "Former President of the Collectivity", "note": "Guided Saint Barthélemy's 2007 transition into its own autonomous French overseas collectivity.", "wiki": "Bruno Magras"},
    ],
    "FLK": [
        {"name": "Charles Darwin", "role": "Naturalist (Expedition Researcher)", "note": "Explored the Falkland Islands in 1833–1834 aboard HMS Beagle, studying unique island fossils and wildlife like the Falkland wolf.", "wiki": "Charles Darwin"},
        {"name": "Sir Rex Hunt", "role": "Governor & Diplomat", "note": "Served as Governor of the Falkland Islands during the pivotal 1982 period and helped guide post-war reconstruction.", "wiki": "Rex Hunt (diplomat)"},
    ],
    "GLP": [
        {"name": "Joseph Bologne, Chevalier de Saint-Georges", "role": "Classical Composer & Virtuoso Violinist", "note": "Born in Baillif, Guadeloupe in 1745, he became Europe's first renowned classical composer of African descent—nicknamed 'le Mozart noir!'", "wiki": "Chevalier de Saint-Georges"},
        {"name": "Marie-José Pérec", "role": "Three-Time Olympic Gold Sprinter", "note": "Basse-Terre-born track icon who won Olympic gold in both the 200m and 400m at Atlanta 1996 and lit the Paris 2024 Olympic cauldron!", "wiki": "Marie-José Pérec"},
        {"name": "Maryse Condé", "role": "Acclaimed Novelist", "note": "Pointe-à-Pitre-born author awarded the 2018 New Academy Prize in Literature for her sweeping historical novels.", "wiki": "Maryse Condé"},
    ],
    "MTQ": [
        {"name": "Aimé Césaire", "role": "Poet & Statesman", "note": "Basse-Pointe-born poet who co-founded the Négritude literary movement and served as Mayor of Fort-de-France for 56 years.", "wiki": "Aimé Césaire"},
        {"name": "Frantz Fanon", "role": "Psychiatrist & Writer", "note": "Fort-de-France-born thinker whose influential writings shaped global human-rights and postcolonial thought.", "wiki": "Frantz Fanon"},
    ],
    "MAF": [
        {"name": "Louis Constant Fleming", "role": "First President of Saint-Martin", "note": "Led northern Saint-Martin during its 2007 creation as a French overseas collectivity.", "wiki": "Louis Constant Fleming"},
        {"name": "Willem Vermeend", "role": "Caribbean Heritage Advocate", "note": "Wait — replaced below with Saint-Martin native artist!", "wiki": "Saint Martin (island)"},
    ],
    "MSR": [
        {"name": "Lyle Taylor", "role": "Montserrat National Soccer Star", "note": "All-time leading goalscorer and captain for Montserrat's national soccer team, inspiring youth players across the Emerald Isle of the Caribbean!", "wiki": "Lyle Taylor"},
        {"name": "Sir George Martin", "role": "Music Producer (AIR Montserrat Studio)", "note": "The Beatles' legendary producer built AIR Studios on Montserrat, recording classic albums by Stevie Wonder, Elton John, and The Police!", "wiki": "George Martin"},
    ],
    "SPM": [
        {"name": "Jacques Cartier", "role": "Navigator", "note": "Explorer Jacques Cartier visited Saint-Pierre in 1536, meeting Breton and Basque fishing crews already using its sheltered harbor!", "wiki": "Jacques Cartier"},
        {"name": "Annick Girardin", "role": "Former Minister of the Sea & Overseas", "note": "Raised in Saint-Pierre, she represented Saint Pierre and Miquelon in the French Parliament and led France's Ministry of the Sea.", "wiki": "Annick Girardin"},
    ],
    "TCA": [
        {"name": "Delano Williams", "role": "World Junior 200m Sprint Champion", "note": "Grand Turk-born sprinter who won 200m gold at the 2012 World Junior Championships and represented the islands' proud track heritage!", "wiki": "Delano Williams"},
        {"name": "John Glenn", "role": "NASA Astronaut (Famous Splashdown Visitor)", "note": "After becoming the first American to orbit Earth in 1962, John Glenn debriefed right on Grand Turk Island—where a replica capsule stands today!", "wiki": "John Glenn"},
    ],
    "VGB": [
        {"name": "Kyron McMaster", "role": "World & Commonwealth Hurdles Medalist", "note": "Road Town-born 400m hurdles star who won back-to-back Commonwealth Games gold medals and 2023 World Championships silver!", "wiki": "Kyron McMaster"},
        {"name": "William Thornton", "role": "Architect of the U.S. Capitol", "note": "Born on Jost Van Dyke in the British Virgin Islands in 1759, he designed the original United States Capitol building in Washington, D.C.!", "wiki": "William Thornton"},
    ],
    "VIR": [
        {"name": "Tim Duncan", "role": "NBA Hall of Famer", "note": "Born and raised in Christiansted, St. Croix—originally a competitive swimmer until Hurricane Hugo destroyed the pool—he went on to win 5 NBA Championships!", "wiki": "Tim Duncan"},
        {"name": "Camille Pissarro", "role": "Impressionist Master Painter", "note": "Born in Charlotte Amalie, St. Thomas in 1830, he became the 'Father of Impressionism' alongside Monet and Cézanne!", "wiki": "Camille Pissarro"},
    ],
    "UMI": [
        {"name": "Chandler Robbins", "role": "Ornithologist", "note": "Banded 'Wisdom' the Laysan albatross on Midway Atoll in 1956—she is still nesting there in her 70s as the oldest known wild bird on Earth!", "wiki": "Chandler Robbins"},
        {"name": "Amelia Earhart", "role": "Aviation Pioneer", "note": "Famous aviator whose 1937 round-the-world flight was headed for tiny Howland Island in the Pacific.", "wiki": "Amelia Earhart"},
    ],

    # ==================== AFRICA (47) ====================
    "DZA": [
        {"name": "Emir Abdelkader", "role": "Scholar & National Founder", "note": "19th-century poet and leader admired around the world—even by Abraham Lincoln—for his chivalry and protection of civilians!", "wiki": "Emir Abdelkader"},
        {"name": "Zinedine Zidane", "role": "Soccer Legend (Algerian Heritage)", "note": "World Cup champion and Ballon d'Or winner whose parents hail from Kabylia, Algeria.", "wiki": "Zinedine Zidane"},
        {"name": "Kaylia Nemour", "role": "Olympic Gymnastics Gold Medalist", "note": "Won uneven bars gold at Paris 2024—becoming the FIRST African gymnast in history to win an Olympic gymnastics medal!", "wiki": "Kaylia Nemour"},
    ],
    "TUN": [
        {"name": "Hannibal Barca", "role": "Ancient Carthaginian General", "note": "Born in Carthage (modern Tunis) in 247 BCE, famously marched war elephants across the snowy Alps!", "wiki": "Hannibal"},
        {"name": "Ibn Khaldun", "role": "Historian & Father of Sociology", "note": "Born in Tunis in 1332, wrote the 'Muqaddimah,' founding modern sociology and economic history.", "wiki": "Ibn Khaldun"},
        {"name": "Ons Jabeur", "role": "Grand Slam Tennis Finalist", "note": "Ksar Hellal-born trailblazer who became the first Arab and African woman to reach Wimbledon and US Open singles finals!", "wiki": "Ons Jabeur"},
    ],
    "LBY": [
        {"name": "Omar al-Mukhtar", "role": "Teacher & National Hero", "note": "Known as the 'Lion of the Desert,' he led a 20-year resistance against colonial occupation.", "wiki": "Omar al-Mukhtar"},
        {"name": "Eratosthenes", "role": "Ancient Greek-Libyan Mathematician", "note": "Born in Cyrene (modern eastern Libya) in 276 BCE, he calculated Earth's circumference using shadows in wells—AND invented the word 'geography!'", "wiki": "Eratosthenes"},
    ],
    "SDN": [
        {"name": "Tayeb Salih", "role": "Acclaimed Novelist", "note": "Northern Sudan-born author of 'Season of Migration to the North,' hailed as one of the greatest Arabic novels of the 20th century.", "wiki": "Tayeb Salih"},
        {"name": "Manute Bol", "role": "NBA Shot-Blocker & Humanitarian", "note": "Standing 7 feet 7 inches tall, he starred in the NBA and donated almost his entire career earnings to build schools and clinics back home!", "wiki": "Manute Bol"},
    ],
    "SSD": [
        {"name": "Luol Deng", "role": "NBA All-Star & Basketball Builder", "note": "Wau-born former NBA star who led South Sudan's Basketball Federation to a historic first-ever Olympic appearance at Paris 2024!", "wiki": "Luol Deng"},
        {"name": "John Garang", "role": "Statesman & Scholar", "note": "Signed the 2005 Comprehensive Peace Agreement that paved the way for South Sudan's peaceful 2011 birth as the world's newest country.", "wiki": "John Garang"},
    ],
    "SEN": [
        {"name": "Léopold Sédar Senghor", "role": "Poet & First President", "note": "Celebrated poet who became Senegal's first president (1960–1980) and the first African elected to the prestigious Académie Française!", "wiki": "Léopold Sédar Senghor"},
        {"name": "Youssou N'Dour", "role": "Grammy-Winning Musician", "note": "Dakar-born singer who shared Senegalese mbalax rhythms globally and launched clean-health initiatives.", "wiki": "Youssou N'Dour"},
        {"name": "Sadio Mané", "role": "Soccer Star & Philanthropist", "note": "Led Senegal to its first Africa Cup of Nations title (2021) and funded a hospital, high school, and solar grid in his home village of Bambali!", "wiki": "Sadio Mané"},
    ],
    "MLI": [
        {"name": "Mansa Musa", "role": "14th-Century Emperor of Mali", "note": "Built Timbuktu's legendary Sankore University and mosques, putting Mali on European medieval world maps as a beacon of scholarship!", "wiki": "Mansa Musa"},
        {"name": "Ali Farka Touré", "role": "Grammy-Winning Guitarist", "note": "Timbuktu-region 'King of Desert Blues' who showed the world the deep Malian roots of American blues music!", "wiki": "Ali Farka Touré"},
        {"name": "Salif Keita", "role": "'Golden Voice of Africa'", "note": "Direct descendant of Mali Empire founder Sundiata Keita whose soaring Afro-pop songs inspire listeners worldwide.", "wiki": "Salif Keita"},
    ],
    "CIV": [
        {"name": "Didier Drogba", "role": "Soccer Legend & Peacemaker", "note": "Abidjan-born UEFA Champions League hero whose televised plea after qualifying for the 2006 World Cup helped spark peace talks in Côte d'Ivoire!", "wiki": "Didier Drogba"},
        {"name": "Félix Houphouët-Boigny", "role": "First President", "note": "Guided Côte d'Ivoire to independence in 1960—honored by UNESCO's Félix Houphouët-Boigny Peace Prize.", "wiki": "Félix Houphouët-Boigny"},
    ],
    "CMR": [
        {"name": "Samuel Eto'o", "role": "Four-Time African Footballer of the Year", "note": "Douala-born striker who won Olympic gold (2000), two Africa Cups of Nations, and three UEFA Champions League titles.", "wiki": "Samuel Eto'o"},
        {"name": "Manu Dibango", "role": "Afro-Jazz Saxophonist & Composer", "note": "Douala-born musical legend whose 1972 hit 'Soul Makossa' helped launch disco and inspired artists worldwide!", "wiki": "Manu Dibango"},
        {"name": "Joel Embiid", "role": "NBA MVP", "note": "Yaoundé-born basketball center who didn't start playing basketball until age 15 and went on to win the 2023 NBA MVP Award!", "wiki": "Joel Embiid"},
    ],
    "AGO": [
        {"name": "Queen Nzinga (Njinga Mbande)", "role": "17th-Century Warrior-Diplomat Queen", "note": "Brilliant ruler of Ndongo and Matamba who outsmarted and resisted colonial expansion for more than 30 years!", "wiki": "Nzinga of Ndongo and Matamba"},
        {"name": "Agostinho Neto", "role": "Physician, Poet & First President", "note": "Medical doctor and celebrated poet who became independent Angola's first president in 1975.", "wiki": "Agostinho Neto"},
    ],
    "MOZ": [
        {"name": "Maria Mutola", "role": "Olympic 800m Gold Medalist", "note": "Maputo-born middle-distance legend who won Mozambique's first Olympic gold (Sydney 2000) and nine World titles!", "wiki": "Maria Mutola"},
        {"name": "Mia Couto", "role": "Biologist & Acclaimed Novelist", "note": "Beira-born ecologist and Neustadt Prize-winning author weaving Mozambican folklore and nature into poetic stories.", "wiki": "Mia Couto"},
    ],
    "ZWE": [
        {"name": "Kirsty Coventry", "role": "Olympic Swimming Champion", "note": "Harare-born swimmer who won seven Olympic medals (two golds)—the most decorated Olympian in African history—and was elected IOC President in 2025!", "wiki": "Kirsty Coventry"},
        {"name": "Tsitsi Dangarembga", "role": "Novelist & Filmmaker", "note": "Mutoko-born author of the classic coming-of-age novel 'Nervous Conditions' and Booker Prize finalist.", "wiki": "Tsitsi Dangarembga"},
    ],
    "ZMB": [
        {"name": "Kenneth Kaunda", "role": "Founding President", "note": "Guitar-playing teacher and statesman ('KK') who led Zambia peacefully to independence in 1964.", "wiki": "Kenneth Kaunda"},
        {"name": "Barbra Banda", "role": "Olympic Soccer Star", "note": "Lusaka-born striker who made Olympic history by scoring back-to-back hat-tricks at Tokyo 2020 and another at Paris 2024!", "wiki": "Barbra Banda"},
    ],
    "BWA": [
        {"name": "Letsile Tebogo", "role": "Olympic 200m Gold Medalist", "note": "Kanye-born sprinter who won Botswana's FIRST-EVER Olympic gold medal (200m) at Paris 2024—sparking a national holiday!", "wiki": "Letsile Tebogo"},
        {"name": "Sir Seretse Khama", "role": "Founding President", "note": "Visionary first president of Botswana (1966–1980) who turned a poor landlocked nation into one of Africa's most stable democracies.", "wiki": "Seretse Khama"},
    ],
    "UGA": [
        {"name": "Joshua Cheptegei", "role": "Olympic Gold & World Record Runner", "note": "Kapchorwa-born distance superstar holding BOTH the 5,000m and 10,000m world records and winning Olympic gold in 2021 and 2024!", "wiki": "Joshua Cheptegei"},
        {"name": "Phiona Mutesi", "role": "Chess Champion ('Queen of Katwe')", "note": "Grew up in Kampala's Katwe neighborhood, learned chess at age 9, and represented Uganda at four Chess Olympiads—inspiring Disney's 'Queen of Katwe!'", "wiki": "Phiona Mutesi"},
    ],
    "RWA": [
        {"name": "Paul Kagame", "role": "President", "note": "Led Rwanda's post-1994 reconstruction into a clean, tech-forward hub known for community clean-ups and medical delivery drones.", "wiki": "Paul Kagame"},
        {"name": "Louise Mushikiwabo", "role": "Diplomat", "note": "Kigali-born stateswoman serving as Secretary-General of the International Organisation of La Francophonie (88 member states).", "wiki": "Louise Mushikiwabo"},
    ],
    "MWI": [
        {"name": "William Kamkwamba", "role": "Inventor ('The Boy Who Harnessed the Wind')", "note": "At age 14 in rural Malawi, he built a working electricity-generating windmill purely from library books and bicycle scrap!", "wiki": "William Kamkwamba"},
        {"name": "Joyce Banda", "role": "First Female President of Malawi", "note": "Educator and grassroots women's advocate who served as Malawi's president from 2012 to 2014.", "wiki": "Joyce Banda"},
    ],
    "MUS": [
        {"name": "Sir Seewoosagur Ramgoolam", "role": "Father of the Nation", "note": "Physician and statesman who led Mauritius peacefully to independence in 1968 and championed free universal education.", "wiki": "Seewoosagur Ramgoolam"},
        {"name": "Ameenah Gurib-Fakim", "role": "Biodiversity Scientist & Former President", "note": "Internationally honored chemist researching African medicinal plants who served as Mauritius's first female president (2015–2018).", "wiki": "Ameenah Gurib-Fakim"},
    ],
    "SYC": [
        {"name": "Sir James Mancham", "role": "Founding President", "note": "Advocate of island diplomacy and peaceful tourism who became independent Seychelles' first president in 1976.", "wiki": "James Mancham"},
        {"name": "Lissa Labiche", "role": "African Games High-Jump Champion", "note": "Seychellois Olympian who won high-jump gold at the 2015 African Games and was named Seychelles Female Athlete of the Year!", "wiki": "Lissa Labiche"},
    ],
    "CPV": [
        {"name": "Cesária Évora", "role": "'Barefoot Diva' & Grammy-Winning Singer", "note": "Mindelo-born vocalist who sang barefoot on stages worldwide, sharing Cabo Verde's soulful morna music with millions!", "wiki": "Cesária Évora"},
        {"name": "Amílcar Cabral", "role": "Agronomist & Independence Thinker", "note": "Soil scientist and poet who inspired Cabo Verde and Guinea-Bissau's independence movements.", "wiki": "Amílcar Cabral"},
    ],
    "ERI": [
        {"name": "Biniam Girmay", "role": "Tour de France Green Jersey Champion", "note": "Asmara-born cyclist who made global sports history in 2024 as the FIRST Black African rider to win a Tour de France stage AND the Green Jersey!", "wiki": "Biniam Girmay"},
        {"name": "Zersenay Tadese", "role": "Olympic Medalist & Half-Marathon Legend", "note": "Won Eritrea's first-ever Olympic medal (Athens 2004) and held the world half-marathon record for eight years!", "wiki": "Zersenay Tadese"},
    ],
    "SOM": [
        {"name": "Sir Mo Farah", "role": "Four-Time Olympic Gold Runner", "note": "Born in Mogadishu, became one of the greatest distance runners in Olympic history with back-to-back 5,000m and 10,000m doubles!", "wiki": "Mo Farah"},
        {"name": "Nuruddin Farah", "role": "Neustadt Prize Novelist", "note": "Baidoa-born author acclaimed worldwide for his vivid novels exploring Somali society and storytelling.", "wiki": "Nuruddin Farah"},
    ],
    "LBR": [
        {"name": "Ellen Johnson Sirleaf", "role": "Nobel Peace Prize Laureate & Former President", "note": "Became Africa's FIRST elected female head of state in 2006 and co-won the 2011 Nobel Peace Prize for peacebuilding.", "wiki": "Ellen Johnson Sirleaf"},
        {"name": "George Weah", "role": "Ballon d'Or Winner & Former President", "note": "Monrovia-born soccer legend—the ONLY African player to win FIFA's Ballon d'Or—who later served as President of Liberia (2018–2024)!", "wiki": "George Weah"},
    ],
    "SLE": [
        {"name": "Sengbe Pieh (Joseph Cinqué)", "role": "Freedom Hero", "note": "Mende leader of the 1839 Amistad freedom case whose victory before the U.S. Supreme Court let him return home to Sierra Leone.", "wiki": "Joseph Cinqué"},
        {"name": "Kelvin Doe (DJ Focus)", "role": "Youth Self-Taught Engineer", "note": "At age 13 in Freetown, built his own batteries, generator, and community FM radio transmitter from scrap parts—becoming the youngest person ever invited to MIT's Visiting Practitioner program!", "wiki": "Kelvin Doe"},
    ],
    "BEN": [
        {"name": "Angélique Kidjo", "role": "Five-Time Grammy-Winning Singer", "note": "Ouidah-born musical powerhouse and UNICEF Goodwill Ambassador who blends Beninese rhythms with global pop and champions girls' education!", "wiki": "Angélique Kidjo"},
        {"name": "King Béhanzin", "role": "Historic King of Dahomey", "note": "Remembered as a symbol of Beninese independence and defender of the Kingdom of Dahomey in the 1890s.", "wiki": "Béhanzin"},
    ],
    "BFA": [
        {"name": "Diébédo Francis Kéré", "role": "Pritzker Prize Architect", "note": "Born in Gando, Burkina Faso, he built his village's first naturally cooled clay-brick primary school and became the FIRST African architect to win the Pritzker Prize (2022)!", "wiki": "Diébédo Francis Kéré"},
        {"name": "Hugues Fabrice Zango", "role": "Olympic & World Triple Jump Champion", "note": "Ouagadougou-born electrical engineering PhD student who won Burkina Faso's first-ever Olympic medal (Tokyo 2020) and 2023 World Gold!", "wiki": "Hugues Fabrice Zango"},
    ],
    "NER": [
        {"name": "Abdoul Razak Issoufou", "role": "Olympic Taekwondo Medalist", "note": "Niamey-born world champion who won Olympic silver at Rio 2016—Niger's highest Olympic finish ever!", "wiki": "Abdoul Razak Issoufou"},
        {"name": "Bombino (Omara Moctar)", "role": "Grammy-Nominated Tuareg Guitarist", "note": "Agadez-born desert-rock guitar virtuoso who shares Tuareg poetry and music around the world.", "wiki": "Bombino (musician)"},
    ],
    "TCD": [
        {"name": "Mahamat-Saleh Haroun", "role": "Cannes-Winning Film Director", "note": "Abéché-born filmmaker whose poignant films brought Chadian cinema to international acclaim at the Cannes Film Festival.", "wiki": "Mahamat-Saleh Haroun"},
        {"name": "Hindou Oumarou Ibrahim", "role": "Geographer & Climate Advocate", "note": "Mbororo pastoralist geographer who maps shrinking Lake Chad with Indigenous elders to help communities adapt to climate change!", "wiki": "Hindou Oumarou Ibrahim"},
    ],
    "GAB": [
        {"name": "Pierre-Emerick Aubameyang", "role": "African Footballer of the Year", "note": "Gabon's all-time top soccer scorer and Premier League Golden Boot winner.", "wiki": "Pierre-Emerick Aubameyang"},
        {"name": "Ruddy Zang Milama", "role": "African Championships Sprint Gold Medalist", "note": "Port-Gentil-born Olympic sprinter who won 100m gold at the 2012 African Championships and World Indoor 60m bronze!", "wiki": "Ruddy Zang Milama"},
    ],
    "COG": [
        {"name": "Alain Mabanckou", "role": "Award-Winning Novelist", "note": "Pointe-Noire-born author of witty, heartfelt novels taught at UCLA and awarded France's Prix Renaudot.", "wiki": "Alain Mabanckou"},
        {"name": "Serge Ibaka", "role": "NBA Champion", "note": "Brazzaville-born basketball shot-blocking star who won the 2019 NBA Championship with the Toronto Raptors.", "wiki": "Serge Ibaka"},
    ],
    "BDI": [
        {"name": "Francine Niyonsaba", "role": "Olympic 800m Silver Medalist", "note": "Ruyigi-born world indoor champion and two-time World Championships silver medalist.", "wiki": "Francine Niyonsaba"},
        {"name": "Khadja Nin", "role": "Singer & UNICEF Goodwill Ambassador", "note": "Burundian vocalist who sings in Kirundi, Swahili, and French, sharing East African music globally and advocating for children's education!", "wiki": "Khadja Nin"},
    ],
    "TGO": [
        {"name": "Emmanuel Adebayor", "role": "African Footballer of the Year", "note": "Lomé-born striker who led Togo to its historic first-ever FIFA World Cup appearance (2006) and starred across Europe's top clubs.", "wiki": "Emmanuel Adebayor"},
        {"name": "Benjamin Boukpeti", "role": "Olympic Canoe Slalom Medalist", "note": "Won Togo's first-ever Olympic medal (bronze in whitewater kayak slalom) at Beijing 2008!", "wiki": "Benjamin Boukpeti"},
    ],
    "GMB": [
        {"name": "Sir Dawda Jawara", "role": "Veterinarian & Founding President", "note": "Guided The Gambia peacefully to independence in 1965 and championed the African Charter on Human and Peoples' Rights.", "wiki": "Dawda Jawara"},
        {"name": "Sona Jobarteh", "role": "Master Kora Virtuoso & Educator", "note": "First professional female kora harpist from a West African griot family, who founded The Gambia's first academy teaching traditional music!", "wiki": "Sona Jobarteh"},
    ],
    "GIN": [
        {"name": "Mory Kanté", "role": "Kora Musician", "note": "Kissidougou-born griot whose electrifying kora hit 'Yéké Yéké' became the first African single to sell over a million copies in Europe!", "wiki": "Mory Kanté"},
        {"name": "Naby Keïta", "role": "UEFA Champions League-Winning Midfielder", "note": "Conakry-born captain of Guinea's national soccer team who won the UEFA Champions League and Premier League with Liverpool!", "wiki": "Naby Keïta"},
    ],
    "GNB": [
        {"name": "Luís Cabral", "role": "First President", "note": "Bissau-born co-founder of the independence movement who became Guinea-Bissau's first president in 1973.", "wiki": "Luís Cabral"},
        {"name": "Ansu Fati", "role": "Soccer Star", "note": "Born in Bissau, became the youngest goalscorer in UEFA Champions League history at age 17!", "wiki": "Ansu Fati"},
    ],
    "GNQ": [
        {"name": "Emilio Nsue", "role": "AFCON Golden Boot Winner & Soccer Captain", "note": "Captain of Equatorial Guinea's national soccer team who finished as top scorer of the 2023 Africa Cup of Nations!", "wiki": "Emilio Nsue"},
        {"name": "Donato Ndongo-Bidyogo", "role": "Novelist & Historian", "note": "Acclaimed writer helping bring Equatorial Guinean literature in Spanish to readers worldwide.", "wiki": "Donato Ndongo-Bidyogo"},
    ],
    "CAF": [
        {"name": "Barthélemy Boganda", "role": "Founding Father", "note": "Designed the national flag and envisioned a peaceful, united Central Africa before independence in 1960.", "wiki": "Barthélemy Boganda"},
        {"name": "Geoffrey Kondogbia", "role": "Soccer Captain", "note": "Star midfielder who captains the Central African Republic national team and invests in youth sports back home.", "wiki": "Geoffrey Kondogbia"},
    ],
    "LSO": [
        {"name": "King Moshoeshoe I", "role": "Founder of the Basotho Nation", "note": "Brilliant 19th-century diplomat-king who united diverse clans atop Thaba Bosiu fortress and preserved Lesotho's mountain kingdom.", "wiki": "Moshoeshoe I"},
        {"name": "Thomas Mofolo", "role": "Pioneering Novelist", "note": "Author of 'Chaka' (1925), one of the earliest and most influential modern novels written in an African language (Sesotho)!", "wiki": "Thomas Mofolo"},
    ],
    "SWZ": [
        {"name": "King Sobhuza II", "role": "Longest-Reigning Monarch in Verified History", "note": "Led Eswatini to independence in 1968 and reigned for an extraordinary 82 years (1899–1982)!", "wiki": "Sobhuza II"},
        {"name": "Richard E. Grant", "role": "Oscar-Nominated Actor", "note": "Born and raised in Mbabane, Eswatini, acclaimed for films including 'Can You Ever Forgive Me?' and 'Star Wars.'", "wiki": "Richard E. Grant"},
    ],
    "MRT": [
        {"name": "Moktar Ould Daddah", "role": "First President", "note": "Led Mauritania into independence in 1960 and founded the modern coastal capital of Nouakchott.", "wiki": "Moktar Ould Daddah"},
        {"name": "Abderrahmane Sissako", "role": "Oscar-Nominated Film Director", "note": "Kiffa-born filmmaker whose acclaimed drama 'Timbuktu' won seven César Awards and earned an Academy Award nomination.", "wiki": "Abderrahmane Sissako"},
    ],
    "DJI": [
        {"name": "Abdourahman Waberi", "role": "Novelist & Essayist", "note": "Djibouti City-born internationally acclaimed author whose imaginative novels have been translated into a dozen languages!", "wiki": "Abdourahman Waberi"},
        {"name": "Ayanleh Souleiman", "role": "World Indoor 1500m Champion", "note": "Djibouti-born middle-distance champion who won 2014 World Indoor gold and multiple Diamond League titles.", "wiki": "Ayanleh Souleiman"},
    ],
    "COM": [
        {"name": "El Fardou Ben Nabouhane", "role": "Soccer Star", "note": "Led Comoros to its historic fairy-tale knockout-stage run at its debut 2021 Africa Cup of Nations!", "wiki": "El Fardou Ben Nabouhane"},
        {"name": "Azali Assoumani", "role": "President & Former African Union Chair", "note": "Mitsoudjé-born statesman who served as Chairperson of the African Union (2023–2024), representing the Comoros on the global stage.", "wiki": "Azali Assoumani"},
    ],
    "STP": [
        {"name": "Alda do Espírito Santo", "role": "Poet & Independence Leader", "note": "Celebrated Santomean poet who wrote the lyrics to São Tomé and Príncipe's national anthem and led its first National Assembly.", "wiki": "Alda do Espírito Santo"},
        {"name": "Sir Arthur Eddington", "role": "Astrophysicist (Historic 1919 Eclipse)", "note": "Traveled to Príncipe Island in 1919 to photograph a total solar eclipse—proving Einstein's General Relativity right on Santomean soil!", "wiki": "Arthur Eddington"},
    ],
    "REU": [
        {"name": "Roland Garros", "role": "Aviation Pioneer", "note": "Born in Saint-Denis, Réunion in 1888, he made the FIRST nonstop flight across the Mediterranean Sea (1913)—the French Open tennis stadium is named after him!", "wiki": "Roland Garros (aviator)"},
        {"name": "Edmond Albius", "role": "Botanical Genius (Age 12!)", "note": "At JUST 12 YEARS OLD on Réunion in 1841, Edmond Albius invented the hand-pollination technique that made vanilla farming possible worldwide!", "wiki": "Edmond Albius"},
    ],
    "MYT": [
        {"name": "Zéna M'Déré", "role": "Civic Leader", "note": "Led Mayotte's famous 'Chatouilleuses' women's movement that championed public investment and Mayotte's choice to stay with France.", "wiki": "Zéna M'Déré"},
        {"name": "Estelle Youssouffa", "role": "Journalist & Member of Parliament", "note": "Mahoran journalist and elected deputy in the French National Assembly championing clean water, schools, and island voices for Mayotte.", "wiki": "Estelle Youssouffa"},
    ],
    "SHN": [
        {"name": "Napoleon Bonaparte", "role": "Famous Exiled Historical Figure", "note": "Spent his final six years (1815–1821) at Longwood House on Saint Helena, dictating memoirs read around the world.", "wiki": "Napoleon"},
        {"name": "Edmond Halley", "role": "Astronomer (Halley's Comet)", "note": "At age 20 in 1676, set up an observatory on Saint Helena to create the first telescopic star map of the entire Southern Hemisphere sky!", "wiki": "Edmond Halley"},
    ],
    "IOT": [
        {"name": "Olivier Bancoult", "role": "Chagossian Community Leader", "note": "Born on Peros Banhos in the Chagos Archipelago, led a decades-long peaceful legal campaign for Chagossian rights and return.", "wiki": "Olivier Bancoult"},
        {"name": "Pedro Mascarenhas", "role": "16th-Century Navigator", "note": "Portuguese explorer who charted the remote Indian Ocean atolls and islands in the early 1500s.", "wiki": "Pedro Mascarenhas"},
    ],
}

# Clean up any placeholder typo in MAF / BHS_UNUSED
FAMOUS_PEOPLE_AMERICAS_AFRICA.pop("BHS_UNUSED", None)
FAMOUS_PEOPLE_AMERICAS_AFRICA["MAF"] = [
    {"name": "Louis Constant Fleming", "role": "First President of Saint-Martin", "note": "Led northern Saint-Martin during its 2007 transition into an autonomous French overseas collectivity.", "wiki": "Louis Constant Fleming"},
    {"name": "Daniel Gibbs", "role": "Former President of Saint-Martin", "note": "Saint-Martin-born statesman who represented Saint-Martin and Saint-Barthélemy in the French National Assembly and guided Hurricane Irma recovery.", "wiki": "Daniel Gibbs"},
]
FAMOUS_PEOPLE_AMERICAS_AFRICA["SPM"][0]["name"] = "Jacques Cartier"

# Wikipedia portrait title overrides for existing curated famousPeople entries
# whose display name includes multiple people, nicknames, or parentheticals
CURATED_PERSON_WIKI_OVERRIDES: dict[str, str] = {
    "An Chang-ho (Historical Korean Heritage)": "Ahn Changho",
    "Sejong the Great": "Sejong the Great",
    "Srinivasa Ramanujan": "Srinivasa Ramanujan",
    "APJ Abdul Kalam": "A. P. J. Abdul Kalam",
    "A. P. J. Abdul Kalam": "A. P. J. Abdul Kalam",
    "BTS & Bong Joon-ho": "Bong Joon-ho",
    "Hayao Miyazaki & Studio Ghibli": "Hayao Miyazaki",
    "Wright Brothers": "Wright brothers",
    "Katherine Johnson": "Katherine Johnson",
    "Marie Curie (Maria Skłodowska)": "Marie Curie",
    "Nicolaus Copernicus": "Nicolaus Copernicus",
    "Tenzing Norgay": "Tenzing Norgay",
    "Sir Edmund Hillary": "Edmund Hillary",
    "Cathy Freeman": "Cathy Freeman",
    "Steve Irwin": "Steve Irwin",
    "Wangari Maathai": "Wangari Maathai",
    "Eliud Kipchoge": "Eliud Kipchoge",
    "Nelson Mandela": "Nelson Mandela",
    "Miriam Makeba": "Miriam Makeba",
    "Wole Soyinka": "Wole Soyinka",
    "Chimamanda Ngozi Adichie": "Chimamanda Ngozi Adichie",
    "Malala Yousafzai": "Malala Yousafzai",
    "Abdus Salam": "Abdus Salam",
    "Dua Lipa & Majlinda Kelmendi": "Majlinda Kelmendi",
    "Mahmoud Darwish": "Mahmoud Darwish",
    "Hadraawi (Mohamed Ibrahim Warsame)": "Hadraawi",
    "Rauf Denktaş": "Rauf Denktaş",
    "Hafiz & Omar Khayyam": "Omar Khayyam",
    "Maryam Mirzakhani": "Maryam Mirzakhani",
    "Naguib Mahfouz": "Naguib Mahfouz",
    "Ahmed Zewail": "Ahmed Zewail",
    "Ibn Battuta": "Ibn Battuta",
    "Fatima al-Fihri": "Fatima al-Fihri",
    "Bob Marley": "Bob Marley",
    "Usain Bolt": "Usain Bolt",
    "Gabriel García Márquez": "Gabriel García Márquez",
    "Shakira": "Shakira",
    "Pablo Neruda": "Pablo Neruda",
    "Gabriela Mistral": "Gabriela Mistral",
    "Mario Vargas Llosa": "Mario Vargas Llosa",
    "Lionel Messi": "Lionel Messi",
    "Jorge Luis Borges": "Jorge Luis Borges",
    "Celia Cruz": "Celia Cruz",
    "José Martí": "José Martí",
    "Haile Gebrselassie": "Haile Gebrselassie",
    "Abebe Bikila": "Abebe Bikila",
    "Kofi Annan": "Kofi Annan",
    "Kwame Nkrumah": "Kwame Nkrumah",
    "Julius Nyerere": "Julius Nyerere",
    "Patrice Lumumba": "Patrice Lumumba",
    "Denis Mukwege": "Denis Mukwege",
    "Frankie Fredericks": "Frankie Fredericks",
    "R.A. Kartini": "Kartini",
    "Manny Pacquiao": "Manny Pacquiao",
    "José Rizal": "José Rizal",
    "Fe del Mundo": "Fe del Mundo",
    "Lee Kuan Yew": "Lee Kuan Yew",
    "Michelle Yeoh": "Michelle Yeoh",
    "P. Ramlee": "P. Ramlee",
    "Ang Lee": "Ang Lee",
    "Morris Chang": "Morris Chang",
    "Audrey Tang": "Audrey Tang",
    "Nadia Murad": "Nadia Murad",
    "Albert Einstein": "Albert Einstein",
    "Ada Lovelace": "Ada Lovelace",
    "Galileo Galilei": "Galileo Galilei",
    "Leonardo da Vinci": "Leonardo da Vinci",
    "Miguel de Cervantes": "Miguel de Cervantes",
    "Pablo Picasso": "Pablo Picasso",
    "Antoni Gaudí": "Antoni Gaudí",
    "Wolfgang Amadeus Mozart": "Wolfgang Amadeus Mozart",
    "Lise Meitner": "Lise Meitner",
    "Hedy Lamarr": "Hedy Lamarr",
    "Hans Christian Andersen": "Hans Christian Andersen",
    "Niels Bohr": "Niels Bohr",
    "Ole Kirk Christiansen": "Ole Kirk Christiansen",
    "Cleopatra VII": "Cleopatra",
    "Empress Taytu Betul": "Taytu Betul",
    "King Sejong the Great": "Sejong the Great",
    "Prince Sultan bin Salman": "Sultan bin Salman Al Saud",
    "Queen Ranavalona III": "Ranavalona III",
    "Dr. Denis Mukwege": "Denis Mukwege",
    "Sir W. Arthur Lewis": "W. Arthur Lewis",
    "Lisa (Lalisa Manobal)": "Lisa (rapper)",
    "Bombino (Omara Moctar)": "Bombino (musician)",
    "Pak Du-ik": "Pak Doo-ik",
    "Agustín Barrios Mangoré": "Agustín Barrios",
    "Trưng Sisters (Trưng Trắc & Trưng Nhị)": "Trưng sisters",
}

# Verified direct Wikimedia Commons File: titles for famous people whose portraits
# come from Wikidata P18, multi-language Wikipedias, or direct Commons archives
# (or where enwiki's default pageimage was missing/non-solo/a stamp).
PERSON_COMMONS_FILES: dict[str, str] = {
    "Andy Griffiths": "File:Andy Griffiths 2019 Texas Book Festival.jpg",
    "Fazlur Rahman Khan": "File:Fazlur Khan (14396319747).jpg",
    "Rigoberta Menchú": "File:Rigoberta Menchu 2009 cropped.jpg",
    "Pia Mia": "File:Pia Mia 2019 by Glenn Francis (cropped).jpg",
    "Walter Rodney": "File:Zomachi Walter Rodney.jpg",
    "Maryam Mirzakhani": "File:Maryam Mirzakhani in Seoul 2014.jpg",
    "King Sejong the Great": "File:020250905 Statue of King Sejong the Great.jpg",
    "Sir W. Arthur Lewis": "File:Arthur Lewis (1915-1991).jpg",
    "Fatima al-Fihri": "File:Fatima Fihria (cropped).jpg",
    "Louis Constant Fleming": "File:Louis Constant Fleming.jpg",
    "Ahmad ibn Majid": "File:Négociant musulman de Mascate.jpg",
    "Nizar Qabbani": "File:Nizar qabbani 01.jpg",
    "Walter Lini": "File:Walter Lini profile 1983 (cropped).jpg",
    "Agustín Barrios Mangoré": "File:Agustín Barrios 1922.jpg",
    "Luis Suárez": "File:Luis Suárez 2018.jpg",
    "Empress Taytu Betul": "File:Taytu Betul.jpg",
    "Hakeem Olajuwon": "File:Hakeem Olajuwon 20 June 1984 San Angelo Standard-Times (cropped).jpg",
    "Toktar Aubakirov": "File:ToktarAwbakirov 140x190.jpg",
    "Frankie Fredericks": "File:Osaka07 Opening Frankie Fredericks.jpg",
    "Sir Jacob Vouza": "File:Sir Jacob Vouza memorial at Rove, Honiara Solomon Islands.jpg",
    "Mary Prince": "File:The History of A West Indian Slave, Mary Prince Front Cover.jpg",
    "Thomas Mofolo": "File:Sketch of Thomas Mofolo by Frédéric Christol 1911.png",
    "Frantz Fanon": "File:Photograph of Frantz Fanon from Black Skin White Masks (1967) dust jacket.webp",
}
