"""Transportation asks that follow a personal sentence from another area (task #928): "I'm starting a
new job at the hospital. How long does it take to get a driver's license?", "My mom is visiting from
India. Can she use her Indian driving license here?", "My back hurts after my commute. How should I
adjust my car seat?", "I'm vegan and fly a lot. Can I request a vegan meal?". Before this file the
context's area answered them (a hospital first day, driving in India, child car seats, airport
security rules for food), because no transport row matched the ask itself. Triggers sit in the ask
clause, so the context sentence can be about anything."""

_NATIONS = ["indian", "brazilian", "mexican", "uk", "british", "english", "german", "french", "italian",
            "spanish", "canadian", "australian", "chinese", "japanese", "korean", "filipino", "nigerian",
            "european", "eu", "irish", "dutch", "polish", "russian", "ukrainian", "turkish", "pakistani",
            "colombian", "argentinian", "south african", "new zealand", "swiss", "swedish", "israeli",
            "vietnamese", "thai", "egyptian", "home country", "overseas"]
_LICENSE = ["license", "licence", "driver's license", "driving license", "driving licence", "drivers license"]

_FLIGHT = ["flight", "flights", "plane", "planes", "airline", "airlines", "fly", "flying", "on board", "onboard",
           "in flight", "inflight", "long haul", "economy class"]

_TRANSIT = ["bus", "buses", "city bus", "the bus", "tram", "trams", "streetcar", "light rail", "public transport",
            "public transit", "transit"]

_PETS = ["cat", "cats", "kitten", "kittens", "dog", "dogs", "puppy", "puppies", "pet", "pets", "pet carrier",
         "carrier", "rabbit", "bunny", "guinea pig", "hamster", "bird", "parrot"]

_KIDS = ["baby", "babies", "toddler", "toddlers", "infant", "infants", "newborn", "child", "children", "kid",
         "kids", "son", "daughter", "booster", "rear facing", "forward facing"]

ENTRIES = [
    {"id": "transport.license.how_long",
     "any": ["driver's license", "drivers license", "driving license", "driving licence", "driver license",
             "my license", "my licence", "her license", "his license", "their license", "a license",
             "full license", "driving test", "road test"],
     "also": [["how long", "how many months", "how many weeks", "how quickly", "how fast", "how soon",
               "how much time", "timeline"]],
     "not": ["renew*", "expire*", "expiry", "expiration", "suspend*", "suspension", "points", "valid for",
             "revoked", "lost my license", "replace*", "test take", "test last", "wait for results",
             "motorcycle", "cdl", "commercial", "pilot", "boat", "real id", "moved to", "moving to", "move to",
             "moved from", "moving from", "new state", "relocat*", "new resident", "foreign"],
     "answers": ["For a teen in the US it usually takes 6 months to a year: a written test for the learner's permit, "
                 "at least 6 months holding it while logging 40 to 60 practice hours, then the road test. Adults "
                 "18 and over can often book the road test as soon as they feel ready, so a few weeks to a couple "
                 "of months of practice is common."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.license.foreign_visitor",
     "any": [n + " " + l for n in _NATIONS for l in _LICENSE] + [
             "foreign license", "foreign licence", "foreign driver's license", "foreign driving license",
             "international driving permit", "international driver's license", "international license",
             "international driving license", "international permit", "license from another country",
             "license from her country", "license from his country", "license from my country",
             "license from home", "licence from the uk", "license from the uk", "license from india",
             "license from mexico", "license from brazil", "license from canada", "license from abroad"],
     "also": [["use", "using", "valid", "accepted", "accept", "allowed", "legal", "drive", "driving", "rent",
               "renting", "rental", "need", "work", "okay", "ok", "good", "enough", "can she", "can he",
               "can they", "can i", "can we"],
              ["license", "licence", "licenses", "licences", "permit"]],
     "not": ["renew*", "expire*", "expired", "suspend*", "convert*", "exchange", "swap", "transfer", "apply for",
             "get my license", "driving test", "road test", "how long", "moving to", "moved to", "residency"],
     "answers": ["Usually yes for a visit: most US states let visitors drive on a valid foreign license for up to "
                 "about a year, and the UK and most of Europe accept one for a visit too. If the license isn't in "
                 "English, get an International Driving Permit in the home country before leaving (it's a cheap "
                 "translation booklet), and rental companies will also ask for the passport."],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.license.convert_after_move",
     "any": ["license", "licence", "licenses", "licences", "driver's license", "driving license", "driving licence"],
     "also": [["new state", "another state", "out of state", "different state", "moved to", "moving to", "move to",
               "moved from", "moving from", "relocating to", "relocated to", "relocate to", "relocating from",
               "from abroad", "from another country", "foreign", "new resident", "become a resident",
               "became a resident"]],
     "not": ["name change", "married", "marriage", "divorce", "lost", "stolen", "renew*", "expire*", "real id",
             "motorcycle", "cdl", "commercial", "business license", "marriage license", "fishing license",
             "teaching license", "nursing license", "real estate license", "liquor license"],
     "answers": ["Most US states give new residents 30 to 90 days to switch. Coming from another state, you "
                 "usually just bring your old license, proof of identity and two proofs of address to the DMV "
                 "and take a vision test. With a license from abroad, most states want the written and road "
                 "tests, though some swap licenses from countries like Germany, France or South Korea."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.driving.seat_posture",
     "any": ["adjust my seat", "adjust my car seat", "adjust the seat", "adjust the car seat", "adjust the driver's seat",
             "adjust my driver's seat", "set up my seat", "set up my car seat", "seat position", "seating position",
             "driving position", "driving posture", "posture while driving", "posture when driving",
             "sit while driving", "sit when driving", "sitting while driving", "sit in the car", "lumbar support",
             "seat height", "from the steering wheel", "back hurts", "back pain", "sore back", "backache",
             "lower back", "neck pain", "stiff back"],
     "also": [["drive", "driving", "drives", "commute", "commuting", "behind the wheel", "steering wheel",
               "road trip", "long drive", "long drives", "driver's seat", "car seat"]],
     "not": _KIDS + ["install*", "buy*", "best car seat", "which car seat", "massage", "heated seat*",
                     "seat cover*", "leather", "clean*", "stain*", "upholstery"],
     "answers": ["Sit with your hips all the way back and the backrest slightly reclined, about 100 to 110 degrees. "
                 "Move the seat so your knees stay a little bent with the pedals fully pressed, set the wheel so "
                 "your wrists rest on top of it with your shoulders against the seat, and use the lumbar support "
                 "or a rolled towel at the small of your back. On long drives, stop every hour or two to stretch."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.air.special_meal",
     "any": ["vegan meal", "vegan meals", "vegetarian meal", "vegetarian meals", "special meal", "special meals",
             "kosher meal", "kosher meals", "halal meal", "halal meals", "gluten free meal", "gluten free meals",
             "dairy free meal", "nut free meal", "diabetic meal", "low sodium meal", "child meal", "kids meal",
             "vegan option", "vegan options", "vegetarian option", "vegetarian options", "vegan food",
             "vegetarian food", "halal food", "kosher food", "dietary request*", "dietary requirement*",
             "meal request", "request a meal", "order a meal", "pre order a meal", "preorder a meal"],
     "also": [_FLIGHT],
     "not": ["airport restaurant*", "at the airport", "in the airport", "lounge", "pack", "bring my own",
             "through security", "tsa", "carry on", "restaurant", "restaurants"],
     "answers": ["Yes, on most full-service airlines: pick a vegan, vegetarian, kosher, halal, gluten-free or "
                 "other special meal when you book or under 'manage booking', at least 24 to 48 hours before "
                 "the flight, at no extra cost. Budget airlines and short flights usually just sell snacks, so "
                 "pack your own food then; solid food goes through security fine."],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.transit.pets_carrier",
     "any": _TRANSIT,
     "also": [_PETS,
              ["can i", "can we", "allowed", "allow", "allows", "take", "bring", "ride", "rules", "okay", "ok",
               "let"]],
     "not": ["service dog", "guide dog", "plane", "flight", "airline", "uber", "lyft", "taxi", "subway", "metro",
             "the tube", "train", "trains", "school bus", "tour bus"],
     "answers": ["Usually yes, if the pet rides in a closed carrier you can hold on your lap or keep at your feet: "
                 "most city bus systems take small cats and dogs that way for free. Rules for bigger dogs out of "
                 "a carrier vary by city, and service animals are always allowed, so check your transit "
                 "agency's pet page and avoid rush hour so there's room for the carrier."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.commute.transit_vs_parking_cost",
     "any": ["cheaper", "save money", "cost less", "costs less", "more expensive", "cheapest", "less expensive",
             "save more"],
     "also": [["bus", "train", "subway", "transit", "public transport", "metro", "monthly pass", "transit pass",
               "light rail"],
              ["parking", "pay to park", "paying to park", "parking garage", "parking garages", "parking fees",
               "parking lot", "parking spot", "parking pass"]],
     "not": ["ticket*", "fare evasion", "airport parking", "flight", "fly", "plane", "road trip", "uber", "lyft",
             "taxi", "rideshare", "ev", "electric car", "gas car", "hybrid", "lease", "insurance"],
     "answers": ["Usually the bus or train, once you pay for parking: downtown garages often run $10 to $30 a day, "
                 "or $150 to $400 a month, before gas and wear on the car, while a monthly transit pass is about "
                 "$50 to $130, and many employers let you buy it with pre-tax money. Driving only wins on cost "
                 "if parking is free or several people share the ride."],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.parking.blocked_driveway",
     "any": ["block* my driveway", "block* the driveway", "block* our driveway", "front of my driveway",
             "front of our driveway", "across my driveway", "across our driveway", "blocking driveway*",
             "blocked driveway", "blocks my driveway", "blocks our driveway", "park in front of my house",
             "parks in front of my house", "parking in front of my house", "parked in front of my house",
             "park in front of our house", "parks in front of our house", "parking in front of our house",
             "in front of my driveway", "end of my driveway", "end of our driveway"],
     "also": [["legal", "illegal", "allowed", "law", "laws", "can i", "can they", "can he", "can she", "tow", "towed",
               "ticket", "report", "call", "rights", "do anything", "do about", "what can i do", "stop",
               "okay", "ok", "even"]],
     "not": ["my own driveway", "shovel*", "snow", "pave*", "seal*", "crack*", "repair*", "gravel", "concrete"],
     "answers": ["Blocking a driveway, even partly, is illegal in most US cities, so you can call parking "
                 "enforcement or the police non-emergency line to have the car ticketed or towed. Parking on the "
                 "street in front of your house without blocking it is usually legal, since the curb is public, "
                 "so a friendly word with the neighbor is the best fix there."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car.three_car_seats",
     "any": ["three car seats", "3 car seats", "three carseats", "3 carseats", "three child seats", "3 child seats",
             "three across", "3 across", "three kids in car seats", "third car seat", "three booster seats",
             "3 booster seats"],
     "also": [["fit", "fits", "room", "which", "what", "best", "minivan", "minivans", "suv", "suvs", "car", "cars",
               "vehicle", "vehicles", "space"]],
     "not": ["install*", "airplane", "plane", "flight", "uber", "taxi"],
     "answers": ["A minivan is the easiest fit: the Honda Odyssey, Toyota Sienna, Chrysler Pacifica and Kia "
                 "Carnival all take three car seats across the second and third rows with room to climb in. "
                 "Three-row SUVs like the Kia Telluride, Honda Pilot or Toyota Grand Highlander work too, and "
                 "slim seats such as the Diono Radian or Clek Foonf can fit three across in one row."],
     "ask": "",
     "weight": 0.1},
]
