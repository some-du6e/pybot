"""More walking, cycling, train, plane and car asks (task #564): riding on the sidewalk, how far
is too far to bike to work, starting a walking group, being seen on a night walk, Nordic walking
and sore knees, high-speed versus regional trains, how big an A380 is, fixing a misspelled name
on a plane ticket, and a hatchback or a small SUV for the city.

bike_walk_aspects.py answers bike-commute kit and poles; rail_scenic.py answers scenic routes."""

_BIKE = ["bike", "bikes", "bicycle", "bicycles", "biking", "cycling", "cycle", "cyclist", "cyclists", "ebike",
         "e bike", "ride my bike", "riding my bike"]


def _nordic(turn, ctx):
    if turn.has_any(("calorie", "calories", "burn", "burns", "weight", "lose weight", "workout", "harder")):
        return ("Nordic walking burns roughly 20% more calories than ordinary walking at the same pace, because "
                "pushing on the poles works your arms, shoulders and core too, yet it doesn't feel much harder.")
    return ("For most people, yes: the poles take some of your weight and impact off the knees, hips and ankles, "
            "especially going downhill, and give you extra stability, which is why it's often suggested for "
            "arthritis and knee trouble. Get poles of the right length, keep a natural stride, and start on flat "
            "paths for 20 to 30 minutes.")


ENTRIES = [
    {"id": "transport.bike.sidewalk_riding",
     "any": ["sidewalk", "sidewalks", "pavement", "footpath", "on the path"],
     "also": [_BIKE + ["scooter", "e scooter"],
              ["legal", "illegal", "allowed", "against the law", "okay", "ok", "can i", "is it", "should i",
               "instead of", "safer"]],
     "not": ["park on the sidewalk", "parking", "shovel", "snow", "chalk", "skateboard", "walk my dog", "walking",
             "stroller", "kid", "kids", "child", "children", "toddler", "learn", "learning", "son", "daughter"],
     "answers": ["It depends on where you live: many US cities ban riding on the sidewalk downtown or in business "
                 "districts but allow it elsewhere, and some leave it to signs; in the UK it's illegal everywhere. "
                 "Where it's allowed, ride at walking pace, give way to pedestrians and watch for cars at driveways "
                 "and corners, where most sidewalk crashes happen."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bike.commute_distance",
     "any": ["too far", "how far", "miles each way", "mile each way", "km each way", "kilometers each way",
             "miles away", "mile commute", "km commute", "distance", "long way", "far away"],
     "also": [_BIKE, ["work", "commute", "commuting", "office", "job", "school", "campus"]],
     "not": ["walk", "walking", "run", "running", "drive", "driving", "car", "bus", "train", "electric scooter"],
     "answers": ["Ten miles is a 45-minute to one-hour ride at an easy 10 to 12 mph, very doable for a beginner but "
                 "tiring at first; most people find up to about 5 miles easy from day one. Start with a couple of "
                 "days a week, or ride in and take the bus home, and you'll build up within a month. An e-bike makes "
                 "even 10 to 15 miles an easy, sweat-free commute."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walking.start_group",
     "any": ["start a walking group", "starting a walking group", "start a walking club", "starting a walking club",
             "organize a walking group", "organise a walking group", "run a walking group", "create a walking group",
             "form a walking group", "set up a walking group", "my own walking group", "walking group",
             "walking club"],
     "also": [["start", "starting", "organize", "organise", "organizing", "run", "create", "form", "set up",
               "get people", "join", "members", "attract", "own"]],
     "not": ["find a walking group", "join a walking group", "looking for", "near me", "bring", "wear"],
     "answers": ["Pick a regular day and time and an easy, safe loop of 30 to 60 minutes with a clear meeting spot, "
                 "then post it on Nextdoor, local Facebook groups and Meetup, and pin a flyer at the library or "
                 "coffee shop. Bring a couple of friends to the first walk so it doesn't look empty, keep the pace "
                 "friendly for everyone, and start a group chat so people keep coming back."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.walking.be_seen_at_night",
     "any": ["wear", "wearing", "be seen", "visible", "visibility", "see me", "reflective", "light", "lights"],
     "also": [["walk", "walking", "walks", "walk home", "jog", "jogging", "run", "running", "pedestrian"],
              ["dark", "night", "after dark", "at night", "evening", "evenings", "early morning", "winter"],
              ["wear", "wearing", "be seen", "visible", "visibility", "see me", "reflective", "drivers"]],
     "not": ["sleep", "dog", "dogs", "headphones", "earbuds", "music"],
     "answers": ["Bright or white clothes help, but reflective gear is what headlights actually pick up: a "
                 "reflective vest, armband or strips on your ankles and shoes, since moving feet catch a driver's "
                 "eye. Add a small clip-on LED light or a headlamp so you're seen from much farther away, and walk "
                 "facing traffic where there's no sidewalk."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walking.nordic_benefits",
     "any": ["nordic walking", "nordic walk", "nordic poles", "knee", "knees", "joint", "joints", "hip", "hips",
             "arthritis", "back pain", "calorie", "calories", "burn", "burns"],
     "also": [["nordic walking", "nordic walk", "nordic poles", "walking poles"],
              ["knee", "knees", "joint", "joints", "hip", "hips", "arthritis", "back pain", "easier on", "impact",
               "calorie", "calories", "burn", "burns", "weight", "lose weight"]],
     "not": ["how long", "length", "height", "size"],
     "answers": [_nordic],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.rail.high_speed_vs_regional",
     "any": ["high speed", "high speed train", "high speed trains", "regional", "regional train", "regional trains",
             "intercity", "local train", "local trains", "slow train", "slow trains"],
     "also": [["high speed", "fast train", "fast trains", "tgv", "ice train", "ice trains", "frecciarossa",
               "ave train", "ave trains", "renfe", "eurostar", "intercity"],
              ["regional", "local train", "local trains", "slow train", "slow trains", "commuter train",
               "commuter trains", "regular train", "regular trains"]],
     "not": ["internet", "wifi", "broadband", "data", "airline", "airlines", "flight", "flights"],
     "answers": ["High-speed trains like France's TGV, Germany's ICE, Italy's Frecciarossa and Spain's AVE run at "
                 "250 to 320 km/h between big cities, usually need a reserved seat (an extra fee on a rail pass) and "
                 "cost more when booked late. Regional trains are slower and stop at small towns, but they're cheap "
                 "with fixed fares, need no reservation, and you can just buy a ticket and hop on; validate it "
                 "before boarding in Italy."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.air.a380_size",
     "any": ["a380", "a 380", "airbus a380", "superjumbo", "super jumbo", "double decker plane",
             "double decker planes", "double decker jet"],
     "not": ["model", "lego", "toy"],
     "answers": ["Yes, it's the biggest passenger plane ever built: a full double-decker about 73 m (239 ft) long "
                 "with an 80 m (262 ft) wingspan, usually carrying 500 to 600 people, against about 350 on a Boeing "
                 "777. It feels quiet and roomy, and boarding usually uses two or three jet bridges at once, so "
                 "getting on is quicker than you'd think."],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.air_tickets.name_typo",
     "any": ["misspelled", "misspelt", "spelled wrong", "spelt wrong", "wrong name", "typo", "typos", "name change",
             "change the name", "change my name", "name on my ticket", "name on the ticket", "name on my booking",
             "name on the booking", "spelling", "wrong spelling", "maiden name", "middle name"],
     "also": [["ticket", "tickets", "flight", "flights", "booking", "boarding pass", "airline", "airlines",
               "reservation", "plane"]],
     "not": ["passport renewal", "concert", "train", "hotel", "email", "username"],
     "answers": ["Usually, yes: call the airline, or the travel site if you booked through one, as soon as possible. "
                 "Most fix small mistakes, like a letter or two, a swapped first and last name or a missing middle "
                 "name, for free or a small fee, because the name has to match your ID at security. Changing it to "
                 "a different person isn't allowed, and fixing it within 24 hours of booking is easiest."],
     "ask": "",
     "weight": 0.1},
    {"id": "vehicles.cars.hatchback_vs_suv",
     "any": ["hatchback", "hatchbacks", "hatch back"],
     "also": [["suv", "suvs", "crossover", "crossovers", "small suv", "compact suv"]],
     "not": ["sedan", "sedans", "truck", "trucks", "minivan"],
     "answers": ["For city driving a hatchback usually wins: it's shorter and lower, so it's easier to park and turn "
                 "in tight streets, uses less fuel and costs less to buy and insure, and with the back seats folded "
                 "it carries a surprising amount. A small SUV gives you a higher seat, a bit more cargo room and "
                 "often all-wheel drive, which helps with potholes, snow or a growing family."],
     "ask": "",
     "weight": 0.1},
]
