"""A last round of transport aspects (task #564): kids riding a train alone, what delays the subway,
making a walk harder, carpool pickup spots and agreements, why insurance rose with a clean record,
commuter benefits, roundabouts, how far to walk in a day, the 787's cabin, Uber instead of a car,
whether a new line cuts traffic, whether a Eurail pass pays, express versus local in New York, a
cab without its meter on, and learning to ride a bike as an adult."""

_KID = ["kid", "kids", "child", "children", "son", "daughter", "teen", "teenager", "minor", "minors",
        "12 year old", "13 year old", "14 year old", "15 year old", "grandson", "granddaughter"]
_CARPOOL = ["carpool", "carpools", "carpooling", "car pool", "car pooling", "ride share with", "share rides",
            "drive together", "ride together", "riders", "passengers"]

_RAILPASS = ["eurail", "interrail", "rail pass", "rail passes", "train pass", "train passes", "swiss travel pass",
             "japan rail pass", "jr pass"]
_PASS_WORTH = ["worth", "worth it", "save", "saves", "cheaper", "pay off", "pays off", "better", "good deal",
               "should i get", "should we get", "should i buy", "or tickets", "individual tickets"]
_CUT = ["reduce traffic", "reduces traffic", "cut traffic", "cuts traffic", "ease traffic", "eases traffic",
        "less traffic", "fewer cars", "help traffic", "fix traffic", "traffic better", "congestion"]
_NEWLINE = ["subway", "metro", "new line", "rail line", "light rail", "train line", "transit", "bus lane", "bus lanes",
            "bus rapid transit"]

ENTRIES = [
    {"id": "transport.rail.kids_alone",
     "any": ["alone", "by himself", "by herself", "by themselves", "on his own", "on her own", "on their own",
             "unaccompanied", "without an adult", "without me", "solo"],
     "also": [_KID, ["train", "trains", "amtrak", "rail"]],
     "not": ["subway", "metro", "bus", "school bus", "plane", "flight", "airline", "home alone", "car"],
     "answers": ["On Amtrak, kids 16 and up ride as adults, and 13- to 15-year-olds can travel alone through the "
                 "unaccompanied minor program: a parent fills in a form at the station, and it's limited to "
                 "daytime trains with no transfers and staffed stations at both ends. Under 13s need a companion "
                 "of 16 or older; European operators set their own ages, often 12 to 14."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.subway.delay_causes",
     "any": ["delay", "delays", "delayed", "late", "slow", "stuck", "stopped between stations", "always late",
             "what causes", "why", "signal problems", "signal problem"],
     "also": [["subway", "subways", "metro", "tube", "underground", "train", "trains", "commuter rail", "transit"],
              ["delay", "delays", "delayed", "late", "slow", "stuck", "stopped between stations", "always late"],
              ["what causes", "why", "cause", "causes", "reason", "reasons", "usually"]],
     "not": ["flight", "flights", "plane", "bus", "buses", "amtrak", "compensation", "refund", "weekend",
             "weekends", "track work", "maintenance", "holiday"],
     "answers": ["Most morning delays come from a few things: old signal systems failing, a sick passenger or police "
                 "activity on a train, people holding the doors at crowded stations, and a train breaking down, "
                 "which backs up every train behind it. At rush hour one small hold ripples down the whole line, "
                 "so check the agency's app before you leave for alerts."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walking.make_harder",
     "any": ["more challenging", "harder", "more intense", "more of a workout", "step it up", "level up",
             "burn more", "get more out of", "boring", "same trail", "same route", "same walk", "challenge"],
     "also": [["walk", "walks", "walking", "trail", "trails", "hike", "hikes"],
              ["more challenging", "harder", "more intense", "more of a workout", "step it up", "level up",
               "burn more", "get more out of", "challenge", "boring"]],
     "not": ["dog", "dogs", "puppy", "baby", "toddler", "knee", "knees", "pain", "after surgery"],
     "answers": ["Add hills or stairs, and work in intervals: a minute or two of fast walking, then two easy, "
                 "repeated through the walk. Carrying a loaded daypack or a weighted vest, using Nordic poles, or "
                 "adding a mile every week or two also ramps it up, and trying the loop in reverse or on a new trail "
                 "keeps it interesting."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.carpool.pickup_spots",
     "any": ["pickup spot", "pickup spots", "pick up spot", "pick up spots", "meeting spot", "meeting point",
             "meeting place", "meet up", "where to meet", "pick up", "pickup", "pick everyone up", "different "
             "neighborhoods", "live far apart", "different areas", "on the way"],
     "also": [_CARPOOL, ["pickup", "pick up", "meeting", "meet", "neighborhoods", "far apart", "different areas",
                         "on the way", "route"]],
     "not": ["kids", "school", "daycare", "gas money", "split", "tax", "taxable", "insurance"],
     "answers": ["Pick one meeting point roughly on the way, like a park-and-ride lot, a grocery store parking lot "
                 "or a transit station where people can leave a car or get dropped off. If everyone's close to one "
                 "route, the driver can pick up in order along it; set a firm wait time, like five minutes, and a "
                 "group chat for running-late messages."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.carpool.agreement",
     "any": ["agreement", "agreements", "contract", "written", "in writing", "ground rules", "set rules", "rules"],
     "also": [_CARPOOL + ["neighbor", "neighbors", "coworker", "coworkers"],
              ["agreement", "agreements", "contract", "written", "in writing", "sign", "ground rules", "set rules"]],
     "not": ["lane", "lanes", "hov", "tax", "taxable", "lease", "rental"],
     "answers": ["Nothing legal, but a short written agreement saves arguments: who drives which days, pickup times "
                 "and spots, how long you'll wait, how costs are split and paid, and what happens on sick days, "
                 "vacations or when someone wants out. Check that each driver's insurance covers passengers, and "
                 "agree on basics like food, music and phone calls in the car."],
     "ask": "",
     "weight": 0.1},
    {"id": "vehicles.insurance.rate_rose",
     "any": ["went up", "go up", "goes up", "gone up", "increase", "increased", "increases", "higher", "rose",
             "raised", "more expensive", "jumped", "renewal", "premium", "premiums"],
     "also": [["insurance", "premium", "premiums", "policy", "renewal"],
              ["no accident", "no accidents", "no claims", "no tickets", "clean record", "never had an accident",
               "did nothing", "nothing changed", "even though", "why"]],
     "not": ["health", "home insurance", "homeowners", "house", "renters", "life insurance", "pet", "speeding ticket", "a ticket",
             "got a ticket", "after a ticket", "after an accident", "after the accident", "at fault", "dui"],
     "answers": ["Rates have been rising for almost everyone: repairs and parts cost more, cars are full of pricey "
                 "sensors, and claims and theft in your area push up what insurers charge even drivers with clean "
                 "records. Ask your insurer what changed, then shop around, since quotes vary by hundreds of "
                 "dollars, and look at a higher deductible, bundling or a safe-driver discount."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.commute.benefits_use",
     "any": ["commuter benefit", "commuter benefits", "commuting benefit", "commuting benefits", "transit benefit",
             "transit benefits", "commuter card", "commuter account", "pre tax transit", "pretax transit",
             "transit subsidy", "commuter perk", "commuter perks"],
     "also": [["use", "used", "pay for", "cover", "covers", "spend", "work", "works", "what is", "how does",
               "worth", "for"]],
     "not": ["taxable", "tax on", "gas card", "gas cards", "fuel card"],
     "answers": ["It lets you pay for commuting with pre-tax money, which saves you roughly 20 to 40% depending on "
                 "your tax bracket: transit passes, train and bus tickets, vanpool fares and parking at or near work "
                 "all count, each up to a monthly limit of a little over $300. Gas, tolls and rideshare trips don't "
                 "qualify, and unused money usually rolls over month to month."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.road.roundabouts",
     "any": ["roundabout", "roundabouts", "traffic circle", "traffic circles", "rotary", "rotaries", "right of way",
             "yield", "who goes first", "how does it work"],
     "also": [["roundabout", "roundabouts", "traffic circle", "traffic circles", "rotary", "rotaries"],
              ["right of way", "yield", "who goes", "who has", "how does", "how do", "how to", "work", "works",
               "enter", "exit", "signal", "lane", "lanes", "rules", "navigate", "drive"]],
     "not": ["build", "cost", "why are there so many", "europe", "uk", "britain", "england"],
     "answers": ["Slow down and yield to traffic already in the roundabout, which comes from your left in the US, "
                 "then enter when there's a gap and drive counterclockwise without stopping inside. Signal right "
                 "just before your exit, and watch for pedestrians at the crosswalks on the way in and out; in a "
                 "two-lane one, use the right lane to turn right or go straight and the left lane to turn left or "
                 "go around."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walking.daily_distance",
     "any": ["how many miles", "how many kilometers", "how many km", "how far", "too many miles", "too far",
             "how much walking", "miles a day", "miles in one day", "miles in a day"],
     "also": [["walk", "walking", "on foot", "sightseeing", "exploring", "walking tour"],
              ["day", "a day", "one day", "in a day", "all day", "full day", "per day"]],
     "not": ["dog", "dogs", "puppy", "baby", "pregnant", "weight loss", "lose weight", "to lose", "commute",
             "to work", "to school", "kids"],
     "answers": ["Most people can comfortably walk 8 to 12 miles (13 to 20 km) in a day of sightseeing with breaks, "
                 "about 20,000 to 25,000 steps; past that, feet and legs usually complain, especially on cobbles "
                 "and pavement. Wear broken-in shoes, sit down for lunch and a coffee or two, and use the metro "
                 "for the longest hops so you have energy for the evening."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.air.dreamliner",
     "any": ["787", "dreamliner", "boeing 787", "a350", "airbus a350"],
     "not": ["model", "lego", "toy", "battery fire", "crash"],
     "answers": ["Usually, yes: the 787 and the Airbus A350 are pressurized to a lower cabin altitude (about 6,000 "
                 "feet instead of 8,000) with more humid air, so most people arrive less tired and dried out. The "
                 "787 also has bigger windows you dim with a button and a quieter cabin, though seat width still "
                 "depends on the airline's layout."],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.rideshare.instead_of_car",
     "any": ["instead of owning", "instead of a car", "instead of buying a car", "instead of having a car",
             "give up my car", "giving up my car", "sell my car", "selling my car", "get rid of my car",
             "car free", "ditch my car", "owning a car"],
     "also": [["uber", "lyft", "rideshare", "ride share", "ride hailing", "taxis", "taxi", "transit"],
              ["save", "saves", "cheaper", "money", "cost", "costs", "worth"]],
     "not": ["rental", "rent a car", "insurance claim"],
     "answers": ["It often does if you drive less than about 5,000 to 10,000 miles a year: owning a car costs around "
                 "$12,000 a year with insurance, depreciation, fuel, parking and repairs, which buys a lot of Uber "
                 "rides plus a transit pass. It works best in a city with good transit for daily trips, using "
                 "rideshare or car-share for the rest; for long daily commutes or lots of kids' runs, a car usually "
                 "wins."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.transit.cuts_traffic",
     "any": _CUT + _NEWLINE,
     "also": [_CUT, _NEWLINE],
     "not": ["current", "right now", "today", "this morning", "tonight", "app"],
     "answers": ["A little, but rarely for long: a new line takes thousands of drivers off the road at first, and "
                 "then other people fill the freed-up space, the same induced demand that makes new highway lanes "
                 "fill up. The real win is that many more people can get around without sitting in that traffic, "
                 "so the city can grow without the jams getting worse."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.rail.eurail_worth",
     "any": _RAILPASS + _PASS_WORTH,
     "also": [_RAILPASS, _PASS_WORTH],
     "not": ["lost", "stolen", "refund", "japan", "japanese", "jr pass", "jr passes", "japan rail pass",
             "jr rail pass", "tokyo", "kyoto", "osaka", "shinkansen"],
     "answers": ["It's worth it if you'll take several long trips or want to decide your route as you go; for two "
                 "or three journeys booked weeks ahead, single tickets are usually cheaper. Price your main legs on "
                 "the operators' sites first, and remember high-speed and night trains need seat reservations on "
                 "top of the pass, from about 10 to 35 euros each."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.subway.nyc_express_local",
     "any": ["express", "local", "express train", "local train", "express or local", "local or express"],
     "also": [["express", "express train", "express trains"], ["local", "local train", "local trains",
                                                                "local stops"],
              ["subway", "subways", "new york", "nyc", "manhattan", "mta", "train", "trains"]],
     "not": ["bus", "buses", "amtrak", "lirr", "metro north", "japan", "tokyo"],
     "answers": ["Look at the map: white circles are express stops, where every train stops, and black dots are "
                 "local-only stops. The sign on the side of the train and the announcements say express or local, "
                 "and a diamond around the route number, like the 6 or 7, means express. Express trains usually run "
                 "on the middle tracks, so if your stop is a black dot, take the local."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.taxi.no_meter",
     "any": ["meter", "meters", "metered", "unmetered", "no meter", "turn on the meter", "did not turn on the meter",
             "did not use the meter", "flat price", "made up a price", "overcharged", "overcharge", "ripped off",
             "rip off", "scam"],
     "also": [["taxi", "taxis", "cab", "cabs", "cabbie", "taxi driver", "cab driver", "tuk tuk"]],
     "not": ["parking meter", "parking meters", "uber", "lyft", "electric meter", "water meter"],
     "answers": ["Ask the driver to start the meter right away, since in New York and most cities licensed taxis "
                 "must use it except on set flat-fare routes like JFK to Manhattan. If they refuse, get out at a safe "
                 "spot; note the medallion or license number and report it to the taxi authority, such as 311 in "
                 "New York, and pay by card so you have a record."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.adult_learn",
     "any": ["learn to ride", "learning to ride", "learn how to ride", "learning how to ride", "never learned",
             "never learnt", "teach myself", "as an adult", "adult learner", "first time riding", "practice"],
     "also": [["bike", "bikes", "bicycle", "bicycles", "cycle", "cycling"],
              ["adult", "as an adult", "never learned", "never learnt", "myself", "i am learning", "learning",
               "practice", "grown up", "at my age", "years old"]],
     "not": ["kid", "kids", "child", "son", "daughter", "toddler", "motorcycle", "spin class"],
     "answers": ["Find a big empty parking lot, a quiet paved park path or a gentle grassy slope. Lower the seat so "
                 "both feet sit flat on the ground, take the pedals off or ignore them, and scoot and glide until "
                 "you can balance for a few seconds; then put the pedals back and push off from a slight downhill. "
                 "Many cities and bike shops run free adult learn-to-ride classes too."],
     "ask": "",
     "weight": 0.1},
]
