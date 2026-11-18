"""Pairs people ask about as a second question (task #751): which oil to fry in, garden tools,
rock styles, jeans fits, kinds of watches, train parts and two reading strategies."""

PAIRS = [
    {"id": "oil.vegetable_canola",
     "sides": [["vegetable oil", "vegetable oils"], ["canola oil", "canola", "rapeseed oil"]],
     "answer": "Canola oil is one kind of vegetable oil, pressed from rapeseed, while a bottle labeled "
               "vegetable oil is usually soybean oil or a blend. Both taste neutral and have high smoke "
               "points around 400°F (204°C), so you can swap them one for one for frying, baking and "
               "sautéing; canola has a little less saturated fat."},
    {"id": "garden.shovel_trowel",
     "sides": [["shovel", "shovels"], ["trowel", "trowels", "hand trowel", "garden trowel"]],
     "answer": "A trowel is a small handheld tool for close-up work: planting bulbs and seedlings, digging "
               "small holes in beds and pots, and weeding. A shovel has a long handle and a big blade for "
               "digging large holes, planting shrubs and trees, and moving soil, mulch or snow."},
    {"id": "music.classic_alternative_rock",
     "sides": [["classic rock"], ["alternative rock", "alt rock", "alternative music", "alt-rock"]],
     "answer": "Classic rock is the guitar-driven rock of the late 1960s to early 1980s, the big riffs and "
               "anthems of Led Zeppelin, the Rolling Stones, Queen and AC/DC. Alternative rock grew out of "
               "the 1980s college-radio and indie scene and broke through in the 1990s with Nirvana, R.E.M., "
               "Radiohead and Pearl Jam; it's usually rawer, moodier and less polished."},
    {"id": "fashion.relaxed_regular_fit",
     "sides": [["relaxed fit", "relaxed"], ["regular fit", "regular", "classic fit", "straight fit"]],
     "also": [["fit", "fits", "jeans", "pants", "trousers", "chinos", "shirt", "shirts", "cut", "cuts"]],
     "answer": "Regular fit follows your body's natural shape with a little room through the seat and "
               "thighs, while relaxed fit is cut fuller through the hips, seat and legs for more room to "
               "move. Slim fit is narrower than both; go relaxed for comfort or a laid-back look and "
               "regular for an everyday fit that works almost anywhere."},
    {"id": "watches.minimalist_luxury",
     "sides": [["minimalist watch", "minimalist watches", "minimalist", "minimal"],
               ["luxury watch", "luxury watches", "luxury", "high end", "high-end"]],
     "also": [["watch", "watches", "timepiece", "timepieces", "wristwatch", "wristwatches"]],
     "answer": "A minimalist watch is about clean design: a plain dial with few or no numbers, a slim case "
               "and a simple strap, usually with a quartz movement and priced around $50 to $300 (Skagen, "
               "Daniel Wellington, MVMT). A luxury watch is about craftsmanship, often a Swiss mechanical "
               "movement, sapphire crystal and fine metals, from about $1,000 up (Rolex, Omega, Cartier)."},
    {"id": "trains.locomotive_railcar",
     "sides": [["locomotive", "locomotives"],
               ["railcar", "railcars", "rail car", "rail cars", "train car", "train cars", "carriage",
                "carriages", "passenger car", "passenger cars", "wagon", "wagons", "boxcar", "boxcars"]],
     "answer": "A locomotive is the powered engine that pulls or pushes a train and carries no passengers "
               "or freight itself. Railcars are the vehicles it moves: passenger coaches, boxcars, tank cars "
               "and flatcars. Some railcars, like those on subways and commuter trains, have their own "
               "motors, so they run without a locomotive."},
    {"id": "reading.skimming_scanning",
     "sides": [["skimming", "skim", "skimmed"], ["scanning", "scan", "scanned"]],
     "not": ["barcode", "barcodes", "scanner", "printer", "document", "documents", "qr", "milk", "virus", "mri",
             "ct", "ultrasound", "photo", "photos", "credit card"],
     "answer": "Skimming means reading fast for the main idea: the title, headings, first and last "
               "paragraphs and topic sentences. Scanning means searching a text for one specific fact, like "
               "a date, name or keyword, without reading the rest. Skim before you read closely, and scan "
               "when you need to find an answer fast."},
]
