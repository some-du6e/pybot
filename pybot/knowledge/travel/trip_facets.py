"""Trip facets no place cell answers (task #692, rebuilt from #645): the lens for birds and wildlife, one app
for every booking, whether a Times Square hotel is too loud, capsule hotels and ryokans, how early to book
national park lodges, what a retreat costs, whether you need a car in New York City, what to wear on
safari, choosing a destination as a group, and meeting people when you travel alone.

Each one is another side of a topic people ask about all the time (Times Square hotels, where to stay in
Japan, the Grand Canyon, wellness retreats, renting a car in New York, safaris, group trips, solo travel).
Weights lift the entries that must beat a place cell (travel_destinations, 0.80) or the camera module's
wildlife answer (0.80)."""

_BIRDS = frozenset(("bird", "birds", "birding", "birdwatching", "birder", "hummingbird", "hummingbirds", "owl",
                    "owls", "eagle", "eagles", "toucan", "toucans", "quetzal", "puffin", "puffins", "parrot",
                    "parrots"))


def _lens(turn, ctx):
    if _BIRDS & turn.wordset:
        return ("For birds you want reach: at least 400 mm, and 500 to 600 mm for small or skittish ones. A "
                "150-600 mm or 100-400 mm zoom from Sigma, Tamron or your camera's maker is the usual choice, and "
                "on a crop-sensor body it reaches even further. In shady forest, use stabilization and a higher "
                "ISO so the shutter stays fast.")
    return ("For wildlife, a 100-400 mm zoom covers most of it: big animals near the vehicle fit at the short "
            "end, and 400 mm gets you portraits of shy ones. Add a 24-70 mm or your phone for landscapes and camp "
            "shots, and bring a beanbag to rest the long lens on the vehicle's window or roof.")


PARKS = ["national park*", "yellowstone", "yosemite", "grand canyon", "zion", "glacier national park",
         "grand teton*", "rocky mountain national park", "acadia", "arches", "bryce", "olympic national park",
         "great smoky mountains", "smoky mountains", "denali", "sequoia", "joshua tree", "banff", "jasper"]

ALONE = ["solo", "alone", "by myself", "on my own", "first solo"]

ENTRIES = [
    {"id": "travel.photo.wildlife_lens",
     "any": ["lens", "lenses", "focal length", "telephoto", "zoom lens*", "mm"],
     "also": [["bird*", "birding", "birdwatching", "wildlife", "safari*", "animals"],
              ["what", "which", "best", "bring", "need", "buy", "get", "pack", "recommend*", "should"]],
     "not": ["contact lens*", "glasses", "eye*", "phone case*", "binocular*"],
     "answers": [_lens],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.apps.itinerary_one_place",
     "any": ["booking emails", "confirmation emails", "confirmation email", "booking confirmations",
             "confirmations", "all my bookings", "all our bookings", "all my reservations", "all our reservations",
             "itinerary in one place", "whole itinerary", "travel itinerary", "trip itinerary", "itinerary app*",
             "trip planner app*", "trip planning app*", "travel planner app*", "travel planning app*",
             "organize my trip", "organize our trip", "keep track of my bookings", "keep track of bookings",
             "keep track of reservations", "keep track of my reservations"],
     "also": [["app", "apps", "tool", "tools", "website*", "program*", "software", "organize*", "keep track",
               "one place", "all in one", "in one spot"]],
     "answers": ["TripIt does exactly this: forward each confirmation email, or let it scan your inbox, and it lays "
                 "out the whole trip, flights, hotels, rental car and dinner bookings, as one timeline you can "
                 "open offline. If you plan with friends, Wanderlog puts a shared itinerary on a map that "
                 "everyone can edit."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.nyc.times_square_stay",
     "any": ["times square", "near times square", "around times square", "in times square", "by times square"],
     "also": [["noisy", "noise", "loud", "quiet", "sleep", "worth it", "good idea", "good area", "good location",
               "good base", "bad idea", "too busy", "crowded", "crowds", "touristy", "stay near", "staying near",
               "stay in", "staying in", "stay around", "or somewhere", "somewhere else", "other area*",
               "neighborhood*"]],
     "not": ["new year*", "ball drop", "nye", "december 31", "restaurant*", "eat", "dinner", "lunch", "show*",
             "broadway", "ticket*", "parking"],
     "answers": ["It's handy, with subway lines to everywhere and theaters on the doorstep, but it's loud and packed "
                 "until late, with traffic, sirens and street performers. If you stay there, ask for a high floor "
                 "away from the street; for calmer nights that are still a short subway ride away, look at Midtown "
                 "East, Chelsea, the Upper West Side or Long Island City just across the river."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.japan.capsule_hotel",
     "any": ["capsule hotel*", "capsule", "capsules", "pod hotel*", "sleeping pod*"],
     "also": [["hotel*", "stay*", "sleep*", "night*", "japan", "tokyo", "osaka", "kyoto", "book*", "try", "worth",
               "like", "comfortable", "safe"]],
     "not": ["wardrobe", "coffee", "time capsule", "nespresso", "pill*", "vitamin*", "supplement*", "fish oil",
             "detergent", "laundry", "collection"],
     "answers": ["A capsule hotel is a clean, cheap bed pod, usually $25 to $60 a night, with a locker for your bag, "
                 "shared bathrooms and often a big communal bath, and separate floors for men and women at most. "
                 "It's a fun one- or two-night experience, but space is tight, big suitcases may have to go in "
                 "storage and it can be noisy, so bring earplugs. Nine Hours and First Cabin are reliable chains."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.japan.ryokan",
     "any": ["ryokan", "ryokans", "japanese inn*", "traditional inn*"],
     "not": ["recipe*"],
     "answers": ["A ryokan is a traditional Japanese inn: you sleep on futons laid out on tatami mats, wear the "
                 "cotton yukata robe they provide, soak in the hot-spring baths, and dinner and breakfast, often a "
                 "many-course kaiseki meal, are usually included. Expect about $150 to $500 per person a night; one "
                 "or two nights in Hakone, Kyoto or Kinosaki Onsen is the classic way to try it. Take your shoes off "
                 "at the entrance and wash before getting into the bath."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.parks.lodging_ahead",
     "any": ["how far ahead", "how far in advance", "how early", "in advance", "book ahead", "sold out",
             "sell out", "booked up", "fully booked", "reservations open", "when to book", "when should i book",
             "when should we book", "when do i book", "months ahead", "months in advance", "a year ahead",
             "a year in advance"],
     "also": [PARKS, ["lodge*", "lodging", "hotel*", "cabin*", "campsite*", "campground*", "camping", "stay",
                      "room*", "accommodation*", "inn", "book*", "reserv*"]],
     "not": ["permit*", "tour*", "helicopter", "rafting", "mule*", "flight*", "car*"],
     "answers": ["For lodges inside the big parks, book as early as you can: Yellowstone, Grand Canyon, Yosemite and "
                 "Glacier lodges open reservations about 13 months ahead and summer dates go fast, while campsites "
                 "on Recreation.gov usually open six months out. If you're late, check daily for cancellations or "
                 "stay in a gateway town like West Yellowstone, Springdale for Zion, Tusayan for the Grand Canyon "
                 "or Estes Park for Rocky Mountain."],
     "ask": ""},
    {"id": "travel.retreat.cost",
     "any": ["retreat", "retreats"],
     "also": [["cost*", "how much", "price*", "pricey", "expensive", "afford*", "budget", "cheap*", "money",
               "pay", "worth the money"]],
     "not": ["corporate", "team", "company", "work retreat", "staff", "office", "church", "host a", "hosting",
             "organize", "organizing", "run a", "running a", "plan a retreat", "planning a retreat", "employees",
             "writing retreat", "artist*"],
     "answers": ["It varies a lot: simple yoga or meditation retreats in Bali, Thailand, India or Costa Rica run "
                 "about $50 to $150 a night with meals and classes, mid-range ones in the US or Europe $200 to $400, "
                 "and luxury wellness resorts like Canyon Ranch, Miraval or Kamalaya $700 or more. Many ten-day "
                 "Vipassana meditation courses are free, paid for by donations from past students."],
     "ask": ""},
    {"id": "travel.nyc.car_needed",
     "any": ["car", "a car", "rent a car", "rental car", "renting a car", "drive", "driving"],
     "also": [["new york", "nyc", "manhattan", "brooklyn", "new york city"],
              ["need", "worth", "should we", "should i", "necessary", "good idea", "bother", "without", "skip",
               "or the subway", "or take", "or use"]],
     "not": ["types of car*", "kinds of car*", "what cars", "which car", "car seat*", "car service", "airport",
             "jfk", "laguardia", "newark", "upstate", "road trip", "license", "licence", "insurance", "toll*",
             "drive from", "driving from", "drive to", "driving to", "test drive", "hard drive", "usb", "parking ticket*",
             # a drive that starts in New York and leaves it ("driving across the country from New York to LA")
             "across the country", "cross country", "coast to coast", "from new york to", "from nyc to",
             "how many days"],
     "answers": ["No, skip the car in New York City itself: the subway, buses, walking and the odd taxi get you "
                 "everywhere faster, and parking runs $40 to $80 a day on top of slow traffic and the congestion "
                 "toll below 60th Street in Manhattan. Rent one only for a day out of the city, like the Hudson "
                 "Valley or the beaches on Long Island, and pick it up on the way out."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.safari.what_to_wear",
     "any": ["wear", "wearing", "clothes", "clothing", "outfit*", "dress", "pack", "packing"],
     "also": [["safari*", "game drive*", "game reserve*", "serengeti", "masai mara", "maasai mara", "kruger",
               "okavango"]],
     "not": ["camera*", "lens*", "binocular*", "medicine*", "malaria", "vaccin*", "shot*", "visa*", "costume*",
             "party", "theme"],
     "answers": ["Stick to neutral colors like khaki, olive, tan and brown: bright white shows dust and stands out, "
                 "and dark blue and black draw tsetse flies. Dress in layers, since early-morning game drives are "
                 "cold and afternoons hot, with long sleeves and trousers against sun and mosquitoes, a wide-brimmed "
                 "hat and sunglasses. Pack it all in a soft duffel, as small bush planes often limit bags to about "
                 "15 kg."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.group.pick_destination",
     "any": ["vote", "voting", "agree on", "decide where", "deciding where", "choose where", "choosing where",
             "pick a destination", "picking a destination", "choose a destination", "choosing a destination",
             "decide on a destination", "can not agree", "cannot agree", "disagree*", "everyone wants",
             "different ideas", "please everyone", "make everyone happy", "keep everyone happy"],
     "also": [["group", "friends", "everyone", "all of us", "our group", "girls trip", "guys trip", "bachelor*",
               "bachelorette*", "relatives", "cousins", "friend group"],
              ["trip*", "vacation*", "holiday*", "getaway*", "travel*", "destination*", "where to go"]],
     "not": ["restaurant*", "movie*", "dinner", "wedding venue*", "politic*", "election*"],
     "answers": ["Have everyone send their budget, free dates and one must-have privately first, so nobody gets "
                 "talked into something they can't afford. Then shortlist two or three places that fit every "
                 "budget, run a quick poll in the group chat, and have one person book once deposits are in; "
                 "Splitwise keeps the shared costs fair."],
     "ask": ""},
    {"id": "travel.solo.meet_people",
     "any": ["meet people", "meeting people", "meet other travelers", "meet other travellers", "meet fellow travelers",
             "meet fellow travellers", "meet locals", "make friends", "making friends", "lonely", "get lonely",
             "loneliness", "be social", "socialize"],
     "also": [ALONE, ["trip*", "travel*", "traveling", "travelling", "abroad", "vacation*", "holiday*",
                      "backpack*", "hostel*", "city", "country"]],
     "not": ["school", "college", "new job", "coworker*", "moved", "moving", "new city", "retire*", "dating"],
     "answers": ["Stay in a social hostel, even in a private room: common rooms, pub crawls and shared dinners make "
                 "it easy to start talking. Book group activities like free walking tours, food tours, cooking "
                 "classes and day trips, and in bigger cities try Meetup or Couchsurfing hangouts. Sitting at the "
                 "bar or a communal table instead of a corner table helps too."],
     "ask": ""},
]
