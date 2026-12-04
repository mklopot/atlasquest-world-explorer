"""Specific, named famous people (with Wikipedia portrait titles) for Europe,
Asia, Oceania, and Polar entities beyond the flagship CURATED_COUNTRIES catalog.
Zero generic 'community leaders' placeholders!
"""

from __future__ import annotations

FAMOUS_PEOPLE_EURASIA_OCEANIA: dict[str, list[dict]] = {
    # ==================== EUROPE (30) ====================
    "LVA": [
        {"name": "Rainis (Jānis Pliekšāns)", "role": "Poet & Playwright", "note": "Latvia's most celebrated poet and statesman whose plays helped inspire Latvia's independence movement.", "wiki": "Rainis"},
        {"name": "Mikhail Tal", "role": "World Chess Champion", "note": "Born in Riga and nicknamed 'The Magician from Riga,' he won the 1960 World Chess Championship at age 23 with daring sacrifices!", "wiki": "Mikhail Tal"},
        {"name": "Kristaps Porziņģis", "role": "NBA Champion", "note": "7-foot-2 basketball star from Liepāja who helped lead the Boston Celtics to the 2024 NBA Championship.", "wiki": "Kristaps Porziņģis"},
    ],
    "EST": [
        {"name": "Arvo Pärt", "role": "Composer", "note": "One of the world's most performed living classical composers, famous for inventing the serene 'tintinnabuli' musical style.", "wiki": "Arvo Pärt"},
        {"name": "Lydia Koidula", "role": "Poet & Playwright", "note": "19th-century 'Nightingale of the Emajõgi' whose poems helped launch Estonia's national Song Festival tradition.", "wiki": "Lydia Koidula"},
        {"name": "Jaan Tallinn", "role": "Computer Programmer", "note": "Estonian software engineer who co-created Skype and champions safe artificial intelligence research.", "wiki": "Jaan Tallinn"},
    ],
    "LTU": [
        {"name": "Mikalojus Konstantinas Čiurlionis", "role": "Painter & Composer", "note": "Visionary artist and symphonic composer who painted dreamlike musical landscapes—even an asteroid and mountain peak bear his name!", "wiki": "Mikalojus Konstantinas Čiurlionis"},
        {"name": "Arvydas Sabonis", "role": "Basketball Hall of Famer", "note": "Legendary Lithuanian center who won Olympic medals and dazzled NBA fans with magical no-look passes.", "wiki": "Arvydas Sabonis"},
        {"name": "Rūta Meilutytė", "role": "Olympic Gold Swimmer", "note": "Kaunas-born breaststroke world-record holder who stunned the world by winning Olympic gold at just 15 years old!", "wiki": "Rūta Meilutytė"},
    ],
    "HUN": [
        {"name": "Ernő Rubik", "role": "Inventor & Architect", "note": "Budapest architecture professor who invented the Rubik's Cube in 1974—now the world's best-selling puzzle!", "wiki": "Ernő Rubik"},
        {"name": "Katalin Karikó", "role": "Nobel Prize Biochemist", "note": "Szolnok-born scientist whose mRNA breakthroughs won the 2023 Nobel Prize in Medicine and saved millions of lives.", "wiki": "Katalin Karikó"},
        {"name": "Franz Liszt", "role": "Composer & Pianist", "note": "19th-century piano superstar whose electrifying concerts invented the modern solo piano recital.", "wiki": "Franz Liszt"},
    ],
    "HRV": [
        {"name": "Nikola Tesla", "role": "Electrical Inventor", "note": "Born in Smiljan, Croatia, he pioneered alternating-current (AC) electricity, induction motors, and wireless transmission!", "wiki": "Nikola Tesla"},
        {"name": "Luka Modrić", "role": "Soccer Midfielder & Ballon d'Or Winner", "note": "Captain of Croatia's national team who led his small nation of 3.9 million to the 2018 World Cup Final and won the Ballon d'Or.", "wiki": "Luka Modrić"},
        {"name": "Ivana Brlić-Mažuranić", "role": "Children's Author", "note": "Known as the 'Croatian Hans Christian Andersen,' nominated four times for the Nobel Prize in Literature for her Slavic fairy tales.", "wiki": "Ivana Brlić-Mažuranić"},
    ],
    "SRB": [
        {"name": "Novak Djokovic", "role": "Tennis Champion", "note": "Belgrade-born tennis legend who won an all-time men's record 24 Grand Slam singles titles and 2024 Olympic gold!", "wiki": "Novak Djokovic"},
        {"name": "Milutin Milanković", "role": "Mathematician & Astronomer", "note": "Calculated the Milankovitch orbital cycles proving how slow shifts in Earth's orbit cause Ice Ages.", "wiki": "Milutin Milanković"},
        {"name": "Nikola Jokić", "role": "NBA MVP & Champion", "note": "Sombor-born basketball center who won three NBA MVP awards and led the Denver Nuggets to the 2023 NBA title.", "wiki": "Nikola Jokić"},
    ],
    "ROU": [
        {"name": "Nadia Comăneci", "role": "Olympic Gymnastics Legend", "note": "At age 14 at the 1976 Montreal Olympics, she became the FIRST gymnast in history to score a perfect 10.0!", "wiki": "Nadia Comăneci"},
        {"name": "Henri Coandă", "role": "Aerodynamics Pioneer", "note": "Built the early thermojet Coandă-1910 aircraft and discovered the Coandă fluid-flow effect used on modern airplane wings.", "wiki": "Henri Coandă"},
        {"name": "Constantin Brâncuși", "role": "Modernist Sculptor", "note": "Revolutionized 20th-century sculpture with sleek abstract bronze and marble works like 'Bird in Space.'", "wiki": "Constantin Brâncuși"},
    ],
    "BGR": [
        {"name": "John Vincent Atanasoff", "role": "Computer Pioneer", "note": "Bulgarian-American physicist who conceived and built the Atanasoff–Berry electronic digital computer (1939).", "wiki": "John Vincent Atanasoff"},
        {"name": "Hristo Stoichkov", "role": "Soccer Ballon d'Or Winner", "note": "Led Bulgaria to the 1994 FIFA World Cup semifinals as the tournament's top scorer and won Europe's Ballon d'Or.", "wiki": "Hristo Stoichkov"},
        {"name": "Stefka Kostadinova", "role": "Olympic High Jump Champion", "note": "Set the women's world high-jump record (2.09 m) in 1987—a record that stood unbeaten for 37 years!", "wiki": "Stefka Kostadinova"},
    ],
    "SVK": [
        {"name": "Štefan Banič", "role": "Parachute Inventor", "note": "Slovak inventor who patented a practical aviation parachute in 1913 and tested it by jumping off a 15-story building!", "wiki": "Štefan Banič"},
        {"name": "Peter Sagan", "role": "Champion Cyclist", "note": "Žilina-born road racer who won three consecutive UCI World Championships and a record seven Tour de France green jerseys.", "wiki": "Peter Sagan"},
        {"name": "Petra Vlhová", "role": "Olympic Alpine Ski Champion", "note": "Won Slovakia's first-ever Olympic gold medal in alpine skiing (slalom) at the 2022 Winter Olympics.", "wiki": "Petra Vlhová"},
    ],
    "SVN": [
        {"name": "Luka Dončić", "role": "NBA All-Star", "note": "Ljubljana-born basketball superstar who led Slovenia to the EuroBasket 2017 title at age 18 and dominates the NBA.", "wiki": "Luka Dončić"},
        {"name": "Tadej Pogačar", "role": "Tour de France Champion", "note": "Multiple-time Tour de France and Giro d'Italia winner hailed as one of cycling's greatest all-around racers.", "wiki": "Tadej Pogačar"},
        {"name": "Herman Potočnik", "role": "Spaceflight Engineer", "note": "Published the first detailed engineering blueprint for a rotating geostationary space station in 1929.", "wiki": "Herman Potočnik"},
    ],
    "BLR": [
        {"name": "Marc Chagall", "role": "Modernist Painter", "note": "Born in Vitebsk, he painted poetic, colorful floating dreamscapes celebrated in museums worldwide.", "wiki": "Marc Chagall"},
        {"name": "Svetlana Alexievich", "role": "Nobel Prize Author", "note": "Awarded the 2015 Nobel Prize in Literature for her gripping oral-history books capturing everyday human courage.", "wiki": "Svetlana Alexievich"},
        {"name": "Aryna Sabalenka", "role": "Grand Slam Tennis Champion", "note": "Minsk-born world #1 tennis player and multiple-time Australian Open and US Open champion.", "wiki": "Aryna Sabalenka"},
    ],
    "MDA": [
        {"name": "Stephen the Great (Ștefan cel Mare)", "role": "Medieval Prince", "note": "15th-century ruler of Moldavia celebrated for defending the principality and building dozens of painted monasteries.", "wiki": "Stephen the Great"},
        {"name": "Eugen Doga", "role": "Composer", "note": "Moldovan composer whose sweeping film waltz ('My Sweet and Tender Beast') was honored by UNESCO as a 20th-century musical masterpiece.", "wiki": "Eugen Doga"},
        {"name": "Maia Sandu", "role": "Stateswoman", "note": "Harvard-educated economist who became Moldova's first female president in 2020 and championed European integration.", "wiki": "Maia Sandu"},
    ],
    "BIH": [
        {"name": "Ivo Andrić", "role": "Nobel Prize Novelist", "note": "Won the 1961 Nobel Prize in Literature for 'The Bridge on the Drina,' chronicling centuries of Bosnian history.", "wiki": "Ivo Andrić"},
        {"name": "Vladimir Prelog", "role": "Nobel Prize Chemist", "note": "Sarajevo-born organic chemist who won the 1975 Nobel Prize in Chemistry for his work on 3D stereochemistry.", "wiki": "Vladimir Prelog"},
        {"name": "Edin Džeko", "role": "Soccer Striker & UNICEF Ambassador", "note": "Sarajevo-born star striker who became Bosnia and Herzegovina's all-time top scorer and led his country to its first World Cup (2014).", "wiki": "Edin Džeko"},
    ],
    "MNE": [
        {"name": "Petar II Petrović-Njegoš", "role": "Poet & Prince-Bishop", "note": "19th-century leader and author of 'The Mountain Wreath,' widely revered as Montenegro's greatest poet.", "wiki": "Petar II Petrović-Njegoš"},
        {"name": "Miloš Raonić", "role": "Tennis Star", "note": "Podgorica-born Wimbledon finalist known for one of the fastest serves in professional tennis history.", "wiki": "Milos Raonic"},
        {"name": "Dejan Savićević", "role": "Soccer Legend", "note": "Titograd (Podgorica)-born playmaker nicknamed 'Il Genio' who won two UEFA Champions League titles.", "wiki": "Dejan Savićević"},
    ],
    "MKD": [
        {"name": "Mother Teresa", "role": "Nobel Peace Prize Humanitarian", "note": "Born Anjezë Gonxhe Bojaxhiu in Skopje in 1910, she dedicated her life to caring for the poorest communities in Kolkata.", "wiki": "Mother Teresa"},
        {"name": "Saint Clement of Ohrid", "role": "Medieval Scholar", "note": "Founded the Ohrid Literary School in 886 CE and helped create and spread the Cyrillic alphabet.", "wiki": "Clement of Ohrid"},
        {"name": "Goran Pandev", "role": "Soccer Captain", "note": "Scored the decisive goal sending North Macedonia to its first-ever UEFA European Championship (Euro 2020).", "wiki": "Goran Pandev"},
    ],
    "ALB": [
        {"name": "Skanderbeg (Gjergj Kastrioti)", "role": "National Hero", "note": "15th-century commander who united Albanian principalities for 25 years and inspired Europe's Renaissance writers.", "wiki": "Skanderbeg"},
        {"name": "Ismail Kadare", "role": "Novelist", "note": "Internationally acclaimed author from Gjirokastër who won the inaugural Man Booker International Prize (2005).", "wiki": "Ismail Kadare"},
        {"name": "Dua Lipa", "role": "Grammy-Winning Singer", "note": "British-Albanian pop superstar who holds Albanian citizenship and co-founded the Sunny Hill music festival in Pristina and Tirana.", "wiki": "Dua Lipa"},
    ],
    "LUX": [
        {"name": "Robert Schuman", "role": "European Union Founding Father", "note": "Born in Luxembourg City, he authored the 1950 Schuman Declaration that launched European peace and unity!", "wiki": "Robert Schuman"},
        {"name": "Gabriel Lippmann", "role": "Nobel Prize Physicist", "note": "Born in Bonnevoie, Luxembourg, he won the 1908 Nobel Prize in Physics for inventing interference color photography.", "wiki": "Gabriel Lippmann"},
        {"name": "Edward Steichen", "role": "Master Photographer", "note": "Luxembourg-born photographer who curated MoMA's iconic 'The Family of Man' photo exhibition, permanently housed in Clervaux Castle.", "wiki": "Edward Steichen"},
    ],
    "MLT": [
        {"name": "Dun Karm Psaila", "role": "National Poet", "note": "Celebrated Maltese poet who wrote the lyrics to Malta's national anthem 'L-Innu Malti.'", "wiki": "Dun Karm Psaila"},
        {"name": "Joseph Calleja", "role": "Opera Tenor", "note": "World-renowned Maltese lyric tenor who has headlined New York's Metropolitan Opera and London's Royal Opera House.", "wiki": "Joseph Calleja"},
        {"name": "Mabel Strickland", "role": "Journalist & Politician", "note": "Courageous newspaper editor who kept the Times of Malta printing every single day throughout WWII's heavy air raids!", "wiki": "Mabel Strickland"},
    ],
    "AND": [
        {"name": "Albert Salvadó", "role": "Historical Novelist", "note": "Andorra's most translated author, whose historical adventures have been published in over 20 languages.", "wiki": "Albert Salvadó"},
        {"name": "Joan Verdú", "role": "Alpine Ski Racer", "note": "Made Andorran sports history in 2023 by winning the tiny Pyrenees nation's first-ever FIS Alpine Ski World Cup podium!", "wiki": "Joan Verdú (alpine skier)"},
    ],
    "MCO": [
        {"name": "Charles Leclerc", "role": "Formula 1 Racing Driver", "note": "Monte Carlo-born Ferrari driver who fulfilled a lifelong dream by winning his home Monaco Grand Prix in 2024!", "wiki": "Charles Leclerc"},
        {"name": "Prince Albert I of Monaco", "role": "Oceanographer & Explorer", "note": "Pioneering deep-sea scientist who led 28 oceanographic expeditions and founded Monaco's famous Oceanographic Museum in 1910.", "wiki": "Albert I, Prince of Monaco"},
    ],
    "SMR": [
        {"name": "Saint Marinus", "role": "Legendary Founder", "note": "4th-century stonemason credited with founding San Marino atop Mount Titano in 301 CE as a refuge of liberty.", "wiki": "Saint Marinus"},
        {"name": "Alex De Angelis", "role": "Grand Prix Motorcycle Racer", "note": "Rimini/San Marino-raised world-class MotoGP & Moto2 racer who scored dozens of Grand Prix podiums representing San Marino!", "wiki": "Alex De Angelis"},
    ],
    "LIE": [
        {"name": "Tina Weirather", "role": "Olympic & World Cup Ski Champion", "note": "Vaduz-born alpine ski star (and daughter of Olympic champion Hanni Wenzel!) who won PyeongChang 2018 Super-G bronze and two World Cup Crystal Globes!", "wiki": "Tina Weirather"},
        {"name": "Josef Rheinberger", "role": "Composer & Organist", "note": "Vaduz-born Romantic composer and celebrated music teacher in Munich whose organ sonatas are performed worldwide.", "wiki": "Josef Rheinberger"},
    ],
    "VAT": [
        {"name": "Michelangelo", "role": "Renaissance Artist & Architect", "note": "Painted the Sistine Chapel ceiling and designed the soaring dome of St. Peter's Basilica in Vatican City.", "wiki": "Michelangelo"},
        {"name": "Pope Francis", "role": "Former Sovereign & Global Leader", "note": "First Pope from the Americas (2013–2025), widely known for advocating environmental care ('Laudato si'') and peace.", "wiki": "Pope Francis"},
    ],
    "GIB": [
        {"name": "John Galliano", "role": "Fashion Designer", "note": "Gibraltar-born avant-garde fashion designer who served as head designer at Givenchy and Christian Dior.", "wiki": "John Galliano"},
        {"name": "Albert Hammond", "role": "Singer-Songwriter", "note": "Raised in Gibraltar, wrote timeless international hits like 'It Never Rains in Southern California' and 'Nothing's Gonna Stop Us Now.'", "wiki": "Albert Hammond"},
    ],
    "FRO": [
        {"name": "Niels Ryberg Finsen", "role": "Nobel Prize Physician", "note": "Born in Tórshavn, he won the 1903 Nobel Prize in Medicine for pioneering light therapy (phototherapy) to cure skin diseases!", "wiki": "Niels Ryberg Finsen"},
        {"name": "Eivør Pálsdóttir", "role": "Singer & Composer", "note": "Faroese vocalist whose haunting Nordic folk-pop music has featured in hit historical series and video games worldwide.", "wiki": "Eivør Pálsdóttir"},
    ],
    "ALA": [
        {"name": "Sally Salminen", "role": "Novelist", "note": "Åland-born author of the international bestseller 'Katrina' (1936), nominated three times for the Nobel Prize in Literature.", "wiki": "Sally Salminen"},
        {"name": "Gustaf Erikson", "role": "Maritime Shipowner", "note": "Mariehamn shipping pioneer who operated the world's last great fleet of ocean-going commercial tall sailing ships!", "wiki": "Gustaf Erikson"},
    ],
    "IMN": [
        {"name": "Mark Cavendish", "role": "Tour de France Record Sprinter", "note": "Born in Douglas, Isle of Man, he holds the ALL-TIME record for the most Tour de France stage victories (35 wins)!", "wiki": "Mark Cavendish"},
        {"name": "Barry, Robin & Maurice Gibb (Bee Gees)", "role": "Pop Music Icons", "note": "All three legendary Bee Gees brothers were born on the Isle of Man before taking disco and pop music global!", "wiki": "Bee Gees"},
    ],
    "JEY": [
        {"name": "Henry Cavill", "role": "Actor", "note": "Born in Saint Helier, Jersey, best known worldwide for starring as Superman and Geralt of Rivia.", "wiki": "Henry Cavill"},
        {"name": "Lillie Langtry", "role": "Stage Actress ('The Jersey Lily')", "note": "19th-century Saint Saviour-born actress and theater producer who became an international cultural sensation.", "wiki": "Lillie Langtry"},
    ],
    "GGY": [
        {"name": "Victor Hugo", "role": "Author (Exiled Resident)", "note": "Lived 15 years at Hauteville House in St. Peter Port, where he completed 'Les Misérables' and dedicated 'Toilers of the Sea' to Guernsey!", "wiki": "Victor Hugo"},
        {"name": "Heather Watson", "role": "Wimbledon Champion", "note": "Guernsey-born tennis star who won the 2016 Wimbledon Mixed Doubles title and represented Britain at multiple Olympics.", "wiki": "Heather Watson"},
    ],
    "SJM": [
        {"name": "Willem Barentsz", "role": "Arctic Navigator", "note": "Dutch explorer who charted Svalbard (Spitsbergen) in 1596—the surrounding Barents Sea is named in his honor!", "wiki": "Willem Barentsz"},
        {"name": "Cary Fowler", "role": "Agricultural Conservationist", "note": "Co-conceived the Svalbard Global Seed Vault inside Spitsbergen's permafrost to protect humanity's food crops forever.", "wiki": "Cary Fowler"},
    ],

    # ==================== ASIA (26) ====================
    "GEO": [
        {"name": "Shota Rustaveli", "role": "Medieval Epic Poet", "note": "12th-century poet who wrote Georgia's national epic 'The Knight in the Panther's Skin' during Queen Tamar's Golden Age.", "wiki": "Shota Rustaveli"},
        {"name": "Nona Gaprindashvili", "role": "Chess Legend", "note": "Five-time Women's World Chess Champion who in 1978 became the VERY FIRST woman in history awarded the Grandmaster title!", "wiki": "Nona Gaprindashvili"},
        {"name": "Khvicha Kvaratskhelia", "role": "Soccer Star", "note": "Tbilisi-born winger who led Georgia to its historic first-ever UEFA European Championship knockout stage in 2024.", "wiki": "Khvicha Kvaratskhelia"},
    ],
    "ARM": [
        {"name": "Aram Khachaturian", "role": "Composer", "note": "World-famous Armenian composer behind the thrilling 'Sabre Dance' and lush ballet 'Spartacus.'", "wiki": "Aram Khachaturian"},
        {"name": "Mesrop Mashtots", "role": "Linguist & Scholar", "note": "Created the 38-letter Armenian alphabet in 405 CE, preserving Armenian literature and learning for 1,600 years.", "wiki": "Mesrop Mashtots"},
        {"name": "Raymond Damadian", "role": "Medical Inventor", "note": "Armenian-American physician who invented the first full-body MRI cancer scanner in 1977.", "wiki": "Raymond Damadian"},
    ],
    "AZE": [
        {"name": "Nizami Ganjavi", "role": "Classical Poet", "note": "12th-century master storyteller from Ganja whose 'Layla and Majnun' and 'Khamsa' inspired poets across Asia and Europe.", "wiki": "Nizami Ganjavi"},
        {"name": "Lotfi A. Zadeh", "role": "Computer Scientist", "note": "Baku-born mathematician who invented 'fuzzy logic,' powering smart autofocus cameras, subways, and AI control systems.", "wiki": "Lotfi A. Zadeh"},
        {"name": "Uzeyir Hajibeyov", "role": "Composer", "note": "Composed 'Leyli and Majnun' (1908), the first opera in the Muslim world, blending Azerbaijani mugham with symphony orchestra.", "wiki": "Uzeyir Hajibeyov"},
    ],
    "UZB": [
        {"name": "Muhammad ibn Musa al-Khwarizmi", "role": "Mathematician ('Father of Algebra')", "note": "Born in Khwarazm, his 820 CE book founded algebra—and the modern computer word 'algorithm' comes from his name!", "wiki": "Muhammad ibn Musa al-Khwarizmi"},
        {"name": "Ibn Sina (Avicenna)", "role": "Physician & Polymath", "note": "Born near Bukhara in 980 CE, he wrote 'The Canon of Medicine,' used as a standard medical textbook for 600 years!", "wiki": "Avicenna"},
        {"name": "Ulugh Beg", "role": "Astronomer-King", "note": "Built Samarkand's giant marble sextant observatory in the 1420s and calculated the length of Earth's year within 58 seconds!", "wiki": "Ulugh Beg"},
    ],
    "KGZ": [
        {"name": "Chinghiz Aitmatov", "role": "Novelist", "note": "Internationally acclaimed Kyrgyz writer whose poetic novels ('Jamilia,' 'The Day Lasts More Than a Hundred Years') were translated into 170+ languages.", "wiki": "Chinghiz Aitmatov"},
        {"name": "Kurmanjan Datka", "role": "Stateswoman ('Queen of the Alai')", "note": "19th-century Kyrgyz leader celebrated for her wise diplomacy protecting her mountain people's heritage.", "wiki": "Kurmanjan Datka"},
    ],
    "TJK": [
        {"name": "Rudaki", "role": "Classical Poet", "note": "Born in Panjakent in 858 CE, revered as the 'Father of Persian Poetry' during the Samanid Golden Age.", "wiki": "Rudaki"},
        {"name": "Dilshod Nazarov", "role": "Olympic Gold Medalist", "note": "Won Tajikistan's first-ever Olympic gold medal in the hammer throw at the 2016 Rio Games.", "wiki": "Dilshod Nazarov"},
    ],
    "TKM": [
        {"name": "Magtymguly Pyragy", "role": "National Poet", "note": "18th-century poet and philosopher whose verses united the Turkmen language and called for peace and unity.", "wiki": "Magtymguly Pyragy"},
        {"name": "Kurban Berdyev", "role": "UEFA Champions League Soccer Coach", "note": "Ashgabat-born soccer tactician who led underdog clubs to historic victories over FC Barcelona and Bayern Munich in the UEFA Champions League!", "wiki": "Kurban Berdyev"},
    ],
    "AFG": [
        {"name": "Rumi (Jalal ad-Din Muhammad Balkhi)", "role": "Poet & Philosopher", "note": "Born in Balkh in 1207, his uplifting poetry on love, kindness, and curiosity remains among the best-selling poetry worldwide!", "wiki": "Rumi"},
        {"name": "Khaled Hosseini", "role": "Novelist & UN Goodwill Ambassador", "note": "Kabul-born physician and bestselling author of 'The Kite Runner' and 'A Thousand Splendid Suns.'", "wiki": "Khaled Hosseini"},
        {"name": "Rashid Khan", "role": "Cricket Superstar", "note": "Nangarhar-born leg-spinner who captained Afghanistan to the 2024 T20 World Cup semifinals.", "wiki": "Rashid Khan"},
    ],
    "IRQ": [
        {"name": "Ibn al-Haytham (Alhazen)", "role": "Physicist & Father of Modern Optics", "note": "Born in Basra in 965 CE, he pioneered controlled laboratory experiments and explained how human vision and pinhole cameras work!", "wiki": "Ibn al-Haytham"},
        {"name": "Zaha Hadid", "role": "Pritzker Prize Architect", "note": "Baghdad-born architectural visionary who became the FIRST woman to win the Pritzker Architecture Prize, famous for sweeping futuristic buildings!", "wiki": "Zaha Hadid"},
        {"name": "Hammurabi", "role": "Ancient Babylonian King", "note": "Ruler of Babylon (c. 1754 BCE) who issued the Code of Hammurabi—one of humanity's earliest preserved written law codes.", "wiki": "Hammurabi"},
    ],
    "SYR": [
        {"name": "Nizar Qabbani", "role": "Poet", "note": "Damascus-born diplomat and one of the most beloved modern poets across the entire Arabic-speaking world.", "wiki": "Nizar Qabbani"},
        {"name": "Yusra Mardini", "role": "Olympic Swimmer & Humanitarian", "note": "Damascus-born swimmer who saved fellow refugees at sea, competed on the Refugee Olympic Team, and became the youngest UNHCR Goodwill Ambassador.", "wiki": "Yusra Mardini"},
        {"name": "Apollodorus of Damascus", "role": "Ancient Architect & Engineer", "note": "2nd-century Syrian master architect who designed Rome's grand Trajan's Forum and the mile-long bridge across the Danube!", "wiki": "Apollodorus of Damascus"},
    ],
    "LBN": [
        {"name": "Kahlil Gibran", "role": "Poet & Painter", "note": "Born in Bsharri, Lebanon, his poetic masterpiece 'The Prophet' (1923) has been translated into over 100 languages!", "wiki": "Kahlil Gibran"},
        {"name": "Fairuz", "role": "Legendary Singer", "note": "One of the most celebrated vocalists in Middle Eastern history, known as the 'Neighbor to the Moon.'", "wiki": "Fairuz"},
        {"name": "Hassan Kamel Al-Sabbah", "role": "Electrical Inventor", "note": "Nabatieh-born engineer who earned dozens of early U.S. patents on solar cells and television electronics in the 1920s–1930s.", "wiki": "Hassan Kamel Al-Sabbah"},
    ],
    "OMN": [
        {"name": "Ali Al-Habsi", "role": "FA Cup-Winning Goalkeeper", "note": "Al-Mudhaibi-born star goalkeeper who became the first Omani player in England's Premier League and won the 2013 FA Cup with Wigan Athletic!", "wiki": "Ali Al-Habsi"},
        {"name": "Ahmad ibn Majid", "role": "15th-Century Master Navigator", "note": "Known as the 'Lion of the Sea,' this renowned Arabian Gulf navigator wrote encyclopedias of Indian Ocean star navigation.", "wiki": "Ahmad ibn Majid"},
    ],
    "YEM": [
        {"name": "Tawakkol Karman", "role": "Nobel Peace Prize Laureate", "note": "Yemeni journalist and human-rights advocate who became the first Arab woman to win the Nobel Peace Prize (2011).", "wiki": "Tawakkol Karman"},
        {"name": "Balqees Fathi", "role": "Award-Winning Singer", "note": "Yemeni-Emirati vocalist celebrated across the Arab world for blending traditional Yemeni melodies with contemporary pop and orchestra!", "wiki": "Balqees (singer)"},
    ],
    "KWT": [
        {"name": "Fehaid Al-Deehani", "role": "Olympic Gold Medalist", "note": "Champion trap shooter who won Kuwait's first-ever Olympic medals across Sydney 2000, London 2012, and Rio 2016.", "wiki": "Fehaid Al-Deehani"},
        {"name": "Bader Al-Mutawa", "role": "International Soccer Legend", "note": "Kuwait City-born forward who earned nearly 200 international caps for Kuwait—one of the most capped men's soccer players in world history!", "wiki": "Bader Al-Mutawa"},
    ],
    "QAT": [
        {"name": "Mutaz Essa Barshim", "role": "Olympic High Jump Champion", "note": "Doha-born superstar who famously chose to SHARE the Tokyo 2020 Olympic gold medal with his Italian friend Gianmarco Tamberi—an iconic moment of sportsmanship!", "wiki": "Mutaz Barshim"},
        {"name": "Nasser Al-Attiyah", "role": "Dakar Rally Champion & Olympic Medalist", "note": "Five-time Dakar Rally desert racing champion who ALSO won an Olympic bronze medal in skeet shooting!", "wiki": "Nasser Al-Attiyah"},
    ],
    "BHR": [
        {"name": "Winfred Yavi", "role": "Olympic Gold Runner", "note": "Bahraini distance star who broke the Olympic record to win gold in the 3000m steeplechase at Paris 2024.", "wiki": "Winfred Yavi"},
        {"name": "Haya Rashed Al-Khalifa", "role": "Diplomat & Lawyer", "note": "One of Bahrain's first female lawyers who served as President of the United Nations General Assembly (2006–2007).", "wiki": "Haya Rashed Al-Khalifa"},
    ],
    "BGD": [
        {"name": "Fazlur Rahman Khan", "role": "Structural Engineer", "note": "Dhaka-born 'Einstein of Structural Engineering' who invented tubular skyscrapers like Chicago's Willis Tower!", "wiki": "Fazlur Rahman Khan"},
        {"name": "Muhammad Yunus", "role": "Nobel Peace Prize Economist", "note": "Founded Grameen Bank in Bangladesh, pioneering microcredit loans that helped millions of families start small businesses.", "wiki": "Muhammad Yunus"},
        {"name": "Begum Rokeya", "role": "Educator & Author", "note": "Trailblazing 1905 sci-fi writer ('Sultana's Dream') and founder of Bengal's first school for Muslim girls!", "wiki": "Begum Rokeya"},
    ],
    "LKA": [
        {"name": "Sirimavo Bandaranaike", "role": "World's First Female Prime Minister", "note": "Elected Prime Minister of Ceylon (Sri Lanka) in 1960—making global history as the first woman to lead a modern nation!", "wiki": "Sirimavo Bandaranaike"},
        {"name": "Muttiah Muralitharan", "role": "Cricket Legend", "note": "Kandy-born spin bowler who holds the all-time Test cricket record with an astonishing 800 career wickets!", "wiki": "Muttiah Muralitharan"},
        {"name": "Michael Ondaatje", "role": "Booker Prize Author", "note": "Colombo-born novelist who won the Golden Man Booker Prize for 'The English Patient.'", "wiki": "Michael Ondaatje"},
    ],
    "KHM": [
        {"name": "King Jayavarman VII", "role": "Khmer Empire Builder", "note": "12th-century king who built Angkor Thom, the Bayon temple, and over 100 public hospitals and highways across Cambodia!", "wiki": "Jayavarman VII"},
        {"name": "Sinn Sisamouth", "role": "Singer-Songwriter", "note": "Known as the 'King of Khmer Music,' blending traditional Cambodian melodies with 1960s rock and soul.", "wiki": "Sinn Sisamouth"},
    ],
    "LAO": [
        {"name": "King Fa Ngum", "role": "Founder of Lan Xang", "note": "United Lao principalities along the Mekong River in 1353 to found the historic 'Kingdom of a Million Elephants.'", "wiki": "Fa Ngum"},
        {"name": "King Setthathirath", "role": "16th-Century Monarch & Builder", "note": "Built Vientiane's golden Pha That Luang stupa—today Cambodia/Laos's most famous national emblem—and Haw Phra Kaew.", "wiki": "Setthathirath"},
    ],
    "MMR": [
        {"name": "U Thant", "role": "United Nations Secretary-General", "note": "Burmese educator and diplomat who served as UN Secretary-General (1961–1971) and helped peacefully defuse the Cuban Missile Crisis!", "wiki": "U Thant"},
        {"name": "Aung San Suu Kyi", "role": "Nobel Peace Prize Laureate", "note": "Awarded the 1991 Nobel Peace Prize for her nonviolent struggle for democracy in Myanmar.", "wiki": "Aung San Suu Kyi"},
    ],
    "BRN": [
        {"name": "Sultan Hassanal Bolkiah", "role": "Sultan & Modern Statesman", "note": "Guided Brunei to full independence in 1984 and oversees free universal healthcare, education, and rainforest conservation across the sultanate.", "wiki": "Hassanal Bolkiah"},
        {"name": "Wu Chun", "role": "Actor & Entrepreneur", "note": "Bandar Seri Begawan-born film star and youth fitness ambassador known across Asia.", "wiki": "Wu Chun"},
    ],
    "TLS": [
        {"name": "José Ramos-Horta", "role": "Nobel Peace Prize Laureate & President", "note": "Co-won the 1996 Nobel Peace Prize for peacefully championing Timor-Leste's independence and now serves as President.", "wiki": "José Ramos-Horta"},
        {"name": "Xanana Gusmão", "role": "Independence Leader & Prime Minister", "note": "Poet, painter, and founding statesman who became independent Timor-Leste's first president in 2002.", "wiki": "Xanana Gusmão"},
    ],
    "MDV": [
        {"name": "Mohamed Nasheed", "role": "Climate Advocate & Former President", "note": "Made global headlines in 2009 by holding the world's first underwater cabinet meeting in scuba gear to highlight sea-level rise!", "wiki": "Mohamed Nasheed"},
        {"name": "Ali Ashfaq", "role": "Soccer Legend ('Man of Steel')", "note": "Malé-born striker celebrated as one of South Asia's greatest-ever soccer players, leading the Maldives to its historic 2008 SAFF Championship title!", "wiki": "Ali Ashfaq"},
    ],
    "HKG": [
        {"name": "Bruce Lee", "role": "Martial Artist & Film Icon", "note": "Raised in Hong Kong, he revolutionized martial arts cinema and founded Jeet Kune Do.", "wiki": "Bruce Lee"},
        {"name": "Jackie Chan", "role": "Actor & Stunt Choreographer", "note": "Hong Kong-born action-comedy legend famous for performing his own acrobatic stunts across 150+ movies.", "wiki": "Jackie Chan"},
        {"name": "Charles K. Kao", "role": "Nobel Prize Physicist ('Father of Fiber Optics')", "note": "Former Vice-Chancellor of CUHK who won the 2009 Nobel Prize for glass fiber-optic cables that power the modern internet!", "wiki": "Charles K. Kao"},
    ],
    "MAC": [
        {"name": "Xian Xinghai", "role": "Composer", "note": "Macau-born composer celebrated for the powerful 'Yellow River Cantata' and bridging Chinese and Western symphonic music.", "wiki": "Xian Xinghai"},
        {"name": "Matteo Ricci", "role": "Renaissance Scholar (Macau Pioneer)", "note": "Studied Chinese in Macau in 1582 before co-translating Euclid's Geometry into Chinese and drawing a joint world map!", "wiki": "Matteo Ricci"},
    ],

    # ==================== OCEANIA (23) ====================
    "WSM": [
        {"name": "Albert Wendt", "role": "Novelist & Poet", "note": "Apia-born pioneer of modern Pacific literature whose novels celebrate Samoan identity and storytelling.", "wiki": "Albert Wendt"},
        {"name": "Dwayne 'The Rock' Johnson", "role": "Actor & Athlete (Samoan Heritage)", "note": "Proudly honors his Samoan royal heritage (bestowed the chiefly title Seiuli in Samoa) and voiced Maui in 'Moana.'", "wiki": "Dwayne Johnson"},
    ],
    "TON": [
        {"name": "King George Tupou I", "role": "Founder of Modern Tonga", "note": "Unified Tonga in 1845, abolished serfdom, and enacted the 1875 Constitution keeping Tonga independent.", "wiki": "George Tupou I"},
        {"name": "Pita Taufatofua", "role": "Three-Time Olympian", "note": "Tongan taekwondo athlete AND cross-country skier who became a beloved Olympic flag-bearer at both Summer and Winter Games!", "wiki": "Pita Taufatofua"},
    ],
    "VUT": [
        {"name": "Walter Lini", "role": "Founding Prime Minister", "note": "Led Vanuatu peacefully to independence in 1980 and championed a nuclear-free South Pacific.", "wiki": "Walter Lini"},
        {"name": "Grace Mera Molisa", "role": "Poet & Women's Rights Pioneer", "note": "Influential poet and stateswoman who helped draft Vanuatu's independence constitution.", "wiki": "Grace Mera Molisa"},
    ],
    "SLB": [
        {"name": "Sir Jacob Vouza", "role": "WWII Hero & Statesman", "note": "Courageous Solomon Islander scout who warned Allied troops at Guadalcanal and later helped guide the islands toward self-rule.", "wiki": "Jacob Vouza"},
        {"name": "Peter Kenilorea", "role": "First Prime Minister", "note": "Led Solomon Islands into peaceful independence from Britain in 1978.", "wiki": "Peter Kenilorea"},
    ],
    "KIR": [
        {"name": "Anote Tong", "role": "Climate Advocate & Former President", "note": "Created the giant Phoenix Islands Protected Area (UNESCO marine sanctuary) and spoke globally for low-lying atoll nations.", "wiki": "Anote Tong"},
        {"name": "Sir Ieremia Tabai", "role": "First President of Kiribati", "note": "Became independent Kiribati's very first President at just 29 years old in 1979 and later led the Pacific Islands Forum!", "wiki": "Ieremia Tabai"},
    ],
    "PLW": [
        {"name": "Tommy Remengesau Jr.", "role": "Ocean Conservation Leader & Former President", "note": "Led Palau in creating the world's first shark sanctuary and protecting 80% of Palau's ocean waters.", "wiki": "Tommy Remengesau Jr."},
        {"name": "Haruo Remeliik", "role": "First President of Palau", "note": "Guided Palau's transition to constitutional self-government in 1981.", "wiki": "Haruo Remeliik"},
    ],
    "FSM": [
        {"name": "Wesley Simina", "role": "President & Pacific Leader", "note": "Chuuk-born attorney and statesman representing the four island states of Micronesia in Pacific climate and ocean diplomacy.", "wiki": "Wesley Simina"},
        {"name": "Tosiwo Nakayama", "role": "First President of Micronesia", "note": "Unified Yap, Chuuk, Pohnpei, and Kosrae into the Federated States of Micronesia.", "wiki": "Tosiwo Nakayama"},
    ],
    "MHL": [
        {"name": "Kathy Jetñil-Kijiner", "role": "Poet & Climate Activist", "note": "Marshallese poet whose moving speech at the 2014 UN Climate Summit ('Dear Matafele Peinem') earned a standing ovation from world leaders!", "wiki": "Kathy Jetñil-Kijiner"},
        {"name": "Amata Kabua", "role": "First President & Composer", "note": "Guided the Marshall Islands to independence in 1986 and wrote both the words and music of the national anthem!", "wiki": "Amata Kabua"},
    ],
    "NRU": [
        {"name": "Hammer DeRoburt", "role": "Founding President", "note": "Led Nauru peacefully to independence in 1968 and served as the island republic's first president.", "wiki": "Hammer DeRoburt"},
        {"name": "Marcus Stephen", "role": "Commonwealth Weightlifting Champion & Former President", "note": "Won seven Commonwealth Games gold medals before later serving as President of Nauru!", "wiki": "Marcus Stephen"},
    ],
    "TUV": [
        {"name": "Enele Sopoaga", "role": "Former Prime Minister & Climate Advocate", "note": "Nukufetau-born diplomat and former Prime Minister who championed Pacific coral-atoll nations during the landmark Paris Climate Agreement!", "wiki": "Enele Sopoaga"},
        {"name": "Simon Kofe", "role": "Climate Diplomat", "note": "Made headlines worldwide in 2021 by delivering Tuvalu's UN climate speech while standing knee-deep in the Pacific Ocean!", "wiki": "Simon Kofe"},
    ],
    "COK": [
        {"name": "Albert Henry", "role": "First Premier of the Cook Islands", "note": "Led the Cook Islands to self-government in free association with New Zealand in 1965.", "wiki": "Albert Henry (politician)"},
        {"name": "Henry Puna", "role": "Former Prime Minister & Pacific Leader", "note": "Aitutaki-born statesman who championed the giant Marae Moana marine park and served as Secretary-General of the Pacific Islands Forum!", "wiki": "Henry Puna"},
    ],
    "NIU": [
        {"name": "Dalton Tagelagi", "role": "Premier & Commonwealth Athlete", "note": "Alofi-born Premier of Niue who also represented his tiny coral island at multiple Commonwealth Games in lawn bowls!", "wiki": "Dalton Tagelagi"},
        {"name": "John Pule", "role": "Painter & Poet", "note": "Niue-born artist whose intricate barkcloth-inspired canvases hang in major museums across Oceania and Europe.", "wiki": "John Pule"},
    ],
    "PYF": [
        {"name": "Vahine Fierro", "role": "World Pro Surfing Champion", "note": "Huahine-born Tahitian surfer who won the 2024 Tahiti Pro at the legendary Teahupoʻo reef break and surfed on home waves at Paris 2024!", "wiki": "Vahine Fierro"},
        {"name": "Marama Vahirua", "role": "Soccer Star", "note": "Papeete-born French Ligue 1 champion beloved for celebrating every goal by mimicking a traditional Tahitian outrigger canoe paddle!", "wiki": "Marama Vahirua"},
    ],
    "NCL": [
        {"name": "Christian Karembeu", "role": "FIFA World Cup Champion", "note": "Born on Lifou Island, New Caledonia, he helped France win the 1998 FIFA World Cup and Euro 2000.", "wiki": "Christian Karembeu"},
        {"name": "Lara Grangeon", "role": "Three-Time Olympic Swimmer", "note": "Nouméa-born champion swimmer who won a staggering 29 gold medals at the Pacific Games and represented France at three Olympic Games!", "wiki": "Lara Grangeon"},
    ],
    "GUM": [
        {"name": "Chief Kepuha", "role": "17th-Century CHamoru Leader", "note": "Historic Hagåtña chief remembered for welcoming cultural exchange and leadership during Guam's early history.", "wiki": "Chief Kepuha"},
        {"name": "Pia Mia", "role": "Singer-Songwriter", "note": "Guam-born pop artist who proudly showcases CHamoru island heritage on international stages.", "wiki": "Pia Mia"},
    ],
    "ASM": [
        {"name": "Troy Polamalu", "role": "NFL Hall of Famer (American Samoan Heritage)", "note": "Celebrated Samoan-American football icon who returned to American Samoa to run youth football and education camps.", "wiki": "Troy Polamalu"},
        {"name": "Penei Sewell", "role": "NFL All-Pro", "note": "Born in Malaeimi, American Samoa, he won the Outland Trophy and became one of the NFL's premier offensive tackles.", "wiki": "Penei Sewell"},
    ],
    "MNP": [
        {"name": "Arnold Palacios", "role": "Governor & Conservation Leader", "note": "Saipan-born statesman and marine-conservation advocate serving as Governor of the Northern Mariana Islands.", "wiki": "Arnold Palacios"},
        {"name": "Gregorio Kilili Camacho Sablan", "role": "First Congressional Delegate", "note": "Became the Northern Mariana Islands' very first elected delegate to the U.S. House of Representatives (2009–2025).", "wiki": "Gregorio Sablan"},
    ],
    "PCN": [
        {"name": "Fletcher Christian", "role": "HMS Bounty Settler", "note": "Led the 1790 landing of British sailors and Tahitian settlers on uninhabited Pitcairn Island.", "wiki": "Fletcher Christian"},
        {"name": "John Adams (Alexander Smith)", "role": "Early Pitcairn Leader", "note": "Built Pitcairn's first school and community laws for the island's first generation of children.", "wiki": "John Adams (mutineer)"},
    ],
    "NFK": [
        {"name": "Colleen McCullough", "role": "Bestselling Novelist", "note": "Author of 'The Thorn Birds' who made Norfolk Island her home for 36 years and wrote about its history.", "wiki": "Colleen McCullough"},
        {"name": "Captain James Cook", "role": "Explorer", "note": "Charted Norfolk Island in 1774 and marveled at its soaring native Norfolk Island pine trees.", "wiki": "James Cook"},
    ],
    "CXR": [
        {"name": "William Dampier", "role": "Navigator & Naturalist", "note": "17th-century explorer and wildlife writer who made the first recorded landing on Christmas Island in 1688 and documented its famous red crabs and seabirds!", "wiki": "William Dampier"},
        {"name": "Sir John Murray", "role": "Oceanographer", "note": "Pioneering HMS Challenger marine scientist whose 1880s studies put Christmas Island's ecology on the scientific map.", "wiki": "John Murray (oceanographer)"},
    ],
    "CCK": [
        {"name": "Charles Darwin", "role": "Naturalist (Famous Visitor)", "note": "Visited the Cocos (Keeling) Islands aboard HMS Beagle in 1836—their coral rings inspired his groundbreaking theory of how coral atolls form!", "wiki": "Charles Darwin"},
        {"name": "John Clunies-Ross", "role": "Early Island Settler", "note": "Scottish mariner who helped establish the islands' 19th-century community alongside Cocos Malay families.", "wiki": "John Clunies-Ross"},
    ],
    "TKL": [
        {"name": "Aliki Faipule Foua Toloa", "role": "Clean Energy Champion & Former Leader", "note": "Spearheaded the ambitious solar project that made Tokelau the world's FIRST 100% solar-powered territory in 2012!", "wiki": "Foua Toloa"},
        {"name": "Kelihiano Kalolo", "role": "Tokelauan Leader & Educator", "note": "Served multiple terms as Ulu-o-Tokelau representing the three coral atolls in international climate forums.", "wiki": "Kelihiano Kalolo"},
    ],
    "WLF": [
        {"name": "Samuel Wallis", "role": "18th-Century Navigator", "note": "British explorer whose 1767 voyage gave Wallis Island (Uvea) its European name alongside its traditional Polynesian monarchy.", "wiki": "Samuel Wallis"},
        {"name": "Sipili Falatea", "role": "International Rugby Union Star", "note": "Born on Wallis Island (Leava/Mata-Utu heritage), he rose from island fields to represent France at the 2023 Rugby World Cup!", "wiki": "Sipili Falatea"},
    ],

    # ==================== POLAR / SUB-ANTARCTIC TERRITORIES (4) ====================
    "ATF": [
        {"name": "Yves-Joseph de Kerguelen de Trémarec", "role": "18th-Century Navigator", "note": "French explorer who discovered the Kerguelen Archipelago in 1772 while searching for the southern continent.", "wiki": "Yves-Joseph de Kerguelen de Trémarec"},
        {"name": "Jules Dumont d'Urville", "role": "Antarctic Explorer", "note": "Charted Adélie Land in 1840 and named both the coast and the famous Adélie penguin after his wife, Adèle!", "wiki": "Jules Dumont d'Urville"},
    ],
    "BVT": [
        {"name": "Jean-Baptiste Charles Bouvet de Lozier", "role": "18th-Century Explorer", "note": "Sighted glacier-covered Bouvet Island through South Atlantic fog on January 1, 1739—the most remote island on Earth!", "wiki": "Jean-Baptiste Charles Bouvet de Lozier"},
        {"name": "Lars Christensen", "role": "Polar Expedition Leader", "note": "Organized the 1927 Norvegia scientific expedition that charted Bouvet Island and established Norway's claim.", "wiki": "Lars Christensen"},
    ],
    "HMD": [
        {"name": "Sir Douglas Mawson", "role": "Antarctic Geologist & Explorer", "note": "Pioneering Australian polar scientist after whom Mawson Peak—Heard Island's active 2,745 m volcano—is named!", "wiki": "Douglas Mawson"},
        {"name": "Sir George Nares", "role": "HMS Challenger Explorer", "note": "Commanded the historic HMS Challenger oceanographic expedition that conducted the first scientific survey and landing on Heard Island in 1874!", "wiki": "George Nares"},
    ],
    "SGS": [
        {"name": "Sir Ernest Shackleton", "role": "Antarctic Explorer", "note": "After his ship Endurance sank in 1915, he sailed a tiny lifeboat 1,300 km to South Georgia and crossed its glaciers to rescue his entire crew!", "wiki": "Ernest Shackleton"},
        {"name": "Frank Worsley", "role": "Master Polar Navigator", "note": "Using only a sextant in mountainous Southern Ocean waves, he guided Shackleton's lifeboat James Caird safely to South Georgia!", "wiki": "Frank Worsley"},
    ],
}
