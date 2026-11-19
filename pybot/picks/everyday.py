"""Picks among apps and software, gadgets, cars, clothes, kitchen gear, flooring, food staples,
music, games, places to stay and school facts."""

_SEARCH = ["search engine", "search engines", "bing", "duckduckgo", "yahoo"]
_OS = ["operating system", "operating systems", "macos", "mac os"]
_EMAIL = ["email", "e-mail", "mail", "inbox"]
_NAV = ["navigation", "maps", "map", "gps", "directions"]
_RIDE = ["rideshare", "ride sharing", "ride-sharing", "ride", "rides", "lyft", "taxi", "taxis"]
_CARS = ["car", "cars", "brand", "brands", "make", "makes", "vehicle", "vehicles"]
_MACHINE = ["machine", "machines", "cardio", "gym", "treadmill", "bike"]
_HEADPHONES = ["headphone", "headphones", "earbuds", "earphones"]
_DOCS = ["word processor", "word processors", "microsoft word", "writing", "documents"]
_DOG = ["breed", "breeds", "dog", "dogs", "puppy", "puppies"]
_FABRIC = ["fabric", "fabrics", "material", "materials", "cotton", "clothes", "clothing", "wear", "workout"]
_SHOES = ["shoe", "shoes", "footwear", "boots", "loafers", "flats"]
_JEANS = ["jeans", "denim"]
_SUNGLASSES = ["sunglasses", "lens", "lenses", "shades"]
_JACKET = ["jacket", "jackets", "coat", "coats", "outerwear"]
_FLOOR = ["floor", "floors", "flooring"]
_PAINT = ["paint", "finish", "finishes", "sheen"]
_KNIFE = ["knife", "knives"]
_PAN = ["pan", "pans", "cookware", "skillet", "skillets", "pot", "pots"]
_CHEESE = ["cheese", "cheeses"]
_BREAD = ["bread", "breads", "loaf"]
_BREAKFAST = ["breakfast", "cereal", "cereals", "morning"]
_WINE = ["wine", "wines", "grape", "grapes"]
_ARTIST = ["artist", "artists", "singer", "singers", "band", "bands", "musician", "musicians", "group", "groups",
           "music", "album", "albums"]
_GAMES = ["game", "games", "video game", "video games", "gaming"]
_STAY = ["hotel", "hotels", "stay", "accommodation", "accommodations", "airbnb", "lodging", "rental", "rentals"]
_BODY = ["bone", "bones", "skeleton", "body", "organ", "organs"]
_ELEMENT = ["element", "elements", "gas", "gases", "periodic"]

PICKS = [
    {"id": "tech.search.google",
     "domain": ["search engine", "search engines"],
     "items": ["google"], "with": _SEARCH,
     "traits": ["popular", "biggest", "best"],
     "answers": ["Google is by far the most popular search engine, handling about 90% of searches worldwide. Bing "
                 "is a distant second, and DuckDuckGo is the pick if you want privacy."]},
    {"id": "tech.search.duckduckgo",
     "domain": ["search engine", "search engines"],
     "items": ["duckduckgo"], "with": _SEARCH,
     "traits": ["privacy", "private", "tracking", "safest"],
     "answers": ["DuckDuckGo is the best for privacy: it doesn't track your searches or build a profile on you, "
                 "and its results come largely from Bing."]},
    {"id": "tech.os.windows",
     "domain": ["operating system", "operating systems"],
     "items": ["windows"], "with": _OS,
     "traits": ["popular", "gaming", "game"],
     "answers": ["Windows is the most used desktop operating system, on about 70% of computers, and the best for "
                 "PC gaming, while Android is the most used of all, running on roughly 7 in 10 smartphones. "
                 "macOS is second on desktops."]},
    {"id": "tech.os.linux",
     "domain": ["operating system", "operating systems"],
     "items": ["linux"], "with": _OS,
     "traits": ["free", "cheapest", "server", "programming", "developer", "privacy"],
     "answers": ["Linux is the one for servers and programmers: it's free and open source, runs most of the world's "
                 "servers and every one of the fastest supercomputers, and Ubuntu or Linux Mint make an easy start "
                 "on a home PC."]},
    {"id": "tech.email.gmail",
     "domain": ["email provider", "email providers", "email service", "email services"],
     "items": ["gmail"], "with": _EMAIL,
     "traits": ["popular", "free", "best", "biggest"],
     "answers": ["Gmail is the most popular email service, with about 1.8 billion users, 15 GB of free storage "
                 "shared with Google Drive and strong spam filtering. Outlook is the main alternative, especially "
                 "at work."]},
    {"id": "tech.nav.waze",
     "domain": ["navigation app", "navigation apps", "map app", "map apps", "gps app", "gps apps"],
     "items": ["waze"], "with": _NAV,
     "traits": ["traffic", "police", "commute", "driving", "fastest"],
     "answers": ["Waze is the best for traffic: drivers report jams, crashes, hazards and speed traps in real time, "
                 "so it reroutes you around delays as they happen."]},
    {"id": "tech.nav.google_maps",
     "domain": ["navigation app", "navigation apps", "map app", "map apps", "gps app", "gps apps"],
     "items": ["google maps"], "with": _NAV,
     "traits": ["popular", "best", "walking", "transit", "offline", "travel"],
     "answers": ["Google Maps is the most popular and the best all-rounder, with driving, walking, cycling and "
                 "public transit directions, live traffic, and offline maps for trips without data."]},
    {"id": "tech.docs.google_docs",
     "domain": ["word processor", "word processors"],
     "items": ["google docs"], "with": _DOCS,
     "traits": ["free", "cheapest", "collaboration", "share", "sharing", "team", "group", "together"],
     "answers": ["Google Docs is the best free choice, and the best for working together: several people can edit "
                 "at once, every change saves automatically, and it runs in any browser."]},
    {"id": "tech.docs.word",
     "domain": ["word processor", "word processors"],
     "items": ["microsoft word", "word"], "with": ["google docs", "word processor",
                                                                            "word processors"],
     "traits": ["popular", "professional", "work", "office", "formatting"],
     "answers": ["Microsoft Word is the most widely used, the standard in offices and schools, with the most "
                 "formatting and layout tools; it comes with Microsoft 365, and a free web version covers the "
                 "basics."]},
    {"id": "tech.headphones.over_ear",
     "domain": ["headphones", "earbuds"],
     "items": ["over-ear", "over ear", "noise cancelling", "noise-cancelling",
                                                 "noise canceling", "noise-canceling"],
     "with": _HEADPHONES,
     "traits": ["travel", "flight", "plane", "office", "noise", "quiet", "comfortable", "best"],
     "answers": ["Over-ear noise-cancelling headphones are the best for flights and noisy offices: they block the "
                 "most sound and stay comfortable for hours. Sony's WH-1000XM line and Bose QuietComfort are the "
                 "usual favorites."]},
    {"id": "tech.headphones.earbuds",
     "domain": ["headphones", "earbuds"],
     "items": ["earbuds", "wireless earbuds", "in-ear"], "with": _HEADPHONES,
     "traits": ["gym", "workout", "running", "portable", "lightest", "sport", "exercise"],
     "answers": ["Wireless earbuds are the best for workouts: light, with no cable to snag, and sport models with "
                 "ear hooks or wing tips stay put and resist sweat."]},

    {"id": "transport.ride.uber",
     "domain": ["rideshare", "ride sharing", "rideshare app", "rideshare apps"],
     "items": ["uber"], "with": _RIDE,
     "traits": ["biggest", "popular"],
     "answers": ["Uber is the biggest, operating in about 70 countries and delivering food through Uber Eats too; "
                 "Lyft is the main US alternative and is sometimes cheaper for the same ride."]},
    {"id": "transport.car.toyota",
     "domain": ["car brand", "car brands", "reliable car", "reliable cars"],
     "items": ["toyota"], "with": _CARS,
     "traits": ["reliable", "reliability", "popular", "durable", "biggest", "longest"],
     "answers": ["Toyota is the usual pick for reliability and the world's best-selling carmaker, and its luxury "
                 "brand Lexus sits near the top of reliability surveys too; Honda and Mazda are close behind."]},
    {"id": "transport.ev.model_y",
     "domain": ["electric car", "electric cars"],
     "items": ["model y", "tesla"], "with": ["electric", "ev", "evs"],
     "traits": ["popular"],
     "answers": ["The Tesla Model Y is the best-selling electric car in the world, and in 2023 it was even the "
                 "best-selling car of any kind, thanks to its range, space and Tesla's charging network."]},
    {"id": "fitness.machine.rower",
     "domain": ["cardio machine", "cardio machines", "gym machine", "gym machines", "exercise machine",
                "exercise machines"],
     "items": ["rowing machine", "rower", "rowing"], "with": _MACHINE,
     "traits": ["muscle", "body", "full"],
     "answers": ["A rowing machine works the most muscles, about 85% of your body: legs, core, back and arms in "
                 "every stroke, so it burns plenty of calories with little impact."]},
    {"id": "fitness.machine.elliptical",
     "domain": ["cardio machine", "cardio machines", "gym machine", "gym machines", "exercise machine",
                "exercise machines"],
     "items": ["elliptical", "ellipticals", "cross trainer"], "with": _MACHINE,
     "traits": ["joint", "knee", "impact", "gentlest", "back", "injury", "senior"],
     "answers": ["The elliptical is the easiest on your joints: your feet never leave the pedals, so there's no "
                 "impact, and the moving handles add an upper-body workout."]},

    {"id": "pets.dog.poodle",
     "domain": ["dog breed", "dog breeds", "breeds of dog", "breeds of dogs", "breed of dog"],
     "items": ["poodle", "poodles"], "with": _DOG,
     "traits": ["allergy", "allergic", "hypoallergenic", "shedding", "shed"],
     "answers": ["The Poodle is the top pick for allergies: its tight curly coat sheds very little, so less dander "
                 "ends up around the house, and it comes in toy, miniature and standard sizes."]},

    {"id": "fashion.fabric.synthetic",
     "domain": ["fabric", "fabrics"],
     "items": ["polyester", "nylon", "spandex"], "with": _FABRIC,
     "traits": ["workout", "gym", "running", "sport", "exercise", "sweat", "durable"],
     "answers": ["Polyester and nylon blends are the best for workouts: they wick sweat away and dry fast, while "
                 "cotton soaks it up and stays heavy."]},
    {"id": "fashion.shoes.sneakers", "items": ["sneakers", "sneaker", "trainers"], "with": _SHOES,
     "traits": ["comfortable", "walking", "travel", "everyday", "standing"],
     "answers": ["Sneakers are the most comfortable for all-day wear and walking: cushioned soles and arch support "
                 "beat flats, loafers or boots on long days, and clean white leather pairs dress up well."]},
    {"id": "fashion.jeans.straight",
     "domain": ["jeans"],
     "items": ["straight leg", "straight-leg", "straight"], "with": _JEANS,
     "traits": ["versatile", "popular", "flattering", "best", "classic"],
     "answers": ["Straight-leg jeans are the most versatile: they suit most body types, work with sneakers, boots "
                 "or loafers, and never really go out of style."]},
    {"id": "fashion.sunglasses.polarized",
     "domain": ["sunglasses"],
     "items": ["polarized", "polarised"], "with": _SUNGLASSES,
     "traits": ["driving", "drive", "fishing", "water", "beach", "glare", "best", "snow"],
     "answers": ["Polarized lenses are the best for driving and anything near water: they cut the glare that "
                 "bounces off roads, snow and waves, and most good sunglasses offer them."]},
    {"id": "fashion.jacket.down",
     "domain": ["jacket", "jackets", "coat", "coats"],
     "items": ["down jacket", "down jackets", "down coat", "puffer", "puffers",
                                            "parka", "parkas"],
     "with": _JACKET,
     "traits": ["warmest", "winter", "cold", "snow", "freezing"],
     "answers": ["A down jacket or parka is the warmest: down traps the most heat for its weight. For wet weather "
                 "choose a synthetic fill or a waterproof shell, since down loses warmth when soaked."]},
    {"id": "fashion.jacket.shell",
     "domain": ["jacket", "jackets", "coat", "coats"],
     "items": ["rain jacket", "rain jackets", "raincoat", "raincoats", "shell",
                                             "gore-tex", "gore tex"],
     "with": _JACKET,
     "traits": ["rain", "wet", "waterproof", "hiking", "storm"],
     "answers": ["A waterproof shell with Gore-Tex or a similar membrane is the best for rain: it keeps water out "
                 "but lets sweat escape, and it packs small for hiking and travel."]},

    {"id": "home.floor.vinyl",
     "domain": ["flooring", "types of floor", "types of floors", "floor types"],
     "items": ["vinyl", "luxury vinyl", "lvp", "vinyl plank"], "with": _FLOOR,
     "traits": ["durable", "waterproof", "pet", "dog", "kid", "child", "cheapest", "kitchen", "bathroom",
                "practical"],
     "answers": ["Luxury vinyl plank is the most practical: it's waterproof, scratch-resistant, cheaper than "
                 "hardwood and easy to install, which makes it a favorite with pets and kids."]},
    {"id": "home.paint.semi_gloss",
     "domain": ["paint finish", "paint finishes", "sheen"],
     "items": ["semi-gloss", "semi gloss"], "with": _PAINT,
     "traits": ["bathroom", "kitchen", "trim", "durable", "washable", "moisture", "door", "doors"],
     "answers": ["Semi-gloss is the best for bathrooms, kitchens and trim: its shine resists moisture and wipes "
                 "clean easily. Eggshell or satin suits living rooms and bedrooms."]},
    {"id": "home.knife.chef",
     "domain": ["kitchen knife", "kitchen knives", "knives"],
     "items": ["chef's knife", "chef knife", "chefs knife"], "with": _KNIFE,
     "traits": ["versatile", "best", "easiest", "important", "useful"],
     "answers": ["A chef's knife is the one to get first: an 8-inch (20 cm) blade handles most chopping, slicing "
                 "and dicing, and with a paring knife and a serrated bread knife you have nearly every job "
                 "covered."]},
    {"id": "home.pan.nonstick",
     "domain": ["pan", "pans", "cookware", "skillet", "skillets"],
     "items": ["nonstick", "non-stick", "non stick"], "with": _PAN,
     "traits": ["easiest", "egg", "pancake", "clean", "omelet", "omelette"],
     "answers": ["Nonstick is the easiest, especially for eggs and pancakes: food slides right off and cleanup "
                 "takes seconds. Keep it on low to medium heat and use wooden or silicone utensils so the coating "
                 "lasts."]},
    {"id": "home.pan.cast_iron",
     "domain": ["pan", "pans", "cookware", "skillet", "skillets"],
     "items": ["cast iron", "cast-iron"], "with": _PAN,
     "traits": ["durable", "searing", "sear", "steak", "oven", "longest", "heaviest"],
     "answers": ["Cast iron is the most durable and the best for searing: it holds heat for a deep crust on steaks, "
                 "goes from stove to oven, and lasts generations if you keep it seasoned."]},

    {"id": "food.cheese.mozzarella",
     "domain": ["cheese", "cheeses"],
     "items": ["mozzarella"], "with": _CHEESE,
     "traits": ["popular"],
     "answers": ["Mozzarella is the most eaten cheese in the US, mostly thanks to pizza, with cheddar a close "
                 "second; in the UK cheddar is the favorite."]},
    {"id": "food.bread.whole_grain",
     "domain": ["bread", "breads"],
     "items": ["whole grain", "whole-grain", "whole wheat", "wholemeal",
                                               "sprouted"],
     "with": _BREAD,
     "traits": ["healthiest", "fiber"],
     "answers": ["Whole grain bread is the healthiest everyday pick, with more fiber, protein and minerals than "
                 "white bread; sprouted-grain and rye breads are even gentler on blood sugar."]},
    {"id": "food.breakfast.oatmeal",
     "domain": ["breakfast", "cereal", "cereals"],
     "items": ["oatmeal", "oats", "porridge"], "with": _BREAKFAST,
     "traits": ["healthiest", "filling", "fiber"],
     "answers": ["Oatmeal is the healthiest: its soluble fiber keeps you full and helps lower cholesterol, "
                 "especially plain rolled or steel-cut oats topped with fruit and nuts."]},
    {"id": "food.wine.cabernet",
     "domain": ["wine", "wines"],
     "items": ["cabernet sauvignon", "cabernet"], "with": _WINE,
     "traits": ["popular"],
     "answers": ["Cabernet Sauvignon is the most popular red and the world's most planted wine grape, with bold "
                 "blackcurrant flavors; Chardonnay is its counterpart among whites."]},

    {"id": "music.artist.bob_marley",
     "domain": ["reggae"],
     "items": ["bob marley"], "with": _ARTIST + ["reggae"],
     "traits": ["popular", "best", "biggest", "influential"],
     "answers": ["Bob Marley is the most famous reggae artist by far: songs like One Love, Redemption Song and "
                 "Three Little Birds took reggae worldwide, and Legend is the best-selling reggae album ever."]},
    {"id": "music.artist.beatles",
     "domain": ["rock band", "rock bands", "classic rock"],
     "items": ["the beatles", "beatles"], "with": _ARTIST + ["rock"],
     "traits": ["popular", "best", "biggest", "influential"],
     "answers": ["The Beatles are the biggest and most influential band of all time, with an estimated 600 million "
                 "records sold, and albums like Abbey Road and Sgt. Pepper's still top best-of lists."]},
    {"id": "music.artist.miles_davis",
     "domain": ["jazz"],
     "items": ["miles davis", "kind of blue"], "with": _ARTIST + ["jazz"],
     "traits": ["popular", "best", "easiest", "start"],
     "answers": ["For a first listen, Miles Davis's Kind of Blue is the classic: it's the best-selling jazz album "
                 "of all time and easy to love even if jazz is new to you."]},
    {"id": "games.video.minecraft",
     "domain": ["video game", "video games"],
     "items": ["minecraft"], "with": _GAMES,
     "traits": ["popular", "kid", "child", "creative", "family"],
     "answers": ["Minecraft is the best-selling video game of all time, with more than 300 million copies sold, "
                 "and it's a favorite with kids for building and exploring together."]},

    {"id": "travel.stay.hostel",
     "domain": ["accommodation", "accommodations", "where to stay", "place to stay", "places to stay",
                "lodging"],
     "items": ["hostel", "hostels"], "with": _STAY,
     "traits": ["cheapest", "solo", "social", "backpacking", "budget"],
     "answers": ["Hostels are the cheapest, often $15 to $40 a night for a dorm bed, and the most social, so they "
                 "suit solo travelers and backpackers; many also have private rooms."]},
    {"id": "travel.stay.rental",
     "domain": ["accommodation", "accommodations", "where to stay", "place to stay", "places to stay",
                "lodging"],
     "items": ["vacation rental", "vacation rentals", "airbnb", "vrbo"], "with": _STAY,
     "traits": ["family", "group", "kitchen", "kid", "child", "space", "longer"],
     "answers": ["A vacation rental like Airbnb or Vrbo is the best for families and groups: you get more space, a "
                 "kitchen and often a washing machine, usually for less than two hotel rooms."]},

    {"id": "school.body.femur",
     "domain": ["bone", "bones"],
     "items": ["femur", "thigh bone", "thighbone"], "with": _BODY,
     "traits": ["longest", "strongest", "biggest"],
     "answers": ["The femur, or thigh bone, is the longest and strongest bone in the body, about a quarter of your "
                 "height; the smallest is the stapes in the middle ear, about 3 mm long."]},
    {"id": "school.body.skin",
     "domain": ["organ", "organs"],
     "items": ["skin"], "with": ["organ", "organs"],
     "traits": ["biggest", "heaviest"],
     "answers": ["The skin is the body's largest organ, about 2 square meters and several kilograms in an adult; "
                 "inside the body, the liver is the largest, at about 1.5 kg."]},
    {"id": "school.element.hydrogen",
     "domain": ["element", "elements"],
     "items": ["hydrogen"], "with": _ELEMENT,
     "traits": ["lightest", "popular", "abundant", "smallest"],
     "answers": ["Hydrogen is the lightest and most common element in the universe, making up about three-quarters "
                 "of all normal matter; in Earth's crust, oxygen is the most abundant."]},
]
