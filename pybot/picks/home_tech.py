"""Picks among insurance, mattresses, cutting boards, gadgets, software, apps and cars."""

_INSURANCE = ["insurance", "coverage", "cover", "policy", "policies"]
_MATTRESS = ["mattress", "mattresses"]
_BOARD = ["cutting board", "cutting boards", "board", "boards"]
_SPEAKER = ["speaker", "speakers", "smart home", "assistant", "assistants"]
_CODE = ["programming", "language", "languages", "code", "coding", "developer"]
_SOCIAL = ["social media", "platform", "platforms", "network", "networks", "instagram", "tiktok"]
_CONSOLE = ["console", "consoles", "playstation", "xbox", "ps5"]
_CARS = ["car", "cars", "vehicle", "vehicles", "suv", "suvs", "sedan", "sedans"]

PICKS = [
    {"id": "home.insurance.liability",
     "domain": ["car insurance", "auto insurance", "vehicle insurance"],
     "items": ["liability"], "with": _INSURANCE,
     "traits": ["popular", "cheapest", "required", "law", "legal", "mandatory"],
     "answers": ["Liability is the most common, because almost every US state requires it by law. It pays for "
                 "damage and injuries you cause to other people, and it's the cheapest cover, though it won't "
                 "repair your own car."]},
    {"id": "home.insurance.full",
     "domain": ["car insurance", "auto insurance", "vehicle insurance"],
     "items": ["full coverage", "comprehensive"], "with": _INSURANCE,
     "traits": ["best", "new", "lease", "loan", "financed", "protection"],
     "answers": ["For a newer or financed car, full coverage (liability plus collision and comprehensive) is the "
                 "one to get: it pays to repair or replace your own car after a crash, theft, storm or vandalism, "
                 "and lenders usually require it."]},

    {"id": "home.mattress.hybrid",
     "domain": ["mattress", "mattresses"],
     "items": ["hybrid", "hybrids"], "with": _MATTRESS,
     "traits": ["best", "back", "combination", "couple", "couples"],
     "answers": ["A hybrid is the best all-rounder for most people: pocket springs give support and airflow, and "
                 "foam or latex layers on top relieve pressure, so it suits back, side and combination "
                 "sleepers."]},
    {"id": "home.mattress.memory_foam",
     "domain": ["mattress", "mattresses"],
     "items": ["memory foam"], "with": _MATTRESS,
     "traits": ["side", "pain", "pressure", "joint", "hip", "shoulder", "popular"],
     "answers": ["Memory foam is best for side sleepers and aching joints: it molds to your shoulders and hips and "
                 "relieves pressure points, though it can sleep warm. A hybrid adds springs for more support and "
                 "airflow."]},
    {"id": "home.mattress.latex",
     "domain": ["mattress", "mattresses"],
     "items": ["latex"], "with": _MATTRESS,
     "traits": ["durable", "longest", "natural", "cool", "coolest", "eco"],
     "answers": ["Latex is the most durable, often lasting well over 10 years, and it sleeps cooler and bouncier "
                 "than memory foam. Natural latex is also the most eco-friendly choice, though it costs more."]},
    {"id": "home.mattress.innerspring",
     "domain": ["mattress", "mattresses"],
     "items": ["innerspring", "spring", "springs"], "with": _MATTRESS,
     "traits": ["cheapest"],
     "answers": ["Innerspring mattresses are usually the cheapest, often a few hundred dollars, with a bouncy feel "
                 "and good airflow, though they wear out sooner than foam or latex."]},

    {"id": "home.board.plastic",
     "domain": ["cutting board", "cutting boards"],
     "items": ["plastic"], "with": _BOARD,
     "traits": ["easiest", "cheapest", "meat", "chicken", "dishwasher", "clean", "safest"],
     "answers": ["A plastic board is the easiest to start with: it's cheap, light and goes in the dishwasher, so "
                 "it's the safest pick for raw meat. Add a wooden or bamboo board later for bread and vegetables, "
                 "since it's kinder to your knives."]},
    {"id": "home.board.wood",
     "domain": ["cutting board", "cutting boards"],
     "items": ["wood", "wooden", "maple", "walnut"], "with": _BOARD,
     "traits": ["best", "durable", "knife", "knives"],
     "answers": ["A wooden board, maple or walnut, is the best all-rounder: it's gentle on knife edges, lasts for "
                 "years with a monthly rub of mineral oil, and an end-grain board even closes up small cuts."]},
    {"id": "home.board.bamboo",
     "domain": ["cutting board", "cutting boards"],
     "items": ["bamboo"], "with": _BOARD,
     "traits": ["eco", "sustainable", "environment", "green", "lightest"],
     "answers": ["Bamboo is the most eco-friendly choice: it grows back fast without pesticides, and the boards "
                 "are light and inexpensive, though a little harder on knives than maple."]},

    {"id": "tech.speaker.echo",
     "domain": ["smart speaker", "smart speakers"],
     "items": ["echo", "alexa"], "with": _SPEAKER + ["google", "nest"],
     "traits": ["hue", "light", "lights", "smart home", "home", "device", "devices", "shopping", "routine"],
     "answers": ["Amazon Echo has the edge for smart-home control, Philips Hue lights included: Alexa supports "
                 "the most devices and makes routines easy. Google Nest works with Hue too and is better at "
                 "answering general questions."]},
    {"id": "tech.speaker.google",
     "domain": ["smart speaker", "smart speakers"],
     "items": ["google nest", "google home", "google assistant"],
     "with": _SPEAKER + ["echo", "alexa"],
     "traits": ["question", "android", "search", "answer"],
     "answers": ["Google Nest is better for questions: Google Assistant draws on Google Search, so its answers are "
                 "usually more accurate, and it fits right in if you use an Android phone and Google Calendar."]},

    {"id": "tech.computer.desktop", "items": ["desktop", "desktops"], "with": ["laptop", "laptops"],
     "traits": ["gaming", "game", "games", "strongest", "upgrade", "editing", "video"],
     "answers": ["A desktop is the best for gaming: for the same money you get a more powerful graphics card and "
                 "processor, better cooling, and you can upgrade parts later instead of replacing the whole "
                 "machine."]},
    {"id": "tech.computer.laptop", "items": ["laptop", "laptops"], "with": ["desktop", "desktops"],
     "traits": ["portable", "travel", "student", "school", "college", "university", "lightest"],
     "answers": ["A laptop is the best pick for students and anyone on the move: it runs everything you need for "
                 "school or work, fits in a bag, and lasts most of a day on a charge."]},
    {"id": "tech.browser.chrome",
     "domain": ["browser", "browsers"],
     "items": ["chrome"], "with": ["browser", "browsers", "firefox", "safari"],
     "traits": ["popular"],
     "answers": ["Google Chrome is the most popular browser by far, used by about two-thirds of people worldwide, "
                 "with Safari a distant second thanks to iPhones."]},
    {"id": "tech.browser.firefox",
     "domain": ["browser", "browsers"],
     "items": ["firefox"], "with": ["browser", "browsers", "chrome", "safari"],
     "traits": ["privacy", "private", "tracking", "safest"],
     "answers": ["Firefox is the best mainstream choice for privacy: it blocks trackers by default and is made by "
                 "a non-profit, Mozilla. Brave goes further and blocks ads too."]},

    {"id": "tech.code.python",
     "domain": ["programming language", "programming languages", "coding language", "coding languages"],
     "items": ["python"], "with": _CODE,
     "traits": ["easiest", "popular", "data", "ai"],
     "answers": ["Python is the easiest to start with and one of the most popular: its code reads almost like "
                 "English, and you can use it for websites, data, automation and AI. JavaScript is the other "
                 "great first pick if you want to build web pages."]},
    {"id": "tech.code.javascript",
     "domain": ["programming language", "programming languages", "coding language", "coding languages"],
     "items": ["javascript"], "with": _CODE,
     "traits": ["web", "website", "websites", "browser", "frontend"],
     "answers": ["JavaScript is the one for websites: it runs in every browser, so it's how pages become "
                 "interactive, and with Node.js you can use it on servers too."]},
    {"id": "tech.code.cpp",
     "domain": ["programming language", "programming languages", "coding language", "coding languages"],
     "items": ["c++", "c plus plus"], "with": _CODE,
     "traits": ["hardest", "fastest", "game"],
     "answers": ["C++ is usually considered the hardest of the popular languages, since you manage memory yourself "
                 "and the language is huge, but that control also makes it one of the fastest, which is why "
                 "games and browsers use it."]},

    {"id": "tech.social.facebook",
     "domain": ["social media"],
     "items": ["facebook"], "with": _SOCIAL,
     "traits": ["biggest", "popular"],
     "answers": ["Facebook is still the biggest, with about 3 billion monthly users, and YouTube, WhatsApp and "
                 "Instagram each pass 2 billion, while TikTok is the favorite among teens and young adults."]},
    {"id": "tech.music.spotify",
     "domain": ["music streaming", "streaming music", "music app", "music apps"],
     "items": ["spotify"], "with": ["music", "streaming", "apple music", "podcast"],
     "traits": ["popular", "biggest", "free"],
     "answers": ["Spotify is the most popular, with more than 600 million users and a free tier with ads, which "
                 "is why playlists get shared there most. Apple Music suits iPhone owners and includes lossless "
                 "audio at no extra cost."]},
    {"id": "tech.console.switch",
     "domain": ["console", "consoles"],
     "items": ["nintendo switch", "switch"], "with": _CONSOLE,
     "traits": ["kid", "child", "family", "portable", "travel"],
     "answers": ["The Nintendo Switch is the best for kids and families: it has the most family-friendly games, "
                 "like Mario Kart, and works both on the TV and as a handheld. The Switch 2 plays most original "
                 "Switch games too."]},

    {"id": "home.car.minivan",
     "domain": ["family car", "family cars"],
     "items": ["minivan", "minivans"], "with": _CARS,
     "traits": ["family", "kid", "child", "space", "practical"],
     "answers": ["A minivan is the most practical for families: sliding doors in tight parking spots, three rows "
                 "with easy access, and the most cargo room behind the seats. A three-row SUV is the choice if "
                 "you want all-wheel drive."]},
    {"id": "home.sleep.side",
     "domain": ["sleeping position", "sleeping positions", "sleep position", "sleep positions"],
     "items": ["side sleeping", "on your side", "side sleepers"],
     "with": ["position", "positions", "sleep", "sleeping"],
     "traits": ["best", "snoring", "snore", "apnea", "pregnancy", "pregnant", "reflux", "heartburn"],
     "answers": ["Sleeping on your side is the best position for most people: it keeps your airway open, which "
                 "helps with snoring and sleep apnea, and the left side eases heartburn and is recommended in "
                 "pregnancy. Back sleeping is also good for your spine."]},
]
