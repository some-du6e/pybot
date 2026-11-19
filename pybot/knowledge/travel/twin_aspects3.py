"""Other aspects of the everyday travel topics, round 3 (task #296): how early to get to the airport,
reclining a plane seat, lounge passes, bringing food and alcohol home through customs, helicopter
tours, Mount Fuji, Iceland's Ring Road in a week, self-drive safaris, elephant sanctuaries, what
glamping is, hot springs, package deals, group rentals, hotel toiletries, backpack size, photos
without crowds, travel photos of yourself, beach sunscreen, fresh seafood at the coast, Florida
beaches for kids, the Disney park for young kids, kids on road trips, train or plane on the US East
Coast, Japanese snack gifts and finding historic sites nearby.

travel_destinations answers place asks from its cells at 0.80 ('snacks from Japan' reads as the food
cell, 'Boston to New York' as the subway), so the entries that replace a place cell carry a weight."""

_HOME = ["customs", "declare", "declaring", "border", "bring back", "bringing back", "bring home", "bringing home",
         "take home", "taking home", "take back", "taking back", "back to the us", "back to the states",
         "back to america", "back to canada", "back to the uk", "back home", "back into the us", "back with me",
         "home with me", "fly back with", "fly home with", "into the country", "into the us", "carry back",
         "allowed into", "duty free"]

_KID = ["kid", "kids", "child", "children", "toddler", "toddlers", "son", "daughter", "little ones", "year old",
        "year olds", "grandkids", "grandchildren", "preschooler", "preschoolers"]

ENTRIES = [
    {"id": "travel.airport.arrive_how_early",
     "any": ["how early", "how long before", "how much time before", "how many hours before", "how much time do i need",
             "how much time should i", "what time should i", "how far ahead"],
     "also": [["airport", "flight", "flights", "plane", "departure"],
              ["get to", "arrive", "arriving", "be at", "leave for", "leave home", "leave the house", "show up",
               "get there", "head to", "head out", "go to"]],
     "not": ["book", "booking", "reserve", "buy", "purchase", "pick up", "pick me up", "picking up", "layover",
             "connection", "connecting", "lounge", "hotel", "check out", "rental car", "car rental", "baby", "pet"],
     "answers": ["Plan to be at the airport about 2 hours before a domestic flight and 3 hours before an international "
                 "one, a little more at big hubs, on holiday weekends or when you're checking a bag. Bag drop usually "
                 "closes 45 to 60 minutes before departure and boarding starts 30 to 60 minutes before, so check in "
                 "online the day before and watch the airline app for gate changes."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.flight.recline_seat",
     "any": ["recline", "reclining", "recline my seat", "lean my seat back", "put my seat back", "put the seat back",
             "lean back"],
     "also": [["seat", "seats", "plane", "flight", "flights", "airplane", "economy", "passenger", "person behind me"]],
     "not": ["car", "driving", "office chair", "sofa", "couch", "recliner", "bed", "dentist", "train", "bus",
             "kicking", "kicks", "kick"],
     "answers": ["It isn't rude, since reclining is part of the seat you paid for, but do it politely: wait until "
                 "after the meal service, glance back first and recline slowly so you don't hit a laptop, and bring it "
                 "upright for meals and landing. On a short daytime flight many people skip it, while on an overnight "
                 "flight almost everyone reclines."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.airport.lounge_worth_it",
     "any": ["lounge", "lounges", "priority pass", "lounge access", "lounge pass", "lounge passes", "day pass"],
     "also": [["worth", "worth it", "pay for", "paying for", "should i", "good idea", "is it worth", "buy"],
              ["airport", "layover", "layovers", "flight", "flights", "terminal", "connection", "stopover", "priority pass"]],
     "not": ["hotel lounge", "cocktail lounge", "lounge chair", "lounge chairs", "living room", "sofa", "couch",
             "lounge around", "lounging", "loungewear", "lounge wear", "gym", "ski", "museum", "theme park"],
     "answers": ["On a layover of three hours or more, often yes: a day pass costs about $40 to $75, so it pays off if "
                 "you'd otherwise buy a meal and drinks, and you get quiet seats, Wi-Fi, outlets and sometimes "
                 "showers. Check first whether a credit card you already have includes Priority Pass or lounge "
                 "visits, and read recent reviews, since some lounges get packed at peak times."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.customs.food_home",
     "any": ["cheese", "cheeses", "salami", "prosciutto", "jamon", "ham", "sausage*", "cured meat*", "meat", "meats",
             "fruit", "fruits", "chocolate*", "honey", "olive oil", "spices", "food", "foods", "snacks", "candy",
             "sweets", "seeds", "jam", "pastries", "mooncakes", "dried fruit", "beef jerky", "jerky"],
     "also": [_HOME,
              ["can i", "can we", "allowed", "legal", "illegal", "permitted", "ok to", "okay to", "customs", "declare",
               "border", "confiscat*", "rules", "banned", "prohibited", "get through", "make it through", "is it ok",
               "is it okay", "will they", "fine"]],
     "not": ["recipe", "cook", "cooking", "grocery", "groceries", "lunch", "lunchbox", "school", "dog", "cat",
             "restaurant", "leftovers", "fridge", "party", "picnic", "plane snacks", "on the plane", "during the flight",
             "carry on", "tsa", "security", "buffet", "store", "return", "refund", "hotel room"],
     "answers": ["Most packaged and solid foods are fine: cheese without meat in it, chocolate, candy, baked goods, tea, "
                 "roasted coffee, spices, jam and honey all generally get into the US. Fresh fruit, vegetables, seeds "
                 "and most meats, including salami, prosciutto and jamón, are usually refused. Declare all food on "
                 "your customs form: anything not allowed is simply taken away, while undeclared items can bring a "
                 "fine."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.customs.alcohol_home",
     "any": ["alcohol", "wine", "wines", "whisky", "whiskey", "sake", "liquor", "spirits", "bottles of", "bottle of",
             "tequila", "rum", "vodka", "gin", "champagne", "limoncello", "ouzo", "mezcal", "cognac", "bourbon"],
     "also": [_HOME,
              ["how much", "how many", "how many bottles", "limit", "limits", "allowance", "allowed", "can i", "can we",
               "duty", "declare", "customs", "tax", "taxes"]],
     "not": ["drink driving", "drunk", "hangover", "pairing", "recipe", "cook", "cooking", "fridge", "party",
             "how much should i drink", "calories"],
     "answers": ["US customs lets each traveler 21 or older bring in 1 liter of alcohol duty-free, and you can bring "
                 "more if you declare it; the duty and tax usually come to a few dollars a bottle, though a few states "
                 "set their own limits. Pack bottles in checked luggage, wrapped in clothes or a bottle sleeve, since "
                 "anything over 100 ml can't go through security unless you buy it at duty-free in a sealed bag."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.helicopter_tour.worth_it",
     "any": ["helicopter tour", "helicopter tours", "helicopter ride", "helicopter rides", "helicopter flight",
             "helicopter flights", "scenic flight", "scenic flights", "air tour", "air tours", "flightseeing"],
     "also": [["worth", "worth it", "worthwhile", "should we", "should i", "good idea", "recommend", "splurge", "or"]],
     "not": ["safe", "safety", "dangerous", "risky", "scared", "nervous", "afraid", "crash", "crashes", "accident"],
     "answers": ["Yes, where a place is best seen from above or its best parts are hard to reach: the Grand Canyon, "
                 "Kauai's Na Pali Coast, Hawaii's volcanoes, Alaska's glaciers and New Zealand's Milford Sound look "
                 "unforgettable from the air. Expect about $200 to $400 for 30 to 50 minutes; book an early slot for "
                 "calmer air, and pay extra for a doors-off flight or a window seat if photos matter."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.japan.mount_fuji",
     "any": ["mount fuji", "mt fuji", "fuji", "fujisan"],
     "also": [["climb", "climbing", "hike", "hiking", "summit", "trail", "trails", "worth", "visit", "visiting", "see",
               "view", "views", "trip", "day trip", "go up", "sunrise"]],
     "not": ["camera", "cameras", "film", "fujifilm", "apple", "apples", "lens", "lenses", "instax", "x100"],
     "answers": ["Yes, if you catch it on a clear day. The climbing season runs from early July to early September, "
                 "when the huts and trails are open: most people take the Yoshida Trail from the Fifth Station, about 5 "
                 "to 7 hours up, sleep in a mountain hut and summit for sunrise, with a ¥4,000 fee booked online. For "
                 "views without the climb, stay at Lake Kawaguchiko or in Hakone, clearest on winter mornings."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.iceland.ring_road",
     "any": ["ring road", "route 1", "around iceland", "drive around", "circle iceland", "loop around", "whole island",
             "around the island"],
     "also": [["iceland", "iceland's", "icelandic", "reykjavik"]],
     "not": ["ring of kerry", "ireland"],
     "answers": ["You can, but a week is tight: the Ring Road is about 1,330 km (830 miles), roughly 17 hours of pure "
                 "driving, so seven days means 3 to 4 hours behind the wheel every day with short stops. Eight to ten "
                 "days leaves time for glacier hikes, the East Fjords and detours like Snaefellsnes. In winter, storms "
                 "close the north and east, so check road.is each morning or stick to the south coast."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.safari.self_drive",
     "any": ["self drive", "self driving", "self guided", "drive ourselves", "drive myself", "rent a car",
             "rental car", "our own car", "on our own", "on my own", "without a guide", "without a tour", "guided"],
     "also": [["safari", "safaris", "kruger", "game drive", "game drives", "game reserve", "etosha", "serengeti",
               "masai mara", "maasai mara", "big five"]],
     "not": ["photography", "lens", "camera", "vaccine", "vaccines", "malaria"],
     "answers": ["Self-drive works well in South Africa's Kruger and Namibia's Etosha: good roads, clear maps, "
                 "easy-to-book rest camps and your own pace, for a fraction of a lodge's price. A guide in an open "
                 "vehicle spots far more, though, especially leopards and lions, and is the only way into private "
                 "reserves like Sabi Sands, so many people self-drive and add a guided sunrise or night drive. In Kenya "
                 "and Tanzania, book a guided safari."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.asia.elephants_ethical",
     "any": ["elephant", "elephants"],
     "also": [["ride", "riding", "rides", "ethical", "ethically", "sanctuary", "sanctuaries", "camp", "camps", "bathe",
               "bathing", "feed", "feeding", "cruel", "cruelty", "responsible", "wash", "washing", "interact"],
              ["thailand", "thai", "chiang mai", "phuket", "bali", "sri lanka", "laos", "cambodia", "india", "nepal",
               "asia", "trip", "travel", "tourist", "tourists", "vacation", "holiday", "visit", "visiting"]],
     "not": ["zoo", "safari", "africa", "kenya", "tanzania", "botswana", "south africa", "trunk", "weigh", "memory",
             "never forget", "toothpaste", "in the room", "graveyard", "seal", "seals"],
     "answers": ["Skip riding: the training that makes elephants accept riders and tricks is harsh, and the chairs hurt "
                 "their backs. Pick a sanctuary with no riding, bathing or shows, where you watch the herd roam and "
                 "help prepare their food, such as Elephant Nature Park near Chiang Mai, Boon Lott's Elephant "
                 "Sanctuary or Phuket Elephant Sanctuary. A small daily visitor limit is a good sign."],
     "ask": ""},
    {"id": "travel.glamping.what_is",
     "any": ["glamping", "glamp"],
     "also": [["what is", "what exactly", "what does", "mean", "means", "how is it different", "difference",
               "explain", "what do you get", "what to expect", "expect", "first time", "never been", "never tried"]],
     "not": ["festival", "festivals", "worth", "cost", "price", "how much"],
     "answers": ["Glamping is camping with the hard parts done for you: you arrive to a ready-pitched safari tent, "
                 "yurt, treehouse, dome or cabin with a real bed, linens and often lights, heating and a private or "
                 "nearby bathroom. You still get the campfire, the stars and the outdoors, with no tent to pitch or "
                 "gear to haul. Hipcamp, Glamping Hub and Airbnb list sites, usually about $100 to $300 a night."],
     "ask": ""},
    {"id": "health.hot_springs.first_visit",
     "any": ["hot spring", "hot springs", "thermal bath*", "thermal pool*", "thermal spring*", "geothermal pool*",
             "blue lagoon", "natural spring*", "geothermal bath*"],
     "also": [["first time", "know before", "tips", "rules", "etiquette", "what to bring", "what should i bring",
               "what to wear", "what should i wear", "how long", "safe", "expect", "before visiting", "before going"]],
     "not": ["onsen", "ryokan", "hot tub", "jacuzzi", "water heater"],
     "answers": ["Shower before you get in, take off silver jewelry (sulfur water tarnishes it), and keep soaks to 10 to "
                 "20 minutes with breaks and water in between, since the heat can make you dizzy. Skip it if you're "
                 "pregnant or have heart trouble, keep your head above water at natural springs, and bring flip-flops "
                 "and a towel. In Japan, Korea and Iceland's public baths, you wash naked first."],
     "ask": ""},
    {"id": "travel.booking.package_vs_separate",
     "any": ["package", "packages", "package deal", "package deals", "package holiday", "package holidays", "bundle",
             "bundling", "bundled", "vacation package", "vacation packages", "package trip", "package trips"],
     "also": [["separately", "separate", "on my own", "on our own", "individually", "myself", "ourselves",
               "cheaper", "worth it", "better", "save"],
              ["flight", "flights", "hotel", "hotels", "airfare", "vacation", "holiday", "trip", "resort"]],
     "not": ["shipping", "delivery", "delivered", "parcel", "mail", "amazon", "ups", "fedex", "usps", "phone plan",
             "internet", "cable", "tv", "streaming", "software", "salary", "severance", "benefits"],
     "answers": ["Price both: packages often win for beach resorts, all-inclusives, Disney and city breaks, because "
                 "airlines and hotels sell bundled rooms at discounts they won't show on their own, and in the UK a "
                 "package also brings ATOL refund protection. For small hotels, multi-city trips or points bookings, "
                 "booking each piece yourself is usually cheaper and easier to change, so compare the same flight and "
                 "hotel both ways before you pay."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.group.rental_vs_hotel",
     "any": ["group of", "the group", "our group", "big group", "large group", "six of us", "eight of us", "ten of us",
             "twelve of us", "6 of us", "8 of us", "10 of us", "12 of us", "group trip", "family reunion",
             "several families", "two families", "three families", "whole family", "extended family"],
     "also": [["apartment", "apartments", "house", "airbnb", "vrbo", "vacation rental", "villa", "rental", "cabin"],
              ["hotel", "hotels", "hotel rooms", "rooms"]],
     "not": ["lease", "landlord", "roommate", "roommates", "move", "moving", "tenant", "mortgage", "buy a house",
             "cleaning fee", "cleaning fees", "split", "splitting"],
     "answers": ["For a group, a whole house or apartment is usually cheaper than several hotel rooms once you split "
                 "it, and a kitchen and shared living room save money on meals and give you somewhere to hang out "
                 "together. Compare totals with the cleaning and service fees included, count the real beds rather "
                 "than trusting 'sleeps 8', and book early, since big rentals go first. Hotels win for short stays and "
                 "for groups who want their own space."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.hotel.toiletries_provided",
     "any": ["shampoo", "toothpaste", "toothbrush", "toothbrushes", "toiletries", "soap", "conditioner", "body wash",
             "hair dryer", "hairdryer", "towels", "towel"],
     "also": [["hotel", "hotels", "motel", "motels", "resort", "airbnb", "hostel", "hostels", "inn", "bed and breakfast",
               "vacation rental"],
              ["provide", "provides", "provided", "supply", "supplied", "come with", "have them", "included", "include",
               "give you", "need to bring", "should i bring", "need to pack", "should i pack", "do they have",
               "usually have"]],
     "not": ["steal", "take them home", "allowed to take", "keep the", "bed bugs", "clean", "dirty"],
     "answers": ["Most hotels supply shampoo, conditioner, body wash, soap, towels and a hairdryer, and many keep "
                 "toothbrushes, toothpaste and razors at the front desk if you ask, though more now use refillable wall "
                 "dispensers instead of tiny bottles. Hostels, budget motels and vacation rentals are hit or miss, "
                 "often with no towels or shampoo, so check the listing or pack your own."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.packing.backpack_liters",
     "any": ["liter", "litre", "liters", "litres", "how big a backpack", "what size backpack", "size backpack",
             "backpack size", "how big should my backpack", "how big of a backpack", "size of backpack",
             "size of my backpack", "big enough"],
     "also": [["backpack", "backpacks", "rucksack", "travel pack"],
              ["trip", "travel", "travelling", "traveling", "weeks", "week", "month", "months", "days", "backpacking",
               "europe", "asia", "vacation", "holiday", "carry on"]],
     "not": ["hiking", "hike", "camping", "overnight", "thru hike", "day hike", "school", "laptop", "mountaineering",
             "trail", "water", "bottle", "hydration"],
     "answers": ["For one to three weeks, 35 to 45 liters is the sweet spot if you pack for about a week and do "
                 "laundry, and a 40-liter bag fits most airlines' carry-on limit of about 22 x 14 x 9 inches (55 x 35 x "
                 "20 cm), though budget European airlines charge for anything bigger than an under-seat bag. Go up to "
                 "50 to 65 liters only for camping or cold-weather gear."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.photo.without_crowds",
     "any": ["without people", "without crowds", "without tourists", "without other people", "no people", "no tourists",
             "no crowds", "without anyone", "people in the background", "people in my photos", "people in my pictures",
             "people in the shot", "tourists in the background", "crowds in the background", "people out of",
             "tourists out of", "crowd free", "fewer people", "less people", "fewer tourists"],
     "also": [["photo", "photos", "photograph", "photographs", "pictures", "picture", "shot", "shots", "pics",
               "instagram"]],
     "answers": ["Go at sunrise or right at opening, when even famous spots are nearly empty, or on a weekday in the "
                 "off-season. Otherwise, shoot upward from a low angle, frame tight on details, or wait for a gap and "
                 "fire a burst; on a tripod, several frames merged in Photoshop make moving people vanish, and Google's "
                 "Magic Eraser or Photoshop's remove tool cleans up the rest."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.photo.photos_of_yourself_solo",
     "any": ["photos of myself", "pictures of myself", "photos of me", "pictures of me", "selfies", "selfie",
             "in my own photos", "in my photos", "in the photos", "in the picture", "in my pictures"],
     "also": [["alone", "solo", "by myself", "on my own", "nobody to take", "no one to take"],
              ["travel", "traveling", "travelling", "trip", "vacation", "holiday", "abroad", "backpacking", "going to",
               "heading to", "visiting", "sightseeing"]],
     "answers": ["Pack a small tripod or a phone clamp with a Bluetooth remote, or use the 10-second timer in burst mode "
                 "so you can walk into the frame and pick the best shot. Asking someone works too: people carrying a "
                 "big camera usually take great photos, and you can show them the framing first. Early mornings mean "
                 "fewer people watching while you set up."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.beach.sunscreen",
     "any": ["sunscreen", "sunscreens", "sunblock", "sun cream", "spf"],
     "also": [["beach", "beaches", "vacation", "holiday", "trip", "pool", "snorkel*", "swim", "swimming", "ocean",
               "tropical", "cruise", "reef", "island"]],
     "not": ["expire", "expired", "expiration", "makeup", "acne", "skin cancer", "vitamin d", "tattoo", "carry on",
             "tsa", "liquids", "baby", "infant"],
     "answers": ["Pick a broad-spectrum, water-resistant sunscreen of SPF 30 to 50 and reapply every two hours and right "
                 "after swimming or toweling off. A mineral formula with zinc oxide is gentlest and reef-safe; Hawaii, "
                 "the US Virgin Islands and Palau ban sunscreens with oxybenzone or octinoxate. Add a stick for your "
                 "face, an SPF lip balm, and a rash guard for long snorkels."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.coast.fresh_seafood",
     "any": ["fresh seafood", "seafood is fresh", "fish is fresh", "fresh fish", "seafood fresh", "fish fresh",
             "good seafood", "seafood place", "seafood places", "seafood restaurant", "seafood restaurants",
             "seafood shack", "fish shack", "beach shack", "clam shack", "crab shack", "lobster shack"],
     "also": [["tell", "know", "spot", "find", "pick", "choose", "check", "sure", "trust", "safe", "where"]],
     "not": ["recipe", "cook", "cooking", "grill", "grilling", "bake", "fridge", "freeze", "how long", "thaw",
             "aquarium", "pet", "tank", "pregnant", "mercury"],
     "answers": ["Fresh fish smells clean, like the sea, never fishy or of ammonia, and whole fish have clear eyes, red "
                 "gills and firm flesh that springs back. At a beach shack, pick the one busy with locals and a short "
                 "chalkboard menu of what came in that day, ask what was caught this morning, and skip raw oysters or "
                 "ceviche anywhere that looks empty or warm."],
     "ask": ""},
    {"id": "travel.florida.family_beaches",
     "any": ["beach", "beaches"],
     "also": [["florida", "gulf coast", "panhandle"], _KID + ["family", "families", "calm", "shallow"]],
     "not": ["hurricane", "shark", "sharks", "jellyfish", "red tide", "pack", "packing", "wear", "condo", "rental",
             "airbnb", "sunscreen", "seafood"],
     "answers": ["Florida's Gulf Coast is best with little ones, with calmer, warmer, shallower water and powdery sand. "
                 "Clearwater Beach and Siesta Key have lifeguards, gentle slopes and space to dig, Sanibel is great for "
                 "shelling, and Destin and Seaside in the Panhandle add emerald water. Check the beach flag colors and "
                 "the red tide map before you go."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.disney.park_for_young_kids",
     "any": ["magic kingdom", "which park", "which disney park", "which disney world park", "what disney park",
             "what park", "which parks", "best park", "park is best", "park for", "parks for", "which one is best",
             "park should we", "park should i", "parks should we", "park first"],
     "also": [["disney world", "walt disney world", "orlando", "wdw", "disney"],
              _KID + ["young", "small", "little"]],
     "not": ["universal", "teens", "teenagers", "teenager", "adults only", "national park", "water park",
             "disneyland", "california", "anaheim", "paris", "tokyo", "shanghai", "hong kong"],
     "answers": ["Magic Kingdom is the one for young kids: Fantasyland's gentle rides like Dumbo, Peter Pan's Flight and "
                 "'it's a small world', lots of characters and the castle fireworks. Hollywood Studios has Toy Story "
                 "Land and Animal Kingdom has the safari ride, while EPCOT has fewer rides for that age. Plan a midday "
                 "break at the hotel and check ride height limits in the app."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.road_trip.kids_entertained",
     "any": ["bored", "boredom", "entertained", "entertain", "keep them busy", "keep the kids busy", "keep my kids busy",
             "keep kids busy", "occupied", "keep them happy", "games to play", "things to do in the car"],
     "also": [["road trip", "road trips", "car ride", "car rides", "long drive", "long drives", "driving", "drive",
               "cross country", "in the car"], _KID],
     "not": ["flight", "plane", "train", "museum", "museums"],
     "answers": ["Mix screens with games so the tablet isn't the whole trip: download shows and audiobooks ahead, play "
                 "the license plate game, I spy or 20 questions, and give each kid a bag of small surprises to open "
                 "every few hours. Stop every two hours at a park or rest area where they can run, keep snacks in "
                 "reach, and drive the longest stretch at nap time or early in the morning."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.us.train_or_fly",
     "any": ["train or fly", "fly or take the train", "train or plane", "plane or train", "fly or train",
             "flying or taking the train", "train vs plane", "take the train or fly", "train or flight", "flight or train",
             "amtrak or fly", "fly or amtrak", "take amtrak or fly", "drive or take the train"],
     "also": [["boston", "new york", "nyc", "washington", "dc", "philadelphia", "philly", "baltimore", "providence",
               "new haven", "amtrak", "east coast", "northeast"]],
     "answers": ["Between nearby East Coast cities, take the train: Amtrak's Northeast Regional or Acela runs downtown to "
                 "downtown, Boston to New York in about 3.5 to 4 hours and New York to Washington in about 3, with no "
                 "security lines. The flight is about an hour in the air, but getting to the airport, security and the "
                 "ride into town make it just as long and often pricier. For longer trips, like New York to Chicago, "
                 "fly."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.japan.snack_gifts",
     "any": ["snack*", "sweets", "candy", "candies", "treats", "kit kat*", "kitkat*", "cookies", "chocolate*",
             "food gifts", "edible"],
     "also": [["japan", "japanese", "tokyo", "kyoto", "osaka", "hokkaido"],
              ["gift*", "souvenir*", "bring back", "bring home", "take home", "take back", "omiyage", "coworkers",
               "colleagues", "office", "share", "travel well"]],
     "not": ["allergy", "allergies", "customs", "declare", "allowed", "diabetic"],
     "answers": ["Japan's classic edible gifts travel well because they come boxed and individually wrapped: Tokyo "
                 "Banana sponge cakes, Shiroi Koibito cookies from Hokkaido, matcha or regional KitKats, Royce chocolate "
                 "(keep it cool), senbei rice crackers and Kyoto's yatsuhashi. Station and airport shops sell them in "
                 "every size; check the best-before date, since fresh wagashi last only a few days."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.history.find_sites_nearby",
     "any": ["historic sites", "historical sites", "historic places", "historical places", "historic site",
             "historical site", "historic landmarks", "historical landmarks", "historic houses", "historic homes",
             "historic buildings", "historical attractions", "historic attractions", "history museums"],
     "also": [["near me", "nearby", "near my", "in my area", "around me", "close to me", "my town", "my city",
               "my state", "local", "locally", "close by", "around here"],
              ["find", "finding", "look up", "search", "where can i", "how can i", "how do i", "open", "list"]],
     "weight": 0.2,
     "answers": ["Start with your state parks and state historic preservation office websites, your county historical "
                 "society, and the National Park Service's map of parks and historic sites; most list opening days, "
                 "tours and free events. The National Register of Historic Places has a searchable map, and Google Maps "
                 "shows hours and recent photos. Small sites often open only on weekends or in summer, so check before "
                 "you drive."],
     "ask": ""},
]
