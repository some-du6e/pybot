"""Third aspects of the dev Transportation topics (task #597): asks the dev twins don't make but
people do, found by probing invented twin-style messages ("I just...", "My dad..."). Trails (walking
one alone, how hard a trail is, what the painted marks mean), transit (arrival alerts, working out
which bus, replacement shuttle buses, how new lines are paid for, senior fares), taxis (airport
fares, flat rates), carpools (employer perks, lane hours, a driver who speeds), money (bike-commute
savings, gas for a cross-country drive, which insurance deductible), and one-offs: Narita or
Haneda, booking European trains ahead, Nordic walking technique, a hatchback for a family, bike
routes, cross-country stops, what to carry for a day on foot, commuter-benefit laws.

Before this file, most of these went to the ask-for-details reply or to another area's row through
a context word (a solo trail walk got childproofing, a beginner's trail got exercise intensity)."""

_TRAIL = ["trail", "trails", "hike", "hikes", "hiking", "nature walk", "nature walks", "woods", "forest path",
          "footpath", "footpaths", "greenway", "nature reserve", "hiking path", "walking path", "walking paths"]

_BIKE = ["bike", "bikes", "bicycle", "bicycles", "biking", "cycling", "cycle", "cyclist", "e bike", "ebike",
         "electric bike", "ride my bike", "riding my bike", "bike to work", "biking to work"]

_TRANSIT = ["bus", "buses", "my bus", "train", "trains", "tram", "trams", "subway", "metro", "streetcar",
            "light rail", "transit", "the tube"]

_CARPOOL = ["carpool", "carpools", "carpooling", "car pool", "car pooling", "vanpool", "vanpools", "vanpooling",
            "share rides", "sharing rides", "ride sharing"]

_WORKPLACE = ["company", "companies", "employer", "employers", "work", "office", "coworker", "coworkers",
              "colleague", "colleagues", "employee", "employees", "boss", "hr", "staff", "workplace", "business"]


def _tokyo_airports(turn, ctx):
    if turn.has_any(("narita",)) and turn.has_any(("haneda",)):
        return ("Haneda if the fare is close: it's 15 to 30 minutes from central Tokyo by the Keikyu line or the "
                "monorail, while Narita is about an hour out, 40 minutes to Ueno on the Skyliner or about an hour to "
                "Tokyo Station on the Narita Express. Narita often has cheaper flights, especially on budget "
                "airlines, so weigh the saving against roughly 3,000 yen and the extra hour on the train.")
    if turn.has_any(("narita",)):
        return ("From Narita, the Keisei Skyliner reaches Ueno in about 40 minutes for around 2,600 yen, and the "
                "Narita Express gets to Tokyo Station, Shinjuku and Shibuya in about an hour for around 3,000 yen; "
                "budget buses cost about 1,300 yen but take longer. A taxi into the city runs over 20,000 yen, so "
                "take the train unless you have a lot of luggage.")
    return ("Haneda is close to the city: the Keikyu line reaches Shinagawa in about 15 minutes and the Tokyo "
            "Monorail gets to Hamamatsucho in about 20, each for a few hundred yen, while a taxi to central Tokyo "
            "costs about 7,000 to 10,000 yen. After the trains stop at night, airport limousine buses and taxis "
            "are the way in.")


ENTRIES = [
    {"id": "transport.walk.trail_alone_safety",
     "any": ["alone", "by myself", "on my own", "solo", "by herself", "by himself", "without anyone"],
     "also": [_TRAIL,
              ["safe", "safety", "precaution", "precautions", "careful", "dangerous", "danger", "risky", "risk",
               "worried", "nervous", "scared", "afraid"]],
     "not": ["camp", "camping", "overnight", "backpacking trip", "solo trip", "solo travel", "travel alone",
             "traveling alone", "travelling alone"],
     "answers": ["Usually yes, on popular, well-marked trails, as long as someone knows your plan: text a friend "
                 "your route and when you'll be back, keep your phone charged and download an offline map. Bring "
                 "water, a whistle and a layer, keep one earbud out so you hear bikes and wildlife, and turn back if "
                 "the weather changes or something feels off."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walk.trail_difficulty",
     "any": ["how hard", "how difficult", "difficulty", "difficulty level", "how steep", "elevation gain",
             "trail rating", "trail ratings", "rated", "too hard", "too difficult", "too steep", "hard a trail",
             "hard the trail", "difficult a trail"],
     "also": [_TRAIL],
     "not": ["ski", "skiing", "slope", "slopes", "snowboard", "snowboarding", "bouldering", "climbing grade",
             "mountain bike", "mountain biking", "mtb", "paper trail"],
     "answers": ["Look at the distance and the elevation gain on AllTrails or the park's trail page: under 3 miles "
                 "(5 km) with less than about 500 feet (150 m) of climbing is a comfortable beginner walk, and each "
                 "extra 1,000 feet of climb adds roughly half an hour. Ratings like easy, moderate and hard vary by "
                 "park, so skim recent reviews for rocky, muddy or steep stretches and pick a loop you can cut short."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.walk.trail_blazes",
     "any": ["blaze", "blazes", "trail marker", "trail markers", "marker", "markers", "painted marks", "paint marks",
             "colored marks", "marks on trees", "painted on trees", "signs on trees", "colored markers",
             "trail colors", "trail colours", "colored dots", "trail signs", "waymark", "waymarks", "waymarked"],
     "also": [_TRAIL],
     "not": ["ski", "slope", "piste", "highlighter", "whiteboard", "fire", "fires", "wildfire"],
     "answers": ["Those painted rectangles on trees and posts are blazes, and each color marks one trail, so you "
                 "follow your color from mark to mark. Two blazes stacked mean a turn or junction is coming, often "
                 "with the top one offset toward the turn, and three in a row can mark a trail's start or end. "
                 "Colors aren't standard from park to park, so match them to the map at the trailhead."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.transit.arrival_alerts",
     "any": ["get alerts", "get an alert", "set an alert", "set alerts", "alert me", "alerts when", "an alert when",
             "notification", "notifications", "notify me", "get notified", "remind me", "reminder", "reminders",
             "heads up", "text me", "let me know when", "about to arrive", "is about to come", "is getting close",
             "is almost here", "is nearly here"],
     "also": [_TRANSIT],
     "not": ["flight", "flights", "airline", "plane", "amber", "weather", "tornado", "storm", "school bus",
             "school closing", "strike", "strikes"],
     "answers": ["Yes: the Transit app, Moovit, Citymapper and most agency apps let you save your stop and set an "
                 "alert for when your bus or train is a few minutes away, based on its live GPS position. Google "
                 "Maps can also tell you when it's time to leave, and many systems text you the next arrivals if "
                 "you send the stop number on the sign to their SMS line."],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.insurance.deductible_choice",
     "any": ["deductible", "deductibles"],
     "also": [["high", "higher", "low", "lower", "raise", "raising", "increase", "choose", "pick", "which",
               "should i", "worth", "500", "1000", "2000", "best", "how much", "good idea", "smart", "make sense",
               "makes sense"],
              ["car", "cars", "auto", "vehicle", "collision", "comprehensive", "car insurance", "auto insurance",
               "driver", "drivers", "driving"]],
     "not": ["health", "medical", "dental", "hsa", "doctor", "hospital", "homeowner", "homeowners", "home insurance",
             "renters", "pet", "pets", "dog", "cat", "mean", "means", "what is a deductible"],
     "answers": ["Go with the highest deductible you could pay tomorrow without stress, often $1,000: raising it from "
                 "$500 usually trims the collision and comprehensive part of the premium by 10 to 25%, and most "
                 "drivers go years between claims, so the savings tend to beat the extra risk. If a surprise $1,000 "
                 "bill would hurt, $500 is the safer pick."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bus.which_route_howto",
     "any": ["which bus", "what bus", "which route", "what route", "bus route", "bus routes", "right bus",
             "which line", "what line", "bus number", "route number", "bus to take", "the bus i need",
             "route i need", "bus i should take"],
     "also": [["figure out", "find out", "work out", "know", "tell", "learn", "plan", "how do i", "how can i",
               "how do you", "easiest way", "best way"]],
     "not": ["school bus", "tour bus", "party bus", "bus tour", "fare", "fares", "price", "cost", "delay", "delays",
             "late", "driver", "seat"],
     "answers": ["Type where you're going into Google Maps, Citymapper or the Transit app and choose the transit "
                 "option: it shows which route to take, where to board, any transfer and when the next one leaves. "
                 "Check the number and final stop on the sign above the windshield so you board the right "
                 "direction, and keep your agency's system map handy to learn the main lines near you."],
     "ask": "",
     "weight": 0.0},
    {"id": "transport.carpool.employer_perks",
     "any": ["perk", "perks", "reserved parking", "preferred parking", "priority parking", "free parking",
             "discounted parking", "incentive", "incentives", "reward", "rewards", "encourage", "motivate",
             "get people to", "get my coworkers", "get coworkers", "convince"],
     "also": [_CARPOOL, _WORKPLACE],
     "not": ["gas card", "gas cards", "taxable", "tax", "taxes", "in my city", "my city", "government"],
     "answers": ["Many do, and the usual ones are cheap to run: reserved or free spots near the door for carpools, "
                 "a guaranteed ride home if you have to leave unexpectedly, ride-matching through an app or the "
                 "regional rideshare program, and pre-tax vanpool benefits. If yours has none, suggest a trial with "
                 "a few reserved spaces to HR; programs like this often start with one person asking."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.commute_savings",
     "any": ["save", "saving", "savings", "save money", "how much money", "cheaper than driving", "cheaper than a car",
             "pay for itself", "pays for itself", "worth it financially", "how much would i save",
             "how much could i save", "how much can i save", "how much will i save", "save a year"],
     "also": [_BIKE, ["work", "commute", "commuting", "office", "job", "driving", "drive", "car", "gas"]],
     "not": ["buy a bike", "buying a bike", "a cheap bike", "save on a bike", "save money on a bike", "save up",
             "bike shop", "save time", "battery", "charge"],
     "answers": ["Each mile you ride instead of driving saves roughly 20 to 30 cents in gas and wear, so a 5-mile "
                 "commute each way, about 2,300 miles a year, keeps around $500 to $700 in your pocket, plus whatever "
                 "you pay for parking. If cycling lets you give up a car altogether, the savings jump to several "
                 "thousand dollars a year, and a good commuter bike, lock and lights pay for themselves within a "
                 "year or two."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walk.city_day_bag",
     "any": ["pack", "packing", "bring", "carry", "take with me", "in my bag", "in my backpack", "daypack",
             "day bag", "essentials"],
     "also": [["on foot", "walking around", "walk around", "walking tour", "exploring", "explore", "sightseeing",
               "wander", "wandering", "walking all day", "walk all day", "walking the city"],
              ["city", "town", "downtown", "streets", "neighborhood", "day", "all day", "whole day"]],
     "not": ["hike", "hiking", "trail", "trails", "camp", "camping", "flight", "plane", "suitcase", "luggage",
             "carry on", "beach", "baby", "toddler", "stroller", "dog", "theme park", "disney", "festival"],
     "answers": ["Pack light: a refillable water bottle, a power bank for your phone, a snack, sunscreen or a "
                 "compact umbrella depending on the forecast, and a card plus a little cash. Add a few blister "
                 "plasters and a light layer for the evening, and carry it all in a cross-body bag or small backpack "
                 "you can swing to the front in crowds."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.carpool.driver_speeding",
     "any": ["speeds", "speeding", "drives too fast", "drive too fast", "drives fast", "too fast", "recklessly",
             "reckless", "tailgates", "tailgating", "aggressive driver", "drives aggressively", "road rage",
             "scary driver", "unsafe driver", "drives badly", "slow down"],
     "also": [_CARPOOL + ["drive", "drives", "driving", "driver", "behind the wheel", "highway", "freeway",
                          "drives me", "drives us", "gives me a ride", "gives me rides", "ride to work",
                          "passenger seat"],
              ["say", "ask", "tell", "bring it up", "bring up", "talk", "mention", "raise", "handle", "approach",
               "what should i do", "what do i do", "deal with", "get him", "get her", "get them"]],
     "not": ["ticket", "tickets", "fine", "insurance", "camera", "points", "teen", "teenager", "son", "daughter",
             "learner", "uber", "lyft", "taxi", "cab", "internet", "wifi", "computer", "laptop", "phone is",
             "talks", "talking", "speaks", "speaking", "eats", "eating", "walks", "walking"],
     "answers": ["Make it about your nerves, not their skill: early in the ride, say something light like 'I get "
                 "jumpy at high speeds, would you mind easing off a little?' Most drivers slow down without fuss "
                 "when it's put that way. If it keeps happening, offer to drive some days or find another way in; "
                 "your safety is worth one slightly awkward chat."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.rail.europe_book_ahead",
     "any": ["book in advance", "book ahead", "booking ahead", "buy in advance", "buy tickets in advance",
             "buy ahead", "in advance", "ahead of time", "reserve", "reserve seats", "reserve a seat", "reservation",
             "reservations", "seat reservation", "seat reservations", "book early", "sell out", "last minute",
             "at the station"],
     "also": [["train", "trains", "rail", "railway", "high speed", "tgv", "eurostar", "ice", "frecciarossa",
               "italo", "ave", "renfe", "sncf", "trenitalia", "eurail", "interrail", "rail pass"],
              ["europe", "european", "france", "italy", "spain", "germany", "switzerland", "netherlands", "paris",
               "rome", "milan", "madrid", "barcelona", "london", "amsterdam", "tgv", "eurostar", "frecciarossa",
               "eurail", "interrail"]],
     "not": ["sleeper", "night train", "amtrak", "japan", "shinkansen", "jr pass", "india", "china"],
     "answers": ["For high-speed and international trains, yes: France's TGV, Spain's AVE, Italy's Frecciarossa and "
                 "Italo and the Eurostar all need a reserved seat, and the cheap fares go first, so book one to three "
                 "months ahead on the operator's site or Trainline. Regional trains, and most trains in Germany, "
                 "Switzerland and the Netherlands, need no reservation, so you can buy at the station on the day or "
                 "board with a rail pass."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.subway.shuttle_buses",
     "any": ["shuttle bus", "shuttle buses", "shuttle busses", "replacement bus", "replacement buses",
             "bus replacement", "rail replacement", "bus bridge", "shuttles", "shuttle"],
     "also": [["closed", "closure", "closures", "shut", "shut down", "track work", "maintenance", "repairs",
               "engineering work", "planned work", "weekend work", "replacement", "suspended", "no trains",
               "out of service", "instead of the train", "instead of trains"]],
     "not": ["airport shuttle", "hotel shuttle", "shuttle to the airport", "space shuttle", "parking shuttle",
             "campus shuttle", "disney", "cruise", "shuttle service to"],
     "answers": ["When a line closes for track work, the agency usually runs free shuttle buses between the closed "
                 "stations, stopping at or near each one, and signs and staff at the stations point you to the "
                 "pickup spots. Your fare or transfer normally covers them, but they're slower than trains, so allow "
                 "an extra 20 to 40 minutes and check whether a parallel line or regular bus is quicker."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.taxi.airport_fare",
     "any": ["how much", "cost", "costs", "price", "fare", "expect to pay", "charge", "pay", "expensive"],
     "also": [["taxi", "taxis", "cab", "cabs", "car service"], ["airport"]],
     "not": ["tip", "tipping", "parking", "park at the airport", "uber or", "or uber", "or a taxi", "or taxi",
             "train", "bus", "shuttle", "refuse", "refused", "lost", "left my", "flat rate", "flat fare"],
     "answers": ["Mostly it depends on the distance: a 10- to 20-mile airport taxi ride in a US city typically costs "
                 "about $30 to $70, and many big airports set flat fares, like $70 from JFK to Manhattan plus tolls. "
                 "Add a 15 to 20% tip and any airport surcharge, and check the airport's ground-transport page for "
                 "typical fares or open Uber or Lyft for an upfront quote."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walk.nordic_technique",
     "any": ["technique", "techniques", "proper form", "right form", "good form", "form", "how to use",
             "use the poles", "using the poles", "use my poles", "using my poles", "use poles", "using poles",
             "right way", "proper way", "correct way", "plant the poles", "plant my poles", "arm movement",
             "arm swing", "properly", "correctly", "how do i use", "how should i use"],
     "also": [["nordic", "nordic poles", "walking poles"]],
     "not": ["length", "how long", "height", "size", "tall", "ski", "skiing", "trekking poles", "hiking poles",
             "fishing", "tent"],
     "answers": ["Walk with your normal stride and let each pole swing forward with the opposite arm, right pole "
                 "with left foot, keeping it angled back so the tip lands beside your front heel rather than ahead "
                 "of you. Push down and back through the strap as you pass it, letting your hand open at the end of "
                 "the swing; that push from behind is what works your arms and core."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.air.tokyo_airports",
     "any": ["narita", "haneda"],
     "answers": [_tokyo_airports],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.subway.funding",
     "any": ["paid for", "pay for", "pays for", "funded", "funding", "who pays", "where does the money",
             "financed", "financing", "taxpayer", "taxpayers", "tax money"],
     "also": [["subway", "subways", "metro", "transit", "light rail", "rail line", "train line", "new line",
               "new lines", "subway line", "subway lines", "extension", "expansion", "transit project",
               "transit projects", "high speed rail"]],
     "not": ["fare", "fares", "ticket", "tickets", "my commute", "commuter benefit", "commuter benefits", "pre tax",
             "employer", "pass", "ride", "parking"],
     "answers": ["Mostly with public money from several levels of government: in the US, federal transit grants often "
                 "cover up to about half of a major new line, and the rest comes from state budgets and local "
                 "sales-tax measures that voters approve, usually borrowed as bonds and repaid over decades. Fares "
                 "rarely cover construction, and some cities also tap the rise in land values near new stations, as "
                 "London did for the Elizabeth line."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.taxi.flat_rate",
     "any": ["flat rate", "flat fare", "flat fee", "fixed price", "fixed fare", "fixed rate", "set price",
             "set fare", "flat price", "than the meter", "or the meter", "vs the meter", "instead of the meter"],
     "also": [["taxi", "taxis", "cab", "cabs", "car service", "driver", "airport", "ride", "transfer"]],
     "not": ["shipping", "delivery", "movers", "moving", "plumber", "electrician", "lawyer", "dog walker",
             "mortgage", "loan", "interest"],
     "answers": ["A flat fare is usually a good deal when it's the official one, like New York's $70 between JFK and "
                 "Manhattan or a rate the airport or taxi company posts: it caps the price even if traffic crawls "
                 "and often beats the meter on longer rides. If a driver offers an unofficial flat price instead of "
                 "the meter, it's often padded, so compare it with an Uber quote and agree on the total, tolls "
                 "included, before you set off."],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.car.hatchback_family",
     "any": ["big enough", "enough room", "enough space", "room for", "space for", "fit", "fits", "too small",
             "practical", "work for"],
     "also": [["hatchback", "hatchbacks", "compact car", "small car", "small cars", "subcompact"],
              ["family", "families", "kids", "children", "car seat", "car seats", "baby", "babies", "stroller",
               "family of four", "family of 4", "two kids", "2 kids", "toddler"]],
     "not": ["suv", "suvs", "minivan", "minivans", "crossover", "pickup", "truck"],
     "answers": ["For most families of four, yes: a compact hatchback like a VW Golf, Honda Civic or Toyota Corolla "
                 "hatchback takes two car seats in the back and a folded stroller in the trunk, and the rear seats "
                 "fold down for bigger loads. It gets tight with three car seats across, a bulky stroller plus "
                 "luggage, or week-long road trips, which is where a small SUV or wagon earns its extra space."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.find_routes",
     "any": ["bike friendly", "bike route", "bike routes", "cycling route", "cycling routes", "cycle route",
             "cycle routes", "bike path", "bike paths", "safe route", "safest route", "quiet streets", "quiet roads",
             "bike map", "cycling map", "plan a route", "plan my route", "best route", "route to work",
             "plan a safe"],
     "also": [_BIKE],
     "not": ["mountain bike trail", "mountain bike trails", "mtb", "race", "tour de france", "road trip", "drive",
             "driving", "rental", "rent a bike", "bike share", "scenic", "vacation", "holiday", "tour", "europe"],
     "answers": ["Switch on the cycling layer in Google Maps, or plan with Komoot, Strava or Ride with GPS, which "
                 "steer you onto bike lanes, paths and quieter side streets instead of main roads. Many cities also "
                 "publish a free bike map marking protected lanes and low-traffic routes, and riding the route once "
                 "on a quiet weekend shows you the tricky junctions before your first commute."],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.carpool.lane_hours",
     "any": ["hours", "what time", "what times", "when are", "when is", "all day", "24 7", "24 hours", "weekend",
             "weekends", "at night", "off peak", "rush hour only", "in effect", "in force", "times", "days"],
     "also": [["carpool lane", "carpool lanes", "hov", "hov lane", "hov lanes", "diamond lane", "diamond lanes",
               "high occupancy", "transit lane"]],
     "not": ["fine", "fines", "ticket", "baby", "toddler", "electric", "ev", "motorcycle", "motorcycles",
             "benefits", "how many people"],
     "answers": ["It depends on the road, and the signs along the lane spell it out: many carpool lanes apply only "
                 "at weekday rush hours, such as 6 to 9 a.m. and 3 to 7 p.m., and are open to every driver the rest "
                 "of the time, while others, including most of Los Angeles's, are carpool-only around the clock. If "
                 "no hours are posted, assume the rule applies all day, every day."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.commute.benefits_required",
     "any": ["have to offer", "required to offer", "required to provide", "have to provide", "must offer",
             "must provide", "obligated", "mandatory", "required by law", "the law", "legally required", "legally",
             "law"],
     "also": [["commuter benefit", "commuter benefits", "transit benefit", "transit benefits", "commuter program",
               "commuting benefits", "transit pass", "transit passes", "pre tax transit"]],
     "answers": ["In most of the US it's optional, but a handful of places require it: New York City, San Francisco "
                 "and the wider Bay Area, Seattle, Washington DC and New Jersey make employers above a set size, "
                 "often 20 workers, offer a pre-tax transit benefit or something similar. Elsewhere, ask HR anyway, "
                 "since many companies offer it voluntarily: it lowers their payroll taxes as well as yours."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bus.senior_fares",
     "any": ["senior", "seniors", "senior citizen", "senior citizens", "older adults", "pensioner", "pensioners",
             "retiree", "retirees", "over 65", "65 and over", "65 and older", "elderly", "older people",
             "state pension age", "freedom pass", "grandpa", "grandma", "grandmother", "grandfather",
             "grandparents"],
     "also": [["bus", "buses", "transit", "subway", "metro", "train", "trains", "tram", "fare", "fares",
               "public transport", "public transportation"],
              ["free", "discount", "discounts", "discounted", "cheaper", "reduced", "half price", "half fare",
               "senior fare", "concession", "pay", "cost"]],
     "not": ["paratransit", "wheelchair", "door to door", "can not drive", "cannot drive", "stopped driving",
             "student", "students", "school"],
     "answers": ["Usually not free, but much cheaper: US transit systems that get federal money must charge riders "
                 "65 and over no more than half fare outside rush hours, many give reduced fares all day with a "
                 "senior or Medicare card, and a few, like Pennsylvania's local buses, are free for seniors. In "
                 "England, the older person's bus pass gives free off-peak bus travel from state pension age."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.city.train_or_taxi_speed",
     "any": ["faster", "quicker", "quickest", "fastest", "slower", "save time"],
     "also": [["train", "trains", "metro", "subway", "rail", "airport express", "express train", "light rail"],
              ["taxi", "taxis", "cab", "cabs", "uber", "lyft", "rideshare", "car service"]],
     "not": ["cheaper", "cheapest", "cost", "costs", "price", "money", "fastest train", "high speed", "bullet"],
     "answers": ["At busy times the train usually wins: airport and downtown trains run on their own tracks, so they "
                 "keep to the timetable while a taxi crawls through rush-hour traffic, and most airport rail links "
                 "reach the center in 20 to 40 minutes. A taxi is quicker late at night, with heavy bags or a group, "
                 "or when you're staying far from a station, so compare both in Google Maps for your arrival time."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.road_trip.gas_cost",
     "any": ["gas", "fuel", "petrol", "gas money", "gas cost", "fuel cost", "spend on gas", "gas budget",
             "fuel budget"],
     "also": [["cross country", "across the country", "coast to coast", "road trip", "long drive", "drive across",
               "across the us", "across america", "cross the country"],
              ["how much", "cost", "costs", "budget", "spend", "price", "expensive", "estimate", "afford"]],
     "not": ["save", "saving", "better gas mileage", "ev", "electric", "charging", "split", "splitting",
             "share gas", "gas station", "where to stop"],
     "answers": ["Divide the miles by your car's mpg and multiply by the gas price: a coast-to-coast drive of about "
                 "2,800 miles takes roughly 95 gallons at 30 mpg, so around $330 at $3.50 a gallon, and closer to "
                 "$500 in a 20-mpg SUV, plus side trips. GasBuddy's trip cost calculator does the sum for your exact "
                 "route and shows cheaper stations along the way."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.road_trip.cross_country_stops",
     "any": ["must see", "must sees", "stops", "places to stop", "worth stopping", "stop along the way",
             "see along the way", "sights", "highlights", "attractions", "detour", "detours", "best places",
             "what to see", "things to see"],
     "also": [["cross country", "across the country", "coast to coast", "across the us", "across america",
               "drive across", "cross the country", "east coast to west coast", "west coast to east coast"]],
     "not": ["gas", "charging", "ev", "rest stop", "rest stops", "bathroom", "truck stop", "how often", "break",
             "breaks", "stay awake", "safe", "ski", "skiing", "running", "race", "meet", "team", "season", "flight",
             "flights"],
     "answers": ["On a northern route, think Chicago, the Badlands and Mount Rushmore in South Dakota, then "
                 "Yellowstone and Grand Teton; on a southern one, Nashville or New Orleans, the Grand Canyon, "
                 "Monument Valley and Las Vegas, with Zion an easy detour off I-15. Old Route 66 adds diners, neon "
                 "motels and the Cadillac Ranch in Amarillo. Two or three national parks plus a big city or two "
                 "make a good mix."],
     "ask": "",
     "weight": 0.15},
]
