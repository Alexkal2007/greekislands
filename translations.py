# -*- coding: utf-8 -*-
"""
English translations for the Greek Islands Guide site.
Keeps all EN text in one place so generate.py stays readable.
"""
import re

REGION_EN = {
    "Κυκλάδες": "Cyclades",
    "Κρήτη": "Crete",
    "Δωδεκάνησα": "Dodecanese",
    "Ιόνιο": "Ionian",
    "Σποράδες": "Sporades",
    "Βόρειο Αιγαίο": "North Aegean",
    "Αργοσαρωνικός": "Argo-Saronic",
    "Μεγάλες Πόλεις": "Major Cities",
}

PORT_EN = {
    "Πειραιάς": "Piraeus",
    "Σαντορίνη": "Santorini",
    "Ηράκλειο (Κρήτη)": "Heraklion (Crete)",
    "Ηράκλειο": "Heraklion",
    "Μύκονος": "Mykonos",
    "Πάρος": "Paros",
    "Νάξος": "Naxos",
    "Ρόδος": "Rhodes",
    "Κως": "Kos",
    "Ηγουμενίτσα": "Igoumenitsa",
    "Κέρκυρα": "Corfu",
    "Κυλλήνη": "Kyllini",
    "Ζάκυνθος": "Zakynthos",
    "Πόρος Κεφαλονιάς": "Poros (Kefalonia)",
    "Βόλος": "Volos",
    "Μαντούδι": "Mantoudi",
    "Σκιάθος": "Skiathos",
    "Σκόπελος": "Skopelos",
    "Κεραμωτή": "Keramoti",
    "Θάσος": "Thassos",
    "Σάμος": "Samos",
    "Μυτιλήνη": "Mytilene",
    "Χίος": "Chios",
    "Μήλος": "Milos",
    "Ίος": "Ios",
    "Σύρος": "Syros",
    "Ραφήνα": "Rafina",
    "Άνδρος": "Andros",
    "Τήνος": "Tinos",
    "Αίγινα": "Aegina",
    "Ύδρα": "Hydra",
    "Πόρος": "Poros",
    "Λευκάδα": "Lefkada",
}

SHIP_EN = {"Συμβατικό": "Conventional", "Ταχύπλοο": "High-speed", "Μεικτό": "Mixed"}

# Modern Greek toponyms decline irregularly (e.g. "η Νάξος" -> accusative "τη Νάξο",
# not "τη Νάξος"), and a few take masculine gender by exception (e.g. "ο Πόρος").
# This can't be derived reliably from a suffix rule, so it's stored explicitly:
#   bare = accusative without article (used after "για"/"προς", e.g. "Οδηγός για Νάξο")
#   full = fused preposition+article+accusative (used in "Γιατί να πας ...", e.g. "στη Νάξο")
GR_ACCUSATIVE = {
    "santorini": dict(bare="Σαντορίνη", full="στη Σαντορίνη"),
    "mykonos":   dict(bare="Μύκονο",    full="στη Μύκονο"),
    "paros":     dict(bare="Πάρο",      full="στην Πάρο"),
    "naxos":     dict(bare="Νάξο",      full="στη Νάξο"),
    "crete":     dict(bare="Κρήτη",     full="στην Κρήτη"),
    "rhodes":    dict(bare="Ρόδο",      full="στη Ρόδο"),
    "kos":       dict(bare="Κω",        full="στην Κω"),
    "corfu":     dict(bare="Κέρκυρα",   full="στην Κέρκυρα"),
    "zakynthos": dict(bare="Ζάκυνθο",   full="στη Ζάκυνθο"),
    "kefalonia": dict(bare="Κεφαλονιά", full="στην Κεφαλονιά"),
    "skiathos":  dict(bare="Σκιάθο",    full="στη Σκιάθο"),
    "skopelos":  dict(bare="Σκόπελο",   full="στη Σκόπελο"),
    "thassos":   dict(bare="Θάσο",      full="στη Θάσο"),
    "samos":     dict(bare="Σάμο",      full="στη Σάμο"),
    "lesvos":    dict(bare="Λέσβο",     full="στη Λέσβο"),
    "chios":     dict(bare="Χίο",       full="στη Χίο"),
    "milos":     dict(bare="Μήλο",      full="στη Μήλο"),
    "ios":       dict(bare="Ίο",        full="στην Ίο"),
    "syros":     dict(bare="Σύρο",      full="στη Σύρο"),
    "andros":    dict(bare="Άνδρο",     full="στην Άνδρο"),
    "tinos":     dict(bare="Τήνο",      full="στην Τήνο"),
    "aegina":    dict(bare="Αίγινα",    full="στην Αίγινα"),
    "hydra":     dict(bare="Ύδρα",      full="στην Ύδρα"),
    "poros":     dict(bare="Πόρο",      full="στον Πόρο"),
    "lefkada":   dict(bare="Λευκάδα",   full="στη Λευκάδα"),
    "athens":       dict(bare="Αθήνα",       full="στην Αθήνα"),
    "thessaloniki": dict(bare="Θεσσαλονίκη", full="στη Θεσσαλονίκη"),
}


def translate_route(route_gr):
    if "→" in route_gr:
        parts = [p.strip() for p in route_gr.split("→")]
        parts_en = [PORT_EN.get(p, p) for p in parts]
        return " → ".join(parts_en)
    # Special-case free-text routes (e.g. Lefkada's bridge access note)
    special = {
        "Πρόσβαση οδικώς (γέφυρα) — προαιρετικά πλοίο από Ιόνια νησιά":
            "Accessible by road (floating bridge) — optional ferry from other Ionian islands",
    }
    return special.get(route_gr, route_gr)


def translate_company(company_gr):
    # Company names are already Latin-script brand names; just translate the
    # occasional Greek parenthetical note (e.g. "(από Κεφαλονιά/Ιθάκη)").
    return (company_gr
            .replace("(από Κεφαλονιά/Ιθάκη)", "(from Kefalonia/Ithaca)"))


def translate_duration(duration_gr):
    d = duration_gr.replace("ώρες", "hours").replace("ώρα", "hour")
    d = d.replace("λεπτά", "minutes")
    return d


def translate_ship(ship_gr):
    return SHIP_EN.get(ship_gr, ship_gr)


# ---------------------------------------------------------------------------
# Per-island English content
# ---------------------------------------------------------------------------
EN_ISLANDS = {
    "santorini": dict(
        name="Santorini", vibe="Romantic / Spectacular",
        tagline="The volcanic landscape and sunsets that take your breath away.",
        intro="Santorini is arguably Greece's most photographed island, built along the rim of a submerged volcanic caldera. Whitewashed cubic houses, blue-domed churches, and narrow cobblestone lanes in Oia and Fira create an atmosphere unlike anywhere else, making it a favorite for couples and travelers seeking something truly special.",
        why="The dramatic volcanic scenery, unforgettable sunsets from Oia, wineries growing grapes in traditional basket-shaped vines, and refined dining make Santorini a symbol destination for romantic getaways and honeymoons.",
        activities="Walk along the Caldera for the view, take a volcanic cruise to Nea Kameni, go wine tasting at local wineries, explore Ancient Thera, and swim at the black-sand beaches.",
        beaches=["Red Beach", "Perissa Beach", "Kamari Beach", "Vlychada Beach", "Old Kameni Beach"],
        suited="Couples, Honeymooners", best_time="May – October",
    ),
    "mykonos": dict(
        name="Mykonos", vibe="Party / Cosmopolitan",
        tagline="Nightlife, glamour, and some of the Aegean's most famous beaches.",
        intro="Mykonos is synonymous with the cosmopolitan Greek summer. Among whitewashed alleys, windmills, and luxury boutiques, the island attracts travelers from around the world looking for parties, great food, and a sense of international glamour.",
        why="Wild nightlife in Chora and at Paranga/Super Paradise beach, beach clubs with world-famous DJs, upscale restaurants, and a glamorous atmosphere make Mykonos a top destination for young travelers and beyond.",
        activities="Beach clubs with music and cocktails, a walk through Little Venice, photos at the traditional windmills, water sports, and day trips to Delos.",
        beaches=["Paranga Beach", "Super Paradise Beach", "Elia Beach", "Psarou Beach", "Ornos Beach"],
        suited="Groups of friends, Couples", best_time="June – September",
    ),
    "paros": dict(
        name="Paros", vibe="All-round / Relaxed yet lively",
        tagline="The balance between traditional beauty and modern fun.",
        intro="Paros blends Cycladic aesthetics with a more approachable, family-friendly yet lively atmosphere. Parikia and Naoussa offer picturesque little harbors, and the island has some of the best kite/windsurfing spots in the Aegean.",
        why="""The mix of traditional architecture, lively nightlife in Naoussa, excellent food, and prices more affordable than Mykonos or Santorini make Paros an ideal choice "for everyone."​""",
        activities="Windsurfing/kitesurfing at New Golden Beach, strolling the lanes of Naoussa, visiting the Panagia Ekatontapiliani church, cycling, and a day trip to Antiparos.",
        beaches=["Kolympithres Beach", "Golden Beach", "Lageri Beach", "Punda Beach", "Moni Chrysias Beach"],
        suited="Groups of friends, Couples, Families", best_time="May – September",
    ),
    "naxos": dict(
        name="Naxos", vibe="Family-friendly / Authentic",
        tagline="The largest Cycladic island, with mountains, villages, and endless sand.",
        intro="Naxos stands out for its geographic variety: mountain villages with tiny chapels, fertile valleys, and some of the largest sandy beaches in the Aegean. It's ideal for families and anyone wanting an authentic experience away from the crowds.",
        why="Its authenticity, excellent local food (Naxos potatoes, cheeses, wine), calm shallow-water beaches, and Venetian landmarks in Chora make Naxos a distinctive choice.",
        activities="Hike up Mount Zas (the highest peak in the Cyclades), explore the mountain villages of Apiranthos and Halki, visit the Portara, and try kitesurfing at Mikri Vigla.",
        beaches=["Agios Prokopios Beach", "Agia Anna Beach", "Plaka Beach", "Mikri Vigla Beach", "Alyko Beach"],
        suited="Families, Couples", best_time="May – September",
    ),
    "crete": dict(
        name="Crete", vibe="Family-friendly / All-round",
        tagline="An entire mini \"continent\" of gorges, ancient sites, and endless beaches.",
        intro="Crete is Greece's largest island and feels like a self-contained destination: mountains, gorges like Samaria, Minoan palaces, cosmopolitan towns like Chania and Heraklion, and hundreds of beaches for every taste.",
        why="Its diversity is its strongest card: history, nature, gastronomy, nightlife, and quiet villages all coexist, making Crete ideal for any type of traveler and for longer stays.",
        activities="Hike the Samaria Gorge, explore Chania's old town, visit Knossos, swim at the Balos lagoon, and road-trip through mountain villages.",
        beaches=["Elafonissi Beach", "Balos Beach", "Vai Beach", "Falassarna Beach", "Preveli Beach"],
        suited="Families, Couples, Groups of friends", best_time="April – October",
    ),
    "rhodes": dict(
        name="Rhodes", vibe="Historic / Family-friendly",
        tagline="A medieval walled city, cosmopolitan resorts, and ancient history.",
        intro="Rhodes combines the medieval Old Town (a UNESCO World Heritage Site) with modern tourist resorts, large hotels, and a lively market. It's one of the most complete destinations for a full summer holiday.",
        why="The unique medieval architecture, organized beaches with full facilities, lively nightlife in Faliraki, and abundant accommodation options make Rhodes popular with families and groups alike.",
        activities="Walk through the Old Town and the Palace of the Grand Master, visit the Valley of the Butterflies, take a day trip to Lindos, and enjoy the water park and water sports at Faliraki.",
        beaches=["Lindos Beach", "Tsambika Beach", "Faliraki Beach", "Agathi Beach", "Stegna Beach"],
        suited="Families, Groups of friends", best_time="May – October",
    ),
    "kos": dict(
        name="Kos", vibe="Family-friendly / Party-friendly",
        tagline="A flat island perfect for cycling, with ancient history and lively beach life.",
        intro="Kos is known for its gentle terrain, ideal for exploring by bike, its thermal spots, and the mix of history (the Asklepieion) with modern fun in Kos Town.",
        why="Easy bike access to beaches, the Embros Thermai hot springs, a lively market, and nightlife in Kos Town make it appealing to both families and younger groups.",
        activities="Cycling around town, visiting the Asklepieion, bathing at the Embros Thermai hot springs, and exploring Neratzia Castle.",
        beaches=["Paradise Beach (Kefalos)", "Mastichari Beach", "Tigaki Beach", "Embros Thermai Beach", "Bros Thermal Beach"],
        suited="Families, Groups of friends", best_time="May – October",
    ),
    "corfu": dict(
        name="Corfu", vibe="Cosmopolitan / Green",
        tagline="Venetian architecture, lush landscapes, and Ionian shores.",
        intro="Corfu stands out for the European, Venetian aesthetic of its Old Town (a UNESCO site) and its lush green landscapes, quite different from the dry Cycladic islands. It's a popular destination for both families and cultural tourism.",
        why="The architectural influence of the Venetians, French, and British, the rich green landscape of olive groves, crystal-clear beaches in the north, and the lively Old Town with its Liston arcade make Corfu unique in the Ionian.",
        activities="Stroll through the Old Town and the Liston, visit the Achilleion Palace, take a trip to Paleokastritsa, and enjoy water sports at Sidari.",
        beaches=["Paleokastritsa Beach", "Glyfada Beach", "Sidari Beach", "Issos Beach", "Kanoni Beach"],
        suited="Families, Couples", best_time="May – September",
    ),
    "zakynthos": dict(
        name="Zakynthos", vibe="Party & Nature",
        tagline="The famous Shipwreck, turquoise waters, and lively Laganas.",
        intro="Zakynthos is world-famous for Shipwreck (Navagio) Beach and the sea caves of the Blue Caves. Meanwhile, Laganas offers one of the liveliest nightlife scenes in the Ionian, making the island popular with both families and younger crowds.",
        why="The photogenic Shipwreck Beach, sea caves, protected Caretta-Caretta sea turtle nesting grounds, and lively Laganas offer a mix of nature and fun.",
        activities="Boat trips to Shipwreck Beach and the Blue Caves, sea safaris to spot sea turtles, nightlife in Laganas, and exploring Zakynthos Town.",
        beaches=["Shipwreck (Navagio) Beach", "Laganas Beach", "Gerakas Beach", "Porto Limnionas Beach", "Xigia Beach"],
        suited="Groups of friends, Families", best_time="May – September",
    ),
    "kefalonia": dict(
        name="Kefalonia", vibe="Nature / Relaxed",
        tagline="The largest Ionian island, with stunning caves and postcard beaches.",
        intro="Kefalonia impresses with the rocky bulk of Mount Ainos, the underground lake of Melissani, and beaches like Myrtos that regularly feature on lists of Europe's most beautiful beaches.",
        why="The combination of wild natural beauty, quiet villages, excellent local cuisine (meat pie, Robola wine), and stunning beaches make it ideal for a relaxed, nature-focused holiday.",
        activities="Visit Lake Melissani, explore Drogarati Cave, hike Mount Ainos, and stroll around Argostoli.",
        beaches=["Myrtos Beach", "Antisamos Beach", "Xi Beach", "Skala Beach", "Petani Beach"],
        suited="Couples, Families", best_time="May – September",
    ),
    "skiathos": dict(
        name="Skiathos", vibe="Party & Family-friendly",
        tagline="Dense pine forests reaching down to the sea, and the legendary Koukounaries.",
        intro="Skiathos combines lush pine forests with some of the most celebrated sandy beaches in Greece. Skiathos Town has a lively nightlife scene, while the island still works well for family holidays too.",
        why="Koukounaries Beach is considered one of the most beautiful in the Mediterranean, while the lively market and bars of the town offer intense nightlife.",
        activities="Relax at Koukounaries Beach, take a boat trip to Lalaria, stroll through the old town, and join a boat tour to the nearby islets.",
        beaches=["Koukounaries Beach", "Lalaria Beach", "Banana Beach", "Vromolimnos Beach", "Aselinos Beach"],
        suited="Groups of friends, Families", best_time="June – September",
    ),
    "skopelos": dict(
        name="Skopelos", vibe="Romantic / Authentic",
        tagline="The green island of \"Mamma Mia,\" with dense forests and picturesque harbors.",
        intro="Skopelos became internationally famous thanks to the filming of \"Mamma Mia,\" but its charm is authentic: dense pine forests run down to the sea, while Chora retains a strong traditional character.",
        why="The green natural landscape, chapels perched on cliffs with sweeping views (like Agios Ioannis at Kastri), a calm atmosphere, and authentic cuisine make Skopelos ideal for romantic and family getaways alike.",
        activities="Visit the Agios Ioannis chapel at Kastri, stroll through Chora, hike the island's trails, and take a boat trip to secluded coves.",
        beaches=["Kastani Beach", "Milia Beach", "Stafylos Beach", "Panagitsa Beach", "Glysteri Beach"],
        suited="Couples, Families", best_time="June – September",
    ),
    "thassos": dict(
        name="Thassos", vibe="Family-friendly / Nature",
        tagline="The \"emerald island\" near Kavala, with pine-covered mountains and marble beaches.",
        intro="Thassos lies just off the coast of Kavala and stands out for its dense forests, marble outcrops, and crystal-clear waters. It's a popular choice for family holidays away from the crowds.",
        why="Its proximity to northern mainland Greece, affordable prices, lush green scenery, and marble-pebble beaches make Thassos an excellent family destination.",
        activities="Visit the Ancient Agora and theater, stroll through the mountain villages of Theologos and Panagia, hike through the forest, and swim at Saliara with its marble pebbles.",
        beaches=["Saliara Beach (Marble Beach)", "Giola Beach", "Paradise Beach", "Alyki Beach", "Chrysi Ammoudia Beach"],
        suited="Families", best_time="May – September",
    ),
    "samos": dict(
        name="Samos", vibe="Nature / Authentic",
        tagline="A lush green island with vineyards, mountains, and ancient philosophy.",
        intro="Samos, birthplace of Pythagoras, is one of the greenest islands in the Aegean, with steep mountains, dense forests, and vineyards producing the island's famous Muscat wine.",
        why="Its rich vegetation, archaeological sites (the Heraion, the Eupalinos Tunnel), calm atmosphere, and local wine production offer a more authentic taste of island life.",
        activities="Visit the Eupalinos Tunnel, taste Muscat wine, hike Mount Kerkis, and stroll through the picturesque town of Pythagoreio.",
        beaches=["Potami Beach", "Lemonakia Beach", "Tsamadou Beach", "Psili Ammos Beach", "Karlovasi Beach"],
        suited="Couples, Families", best_time="May – October",
    ),
    "lesvos": dict(
        name="Lesvos", vibe="Authentic / Cultural",
        tagline="Olive groves, hot springs, and a strong cultural identity.",
        intro="Lesvos (Mytilene) is Greece's third-largest island, known for its vast olive groves, its petrified forest, and a strong artistic and literary tradition that produced poets like Sappho.",
        why="Authentic local cuisine with ouzo and seafood, hot springs, traditional villages like Molyvos, and a calm, uncommercialized atmosphere offer something different.",
        activities="Visit the Petrified Forest, relax at the Thermi hot springs, explore Molyvos Castle, and taste ouzo in Plomari.",
        beaches=["Vatera Beach", "Skala Eressos Beach", "Eressos Beach", "Agiasos Beach", "Petra Beach"],
        suited="Couples, Adults", best_time="May – October",
    ),
    "chios": dict(
        name="Chios", vibe="Authentic",
        tagline="Mastic villages, medieval settlements, and unique UNESCO landmarks.",
        intro="Chios is known for mastic, a resin grown exclusively here, as well as the Mastic Villages with their unique architecture and the Nea Moni monastery, a UNESCO World Heritage Site.",
        why="Unique mastic production, picturesque medieval villages (Pyrgi with its geometric \"xysta\" facades), rich history, and quieter beaches offer an authentic experience.",
        activities="Explore Pyrgi with its \"xysta\" houses, visit Nea Moni monastery, taste mastic products, and tour the Mastic Villages.",
        beaches=["Mavra Volia Beach", "Agios Fokas Beach", "Komi Beach", "Vrontados Beach", "Mesta Beach"],
        suited="Couples, Cultural travelers", best_time="May – October",
    ),
    "milos": dict(
        name="Milos", vibe="Nature / Romantic",
        tagline="Otherworldly landscapes, colorful cliffs, and over 70 unique beaches.",
        intro="Milos is a volcanic island with striking geological formations, colorful rock cliffs, and dozens of unique beaches that look like they belong on another planet.",
        why="The geological diversity, striking beaches like Sarakiniko, picturesque fishing villages with their \"syrmata\" (boat houses), and authentic atmosphere make Milos a standout destination.",
        activities="Take a boat trip around the island to discover hidden beaches, stroll through the picturesque village of Klima, explore the Catacombs, and swim at Sarakiniko.",
        beaches=["Sarakiniko Beach", "Paliochori Beach", "Firiplaka Beach", "Tsigrado Beach", "Kleftiko Beach"],
        suited="Couples, Nature lovers", best_time="June – September",
    ),
    "ios": dict(
        name="Ios", vibe="Party / Youthful",
        tagline="The legendary island of youthful nightlife, with stunning beaches by day.",
        intro="Ios is famous as one of Greece's most intense nightlife destinations, attracting mostly younger travelers, backpackers, and groups of friends. It also boasts impressive beaches.",
        why="Wild nightlife in Chora, budget-friendly prices for younger travelers, and organized beaches with beach bars make Ios a top choice for party-goers.",
        activities="Beach bars at Mylopotas, a night out at the bars of Chora, a visit to Homer's Tomb, and water sports.",
        beaches=["Mylopotas Beach", "Manganari Beach", "Lagkada Beach", "Psathi Beach", "Theodoti Beach"],
        suited="Groups of friends, Young travelers", best_time="June – September",
    ),
    "syros": dict(
        name="Syros", vibe="Cosmopolitan / Authentic",
        tagline="The neoclassical capital of the Cyclades, with a strong urban culture.",
        intro="Syros differs from the rest of the Cyclades thanks to the neoclassical architecture of Ermoupoli, the region's capital, complete with theaters, squares, and a genuine urban life by the sea.",
        why="The neoclassical architecture, the Apollon Theatre (a small-scale version of Milan's La Scala), local sweets (loukoumi, halvadopita), and a less touristy atmosphere offer something different.",
        activities="Stroll through Ermoupoli and visit the Apollon Theatre, explore the medieval village of Ano Syros, taste local sweets, and visit Vari and Finikas.",
        beaches=["Galissas Beach", "Kini Beach", "Vari Beach", "Azolimnos Beach", "Delfini Beach"],
        suited="Couples, Cultural travelers", best_time="May – September",
    ),
    "andros": dict(
        name="Andros", vibe="Nature / Hiking",
        tagline="Waterfalls, running water, and trails — the greenest Cycladic island.",
        intro="Andros stands out for its abundant water, waterfalls, and stone-paved trails winding through lush valleys, offering an experience quite different from the typically dry Cycladic scenery.",
        why="Dozens of hiking trails, waterfalls at Pigi, the tower mansions of Ano Meria, and a calm, nature-focused atmosphere make Andros ideal for hikers and nature lovers.",
        activities="Hike the trails of Andros, visit the Museum of Contemporary Art, stroll through the picturesque village of Pigi with its waterfalls, and explore Chora.",
        beaches=["Achla Beach", "Vitsi Beach", "Gria Vouno Beach", "Kypri Beach", "Zorkos Beach"],
        suited="Nature lovers, Hikers, Families", best_time="May – October",
    ),
    "tinos": dict(
        name="Tinos", vibe="Pilgrimage / Authentic",
        tagline="Greece's most important religious pilgrimage site, plus outstanding food.",
        intro="Tinos is best known for the Church of Panagia Evangelistria, one of the most significant pilgrimage sites in Orthodoxy, but it also hides beautiful mountain villages, marble-carving traditions, and excellent local cuisine.",
        why="The island's religious significance, traditional villages with elaborate dovecotes, marble-carving art in Pyrgos, and an authentic, uncommercialized atmosphere make Tinos unique.",
        activities="Visit the Church of Panagia Evangelistria, explore the villages with their dovecotes, taste local cheeses, and visit Pyrgos to see marble craftsmanship.",
        beaches=["Kionia Beach", "Agios Sostis Beach", "Pachia Ammos Beach", "Lychnaftia Beach", "Kalyvia Beach"],
        suited="Families, Cultural/religious travelers", best_time="May – September",
    ),
    "aegina": dict(
        name="Aegina", vibe="Family-friendly / Day trip",
        tagline="The closest island to Athens, ideal for a quick getaway.",
        intro="Just an hour from Piraeus, Aegina is a popular destination for short breaks or day trips from Athens, known for the Temple of Aphaia and its pistachios.",
        why="Its proximity to Athens, the impressive Temple of Aphaia, fresh seafood at the harbor, and a relaxed, family-friendly atmosphere make Aegina ideal for quick getaways.",
        activities="Visit the Temple of Aphaia, stroll through Paleochora, taste Aegina pistachios, and cycle around the harbor.",
        beaches=["Agia Marina Beach", "Souvala Beach", "Marmaritsa Beach", "Klima Beach", "Aeginitissa Beach"],
        suited="Families, Day-trippers", best_time="April – October",
    ),
    "hydra": dict(
        name="Hydra", vibe="Romantic / Artistic",
        tagline="A car-free island with aristocratic mansions and an artistic tradition.",
        intro="Hydra stands out because cars are banned — getting around is on foot or by donkey. The harbor, lined with stone mansions, has attracted artists and intellectuals for decades.",
        why="The absence of cars, aristocratic architecture, bohemian/artistic atmosphere, and proximity to Athens make Hydra a distinctive choice for a romantic, peaceful getaway.",
        activities="Stroll around the picturesque harbor, swim off the rocks at Spilia, visit historic mansions, and take a boat trip to nearby beaches.",
        beaches=["Spilia Beach", "Vlychos Beach", "Kamini Beach", "Agios Nikolaos Beach", "Bisti Beach"],
        suited="Couples, Romantic getaways", best_time="May – September",
    ),
    "poros": dict(
        name="Poros", vibe="Family-friendly / Relaxed",
        tagline="A small, green island in the Saronic Gulf, just minutes from the Peloponnese.",
        intro="Poros is a small, green island separated from the Peloponnese by a channel just a few meters wide. Its relaxed atmosphere and easy access make it popular for short family holidays.",
        why="Its picturesque setting across from Galatas, green landscape of lemon groves, relaxed atmosphere, and proximity to Athens offer a stress-free getaway.",
        activities="Stroll through the lemon grove, visit the clock tower for the view, take a boat over to Galatas, and swim at the nearby beaches.",
        beaches=["Askeli Beach", "Limnionas Beach", "Russian Naval Station Beach", "Vagionia Beach", "Monastiri Beach"],
        suited="Families, Day-trippers", best_time="April – October",
    ),
    "lefkada": dict(
        name="Lefkada", vibe="Nature / Groups of friends",
        tagline="The only island connected to the mainland by a floating bridge — with postcard beaches.",
        intro="Lefkada is the only Greek island connected to the mainland by a floating bridge, making it easily accessible by car. It's famous for beaches like Porto Katsiki with their turquoise waters.",
        why="Stunning beaches with white pebbles and turquoise water, easy road access, mountain villages, and windsurfing at Vasiliki make Lefkada popular with every type of traveler.",
        activities="Swim at Porto Katsiki, windsurf/kitesurf at Vasiliki, explore the mountain villages, and visit the lagoon.",
        beaches=["Porto Katsiki Beach", "Egremni Beach", "Kathisma Beach", "Vasiliki Beach", "Milos Beach"],
        suited="Groups of friends, Families", best_time="May – September",
    ),
    "athens": dict(
        name="Athens", vibe="Historic / Cosmopolitan",
        tagline="The ancient capital of Western civilization, with a modern pulse.",
        intro="Athens is the capital of Greece and one of the oldest cities in the world, with a history spanning over 3,000 years. Amid ancient monuments and lively modern neighborhoods, the city blends past and present in a unique way.",
        why="The Acropolis and Parthenon dominate the city center, while neighborhoods like Kolonaki, Pangrati, and Plaka offer excellent food, nightlife, and a distinctive atmosphere. Athens is also the main gateway to most Greek islands.",
        activities="Visit the Acropolis and the Acropolis Museum, stroll through Plaka and Monastiraki, hike up Lycabettus Hill for a panoramic view, explore the National Gallery, and enjoy a night out in Gazi or Kolonaki.",
        beaches=["Acropolis & Parthenon", "Plaka", "Monastiraki", "Lycabettus Hill", "National Garden"],
        suited="Cultural travelers, Couples, Groups of friends", best_time="April – June, September – October",
        transport="Athens is served by Athens International Airport \"Eleftherios Venizelos,\" with direct flights from across Europe. The Port of Piraeus, Greece's largest, is just 20 minutes from the city center and is the main gateway to most islands in the Aegean. Rafina port also serves routes to the Cyclades and Evia.",
    ),
    "thessaloniki": dict(
        name="Thessaloniki", vibe="Cosmopolitan / Foodie",
        tagline="Greece's \"co-capital,\" with Byzantine monuments, a seafront, and legendary nightlife.",
        intro="Thessaloniki is Greece's second-largest city, known for its Byzantine heritage, lively student atmosphere, and one of the best food scenes in the country.",
        why="The White Tower on the waterfront, Byzantine monuments (UNESCO World Heritage Sites), the lively Modiano Market, and famous nightlife make Thessaloniki a favorite year-round city-break destination.",
        activities="Stroll along the waterfront to the White Tower, explore the Upper Town (Ano Poli), visit Modiano Market, taste local mezze at the city's tavernas, and enjoy a night out in Ladadika.",
        beaches=["White Tower", "Upper Town (Ano Poli)", "Modiano Market", "Rotunda of Galerius", "Waterfront Promenade"],
        suited="Groups of friends, Foodies, City breaks", best_time="April – June, September – November",
        transport="Thessaloniki is served by \"Macedonia\" Airport, with flights from many European destinations, as well as by rail and the national road network (via Egnatia Odos). Seasonal ferry routes run from the city's port to islands in the North Aegean and the Sporades during the summer months.",
    ),
}

# ---------------------------------------------------------------------------
# UI strings
# ---------------------------------------------------------------------------
UI = {
    "el": {
        "brand": "Greek Island",
        "nav_home": "Αρχική",
        "nav_all_islands": "Όλα τα νησιά",
        "nav_cities": "Όλες οι πόλεις",
        "nav_menu_label": "Μενού",
        "skip_link": "Μετάβαση στο περιεχόμενο",
        "lang_toggle_label": "EN",
        "home_title": "Greek Island — Πλήρης Οδηγός για Διακοπές σε 25+ Νησιά",
        "home_meta": "Ανακάλυψε τα καλύτερα ελληνικά νησιά: παραλίες, δραστηριότητες, budget, καλύτερη περίοδος επίσκεψης και ακτοπλοϊκά εισιτήρια για κάθε προορισμό.",
        "hero_h1": "Βρες το επόμενο νησί των ονείρων σου",
        "hero_lead": "Οδηγοί, παραλίες, budget tips και ακτοπλοϊκά δρομολόγια για όλα τα δημοφιλή ελληνικά νησιά — σε ένα μέρος.",
        "search_placeholder": "Αναζήτησε νησί ή περιοχή (π.χ. Κυκλάδες)...",
        "search_aria": "Αναζήτηση νησιού",
        "city_search_placeholder": "Επέλεξε την πόλη που θέλεις...",
        "city_search_aria": "Αναζήτηση πόλης",
        "city_search_empty": "Δεν βρέθηκε πόλη με αυτό το όνομα.",
        "all_islands_h2": "Όλα τα Νησιά",
        "all_islands_p": "Επίλεξε ένα νησί για να δεις πλήρη οδηγό: τι να κάνεις, ποιες παραλίες να επισκεφτείς και πώς να φτάσεις εκεί.",
        "all_cities_p": "Επίλεξε μια πόλη για να δεις πλήρη οδηγό: τι να κάνεις, ποια αξιοθέατα να επισκεφτείς και πώς να φτάσεις εκεί.",
        "search_empty": "Δεν βρέθηκε νησί με αυτό το όνομα. Δοκίμασε κάτι άλλο.",
        "why_go_title_prefix": "Γιατί να πας",
        "island_meta_prefix": "Οδηγός για",
        "island_meta_suffix": ": τι να κάνεις, καλύτερες παραλίες, budget, καλύτερη περίοδος επίσκεψης και τιμές ακτοπλοϊκών εισιτηρίων.",
        "section_intro": "Εισαγωγή",
        "section_why": "Γιατί να πας",
        "section_what": "Τι να κάνεις",
        "section_beaches": "Γνωστές παραλίες",
        "section_sights": "Αξιοθέατα",
        "transport_h2": "🚗 Πώς θα φτάσεις",
        "sidebar_title": "Χρήσιμες πληροφορίες",
        "sidebar_budget": "Budget",
        "sidebar_suited": "Κατάλληλο για",
        "sidebar_best_time": "Καλύτερη περίοδος",
        "sidebar_region": "Περιοχή",
        "ferry_h2": "🚢 Ακτοπλοϊκά Εισιτήρια",
        "ferry_p_prefix": "Ενδεικτικές διαδρομές, εταιρείες και τιμές προς",
        "ferry_th_company": "Εταιρεία",
        "ferry_th_one_way": "Τιμή μονή",
        "ferry_th_return": "Τιμή πήγαινε-έλα",
        "ferry_th_duration": "Διάρκεια",
        "ferry_th_ship": "Τύπος πλοίου",
        "ferry_note": "⚠️ Οι τιμές ενδέχεται να διαφέρουν ανάλογα με την περίοδο, τη διαθεσιμότητα και τον τρόπο κράτησης. Ελέγξτε πάντα την τρέχουσα τιμή στην επίσημη σελίδα της εταιρείας πριν την κράτηση.",
        "other_islands_h2": "Άλλα νησιά που μπορεί να σου αρέσουν",
        "other_cities_h2": "Άλλες πόλεις που μπορεί να σου αρέσουν",
        "footer_tagline": "Ο πλήρης οδηγός για να επιλέξεις το επόμενο νησιώτικο ταξίδι σου στην Ελλάδα.",
        "footer_popular": "Δημοφιλή",
        "footer_info": "Πληροφορίες",
        "footer_legal": "Νομικά",
        "footer_about": "About Us",
        "footer_contact": "Επικοινωνία",
        "footer_terms": "Terms of Use",
        "footer_cookies": "Cookies Policy",
        "footer_privacy": "Privacy Policy",
        "copyright": "© 2026 Greek Island — Οδηγός. Οι τιμές των εισιτηρίων είναι ενδεικτικές.",
        "breadcrumb_home": "Αρχική",
    },
    "en": {
        "brand": "Greek Island",
        "nav_home": "Home",
        "nav_all_islands": "All Islands",
        "nav_cities": "All Cities",
        "nav_menu_label": "Menu",
        "skip_link": "Skip to content",
        "lang_toggle_label": "ΕΛ",
        "home_title": "Greek Island — The Complete Guide to 25+ Island Getaways",
        "home_meta": "Discover the best Greek islands: beaches, activities, budget, best time to visit, and ferry tickets for every destination.",
        "hero_h1": "Find your next dream island",
        "hero_lead": "Guides, beaches, budget tips, and ferry routes for all the popular Greek islands — in one place.",
        "search_placeholder": "Search for an island or region (e.g. Cyclades)...",
        "search_aria": "Search for an island",
        "city_search_placeholder": "Choose the city you want...",
        "city_search_aria": "Search for a city",
        "city_search_empty": "No city found with that name.",
        "all_islands_h2": "All Islands",
        "all_islands_p": "Pick an island to see a full guide: what to do, which beaches to visit, and how to get there.",
        "all_cities_p": "Pick a city to see a full guide: what to do, which sights to visit, and how to get there.",
        "search_empty": "No island found with that name. Try something else.",
        "why_go_title_prefix": "Why visit",
        "island_meta_prefix": "Guide to",
        "island_meta_suffix": ": what to do, best beaches, budget, best time to visit, and ferry ticket prices.",
        "section_intro": "Introduction",
        "section_why": "Why visit",
        "section_what": "What to do",
        "section_beaches": "Popular beaches",
        "section_sights": "Top sights",
        "transport_h2": "🚗 How to get there",
        "sidebar_title": "Useful information",
        "sidebar_budget": "Budget",
        "sidebar_suited": "Best for",
        "sidebar_best_time": "Best time to visit",
        "sidebar_region": "Region",
        "ferry_h2": "🚢 Ferry Tickets",
        "ferry_p_prefix": "Indicative routes, companies, and prices to",
        "ferry_th_company": "Company",
        "ferry_th_one_way": "One-way price",
        "ferry_th_return": "Return price",
        "ferry_th_duration": "Duration",
        "ferry_th_ship": "Ship type",
        "ferry_note": "⚠️ Prices may vary depending on the season, availability, and booking method. Always check the current price on the ferry company's official website before booking.",
        "other_islands_h2": "Other islands you might like",
        "other_cities_h2": "Other cities you might like",
        "footer_tagline": "The complete guide to choosing your next Greek island getaway.",
        "footer_popular": "Popular",
        "footer_info": "Information",
        "footer_legal": "Legal",
        "footer_about": "About Us",
        "footer_contact": "Contact",
        "footer_terms": "Terms of Use",
        "footer_cookies": "Cookies Policy",
        "footer_privacy": "Privacy Policy",
        "copyright": "© 2026 Greek Island Guide. Ferry prices shown are indicative.",
        "breadcrumb_home": "Home",
    },
}

# ---------------------------------------------------------------------------
# Simple / legal pages — English content
# ---------------------------------------------------------------------------
SIMPLE_PAGES_EN = {
    "about-us": dict(
        title="About Us",
        meta="Learn more about Greek Island — our guide to Greek island getaways.",
        heading="About Us",
        body="""
      <p>Greek Island is an independent travel guide dedicated to the islands of Greece. Our goal is to help every traveler — from groups of friends looking for nightlife to families wanting quiet beaches — find the island that fits what they're looking for.</p>
      <h2>What we offer</h2>
      <p>For every island we cover, we gather practical information: what to do, which beaches are worth visiting, an indicative cost of a holiday, the best time to visit, and the basics on ferry routes.</p>
      <h2>Transparency</h2>
      <p>The prices and routes we mention are indicative and may change depending on the season and availability. We always recommend confirming current prices directly with the ferry companies before booking.</p>
      <p>If you have any questions or suggestions, feel free to <a href="contact.html">get in touch</a>.</p>"""
    ),
    "contact": dict(
        title="Contact",
        meta="Get in touch with us for questions, suggestions, or partnerships.",
        heading="Contact",
        body="""
      <p>Have a question, a suggestion for a new island, a correction to some information, or interest in a partnership?</p>
      <p>Get in touch with us at the email below:</p>
      <p style="text-align:center;margin:2em 0;">
        <a class="btn" href="mailto:greekisland@gmail.com">greekisland@gmail.com</a>
      </p>
      <p>We'd love to hear from you and will try to respond as soon as possible.</p>"""
    ),
    "terms-of-use": dict(
        title="Terms of Use",
        meta="The terms of use for the Greek Island website.",
        heading="Terms of Use",
        body="""
      <p>By accessing and using this website, you agree to the terms of use below. If you disagree with any of them, please do not use the site.</p>
      <h2>Content</h2>
      <p>The site's content (text, guides, island information) is provided solely for informational/travel purposes. We make an effort to keep information accurate, but we do not guarantee its completeness or currency — particularly regarding ferry prices, routes, and schedules, which may change without notice.</p>
      <h2>Limitation of liability</h2>
      <p>We are not liable for any damage, loss, or inconvenience arising from the use or inability to use the site's content, including travel decisions based on information published here.</p>
      <h2>External links</h2>
      <p>The site may contain links to third-party websites (e.g. ferry companies). We do not control and are not responsible for the content or practices of those websites.</p>
      <h2>Changes</h2>
      <p>We reserve the right to modify these terms at any time, without prior notice.</p>
      <p>For questions about these terms of use, please <a href="contact.html">contact us</a>.</p>"""
    ),
    "cookies-policy": dict(
        title="Cookies Policy",
        meta="The cookies policy for the Greek Island website.",
        heading="Cookies Policy",
        body="""
      <p>This site may use cookies and similar technologies to improve the browsing experience, analyze traffic, and support advertising functionality (e.g. Google AdSense).</p>
      <h2>What are cookies</h2>
      <p>Cookies are small text files stored on your device when you visit a website. They are widely used to make websites run more efficiently, as well as to provide information to site owners.</p>
      <h2>Types of cookies that may be used</h2>
      <ul class="beach-list">
        <li>Essential cookies for site functionality</li>
        <li>Statistics/analytics cookies for traffic data</li>
        <li>Third-party advertising cookies (e.g. Google AdSense) for personalized or non-personalized ads</li>
      </ul>
      <h2>Managing cookies</h2>
      <p>You can control or delete cookies through your browser settings. Disabling certain cookies may affect the site's functionality.</p>
      <p>For any question about cookies, please <a href="contact.html">contact us</a>.</p>"""
    ),
    "privacy-policy": dict(
        title="Privacy Policy",
        meta="The privacy policy for the Greek Island website.",
        heading="Privacy Policy",
        body="""
      <p>Protecting your personal data is important to us. This privacy policy explains what data may be collected when you visit the site and how it is used.</p>
      <h2>Data collected</h2>
      <p>Anonymous traffic statistics (e.g. pages visited, visit duration, device type) may be collected through analytics tools, as well as data through third-party advertising cookies such as Google AdSense.</p>
      <h2>Use of data</h2>
      <p>This data is used solely to improve the site's content and, where applicable, to display relevant advertising. We do not sell personal data to third parties.</p>
      <h2>Your rights</h2>
      <p>You have the right to access, correct, or delete any personal data that may be held, in accordance with applicable law (GDPR).</p>
      <h2>Contact</h2>
      <p>For any question about privacy, contact us at <a href="mailto:greekisland@gmail.com">greekisland@gmail.com</a> or via the <a href="contact.html">Contact</a> page.</p>"""
    ),
}
