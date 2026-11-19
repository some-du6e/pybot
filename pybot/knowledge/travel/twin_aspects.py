"""Other aspects of the everyday travel topics, found by asking the dev topics another way: what food,
drink and shopping you can bring home through customs, the duty-free allowance, where to stay in New
York, the Great Migration, haggling in markets, keeping valuables safe at the beach, transit at night,
New York's observation decks, flying a drone abroad, a day at a silent retreat, finding hidden gems,
where to do adventure sports, Disney World or Universal, and the Paris Museum Pass."""

import re


def _text(turn):
    return " %s " % re.sub(r"[^a-z0-9' ]+", " ", turn.text)


def _has(turn, words):
    text = _text(turn)
    return any((" %s " % w) in text for w in words)


FOOD = ["food", "foods", "snack", "snacks", "candy", "candies", "chocolate", "chocolates", "kit kat", "kit kats",
        "cheese", "cheeses", "meat", "meats", "sausage", "sausages", "salami", "ham", "jamon", "prosciutto",
        "jerky", "fruit", "fruits", "vegetables", "seeds", "spices", "spice", "tea", "matcha", "coffee", "honey",
        "sweets", "cookies", "biscuits", "noodles", "ramen", "mochi", "olive oil", "jam", "caviar", "pastries",
        "dried fruit", "nuts", "baked goods", "manchego", "parmesan", "parmigiano", "brie", "camembert", "gouda"]
ALCOHOL = ["wine", "wines", "alcohol", "liquor", "whisky", "whiskey", "sake", "beer", "beers", "spirits", "rum",
           "tequila", "vodka", "gin", "champagne", "limoncello", "bottles of"]
HOME_BOUND = ["customs", "declare", "declaring", "border", "bring back", "bringing back", "bring home",
              "bringing home", "take home", "taking home", "take back home", "carry back", "fly home with",
              "back home with", "into the united states", "into the uk", "into canada", "into australia",
              "into the country", "through customs", "past customs", "to the us", "into the us", "back to the us",
              "back to the states", "back to canada", "back to the uk", "back to australia",
              # "Can I bring French cheese back to the U.S.?": the object splits "bring ... back", and
              # normalize reads "U.S." as "you s".
              "back to the you s", "into the you s", "to the you s", "bring it back", "bring them back",
              "bring some back", "bring any back", "bring a bottle back", "bring a few back"]
ABROAD = ["customs", "abroad", "overseas", "international", "another country", "border", "trip", "travel",
          "traveling", "travelling", "vacation", "holiday", "flight", "flying", "airport", "souvenir", "souvenirs",
          "japan", "france", "italy", "mexico", "spain", "germany", "china", "korea", "thailand", "india",
          "greece", "portugal", "england", "europe", "asia", "canada", "australia", "duty", "paris", "tokyo",
          "rome", "london", "scotland", "ireland", "peru", "turkey", "morocco", "vietnam",
          "japanese", "french", "italian", "mexican", "spanish", "german", "chinese", "korean", "thai", "indian",
          "greek", "portuguese", "british", "european", "scottish", "irish", "peruvian", "turkish", "moroccan",
          "vietnamese", "swiss", "belgian", "dutch"]


def _customs_food(turn, ctx):
    parts = ["Packaged, shop-bought snacks are usually fine: candy, chocolate, cookies, tea, coffee, spices and "
             "sealed sauces get through most customs checks as long as you declare them. Meat (including jerky, "
             "sausages and many noodle or soup packets made with meat stock), fresh fruit and vegetables, seeds and "
             "plants are usually banned."]
    if _has(turn, ["cheese", "cheeses"]):
        parts.append("Solid cheeses, hard or semi-soft like Parmesan, Comté or brie, are allowed into the US if you "
                     "declare them; cheese packed in liquid, like feta in brine, is not.")
    if _has(turn, ALCOHOL):
        parts.append("For drinks, each US adult gets 1 liter of alcohol duty-free and can bring more for a small "
                     "duty, so pack the bottles in your checked bag.")
    else:
        parts.append("Always tick the food box on the customs form: in the US, Australia and New Zealand undeclared "
                     "food can mean a fine even when it would have been allowed.")
    return " ".join(parts)


_NO_HAGGLE = (["japan", "japanese", "tokyo", "kyoto", "osaka"], "Japan")
_NO_HAGGLE_SG = (["singapore"], "Singapore")


def _haggling(turn, ctx):
    for words, place in (_NO_HAGGLE, _NO_HAGGLE_SG):
        if _has(turn, words):
            return ("Not really: prices in %s are fixed almost everywhere, even at markets and stalls, and haggling "
                    "can come across as rude. The exceptions are flea markets and antique fairs, where politely "
                    "asking for a small discount on a bigger buy is fine." % place)
    return ("Yes, in the souks of Marrakech and most markets in Morocco, Egypt, Turkey, India, Southeast Asia and Latin "
            "America, haggling is expected. Decide what the item is worth to you first, let the seller name a price, "
            "counter at about a third to half of it, and settle somewhere around half to two-thirds, smiling the "
            "whole time. Walking away politely often brings the best offer; fixed-price shops and malls don't haggle.")


_NYC = ["nyc", "new york", "manhattan", "brooklyn", "queens"]
_LONDON = ["london", "the tube", "tube", "underground"]


def _night_transit(turn, ctx):
    if _has(turn, _NYC):
        return ("Generally yes: the subway runs 24/7 and plenty of people ride it late. Wait in the marked Off-Hours "
                "Waiting Area near the station booth, ride in the conductor's car in the middle of the train or "
                "another busy car, and keep your phone and bag close near the doors. After midnight trains thin out "
                "to about every 20 minutes, so a cab or rideshare is easier for long or unfamiliar trips.")
    if _has(turn, _LONDON):
        return ("Yes, it's generally safe: the Night Tube runs all night on Fridays and Saturdays on the Victoria, "
                "Jubilee, Central, Northern and Piccadilly lines, and night buses cover the rest. Sit in a carriage "
                "with other people, keep your phone out of sight near the doors, and only take licensed black cabs "
                "or booked minicabs, never one that offers you a ride on the street.")
    return ("In most big cities, yes, if you're sensible: stick to busy stations and well-lit platforms, sit near the "
            "driver or in a car with other people, keep your phone and bag close near the doors, and move if "
            "someone makes you uneasy. Check when the last train runs, since service thins out after midnight, and "
            "take a licensed taxi or rideshare for the last stretch if the streets near your stop are empty.")


def _drones(turn, ctx):
    if _has(turn, ["japan", "japanese", "tokyo", "kyoto", "osaka"]):
        return ("Yes, but carefully: in Japan any drone of 100 g or more must be registered with the Civil Aviation "
                "Bureau and carry Remote ID, and without a permit you can't fly over the densely built areas that "
                "cover most of Tokyo, Kyoto and Osaka, near airports, above 150 m, at night or out of your sight. "
                "Many temples, gardens and parks ban drones outright, so a sub-100 g drone in the countryside is "
                "the easy route.")
    if _has(turn, ["national park", "national parks", "yellowstone", "yosemite", "grand canyon", "zion",
                   "glacier national park", "acadia", "the smokies", "smoky mountains"]):
        return ("Not in US national parks: launching, landing or flying a drone is banned in all of them, from "
                "Yellowstone to the Grand Canyon, with fines up to $5,000. Many state parks allow drones in set "
                "areas, and elsewhere recreational flyers must pass the free FAA TRUST test, register drones over "
                "250 g and stay under 400 feet.")
    return ("Check that country's drone rules before you pack it: most require registering drones of 250 g or more "
            "(100 g in Japan), and ban flying near airports, over crowds and above about 120 m (400 ft), while many "
            "parks and heritage sites ban drones outright, including every US national park. Morocco and Egypt can "
            "confiscate one at customs, and spare drone batteries must go in your carry-on.")


_ADVENTURE = (
    (["bungee", "bungees", "bungy"],
     "Queenstown, New Zealand is the classic: commercial bungee began at its 43 m Kawarau Bridge in 1988, and the "
     "Nevis jump nearby drops 134 m. Other famous jumps are the 216 m Bloukrans Bridge in South Africa, the Victoria "
     "Falls Bridge (111 m) between Zambia and Zimbabwe, the 220 m Verzasca Dam in Switzerland, made famous by "
     "GoldenEye, and the Macau Tower at 233 m, the highest commercial jump."),
    (["skydive", "skydiving", "sky diving", "skydiver", "parachute jump", "tandem jump"],
     "Some of the most scenic tandem skydives are over the lakes and peaks of Queenstown and Wanaka in New Zealand, "
     "the Swiss Alps at Interlaken, the beaches of Mission Beach in Australia, the North Shore of Oahu and Palm "
     "Jumeirah in Dubai. A tandem jump needs no experience, usually costs about $250 to $500, and leaves the plane "
     "at 3,000 to 4,500 m (10,000 to 15,000 ft)."),
    (["paraglide", "paragliding", "paraglider", "paramotor"],
     "Top paragliding spots are Ölüdeniz in Turkey, launching from Babadağ above the Blue Lagoon, Interlaken in "
     "Switzerland, Pokhara in Nepal over Phewa Lake, Bir Billing in India, Medellín in Colombia and Chamonix under "
     "Mont Blanc. Tandem flights with a pilot need no experience and usually last 15 to 45 minutes."),
    (["rafting", "white water", "whitewater"],
     "Famous whitewater runs include the Zambezi below Victoria Falls, the Futaleufú in Chilean Patagonia, the "
     "Colorado River through the Grand Canyon, the Pacuare in Costa Rica and the Shotover and Kawarau near "
     "Queenstown. First-timers should pick Class II to III trips; Class IV and V rapids want some experience or a "
     "very strong guide."),
    (["zipline", "ziplines", "ziplining", "zip line", "zip lines", "zip lining", "zip-line", "canopy tour"],
     "Costa Rica is the zip-line capital, with canopy tours over the cloud forest in Monteverde and near the Arenal "
     "volcano. Other famous lines are Zip World Velocity in Wales, among the fastest in the world, Toro Verde's "
     "huge Monster line in Puerto Rico, and the Flight of the Gibbon through the jungle near Chiang Mai in Thailand."),
    (["canyoning", "canyoneering"],
     "Classic canyoning spots are Interlaken in Switzerland, the Sierra de Guara in Spain, the island of Madeira, "
     "the Blue Mountains near Sydney, Costa Rica and Dalat in Vietnam. Guided beginner trips mix sliding down "
     "natural rock chutes, jumping into pools and abseiling down waterfalls, with wetsuits and helmets provided."),
)


def _adventure(turn, ctx):
    for words, answer in _ADVENTURE:
        if _has(turn, words):
            return answer
    return _ADVENTURE[0][1]


ENTRIES = [
    {"id": "travel.customs.food_home",
     "any": HOME_BOUND,
     "also": [FOOD, ABROAD],
     "not": ["take home pay", "takeout", "take out", "leftover", "leftovers", "doggy bag", "grocery store",
             "supermarket", "restaurant", "lunch", "school", "dog", "dogs", "cat", "cats", "pet", "pets"],
     "answers": [_customs_food],
     "ask": "",
     "weight": 0.05},
    {"id": "travel.customs.alcohol_home",
     "any": HOME_BOUND + ["how much wine", "how much alcohol", "how much liquor", "how many bottles",
                          "bottles of wine", "bring wine", "bring alcohol", "bring back wine", "bring back alcohol",
                          "bring home wine"],
     "also": [ALCOHOL, ABROAD],
     "not": FOOD + ["take home pay", "restaurant", "bar", "party", "drunk", "hangover"],
     "answers": ["In the US each adult 21 or older can bring back 1 liter of alcohol duty-free, and more is fine for "
                 "personal use with a small duty and tax of a few dollars a bottle, though a few states cap it. "
                 "Coming into the UK from abroad you can bring 18 liters of still wine, 42 liters of beer and 4 "
                 "liters of spirits. Pack bottles in your checked bag wrapped in clothes or a wine sleeve, since "
                 "carry-on liquids over 100 ml are taken at security."],
     "ask": "",
     "weight": 0.05},
    {"id": "travel.customs.duty_free_allowance",
     "any": ["duty free allowance", "duty-free allowance", "customs allowance", "personal exemption", "pay duty",
             "pay customs", "customs duty", "customs duties", "import duty", "import tax", "pay tax on",
             "duty on", "how much can i bring", "how much stuff can i bring", "how much can we bring",
             "how much am i allowed to bring", "limit on what", "duty free limit", "customs limit"],
     "also": [["customs", "duty", "duties", "declare", "declaring", "allowance", "exemption", "border", "back home",
               "bring back", "bringing back", "abroad", "overseas", "trip", "souvenirs", "souvenir", "shopping",
               "bought", "purchases", "goods", "country", "international"]],
     "not": FOOD + ALCOHOL + ["package", "parcel", "order", "ordered", "ship", "shipping", "shipped", "online",
                              "car", "business", "import business", "resell", "selling"],
     "answers": ["Returning US residents can bring back $800 worth of goods each duty-free after 48 hours abroad ($200 "
                 "for shorter trips), and a family can pool theirs on one declaration; the next $1,000 is charged a "
                 "flat 3%. The UK allows £390 of goods, the EU €430 when you arrive by air or sea, Canada CAD 800 "
                 "after 48 hours and Australia AUD 900. Declare everything and keep the receipts handy."],
     "ask": ""},
    {"id": "travel.nyc.where_to_stay",
     "any": ["manhattan or brooklyn", "brooklyn or manhattan", "manhattan or queens", "queens or manhattan",
             "stay in brooklyn", "stay in queens", "stay in manhattan", "where to stay in", "where should i stay",
             "where should we stay", "best area to stay", "best neighborhood to stay", "best neighbourhood to stay",
             "best part of town to stay", "which area to stay", "which neighborhood to stay", "what area to stay",
             "what neighborhood to stay", "good area to stay", "good neighborhood to stay", "best place to stay",
             "best places to stay"],
     "also": [["new york", "nyc", "manhattan", "brooklyn", "queens", "new york city"]],
     "not": ["hostel", "hostels", "airport", "jfk", "laguardia", "newark", "upstate", "long island",
             "move to", "moving to", "live in", "living in", "apartment", "rent an apartment", "buffalo",
             "rochester", "albany"],
     "answers": ["For a first trip, stay in Manhattan: Midtown puts Times Square, Broadway, the Empire State Building "
                 "and Central Park within walking distance, while the Village, the Lower East Side or the Financial "
                 "District feel more local and are still central. Brooklyn, around Williamsburg, DUMBO or Downtown "
                 "Brooklyn, is often cheaper, with great food and skyline views, and 15 to 30 minutes from Midtown "
                 "by subway; Long Island City in Queens is a stop or two away and good value."],
     "ask": "",
     "weight": 0.05},
    {"id": "travel.safari.great_migration",
     "any": ["great migration", "wildebeest migration", "migration", "river crossing", "river crossings",
             "calving season", "mara river crossing"],
     "also": [["serengeti", "maasai mara", "masai mara", "kenya", "tanzania", "wildebeest", "safari", "safaris",
               "east africa", "great migration"],
              ["when", "best time", "time of year", "month", "months", "season", "see", "watch", "witness", "visit",
               "go", "trip", "book", "where", "happen", "happens"]],
     "not": ["bird", "birds", "monarch", "butterfly", "butterflies", "whale", "whales", "salmon", "caribou", "geese",
             "turtle", "turtles", "homework", "why do", "why does", "how far"],
     "answers": ["The Great Migration is a year-round loop of about 1.5 million wildebeest, with zebras and gazelles, "
                 "between Tanzania's Serengeti and Kenya's Maasai Mara. In Kenya it peaks from July to October, when "
                 "the herds reach the Mara and make the famous Mara River crossings, best in August and September. "
                 "In Tanzania, January to March brings calving in the southern Serengeti, with big cats close "
                 "behind, and June to July the Grumeti River crossings."],
     "ask": ""},
    {"id": "travel.markets.haggling",
     "any": ["haggle", "haggling", "haggled", "bargaining", "barter", "bartering", "bargain down", "bargain with",
             "negotiate the price", "negotiate prices", "negotiating prices", "negotiate on price",
             "talk the price down", "talk them down", "how much to offer", "first price they"],
     "also": [["market", "markets", "souk", "souks", "souq", "souqs", "bazaar", "bazaars", "vendor", "vendors",
               "seller", "sellers", "stall", "stalls", "street", "shopkeeper", "shopkeepers", "medina",
               "marrakech", "morocco", "egypt", "cairo", "istanbul", "turkey", "india", "bangkok", "thailand",
               "vietnam", "bali", "mexico", "peru", "china", "beijing", "japan", "singapore", "abroad",
               "overseas", "trip", "travel", "traveling", "vacation", "holiday", "tourist", "tourists",
               "souvenir", "souvenirs", "tuk tuk", "rickshaw"]],
     "not": ["flea market", "flea markets", "garage sale", "yard sale", "estate sale", "car", "cars", "dealer",
             "dealership", "salary", "raise", "rent", "landlord", "house", "job", "offer letter", "contract",
             "bill", "bills", "phone plan", "internet", "cable", "hospital", "medical", "stock market",
             "housing market", "job market", "farmers market", "farmers markets", "farmer's market", "craft fair",
             "craft fairs"],
     "answers": [_haggling],
     "ask": ""},
    {"id": "travel.beach.valuables",
     "any": ["valuables", "my phone", "our phones", "phones", "phone", "wallet", "wallets", "keys", "car key",
             "car keys", "cash", "passport", "passports", "belongings", "our stuff", "my stuff", "our things",
             "my things", "my bag", "our bags"],
     "also": [["beach", "beaches", "swim", "swimming", "in the water", "go in the water", "ocean", "the sea",
               "surfing", "snorkeling", "snorkelling", "lake", "pool"],
              ["safe", "safely", "secure", "stolen", "steal", "stealing", "theft", "thief", "thieves", "protect",
               "unattended", "lock", "locker", "hide", "hiding", "keep an eye", "watch my", "watch our"]],
     "not": ["overheat", "overheating", "heat", "hot", "charge", "charging", "battery", "sand in", "underwater",
             "thunderstorm", "lightning", "storm",
             "photos", "pictures", "dropped", "fell in", "wet", "water damage", "rice", "pool party", "kids", "child",
             "children", "toddler", "dog"],
     "answers": ["Bring only what you need, a phone, one card and a key, and leave passports and spare cash in the "
                 "hotel safe. Take them into the water in a waterproof pouch on a lanyard, or swim in turns so "
                 "someone always watches the bag; a small lockable beach safe that clips to your chair, a decoy "
                 "hiding spot like an empty sunscreen bottle, or a beach locker helps too. Never leave anything in "
                 "sight in a parked car."],
     "ask": ""},
    {"id": "travel.transit.night_safety",
     "any": ["late at night", "at night", "night", "nighttime", "after dark", "late night", "after midnight",
             "night bus", "night buses", "night tube", "alone at night", "late in the evening"],
     "also": [["subway", "subways", "metro", "the tube", "tube", "underground", "train", "trains", "bus", "buses",
               "public transit", "public transport", "public transportation", "mrt", "light rail", "tram", "trams",
               "el train"],
              ["safe", "safety", "dangerous", "unsafe", "sketchy", "worried", "nervous", "scared", "risky",
               "careful"]],
     "not": ["sleeper", "overnight train", "night train", "night trains", "red eye", "flight", "flights", "drive",
             "driving", "car", "bike", "biking", "cycling", "sleep", "sleeping", "delayed", "delay", "running late",
             "pregnant", "pregnancy", "trimester", "baby", "newborn", "dog", "dogs", "puppy", "cat"],
     "answers": [_night_transit],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.nyc.observation_decks",
     "any": ["top of the rock", "empire state building", "empire state", "one world observatory",
             "summit one vanderbilt", "edge at hudson yards", "edge observation deck", "observation deck",
             "observation decks", "observatory", "observatories"],
     "also": [["new york", "nyc", "manhattan", "top of the rock", "empire state", "edge", "summit", "one world"],
              ["view", "views", "better", "best", "which", "worth", "sunset", "skyline", "go up", "deck", "decks"]],
     "not": ["history", "built", "how tall", "how many floors", "who built", "when was", "architect", "architecture",
             "lights tonight", "color", "colors", "king kong", "telescope", "planetarium", "stars", "astronomy"],
     "answers": ["For the view itself, Top of the Rock usually wins: the Empire State Building sits right in your "
                 "skyline and you look straight up Central Park. The Empire State's open-air 86th floor has the "
                 "history and the classic feel, while Summit One Vanderbilt, with its mirrored rooms, and Edge at "
                 "Hudson Yards, with a glass floor and outdoor ledge, are the newer, more playful picks. Book a slot "
                 "about 30 minutes before sunset to see the city by day, at dusk and lit up."],
     "ask": ""},
    {"id": "travel.drones.abroad",
     "any": ["drone", "drones", "dji", "mavic", "fly a drone", "fly my drone", "fly drones", "flying a drone",
             "flying my drone", "bring a drone", "bring my drone", "take my drone", "take a drone", "drone rules",
             "drone laws", "drone in"],
     "also": [["fly", "flying", "bring", "take", "pack", "allowed", "legal", "illegal", "rules", "permit",
               "permits", "register", "registration", "license", "licence", "ban", "banned"],
              ["trip", "travel", "traveling", "travelling", "vacation", "holiday", "abroad", "japan", "iceland",
               "bali", "italy", "france", "national park", "national parks", "country", "countries", "overseas",
               "europe", "mexico", "thailand", "hawaii", "england", "scotland", "greece", "spain", "portugal",
               "canada", "australia", "new zealand", "costa rica", "morocco", "egypt", "film my trip", "yellowstone",
               "yosemite", "grand canyon", "zion"]],
     "not": ["buy", "best drone", "which drone", "recommend", "beginner drone", "delivery", "military", "war",
             "bees", "bee", "music", "drone note"],
     "answers": [_drones],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.retreat.silent_day",
     "any": ["silent retreat", "silent retreats", "silent meditation", "meditation retreat", "meditation retreats",
             "vipassana", "silence retreat"],
     "also": [["what happens", "happen", "happens", "like", "day", "days", "schedule", "routine", "rules", "do all day",
               "talk", "talking", "phone", "phones", "eat", "food", "typical", "allowed"]],
     "not": ["military", "glacier", "ice", "retreated", "army"],
     "answers": ["Most silent retreats run 3 to 10 days in 'noble silence': no talking, phones, reading or writing, "
                 "often no eye contact, though you can always speak to the teacher or staff about a problem. A "
                 "typical day starts around 4:30 or 5 am and alternates 45- to 60-minute sitting and walking "
                 "meditations with simple vegetarian meals, rest and an evening talk. The first days are the "
                 "hardest, then the mind usually settles; Vipassana centers (dhamma.org) run free 10-day courses."],
     "ask": ""},
    {"id": "travel.hidden_gems.how_to_find",
     "any": ["hidden gem", "hidden gems", "off the beaten path", "off the beaten track", "where locals go",
             "non touristy", "not touristy", "less touristy", "tourist trap", "tourist traps", "away from the crowds",
             "away from tourists", "like a local", "local spots", "local favorites"],
     "also": [["how do i", "how can i", "how to", "how do you", "how do we", "best way", "tips for finding",
               "tips on finding", "any tips"]],
     "not": ["restaurant", "restaurants", "eat", "eating", "food", "dinner", "lunch", "breakfast", "bar", "bars",
             "cafe", "coffee", "souvenir", "souvenirs", "handmade", "suggest", "suggestion", "suggestions",
             "recommend", "recommendation", "recommendations", "destination", "destinations", "where should",
             "where to go", "any ideas", "ideas", "vacation spot", "getaway"],
     "answers": ["Ask the people who live there: your host, a barista, a bartender or the owner of a small shop will "
                 "happily name their favorite spots. Search Google Maps for places rated highly in the local "
                 "language, walk a few streets past the main sights, check the city's subreddit and local blogs or "
                 "event listings, and take a free walking tour on day one, since guides love giving tips. Traveling "
                 "in the shoulder season and heading out early keeps the crowds away too."],
     "ask": ""},
    {"id": "travel.adventure.where_to",
     "any": ["bungee", "bungees", "bungy", "skydive", "skydiving", "sky diving", "tandem jump", "paraglide",
             "paragliding", "paramotor", "white water rafting", "whitewater rafting", "rafting", "zipline",
             "ziplines", "ziplining", "zip line", "zip lines", "zip lining", "canopy tour", "canyoning",
             "canyoneering"],
     "also": [["where", "best place", "best places", "best spot", "best spots", "best destination",
               "best destinations", "best country", "best countries", "top places", "top spots", "recommend",
               "famous", "which country", "which countries"]],
     "not": ["safe", "safety", "dangerous", "scared", "afraid", "fear", "weight limit", "age limit", "how old",
             "what to wear", "how much does", "cost", "price", "insurance", "pregnant", "backyard", "build a zip",
             "pack", "packing", "wear", "bring", "nervous", "near me", "nearby"],
     "answers": [_adventure],
     "ask": ""},
    {"id": "travel.orlando.disney_or_universal",
     "any": ["universal", "universal studios", "universal orlando", "epic universe"],
     "also": [["disney", "disney world", "magic kingdom"],
              ["or", "vs", "versus", "better", "which", "compare", "difference", "choose", "pick", "worth"]],
     "not": ["stock", "stocks", "shares", "streaming", "disney plus", "remote", "basic income",
             "universal studios hollywood", "disneyland", "california", "anaheim", "los angeles", "japan", "osaka",
             "singapore", "beijing", "paris"],
     "answers": ["For thrill rides and Harry Potter, pick Universal Orlando: the VelociCoaster, Hagrid's coaster and "
                 "the Wizarding World spread across its parks, plus Epic Universe since 2025, and two or three days "
                 "covers it. For younger kids and classic magic, pick Disney World, with Magic Kingdom's castle and "
                 "characters, EPCOT and Hollywood Studios' Star Wars land, which takes four days or more. With "
                 "teens Universal usually wins, with under-8s Disney does, and plenty of families do both."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.paris.museum_pass",
     "any": ["museum pass", "paris pass", "paris museum pass", "museum passes"],
     "also": [["paris", "louvre", "versailles", "orsay", "france"]],
     "answers": ["It pays off if you'll visit three or four paid sights in two days: the pass is about €70 for 2 days, "
                 "€90 for 4 and €110 for 6, and covers the Louvre, Orsay, the Orangerie, the Arc de Triomphe roof, "
                 "Sainte-Chapelle, the Panthéon and the palace of Versailles, but not the Eiffel Tower. You still "
                 "book free timed slots for the Louvre and Versailles, and under-18s get into national museums free, "
                 "so kids don't need one."],
     "ask": "",
     "weight": 0.1},
]
