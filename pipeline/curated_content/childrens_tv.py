"""Curated catalog of popular children's television programs by country of origin,
paired with verified real Wikimedia Commons photographs (statues, live sets,
puppets, museum displays, character appearances — never logos or title cards).

Only countries with notable, verifiable children's TV programs are included;
countries without an entry omit the Children's TV card cleanly.
"""

from __future__ import annotations

# Format:
#   ISO3 -> list of {
#       "name": str,
#       "years": str,
#       "note": str,
#       "commonsFile": optional "File:..." (resolved via fetch_wikipedia_file_thumbs),
#       "wikiTitle": optional Wikipedia article title (fallback if no commonsFile, and link target),
#   }
CHILDRENS_TV: dict[str, list[dict]] = {
    "AUS": [
        {
            "name": "Bluey",
            "years": "2018–Present",
            "note": "Created in Brisbane by Joe Brumm, this Emmy-winning animated hit follows a playful Blue Heeler puppy and her family — loved by kids and parents in over 60 countries!",
            "commonsFile": "File:Cosplay Bluey Heeler (Kidexpo 2024, Paris Montreuil Expo) - (Montreuil, FR93) - 27-10-2024 11.jpg",
            "wikiTitle": "Bluey (TV series)",
        },
        {
            "name": "The Wiggles",
            "years": "1991–Present",
            "note": "Formed in Sydney by early-childhood educators, Australia's iconic colorful musical group has entertained generations of kids with upbeat songs and dances.",
            "wikiTitle": "The Wiggles",
        },
    ],
    "USA": [
        {
            "name": "Sesame Street",
            "years": "1969–Present",
            "note": "Pioneered educational children's TV with Jim Henson's Muppets (Big Bird, Elmo, Cookie Monster), blending reading, math, kindness, and neighborhood life — adapted in 150+ countries.",
            "wikiTitle": "Big Bird",
            "linkTitle": "Sesame Street",
        },
        {
            "name": "Mister Rogers' Neighborhood",
            "years": "1968–2001",
            "note": "Hosted by gentle Pittsburgh educator Fred Rogers with his red trolley and Neighborhood of Make-Believe, teaching generations of kids about empathy and curiosity.",
            "commonsFile": 'File:Fred Rogers in "Divorce" Press Photo.jpg',
            "wikiTitle": "Mister Rogers' Neighborhood",
        },
    ],
    "GBR": [
        {
            "name": "Thomas & Friends",
            "years": "1984–Present",
            "note": "Based on Rev. W. Awdry's Railway Series books, the cheerful blue steam engine from the Island of Sodor became one of Britain's most beloved global children's series.",
            "commonsFile": "File:Thomas the Tank Engine at Wansford station on the Nene Valley Railway - geograph.org.uk - 7277137.jpg",
            "wikiTitle": "Thomas & Friends",
        },
        {
            "name": "Shaun the Sheep",
            "years": "2007–Present",
            "note": "Created by Bristol's Aardman Animations in stop-motion claymation, this clever sheep's dialogue-free slapstick comedy is enjoyed by kids in 170+ countries without needing translation!",
            "commonsFile": "File:Shaun the Sheep, Jellyfish Head.jpg",
            "wikiTitle": "Shaun the Sheep",
        },
    ],
    "JPN": [
        {
            "name": "Pokémon",
            "years": "1997–Present",
            "note": "Following Ash Ketchum, Pikachu, and trainers across fantastical regions, Pokémon became one of the most popular animated children's adventures in television history.",
            "commonsFile": "File:Pokémon Center Shibuya (52506444865).jpg",
            "wikiTitle": "Pokémon (TV series)",
        },
        {
            "name": "Doraemon",
            "years": "1973–Present",
            "note": "A friendly blue robotic cat from the 22nd century who pulls futuristic gadgets from his 4D pocket to help his friend Nobita — an official cultural ambassador of Japan.",
            "commonsFile": "File:(20130310)バンダイ本社前。 - panoramio (1).jpg",
            "wikiTitle": "Doraemon",
        },
    ],
    "FIN": [
        {
            "name": "Moomins (Muumilaakson tarinoita)",
            "years": "1990–Present",
            "note": "Adapted from Tove Jansson's beloved Finnish stories, these gentle, hippo-like forest trolls live philosophical adventures in Moominvalley — even inspiring Finland's Moominworld theme park!",
            "wikiTitle": "Moomin World",
            "linkTitle": "Moomins",
        },
    ],
    "SWE": [
        {
            "name": "Pippi Longstocking (Pippi Långstrump)",
            "years": "1969",
            "note": "Based on Astrid Lindgren's books, the world's strongest nine-year-old girl — living independently in Villa Villekulla with her monkey and horse — became a Swedish TV classic worldwide.",
            "wikiTitle": "Pippi Longstocking",
        },
    ],
    "DEU": [
        {
            "name": "Die Sendung mit der Maus",
            "years": "1971–Present",
            "note": "Germany's legendary Sunday morning educational show starring a curious orange mouse that explains how everyday things work — from how stripes get into toothpaste to spaceflight!",
            "wikiTitle": "Die Sendung mit der Maus",
        },
    ],
    "POL": [
        {
            "name": "Bolek and Lolek (Bolek i Lolek)",
            "years": "1963–1986",
            "note": "Created in Bielsko-Biała, these two imaginative brothers went on globe-trotting, mostly wordless animated adventures watched by kids across over 80 countries.",
            "wikiTitle": "Bolek and Lolek",
        },
        {
            "name": "Reksio",
            "years": "1967–1990",
            "note": "A clever, kind-hearted spotted terrier created by Lechosław Marszałek who helps his barnyard friends solve problems — honored with his own bronze statue in Bielsko-Biała!",
            "wikiTitle": "Reksio",
        },
    ],
    "CZE": [
        {
            "name": "The Little Mole (Krtek)",
            "years": "1957–2002",
            "note": "Created by animator Zdeněk Miler in Prague, the gentle wordless Little Mole charmed kids worldwide — and even flew to outer space aboard NASA Space Shuttle Endeavour!",
            "commonsFile": "File:20190202 KarlovyVary 2727 (46524768655).jpg",
            "wikiTitle": "Krtek",
        },
    ],
    "BEL": [
        {
            "name": "The Smurfs (Les Schtroumpfs)",
            "years": "1981–Present",
            "note": "Created by Belgian cartoonist Peyo in Brussels, the tiny blue mushroom-village dwellers starred in a huge Saturday-morning cartoon series seen all around the globe.",
            "commonsFile": "File:Statue Schtroumpf Moof, Bruxelles.jpg",
            "wikiTitle": "The Smurfs (1981 TV series)",
        },
    ],
    "NLD": [
        {
            "name": "Miffy and Friends (Nijntje)",
            "years": "1992–Present",
            "note": "Born from Utrecht artist Dick Bruna's crisp, minimalist picture books, the little white bunny Miffy stars in gentle stop-motion and animated preschool series worldwide.",
            "commonsFile": "File:1008F「ミッフィー号」.jpg",
            "wikiTitle": "Miffy",
        },
    ],
    "DNK": [
        {
            "name": "LEGO Ninjago",
            "years": "2011–Present",
            "note": "Created by Denmark's LEGO Group (founded in Billund), this hit action-comedy series follows young elemental ninja heroes defending the world of Ninjago.",
            "commonsFile": "File:Ninjago The Ride 01.jpg",
            "wikiTitle": "Ninjago (TV series)",
        },
    ],
    "CAN": [
        {
            "name": "PAW Patrol",
            "years": "2013–Present",
            "note": "Created in Toronto by Keith Chapman and Spin Master, this animated rescue-pup series ('No job is too big, no pup is too small!') is watched by kids in over 180 territories.",
            "commonsFile": "File:Patrulla Canina - Parque de Atracciones de Madrid.jpg",
            "wikiTitle": "PAW Patrol",
        },
    ],
    "KOR": [
        {
            "name": "Pororo the Little Penguin",
            "years": "2003–Present",
            "note": "Affectionately nicknamed 'President Pororo' by South Korean kids, this goggle-wearing animated penguin and his snowy-island friends became a global preschool sensation.",
            "commonsFile": "File:K Travel Bus 09 (25414256793).jpg",
            "wikiTitle": "Pororo the Little Penguin",
        },
    ],
    "CHL": [
        {
            "name": "31 Minutos",
            "years": "2003–Present",
            "note": "Chile's wildly creative puppet news show starring anchor Tulio Triviño and reporter Juan Carlos Bodoque, blending catchy songs, silly comedy, and environmental lessons across Latin America!",
            "commonsFile": "File:Radio Guaripolo.jpg",
            "wikiTitle": "31 Minutos",
        },
    ],
    "ARG": [
        {
            "name": "Mafalda",
            "years": "1972–1993",
            "note": "Created by Argentine cartoonist Quino, the witty, peace-loving six-year-old girl who hates soup and asks big questions about the world became an animated TV and cultural icon.",
            "wikiTitle": "Mafalda",
        },
    ],
    "MEX": [
        {
            "name": "El Chavo del 8",
            "years": "1973–1980 (Animated 2006–2014)",
            "note": "Created by Roberto Gómez Bolaños ('Chespirito'), this warmhearted slapstick comedy about neighborhood kids in a Mexico City courtyard became one of the most-watched shows in Latin American history.",
            "commonsFile": "File:Grafite de Chaves em São Sebastião 02.jpg",
            "wikiTitle": "El Chavo del Ocho",
        },
    ],
    "NOR": [
        {
            "name": "Flåklypa (Pinchcliffe Grand Prix)",
            "years": "1975–Present",
            "note": "Created by Kjell Aukrust and Ivo Caprino, this beloved Norwegian stop-motion universe of inventor Reodor Felgen and his giant racecar Il Tempo Gigante airs every Christmas across Norway.",
            "commonsFile": "File:Il Tempo Gigante 2 in 2025.jpg",
            "wikiTitle": "The Pinchcliffe Grand Prix",
        },
    ],
    "CHE": [
        {
            "name": "Heidi",
            "years": "1974–Present",
            "note": "Inspired by Swiss author Johanna Spyri's story of a cheerful orphan girl living in the Swiss Alps near Maienfeld, Heidi's animated TV series captured children's hearts worldwide.",
            "commonsFile": "File:View of Heididorf.jpg",
            "wikiTitle": "Heidi",
        },
    ],
    "FRA": [
        {
            "name": "The Little Prince (Le Petit Prince)",
            "years": "2010–2013",
            "note": "Adapted from Antoine de Saint-Exupéry's French masterpiece, this CGI television adventure follows the Little Prince and his Fox visiting imaginative planets across the galaxy.",
            "commonsFile": "File:Der kleine Prinz auf seinem Asteroiden am Lacul Valea Morilor.jpg",
            "wikiTitle": "The Little Prince (2010 TV series)",
        },
    ],
    "HRV": [
        {
            "name": "Professor Balthazar",
            "years": "1967–1978",
            "note": "Created at Zagreb Film, this kindly inventor paces back and forth until a bright idea strikes, then uses his magical machine to peacefully solve his neighbors' problems!",
            "commonsFile": "File:Kip profesora Baltazara.jpg",
            "wikiTitle": "Professor Balthazar",
        },
    ],
    "ITA": [
        {
            "name": "Topo Gigio",
            "years": "1959–Present",
            "note": "Created by puppet artist Maria Perego in Milan, this gentle Italian foam-rubber mouse starred on Italian children's TV and charmed international audiences for over 60 years.",
            "commonsFile": "File:Topo Gigio in Brazil.JPG",
            "wikiTitle": "Topo Gigio",
        },
    ],
    "EST": [
        {
            "name": "Lotte from Gadgetville (Leiutajateküla Lotte)",
            "years": "2000–Present",
            "note": "Estonia's joyful animated series and films about an energetic inventor puppy who lives in a seaside village where everyone competes to build helpful gadgets — even inspiring Lottemaa theme park!",
            "wikiTitle": "Lotte (Estonian literature)",
        },
    ],
    "ISL": [
        {
            "name": "LazyTown (Latibær)",
            "years": "2004–2014",
            "note": "Created by Icelandic gymnastics champion Magnús Scheving, this energetic mix of live action, puppets, and CGI encouraged kids in 180+ countries to eat healthy 'sports candy' and stay active!",
            "commonsFile": "File:Sportacus 1.jpg",
            "wikiTitle": "LazyTown",
        },
    ],
    "MYS": [
        {
            "name": "Upin & Ipin",
            "years": "2007–Present",
            "note": "Created in Malaysia by Les' Copaque Production, these cheerful five-year-old twin brothers living in a traditional kampung village are beloved across Southeast Asia.",
            "commonsFile": "File:Upin ipin.jpg",
            "wikiTitle": "Upin & Ipin",
        },
    ],
    "ZAF": [
        {
            "name": "Takalani Sesame",
            "years": "2000–Present",
            "note": "South Africa's own multilingual co-production of Sesame Street, featuring local Muppets like Kami and Moshe teaching literacy, math, and inclusion in all 11 official languages!",
            "commonsFile": "File:Dan Rather and Kami (the HIV positive muppet) (8227401334).jpg",
            "wikiTitle": "Takalani Sesame",
        },
    ],
}
