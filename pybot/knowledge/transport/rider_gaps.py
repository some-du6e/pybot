"""Transport asks that landed in another area or on the ask-for-details reply (task #643): one-way
versus round-trip fares, tires that lose air between rides, getting a bike ready for winter in the
garage, keeping up with a walking group, crossing Canada by train, Grand Central versus Penn
Station, how early to book a taxi, landing late at night, who pays after a carpool crash, and a
taxi or parking at the airport for a trip.

The rows they used to lose to (concert tickets, how a bike works, airline booking, dog exercise)
now leave these asks alone through their `not` lists."""

_BIKE = ["bike", "bikes", "bicycle", "bicycles", "biking", "cycling", "ebike", "e bike", "road bike",
         "mountain bike"]
_TIRE = ["tire", "tires", "tyre", "tyres", "tube", "tubes", "wheel", "wheels"]
_RIDE_HIRE = ["taxi", "taxis", "cab", "cabs", "uber", "lyft", "rideshare", "ride share", "car service", "shuttle"]


def _stations(turn, ctx):
    if turn.has_any(("biggest", "largest", "busiest", "most platforms", "how many platforms", "how big")):
        return ("Grand Central Terminal is the world's largest train station by platforms, 44 of them, while Penn "
                "Station is the busiest in North America. They're different stations about a mile apart: Grand "
                "Central at 42nd Street and Park Avenue serves Metro-North and the LIRR, and Penn at 34th Street and "
                "Eighth Avenue serves Amtrak, NJ Transit and the LIRR.")
    return ("No, they're two different stations about a mile apart, a 20-minute walk. Grand Central, at 42nd Street "
            "and Park Avenue, is the grand old terminal for Metro-North trains to the northern suburbs and "
            "Connecticut, plus the LIRR at Grand Central Madison. Penn Station, under Madison Square Garden at 34th "
            "Street and Eighth Avenue, serves Amtrak, NJ Transit and the LIRR.")



def _bumped(turn, ctx):
    rule = ("In the US, anyone bumped against their will is owed cash: twice the one-way fare, up to $1,075, if the new "
            "flight gets in one to two hours late on a domestic trip, and four times the fare, up to $2,150, beyond "
            "that.")
    if turn.has_any(("bumped me", "bumped us", "owed", "compensation", "denied boarding", "entitled", "rights")):
        return (rule + " Ask the gate agent for a written statement of your rights, take cash rather than a voucher "
                "if you prefer, and keep receipts for meals or a hotel.")
    return ("Take it if your plans are flexible: ask what they're offering first, since airlines often raise the "
            "voucher, and get a confirmed seat on the next flight, plus meals or a hotel if you'll be stuck overnight. "
            "If they bump you against your will instead, US rules owe you up to four times the one-way fare in cash, "
            "capped at $2,150.")


def _border_papers(turn, ctx):
    papers = ("each adult needs a passport, a passport card, a NEXUS card or an enhanced driver's license, which a few "
              "border states issue, to cross by land and get back into the US; children under 16 can use a birth "
              "certificate.")
    if turn.has_any(("mexico",)):
        extra = (" Mexico also requires Mexican car insurance, since US policies don't count there, and a temporary "
                 "import permit for the car beyond the border zone.")
    else:
        extra = " Bring the car's registration and proof of insurance, and a consent letter for a child without both parents."
    lead = "Yes, " if turn.qtype == "yesno" else ""
    return (lead + papers if lead else papers[0].upper() + papers[1:]) + extra


def _taxi_ahead(turn, ctx):
    tip = ("book the evening before, or at least a few hours ahead, with a local taxi company, or schedule the ride "
           "in the Uber or Lyft app. At most other times a car turns up within 5 to 15 minutes, but book a day ahead "
           "on holidays or if you need a bigger car or a child seat.")
    if turn.qtype == "yesno":
        return "It's a good idea for an early-morning or airport ride: " + tip
    return "For an early-morning or airport ride, " + tip


ENTRIES = [
    {"id": "transport.air_tickets.one_way_round_trip",
     "any": ["one way", "one ways", "round trip", "round trips", "roundtrip", "roundtrips", "return ticket",
             "return tickets", "return flight", "return flights", "return fare", "return fares"],
     "also": [["ticket", "tickets", "flight", "flights", "fare", "fares", "fly", "flying", "airline", "airlines",
               "airfare", "book", "booking", "plane"],
              ["cost", "costs", "cheaper", "cheapest", "expensive", "price", "prices", "pricier", "more", "less",
               "save", "worth", "true", "better"]],
     "not": ["train", "trains", "bus", "buses", "ferry", "rental", "rent", "renting", "drive", "driving", "road trip",
             "uber", "taxi", "cruise"],
     "answers": ["Not usually anymore: on most domestic and short-haul routes, a round trip costs about the same as two "
                 "one-way tickets, so booking two one-ways, even on different airlines, is often cheapest and more "
                 "flexible. On many long-haul international routes, though, a one-way can cost nearly as much as the "
                 "return, so price both before you buy."],
     "ask": ""},
    {"id": "vehicles.bike.air_loss_pumping",
     "any": ["go flat", "goes flat", "going flat", "go soft", "goes soft", "get soft", "gets soft", "lose air",
             "loses air", "losing air", "pumping", "pump them", "pump it", "pump up", "top them up", "top up",
             "reinflate*", "re inflate*"],
     "also": [_BIKE + _TIRE,
              ["how often", "how frequently", "every", "week", "weeks", "few days", "normal", "seem", "always",
               "keep having to", "keep needing"]],
     "not": ["car", "cars", "truck", "suv", "pool", "ball", "air mattress", "basketball", "football"],
     "answers": ["Some air loss is normal: tubes slowly seep air through the rubber, so narrow road tires can lose a "
                 "few psi a day and need topping up before most rides, while wider hybrid and mountain bike tires "
                 "last about a week. Check them with a gauge pump weekly. If a tire goes soft overnight, it's a "
                 "slow puncture: look for a thorn or glass in the tire and patch or replace the tube."],
     "ask": ""},
    {"id": "vehicles.bike.winter_storage_prep",
     "any": ["before storing", "before i store", "before i put it away", "store it for the winter",
             "storing it for the winter", "store my bike for the winter", "winter storage", "over winter",
             "over the winter", "for the winter", "off season", "offseason", "put it away", "put away for", "putting it away",
             "putting away", "putting my bike away", "before winter", "ready for winter"],
     "also": [_BIKE,
              ["garage", "shed", "basement", "indoors", "inside", "storage room", "storing", "store", "prepare",
               "prep", "before", "anything i should do", "what should i do", "get it ready", "put it away"]],
     "not": ["outside", "outdoors", "patio", "balcony", "porch", "backyard", "yard", "ride in", "riding in",
             "commute", "commuting", "clothes", "wear", "stolen", "theft"],
     "answers": ["Clean and dry it, then lube the chain so it doesn't rust over the months. Pump the tires to full "
                 "pressure and hang the bike or lift it off the floor so they don't flatten in one spot, and keep it "
                 "away from the car's salty slush. For an e-bike, bring the battery inside, store it at about half "
                 "charge and top it up every month or two."],
     "ask": ""},
    {"id": "transport.walking.group_pace",
     "any": ["slower", "too slow", "slowest", "keep up", "keeping up", "fall behind", "falling behind",
             "left behind", "too fast", "faster than me", "faster than everyone", "pace", "pace is"],
     "also": [["walking group", "walking groups", "walking club", "walking clubs", "group walk", "group walks",
               "walk group", "walking buddies", "walking buddy", "walking partner", "hiking group", "hiking club",
               "rambling group", "ramblers"]],
     "answers": ["Tell the leader: most walking groups expect a mix of paces, keep someone at the back so nobody gets "
                 "left behind, and some split into faster and slower groups or regroup at junctions. To close the "
                 "gap, add two or three brisk 20 to 30 minute walks a week with short faster stretches, and wear "
                 "supportive shoes. Within a month or two most people keep up comfortably."],
     "ask": ""},
    {"id": "transport.rail.across_canada",
     "any": ["across canada", "cross canada", "the canadian", "toronto to vancouver", "vancouver to toronto",
             "via rail", "rocky mountaineer", "coast to coast in canada", "through the canadian rockies"],
     "also": [["train", "trains", "rail", "railway", "railroad", "via rail", "rocky mountaineer", "sleeper"]],
     "answers": ["VIA Rail's Canadian runs between Toronto and Vancouver in about four days and four nights, roughly "
                 "4,500 km past lakes, prairies and the Rockies, with sleeper cabins, a dining car and dome cars for "
                 "the views. For just the Rockies, the Rocky Mountaineer runs two-day daylight trips between "
                 "Vancouver and Banff or Jasper, with a hotel night in Kamloops."],
     "ask": ""},
    {"id": "transport.nyc.grand_central_penn",
     "any": ["grand central", "penn station"],
     "also": [["same", "difference", "different", "between", "get from", "walk", "how far", "far apart",
               "which", "biggest", "largest", "busiest", "most platforms", "how many platforms", "confuse",
               "mix up", "mixed up"]],
     "not": ["menu", "oyster bar", "restaurant", "eat", "food"],
     "answers": [_stations],
     "ask": ""},
    {"id": "transport.taxi.book_ahead",
     "any": ["book", "booking", "reserve", "reserving", "schedule", "scheduling", "pre book", "prebook", "call ahead"],
     "also": [["taxi", "taxis", "cab", "cabs", "uber", "lyft", "rideshare", "car service", "minicab"],
              ["how early", "how far ahead", "how far in advance", "how long before", "in advance", "ahead",
               "night before", "beforehand", "day before", "last minute"]],
     "not": ["hotel", "hotels", "tour", "tours", "restaurant", "rental car", "car rental"],
     "answers": [_taxi_ahead],
     "ask": ""},
    {"id": "transport.airport.late_night_arrival",
     "any": ["late at night", "late night", "after midnight", "middle of the night", "red eye", "redeye",
             "land late", "landing late", "lands late", "arrive late", "arriving late", "arrives late", "late flight",
             "flight lands at midnight", "land at midnight", "land after midnight"],
     "also": [["airport", "land", "landing", "lands", "arrive", "arriving", "arrival", "flight"],
              ["city center", "city centre", "downtown", "hotel", "into the city", "into town", "get to", "way to get",
               "how do i get", "how should i get", "getting to"]],
     "not": ["pick up", "pickup", "picking up", "parking"],
     "answers": ["Late at night, a taxi from the official rank or a rideshare from the marked pickup zone is usually "
                 "the simplest and safest way in. Many airport trains and express buses stop around midnight, so "
                 "check the last departure for your landing time, and some cities run night buses instead. If you "
                 "land after 1 a.m., booking a car or a hotel shuttle ahead saves a long wait."],
     "ask": ""},
    {"id": "transport.carpool.accident_cover",
     "any": ["accident", "accidents", "crash", "crashes", "crashed", "fender bender", "collision", "injured",
             "gets hurt", "get hurt"],
     "also": [["carpool", "carpools", "carpooling", "car pool", "vanpool", "drive my coworkers", "drive coworkers",
               "driving my coworkers", "driving coworkers", "giving rides", "give rides", "ride with me"],
              ["who pays", "who's responsible", "who is responsible", "responsible", "liable", "liability", "cover",
               "covers", "covered", "coverage", "insurance", "insured", "insure", "sue", "sued", "fault"]],
     "answers": ["Usually the driver's car insurance: if the driver is at fault, their liability coverage pays for "
                 "riders' injuries, and in many states medical payments or PIP coverage pays passengers' medical bills "
                 "whatever the fault. Sharing gas money doesn't count as commercial use, but charging riders for "
                 "profit can void a personal policy, so tell your insurer about a regular carpool."],
     "ask": ""},
    {"id": "transport.airport.ride_or_park",
     "any": ["airport parking", "park at the airport", "parking at the airport", "park my car at the airport",
             "leave my car at the airport", "leave the car at the airport", "long term parking", "park there"],
     "also": [_RIDE_HIRE + ["train", "drop off", "drop me off", "dropped off"],
              ["cheaper", "cheapest", "cost", "costs", "worth", "better", "or", "save", "expensive"]],
     "answers": ["For a trip of a few days or more, a ride often wins: economy airport lots usually cost about $10 to "
                 "$25 a day, so $70 to $175 for a week, while a taxi or rideshare each way is often $30 to $70 within "
                 "15 miles. If you live far out, travel as a family or can use a cheap off-site lot with a shuttle, "
                 "parking can come out ahead, so price both for your dates."],
     "ask": "",
     "weight": 0.05},
    # Asks with a twist the mode grid lacks: modules/transport_modes.py would answer the nearest cell
    # (car pros and cons for leasing, train pros and cons for a roomette, boarding etiquette for an
    # overbooked flight), so these carry two groups to outscore it.
    {"id": "transport.car_buying.lease_or_buy",
     "any": ["lease", "leasing", "leased", "a lease"],
     "also": [["buy", "buying", "purchase", "purchasing", "own", "owning", "finance", "financing", "loan"],
              ["pros and cons", "pros", "cons", "better", "worth", "should i", "instead", "or", "difference", "vs",
               "versus", "advantages", "disadvantages", "smarter", "cheaper", "which"]],
     "not": ["apartment", "apartments", "rent an apartment", "house", "office", "land", "phone", "equipment"],
     "answers": ["Leasing gives you a new car every two or three years for a lower monthly payment, with repairs "
                 "mostly under warranty, but you own nothing at the end and pay extra for going over the mileage "
                 "cap, often 10,000 to 12,000 miles a year, or for wear. Buying costs more each month at first, yet "
                 "once the loan is paid off the car is yours, so if you drive a lot or keep cars for many years, "
                 "buying usually works out cheaper."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_buying.teen_car",
     "any": ["teen", "teens", "teenager", "teenagers", "teenage", "16 year old", "17 year old", "new driver",
             "new drivers", "first time driver", "first time drivers", "my son", "my daughter", "my kid"],
     "also": [["car", "cars", "vehicle", "suv", "sedan"],
              ["recommend", "best", "good", "reliable", "safe", "safest", "which", "what car", "what kind",
               "suggest", "should i get", "should i buy", "should we get", "should we buy", "buy", "buying"]],
     "not": ["insurance", "insure", "seat", "seats", "toy", "lessons", "license", "permit", "sick", "sickness",
             "crash", "accident", "ticket", "loan"],
     "answers": ["A used midsize or small sedan or SUV with good crash ratings and electronic stability control is "
                 "the usual pick: a Honda Civic or Accord, Toyota Corolla or Camry, Mazda3, Subaru Impreza or Honda "
                 "CR-V a few years old is reliable and cheap to insure. Skip tiny cars and anything powerful, and "
                 "check the IIHS list of safe used vehicles for teens, which is sorted by budget."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.air.overbooked",
     "any": ["overbooked", "overbook", "overbooking", "oversold", "bumped", "bump me", "bump us", "volunteers",
             "volunteer", "give up my seat", "give up our seats", "giving up my seat", "denied boarding"],
     "also": [["flight", "flights", "plane", "airline", "airlines", "gate", "seat", "seats", "boarding"]],
     "not": ["bus", "train", "hotel", "volunteer work", "volunteering", "charity"],
     "answers": [_bumped],
     "ask": ""},
    {"id": "transport.rail.roomette_kids",
     "any": ["roomette", "roomettes", "family bedroom", "sleeper car", "sleeping car", "sleeper cabin",
             "sleeper compartment", "private room", "bedroom"],
     "also": [["train", "amtrak", "overnight", "sleeper", "roomette", "roomettes", "rail"],
              ["kids", "kid", "children", "child", "family", "toddler", "baby", "son", "daughter", "fit", "how many"]],
     "answers": ["A roomette sleeps two, with two seats that fold into a lower and upper berth, so one parent and one "
                 "child fit, but a family of four needs two roomettes or a Family Bedroom, which sleeps two adults "
                 "and two small children. Overnight it's usually worth it with kids: they actually sleep, your "
                 "dining-car meals are included, and you get a door that closes."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.share_how",
     "any": ["bike share", "bike sharing", "bikeshare", "citi bike", "share bike", "shared bike", "shared bikes",
             "divvy", "santander cycles", "velib", "lime bike", "lime bikes"],
     "also": [["how does it work", "how do", "how does", "how to", "how can i", "use", "work", "works", "unlock",
               "rent one", "first time", "never used", "explain"]],
     "not": ["cost", "costs", "price", "prices", "how much", "safe", "safety", "helmet"],
     "answers": ["Download the system's app, add a card and scan the QR code on a bike to unlock it, or buy a pass "
                 "at a station kiosk. Ride where you like, then dock it at any station, or for dockless bikes park "
                 "it in an allowed spot and end the trip in the app, which shows a map of bikes and empty docks. "
                 "Single rides are charged by the minute or per 30 minutes, and day passes or memberships save money "
                 "if you ride often."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.bike.kids_ride_alone_age",
     "any": ["what age", "how old", "old enough", "at what age", "right age", "too young", "year old",
             "years old"],
     "also": [["bike", "bikes", "bicycle", "cycle", "cycling", "biking", "ride his bike", "ride her bike", "ride"],
              ["school", "alone", "by himself", "by herself", "on his own", "on her own", "without me", "road",
               "roads", "street", "streets", "neighborhood", "friends house", "park"]],
     "not": ["learn to ride", "learning to ride", "training wheels", "balance bike", "teach", "motorcycle",
             "dirt bike", "e bike", "ebike", "scooter", "license"],
     "answers": ["Around 10 is the usual age to ride alone on a short, quiet route, since younger kids struggle to "
                 "judge the speed of cars; before that, ride along with them. Practice the route together first, "
                 "teach them to stop and look at every driveway and crossing, and make sure they wear a fitted "
                 "helmet and have lights for darker mornings."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car.sell_for_transit",
     "any": ["sell my car", "selling my car", "get rid of my car", "getting rid of my car", "go car free",
             "going car free", "live without a car", "living without a car", "ditch my car", "ditching my car",
             "give up my car", "giving up my car", "need a car", "keep my car"],
     "also": [["transit", "public transport", "public transportation", "subway", "metro", "bus", "buses", "train",
               "trains", "walkable", "bike", "city", "moved", "moving", "rarely drive", "barely drive", "hardly"],
              ["should i", "worth", "do i need", "really", "is it", "good idea", "makes sense", "can i", "save"]],
     "not": ["how to sell", "how do i sell", "how can i sell", "where to sell", "best way to sell", "price",
             "trade in", "trade-in", "value"],
     "answers": ["Often, yes: owning a car costs about $10,000 to $12,000 a year once you add payments, insurance, "
                 "parking, gas and repairs, so if transit covers your commute and errands, a monthly pass plus the "
                 "odd rideshare, rental or car-share trip usually costs far less. Keep it if you drive most weekends, "
                 "need it for work or have kids' activities transit can't reach; try a month without driving first."],
     "ask": ""},
    {"id": "transport.coach.bus_companies",
     "any": ["bus company", "bus companies", "bus line", "bus lines", "bus service", "bus services", "coach company",
             "coach companies", "bus operator", "bus operators", "intercity bus", "long distance bus"],
     "also": [["which", "what", "best", "cheapest", "recommend", "options", "across the country", "cross country",
               "between cities", "long distance", "intercity"]],
     "not": ["school bus", "tour bus", "party bus", "my city", "local bus", "city bus", "route", "stop", "next bus"],
     "answers": ["In the US the big names are Greyhound and FlixBus, which share one booking network and reach most "
                 "of the country, plus Megabus on busy city pairs, Peter Pan in the Northeast and Jefferson Lines "
                 "in the Midwest. Book online early for the lowest fares, and for a cross-country trip expect two "
                 "to three days with transfers, so pick routes with fewer changes."],
     "ask": ""},
    {"id": "transport.border.drive_to_canada",
     "any": ["drive to canada", "driving to canada", "drive into canada", "driving into canada", "cross into canada",
             "crossing into canada", "drive to mexico", "driving to mexico", "drive into mexico", "driving into mexico"],
     "also": [["passport", "passports", "documents", "document", "id", "papers", "birth certificate", "visa",
               "what do i need", "what do we need", "what should i bring", "what should we bring"]],
     "not": ["fly", "flying", "flight"],
     "answers": [_border_papers],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.road_trip.dog_in_car",
     "any": ["in the car", "car ride", "car rides", "road trip", "road trips", "long drive", "long drives", "drive"],
     "also": [["dog", "dogs", "puppy", "pup"],
              ["comfortable", "comfy", "calm", "relaxed", "happy", "keep him", "keep her", "keep my dog", "tips",
               "how can i", "how do i", "what should i", "prepare"]],
     "not": ["car sick*", "carsick", "motion sick*", "vomit*", "throw* up", "anxious", "anxiety", "scared", "afraid",
             "where", "destination*", "dog friendly", "pet friendly", "hotel", "hotels", "parked", "hot car"],
     "answers": ["Buckle him in with a crash-tested harness or a secured crate in the back seat, and stop every two "
                 "to three hours for a short walk, water and a bathroom break. Feed a light meal a few hours before "
                 "you leave to settle his stomach, bring his bed or a familiar blanket, and never leave him in a "
                 "parked car on a warm day."],
     "ask": ""},
]
