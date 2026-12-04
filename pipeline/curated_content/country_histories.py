"""Curated, strictly chronological, specific historical event timelines for
countries & territories beyond the flagship CURATED_COUNTRIES set.

Every timeline lists concrete, dated historical events in ascending chronological
order — no generic placeholders!
"""

from __future__ import annotations

COUNTRY_HISTORIES: dict[str, list[dict]] = {
    # ==================== EUROPE ====================
    "LVA": [
        {"year": "1201", "title": "Founding of Riga & Hanseatic Trade", "summary": "Bishop Albert founded Riga on the Daugava River; the city joined the Hanseatic League and grew into a major Baltic trading port."},
        {"year": "1918", "title": "Proclamation of Latvian Independence", "summary": "Following World War I, the People's Council declared the independent Republic of Latvia on November 18, 1918."},
        {"year": "1940–1991", "title": "WWII Occupations & The Baltic Way", "summary": "Occupied during WWII and absorbed into the Soviet Union, Latvians joined Estonians and Lithuanians in the 1989 Baltic Way human chain (675 km long!) and restored independence in 1991."},
        {"year": "2004 & 2014", "title": "NATO, EU & Eurozone Membership", "summary": "Latvia joined NATO and the European Union in 2004, and adopted the Euro as its currency in 2014."},
    ],
    "EST": [
        {"year": "1219", "title": "Battle of Lindanise & Founding of Modern Tallinn", "summary": "Danish King Valdemar II captured the hillfort of Lindanise—giving Tallinn its name ('Taani linn' / Danish Town) and inspiring Denmark's Dannebrog flag legend."},
        {"year": "1918", "title": "Estonian Declaration of Independence", "summary": "Estonia declared independence on February 24, 1918, securing freedom in the 1918–1920 War of Independence."},
        {"year": "1987–1991", "title": "The Singing Revolution", "summary": "Hundreds of thousands of Estonians gathered at Tallinn Song Festival Grounds to sing banned patriotic songs peacefully until independence was restored in August 1991."},
        {"year": "2004", "title": "Joining NATO, the EU & Digital Pioneer Era", "summary": "Estonia joined NATO and the EU in 2004 and became the first nation to hold legally binding nationwide online voting (2005)."},
    ],
    "LTU": [
        {"year": "1253", "title": "Coronation of King Mindaugas", "summary": "Mindaugas united Baltic tribes into the Kingdom of Lithuania; by the 1400s the Grand Duchy of Lithuania stretched from the Baltic Sea to the Black Sea."},
        {"year": "1569", "title": "Union of Lublin (Polish–Lithuanian Commonwealth)", "summary": "Lithuania and Poland formed one of Europe's largest and most religiously tolerant Renaissance states, adopting Europe's first written constitution in 1791."},
        {"year": "1918", "title": "Act of Independence of Lithuania", "summary": "On February 16, 1918, the Council of Lithuania proclaimed an independent democratic state after more than a century of Russian imperial rule."},
        {"year": "1990", "title": "First Republic to Leave the Soviet Union", "summary": "On March 11, 1990, Lithuania became the very first Soviet republic to declare the restoration of its independence, later joining NATO and the EU in 2004."},
    ],
    "HUN": [
        {"year": "896 & 1000", "title": "Magyar Settlement & Crown of Saint Stephen", "summary": "Prince Árpád led the Magyars into the Carpathian Basin (896), and King Stephen I founded the Christian Kingdom of Hungary in the year 1000."},
        {"year": "1867", "title": "Formation of Austria-Hungary", "summary": "The Austro-Hungarian Compromise created a dual monarchy; Buda and Pest united into grand Budapest in 1873."},
        {"year": "1956", "title": "Hungarian Revolution of 1956", "summary": "Students and citizens in Budapest staged a courageous nationwide uprising for democracy before Soviet tanks crushed the revolt."},
        {"year": "1989 & 2004", "title": "Opening the Iron Curtain & Joining the EU", "summary": "Hungary cut the barbed-wire border fence with Austria in 1989—helping trigger the fall of the Berlin Wall—and joined the EU in 2004."},
    ],
    "HRV": [
        {"year": "925", "title": "Coronation of King Tomislav", "summary": "Tomislav united coastal Dalmatia and inland Pannonia into the medieval Kingdom of Croatia."},
        {"year": "1358–1808", "title": "Republic of Ragusa (Dubrovnik)", "summary": "Dubrovnik flourished as an independent maritime trading republic that abolished the slave trade in 1416—one of the earliest states in Europe to do so."},
        {"year": "1991–1995", "title": "Independence from Yugoslavia", "summary": "Croatia declared independence on June 25, 1991, enduring the Homeland War before regaining full territorial control in 1995."},
        {"year": "2013 & 2023", "title": "EU, Eurozone & Schengen Membership", "summary": "Croatia joined the European Union in 2013 and entered both the Eurozone and passport-free Schengen Area on January 1, 2023."},
    ],
    "SRB": [
        {"year": "1217", "title": "Medieval Kingdom of Serbia", "summary": "Stefan the First-Crowned established the medieval Serbian kingdom, reaching its cultural height under Emperor Dušan in the 1300s."},
        {"year": "1389", "title": "Battle of Kosovo", "summary": "Serbian forces clashed with the expanding Ottoman Empire at Kosovo Polje, leading to centuries of Ottoman rule in the Balkans."},
        {"year": "1804–1878", "title": "Serbian Uprisings & Full Independence", "summary": "Revolts led by Karađorđe and Miloš Obrenović won Serbian autonomy, with full international independence recognized at the 1878 Congress of Berlin."},
        {"year": "1918 & 2006", "title": "Yugoslavia & Modern Republic of Serbia", "summary": "Serbia anchored Yugoslavia from 1918 until its 1990s breakup, becoming an independent sovereign republic again after Montenegro's peaceful 2006 split."},
    ],
    "ROU": [
        {"year": "106 CE", "title": "Roman Conquest of Dacia", "summary": "Emperor Trajan incorporated ancient Dacia into the Roman Empire, leaving the Latin language roots that shaped modern Romanian."},
        {"year": "1859 & 1877", "title": "Unification of Wallachia & Moldavia", "summary": "Prince Alexandru Ioan Cuza united the principalities in 1859, and Romania won independence from the Ottoman Empire in 1877."},
        {"year": "1918", "title": "The Great Union (Marea Unire)", "summary": "On December 1, 1918, Transylvania united with the Kingdom of Romania, creating modern Romania's borders."},
        {"year": "1989 & 2007", "title": "Romanian Revolution & EU Membership", "summary": "A nationwide revolution ended Nicolae Ceaușescu's dictatorship in December 1989; Romania later joined NATO (2004) and the EU (2007)."},
    ],
    "BGR": [
        {"year": "681", "title": "Founding of the First Bulgarian Empire", "summary": "Khan Asparuh established Bulgaria south of the Danube; under Tsar Simeon I it became the cradle of the Cyrillic alphabet."},
        {"year": "1878", "title": "Liberation from Ottoman Rule", "summary": "After nearly five centuries under the Ottoman Empire, the Russo-Turkish War restored an autonomous Bulgarian state."},
        {"year": "1943", "title": "Rescue of Bulgarian Jews (WWII)", "summary": "Lawmakers, clergy, and everyday citizens blocked deportation orders, saving nearly 48,000 Bulgarian Jews during World War II."},
        {"year": "1989 & 2007", "title": "Democratic Transition & EU Accession", "summary": "Bulgaria transitioned peacefully to multiparty democracy in 1989 and joined NATO (2004) and the European Union (2007)."},
    ],
    "SVK": [
        {"year": "833", "title": "Great Moravia & Arrival of Cyril and Methodius", "summary": "Principality of Nitra joined Great Moravia, where scholars Saints Cyril and Methodius introduced the first Slavic written alphabet in 863."},
        {"year": "1918", "title": "Formation of Czechoslovakia", "summary": "Following World War I and the collapse of Austria-Hungary, Slovaks and Czechs united to found democratic Czechoslovakia."},
        {"year": "1989", "title": "The Velvet Revolution", "summary": "Peaceful protests across Bratislava and Prague ended communist single-party rule without bloodshed."},
        {"year": "1993 & 2004", "title": "Velvet Divorce & Joining the EU", "summary": "Czechoslovakia peacefully split into Slovakia and Czechia on January 1, 1993; Slovakia joined NATO and the EU in 2004 and adopted the Euro in 2009."},
    ],
    "SVN": [
        {"year": "658", "title": "Principality of Carantania", "summary": "Early Alpine Slavs formed Carantania—famous for the Prince's Stone inauguration ritual where leaders swore oaths to free farmers."},
        {"year": "1550", "title": "First Printed Books in Slovene", "summary": "Reformer Primož Trubar printed Catechismus and Abecedarium, establishing the written Slovene language."},
        {"year": "1991", "title": "Independence & Ten-Day War", "summary": "After 95% of voters backed independence, Slovenia declared sovereignty on June 25, 1991, winning a brief Ten-Day War to leave Yugoslavia."},
        {"year": "2004 & 2007", "title": "EU, NATO & First New Eurozone Member", "summary": "Slovenia joined the EU and NATO in 2004 and became the first former Yugoslav nation to adopt the Euro (2007)."},
    ],
    "BLR": [
        {"year": "862", "title": "Principality of Polotsk", "summary": "First recorded in the Primary Chronicle, Polotsk became an early cultural and trading center along the Dvina River."},
        {"year": "1517", "title": "Francysk Skaryna's Printed Bible", "summary": "Scholar Francysk Skaryna printed the first books in an East Slavic language, spreading literacy across the Grand Duchy of Lithuania."},
        {"year": "1941–1944", "title": "Devastation in World War II", "summary": "Belarus suffered some of WWII's heaviest losses—losing roughly a quarter of its population and hundreds of villages during the Nazi occupation."},
        {"year": "1991", "title": "Belavezha Accords & Independence", "summary": "Signed in Belarus's Białowieża Forest in December 1991, the Belavezha Accords dissolved the Soviet Union and made Belarus an independent republic."},
    ],
    "MDA": [
        {"year": "1359", "title": "Principality of Moldavia", "summary": "Founded east of the Carpathians and later defended famously by Prince Stephen the Great (Ștefan cel Mare) in the 1400s."},
        {"year": "1812", "title": "Treaty of Bucharest (Bessarabia)", "summary": "The eastern half of Moldavia (Bessarabia) was ceded to the Russian Empire before uniting with Romania in 1918 and becoming a Soviet republic in 1940."},
        {"year": "1991", "title": "Declaration of Independence", "summary": "Moldova declared independence from the USSR on August 27, 1991, adopting Romanian as its national language and joining the UN in 1992."},
        {"year": "2022", "title": "EU Candidate Status", "summary": "Following democratic reforms, the European Union granted Moldova official EU candidate country status in June 2022."},
    ],
    "BIH": [
        {"year": "1189", "title": "Charter of Ban Kulin", "summary": "Bosnian ruler Ban Kulin signed a landmark trade treaty with Dubrovnik—the oldest surviving state document written in Bosnian Cyrillic."},
        {"year": "1566", "title": "Completion of Stari Most in Mostar", "summary": "Ottoman architect Mimar Hayruddin completed Mostar's iconic single-arch stone bridge across the Neretva River."},
        {"year": "1914", "title": "Assassination in Sarajevo", "summary": "The June 28, 1914 assassination of Archduke Franz Ferdinand in Sarajevo triggered the diplomatic crisis that sparked World War I."},
        {"year": "1992–1995", "title": "Independence, Bosnian War & Dayton Accords", "summary": "After declaring independence from Yugoslavia in 1992, a tragic three-year war ended with the 1995 Dayton Peace Agreement establishing Bosnia's modern shared governance."},
    ],
    "MNE": [
        {"year": "1493", "title": "Cetinje Printing Press", "summary": "Ruler Đurađ Crnojević opened the first state-run South Slavic printing house in Cetinje, publishing the Oktoih book."},
        {"year": "1878", "title": "Congress of Berlin Recognition", "summary": "After centuries of mountainous resistance against Ottoman control, European powers formally recognized Montenegro as an independent principality."},
        {"year": "2006", "title": "Peaceful Restoration of Independence", "summary": "Voters narrowly approved separating from the State Union of Serbia and Montenegro in a peaceful May 2006 referendum."},
        {"year": "2017", "title": "NATO Membership", "summary": "Montenegro became NATO's 29th member state in June 2017 while continuing European Union accession negotiations."},
    ],
    "MKD": [
        {"year": "886", "title": "Ohrid Literary School", "summary": "Saint Clement of Ohrid founded one of Europe's earliest medieval universities and helped develop the Cyrillic alphabet on the shores of Lake Ohrid."},
        {"year": "1903", "title": "Ilinden Uprising & Kruševo Republic", "summary": "Rebels launched an uprising against Ottoman rule, briefly establishing the democratic Kruševo Republic—still celebrated every August 2."},
        {"year": "1991", "title": "Peaceful Independence from Yugoslavia", "summary": "Voters approved independence on September 8, 1991, making it the only Yugoslav republic to separate without armed conflict."},
        {"year": "2019 & 2020", "title": "Prespa Agreement & NATO Membership", "summary": "Resolving a 27-year naming dispute with Greece via the Prespa Agreement, the country became North Macedonia in 2019 and joined NATO in 2020."},
    ],
    "ALB": [
        {"year": "1443–1468", "title": "Skanderbeg's Resistance", "summary": "National hero Gjergj Kastrioti (Skanderbeg) united Albanian principalities in the League of Lezhë to defend against the Ottoman Empire for 25 years."},
        {"year": "1912", "title": "Declaration of Independence at Vlorë", "summary": "Ismail Qemali raised the double-headed black eagle flag in Vlorë on November 28, 1912, declaring Albania independent."},
        {"year": "1944–1991", "title": "Isolation & Fall of Communism", "summary": "After decades of strict isolation under Enver Hoxha, student protests in Tirana brought multiparty democracy in 1991."},
        {"year": "2009", "title": "NATO Membership", "summary": "Albania joined NATO in 2009 and began formal European Union accession talks in 2022."},
    ],
    "LUX": [
        {"year": "963", "title": "Founding of Lucilinburhuc Castle", "summary": "Count Siegfried acquired the rocky Bock cliff above the Alzette River, building the fortress that gave Luxembourg its name."},
        {"year": "1867", "title": "Treaty of London Neutrality", "summary": "Major European powers guaranteed Luxembourg's perpetual independence and dismantled its vast hilltop fortress walls."},
        {"year": "1957", "title": "Founding Member of the European Union", "summary": "Alongside France, West Germany, Italy, Belgium, and the Netherlands, Luxembourg co-founded the European Economic Community—forerunner of the EU."},
        {"year": "2020", "title": "World's First Free Nationwide Public Transit", "summary": "On February 29, 2020, Luxembourg became the first country on Earth to make all public buses, trains, and trams free for everyone."},
    ],
    "MLT": [
        {"year": "c. 3600 BCE", "title": "Megalithic Temples of Ġgantija & Ħaġar Qim", "summary": "Prehistoric islanders built massive freestanding limestone temples—among the oldest standing stone structures in human history!"},
        {"year": "1565", "title": "The Great Siege of Malta", "summary": "The Knights of St. John and Maltese defenders withstood a four-month Ottoman siege, afterwards building the fortified capital of Valletta."},
        {"year": "1942", "title": "George Cross Award in World War II", "summary": "For enduring relentless Axis air raids as a vital Mediterranean lifeline, the entire island of Malta received Britain's George Cross—still shown on its flag!"},
        {"year": "1964 & 2004", "title": "Independence & EU Membership", "summary": "Malta gained independence from Britain in 1964, became a republic in 1974, and joined the European Union in 2004."},
    ],
    "AND": [
        {"year": "1278", "title": "The Paréage Co-Principality Charter", "summary": "A medieval peace treaty placed Andorra under joint co-princes—the Bishop of Urgell in Spain and the Count of Foix (later the President of France)!"},
        {"year": "1419", "title": "Creation of the Council of the Land", "summary": "Andorrans established the Consell de la Terra, one of Europe's oldest continuously operating parliaments."},
        {"year": "1993", "title": "First Written Constitution & UN Entry", "summary": "Voters adopted a modern democratic constitution transforming Andorra into a parliamentary co-principality and joined the United Nations."},
    ],
    "MCO": [
        {"year": "1297", "title": "House of Grimaldi Takes the Rock", "summary": "François Grimaldi disguised himself as a Franciscan monk to capture the fortress of Monaco, beginning Europe's longest-reigning dynasty."},
        {"year": "1861", "title": "Franco-Monegasque Treaty & Monte Carlo", "summary": "France formally recognized Monaco's sovereignty, and Prince Charles III opened the Monte Carlo resort to fund the tiny nation without income taxes."},
        {"year": "1929", "title": "Inaugural Monaco Grand Prix", "summary": "Race cars roared through Monte Carlo's tight harbor streets for the first time, launching motorsport's most famous street race."},
        {"year": "1993", "title": "United Nations Membership", "summary": "Monaco joined the United Nations as a full member state while leading marine conservation initiatives through Prince Albert II's foundation."},
    ],
    "SMR": [
        {"year": "301 CE", "title": "Traditional Founding by Saint Marinus", "summary": "According to tradition, stonemason Marinus established a hilltop refuge on Mount Titano—making San Marino the world's oldest surviving republic!"},
        {"year": "1600", "title": "Statutes of 1600", "summary": "San Marino enacted its written legal statutes, widely regarded as the world's oldest written constitutional framework still in use."},
        {"year": "1861", "title": "Abraham Lincoln Named Honorary Citizen", "summary": "U.S. President Abraham Lincoln wrote praising San Marino as proof that 'government founded on republican principles is capable of being so administered as to be secure and enduring.'"},
        {"year": "1992", "title": "Joining the United Nations", "summary": "After 1,691 years of unbroken independence, San Marino became a full UN member state in March 1992."},
    ],
    "LIE": [
        {"year": "1719", "title": "Imperial Principality of Liechtenstein Created", "summary": "Emperor Charles VI united Schellenberg and Vaduz into the Principality of Liechtenstein for the House of Liechtenstein."},
        {"year": "1866", "title": "Full Independence & Neutrality", "summary": "Following the dissolution of the German Confederation, Liechtenstein became fully sovereign and disbanded its army in 1868 to remain permanently neutral."},
        {"year": "1923", "title": "Customs Union with Switzerland", "summary": "Liechtenstein adopted the Swiss franc and forged a close economic and open-border customs treaty with neighboring Switzerland."},
        {"year": "1990", "title": "UN Membership", "summary": "Liechtenstein joined the United Nations in 1990 and the European Economic Area in 1995."},
    ],
    "VAT": [
        {"year": "1506–1626", "title": "Building of St. Peter's Basilica & Sistine Chapel", "summary": "Renaissance masters including Michelangelo, Raphael, and Bramante created St. Peter's dome and the Sistine Chapel frescoes."},
        {"year": "1929", "title": "The Lateran Treaty", "summary": "Signed between Italy and the Holy See, the Lateran Treaty created Vatican City as the world's smallest independent sovereign state (0.49 km²)."},
        {"year": "1984", "title": "UNESCO World Heritage Designation", "summary": "Vatican City became the only entire country in the world inscribed as a single UNESCO World Heritage site."},
    ],
    "GIB": [
        {"year": "711", "title": "Arrival of Tariq ibn Ziyad (Jabal Tariq)", "summary": "Umayyad commander Tariq ibn Ziyad landed at the towering limestone promontory—giving Gibraltar its name from Arabic 'Jabal Tariq' (Mountain of Tariq)."},
        {"year": "1713", "title": "Treaty of Utrecht", "summary": "Following the War of the Spanish Succession, Spain ceded Gibraltar to Great Britain in perpetuity."},
        {"year": "1967 & 2002", "title": "Sovereignty Referendums", "summary": "In two democratic referendums, over 98% of Gibraltarians voted to remain a self-governing British Overseas Territory."},
    ],
    "FRO": [
        {"year": "c. 825", "title": "Norse Settlers & Løgting Parliament", "summary": "Viking settlers from Norway established farms and founded the Løgting assembly at Tinganes—one of the world's oldest parliamentary bodies."},
        {"year": "1948", "title": "Home Rule Act with Denmark", "summary": "Following WWII British administration, Denmark granted the Faroe Islands wide self-governance over fisheries, education, and Faroese language."},
        {"year": "2020", "title": "Eysturoy Subsea Tunnel & Roundabout", "summary": "The Faroe Islands opened the world's first undersea traffic roundabout 187 meters beneath the North Atlantic Ocean floor!"},
    ],
    "ALA": [
        {"year": "1856", "title": "Treaty of Paris Demilitarization", "summary": "After the Crimean War, international powers declared the Åland archipelago permanently demilitarized and neutral."},
        {"year": "1921", "title": "League of Nations Autonomy Settlement", "summary": "The League of Nations peacefully resolved a Finland–Sweden dispute by keeping Åland under Finnish sovereignty while guaranteeing Swedish-speaking self-rule."},
    ],
    "IMN": [
        {"year": "979", "title": "Founding of Tynwald Parliament", "summary": "Norse-Gaelic islanders established Tynwald, the world's oldest continuously meeting parliament, still convening outdoors every July 5 on Tynwald Hill."},
        {"year": "1881", "title": "Pioneer of Women's Voting Rights", "summary": "The Isle of Man became the first national parliament in the world to grant women property owners the right to vote in a general election."},
        {"year": "1907", "title": "First Isle of Man TT Motorcycle Race", "summary": "Inaugurated the world-famous Tourist Trophy road race around the island's mountain course."},
    ],
    "JEY": [
        {"year": "1204", "title": "Loyalty to the English Crown", "summary": "When Normandy joined France, the Channel Islands remained loyal to the English Crown as a self-governing Crown Dependency."},
        {"year": "1781", "title": "Battle of Jersey", "summary": "Local militia and British troops defeated a French invasion force at Royal Square in St. Helier."},
        {"year": "1940–1945", "title": "WWII Occupation & Liberation Day", "summary": "As the only British soil occupied by Germany during WWII, Jersey celebrates Liberation Day every May 9."},
    ],
    "GGY": [
        {"year": "1204", "title": "Self-Governing Bailiwick", "summary": "Guernsey retained its ancient Norman customary laws and local States parliament while remaining linked to the British Crown."},
        {"year": "1855–1870", "title": "Victor Hugo Writes Les Misérables", "summary": "Exiled French author Victor Hugo lived at Hauteville House in St. Peter Port, completing his world-famous novel Les Misérables."},
        {"year": "1945", "title": "WWII Liberation Day", "summary": "After five years of wartime occupation, Guernsey was liberated peacefully on May 9, 1945."},
    ],
    "SJM": [
        {"year": "1596", "title": "Discovery by Willem Barentsz", "summary": "Dutch explorer Willem Barentsz sighted the jagged Arctic peaks and named the largest island Spitsbergen ('Pointed Mountains')."},
        {"year": "1920", "title": "The Svalbard Treaty", "summary": "An international treaty recognized Norwegian sovereignty over Svalbard while allowing citizens of all signatory nations visa-free access for peaceful science and commerce."},
        {"year": "2008", "title": "Opening of the Svalbard Global Seed Vault", "summary": "Built deep inside an Arctic permafrost mountain, the 'Doomsday Seed Vault' safeguards over 1.2 million backup crop seed samples for all humanity."},
    ],

    # ==================== ASIA ====================
    "GEO": [
        {"year": "c. 6000 BCE", "title": "World's Oldest Known Winemaking", "summary": "Neolithic villages south of Tbilisi fermented grape wine in buried clay qvevri jars—the earliest winemaking evidence found on Earth."},
        {"year": "1008–1213", "title": "Georgian Golden Age (King David & Queen Tamar)", "summary": "King David the Builder and Queen Tamar presided over a flourishing Silk Road kingdom, cathedrals, and poet Shota Rustaveli's epic poem."},
        {"year": "1918 & 1991", "title": "First Republic & Post-Soviet Independence", "summary": "Georgia proclaimed a democratic republic in 1918 (giving women full voting rights) and restored independence from the Soviet Union on April 9, 1991."},
        {"year": "2003", "title": "The Rose Revolution", "summary": "Peaceful protests carrying roses led to democratic reforms, anti-corruption modernization, and closer ties with Europe."},
    ],
    "ARM": [
        {"year": "301 CE", "title": "First Nation to Adopt Christianity as State Religion", "summary": "King Tiridates III adopted Christianity under Gregory the Illuminator, shaping millennia of Armenian monastery architecture and art."},
        {"year": "405 CE", "title": "Invention of the Armenian Alphabet", "summary": "Scholar Mesrop Mashtots created the unique 38-letter Armenian script still used in schools and books 1,600 years later!"},
        {"year": "1915", "title": "The Armenian Genocide", "summary": "During World War I, up to 1.5 million Armenians perished under Ottoman persecution, creating a large global Armenian diaspora."},
        {"year": "1991", "title": "Restoration of Independence", "summary": "Following a 99% referendum vote, Armenia declared independence from the Soviet Union on September 21, 1991."},
    ],
    "AZE": [
        {"year": "1846", "title": "World's First Mechanized Oil Well at Baku", "summary": "Drilling at Bibi-Heybat sparked the 19th-century Baku oil boom, turning the Caspian city into an architectural and energy crossroads."},
        {"year": "1918", "title": "First Democratic Republic in the Muslim World", "summary": "On May 28, 1918, the Azerbaijan Democratic Republic became the first secular parliamentary republic in the Muslim-majority world and granted women full suffrage."},
        {"year": "1991", "title": "Independence from the Soviet Union", "summary": "Azerbaijan restored its sovereignty in October 1991 and developed major Caspian energy pipelines connecting Central Asia and Europe."},
    ],
    "KAZ": [
        {"year": "1465", "title": "Founding of the Kazakh Khanate", "summary": "Khans Kerei and Janibek united nomadic steppe tribes into the Kazakh Khanate along vital Silk Road trade routes."},
        {"year": "1957 & 1961", "title": "Sputnik & Yuri Gagarin Launch from Baikonur", "summary": "Baikonur Cosmodrome on the Kazakh steppe launched humanity's first satellite (1957) and first human spaceflight (1961)."},
        {"year": "1991", "title": "Independence & Nuclear Disarmament", "summary": "Kazakhstan declared independence on December 16, 1991, and voluntarily closed the Semipalatinsk test site and gave up the world's 4th-largest nuclear arsenal."},
        {"year": "1997", "title": "Astana Becomes the New Capital", "summary": "The national capital moved north from Almaty to futuristic Astana on the Ishim River."},
    ],
    "UZB": [
        {"year": "c. 820 CE", "title": "Islamic Golden Age & Birth of Algebra", "summary": "Scholars from Khwarazm and Bukhara—including al-Khwarizmi (algebra/algorithms) and Ibn Sina (Avicenna, medicine)—transformed global science."},
        {"year": "1370–1449", "title": "Timurid Renaissance in Samarkand", "summary": "Emir Timur and his astronomer grandson Ulugh Beg turned Samarkand into a dazzling Silk Road capital of turquoise-tiled madrasas and star observatories."},
        {"year": "1991", "title": "Independence of Uzbekistan", "summary": "Uzbekistan declared independence from the Soviet Union on August 31, 1991, reviving its Silk Road architectural heritage."},
    ],
    "KGZ": [
        {"year": "840 CE", "title": "Yenisei Kyrgyz Khaganate", "summary": "Early Kyrgyz horse nomads rose to prominence across Central Asia, inspiring the monumental oral Epic of Manas."},
        {"year": "1876", "title": "Incorporation into the Russian Empire", "summary": "Following the fall of the Kokand Khanate, the Tian Shan region came under Russian and later Soviet rule."},
        {"year": "1991", "title": "Independence of the Kyrgyz Republic", "summary": "Kyrgyzstan declared independence on August 31, 1991, developing a lively parliamentary and mountain eco-tourism culture."},
    ],
    "TJK": [
        {"year": "875–999", "title": "The Samanid Empire", "summary": "Ismail Samani presided over a Persian-speaking Golden Age of poetry (Rudaki), science, and Silk Road trade—honored today on Tajikistan's currency."},
        {"year": "1991–1997", "title": "Independence & Peace Accord", "summary": "Tajikistan declared independence from the USSR on September 9, 1991, later achieving a UN-brokered peace agreement in 1997."},
        {"year": "2018", "title": "Rogun Dam & Mountain Hydropower Era", "summary": "Tajikistan began generating power at Rogun Dam—designed to be the tallest dam in the world—tapping glacial Pamir rivers."},
    ],
    "TKM": [
        {"year": "c. 1100", "title": "Merv — Jewel of the Silk Road", "summary": "The oasis city of Merv in modern Turkmenistan briefly grew into one of the largest cities on Earth, boasting ten renowned libraries."},
        {"year": "1971", "title": "Darvaza Gas Crater Ignites", "summary": "A Soviet drilling rig collapsed into a natural gas cavern in the Karakum Desert; geologists lit it to stop gas fumes, and it has glowed ever since!"},
        {"year": "1991 & 1995", "title": "Independence & Permanent Neutrality", "summary": "Turkmenistan declared independence in October 1991, and the UN General Assembly formally recognized its status of Permanent Neutrality in 1995."},
    ],
    "AFG": [
        {"year": "c. 500 BCE–600 CE", "title": "Crossroads of the Silk Road & Gandhara Art", "summary": "Bactria and the Bamiyan Valley connected India, Persia, Greece, and China, fostering vibrant Greco-Buddhist art and caravan cities."},
        {"year": "1747", "title": "Founding of the Durrani Empire", "summary": "Ahmad Shah Durrani united Afghan tribes in Kandahar, laying the foundations of the modern Afghan state."},
        {"year": "1919", "title": "Treaty of Rawalpindi (Full Independence)", "summary": "Following the Third Anglo-Afghan War, King Amanullah Khan secured full diplomatic independence on August 19, 1919."},
        {"year": "1979–2021", "title": "Decades of Conflict & Political Upheaval", "summary": "Following the 1979 Soviet invasion, civil war, a 20-year U.S./NATO mission (2001–2021), and the Taliban's return to Kabul in 2021, Afghans continue seeking peace and education."},
    ],
    "IRQ": [
        {"year": "c. 3500–3200 BCE", "title": "Cradle of Civilization (Sumer & Uruk)", "summary": "Between the Tigris and Euphrates rivers, ancient Sumerians built the world's first cities, invented cuneiform writing, and created the wheel!"},
        {"year": "c. 1754 BCE", "title": "Code of Hammurabi in Babylon", "summary": "Babylonian King Hammurabi carved one of history's earliest written law codes onto a tall black diorite stone pillar."},
        {"year": "762–1258", "title": "Baghdad's House of Wisdom", "summary": "Caliph al-Mansur founded the round city of Baghdad, whose House of Wisdom library united Arab, Persian, Greek, and Indian scholars in science and math."},
        {"year": "1932 & 2005", "title": "Modern Independence & Federal Constitution", "summary": "Iraq gained independence from the British Mandate in 1932 and adopted a new federal parliamentary constitution in 2005."},
    ],
    "SYR": [
        {"year": "c. 2500 BCE", "title": "Ancient Ebla & Damascus", "summary": "The kingdom of Ebla preserved 17,000 clay library tablets, and Damascus became one of the oldest continuously inhabited cities on Earth."},
        {"year": "661–750", "title": "Capital of the Umayyad Caliphate", "summary": "Damascus served as the vibrant capital of the Umayyad Empire, leaving architectural treasures like the Great Mosque of Damascus."},
        {"year": "1946", "title": "Independence from French Mandate", "summary": "The last foreign troops departed on April 17, 1946—still celebrated as Evacuation Day."},
        {"year": "2011–2024", "title": "Syrian Civil War & End of Assad Rule", "summary": "Pro-democracy protests in 2011 escalated into a devastating civil war; in December 2024 opposition forces toppled Bashar al-Assad's regime, beginning a new transition."},
    ],
    "LBN": [
        {"year": "c. 1200–800 BCE", "title": "Phoenician Maritime Traders & Alphabet", "summary": "Coastal cities Byblos, Sidon, and Tyre sailed the entire Mediterranean and spread the phonetic alphabet that inspired modern Western writing."},
        {"year": "1943", "title": "Independence & National Pact", "summary": "Lebanon declared independence from France on November 22, 1943, establishing a multi-confessional parliamentary system."},
        {"year": "1975–1990", "title": "Lebanese Civil War & Taif Agreement", "summary": "A 15-year civil war devastated Beirut until the 1989 Taif Agreement restored peace and sparked downtown Beirut's reconstruction."},
    ],
    "OMN": [
        {"year": "1650", "title": "Yaruba Dynasty & Indian Ocean Maritime Empire", "summary": "Omani sailors expelled Portuguese forts from Muscat and built a far-reaching trading empire stretching to Zanzibar in East Africa."},
        {"year": "1744", "title": "Founding of the Al Busaid Dynasty", "summary": "Imam Ahmad bin Said established the Al Busaid dynasty—still ruling Oman peacefully nearly 300 years later."},
        {"year": "1970", "title": "Omani Renaissance under Sultan Qaboos", "summary": "Starting in 1970, Oman transformed from having just three schools and 10 km of paved road into a modern, peaceful nation of universities and highways."},
    ],
    "YEM": [
        {"year": "c. 900 BCE", "title": "Kingdom of Saba (Sheba) & Marib Dam", "summary": "Ancient Sabaean engineers built the colossal Great Dam of Marib, turning Yemen's desert valleys into fertile frankincense and spice gardens."},
        {"year": "1400s–1500s", "title": "Mocha Coffee Port", "summary": "Yemeni Sufi scholars pioneered roasting and brewing coffee beans, exporting 'Mocha' coffee worldwide from the Red Sea port of Al-Makha!"},
        {"year": "1990", "title": "Unification of North and South Yemen", "summary": "On May 22, 1990, the Yemen Arab Republic and People's Democratic Republic of Yemen united into the modern Republic of Yemen."},
    ],
    "KWT": [
        {"year": "1752", "title": "Founding of the House of Al-Sabah", "summary": "Pearl-diving and dhow-trading clans around Kuwait Bay chose Sabah I as leader, turning Kuwait into a bustling Persian Gulf port."},
        {"year": "1938", "title": "Discovery of the Burgan Oil Field", "summary": "Geologists struck oil at Burgan—one of the largest oil fields on Earth—funding free schools, hospitals, and desalination plants."},
        {"year": "1961", "title": "Independence & Constitution", "summary": "Kuwait ended its British protectorate treaty on June 19, 1961, and adopted the Gulf's first elected National Assembly in 1962."},
        {"year": "1990–1991", "title": "Gulf War Liberation", "summary": "Following Iraq's August 1990 invasion, a 35-nation UN-backed coalition liberated Kuwait in February 1991."},
    ],
    "QAT": [
        {"year": "1878", "title": "Unification under Sheikh Jassim bin Mohammed Al Thani", "summary": "Sheikh Jassim united Qatari tribes on December 18, 1878—still celebrated every year as Qatar National Day."},
        {"year": "1971", "title": "Full Independence & North Field Gas Discovery", "summary": "Qatar gained full independence from Britain on September 3, 1971, the same year geologists discovered the giant North Field natural gas reserve."},
        {"year": "2022", "title": "First FIFA World Cup in the Middle East", "summary": "Qatar hosted the 2022 FIFA World Cup in Doha and Lusail, welcoming fans from across the globe."},
    ],
    "BHR": [
        {"year": "c. 2200 BCE", "title": "Ancient Dilmun Civilization", "summary": "Bahrain was the heart of the Bronze Age Dilmun trading empire connecting Mesopotamia and the Indus Valley, leaving over 100,000 ancient burial mounds."},
        {"year": "1932", "title": "First Oil Discovery on the Arabian Side of the Gulf", "summary": "Jabal al-Dukhan produced the Arabian Gulf's first oil gusher in 1932, launching the region's modern economic era."},
        {"year": "1971", "title": "Independence of Bahrain", "summary": "Bahrain declared full independence from British protection on August 15, 1971, later linking to Saudi Arabia via the 25-km King Fahd Causeway (1986)."},
    ],
    "BGD": [
        {"year": "1500s–1700s", "title": "Bengal Subah — Global Textile Center", "summary": "Bengal became one of the world's wealthiest silk and cotton muslin producers before coming under British East India Company rule after the 1757 Battle of Plassey."},
        {"year": "1952", "title": "Bengali Language Movement (Ekushey February)", "summary": "Students in Dhaka marched to protect the Bengali language on February 21, 1952—inspiring UNESCO's International Mother Language Day celebrated worldwide!"},
        {"year": "1971", "title": "Bangladesh Liberation War & Independence", "summary": "Following a nine-month war of independence from Pakistan, Bangladesh emerged as a sovereign nation on December 16, 1971."},
        {"year": "2006", "title": "Nobel Peace Prize for Microcredit", "summary": "Muhammad Yunus and Grameen Bank won the Nobel Peace Prize for pioneering microcredit banking to fight rural poverty."},
    ],
    "LKA": [
        {"year": "c. 377 BCE", "title": "Ancient Kingdom of Anuradhapura", "summary": "King Pandukabhaya founded Anuradhapura, where Buddhism arrived in 247 BCE along with a sapling of the sacred Bodhi tree—still alive today!"},
        {"year": "477–495 CE", "title": "Building of Sigiriya Sky Palace", "summary": "King Kashyapa constructed a fortified palace, mirror wall, and water gardens atop the sheer 200-meter volcanic rock column of Sigiriya."},
        {"year": "1948", "title": "Independence from Britain", "summary": "Ceylon gained peaceful independence on February 4, 1948, and elected Sirimavo Bandaranaike in 1960 as the WORLD'S FIRST female prime minister!"},
        {"year": "1972 & 2009", "title": "Republic of Sri Lanka & End of Civil War", "summary": "Renamed Sri Lanka in 1972, the island endured a 26-year civil conflict that ended in 2009, opening a path toward rebuilding and tourism."},
    ],
    "KHM": [
        {"year": "802–1431", "title": "The Khmer Empire & Angkor Wat", "summary": "King Jayavarman II founded the Khmer Empire; in the 1100s Suryavarman II built Angkor Wat—the largest religious monument ever constructed."},
        {"year": "1953", "title": "Independence from France", "summary": "Led by King Norodom Sihanouk, Cambodia gained peaceful independence from French colonial rule on November 9, 1953."},
        {"year": "1975–1979", "title": "Khmer Rouge Tragedy & Recovery", "summary": "Pol Pot's Khmer Rouge regime caused devastating loss of life before being ousted in 1979; UN-backed peace accords in 1991 restored Cambodia's monarchy and elections."},
    ],
    "LAO": [
        {"year": "1353", "title": "Kingdom of Lan Xang ('Land of a Million Elephants')", "summary": "King Fa Ngum united Lao principalities along the Mekong River into the flourishing Buddhist kingdom of Lan Xang centered at Luang Prabang."},
        {"year": "1953", "title": "Full Independence from France", "summary": "Laos achieved full independence through the Franco-Lao Treaty on October 22, 1953."},
        {"year": "1975", "title": "Founding of the Lao People's Democratic Republic", "summary": "Following the Vietnam War era, the Pathet Lao established the Lao PDR; since 1997 Laos has been an active member of ASEAN."},
    ],
    "MMR": [
        {"year": "1044", "title": "Pagan Kingdom & Thousands of Pagodas", "summary": "King Anawrahta unified the Irrawaddy River valley and built over 2,000 brick Buddhist temples across the plains of Bagan."},
        {"year": "1948", "title": "Independence from Britain", "summary": "Following independence leader Aung San's negotiations, Burma became an independent republic on January 4, 1948."},
        {"year": "1989 & 2021", "title": "Renaming to Myanmar & Political Crisis", "summary": "The country adopted the name Myanmar in 1989; after a brief democratic opening (2011–2020), a 2021 military coup sparked ongoing nationwide resistance."},
    ],
    "BRN": [
        {"year": "1485–1524", "title": "Golden Age of Sultan Bolkiah", "summary": "The Bruneian Empire reached its peak, stretching across Borneo and parts of the southern Philippines as a wealthy spice-trade hub."},
        {"year": "1929", "title": "Oil Discovery at Seria", "summary": "Rich petroleum deposits discovered along Brunei's coast funded free healthcare, housing, and education for citizens."},
        {"year": "1984", "title": "Full Independence from Britain", "summary": "Brunei Darussalam resumed full international sovereignty on January 1, 1984, and joined ASEAN the same week."},
    ],
    "TLS": [
        {"year": "1515", "title": "Portuguese Arrival & Sandalwood Trade", "summary": "Portuguese traders arrived in Timor seeking fragrant sandalwood, beginning over four centuries of Portuguese colonial influence."},
        {"year": "1999", "title": "UN-Supervised Independence Referendum", "summary": "After 24 years of Indonesian occupation, 78.5% of Timorese voters courageously voted for independence in a UN referendum."},
        {"year": "2002", "title": "First New Nation of the 21st Century", "summary": "On May 20, 2002, Timor-Leste officially became the first new sovereign country born in the 21st century!"},
    ],
    "MDV": [
        {"year": "1153", "title": "Maldivian Sultanate Established", "summary": "Positioned along ancient Indian Ocean spice routes, the coral atolls formed a unified maritime sultanate famous for cowrie-shell currency."},
        {"year": "1965", "title": "Independence from Britain", "summary": "The Maldives gained full independence on July 26, 1965, and transitioned to a republic in 1968."},
        {"year": "2009", "title": "World's First Underwater Cabinet Meeting", "summary": "President Mohamed Nasheed held a cabinet meeting in scuba gear underwater to alert the world to rising sea levels threatening low-lying island nations!"},
    ],
    "HKG": [
        {"year": "1842", "title": "Treaty of Nanking", "summary": "Following the First Opium War, Hong Kong Island became a British trading port that grew into a major international financial harbor."},
        {"year": "1997", "title": "Handover to China ('One Country, Two Systems')", "summary": "On July 1, 1997, sovereignty transferred peacefully from the United Kingdom to China as a Special Administrative Region with its own currency and legal traditions."},
        {"year": "2018", "title": "Opening of the Hong Kong–Zhuhai–Macau Bridge", "summary": "Completed the 55-kilometer sea-crossing bridge-and-tunnel system—one of the longest sea crossings on Earth!"},
    ],
    "MAC": [
        {"year": "1557", "title": "Portuguese Trading Settlement Founded", "summary": "Ming Dynasty officials permitted Portuguese merchants to establish Macau—becoming Europe's oldest permanent settlement in East Asia."},
        {"year": "1602–1640", "title": "Construction of St. Paul's Church", "summary": "Japanese and local artisans carved the dramatic stone facade of St. Paul's, blending European Baroque and East Asian motifs."},
        {"year": "1999", "title": "Return to China as Special Administrative Region", "summary": "On December 20, 1999, Portugal peacefully returned Macau to China under the 'One Country, Two Systems' framework."},
    ],

    # ==================== AMERICAS ====================
    "GTM": [
        {"year": "c. 200–900 CE", "title": "Classic Maya Civilization at Tikal", "summary": "Maya cities like Tikal and El Mirador built towering limestone temple pyramids, astronomical observatories, and written hieroglyphic histories."},
        {"year": "1821", "title": "Independence from Spain", "summary": "Central America declared independence on September 15, 1821; Guatemala later became a standalone republic in 1847."},
        {"year": "1996", "title": "Peace Accords Signed", "summary": "A UN-brokered peace treaty ended Guatemala's 36-year civil conflict and recognized the cultural and language rights of Indigenous Maya peoples."},
    ],
    "BLZ": [
        {"year": "c. 600 CE", "title": "Ancient Maya City of Caracol", "summary": "Caracol in western Belize grew into a mighty Maya metropolis of over 100,000 people with stone causeways and terraced farms."},
        {"year": "1798", "title": "Battle of St. George's Caye", "summary": "Settlers and emancipated Baymen defended the coast against a Spanish fleet—still celebrated every September 10."},
        {"year": "1981", "title": "Independence as Belize", "summary": "Formerly British Honduras, Belize gained full independence on September 21, 1981, and established the world's first jaguar preserve (Cockscomb Basin) in 1986."},
    ],
    "HND": [
        {"year": "426–822 CE", "title": "Ancient Maya Kingdom of Copán", "summary": "Sixteen Maya kings of Copán carved intricate stone portraits and the longest known Maya hieroglyphic staircase."},
        {"year": "1821 & 1838", "title": "Independence & Central American Federation", "summary": "Honduran hero Francisco Morazán championed a united Central America after 1821 independence before Honduras became an independent republic in 1838."},
        {"year": "1982", "title": "Modern Democratic Constitution", "summary": "Honduras returned to civilian democratic elections and in 2022 inaugurated Xiomara Castro as its first female president."},
    ],
    "SLV": [
        {"year": "c. 600 CE", "title": "Joya de Cerén ('Pompeii of the Americas')", "summary": "Volcanic ash preserved a vibrant Maya farming village intact, showing everyday houses, gardens, and clay pots from 1,400 years ago!"},
        {"year": "1821", "title": "Central American Independence", "summary": "San Salvador played a leading role in Central America's 1821 independence from Spain."},
        {"year": "1992", "title": "Chapultepec Peace Accords", "summary": "Signed in Mexico City, the UN-mediated accords ended El Salvador's 12-year civil war and rebuilt democratic institutions."},
    ],
    "NIC": [
        {"year": "1524", "title": "Founding of Granada & León", "summary": "Spanish colonists founded Granada beside Lake Nicaragua—one of the oldest European cities in continental Central America."},
        {"year": "1821 & 1838", "title": "Independence from Spain", "summary": "Nicaragua won independence in 1821 and became a sovereign republic in 1838; poet Rubén Darío later sparked the Latin American Modernismo literary movement."},
        {"year": "1979 & 1990", "title": "Sandinista Revolution & 1990 Elections", "summary": "The 1979 revolution ended the Somoza dictatorship; in 1990 Violeta Chamorro became the Americas' first elected female president."},
    ],
    "PAN": [
        {"year": "1513", "title": "First European Sighting of the Pacific Ocean", "summary": "Guided by Indigenous leaders across Panama's narrow jungle isthmus, Vasco Núñez de Balboa reached the Pacific coast."},
        {"year": "1903", "title": "Independence of Panama", "summary": "Panama separated from Colombia on November 3, 1903, paving the way for the construction of the interoceanic canal."},
        {"year": "1914", "title": "Opening of the Panama Canal", "summary": "The steamer SS Ancon made the first official ocean-to-ocean transit through the giant locks, transforming global shipping."},
        {"year": "1999 & 2016", "title": "Canal Handover & Expansion", "summary": "Under the Torrijos–Carter Treaties, Panama assumed full control of the Canal on December 31, 1999, and opened giant Neo-Panamax locks in 2016."},
    ],
    "HTI": [
        {"year": "1791–1804", "title": "The Haitian Revolution", "summary": "Led by Toussaint Louverture and Jean-Jacques Dessalines, enslaved Africans won the ONLY successful large-scale slave revolt in history!"},
        {"year": "1804", "title": "World's First Independent Black Republic", "summary": "On January 1, 1804, Haiti declared independence—becoming the second independent nation in the Americas and abolishing slavery permanently."},
        {"year": "2010", "title": "Port-au-Prince Earthquake & Global Relief", "summary": "A devastating magnitude 7.0 earthquake struck near Port-au-Prince, prompting an unprecedented international rebuilding effort."},
    ],
    "DOM": [
        {"year": "1496", "title": "Founding of Santo Domingo", "summary": "Santo Domingo became the oldest continuously inhabited European city in the Americas, home to the New World's first university (1538) and cathedral."},
        {"year": "1844", "title": "Independence Led by Juan Pablo Duarte", "summary": "Founding fathers Juan Pablo Duarte, Francisco del Rosario Sánchez, and Matías Ramón Mella proclaimed the Dominican Republic on February 27, 1844."},
        {"year": "1960–1961", "title": "The Mirabal Sisters & End of Dictatorship", "summary": "The courage of the Mirabal sisters ('Las Mariposas') helped end Rafael Trujillo's dictatorship—inspiring the UN's International Day for the Elimination of Violence against Women."},
    ],
    "TTO": [
        {"year": "1838–1845", "title": "Emancipation & Arrival of Indian Heritage", "summary": "Following emancipation, African, Indian, Indigenous, Chinese, and European communities blended into Trinidad & Tobago's vibrant multicultural society."},
        {"year": "1930s", "title": "Invention of the Steelpan", "summary": "Musicians in Port of Spain hammered repurposed oil barrels into tuned percussion instruments, creating Carnival's signature sound."},
        {"year": "1962", "title": "Independence from Britain", "summary": "Led by scholar-statesman Eric Williams, Trinidad and Tobago gained independence on August 31, 1962, becoming a republic in 1976."},
    ],
    "BRB": [
        {"year": "1639", "title": "Founding of the Barbados House of Assembly", "summary": "Established one of the oldest continuously operating parliamentary legislatures in the Western Hemisphere."},
        {"year": "1966", "title": "Independence Led by Errol Barrow", "summary": "Barbados gained independence from Britain on November 30, 1966, investing heavily in universal public education."},
        {"year": "2021", "title": "Transition to a Parliamentary Republic", "summary": "On November 30, 2021, Barbados became a republic with Dame Sandra Mason as its first president while remaining in the Commonwealth."},
    ],
    "BHS": [
        {"year": "1492", "title": "Lucayan Taíno & First Landfall of Columbus", "summary": "Christopher Columbus made his first landfall in the Americas on the Lucayan island of Guanahaní (San Salvador) on October 12, 1492."},
        {"year": "1718", "title": "End of the 'Pirate Republic' of Nassau", "summary": "Royal Governor Woodes Rogers cleared Nassau harbor of Golden Age pirates like Blackbeard, adopting the motto 'Expulsis Piratis – Restituta Commercia.'"},
        {"year": "1973", "title": "Independence of The Bahamas", "summary": "Led by Prime Minister Lynden Pindling, The Bahamas became an independent Commonwealth realm on July 10, 1973."},
    ],
    "GUY": [
        {"year": "1763", "title": "Berbice Uprising Led by Cuffy", "summary": "Freedom fighter Cuffy (Kofi) led one of the earliest large-scale antislavery uprisings in the Americas, honored today as Guyana's national hero."},
        {"year": "1966", "title": "Independence from Britain", "summary": "Formerly British Guiana, Guyana became independent on May 26, 1966, and the 'Co-operative Republic of Guyana' in 1970."},
        {"year": "2015–Present", "title": "Offshore Energy Boom & Rainforest Conservation", "summary": "Major offshore discoveries made Guyana one of the world's fastest-growing economies while keeping over 85% of its land covered in intact Amazon rainforest."},
    ],
    "SUR": [
        {"year": "1667", "title": "Treaty of Breda (Suriname for New Amsterdam!)", "summary": "In a famous colonial swap, the Dutch traded New Amsterdam (modern New York City!) to England in exchange for Suriname!"},
        {"year": "1760", "title": "Maroon Freedom Treaties", "summary": "Ndyuka and Saramaka Maroons who escaped into the Amazon interior won historic peace treaties recognizing their free autonomous communities."},
        {"year": "1975", "title": "Independence from the Netherlands", "summary": "Suriname gained peaceful independence on November 25, 1975, celebrating its remarkably diverse Afro-Surinamese, Indo-Surinamese, Javanese, Indigenous, and Dutch heritage."},
    ],
    "GUF": [
        {"year": "1643", "title": "Founding of Cayenne", "summary": "French settlers established Cayenne along the South American Atlantic coast alongside Indigenous Kali'na, Wayana, and Palikur communities."},
        {"year": "1946", "title": "Becomes an Overseas Department of France", "summary": "On March 19, 1946, French Guiana ceased being a colony and became an integral department of France with full French citizenship and parliamentary representation."},
        {"year": "1968", "title": "Opening of the Guiana Space Centre at Kourou", "summary": "Because Kourou sits just 5° north of the Equator, Earth's rotation gives rockets an extra speed boost—making it Europe's launchpad for Ariane rockets and the James Webb Space Telescope (2021)!"},
    ],
    "VEN": [
        {"year": "1811–1821", "title": "Simón Bolívar & South American Independence", "summary": "Caracas-born 'El Libertador' Simón Bolívar led the Battle of Carabobo (1821), freeing Venezuela and helping liberate five neighboring South American nations."},
        {"year": "1933", "title": "First Flight Over Angel Falls", "summary": "Bush pilot Jimmie Angel sighted the world's tallest uninterrupted waterfall (979 m), known to the Indigenous Pemón people as Kerepakupai Merú."},
        {"year": "1960", "title": "Co-Founding of OPEC", "summary": "As one of the world's largest oil reserve holders, Venezuela helped co-found the Organization of the Petroleum Exporting Countries (OPEC)."},
    ],
    "URY": [
        {"year": "1825–1828", "title": "Independence of Uruguay", "summary": "Inspired by national hero José Gervasio Artigas, the Thirty-Three Orientals proclaimed independence in 1825, formally recognized in 1828."},
        {"year": "1930", "title": "Host & Winner of the Very First FIFA World Cup!", "summary": "Uruguay built Estadio Centenario in Montevideo and defeated Argentina 4–2 to win the inaugural 1930 FIFA World Cup!"},
        {"year": "2007", "title": "Plan Ceibal Universal Student Laptops", "summary": "Uruguay became the first country on Earth to hand every public primary student a free internet-connected laptop, while also shifting over 95% of its electricity to wind, hydro, and solar."},
    ],
    "PRY": [
        {"year": "1537", "title": "Founding of Asunción", "summary": "Founded beside the Paraguay River, Asunción became the 'Mother of Cities' across the Río de la Plata basin, preserving the Indigenous Guaraní language alongside Spanish."},
        {"year": "1811", "title": "Peaceful Independence from Spain", "summary": "Paraguay achieved bloodless independence on May 14–15, 1811—one of the very first South American nations to break from Spain."},
        {"year": "1984", "title": "Completion of Itaipu Hydroelectric Dam", "summary": "Built jointly with Brazil on the Paraná River, Itaipu made Paraguay one of the world's top exporters of 100% renewable hydroelectric power."},
    ],
    "PRI": [
        {"year": "1521", "title": "Founding of San Juan", "summary": "Built on a rocky Atlantic islet originally known as Borikén by the Taíno people, San Juan became a fortified Caribbean crossroads."},
        {"year": "1898 & 1917", "title": "Becomes U.S. Territory & U.S. Citizenship Granted", "summary": "Following the 1898 Spanish–American War, Puerto Rico became a U.S. territory, and the 1917 Jones Act granted Puerto Ricans U.S. citizenship."},
        {"year": "1952", "title": "Commonwealth Constitution Adopted", "summary": "Puerto Ricans ratified their own Commonwealth constitution and elected their own governors while celebrating world-famous salsa, bomba, and plena music."},
    ],
    "FLK": [
        {"year": "1764–1765", "title": "First Settlements at Port Louis & Port Egmont", "summary": "French and British mariners established the first seasonal outposts on the uninhabited South Atlantic islands."},
        {"year": "1833", "title": "Re-establishment of British Administration", "summary": "Britain established permanent administration and founded the capital port of Stanley in 1845."},
        {"year": "1982 & 2013", "title": "Falklands Conflict & Sovereignty Referendum", "summary": "Following a brief 1982 conflict with Argentina, Falkland Islanders voted 99.8% in a 2013 referendum to remain a self-governing British Overseas Territory."},
    ],

    # ==================== AFRICA ====================
    "DZA": [
        {"year": "c. 202 BCE", "title": "Kingdom of Numidia", "summary": "Amazigh (Berber) King Massinissa united Numidia across northern Algeria, building thriving Mediterranean grain cities."},
        {"year": "1830", "title": "French Conquest & Resistance of Emir Abdelkader", "summary": "France invaded Algiers in 1830; scholar-leader Emir Abdelkader led a 15-year resistance and is honored today as a founder of the modern Algerian nation."},
        {"year": "1954–1962", "title": "Algerian War of Independence", "summary": "After an eight-year independence struggle, the Évian Accords brought sovereignty on July 5, 1962—making Algeria Africa's largest country by land area."},
    ],
    "TUN": [
        {"year": "814 BCE", "title": "Founding of Ancient Carthage", "summary": "Phoenician Queen Dido founded Carthage on the Bay of Tunis—which grew into a maritime superpower and home of general Hannibal Barca."},
        {"year": "859–1377", "title": "Kairouan & Historian Ibn Khaldun", "summary": "Kairouan flourished as a center of Islamic learning and medicine, and Tunis-born scholar Ibn Khaldun pioneered sociology in 1377."},
        {"year": "1956", "title": "Independence Led by Habib Bourguiba", "summary": "Tunisia gained independence from France on March 20, 1956, enacting pioneering laws expanding women's legal rights and public education."},
        {"year": "2011 & 2015", "title": "Jasmine Revolution & Nobel Peace Prize", "summary": "A peaceful civic uprising in 2011 sparked constitutional transition; Tunisia's National Dialogue Quartet won the 2015 Nobel Peace Prize."},
    ],
    "LBY": [
        {"year": "c. 600 BCE–200 CE", "title": "Ancient Cyrene, Leptis Magna & Garamantes", "summary": "Greeks founded Cyrene, Roman Emperor Septimius Severus adorned Leptis Magna, and Saharan Garamantes built underground desert oasis cities."},
        {"year": "1911–1931", "title": "Resistance of Omar al-Mukhtar", "summary": "Libyan educator Omar al-Mukhtar led a 20-year desert resistance against Italian colonization."},
        {"year": "1951", "title": "UN-Backed Independence of Libya", "summary": "On December 24, 1951, Libya became the first country to gain independence directly through a United Nations resolution."},
        {"year": "2011", "title": "End of Gaddafi Era", "summary": "A 2011 uprising ended Muammar Gaddafi's 42-year rule, beginning an ongoing effort to unify national institutions."},
    ],
    "SDN": [
        {"year": "c. 1000 BCE–350 CE", "title": "Kingdom of Kush & Pyramids of Meroë", "summary": "Nubian pharaohs of Kush ruled both Sudan and Egypt, building over 200 steep-sided sandstone pyramids along the Nile—MORE pyramids than Egypt!"},
        {"year": "1956", "title": "Independence of Sudan", "summary": "Sudan gained independence from joint British–Egyptian administration on January 1, 1956."},
        {"year": "2011", "title": "Peaceful Secession of South Sudan", "summary": "Following the 2005 Comprehensive Peace Agreement, southern voters chose independence, creating South Sudan in July 2011."},
    ],
    "SSD": [
        {"year": "1955–2005", "title": "Struggle for Self-Determination & Peace Agreement", "summary": "After decades of civil conflict, John Garang and Sudanese leaders signed the 2005 Comprehensive Peace Agreement promising an independence referendum."},
        {"year": "2011", "title": "World's Youngest Sovereign Nation!", "summary": "After 98.8% of voters chose independence, South Sudan was born on July 9, 2011—becoming the 193rd and newest member state of the United Nations!"},
    ],
    "SEN": [
        {"year": "c. 1350", "title": "Jolof Empire", "summary": "Wolof, Serer, and Fulani kingdoms flourished across western Senegal, developing rich oral griot poetry and Atlantic-Saharan trade."},
        {"year": "1960", "title": "Independence Under Poet-President Léopold Sédar Senghor", "summary": "Senegal gained independence from France on April 4, 1960; its first president was a celebrated poet who promoted peaceful democratic transitions."},
        {"year": "2000 & 2024", "title": "Peaceful Democratic Transfers of Power", "summary": "Senegal stands out in West Africa for never experiencing a military coup and achieving repeated peaceful electoral handovers."},
    ],
    "MLI": [
        {"year": "1235", "title": "Sundiata Keita Founds the Mali Empire", "summary": "Sundiata Keita united West African kingdoms and proclaimed the Kouroukan Fouga charter—one of the world's earliest oral charters of human rights!"},
        {"year": "1324", "title": "Mansa Musa's Legendary Journey & Timbuktu Universities", "summary": "Emperor Mansa Musa built Sankore University and Djinguereber Mosque in Timbuktu, turning Mali into a world-famous center of astronomy, law, and books."},
        {"year": "1960", "title": "Independence of Mali", "summary": "Mali gained independence from France on September 22, 1960, taking its name from the historic Mali Empire."},
    ],
    "CIV": [
        {"year": "1700s", "title": "Kong Empire & Baoulé Kingdom", "summary": "Queen Abla Pokou led the Baoulé people into central Côte d'Ivoire while the Kong Empire thrived as a northern West African trade and learning hub."},
        {"year": "1960", "title": "Independence Under Félix Houphouët-Boigny", "summary": "Côte d'Ivoire gained independence from France on August 7, 1960, growing into the world's #1 producer of cocoa beans (around 40% of Earth's chocolate!)."},
        {"year": "1983", "title": "Yamoussoukro Named Political Capital", "summary": "Yamoussoukro became the official political capital while bustling coastal Abidjan remained West Africa's economic powerhouse."},
    ],
    "CMR": [
        {"year": "c. 1472", "title": "Portuguese Explorers Name 'Rio dos Camarões'", "summary": "Portuguese sailors astounded by swarms of ghost shrimp in the Wouri River named it 'Shrimp River'—giving Cameroon its name!"},
        {"year": "1960–1961", "title": "Independence & Reunification", "summary": "French Cameroon gained independence on January 1, 1960, and united with Southern British Cameroons in 1961—creating a bilingual French-and-English nation."},
        {"year": "1990", "title": "Indomitable Lions Make World Cup History", "summary": "Led by Roger Milla, Cameroon became the first African national soccer team ever to reach the FIFA World Cup quarterfinals!"},
    ],
    "AGO": [
        {"year": "1390–1660s", "title": "Kingdom of Kongo & Queen Nzinga of Ndongo", "summary": "Queen Nzinga brilliantly led diplomatic and military resistance against Portuguese colonial expansion for over 30 years."},
        {"year": "1975", "title": "Independence from Portugal", "summary": "After a long anticolonial struggle, Angola achieved independence on November 11, 1975."},
        {"year": "2002", "title": "Luena Peace Accord & Rebuilding", "summary": "The 2002 peace agreement ended Angola's 27-year civil war, opening a new era of infrastructure, ports, and national park restoration."},
    ],
    "MOZ": [
        {"year": "1000s–1400s", "title": "Swahili Coast Gold & Spice Ports", "summary": "Island of Mozambique and Sofala connected southern Africa's inland gold kingdoms with Arab, Indian, and Persian Indian Ocean dhow fleets."},
        {"year": "1975", "title": "Independence from Portugal", "summary": "Led by FRELIMO and first president Samora Machel, Mozambique won independence on June 25, 1975."},
        {"year": "1992", "title": "Rome General Peace Accords", "summary": "A landmark peace treaty ended Mozambique's civil war, leading to multiparty elections and the restoration of Gorongosa National Park."},
    ],
    "ZWE": [
        {"year": "1100–1450", "title": "Great Zimbabwe Stone City", "summary": "Shona builders constructed the iconic mortarless granite towers of Great Zimbabwe—a thriving gold-trading metropolis that gave modern Zimbabwe its name!"},
        {"year": "1855", "title": "Mosi-oa-Tunya (Victoria Falls) Mapped", "summary": "Local Kololo guides led explorer David Livingstone to the thundering Zambezi waterfall known as 'The Smoke That Thunders.'"},
        {"year": "1980", "title": "Independence of Zimbabwe", "summary": "Following the Lancaster House Agreement, Zimbabwe celebrated full independence and majority rule on April 18, 1980."},
    ],
    "ZMB": [
        {"year": "c. 1100–1500", "title": "Ing'ombe Ilede Copper-Trading Crossroads", "summary": "Iron Age artisans along the Zambezi River mined and traded copper crosses and gold with Indian Ocean coastal merchants."},
        {"year": "1964", "title": "Peaceful Independence Under Kenneth Kaunda", "summary": "Formerly Northern Rhodesia, Zambia gained peaceful independence on October 24, 1964, naming itself after the mighty Zambezi River."},
        {"year": "1991", "title": "Return to Multiparty Democracy", "summary": "Zambia peacefully held multiparty elections and earned praise across Africa for repeated peaceful transfers of presidential power."},
    ],
    "BWA": [
        {"year": "1895", "title": "The Three Dikgosi Visit London", "summary": "Three Tswana chiefs (Khama III, Sebele I, and Bathoen I) traveled to Britain to successfully protect their homeland from annexation by Cecil Rhodes's company!"},
        {"year": "1966", "title": "Peaceful Independence Under Sir Seretse Khama", "summary": "Botswana gained independence on September 30, 1966; discovering diamonds soon afterward, leaders invested revenues into schools, roads, and healthcare."},
        {"year": "2014", "title": "Okavango Delta Named 1,000th UNESCO Site", "summary": "Botswana's pristine Okavango Delta became the 1,000th site ever inscribed on the UNESCO World Heritage List."},
    ],
    "UGA": [
        {"year": "c. 1400–1800", "title": "Kingdoms of Buganda, Bunyoro & Ankole", "summary": "Organized Great Lakes kingdoms developed parliamentary councils (Lukiiko), royal barkcloth craft, and canoe fleets across Lake Victoria."},
        {"year": "1962", "title": "Independence from Britain", "summary": "Uganda gained independence on October 9, 1962, known widely as the 'Pearl of Africa' for its lush highlands and mountain gorillas."},
        {"year": "1994", "title": "Bwindi Impenetrable Forest Protected", "summary": "UNESCO recognized Bwindi National Park, helping safeguard nearly half of the world's remaining endangered mountain gorillas."},
    ],
    "RWA": [
        {"year": "c. 1500–1895", "title": "Kingdom of Rwanda", "summary": "A centralized highland kingdom unified the 'Land of a Thousand Hills' around a shared language (Kinyarwanda), poetry, and Intore dance."},
        {"year": "1962", "title": "Independence from Belgian Administration", "summary": "Rwanda became an independent republic on July 1, 1962."},
        {"year": "1994", "title": "Genocide Against the Tutsi & Reconciliation", "summary": "Following the horrific 1994 genocide in which over 800,000 people were murdered, Rwandans focused on national reconciliation, community clean-up days (Umuganda), and rebuilding."},
        {"year": "2008 & 2016", "title": "Global Leader in Women in Parliament & Drone Health", "summary": "Rwanda became the first nation with a majority-female parliament (2008) and launched the world's first national medical delivery drone network (2016)!"},
    ],
    "MWI": [
        {"year": "c. 1500", "title": "The Maravi Confederacy", "summary": "Bantu-speaking peoples established the Maravi Empire along Lake Malawi—meaning 'flames of sunlight shimmering on the lake.'"},
        {"year": "1964", "title": "Independence from Britain", "summary": "Formerly Nyasaland, Malawi gained independence on July 6, 1964, earning the warm nickname 'The Warm Heart of Africa.'"},
        {"year": "1994", "title": "First Multiparty Democratic Elections", "summary": "Malawi transitioned peacefully to multiparty democracy and later elected Joyce Banda (2012) as Southern Africa's first female head of state."},
    ],
    "MUS": [
        {"year": "1598", "title": "Dutch Sailors Arrive & The Flightless Dodo", "summary": "Uninhabited Mauritius was home to the famous flightless dodo bird—which sadly became extinct by 1681, teaching the world its earliest lesson in wildlife conservation."},
        {"year": "1835–1900", "title": "Aapravasi Ghat & Multicultural Island Nation", "summary": "Half a million indentured workers arrived at Port Louis's Aapravasi Ghat, joining Franco-Mauritian, African Creole, and Chinese communities."},
        {"year": "1968", "title": "Independence of Mauritius", "summary": "Led by Sir Seewoosagur Ramgoolam, Mauritius gained independence on March 12, 1968, and built one of Africa's strongest democracies and economies."},
    ],
    "SYC": [
        {"year": "1770", "title": "First Permanent Island Settlement", "summary": "Settlers arrived on uninhabited granitic islands in the Indian Ocean, discovering giant Aldabra tortoises and rare coco de mer double-coconuts."},
        {"year": "1976", "title": "Independence from Britain", "summary": "Seychelles gained independence on June 29, 1976, preserving nearly half of its entire land area as protected national parks."},
        {"year": "2018", "title": "World's First Sovereign Blue Bond", "summary": "Seychelles pioneered ocean-conservation 'Blue Bonds,' expanding protected marine sanctuaries across 400,000 km² of Indian Ocean waters!"},
    ],
    "CPV": [
        {"year": "1462", "title": "Founding of Cidade Velha", "summary": "Portuguese mariners settled previously uninhabited Santiago Island, building Cidade Velha—the first European colonial city in the tropics."},
        {"year": "1975", "title": "Independence Inspired by Amílcar Cabral", "summary": "Following the liberation movement led by agronomist and thinker Amílcar Cabral, Cabo Verde became an independent republic on July 5, 1975."},
        {"year": "1991", "title": "Multiparty Democracy & Morna Heritage", "summary": "Cabo Verde became one of Africa's most stable democracies while singer Cesária Évora shared its soulful morna music with the world."},
    ],
    "ERI": [
        {"year": "c. 100–700 CE", "title": "Ancient Red Sea Port of Adulis", "summary": "Adulis served as the bustling maritime gateway of the ancient Aksumite Empire linking Africa with Rome, Arabia, and India."},
        {"year": "1930s", "title": "Modernist Architecture of Asmara", "summary": "Architects built hundreds of Art Deco cinemas, cafés, and futuristic service stations in Asmara—now a UNESCO World Heritage city."},
        {"year": "1993", "title": "Independence After 30-Year Struggle", "summary": "Following a UN-monitored referendum where 99.8% voted for sovereignty, Eritrea formally declared independence from Ethiopia on May 24, 1993."},
    ],
    "SOM": [
        {"year": "c. 2500 BCE", "title": "Ancient Land of Punt & Frankincense Trade", "summary": "Ancient Egyptian temple reliefs celebrate voyages to Punt along the Horn of Africa for frankincense, myrrh, and gold."},
        {"year": "1200s–1500s", "title": "Ajuran Sultanate & Mogadishu", "summary": "Somali stone-city ports like Mogadishu, Merca, and Zeila minted their own coins and traded textiles across the Indian Ocean."},
        {"year": "1960", "title": "Independence & Unification of Somalia", "summary": "British and Italian Somaliland gained independence and united on July 1, 1960, adopting a written Somali script in 1972."},
    ],
    "LBR": [
        {"year": "1822", "title": "Founding of Monrovia", "summary": "Freed African Americans settled along the West African coast alongside Indigenous Kpelle, Bassa, and Kru peoples, naming the port Monrovia."},
        {"year": "1847", "title": "Africa's Oldest Modern Republic", "summary": "On July 26, 1847, Liberia declared independence—remaining one of the only two African nations never colonized by European powers!"},
        {"year": "2006", "title": "Africa's First Elected Female President", "summary": "Ellen Johnson Sirleaf (2011 Nobel Peace Prize laureate) was inaugurated in January 2006 as the first elected female head of state in African history."},
    ],
    "SLE": [
        {"year": "1787–1792", "title": "Founding of Freetown", "summary": "Formerly enslaved Africans from Britain, Nova Scotia, and Jamaica established Freetown as a haven of liberty on the Atlantic peninsula."},
        {"year": "1827", "title": "Fourah Bay College Founded", "summary": "Opened as Sub-Saharan Africa's oldest modern university, earning Freetown the nickname 'The Athens of West Africa.'"},
        {"year": "1961 & 2002", "title": "Independence & Post-War Peace", "summary": "Sierra Leone gained independence from Britain on April 27, 1961, and rebuilt peaceful democratic governance after its 1991–2002 civil war ended."},
    ],
    "BEN": [
        {"year": "1600–1894", "title": "Kingdom of Dahomey & The Agojie Warriors", "summary": "The Fon Kingdom of Dahomey developed famed royal bronze art and the elite all-female Agojie warrior regiment (which inspired Wakanda's Dora Milaje!)."},
        {"year": "1960", "title": "Independence from France", "summary": "Dahomey gained independence on August 1, 1960, adopting the name Benin in 1975 after the historic Bight of Benin."},
        {"year": "1990", "title": "National Conference & Peaceful Democratization", "summary": "Benin pioneered Africa's peaceful 1990 National Conference model, transitioning smoothly to multiparty democracy."},
    ],
    "BFA": [
        {"year": "1100s–1896", "title": "The Mossi Kingdoms", "summary": "Centered at Ouagadougou and Yatenga, the Mossi kingdoms endured for over 700 years with organized cavalry and royal councils."},
        {"year": "1960", "title": "Independence as Upper Volta", "summary": "Gained independence from France on August 5, 1960."},
        {"year": "1984", "title": "Renamed Burkina Faso ('Land of Upright People')", "summary": "President Thomas Sankara renamed the nation using Mooré and Dioula words meaning 'Land of Incorruptible/Upright People' and launched nationwide tree-planting and vaccination drives."},
    ],
    "NER": [
        {"year": "1400s", "title": "Sultanate of Agadez & Saharan Trade", "summary": "The mud-brick Grand Mosque of Agadez rose at the crossroads of Tuareg salt-and-gold caravan trails across the Sahara."},
        {"year": "1960", "title": "Independence from France", "summary": "Niger gained independence on August 3, 1960, taking its name from the mighty Niger River flowing across its southwest."},
        {"year": "2000", "title": "Discovery of 'SuperCroc' (Sarcosuchus) Fossils", "summary": "Paleontologists in Niger's Ténéré Desert unearthed complete fossils of a 12-meter prehistoric giant crocodile and new dinosaur species like Nigersaurus!"},
    ],
    "TCD": [
        {"year": "c. 7 Million BCE (Found 2001)", "title": "Toumaï — One of Humanity's Oldest Ancestors", "summary": "Scientists in Chad's Djurab Desert uncovered the 7-million-year-old skull of Sahelanthropus tchadensis ('Toumaï,' meaning 'Hope of Life')."},
        {"year": "c. 700–1800", "title": "Kanem–Bornu Empire", "summary": "One of Africa's longest-lasting empires thrived around Lake Chad for over a thousand years along trans-Saharan trade routes."},
        {"year": "1960", "title": "Independence of Chad", "summary": "Chad gained independence from France on August 11, 1960, taking its name from the Kanuri word for Lake Chad ('large expanse of water')."},
    ],
    "GAB": [
        {"year": "1913", "title": "Albert Schweitzer Hospital at Lambaréné", "summary": "Physician Albert Schweitzer built his famed rainforest hospital on the Ogooué River, later earning the 1952 Nobel Peace Prize."},
        {"year": "1960", "title": "Independence of Gabon", "summary": "Gabon gained independence from France on August 17, 1960."},
        {"year": "2002", "title": "Creation of 13 National Parks", "summary": "Gabon set aside over 11% of its entire land area as protected rainforest and coastal parks—making it a global leader in Congo Basin forest conservation!"},
    ],
    "COG": [
        {"year": "c. 1390–1600s", "title": "Kingdoms of Loango, Kongo & Téké", "summary": "River and coastal kingdoms along the Congo Basin traded copper, raffia textiles, and ivory long before European arrival."},
        {"year": "1940–1943", "title": "Brazzaville — Capital of Free France", "summary": "During World War II, Brazzaville served as the capital of Free France, where Charles de Gaulle convened the 1944 Brazzaville Conference."},
        {"year": "1960", "title": "Independence of the Republic of the Congo", "summary": "Gained independence from France on August 15, 1960, with Brazzaville facing Kinshasa across the Congo River—the world's two closest national capitals!"},
    ],
    "BDI": [
        {"year": "1680", "title": "Kingdom of Burundi Founded", "summary": "King Ntare I united the highland Kingdom of Burundi, celebrated for its sacred royal Karyenda drummers."},
        {"year": "1962", "title": "Independence from Belgium", "summary": "Burundi regained full independence on July 1, 1962, later becoming a republic in 1966."},
        {"year": "2000 & 2007", "title": "Arusha Peace Accords & East African Community", "summary": "Facilitated by Nelson Mandela, the 2000 Arusha Accords helped restore peace, and Burundi joined the East African Community in 2007."},
    ],
    "TGO": [
        {"year": "1884", "title": "Treaty of Togoville", "summary": "King Mlapa III signed a treaty at Togoville, which gave modern Togo its name ('behind the lagoon' in Ewe)."},
        {"year": "1960", "title": "Independence of Togo", "summary": "Following a UN trusteeship vote, Togo achieved independence from France on April 27, 1960."},
        {"year": "2004", "title": "Koutammakou Inscribed by UNESCO", "summary": "UNESCO recognized northern Togo's dramatic two-story mud takienta tower-houses as a living World Heritage landscape."},
    ],
    "GMB": [
        {"year": "c. 700–1200", "title": "Senegambian Stone Circles of Wassu", "summary": "Ancient communities along the Gambia River carved over 1,000 laterite stone circles marking sacred burial grounds."},
        {"year": "1965", "title": "Independence of The Gambia", "summary": "Africa's smallest mainland nation gained peaceful independence from Britain on February 18, 1965."},
        {"year": "2017", "title": "Peaceful Democratic Transition", "summary": "With diplomatic support from ECOWAS neighbors, voters ended 22 years of authoritarian rule and restored democratic governance."},
    ],
    "GIN": [
        {"year": "1725", "title": "Imamate of Fouta Djallon", "summary": "Fulani scholars established a flourishing Islamic state in Guinea's cool sandstone highlands, famous for schools and poetry."},
        {"year": "1958", "title": "First French West African Colony to Vote for Immediate Independence", "summary": "Led by Ahmed Sékou Touré, Guinea boldly voted 'Non' to remaining in the French Community, gaining independence on October 2, 1958."},
        {"year": "1981", "title": "Mount Nimba Nature Reserve Protected", "summary": "UNESCO inscribed Guinea's misty Mount Nimba reserve—home to rare tool-using chimpanzees and live-bearing viviparous toads!"},
    ],
    "GNB": [
        {"year": "1537–1867", "title": "Kingdom of Kaabu", "summary": "A powerful Mandinka federation centered in modern Guinea-Bissau flourished as a hub of kora harp music and Atlantic trade."},
        {"year": "1973–1974", "title": "Independence from Portugal", "summary": "Following the liberation struggle led by Amílcar Cabral, Guinea-Bissau declared independence in 1973, recognized by Portugal in September 1974."},
    ],
    "GNQ": [
        {"year": "1778", "title": "Treaty of El Pardo", "summary": "Portugal ceded Bioko Island and Rio Muni to Spain, making Equatorial Guinea the ONLY country in Africa where Spanish is an official national language!"},
        {"year": "1968", "title": "Independence from Spain", "summary": "Equatorial Guinea gained independence on October 12, 1968."},
        {"year": "1995", "title": "Offshore Oil Discovery", "summary": "Large offshore oil and gas reserves near Bioko Island rapidly transformed Malabo and funded a new planned inland capital, Ciudad de la Paz."},
    ],
    "CAF": [
        {"year": "c. 1000 BCE", "title": "Megaliths of Bouar", "summary": "Ancient peoples in western Central African Republic erected over 70 groups of tall granite standing stones."},
        {"year": "1960", "title": "Independence Inspired by Barthélemy Boganda", "summary": "Envisioned by founding father Barthélemy Boganda, the Central African Republic gained independence from France on August 13, 1960."},
        {"year": "1990", "title": "Dzanga-Sangha Rainforest Sanctuary Created", "summary": "Protected one of Earth's richest forest clearings where hundreds of forest elephants and western lowland gorillas safely gather."},
    ],
    "LSO": [
        {"year": "1822", "title": "King Moshoeshoe I Unites the Basotho Nation", "summary": "Diplomat-king Moshoeshoe I gathered refugees atop the flat-topped sandstone fortress of Thaba Bosiu, defending his mountain kingdom through wisdom and strategy."},
        {"year": "1868", "title": "Basutoland Protectorate", "summary": "Moshoeshoe I negotiated British protection to preserve Basotho territory from neighboring annexation."},
        {"year": "1966", "title": "Independence as the Kingdom of Lesotho", "summary": "Lesotho regained full sovereignty on October 4, 1966—the ONLY country on Earth whose entire territory lies above 1,000 meters elevation!"},
    ],
    "SWZ": [
        {"year": "1840s", "title": "King Mswati II Unifies the Swazi Nation", "summary": "King Mswati II consolidated the kingdom in southern Africa's green highland valleys, giving the Swazi people their name."},
        {"year": "1968", "title": "Independence from Britain", "summary": "Swaziland gained peaceful independence on September 6, 1968."},
        {"year": "2018", "title": "Official Name Changed to Eswatini", "summary": "Celebrating 50 years of independence, King Mswati III restored the nation's original SiSwati name, Eswatini ('Place of the Swazi')—also ending confusion with Switzerland!"},
    ],
    "MRT": [
        {"year": "1040s–1147", "title": "The Almoravid Movement & Chinguetti Libraries", "summary": "Desert scholars in ancient Chinguetti built famous stone libraries holding thousands of medieval astronomy, law, and Quranic manuscripts."},
        {"year": "1960", "title": "Independence from France", "summary": "Mauritania gained independence on November 28, 1960, building the new coastal capital of Nouakchott from scratch in the dunes."},
        {"year": "1963", "title": "Opening of the Iron Ore Railway", "summary": "Completed the 704-km Saharan railway from Zouérat to Nouadhibou—running the world's longest trains (up to 2.5 kilometers long!)!"},
    ],
    "DJI": [
        {"year": "1897–1917", "title": "Ethio-Djibouti Railway Constructed", "summary": "Engineers linked the strategic Red Sea port of Djibouti to Addis Ababa, turning Djibouti into the Horn of Africa's key maritime gateway."},
        {"year": "1977", "title": "Independence of Djibouti", "summary": "Following a referendum, the Territory of the Afars and the Issas became the independent Republic of Djibouti on June 27, 1977."},
    ],
    "COM": [
        {"year": "1500s", "title": "Perfume Island Sultanates", "summary": "Swahili, Arab, and Malagasy sailors settled the volcanic islands, later introducing fragrant ylang-ylang blossoms used in the world's most famous perfumes."},
        {"year": "1938 & 1952", "title": "Rediscovery of the 'Living Fossil' Coelacanth!", "summary": "Comorian fishers caught live coelacanths—a prehistoric lobe-finned fish scientists thought had gone extinct with the dinosaurs 66 million years ago!"},
        {"year": "1975", "title": "Independence from France", "summary": "Grande Comore, Anjouan, and Mohéli declared independence on July 6, 1975, forming the Union of the Comoros."},
    ],
    "STP": [
        {"year": "1471", "title": "Portuguese Sighting & Equator Islands", "summary": "Portuguese navigators spotted the uninhabited volcanic islands right on the Equator, later turning them into the world's top cocoa exporter around 1900."},
        {"year": "1919", "title": "Príncipe Solar Eclipse Proves Einstein's Relativity!", "summary": "On May 29, 1919, astronomer Arthur Eddington photographed a total solar eclipse on Príncipe Island, proving Albert Einstein's theory of General Relativity!"},
        {"year": "1975", "title": "Independence from Portugal", "summary": "São Tomé and Príncipe gained independence on July 12, 1975, becoming one of Africa's most peaceful island democracies."},
    ],

    # ==================== OCEANIA ====================
    "WSM": [
        {"year": "c. 1000 BCE", "title": "Lapita Settlement — Cradle of Polynesia", "summary": "Master ocean voyagers settled Samoa over 3,000 years ago, developing the Polynesian languages and wayfinding culture that later settled Hawaii and New Zealand!"},
        {"year": "1920s–1930s", "title": "The Mau Nonviolent Independence Movement", "summary": "Samoans organized peaceful civic resistance under the motto 'Samoa Mo Samoa' (Samoa for Samoans)."},
        {"year": "1962", "title": "First Pacific Island Nation to Gain Independence!", "summary": "On January 1, 1962, Samoa became the very first Polynesian island nation to achieve modern independence."},
    ],
    "TON": [
        {"year": "c. 950–1500", "title": "The Tuʻi Tonga Maritime Empire", "summary": "Tongan navigators built a vast South Pacific canoe empire spanning Fiji, Samoa, and Niue—and erected the giant Haʻamonga ʻa Maui coral-stone archway."},
        {"year": "1845 & 1875", "title": "King George Tupou I & Constitutional Monarchy", "summary": "King George Tupou I unified Tonga, abolished serfdom, and enacted a written constitution (1875), ensuring Tonga was NEVER formally colonized by any European power!"},
        {"year": "1970", "title": "Full Sovereignty & Commonwealth Entry", "summary": "Tonga ended its British treaty of friendship on June 4, 1970, remaining Polynesia's only sovereign kingdom."},
    ],
    "VUT": [
        {"year": "c. 1300 BCE", "title": "Lapita Seafarers Settle the Archipelago", "summary": "Ocean voyagers brought pottery, taro, and over 100 distinct languages—giving Vanuatu the highest language density per person on Earth!"},
        {"year": "1906", "title": "Anglo-French Condominium", "summary": "Britain and France jointly governed the 'New Hebrides' simultaneously with two police forces, two school systems, and two currencies!"},
        {"year": "1980", "title": "Independence as Vanuatu ('Our Land Forever')", "summary": "Led by Father Walter Lini, Vanuatu achieved independence on July 30, 1980."},
    ],
    "SLB": [
        {"year": "1568", "title": "Expedition of Álvaro de Mendaña", "summary": "Spanish explorer Mendaña named the lush Melanesian archipelago after the legendary wealth of biblical King Solomon."},
        {"year": "1942–1943", "title": "Battle of Guadalcanal (WWII Turning Point)", "summary": "With heroic assistance from Solomon Islander scouts like Jacob Vouza, Allied forces won a decisive six-month Pacific campaign on Guadalcanal."},
        {"year": "1978", "title": "Independence from Britain", "summary": "Solomon Islands became an independent Commonwealth nation on July 7, 1978."},
    ],
    "KIR": [
        {"year": "1943", "title": "Battle of Tarawa (WWII)", "summary": "Tarawa Atoll was the site of one of the fiercest Pacific amphibious battles of World War II."},
        {"year": "1979", "title": "Independence of Kiribati", "summary": "Formerly the Gilbert Islands, Kiribati gained independence from Britain on July 12, 1979—straddling ALL FOUR hemispheres (North, South, East, West)!"},
        {"year": "1995 & 2000", "title": "First Nation to Welcome Every New Year!", "summary": "Kiribati shifted the International Date Line around Kiritimati and Caroline ('Millennium') Island, making it the first place on Earth to greet every sunrise!"},
    ],
    "PLW": [
        {"year": "1981", "title": "World's First Nuclear-Free Constitution", "summary": "Palauan voters adopted the world's very first national constitution banning nuclear weapons and nuclear waste inside their territory."},
        {"year": "1994", "title": "Full Independence & Compact of Free Association", "summary": "Palau became an independent republic and UN member state on October 1, 1994."},
        {"year": "2009 & 2015", "title": "World's First Shark Sanctuary & Ocean Reserve", "summary": "Palau created the world's first national shark sanctuary (2009) and turned 80% of its ocean territory into a protected no-fishing marine sanctuary!"},
    ],
    "FSM": [
        {"year": "c. 1200–1500", "title": "Building of Nan Madol ('Venice of the Pacific')", "summary": "Saudeleur rulers on Pohnpei stacked giant hexagonal basalt logs onto 92 artificial coral-reef islets linked by ocean canals!"},
        {"year": "1986", "title": "Independence of the Federated States of Micronesia", "summary": "Yap, Chuuk, Pohnpei, and Kosrae united in sovereignty on November 3, 1986, joining the UN in 1991."},
    ],
    "MHL": [
        {"year": "Ancient", "title": "Invention of Stick-Chart Wave Navigation", "summary": "Marshallese master navigators built woven coconut-frond 'rebbelib' charts mapping invisible ocean swell reflections between 29 coral atolls."},
        {"year": "1946–1958", "title": "Bikini & Enewetak Nuclear Testing Era", "summary": "The United States conducted 67 nuclear tests in the islands, shaping the Marshall Islands' modern leadership in global nuclear disarmament and climate advocacy."},
        {"year": "1986", "title": "Independence & UN Membership", "summary": "The Republic of the Marshall Islands achieved sovereignty in October 1986 and joined the United Nations in 1991."},
    ],
    "NRU": [
        {"year": "1900", "title": "Discovery of Rich Phosphate Rock", "summary": "Geologists found pure phosphate deposits across Nauru's plateau, transforming the tiny 21 km² island into a major fertilizer exporter."},
        {"year": "1968", "title": "Independence of Nauru", "summary": "Nauru became the world's smallest independent island republic on January 31, 1968."},
    ],
    "TUV": [
        {"year": "1978", "title": "Independence of Tuvalu ('Eight Standing Together')", "summary": "Formerly the Ellice Islands, Tuvalu peacefully separated from Kiribati and became an independent nation on October 1, 1978."},
        {"year": "2000", "title": "UN Entry & Famous '.tv' Internet Domain", "summary": "Tuvalu joined the UN and leased its lucky country internet code '.tv'—generating vital revenue for schools, roads, and climate-resilience projects!"},
    ],
    "COK": [
        {"year": "c. 1000 CE", "title": "Polynesian Wayfinding Hub", "summary": "According to oral tradition, seven great double-hulled waka canoes departed Rarotonga on epic voyages that settled Aotearoa (New Zealand)!"},
        {"year": "1965", "title": "Self-Government in Free Association", "summary": "The Cook Islands became fully self-governing in free association with New Zealand on August 4, 1965."},
    ],
    "NIU": [
        {"year": "1774", "title": "Captain Cook Sights 'The Rock of Polynesia'", "summary": "Niuean warriors defended their cliffs against landing crews, preserving strong local governance across the raised coral island."},
        {"year": "1974", "title": "Self-Government & First Wi-Fi Nation", "summary": "Niue achieved self-governance in free association with New Zealand in 1974, and in 2003 became the world's first country to provide free nationwide Wi-Fi!"},
    ],
    "PYF": [
        {"year": "c. 1000 CE", "title": "Taputapuātea Sacred Marae of Raʻiātea", "summary": "Raʻiātea served as the spiritual and navigational heart of eastern Polynesia, connecting voyagers from Hawaii, Rapa Nui, and New Zealand."},
        {"year": "1880 & 2004", "title": "French Overseas Country Autonomy", "summary": "Following French annexation in 1880, French Polynesia achieved wide internal autonomy in 2004 and hosted the 2024 Paris Olympics surfing event at Teahupoʻo, Tahiti!"},
    ],
    "NCL": [
        {"year": "1853", "title": "French Possession & Nickel Discovery", "summary": "France claimed New Caledonia in 1853; vast nickel deposits soon made the island one of the world's top nickel producers."},
        {"year": "1998", "title": "The Nouméa Accord", "summary": "A landmark agreement recognized Indigenous Kanak identity, expanded local autonomy, and scheduled three peaceful self-determination referendums (2018–2021)."},
    ],
    "GUM": [
        {"year": "1521", "title": "First Pacific Island Visited by Magellan", "summary": "Ferdinand Magellan's expedition encountered skilled CHamoru outrigger sailors in Guam during the first circumnavigation of Earth."},
        {"year": "1898 & 1950", "title": "U.S. Territory & Guam Organic Act", "summary": "Transferred from Spain to the United States in 1898 and liberated in 1944 during WWII, Guam gained civilian self-government and U.S. citizenship in 1950."},
    ],
    "PCN": [
        {"year": "1790", "title": "Arrival of the HMS Bounty Settlers", "summary": "Nine British mutineers from HMS Bounty and 18 Polynesians from Tahiti settled uninhabited Pitcairn Island, burning the ship in Bounty Bay."},
        {"year": "1838", "title": "World's Earliest Continuous Women's Voting Rights", "summary": "Pitcairn's 1838 constitution granted women equal voting rights—making it one of the very first places on Earth to establish women's suffrage!"},
    ],
    # ==================== REMAINING CARIBBEAN, ATLANTIC, INDIAN & POLAR TERRITORIES ====================
    "ABW": [
        {"year": "1636", "title": "Dutch Administration Begins", "summary": "Originally inhabited by the Caquetío Arawak people, Aruba came under Dutch West India Company rule in 1636."},
        {"year": "1924", "title": "Lago Oil Refinery Boom", "summary": "Opening of a major oil refinery in San Nicolas transformed Aruba's economy and attracted families from across the Caribbean."},
        {"year": "1986", "title": "Status Aparte Autonomy", "summary": "On January 1, 1986, Aruba separated from the Netherlands Antilles to become an autonomous constituent country within the Kingdom of the Netherlands."},
    ],
    "AIA": [
        {"year": "1650", "title": "English Settlement of Anguilla", "summary": "Colonists from nearby Saint Kitts settled the flat coral island originally known by the Arawak as Malliouhana ('arrow-shaped sea serpent')."},
        {"year": "1967–1980", "title": "Anguillan Revolution & Separate Territory Status", "summary": "Peacefully protesting union with Saint Kitts and Nevis, Anguillans achieved separate status as a self-governing British Overseas Territory in 1980."},
    ],
    "ATF": [
        {"year": "1772", "title": "Discovery of the Kerguelen Islands", "summary": "French navigator Yves-Joseph de Kerguelen de Trémarec sighted the remote sub-Antarctic archipelago in the southern Indian Ocean."},
        {"year": "1955", "title": "Creation of French Southern & Antarctic Lands", "summary": "France organized Kerguelen, Crozet, Saint-Paul, Amsterdam, and Adélie Land into a dedicated scientific and marine conservation territory."},
        {"year": "2019", "title": "UNESCO World Heritage Marine Sanctuary", "summary": "UNESCO inscribed the islands and surrounding seas as one of Earth's largest untouched sub-Antarctic wildlife reserves."},
    ],
    "BES": [
        {"year": "1634–1636", "title": "Dutch Arrival in Bonaire, Saba & Sint Eustatius", "summary": "Sint Eustatius ('The Golden Rock') became one of the busiest free-trade ports in the 1700s—firing the very first international gun salute to the American flag in 1776!"},
        {"year": "2010", "title": "Special Municipalities of the Netherlands", "summary": "When the Netherlands Antilles dissolved on October 10, 2010, Bonaire, Sint Eustatius, and Saba became special municipalities of the Netherlands."},
    ],
    "BLM": [
        {"year": "1784–1878", "title": "Nearly a Century Under Sweden!", "summary": "King Louis XVI of France traded Saint Barthélemy to Sweden in 1784 in exchange for trading rights in Gothenburg—naming the capital Gustavia after Swedish King Gustav III!"},
        {"year": "1878 & 2007", "title": "Return to France & Overseas Collectivity", "summary": "Sweden sold the island back to France in 1878 after a local referendum; in 2007 Saint Barthélemy became its own autonomous French overseas collectivity."},
    ],
    "BVT": [
        {"year": "1739", "title": "Discovery by Jean-Baptiste Charles Bouvet de Lozier", "summary": "French explorer Bouvet spotted the glacier-shrouded volcanic island on January 1, 1739—over 1,700 km from Antarctica and 2,500 km from South Africa!"},
        {"year": "1927 & 1971", "title": "Norwegian Sovereignty & Nature Reserve", "summary": "A Norwegian expedition landed in 1927; in 1971 Norway protected the entire uninhabited island and its surrounding waters as a strict nature reserve."},
    ],
    "CUW": [
        {"year": "1634", "title": "Founding of Willemstad", "summary": "The Dutch West India Company established Willemstad around its deep natural harbor, where the vibrant Papiamentu Creole language flourished."},
        {"year": "1795", "title": "Tula Leads the Curaçao Slave Revolt", "summary": "Freedom fighter Tula led a courageous uprising demanding human rights and emancipation—honored every August 17 as Struggle for Freedom Day."},
        {"year": "2010", "title": "Constituent Country of the Kingdom of the Netherlands", "summary": "On October 10, 2010, Curaçao became a self-governing constituent country with its own parliament and prime minister."},
    ],
    "CYM": [
        {"year": "1503", "title": "Sighted as 'Las Tortugas'", "summary": "Christopher Columbus sighted Cayman Brac and Little Cayman on May 10, 1503, naming them 'Las Tortugas' for the vast swarms of sea turtles nesting on their beaches!"},
        {"year": "1670", "title": "Treaty of Madrid", "summary": "Spain formally recognized British control over Jamaica and the Cayman Islands."},
        {"year": "1962", "title": "Separate British Overseas Territory", "summary": "When Jamaica gained independence in 1962, Caymanians voted to remain a self-governing British Overseas Territory, growing into a major maritime and financial center."},
    ],
    "GLP": [
        {"year": "1493", "title": "Karukera ('Island of Beautiful Waters')", "summary": "Inhabited for millennia by Arawak and Kalinago peoples, the twin butterfly-shaped islands were sighted by Columbus in November 1493."},
        {"year": "1848", "title": "Abolition of Slavery in the French Caribbean", "summary": "Following earlier resistance led by Louis Delgrès in 1802, France permanently abolished slavery across Guadeloupe on May 27, 1848."},
        {"year": "1946", "title": "Overseas Department & Region of France", "summary": "Guadeloupe became an integral overseas department of France on March 19, 1946, later adopting the Euro as an outermost region of the EU."},
    ],
    "HMD": [
        {"year": "1853", "title": "Discovery by Captain John Heard", "summary": "American merchant captain John Heard sighted the ice-covered Southern Ocean volcano on November 25, 1853, while sailing from Boston to Melbourne."},
        {"year": "1947 & 1997", "title": "Transfer to Australia & UNESCO World Heritage", "summary": "Transferred from Britain to Australia in 1947, the uninhabited islands were inscribed by UNESCO in 1997 as one of Earth's last pristine sub-Antarctic ecosystems."},
    ],
    "IOT": [
        {"year": "1500s–1790s", "title": "Charting & Settlement of the Chagos Archipelago", "summary": "Mapped by Portuguese sailors in the 1500s, the coral atolls were later settled by Chagossian communities working coconut plantations under French and British rule."},
        {"year": "1965–1973", "title": "Creation of BIOT & Diego Garcia Removal", "summary": "Britain separated the Chagos Islands from Mauritius in 1965 to form the British Indian Ocean Territory and forcibly relocated Chagossians to build a joint UK–US base on Diego Garcia."},
        {"year": "2019 & 2024", "title": "ICJ Advisory Opinion & Sovereignty Agreement", "summary": "Following a 2019 International Court of Justice advisory opinion, the UK and Mauritius reached a landmark 2024 political agreement to transfer sovereignty of the Chagos Islands back to Mauritius."},
    ],
    "KNA": [
        {"year": "1623", "title": "First Permanent English & French Caribbean Settlement", "summary": "Saint Kitts became the 'Mother Colony of the West Indies,' with Brimstone Hill Fortress later built atop an 800-foot volcanic hill."},
        {"year": "1757", "title": "Birth of Alexander Hamilton on Nevis", "summary": "U.S. Founding Father and first Secretary of the Treasury Alexander Hamilton was born in Charlestown, Nevis!"},
        {"year": "1983", "title": "Independence of Saint Kitts and Nevis", "summary": "Achieved full independence from Britain on September 19, 1983—making it the smallest sovereign nation in the Americas by both land area and population!"},
    ],
    "MAF": [
        {"year": "1648", "title": "Treaty of Concordia Splits the Island Peacefully", "summary": "France and the Netherlands signed the 1648 Treaty of Concordia dividing tiny 87 km² Saint Martin peacefully—still the world's smallest inhabited island shared by two nations!"},
        {"year": "2007", "title": "French Overseas Collectivity Established", "summary": "Northern Saint-Martin separated from Guadeloupe in 2007 to become its own self-governing French overseas collectivity."},
    ],
    "MSR": [
        {"year": "1632", "title": "Irish & African Heritage ('Emerald Isle of the Caribbean')", "summary": "Irish settlers arrived in 1632, blending with Afro-Caribbean heritage so deeply that Montserrat is the only place outside Ireland where St. Patrick's Day is a public national holiday!"},
        {"year": "1995–1997", "title": "Soufrière Hills Volcanic Eruption", "summary": "After centuries of dormancy, Soufrière Hills erupted and buried the former capital Plymouth in ash; islanders resiliently built a new community in the green northern half."},
    ],
    "MYT": [
        {"year": "1841", "title": "Sultan Andriantsoly Cedes Mayotte to France", "summary": "Seeking protection from neighboring island raids, Sultan Andriantsoly signed a treaty placing Mayotte under French administration in 1841."},
        {"year": "1974 & 2011", "title": "Referendums & 101st Department of France", "summary": "After voting to stay with France when neighboring Comoros became independent (1974), Mayotte voted overwhelmingly in 2009 to become France's 101st department in 2011."},
    ],
    "SHN": [
        {"year": "1502", "title": "Discovery by João da Nova", "summary": "Portuguese navigator João da Nova discovered the remote volcanic South Atlantic island on May 21, 1502, which became a vital freshwater stop for sailing ships."},
        {"year": "1815–1821", "title": "Exile of Napoleon Bonaparte", "summary": "Following his defeat at Waterloo, French Emperor Napoleon Bonaparte spent his final six years exiled at Longwood House on Saint Helena."},
        {"year": "2017", "title": "First Scheduled Commercial Flights", "summary": "After five centuries reachable ONLY by ocean ship, Saint Helena Airport opened regular scheduled flights connecting the island to South Africa."},
    ],
    "SPM": [
        {"year": "1520 & 1604", "title": "Basque, Breton & Norman Fishing Port", "summary": "Named by Portuguese explorer João Álvares Fagundes in 1520, the archipelago grew into a bustling French cod-fishing outpost near Newfoundland's Grand Banks."},
        {"year": "1816 & 1985", "title": "France's Last Territory in North America", "summary": "Permanently confirmed as French in 1816, Saint Pierre and Miquelon became a self-governing French overseas collectivity in 1985."},
    ],
    "TKL": [
        {"year": "c. 1000 CE", "title": "Polynesian Settlement of Atafu, Nukunonu & Fakaofo", "summary": "Polynesian voyagers settled the three coral atolls, developing a cooperative village sharing system called 'inati' where every catch is divided fairly among all families!"},
        {"year": "1926 & 2012", "title": "New Zealand Administration & 100% Solar Power!", "summary": "Administered by New Zealand since 1926, Tokelau made world headlines in 2012 by becoming the FIRST territory on Earth powered 100% by solar electricity!"},
    ],
    "VCT": [
        {"year": "1772–1796", "title": "Garifuna Resistance Led by Joseph Chatoyer", "summary": "Paramount Chief Joseph Chatoyer (Satuye) fiercely defended Saint Vincent's independence against European colonization and is honored as the nation's first National Hero."},
        {"year": "1979", "title": "Independence & La Soufrière Resilience", "summary": "Saint Vincent and the Grenadines gained full independence from Britain on October 27, 1979, later demonstrating remarkable community resilience during La Soufrière's 2021 eruption."},
    ],
    "VGB": [
        {"year": "1493", "title": "Sighted & Named the Virgin Islands", "summary": "Inhabited by Arawak and Carib islanders, the sheltered turquoise sailing channels were sighted during Columbus's second voyage in November 1493."},
        {"year": "1672", "title": "British Annexation of Tortola & Virgin Gorda", "summary": "England annexed Tortola from Dutch settlers in 1672, creating the British Virgin Islands."},
        {"year": "1967", "title": "Ministerial Self-Government", "summary": "The British Virgin Islands adopted a new constitution establishing an elected local government while growing into the 'Sailing Capital of the Caribbean.'"},
    ],
    "VIR": [
        {"year": "1672–1733", "title": "Danish West Indies & 1733 St. John Revolt", "summary": "Denmark colonized St. Thomas, St. John, and St. Croix; in 1733 enslaved Akwamu people on St. John staged one of the earliest major freedom revolts in the Americas."},
        {"year": "1848", "title": "Emancipation Led by General Buddhoe", "summary": "On July 3, 1848, thousands marched peacefully on Frederiksted led by Moses 'General Buddhoe' Gottlieb, forcing Governor Peter von Scholten to declare immediate emancipation!"},
        {"year": "1917", "title": "Transfer to the United States", "summary": "The United States purchased the islands from Denmark for $25 million in gold on March 31, 1917 (Transfer Day), creating the U.S. Virgin Islands."},
    ],
    "WLF": [
        {"year": "c. 800 BCE–1400s", "title": "Lapita Settlement & Tongan Influence", "summary": "Polynesian voyagers settled Uvea (Wallis) and Futuna, building ancient stone fortresses like Talietumu under the Tuʻi Tonga maritime sphere."},
        {"year": "1887 & 1961", "title": "French Overseas Collectivity with Three Customary Kings", "summary": "After a 1959 referendum, Wallis and Futuna became a French overseas collectivity in 1961—uniquely recognizing three traditional Polynesian kingdoms (Uvea, Alo, and Sigave) inside the French Republic!"},
    ],
}
