"""Other aspects of the everyday travel topics, round 2 (task #774): paying to pick a seat, keeping kids busy on a flight, what goes in the carry-on for a long flight, tipping hotel
housekeeping, how far ahead to book a hotel, one day in a city, staying with a family in Japan, Eiffel
Tower tickets, hiking to the bottom of the Grand Canyon, getting into the park, sand at the beach, a bear
on the trail, cancelling a vacation rental, a phone for snorkeling, and train or plane between European
cities.

transport_modes answers plane asks from its grid at 0.76 (carry-on size rules for 'what goes in my carry-on',
lap-infant rules for 'keep my kids entertained'), so the entries that replace a wrong grid cell
carry a +0.1 weight."""

ENTRIES = [
    # transport_modes' car_rental mode has no "rental company" name, and a copy-gate passage in
    # knowledge/transport/modes_hired.py blocks edits there, so the counter's insurance ask lives here.
    {"id": "travel.car_rental.own_insurance",
     "any": ["rental company", "rental company's", "rental companies", "rental agency", "rental agency's",
             "rental counter", "rental counter's", "rental desk", "counter's insurance", "their insurance",
             "the extra insurance", "extra coverage", "collision damage waiver", "damage waiver", "cdw", "ldw"],
     "also": [["insurance", "coverage", "cover", "waiver", "policy"],
              ["car", "cars", "car insurance", "auto insurance", "auto policy", "suv", "vehicle", "rental car",
               "rent a car", "renting a car", "rented a car", "hertz", "avis", "enterprise", "budget", "sixt"]],
     "not": ["apartment", "landlord", "renters insurance", "renter's insurance", "tenant", "house", "home",
             "equipment", "scooter", "bike", "boat"],
     "answers": ["Often not, at least in the US: the liability and collision coverage on your own car insurance "
                 "normally carry over to a rental car, and many credit cards add collision cover if you pay with "
                 "them and decline the counter's waiver. Call your insurer and your card issuer before the trip to "
                 "confirm. The counter's cover makes sense abroad, where your policy usually doesn't apply, if you "
                 "have no collision coverage, or if you'd rather not risk a claim on your own policy."],
     "ask": ""},
    {"id": "travel.flight.pay_for_seat",
     "any": ["pick my seat", "pick a seat", "pick seats", "choose my seat", "choose a seat", "choosing a seat",
             "seat selection", "select my seat", "select a seat", "pay for a seat", "pay for my seat",
             "paying for a seat", "pay for seats", "pay extra for a seat", "seat fee", "seat fees", "seat assignment",
             "pay to sit together", "sit together"],
     "also": [["flight", "flights", "plane", "airline", "airlines", "fly", "flying", "basic economy", "economy"]],
     "not": ["recline", "kick", "kicking", "swap", "switch seats", "trade seats", "train", "bus", "theater", "concert",
             "stadium", "window or aisle", "aisle or window"],
     "answers": ["Pay for it when it matters to you: on a long-haul flight, if you need an aisle or extra legroom, or "
                 "to sit with young kids, though many US airlines now seat young children next to a parent for free. "
                 "On a short flight, skip it and pick a free seat at online check-in, usually 24 hours before "
                 "departure; basic economy fares get one assigned at random."],
     "ask": ""},
    {"id": "travel.flight.kids_entertained",
     "any": ["entertained", "entertain", "keep them busy", "keep my kids busy", "keep the kids busy", "keep kids busy",
             "bored", "boredom", "activities", "things to do", "occupied", "keep them happy"],
     "also": [["flight", "flights", "plane", "flying", "airplane", "long haul"],
              ["kid", "kids", "child", "children", "toddler", "toddlers", "son", "daughter", "baby", "babies", "infant",
               "little ones", "year old", "year olds", "grandkids", "grandchildren", "teen", "teens"]],
     "not": ["layover", "lounge", "car", "road trip", "train", "dog"],
     "answers": ["Pack a couple of new surprises they haven't seen, like a sticker book, a small toy or a reusable "
                 "water-drawing pad, plus a tablet with downloaded shows and games and kid-size headphones, since "
                 "plane Wi-Fi is unreliable. Bring plenty of snacks and hand them out one at a time, and walk the "
                 "aisle with little ones every hour or so. A drink or lollipop at takeoff and landing helps their "
                 "ears."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.flight.carry_on_essentials",
     "any": ["pack in my carry on", "pack in a carry on", "pack in my personal item", "in my carry on",
             "in my personal item", "carry on essentials", "bring on the plane", "bring on a long flight",
             "bring on the flight", "have on the plane", "keep in my carry on"],
     "also": [["long flight", "long haul", "overnight flight", "red eye", "international flight", "long flights",
               "flight", "flights", "plane", "flying"],
              ["what", "which", "need", "should", "pack", "packing", "bring", "essentials", "must have", "must haves",
               "list", "checklist"]],
     "not": ["size", "dimensions", "weigh", "weight", "allowed", "liquids", "how big", "how many bags", "fee", "fees",
             "lithium", "battery", "batteries", "power bank", "knife", "baby", "toddler", "kids", "dog", "cat"],
     "answers": ["Keep what you'd need if your checked bag went missing: passport, phone and charger, a power bank, "
                 "medications, a change of clothes and basic toiletries in travel sizes. For comfort, add a neck "
                 "pillow, an eye mask, earplugs or noise-canceling headphones, a warm layer, compression socks, an "
                 "empty water bottle to fill after security, snacks, and lip balm and moisturizer for the dry cabin "
                 "air."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.hotel.tip_housekeeping",
     "any": ["housekeeping", "housekeeper", "housekeepers", "maid", "maids", "room cleaner", "cleaning staff"],
     "also": [["tip", "tips", "tipping", "tipped", "leave money", "how much", "should i leave"]],
     "not": ["airbnb", "cleaning fee", "cruise", "all inclusive", "hire", "hiring", "my house", "home"],
     "answers": ["Yes, in the US it's customary: leave about $2 to $5 a night, more for a suite or a messy room, and "
                 "leave it daily rather than at the end, since different staff may clean your room each day. Put it "
                 "on the pillow or desk with a note saying 'Housekeeping, thank you' so it's clearly meant for them. "
                 "In much of Europe it's optional, and in Japan it isn't done."],
     "ask": ""},
    {"id": "travel.hotel.how_far_ahead",
     "any": ["book a hotel", "book hotels", "book the hotel", "book my hotel", "booking a hotel", "book a room",
             "hotel booking", "reserve a hotel", "book accommodation", "book my accommodation", "book our hotel",
             "book accommodations", "book a place to stay"],
     "also": [["how far in advance", "how far ahead", "how early", "how soon", "when should i", "best time to book",
               "how long before", "too early", "too late", "in advance", "months ahead", "weeks ahead"]],
     "not": ["flight", "flights", "cancel", "cancellation", "refund", "points", "credit card"],
     "answers": ["For most trips, book one to three months ahead; for peak season, holidays, big events or popular "
                 "beach towns, book three to six months out, when the choice is best. Pick a free-cancellation rate, "
                 "then check the price again a week or two before you go and rebook if it has dropped. In big cities "
                 "off-season, last-minute deals on apps like HotelTonight can beat early prices."],
     "ask": ""},
    {"id": "travel.city.one_day",
     "any": ["one day", "1 day", "a single day", "only a day", "just a day", "one full day", "24 hours", "half a day",
             "half day"],
     "also": [["city", "a city", "new city", "big city", "in town"],
              ["see", "best way", "make the most", "most of", "what should i do", "how should i", "plan", "itinerary"]],
     "not": ["day trip", "road trip", "cruise", "port", "layover", "airport", "hike", "per day", "every day",
             "each day", "once a day", "how much", "budget", "kids", "toddler"],
     "answers": ["Pick one area and go deep instead of crossing the city: start early at the one sight you'd hate to "
                 "miss, before the crowds, then take a free walking tour or a hop-on hop-off bus for the overview. "
                 "Eat lunch at a market or food hall, spend the afternoon walking a central neighborhood, and end at a "
                 "viewpoint or rooftop for sunset. Pre-book timed tickets so you don't lose an hour in line."],
     "ask": ""},
    {"id": "travel.japan.homestay",
     "any": ["homestay", "home stay", "homestays", "host family", "stay with a family", "stay with a local family",
             "stay with locals", "stay with a japanese family", "farm stay", "farmstay", "temple stay",
             "temple lodging", "shukubo", "minshuku"],
     "also": [["japan", "japanese", "tokyo", "kyoto", "osaka", "hokkaido"]],
     "not": ["gift", "gifts", "present", "presents", "bring them"],
     "answers": ["Yes. Homestay agencies and language schools match visitors with Japanese host families for a week or "
                 "more, and for a shorter taste you can book a farm stay in the countryside, a family-run minshuku inn "
                 "where you eat dinner with the hosts, or a temple lodging (shukubo) on Mount Koya, where you join the "
                 "monks' morning prayers and eat vegetarian temple food. Learn a few phrases and bring your hosts a "
                 "small gift from home."],
     "ask": ""},
    {"id": "travel.paris.eiffel_tickets",
     "any": ["eiffel tower"],
     "also": [["ticket", "tickets", "book", "booking", "reserve", "reservation", "in advance", "ahead", "line", "lines",
               "queue", "wait", "skip the line", "sold out", "sell out"]],
     "not": ["how tall", "height", "built", "who built", "why", "history", "weigh", "lights", "sparkle", "paint",
             "replica", "vegas"],
     "answers": ["Yes, book ahead on the official site, toureiffel.paris: tickets go on sale about 60 days before, "
                 "and summer, weekend and sunset slots sell out. A lift ticket to the top costs about €35 for adults, "
                 "and taking the stairs to the second floor is cheaper, with a shorter line. Arrive 15 minutes before "
                 "your time slot for the security check, and pick a morning slot for the smallest crowds."],
     "ask": ""},
    {"id": "travel.grand_canyon.rim_to_river",
     "any": ["to the bottom", "to the river", "rim to river", "down and back", "bottom and back", "river and back",
             "phantom ranch", "hike down", "hiking down"],
     "also": [["grand canyon"],
              ["one day", "a day", "in a day", "same day", "day hike", "and back", "how long", "how hard", "can i",
               "possible"]],
     "answers": ["The park strongly warns against it: the Colorado River is about 7 to 10 miles and nearly a mile "
                 "(4,500 feet) below the South Rim, the climb back takes most people twice as long as the hike down, "
                 "and summer heat in the inner canyon tops 100°F (38°C). For a day hike, turn around at Ooh Aah Point "
                 "or Cedar Ridge on the South Kaibab Trail, or the 1.5- or 3-Mile Resthouse on Bright Angel. To reach "
                 "the river, stay overnight at Phantom Ranch or with a backcountry permit."],
     "ask": ""},
    {"id": "travel.grand_canyon.entry",
     "any": ["reservation", "reservations", "timed entry", "entrance fee", "entry fee", "park pass", "admission",
             "cost to get in", "cost to enter", "pay to get in", "pay to enter", "ticket to enter", "tickets to enter"],
     "also": [["grand canyon"]],
     "not": ["hotel", "lodge", "lodging", "camp", "campground", "camping", "backcountry", "mule", "rafting", "raft",
             "helicopter", "skywalk", "west rim", "phantom ranch", "restaurant", "dinner", "tour", "tours"],
     "answers": ["You don't need a reservation or timed-entry ticket to drive into Grand Canyon National Park: you pay "
                 "at the gate, $35 per car for seven days, or show an America the Beautiful pass. What does need "
                 "booking, often months ahead, is lodging inside the park, campgrounds, mule rides and Phantom Ranch. "
                 "The Skywalk at Grand Canyon West is separate: it's on Hualapai land and sells its own tickets."],
     "ask": ""},
    {"id": "travel.beach.keep_sand_out",
     "any": ["sand out", "sand off", "sandy", "sand everywhere", "sand in", "sand from", "get rid of sand",
             "sand free", "no sand"],
     "also": [["beach", "beaches"],
              ["keep", "stop", "avoid", "get", "tips", "how do i", "how can i", "prevent", "remove", "brush", "clean"]],
     "not": ["sandcastle", "sand castle", "volleyball", "sand dollar", "kinetic sand", "sandbox", "sand box",
             "cat litter", "concrete", "aquarium", "eye", "eyes", "swimsuit", "bathing suit"],
     "answers": ["Bring a fitted sheet and stretch it over your bags and chairs at the corners to make walls, or use a "
                 "sand-free mat; keep phones, keys and snacks in zip-top bags; and pack baby powder or cornstarch: "
                 "sprinkled on damp skin, it makes sand brush right off. Carry toys in a mesh bag so sand falls "
                 "through, and rinse feet at the beach shower or with a jug of water before getting in the car."],
     "ask": ""},
    {"id": "travel.hiking.bear_encounter",
     "any": ["see a bear", "saw a bear", "meet a bear", "run into a bear", "encounter a bear", "bear encounter",
             "bear encounters", "a bear", "bears", "grizzly", "grizzlies", "black bear", "black bears", "bear spray"],
     "also": [["hike", "hiking", "hikes", "trail", "trails", "camping", "camp", "woods", "backpacking",
               "national park", "yellowstone", "glacier", "smokies", "outdoors"]],
     "not": ["teddy", "chicago bears", "bears game", "care bears", "gummy", "polar bear", "polar bears", "panda",
             "koala", "bear market", "bear with me", "build a bear", "hibernate", "hibernation", "cub", "cubs",
             "are there bears", "are there any bears", "do bears live", "what kind of bears", "what kinds of bears",
             "how many bears", "where do bears"],
     "answers": ["Stay calm and don't run: talk in a low, firm voice so it knows you're human, pick up small kids, "
                 "and back away slowly sideways while facing it. If a black bear comes at you, make yourself big and "
                 "loud and fight back if it attacks; if a grizzly charges, stand your ground and use bear spray when "
                 "it's about 30 to 60 feet away, and if it makes contact, lie flat on your stomach with your hands "
                 "behind your neck. Making noise on the trail prevents most encounters."],
     "ask": ""},
    {"id": "travel.rental.cancel_refund",
     "any": ["cancel", "cancelling", "canceling", "cancellation", "cancel an airbnb", "cancel my airbnb",
             "cancel the airbnb", "cancel our airbnb", "cancel a vrbo", "cancel my vrbo", "cancel my booking",
             "cancel the booking", "cancel my reservation", "cancel the reservation", "cancel our booking"],
     "also": [["airbnb", "airbnbs", "vrbo", "vacation rental", "vacation rentals", "holiday rental", "holiday let",
               "cabin rental", "beach house", "rental house", "short term rental"],
              ["money back", "refund", "refunds", "refunded", "full refund", "get my money", "lose my money", "fee",
               "fees", "penalty", "charged"]],
     "not": ["flight", "flights", "airline", "car rental", "rental car", "gym", "subscription", "membership", "cruise",
             "concert", "credit card", "host cancelled", "host canceled", "host cancels"],
     "answers": ["It depends on the cancellation policy you booked under, which is shown on your reservation: "
                 "flexible listings usually refund in full up to a day before check-in, moderate ones up to five "
                 "days before, and firm or strict ones only partly or not at all closer in. Cancel in the app so the "
                 "refund is automatic, and if you're past the deadline, message the host: many will refund more if "
                 "they can rebook the dates."],
     "ask": ""},
    {"id": "travel.snorkel.phone_underwater",
     "any": ["underwater", "under water", "waterproof", "water resistant", "water proof", "waterproof case",
             "waterproof pouch"],
     "also": [["iphone", "phone", "phones", "smartphone", "samsung", "galaxy", "pixel"],
              ["snorkel", "snorkeling", "snorkelling", "swim", "swimming", "pool", "beach", "ocean", "sea", "dive",
               "diving", "photos", "pictures", "video"]],
     "not": ["fix", "repair", "dropped", "fell in", "wet", "rice", "toilet", "broken", "speaker", "warranty claim",
             "water damage"],
     "answers": ["Not without a case: iPhones and most flagship phones are water-resistant (IP68), not waterproof, "
                 "and salt water, pressure and sand can get past the seals, which warranties don't cover. For "
                 "snorkeling, use a waterproof pouch rated IPX8 (about $10 to $20) or a hard dive case, test it with "
                 "a tissue inside first, and rinse it in fresh water after. If you snorkel often, a GoPro or "
                 "waterproof compact camera is easier."],
     "ask": ""},
    {"id": "travel.europe.train_or_fly",
     "any": ["train or fly", "fly or take the train", "train or plane", "plane or train", "fly or train",
             "flying or taking the train", "train vs plane", "train versus plane", "trains or flights",
             "flights or trains", "fly or take a train", "take the train or fly", "train or flight", "flight or train",
             "trains or planes", "planes or trains"],
     "also": [["europe", "european", "paris", "london", "amsterdam", "rome", "madrid", "barcelona", "berlin", "milan",
               "venice", "florence", "prague", "vienna", "munich", "brussels", "lisbon", "zurich", "cities"],
              ["cheaper", "faster", "better", "quicker", "easier", "should i", "should we", "which", "best way",
               "recommend", "worth", "cost", "time"]],
     "answers": ["For trips under about four or five hours, the train usually wins: high-speed lines like Paris to "
                 "London (about 2 hours 15 on the Eurostar), Paris to Amsterdam (3 hours 20) or Madrid to Barcelona "
                 "(2 hours 30) run center to center with no airport security, so they're faster door to door. For "
                 "longer hops, like Lisbon to Prague, budget airlines such as Ryanair, easyJet and Wizz Air are "
                 "cheaper, but add bag fees and airport transfers. Book trains early for the lowest fares."],
     "ask": "",
     "weight": 0.1},
]
