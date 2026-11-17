"""Apps by purpose for getting out and about: birds, stars, trails and campsites, parking, public
transit, rides, car sharing, severe weather alerts, fishing, golf, running a sports team,
translation, food delivery, buying and selling secondhand, and planning outfits.
Same three-part match as apps.py: an app word, the purpose and a recommendation ask."""

from .apps import APP, APP_TROUBLE, KIDS, LIST_ASK, OTHER_SOFTWARE, PETS, answer

_SITES = ["website", "websites", "site", "sites"]
_FIND = LIST_ASK + ["help me", "find", "finding", "identify", "identifying", "show", "shows", "see"]

_HIKING = ("AllTrails is the most popular, with reviews, photos and difficulty ratings for hundreds of thousands of "
           "trails, and its paid version adds offline maps and an alert if you wander off the route. Komoot is "
           "great for planning hikes and bike rides, especially in Europe, Gaia GPS suits backcountry trips, and "
           "the free NPS app covers every US national park.")
_CAMPING = ("Recreation.gov books campsites in US national parks and forests, Hipcamp lists private land, glamping "
            "and RV spots, and The Dyrt has the most campground reviews and photos. For free spots, iOverlander and "
            "Campendium are favorites with van and RV travelers. Popular parks book up months ahead, so note the "
            "day reservations open.")
_SELL_CLOTHES = ("Poshmark, Depop and Vinted are the most popular apps for selling clothes: you list from your phone "
                 "and ship with a prepaid label, and Depop leans younger and vintage. ThredUp does the work for you "
                 "if you mail them a bag, though it pays less, and eBay is best for designer pieces. Clear photos in "
                 "daylight and honest notes on wear sell faster.")
_BUY_CLOTHES = ("ThredUp, Poshmark, Depop and Vinted are full of secondhand clothes, many barely worn, and The "
                "RealReal and Vestiaire Collective check that designer pieces are authentic. eBay is great for a "
                "specific brand and size, and local thrift stores and Facebook Marketplace are the cheapest.")
_SELL_STUFF = ("Facebook Marketplace and OfferUp are the easiest for selling locally, with no shipping and usually no "
               "fees for pickup sales, and eBay reaches the most buyers for things worth shipping. Nextdoor and "
               "Craigslist work well for furniture, and Decluttr buys old phones, games and electronics outright. "
               "Price from similar items that actually sold.")
_CLOTHES = ("clothes", "clothing", "dress", "dresses", "shoes", "sneakers", "designer", "handbag", "handbags",
            "fashion", "outfits", "wardrobe", "jeans", "jackets", "vintage")
_BUYING = ("buy", "buying", "shop", "shopping", "find", "get")


def secondhand_answer(turn, ctx):
    if any(turn.has(w) for w in _CLOTHES):
        selling = any(turn.has(w) for w in ("sell", "selling", "resell", "reselling", "get rid of", "declutter"))
        text = _BUY_CLOTHES if not selling and any(turn.has(w) for w in _BUYING) else _SELL_CLOTHES
    else:
        text = _SELL_STUFF
    return answer(text)(turn, ctx)


ENTRIES = [
    {"id": "technology.apps.birds",
     "any": APP,
     "also": [["bird", "birds", "birding", "birdwatching", "bird watching", "birdwatcher", "birdwatchers",
               "bird watcher", "birdsong", "birdsongs", "bird song", "bird songs", "bird call", "bird calls",
               "bird sounds", "bird feeder"],
              _FIND + ["recognize", "recognise", "name", "log"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["angry bird*", "flappy bird*", "early bird", "bird flu", "pet bird*",
                                            "parrot*", "budgie*", "cockatiel*", "bird cage*", "scooter*",
                                            "bird scooter*"],
     "ask": "",
     "answers": [answer("Merlin Bird ID from the Cornell Lab of Ornithology is the one to get: it's free and names "
                        "birds from a photo, a few quick questions or a recording of their song as you listen. "
                        "eBird, from the same lab, lets you log sightings and see what's been spotted near you, and "
                        "the Audubon Bird Guide is a great free field guide for North America.")]},
    {"id": "technology.apps.stargazing",
     "any": APP,
     "also": [["star", "stars", "stargazing", "star gazing", "constellation", "constellations", "planets",
               "night sky", "astronomy", "satellites", "space station", "iss", "meteor shower*", "the moon"],
              _FIND + ["point", "learn", "tell me"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + KIDS + [
         "star rating*", "5 star", "five star", "4 star", "rock star", "movie star*", "star wars", "starbucks",
         "stardust", "planet fitness", "lonely planet", "zodiac", "horoscope*", "astrology", "tv", "dish",
         "moon phase*", "period*", "movie*", "film*", "famous", "celebrit*", "actor*", "actress*", "reality",
         "music", "pop", "football", "sports", "rating*", "review*"],
     "ask": "",
     "answers": [answer("SkyView and Star Walk 2 let you point your phone at the sky to name the stars, planets and "
                        "constellations in front of you, and Stellarium is a detailed planetarium that's free on "
                        "computers. SkySafari suits telescope owners, and NASA's Spot the Station app tells you when "
                        "the International Space Station will pass overhead.")]},
    {"id": "technology.apps.trails_camping",
     "any": APP + _SITES,
     "also": [["hike", "hikes", "hiking", "trail", "trails", "trekking", "camping", "campsite", "campsites",
               "campground", "campgrounds", "walking routes", "nature walks"],
              _FIND + ["plan", "planning", "navigate", "track", "book", "booking", "offline"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["running", "run", "runs", "steps", "trail running",
                                                   "paper trail", "trail mix", "tv", "series", "game*", "travel app*",
                                                   "near me", "recipe*", "food", "meals", "cooking", "packing",
                                                   "gear", "checklist*"],
     "ask": "",
     "answers": [answer(_HIKING, ((("camping", "campsite", "campsites", "campground", "campgrounds", "camp", "rv",
                                    "van", "glamping"), _CAMPING),))]},
    {"id": "technology.apps.parking",
     "any": APP + _SITES,
     "also": [["parking", "park my car", "parking spot", "parking spots", "parking space", "parking spaces",
               "parking garage*", "car park", "car parks", "parking lot", "parking lots", "park the car"],
              LIST_ASK + ["help me", "pay", "paying", "book", "reserve", "cheap", "cheaper"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["amusement park*", "theme park*", "national park*", "water park*",
                                            "park ranger*", "parking ticket*", "parking fine*", "parallel park*",
                                            "parking sensor*", "valet", "learn", "learning", "lesson*"],
     "ask": "",
     "answers": [answer("SpotHero and ParkWhiz let you compare and prebook garage and lot spaces, often for less than "
                        "the drive-up rate, and ParkMobile and PayByPhone pay for street parking from your phone in "
                        "many cities, with a reminder before your time runs out. In the UK, JustPark and RingGo do "
                        "the same, and Google Maps flags how hard parking is near your destination.")]},
    {"id": "technology.apps.public_transit",
     "any": APP,
     "also": [["public transport", "public transportation", "public transit", "transit", "bus", "buses",
               "subway", "metro", "underground", "train times", "commute", "commuting", "tram", "trams"],
              LIST_ASK + ["help me", "times", "schedule", "schedules", "routes", "plan", "planning", "navigate",
                          "get around", "real time", "live"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + KIDS + ["school bus", "bus driver*", "tour", "tours", "rideshare",
                                                   "ride share", "taxi*", "uber", "lyft", "drive", "driving",
                                                   "car", "flight*", "fitness", "workout*", "language*",
                                                   "podcast*", "music", "book*", "read*", "news"],
     "ask": "",
     "answers": [answer("Google Maps and Apple Maps cover buses, trains and subways in most cities, with live "
                        "departures where agencies share them, and Citymapper is the favorite in big cities like "
                        "London, New York and Paris for step-by-step journeys and disruption alerts. Transit and "
                        "Moovit are excellent too, with real-time arrivals in hundreds of cities, and your local "
                        "transit agency's app usually sells tickets.")]},
    {"id": "technology.apps.rides",
     "any": APP,
     "also": [["ride", "rides", "rideshare", "ride share", "ride sharing", "ridesharing", "ride hailing", "taxi",
               "taxis", "cab", "cabs", "a lift to"],
              LIST_ASK + ["book", "booking", "call", "get", "order", "help me"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + [
         "bike", "bikes", "biking", "cycling", "bicycle*", "scooter*", "horse*", "drive for", "driver*",
         "become a", "earn", "money", "carpool*", "theme park", "roller coaster*", "track my", "safe", "safety",
         "kids", "kid", "children", "airport"],
     "ask": "",
     "answers": [answer("Uber and Lyft are the biggest ride-hailing apps in the US, and Uber works in most countries; "
                        "in Europe Bolt and FREENOW are popular too, Grab covers Southeast Asia and DiDi much of Latin "
                        "America and China. Many cities' taxi companies have their own apps, and comparing two apps "
                        "at busy times often saves money.")]},
    {"id": "technology.apps.car_sharing",
     "any": APP + _SITES + ["service", "services", "company", "companies", "program", "programs"],
     "also": [["car sharing", "car share", "carsharing", "carshare", "car club", "car clubs", "rent a car by the hour",
               "zipcar", "turo", "peer to peer car", "share my car", "rent out my car"],
              LIST_ASK + ["options", "help me", "where"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["carpool*", "rideshare", "ride share", "uber", "lyft", "taxi*",
                                            "insurance", "buy a car", "sell my car", "selling my car"],
     "ask": "",
     "answers": [answer("Zipcar is the best known: cars parked around many cities that you book by the hour and "
                        "unlock with your phone, with gas and insurance included. Turo lets you rent cars from local "
                        "owners, often cheaper for a weekend, and in the UK, Zipcar and Enterprise Car Club are the "
                        "main options. Check the mileage limits before a longer trip.")]},
    {"id": "technology.apps.weather_alerts",
     "any": APP,
     "also": [["severe weather", "storm", "storms", "tornado", "tornadoes", "hurricane", "hurricanes", "lightning",
               "flood", "floods", "flooding", "wildfire", "wildfires", "weather alert", "weather alerts",
               "weather warning", "weather warnings", "emergency alert*", "thunderstorm", "thunderstorms"],
              ["alert", "alerts", "warn", "warns", "warning", "warnings", "notify", "notifies", "notification",
               "notifications", "track", "tracking", "tracker", "radar", "heads up"],
              LIST_ASK + ["help me", "keep me", "let me know", "tell me"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["photo*", "chasing", "chaser*", "insurance", "game*", "movie*",
                                                  "brainstorm*", "storm drain*"],
     "ask": "",
     "answers": [answer("FEMA's free app and your phone's built-in emergency alerts push official warnings from the "
                        "National Weather Service, and the Weather Channel, AccuWeather and local TV station apps add "
                        "radar and lightning alerts for your exact location. RadarScope is the storm-chasers' radar, "
                        "the Red Cross Emergency app covers hurricanes, floods and wildfires, and in the UK the Met "
                        "Office app sends official warnings.")]},
    {"id": "technology.apps.fishing",
     "any": APP + _SITES,
     "also": [["fishing", "fish", "angling", "angler", "anglers", "fly fishing", "catch more fish"],
              LIST_ASK + ["help me", "find", "spots", "where", "forecast", "log", "track"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["phishing", "fish tank*", "aquarium*", "goldfish", "betta",
                                                  "pet fish", "recipe*", "cook*", "cooking", "eat", "eating",
                                                  "seafood", "fish and chips", "fish oil", "game*"],
     "ask": "",
     "answers": [answer("Fishbrain is the most popular fishing app, with a map of catches and hot spots near you and "
                        "forecasts for when fish are likely to bite, and FishAngler and Fishidy are good free "
                        "alternatives. Your state's wildlife agency app usually sells fishing licenses and lists the "
                        "rules, and Navionics charts depth contours if you fish from a boat.")]},
    {"id": "technology.apps.golf",
     "any": APP + _SITES,
     "also": [["golf", "golfing", "golfer", "golfers", "tee time", "tee times", "handicap", "golf course",
               "golf courses"],
              LIST_ASK + ["help me", "track", "tracking", "book", "booking", "keep score", "score", "scores",
                          "distances", "gps", "improve"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["mini golf", "minigolf", "crazy golf", "putt putt", "golf cart*",
                                            "game*", "video game*", "volkswagen", "vw", "golf gti", "disability",
                                            "handicapped", "accessible", "wheelchair*"],
     "ask": "",
     "answers": [answer("18Birdies and Golfshot give you free GPS distances to the green, scorekeeping and stats on "
                        "almost any course, and TheGrint tracks your official handicap. GolfNow is the easiest way "
                        "to book discounted tee times, and Hole19 is popular outside the US. A lesson or two with a "
                        "pro still helps more than any app.")]},
    {"id": "technology.apps.team_management",
     "any": APP + _SITES + ["tool", "tools", "platform", "platforms"],
     "also": [["team", "teams", "league", "leagues", "club", "clubs", "squad"],
              ["manage", "managing", "management", "organize", "organizing", "organise", "coach", "coaching",
               "schedule", "schedules", "scheduling", "roster", "rosters", "communicate", "communication",
               "run", "running", "keep track"],
              ["soccer", "football", "basketball", "baseball", "softball", "hockey", "volleyball", "rugby", "sports",
               "sport", "youth", "kids", "kid's", "son's", "daughter's", "rec", "recreational", "little league",
               "netball", "cricket", "lacrosse"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["fantasy", "work team", "remote team", "my team at work", "employees",
                                            "project*", "business", "office", "colleagues", "coworkers",
                                            "watch", "watching", "stream*", "score*", "tickets", "bet*"],
     "ask": "",
     "answers": [answer("TeamSnap is the most popular app for youth and rec teams, with schedules, availability, "
                        "messages and payments in one place, and SportsEngine and Spond are free alternatives used "
                        "by many clubs. GameChanger adds live scoring and video streaming for baseball, softball "
                        "and basketball, so family members can follow along.")]},
    {"id": "technology.apps.translation",
     "any": APP + ["translator", "translators", "translation tool*", "translation service*"],
     "also": [["translate", "translating", "translation", "translator", "translators", "interpreter"],
              LIST_ASK + ["help me", "use", "travel", "traveling", "travelling", "trip", "abroad"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["baby", "become a", "job", "jobs", "career", "translate this",
                                                   "translate the following", "how do you say", "what does",
                                                   "learn", "learning"],
     "ask": "",
     "answers": [answer("Google Translate is the all-rounder: it covers over 200 languages, works offline if you "
                        "download a language first, and its camera mode translates menus and signs instantly. DeepL "
                        "gives the most natural-sounding translations for European languages and Japanese, Microsoft "
                        "Translator and Apple's Translate app are great for back-and-forth conversations, and Papago "
                        "is the favorite for Korean.")]},
    {"id": "technology.apps.food_delivery",
     "any": APP + _SITES + ["service", "services", "platform", "platforms"],
     "also": [["food delivery", "deliver food", "delivers food", "takeout", "take out", "takeaway", "take away",
               "order food", "ordering food", "restaurant delivery", "delivery app", "delivery apps", "delivery",
               "deliveries"],
              LIST_ASK + ["order", "ordering"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + [
         "grocer*", "supermarket*", "package*", "parcel*", "mail", "meal kit*", "hellofresh", "kits", "flower*",
         "alcohol", "wine", "furniture", "driver*", "drive for", "deliver for", "work for", "dasher*", "courier*",
         "job*", "gig", "meal delivery", "pharmacy", "prescription*", "medication*", "laundry"],
     "ask": "",
     "answers": [answer("DoorDash and Uber Eats are the biggest, with the widest choice of restaurants in most cities, "
                        "and Grubhub is strong in many US cities and on college campuses; in the UK and Europe, "
                        "Deliveroo and Just Eat lead. DashPass, Uber One and Grubhub+ cut delivery fees if you order "
                        "often, and ordering through a restaurant's own app is often cheaper and leaves them more of "
                        "the money.")]},
    {"id": "technology.apps.secondhand",
     "any": APP + _SITES + ["platform", "platforms"],
     "also": [["sell", "selling", "resell", "reselling", "secondhand", "second hand", "thrift", "thrifting",
               "preloved", "pre loved", "pre owned", "used clothes", "used items", "used stuff", "used furniture",
               "get rid of"],
              LIST_ASK + ["where", "help me"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + [
         "house", "home", "car", "cars", "stock*", "shares", "crypto*", "business", "my own products", "dropship*",
         "app idea", "art", "crafts", "handmade", "photos", "ticket*", "gift card*", "books", "textbook*",
         "domain", "course", "courses", "services", "data", "plasma", "gold", "jewelry", "jewellery", "worth it"],
     "ask": "",
     "answers": [secondhand_answer]},
    {"id": "technology.apps.outfits",
     "any": APP,
     "also": [["outfit", "outfits", "wardrobe", "closet", "what to wear", "clothes"],
              ["plan", "planning", "planner", "organize", "organizing", "organise", "catalog", "catalogue",
               "keep track", "put together", "create outfits", "outfit ideas", "mix and match", "digital closet",
               "digital wardrobe", "virtual closet", "style me", "help me choose", "help me pick", "help me decide"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + KIDS + PETS + ["buy", "buying", "shop", "shopping", "sell", "selling",
                                                         "rent", "rental", "deliver*", "trip", "travel*",
                                                         "packing", "pack", "weather", "laundry", "wash*"],
     "ask": "",
     "answers": [answer("Whering and Acloset are free digital-closet apps: snap your clothes and they suggest outfits, "
                        "let you plan what to wear on a calendar and show which pieces you never wear. Stylebook "
                        "(iPhone) is a long-time favorite, Indyx adds help from real stylists, and Pinterest is "
                        "great for outfit ideas built from pieces like yours.")]},
]
