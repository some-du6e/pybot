"""Situations once a trip is booked or under way (task #606, batch 2): a room that won't do, arriving late,
a host family's house rules, the first look round a rental, a host who hasn't sent the door code, a
delayed flight, the JR Pass, trains out of London, eco-friendly and fragile souvenirs, food festivals,
where locals eat, easy nature walks with kids, and packing for a fishing trip or a retreat.

Each entry answers its facet for any place. Weights lift the entries that must beat a place cell
(travel_destinations scores 0.80): the JR Pass over Japan's getting-around cell, London trains over
the Tube cell, eco souvenirs over a place's souvenir list."""

KIDS = ["kid", "kids", "child", "children", "son", "daughter", "sons", "daughters", "toddler*", "little ones",
        "year old", "year olds", "preschooler*", "grandkids", "grandchildren"]

SOUVENIR = ["souvenir*", "bring back", "bringing back", "bring home", "bringing home", "take back", "taking back",
            "brought back", "keepsake*", "gift*", "buy", "buying", "shopping"]

RENTAL = ["rental", "rentals", "rented", "renting", "airbnb*", "vrbo", "cabin*", "cottage*", "villa*", "beach house",
          "lake house", "vacation home", "holiday home", "holiday let", "apartment", "condo"]

ENTRIES = [
    # --- stays --------------------------------------------------------------------------------------------------
    {"id": "travel.hotel.change_room",
     "any": ["different room", "another room", "change rooms", "change my room", "change our room", "switch rooms",
             "switch our room", "move rooms", "move us", "move me", "room change", "a new room", "a better room",
             "a quieter room"],
     "also": [["hotel*", "front desk", "reception", "resort*", "checked in", "check in", "noisy", "noise", "tiny",
               "small", "dirty", "smell*", "view", "street", "motel*", "inn"]],
     "not": ["roommate*", "dorm*", "college", "school", "hospital", "office", "baby", "nursery", "redecorat*"],
     "answers": ["Yes, asking is completely normal. Go to the front desk, say calmly what's wrong (street noise, the "
                 "size, a smell) and ask what else they have, such as a higher floor or a room facing the courtyard. "
                 "Mornings work best, since rooms open up after checkout; if the hotel is full tonight, ask to be "
                 "moved first thing tomorrow."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.hotel.late_arrival",
     "any": ["late check in", "check in late", "checking in late", "arrive late", "arriving late", "late arrival",
             "late at night", "after midnight", "get in late", "getting in late", "land late", "landing late",
             "late flight", "red eye"],
     "also": [["hotel*", "front desk", "reception", "check in", "checking in", "room", "airbnb*", "host",
               "guesthouse*", "guest house*", "hostel*", "b and b", "motel*"]],
     "not": ["party", "concert", "work late", "school", "home late", "teen*", "curfew", "date"],
     "answers": ["Yes, a quick call or email helps. Most hotels hold a guaranteed booking all night, but telling them "
                 "your arrival time keeps them from releasing the room, and you can ask whether the desk is staffed "
                 "24 hours. Small hotels, guesthouses and rentals often lock up at night and leave a key code or "
                 "lockbox instead, so get those details before you set off."],
     "ask": ""},
    {"id": "travel.homestay.house_rules",
     "any": ["homestay*", "home stay*", "host family", "host families", "host mom", "host mother", "host dad",
             "host father", "host parents", "staying with a family", "exchange family"],
     "also": [["rules", "house rules", "expect", "etiquette", "rude", "polite", "laundry", "shower*", "meals", "curfew",
               "chores", "help out", "behave", "manners", "awkward", "fit in", "food", "eat", "dinner", "respect*"]],
     "not": ["gift*", "present*", "souvenir*", "how do i become", "host a student", "hosting"],
     "answers": ["Expect to fit into their routine: ask about meal times, showers and hot water, laundry, keys and when "
                 "they expect you home, and say so if you'll miss dinner. Offer to clear the table or wash up, keep "
                 "your room tidy, and ask before using the kitchen or inviting anyone over. Many families do some "
                 "laundry as part of the stay, so just ask how they'd like to handle it."],
     "ask": ""},
    {"id": "travel.rental.arrival_check",
     "any": ["when we arrive", "when we first arrive", "when we get there", "when i arrive", "when i get there",
             "on arrival", "upon arrival", "when we check in", "walk through", "walkthrough", "first thing"],
     "also": [RENTAL, ["check", "look for", "inspect", "do first", "make sure", "look at", "notice"]],
     "not": ["airport", "customs", "immigration", "jet lag", "hotel"],
     "answers": ["Walk through before you unpack: photograph any damage or mess and message the host right away, so "
                 "it isn't blamed on you later. Then check that the locks, smoke and carbon monoxide alarms, heat or "
                 "AC, hot water and Wi-Fi work, find the fire extinguisher and breaker box, and read the house rules "
                 "on trash, parking and checkout."],
     "ask": ""},
    {"id": "travel.rental.no_checkin_info",
     "any": ["check in instructions", "checkin instructions", "check in details", "check in info", "door code",
             "lockbox", "lock box", "key code", "access code", "has not sent", "have not heard", "not heard back",
             "has not replied", "has not responded", "not responding", "no response", "can not reach",
             "cannot reach", "has not answered", "ghosted", "where the key"],
     "also": [["host", "airbnb*", "vrbo", "rental", "rentals", "listing", "booking", "property manager"]],
     "not": ["hosting", "my guests", "my guest", "i am a host", "as a host"],
     "answers": ["Message the host through the app first, since that keeps a record, and check the trip page, which "
                 "often shows the check-in steps a day or two before arrival. If there's no reply within a few "
                 "hours, call the booking site's support: they can chase the host for you, and if you can't get in, "
                 "they'll help you rebook or refund the stay."],
     "ask": ""},

    # --- getting there and around -------------------------------------------------------------------------------
    {"id": "travel.flight.delay_rights",
     "any": ["delayed", "delay", "delays", "late flight", "flight was late", "flight is late"],
     "also": [["flight", "flights", "airline*", "plane"],
              ["compensation", "compensate*", "owed", "entitled", "refund*", "money back", "rights", "claim*",
               "voucher*", "reimburs*", "pay me", "pay us"]],
     "not": ["baggage", "luggage", "bag was", "bags were", "package", "parcel", "train", "trains", "bus"],
     "answers": ["It depends on where you fly. In the EU and UK, arriving three or more hours late for a reason the "
                 "airline controls earns 250 to 600 euros depending on distance, so file a claim on the airline's "
                 "site. US airlines owe no cash for a delay, but if you choose not to travel after a delay of three "
                 "hours (six on international flights) you're due a full refund, and many hand out meal vouchers "
                 "if you ask at the gate."],
     "ask": ""},
    {"id": "travel.japan.jr_pass_worth",
     "any": ["jr pass", "japan rail pass", "jr rail pass", "rail pass", "jr passes"],
     "also": [["worth*", "should i get", "should we get", "should i buy", "should we buy", "do i need", "do we need",
               "pay off", "pays off", "cheaper", "save money", "good deal", "good value"],
              ["japan", "tokyo", "kyoto", "osaka", "hiroshima", "jr pass", "japan rail pass", "jr rail pass"]],
     "answers": ["Since the 2023 price rise (about ¥50,000 for seven days), the JR Pass rarely pays off for a simple "
                 "Tokyo, Kyoto and Osaka loop: a Tokyo to Kyoto round trip is about ¥28,000 in single tickets. It's "
                 "worth it when the same week also takes you farther, to Hiroshima, Kanazawa or the north. "
                 "Otherwise buy single Shinkansen tickets and tap a Suica or ICOCA card around the cities."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.london.train_breaks",
     "any": ["by train", "on the train", "train ride", "eurostar", "by rail", "train trip*", "train journey"],
     "also": [["london"],
              ["weekend", "city break*", "getaway*", "day trip*", "weekend away", "escape", "which city",
               "which cities", "where can i go", "where can we go", "where should we go", "easy to reach",
               "quick trip", "short trip", "few days"]],
     "not": ["tube", "underground", "oyster", "heathrow", "gatwick", "stansted", "luton", "from the airport",
             "to the airport", "commute", "around london", "within london", "get around"],
     "answers": ["From London, the Eurostar reaches Paris in about 2 hours 20 minutes, Brussels in 2 and Amsterdam in "
                 "about 4, all from St Pancras. Closer to home, Bath, York and Brighton make easy weekends, and "
                 "Edinburgh is about four and a half hours away on the fast trains from King's Cross. Book early, "
                 "since fares climb quickly as the date gets close."],
     "ask": "",
     "weight": 0.2},

    # --- souvenirs ----------------------------------------------------------------------------------------------
    {"id": "travel.souvenir.sustainable",
     "any": ["eco friendly", "eco", "sustainable", "sustainably", "ethical", "ethically", "environmentally friendly",
             "plastic free", "fair trade", "zero waste", "low waste", "responsible", "responsibly",
             "sustainable souvenir*", "eco friendly souvenir*", "ethical souvenir*", "sustainable gift*",
             "eco friendly gift*", "souvenirs that are sustainable", "souvenirs that are eco friendly"],
     "also": [["souvenir*", "bring back", "bring home", "keepsake*", "gifts from", "gift from", "gifts to bring",
               "things to buy", "what to buy", "shopping"]],
     "not": ["tell if", "tell whether", "tell the difference", "genuine", "genuinely", "fake*", "knock off*",
             "machine made", "factory", "fashion brand*", "clothing brand*"],
     "answers": ["Buy things made nearby from natural materials, like textiles, baskets, woodwork, pottery, soap, "
                 "coffee, tea or spices, ideally straight from the maker or a cooperative so the money stays local. "
                 "Skip anything made from coral, shells, ivory, turtle shell or exotic leather, which harms wildlife "
                 "and is often illegal to bring home, and carry a tote bag so you can say no to plastic."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.souvenir.fragile_home",
     "any": ["get it home", "get them home", "bring it home without", "without breaking", "without it breaking",
             "without them breaking", "break in my luggage", "break in my suitcase", "break in my bag",
             "fragile", "breakable", "bubble wrap", "ship it home", "ship them home", "ship home", "shipping it home",
             "in one piece", "pack it safely", "pack them safely"],
     "also": [["pottery", "ceramic*", "glass", "glassware", "vase*", "plate*", "bowl*", "wine", "bottle*",
               "olive oil", "souvenir*", "tile", "tiles", "azulejo*", "murano", "mug*", "figurine*", "lantern*",
               "artwork", "painting*", "bought"]],
     "not": ["moving house", "moving out", "move house", "movers", "sell", "selling", "ebay", "etsy"],
     "answers": ["Carry it on if you can: wrap each piece in clothes or bubble wrap, stuff hollow pieces with socks, "
                 "and keep it in the middle of the bag, away from the sides. In checked luggage, pad it on every side "
                 "inside a hard-shell case and put bottles in zip bags or wine sleeves. For big or heavy buys, many "
                 "shops will pack and ship them home, which is often worth the fee."],
     "ask": ""},

    # --- food and days out --------------------------------------------------------------------------------------
    {"id": "travel.food.festival_tips",
     "any": ["food festival*", "food fair*", "street food festival*", "food truck festival*", "food truck rall*",
             "wine festival*", "beer festival*", "food event*", "taste of", "chili cook off", "night market*"],
     "also": [["tips", "make the most", "how do i", "how can i", "should i", "bring", "overspend*", "budget",
               "save money", "plan", "first time", "what to expect", "advice", "best way", "enjoy"]],
     "not": ["organize", "organise", "host a", "hosting", "vendor", "sell", "selling", "stall at", "booth at"],
     "answers": ["Go early, before the lines build and the best stalls sell out, and walk one full lap before you buy "
                 "anything. Set a budget and bring it in cash, share small plates with friends so you can taste "
                 "more, and check the event's map or social pages for the stalls people rave about. Bring water, "
                 "wet wipes and a tote bag for anything you take home."],
     "ask": ""},
    {"id": "travel.food.where_locals_eat",
     "any": ["where locals eat", "where the locals eat", "where locals actually eat", "where the locals actually eat",
             "where locals go to eat", "eat like a local", "local favorite*", "local favourite*", "local spots",
             "locals eat", "authentic restaurant*", "real local food", "not touristy", "non touristy",
             "tourist trap*", "avoid tourist trap*", "avoid the tourist trap*", "tourist trap restaurant*",
             "instead of tourist trap*"],
     "also": [["eat", "eating", "food", "restaurant*", "dinner", "lunch", "meal*", "diner*", "cafe*", "breakfast"]],
     "not": ["recipe*", "cook*", "bake*", "my restaurant", "open a restaurant"],
     "answers": ["Ask the people who live there, like the hotel clerk, a market vendor or whoever cuts your hair, "
                 "where they'd take a friend, and walk a few streets away from the main square or sights. Busy "
                 "rooms, short menus and reviews written in the local language are good signs, and lunch specials "
                 "are often the best value; skip places with photo menus or someone outside waving you in."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.kids.easy_nature",
     "any": ["nature walk*", "nature trail*", "easy hike*", "easy trail*", "short hike*", "short trail*",
             "little legs", "nature center*", "nature centre*", "nature preserve*", "nature reserve*",
             "boardwalk*", "family hike*", "hike with kids", "hiking with kids", "outdoor spot*"],
     "also": [KIDS + ["family", "families", "little legs"]],
     "not": ["school", "homework", "screen*", "garden", "backyard", "yard", "rain", "rainy", "indoors",
             "get them outside", "get them outdoors"],
     "answers": ["Try a nature center, arboretum or state park first: their trails are short, flat and often "
                 "boardwalked, with ponds, bird feeders and a visitor center for when legs get tired. AllTrails "
                 "can filter for kid-friendly routes of a mile or two, and paths along a creek or lake keep kids "
                 "going. Pack snacks, let them set the pace and head back while it's still fun."],
     "ask": ""},

    # --- packing ------------------------------------------------------------------------------------------------
    {"id": "travel.pack.fishing_trip",
     "any": ["fishing trip*", "fishing weekend", "fishing vacation", "fishing holiday", "fly fishing trip*",
             "go fishing", "going fishing", "fishing charter*"],
     "also": [["pack", "packing", "bring", "gear", "need", "take", "checklist", "list"]],
     "not": ["beginner rod", "which rod", "what rod", "license cost", "bait for"],
     "answers": ["Beyond rods, tackle and your fishing license, bring polarized sunglasses, a brimmed hat, sunscreen "
                 "and bug spray, layers and a rain jacket, and waterproof boots or quick-dry shoes. Add pliers, a "
                 "small first-aid kit, a headlamp for early starts, and a cooler with ice, snacks and plenty of "
                 "water."],
     "ask": ""},
    {"id": "travel.pack.retreat",
     "any": ["yoga retreat*", "wellness retreat*", "meditation retreat*", "spa retreat*", "retreat"],
     "also": [["pack", "packing", "bring", "wear", "clothes", "take with"]],
     "not": ["company retreat*", "work retreat*", "corporate retreat*", "team retreat*", "staff retreat*",
             "church retreat*", "plan a retreat", "host a retreat"],
     "answers": ["Pack loose, breathable layers you can move and sit in, a warm sweater or shawl for early sessions, "
                 "sandals, a water bottle, sunscreen, bug spray and a journal. Most retreats provide mats and props, "
                 "so check before carrying your own. Leave dressy clothes at home and bring a paper book, since many "
                 "retreats keep phones and Wi-Fi to a minimum."],
     "ask": ""},
]
