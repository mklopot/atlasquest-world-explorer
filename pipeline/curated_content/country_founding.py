"""Specific, dated History of Founding records (declarations of independence,
treaties, constitutions, acts of union, and charters with exact dates).

Distinct from the Country Overview (displayed above Quick Country Facts), this
module keeps 'History of Founding' focused strictly on concrete founding events.
"""

from __future__ import annotations

# Specific dated founding statements: ISO3 -> concise dated founding events
COUNTRY_FOUNDING_EVENTS: dict[str, str] = {
    # --- Major Curated & Global Nations ---
    "USA": "Declared independence on July 4, 1776 with the signing of the Declaration of Independence in Philadelphia; independence was formally recognized by the Treaty of Paris (September 3, 1783), and the U.S. Constitution was ratified on June 21, 1788.",
    "CAN": "Formed as a self-governing confederation on July 1, 1867 via the British North America Act (Constitution Act, 1867); achieved legislative independence under the Statute of Westminster (December 11, 1931) and full constitutional sovereignty with the Constitution Act of April 17, 1982.",
    "MEX": "Launched its independence movement with the Grito de Dolores on September 16, 1810; formally gained sovereignty through the Treaty of Córdoba (August 24, 1821) and the Declaration of Independence of the Mexican Empire (September 28, 1821), later adopting its current constitution on February 5, 1917.",
    "BRA": "Declared independence from Portugal on September 7, 1822 (Cry of Ipiranga by Dom Pedro I), recognized under the Treaty of Rio de Janeiro (August 29, 1825); transitioned from empire to republic via the Proclamation of the Republic on November 15, 1889.",
    "ARG": "Initiated self-rule in the May Revolution (May 25, 1810) and formally signed the Argentine Declaration of Independence at the Congress of Tucumán on July 9, 1816; unified under the Constitution of May 1, 1853.",
    "GBR": "Formed by the Acts of Union of May 1, 1707 (uniting England and Scotland into Great Britain) and the Act of Union of January 1, 1801 (adding Ireland); took its current borders following the Anglo-Irish Treaty of December 6, 1921 (effective 1922).",
    "FRA": "Rooted in the Treaty of Verdun (August 843), which established West Francia; modern republican founding began with the Declaration of the Rights of Man and of the Citizen (August 26, 1789) and proclamation of the First French Republic (September 21, 1792), with the current Fifth Republic established by the Constitution of October 4, 1958.",
    "DEU": "First unified as a modern nation-state on January 18, 1871 (Proclamation of the German Empire at Versailles); the Federal Republic of Germany was founded via the Basic Law (Grundgesetz) on May 23, 1949, and reunified under the Two Plus Four Treaty on October 3, 1990.",
    "ITA": "Unified into the Kingdom of Italy on March 17, 1861 following the Risorgimento; after World War II, voters approved a constitutional referendum on June 2, 1946 establishing the Italian Republic, governed under the Constitution of January 1, 1948.",
    "ESP": "United dynastically in 1479 under Ferdinand II of Aragon and Isabella I of Castile (with the 1492 completion of the Reconquista) and centralized via the Nueva Planta decrees (1707–1716); modern constitutional democracy was established by the Spanish Constitution ratified on December 6, 1978.",
    "PRT": "Established as an independent kingdom under Afonso Henriques following the Battle of Ourique (1139) and recognized by the Treaty of Zamora (October 5, 1143) and Papal Bull Manifestis Probatum (May 23, 1179); became a republic on October 5, 1910.",
    "NLD": "Declared independence from Spain via the Act of Abjuration (Plakkaat van Verlatinghe) on July 26, 1581, confirmed internationally by the Peace of Münster (May 15, 1648); established the modern Kingdom of the Netherlands at the Congress of Vienna on March 16, 1815.",
    "BEL": "Declared independence from the United Kingdom of the Netherlands on October 4, 1830, adopted its constitution on February 7, 1831, inaugurated King Leopold I on July 21, 1831, and gained international recognition via the Treaty of London (April 19, 1839).",
    "CHE": "Founded by the Federal Charter of August 1, 1291 uniting Uri, Schwyz, and Unterwalden; recognized as independent in the Peace of Westphalia (October 24, 1648), granted permanent neutrality at the Congress of Vienna (1815), and transformed into a modern federal state by the Constitution of September 12, 1848.",
    "AUT": "Elevated to a duchy by the Privilegium Minus charter on September 17, 1156; founded as the First Republic on November 12, 1918 and restored as a permanently neutral republic under the Austrian State Treaty signed on May 15, 1955.",
    "POL": "Traces statehood to the Baptism of Poland by Duke Mieszko I on April 14, 966 and coronation of King Bolesław I (1025); adopted Europe's first written constitution on May 3, 1791, regained independence on November 11, 1918, and established the modern Third Republic after the June 4, 1989 elections.",
    "CZE": "Founded as Czechoslovakia on October 28, 1918 following the Washington Declaration (October 18, 1918); peacefully established the independent Czech Republic on January 1, 1993 via the Constitutional Act on the Dissolution of Czechoslovakia.",
    "SVK": "Co-founded Czechoslovakia on October 28, 1918; adopted the Slovak Constitution on September 1, 1992 and peacefully became the independent Slovak Republic on January 1, 1993.",
    "HUN": "Founded as the Kingdom of Hungary upon the coronation of King Stephen I on December 25, 1000; became fully independent after the dissolution of Austria-Hungary in 1918 (Treaty of Trianon, June 4, 1920) and proclaimed the democratic Third Republic on October 23, 1989.",
    "SWE": "Consolidated as a sovereign kingdom under King Gustav Vasa upon his election on June 6, 1523 (ending the Kalmar Union); enacted its historic Instrument of Government on June 6, 1809 (updated 1974).",
    "NOR": "Traditional unification attributed to the Battle of Hafrsfjord (c. 872); adopted the Constitution of Eidsvoll on May 17, 1814 and achieved full peaceful independence from Sweden via the Karlstad Treaty on June 7, 1905.",
    "DNK": "Unified under King Harald Bluetooth around 965 CE (recorded on the Jelling Stones); transitioned from absolute monarchy to parliamentary constitutional monarchy via the Constitutional Act signed on June 5, 1849.",
    "FIN": "Declared independence from Russia on December 6, 1917 (ratified by the Finnish Parliament), recognized by Soviet Russia on December 31, 1917, and enacted its republican Constitution Act on July 17, 1919.",
    "ISL": "Established the Althing national parliament at Þingvellir in 930 CE; gained sovereignty under the Danish–Icelandic Act of Union (December 1, 1918) and formally proclaimed the independent Republic of Iceland on June 17, 1944.",
    "IRL": "Proclaimed in the Easter Proclamation (April 24, 1916) and First Dáil Declaration of Independence (January 21, 1919); established the Irish Free State via the Anglo-Irish Treaty (December 6, 1921), adopted Bunreacht na hÉireann (December 29, 1937), and declared a full republic under the Republic of Ireland Act (April 18, 1949).",
    "GRC": "Declared independence from the Ottoman Empire on March 25, 1821 (National Assembly of Epidaurus Constitution, January 1, 1822) and gained formal international recognition under the London Protocol of February 3, 1830.",
    "UKR": "Proclaimed the Ukrainian People's Republic via the Fourth Universal on January 22, 1918; adopted the Act of Declaration of Independence of Ukraine on August 24, 1991, confirmed by 92.3% of voters in the December 1, 1991 national referendum.",
    "RUS": "Traces statehood to Kievan Rus' (862–882) and the Grand Duchy of Moscow (Tsardom of Russia proclaimed January 16, 1547; Russian Empire November 2, 1721); the modern Russian Federation declared state sovereignty on June 12, 1990 and assumed the USSR's UN seat upon the Belavezha Accords (December 1991).",
    "LVA": "Proclaimed independence on November 18, 1918 (Act of Independence by the People's Council in Riga), secured borders via the Latvian–Soviet Peace Treaty of Riga (August 11, 1920), and restored full independence on August 21, 1991 following the May 4, 1990 Declaration of Restoration.",
    "EST": "Issued the Estonian Declaration of Independence (Manifesto to All the Peoples of Estonia) on February 24, 1918, secured sovereignty via the Treaty of Tartu (February 2, 1920), and restored full independence on August 20, 1991.",
    "LTU": "Crowned King Mindaugas on July 6, 1253; signed the Act of Independence of Lithuania on February 16, 1918, and became the first republic to restore independence from the USSR via the Act of March 11, 1990.",
    "ROU": "United Wallachia and Moldavia on January 24, 1859, proclaimed independence from the Ottoman Empire on May 9, 1877 (recognized in the Treaty of Berlin, July 13, 1878), and completed the Great Union with Transylvania on December 1, 1918.",
    "BGR": "Founded as the First Bulgarian Empire by Khan Asparuh via treaty with Byzantium in 681 CE; restored as an autonomous principality by the Treaty of San Stefano (March 3, 1878) and declared full independence on September 22, 1908.",
    "HRV": "Recognized as a medieval kingdom under King Tomislav in 925 CE; declared modern independence from Yugoslavia via the Constitutional Decision of June 25, 1991 (effective October 8, 1991).",
    "SRB": "Crowned King Stefan in 1217; won full international independence from the Ottoman Empire at the Congress of Berlin (July 13, 1878), co-founded Yugoslavia on December 1, 1918, and became a standalone sovereign republic on June 5, 2006.",
    "SVN": "Following the December 23, 1990 independence plebiscite (88.5% Yes), Parliament enacted the Basic Constitutional Charter declaring Slovenia independent on June 25, 1991, affirmed by the Brioni Agreement (July 7, 1991).",
    "BIH": "Medieval statehood attested by the Charter of Ban Kulin (August 29, 1189); declared modern independence from Yugoslavia on March 3, 1992 after a referendum, with its current federal constitution established by the Dayton Peace Agreement (December 14, 1995).",
    "MNE": "Internationally recognized as an independent principality at the Congress of Berlin (July 13, 1878); restored full modern independence on June 3, 2006 following its May 21, 2006 sovereignty referendum.",
    "MKD": "Declared peaceful independence from Yugoslavia on September 8, 1991 following a national referendum; adopted its current official name, North Macedonia, under the Prespa Agreement with Greece (effective February 12, 2019).",
    "ALB": "Proclaimed independent from the Ottoman Empire via the Albanian Declaration of Independence at Vlorë on November 28, 1912, recognized internationally by the Treaty of London (May 30, 1913).",
    "BLR": "Declared the Belarusian People's Republic on March 25, 1918; achieved modern independence on August 25, 1991 (Declaration of State Sovereignty given constitutional force) and co-signed the Belavezha Accords on December 8, 1991.",
    "MDA": "Medieval Principality of Moldavia established in 1359; declared modern independence from the Soviet Union via the Declaration of Independence of the Republic of Moldova on August 27, 1991.",
    "LUX": "Founded in 963 CE around Lucilinburhuc fortress; established as an independent Grand Duchy at the Congress of Vienna (June 9, 1815), with its borders and perpetual neutrality guaranteed by the Treaties of London (April 19, 1839 and May 11, 1867).",
    "MLT": "Gained independence from the United Kingdom via the Malta Independence Act on September 21, 1964, and became a parliamentary republic on December 13, 1974.",
    "CYP": "Gained independence from Britain on August 16, 1960 under the Zürich and London Agreements (signed February 19, 1959).",
    "AND": "Established as a joint co-principality by the Paréage Charter signed on September 8, 1278; adopted its modern democratic constitution by referendum on March 14, 1993.",
    "MCO": "House of Grimaldi seized the Rock of Monaco on January 8, 1297; full sovereignty was formally recognized by France in the Franco-Monegasque Treaty of February 2, 1861.",
    "SMR": "Traditionally founded on September 3, 301 CE by Saint Marinus atop Mount Titano; codified its constitutional Statutes on October 8, 1600.",
    "LIE": "Created as an Imperial Principality by Emperor Charles VI on January 23, 1719; achieved full sovereignty on August 23, 1866 upon the dissolution of the German Confederation.",
    "VAT": "Established as an independent sovereign city-state on February 11, 1929 with the signing of the Lateran Treaty between the Holy See and the Kingdom of Italy (effective June 7, 1929).",
    "XKX": "Unilaterally declared independence from Serbia on February 17, 2008 via the Declaration of Independence adopted by the Assembly of Kosovo, adopting its constitution on June 15, 2008.",
    "NCY": "Following the July 1974 division of Cyprus, Turkish Cypriot leaders issued the Declaration of Independence of the Turkish Republic of Northern Cyprus on November 15, 1983 (recognized only by Turkey).",
    "CRM": "Transferred within the USSR from the Russian SFSR to the Ukrainian SSR by decree on February 19, 1954; became part of independent Ukraine in 1991 (confirmed by the 1991 referendum) before Russia signed an internationally disputed annexation treaty on March 18, 2014.",
    "PMR": "Separatist delegates in Tiraspol proclaimed the breakaway Pridnestrovian Moldavian Republic on September 2, 1990; following the 1992 Transnistria War, a July 21, 1992 ceasefire agreement froze its unrecognized de facto separation from Moldova.",
    # --- Asia & Middle East ---
    "JPN": "Traditional founding dated to Emperor Jimmu on February 11, 660 BCE; modernized into a unified constitutional state via the Meiji Restoration (January 3, 1868) and adopted its current pacifist Constitution on May 3, 1947.",
    "CHN": "First unified under Emperor Qin Shi Huang in 221 BCE; transitioned from imperial rule via the Republic of China (January 1, 1912) before Mao Zedong proclaimed the People's Republic of China in Beijing on October 1, 1949.",
    "TWN": "The Republic of China (founded January 1, 1912 on the mainland) relocated its central government to Taipei in December 1949 following the Chinese Civil War; lifted martial law on July 15, 1987 and held its first direct presidential election on March 23, 1996.",
    "IND": "Gained independence from British rule at midnight on August 15, 1947 via the Indian Independence Act (1947), and became a sovereign democratic republic when the Constitution of India took effect on January 26, 1950.",
    "PAK": "Founded on August 14, 1947 via the Indian Independence Act and Partition of British India (following the March 23, 1940 Lahore Resolution); became an Islamic republic under its first constitution on March 23, 1956.",
    "BGD": "Declared independence from Pakistan on March 26, 1971, winning sovereignty upon the Instrument of Surrender signed in Dhaka on December 16, 1971, and enacting its constitution on December 16, 1972.",
    "LKA": "Gained independence from Britain as the Dominion of Ceylon on February 4, 1948 (Ceylon Independence Act), and became the Republic of Sri Lanka under a new constitution on May 22, 1972.",
    "NPL": "Unified into the Kingdom of Nepal by King Prithvi Narayan Shah on September 25, 1768; never colonized, it formally abolished the monarchy and declared a Federal Democratic Republic on May 28, 2008.",
    "BTN": "Unified as a distinct state in the 1630s by Ngawang Namgyal; established its hereditary monarchy on December 17, 1907 (coronation of Ugyen Wangchuck) and enacted its first democratic constitution on July 18, 2008.",
    "MDV": "Ended its British protectorate and gained full independence via the Anglo-Maldivian Agreement signed on July 26, 1965; transitioned from sultanate to republic on November 11, 1968.",
    "KOR": "Established the Republic of Korea on August 15, 1948 following UN-supervised elections and the Constitution of July 17, 1948; transitioned to its current Sixth Republic democratic constitution on February 25, 1988.",
    "PRK": "Following the 1945 post-WWII division of Korea along the 38th parallel, Kim Il Sung proclaimed the Democratic People's Republic of Korea on September 9, 1948.",
    "MNG": "Founded as the Mongol Empire by Genghis Khan in 1206; declared modern independence from the Qing Dynasty on December 29, 1911 (reaffirmed July 11, 1921) and adopted a democratic constitution on January 13, 1992.",
    "IDN": "Sukarno and Mohammad Hatta read the Proclamation of Indonesian Independence on August 17, 1945; the Netherlands formally transferred sovereignty at the Dutch–Indonesian Round Table Conference on December 27, 1949.",
    "PHL": "Proclaimed independence from Spain on June 12, 1898 (Malolos Republic, January 23, 1899), and achieved full recognized sovereignty from the United States via the Treaty of Manila on July 4, 1946.",
    "VNM": "Ho Chi Minh read the Proclamation of Independence on September 2, 1945; following the Geneva Accords (1954) and the end of the Vietnam War (1975), North and South Vietnam officially unified as the Socialist Republic of Vietnam on July 2, 1976.",
    "THA": "Traces continuous sovereignty to the Sukhothai Kingdom (1238), Ayutthaya (1351), and the Chakri Dynasty founded on April 6, 1782; transitioned from absolute to constitutional monarchy via the Siamese Revolution of June 24, 1932.",
    "MYS": "The Federation of Malaya gained independence from Britain on August 31, 1957 (Merdeka Day), and united with Sabah, Sarawak, and Singapore via the Malaysia Agreement on September 16, 1963 to form Malaysia.",
    "SGP": "Became a fully independent sovereign republic on August 9, 1965 upon signing the Independence of Singapore Agreement separating from Malaysia.",
    "BRN": "Resumed full international sovereignty from British protection on January 1, 1984 under the Treaty of Friendship and Cooperation signed with the UK in 1979.",
    "KHM": "Gained full independence from France on November 9, 1953; following decades of conflict, the Paris Peace Agreements (October 23, 1991) restored the constitutional Kingdom of Cambodia on September 24, 1993.",
    "LAO": "Unified as the Kingdom of Lan Xang in 1353; achieved full independence from France via the Franco-Lao Treaty of October 22, 1953, and proclaimed the Lao People's Democratic Republic on December 2, 1975.",
    "MMR": "Gained independence from British colonial rule on January 4, 1948 under the Burma Independence Act (following the February 12, 1947 Panglong Agreement).",
    "TLS": "First declared independence from Portugal on November 28, 1975; after a UN-supervised referendum (August 30, 1999), formally became a sovereign nation on May 20, 2002.",
    "ISR": "Founded on May 14, 1948 when David Ben-Gurion signed and read the Israeli Declaration of Independence in Tel Aviv, following UN General Assembly Resolution 181 (November 29, 1947).",
    "PSE": "Proclaimed the State of Palestine via the Palestinian Declaration of Independence on November 15, 1988; established the Palestinian Authority under the Oslo Accords (September 13, 1993) and gained UN Non-Member Observer State status on November 29, 2012.",
    "JOR": "Achieved full independence from the British Mandate via the Treaty of London (March 22, 1946), proclaiming the Hashemite Kingdom of Jordan on May 25, 1946.",
    "LBN": "Declared independence from the French Mandate on November 22, 1943 (ratified by constitutional amendments removing Mandate clauses, with final foreign troop withdrawal in 1946).",
    "SYR": "Proclaimed independence from France on April 17, 1946 (Evacuation Day, when the last French troops withdrew under the Franco-Syrian independence arrangements).",
    "IRQ": "Achieved formal independence from the British Mandate on October 3, 1932 upon admission to the League of Nations (following the Anglo-Iraqi Treaty of June 30, 1930); became a republic on July 14, 1958.",
    "IRN": "Traces statehood to the Achaemenid Persian Empire founded by Cyrus the Great in 550 BCE and modern territorial unification under the Safavids (1501); established the Islamic Republic following the February 11, 1979 revolution and April 1, 1979 referendum.",
    "TUR": "Founded as the modern Republic of Turkey on October 29, 1923 by Mustafa Kemal Atatürk following the Treaty of Lausanne (July 24, 1923), which replaced the Ottoman Empire.",
    "SAU": "United the Kingdoms of Hejaz and Nejd into the Kingdom of Saudi Arabia by royal decree of King Abdulaziz (Ibn Saud) on September 23, 1932.",
    "ARE": "Founded on December 2, 1971 when six Trucial States signed the Provisional Constitution uniting under Sheikh Zayed bin Sultan Al Nahyan (joined by Ras Al Khaimah on February 10, 1972).",
    "QAT": "Unified under Sheikh Jassim bin Mohammed Al Thani on December 18, 1878, and gained full independence from its British protectorate treaty on September 3, 1971.",
    "KWT": "Founded as an autonomous sheikhdom under Sabah I around 1752; terminated the 1899 British protectorate agreement and declared full independence on June 19, 1961.",
    "BHR": "Terminated its British protectorate treaty and declared full independence on August 15, 1971, becoming a constitutional kingdom on February 14, 2002.",
    "OMN": "Established modern unbroken independence by expelling Portuguese garrisons from Muscat on January 26, 1650, with the current Al Busaid Dynasty founded in 1744.",
    "YEM": "Formed on May 22, 1990 through the Unity Agreement merging the Yemen Arab Republic (North Yemen) and the People's Democratic Republic of Yemen (South Yemen).",
    "AFG": "Founded as the Durrani Empire by Ahmad Shah Durrani in October 1747; gained full diplomatic independence from Britain via the Treaty of Rawalpindi signed on August 19, 1919.",
    "GEO": "Proclaimed the Democratic Republic of Georgia via the Act of Independence on May 26, 1918, and restored independence from the Soviet Union via the Act of Restoration of State Independence on April 9, 1991.",
    "ARM": "Proclaimed the First Republic on May 28, 1918; declared restoration of independence from the Soviet Union on September 21, 1991 following a 99.5% referendum vote.",
    "AZE": "Proclaimed the Azerbaijan Democratic Republic on May 28, 1918, and restored independence from the Soviet Union via the Constitutional Act of October 18, 1991.",
    "KAZ": "Kazakh Khanate founded in 1465; enacted the Constitutional Law on State Independence from the Soviet Union on December 16, 1991.",
    "UZB": "Declared independence from the Soviet Union on August 31, 1991 (effective September 1, 1991) by resolution of the Supreme Soviet of Uzbekistan.",
    "KGZ": "Adopted the Declaration of State Independence from the Soviet Union on August 31, 1991.",
    "TJK": "Adopted the Declaration of State Independence from the Soviet Union on September 9, 1991.",
    "TKM": "Declared independence from the Soviet Union on October 27, 1991 following a national referendum, and gained UN-recognized Permanent Neutrality on December 12, 1995.",
    # --- Americas (South, Central, Caribbean) ---
    "COL": "Declared independence from Spain on July 20, 1810 (Cry of Independence in Bogotá), secured sovereignty at the Battle of Boyacá (August 7, 1819), and ratified its current constitution on July 4, 1991.",
    "PER": "José de San Martín proclaimed Peru's Declaration of Independence in Lima on July 28, 1821, sealed militarily by the Battle of Ayacucho on December 9, 1824.",
    "CHL": "Established its First Government Junta on September 18, 1810 and formally signed the Chilean Declaration of Independence on February 12, 1818 following victory at Chacabuco and Maipú.",
    "VEN": "Signed the Venezuelan Declaration of Independence on July 5, 1811 (first Spanish South American colony to declare full independence), confirmed at the Battle of Carabobo (June 24, 1821) and separation from Gran Colombia on January 13, 1830.",
    "ECU": "Initiated its independence struggle on August 10, 1809, won decisive freedom at the Battle of Pichincha (May 24, 1822), and separated from Gran Colombia as an independent republic on May 13, 1830.",
    "BOL": "Signed the Act of Independence of Upper Peru on August 6, 1825, naming the new republic in honor of Simón Bolívar.",
    "PRY": "Achieved bloodless independence from Spain on May 14–15, 1811, formally ratifying its Act of Independence on November 25, 1842.",
    "URY": "Proclaimed the Declaration of Independence at Florida on August 25, 1825, recognized internationally via the Treaty of Montevideo (August 27, 1828), and swore in its first Constitution on July 18, 1830.",
    "GUY": "Gained independence from the United Kingdom on May 26, 1966 under the Guyana Independence Act, becoming a republic on February 23, 1970.",
    "SUR": "Gained peaceful independence from the Kingdom of the Netherlands on November 25, 1975 via the Charter amendment and Independence Treaty.",
    "CRI": "Declared independence from Spain alongside Central America via the Act of Independence of September 15, 1821, and became a fully separate republic on August 31, 1848 (abolishing its military in the Constitution of November 7, 1949).",
    "PAN": "Declared independence from Spain on November 28, 1821, and declared separation from Colombia on November 3, 1903, founding the modern Republic of Panama.",
    "GTM": "Signed the Act of Independence of Central America from Spain on September 15, 1821, and established the standalone Republic of Guatemala by decree on March 21, 1847.",
    "HND": "Signed the Central American Act of Independence on September 15, 1821, and declared itself an independent sovereign republic on November 5, 1838.",
    "SLV": "Signed the Act of Independence of Central America on September 15, 1821, and declared itself a fully sovereign republic on February 2, 1841.",
    "NIC": "Signed the Act of Independence of Central America on September 15, 1821, and separated from the Central American Federation as an independent republic on April 30, 1838.",
    "BLZ": "Gained full independence from the United Kingdom on September 21, 1981 under the Belize Act 1981.",
    "CUB": "Declared independence from Spain in the Grito de Yara (October 10, 1868); following the 1898 Treaty of Paris, formally inaugurated the independent Republic of Cuba on May 20, 1902.",
    "HTI": "Jean-Jacques Dessalines proclaimed the Haitian Declaration of Independence on January 1, 1804 at Gonaïves, establishing the world's first independent Black republic.",
    "DOM": "Proclaimed independence on February 27, 1844 under Juan Pablo Duarte, Francisco del Rosario Sánchez, and Matías Ramón Mella, and adopted its first constitution on November 6, 1844.",
    "JAM": "Gained full independence from the United Kingdom on August 6, 1962 under the Jamaica Independence Act 1962.",
    "TTO": "Gained independence from the United Kingdom on August 31, 1962 (Trinidad and Tobago Independence Act), becoming a republic on August 1, 1976.",
    "BRB": "Gained independence from the United Kingdom on November 30, 1966 (Barbados Independence Act), and transitioned to a parliamentary republic on November 30, 2021.",
    "BHS": "Gained full independence as a Commonwealth realm on July 10, 1973 via the Bahamas Independence Order 1973.",
    "GUF": "Established as a French settlement at Cayenne in 1643; transformed from colony to an integral Overseas Department of France by the Departmentalization Law of March 19, 1946.",
    # --- Africa ---
    "EGY": "Unified under Pharaoh Narmer around 3100 BCE; achieved modern independence from Britain via the Unilateral Declaration of February 28, 1922 and proclaimed the Republic of Egypt on June 18, 1953.",
    "ZAF": "Formed the Union of South Africa on May 31, 1910 (South Africa Act 1909), became a republic on May 31, 1961, and founded its multiracial constitutional democracy with the first universal election on April 27, 1994 and Constitution of December 10, 1996.",
    "NGA": "Gained independence from Britain on October 1, 1960 under the Nigeria Independence Act 1960, and became the Federal Republic of Nigeria on October 1, 1963.",
    "KEN": "Gained independence from the United Kingdom on December 12, 1963 (Jamhuri Day), becoming a republic on December 12, 1964.",
    "ETH": "Traces unbroken sovereign statehood to the Kingdom of Aksum (1st century CE) and Solomonic Dynasty (1270); preserved independence against Italy at the Battle of Adwa (March 1, 1896, Treaty of Addis Ababa) and adopted its current Federal Constitution on August 21, 1995.",
    "GHA": "Became the first sub-Saharan African colony to achieve independence from European rule on March 6, 1957 (Ghana Independence Act), becoming a republic on July 1, 1960.",
    "MAR": "Founded as an independent kingdom under the Idrisid Dynasty in 789 CE (current Alaouite Dynasty since 1666); regained full modern independence via the Franco-Moroccan Joint Declaration of March 2, 1956 and Spanish-Moroccan Declaration of April 7, 1956.",
    "DZA": "Gained independence from France on July 5, 1962 following the Évian Accords (signed March 18, 1962) and the July 1, 1962 independence referendum.",
    "TUN": "Gained independence from the French protectorate via the Franco-Tunisian Protocol signed on March 20, 1956, proclaiming the Republic of Tunisia on July 25, 1957.",
    "LBY": "Declared independence as the United Kingdom of Libya on December 24, 1951 pursuant to United Nations General Assembly Resolution 289 (November 21, 1949).",
    "SDN": "Proclaimed independence from the Anglo-Egyptian Condominium on January 1, 1956 following Parliament's December 19, 1955 declaration.",
    "SSD": "Became the world's newest sovereign nation on July 9, 2011 following the January 2011 referendum (98.8% Yes) mandated by the Comprehensive Peace Agreement of January 9, 2005.",
    "TZA": "Tanganyika (independent December 9, 1961) and Zanzibar (independent December 10, 1963) signed the Articles of Union on April 26, 1964 to create the United Republic of Tanzania.",
    "UGA": "Gained independence from the United Kingdom on October 9, 1962 under the Uganda Independence Act 1962.",
    "RWA": "Gained independence from the Belgian UN trusteeship on July 1, 1962 following the September 25, 1961 referendum.",
    "SEN": "Gained independence from France (initially within the Mali Federation on April 4, 1960) and proclaimed the separate Republic of Senegal on August 20, 1960.",
    "MLI": "Gained independence as the Mali Federation on June 20, 1960, and proclaimed the independent Republic of Mali on September 22, 1960.",
    "CIV": "Proclaimed independence from France on August 7, 1960.",
    "CMR": "French Cameroon gained independence on January 1, 1960, and united with Southern British Cameroons on October 1, 1961 following a UN plebiscite.",
    "COD": "Gained independence from Belgium on June 30, 1960 following the Belgo-Congolese Round Table Conference (January–February 1960).",
    "COG": "Proclaimed independence from France on August 15, 1960.",
    "AGO": "Proclaimed independence from Portugal on November 11, 1975 following the Alvor Agreement (January 15, 1975).",
    "MOZ": "Proclaimed independence from Portugal on June 25, 1975 under the Lusaka Accord (signed September 7, 1974).",
    "ZWE": "Gained internationally recognized independence on April 18, 1980 following the Lancaster House Agreement signed on December 21, 1979.",
    "ZMB": "Gained peaceful independence from Britain as the Republic of Zambia on October 24, 1964 under the Zambia Independence Act.",
    "BWA": "Gained peaceful independence from the British Bechuanaland Protectorate on September 30, 1966 under the Botswana Independence Act.",
    "NAM": "Achieved independence from South African administration on March 21, 1990 following UN Security Council Resolution 435 and the December 22, 1988 Tripartite Accord.",
    "MWI": "Gained independence from the United Kingdom on July 6, 1964 under the Malawi Independence Act, becoming a republic on July 6, 1966.",
    "MDG": "Proclaimed full independence from France on June 26, 1960.",
    "MUS": "Gained independence from the United Kingdom on March 12, 1968 under the Mauritius Independence Act, becoming a republic on March 12, 1992.",
    "SYC": "Gained independence from the United Kingdom as a republic on June 29, 1976.",
    "CPV": "Gained independence from Portugal on July 5, 1975 under the Lisbon Independence Agreement (December 19, 1974).",
    "ERI": "Formally declared independence from Ethiopia on May 24, 1993 following the April 1993 UN-monitored referendum (99.8% Yes).",
    "SOM": "Formed on July 1, 1960 by the Act of Union merging the newly independent State of Somaliland (June 26, 1960) and the Trust Territory of Somaliland (July 1, 1960).",
    "SML": "First gained independence from Britain on June 26, 1960 before uniting with Somalia on July 1, 1960; northern delegates signed the Burao Declaration restoring Somaliland's independence on May 18, 1991 (unrecognized by UN states).",
    "ESH": "Following the Madrid Accords (November 14, 1975) ending Spanish colonial rule, the Polisario Front proclaimed the Sahrawi Arab Democratic Republic on February 27, 1976 while Morocco claimed the territory.",
    "LBR": "Signed the Liberian Declaration of Independence and Constitution on July 26, 1847, establishing Africa's oldest modern republic.",
    "SLE": "Gained independence from Britain on April 27, 1961 (Sierra Leone Independence Act), becoming a republic on April 19, 1971.",
    # --- Oceania & Antarctica ---
    "AUS": "Federated six British colonies into the Commonwealth of Australia on January 1, 1901 via the Commonwealth of Australia Constitution Act (July 9, 1900); gained full legal independence via the Statute of Westminster Adoption Act (1942) and Australia Act (March 3, 1986).",
    "NZL": "Founding compact signed on February 6, 1840 (Treaty of Waitangi between the British Crown and Māori rangatira); became a Dominion on September 26, 1907 and achieved full legislative sovereignty via the Statute of Westminster Adoption Act (November 25, 1947).",
    "PNG": "Gained peaceful independence from Australian administration on September 16, 1975 under the Papua New Guinea Independence Act.",
    "FJI": "Gained independence from the United Kingdom on October 10, 1970 (Fiji Independence Act), becoming a republic on October 7, 1987.",
    "WSM": "Became the first Polynesian nation to gain independence on January 1, 1962 under New Zealand's Western Samoa Act 1961.",
    "TON": "Unified under King George Tupou I in 1845, enacted its Constitution on November 4, 1875, and ended its British Treaty of Friendship on June 4, 1970.",
    "VUT": "Ended the Anglo-French Condominium and became the independent Republic of Vanuatu on July 30, 1980.",
    "SLB": "Gained independence from Britain on July 7, 1978 under the Solomon Islands Act 1978.",
    "KIR": "Gained independence from the United Kingdom as the Republic of Kiribati on July 12, 1979.",
    "PLW": "Adopted its Constitution on January 1, 1981 and achieved full independence on October 1, 1994 under the Compact of Free Association with the United States.",
    "FSM": "Ratified its Constitution on May 10, 1979 and achieved full sovereignty on November 3, 1986 under the Compact of Free Association.",
    "MHL": "Ratified its Constitution on May 1, 1979 and achieved full sovereignty on October 21, 1986 under the Compact of Free Association.",
    "NRU": "Achieved independence from UN trusteeship (Australia, New Zealand, UK) on January 31, 1968.",
    "TUV": "Peacefully separated from the Gilbert Islands (1975) and gained full independence from Britain on October 1, 1978.",
    "COK": "Achieved full self-government in free association with New Zealand on August 4, 1965 under the Cook Islands Constitution Act.",
    "NIU": "Achieved self-government in free association with New Zealand on October 19, 1974 following a UN-supervised referendum.",
    "ATA": "Governed peacefully by the Antarctic Treaty signed in Washington, D.C. on December 1, 1959 (entered into force June 23, 1961), reserving the continent strictly for science and peace.",
}


def build_founding_milestones(
    iso3: str,
    name: str,
    events: list[dict],
    founded_year: str | None,
) -> str:
    """Return a concise, strictly dated History of Founding statement (treaties,
    declarations, constitutions, charters) — never a general geography overview!
    """
    if iso3 in COUNTRY_FOUNDING_EVENTS:
        return COUNTRY_FOUNDING_EVENTS[iso3]

    # Pick the concrete founding / independence / treaty / status milestone(s) from chronological events
    founding_keywords = (
        "independ", "treaty", "constitution", "charter", "act", "found",
        "status", "autonom", "department", "collectivity", "territory",
        "discover", "settle", "referendum", "accord", "proclaim", "republic",
        "sovereign", "union", "transfer", "ceded", "self-govern",
    )
    picked = [
        ev for ev in events
        if any(k in f"{ev.get('title', '')} {ev.get('summary', '')}".lower() for k in founding_keywords)
    ]
    if not picked:
        picked = events[:2]
    else:
        picked = picked[:2]

    if picked:
        parts = []
        for ev in picked:
            yr = ev.get("year")
            summ = (ev.get("summary") or "").strip()
            if yr and str(yr) not in summ:
                parts.append(f"({yr}) {summ}")
            else:
                parts.append(summ)
        return " ".join(parts)

    if founded_year:
        return f"{name}'s modern constitutional and territorial status was formally established in {founded_year}."
    return f"{name}'s modern territorial administration was formally defined through international treaties and constitutional charters."
