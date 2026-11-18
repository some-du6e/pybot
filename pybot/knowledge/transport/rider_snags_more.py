"""More everyday travel snags (task #597): a missed flight, walking where there's no sidewalk and
which way to ride a bike, how long a yellow light lasts, a train stuck between stations, spotting a licensed taxi, couchettes
versus sleeper cabins, stopping for people in a crosswalk and how far young kids can hike.

flight_day.py answers missed connections; getting_around.py answers what age kids can walk or cross
alone; trip_more.py answers what to pack for a kids' trail walk."""

_KIDS = ["kid", "kids", "child", "children", "toddler", "toddlers", "year old", "year olds", "son", "daughter",
         "little ones", "preschooler", "preschoolers", "grandkids"]

_YES_NO_START = ("is ", "are ", "should ", "would ", "do ", "does ", "can ", "must ")


def _facing_traffic(turn, ctx):
    tip = ("where there's no sidewalk, walk on the left edge facing oncoming traffic (the right edge in countries "
           "that drive on the left), so you see cars coming and can step aside. Go single file, stay on the shoulder "
           "or grass, and wear something bright or reflective at dusk; the one exception is a blind bend, where the "
           "outside of the curve is safer.")
    if turn.has_any(("dog", "dogs", "puppy")):
        tip += " Keep your dog on a short leash on the side away from the cars."
    if (turn.focus or turn.text).lower().startswith(_YES_NO_START):
        return "Yes: " + tip
    return tip[0].upper() + tip[1:]


_CYCLE = ["bike", "bikes", "biking", "bicycle", "bicycles", "cycling", "cyclist", "cyclists", "ebike", "e bike",
          "scooter", "scooters"]

ENTRIES = [
    {"id": "transport.flight_day.missed_flight",
     "any": ["miss my flight", "missed my flight", "miss the flight", "missed the flight", "miss our flight",
             "missed our flight", "missing my flight", "miss a flight", "missed a flight", "late for my flight",
             "late for our flight", "too late to board", "gate closed", "gate was closed", "no show",
             "flat tire rule"],
     "not": ["connection", "connecting", "layover", "transfer", "second flight"],
     "answers": ["Contact the airline right away, ideally before the plane leaves: many will move you to the next "
                 "flight for free or a small fee if you turn up or call within a couple of hours, while simply not "
                 "showing can cancel the rest of your ticket, return flight included. On basic economy or budget "
                 "airlines you may have to buy a new ticket, so ask the agent what they can do before booking "
                 "anything."],
     "ask": ""},
    {"id": "transport.walking.facing_traffic",
     "any": ["facing traffic", "against traffic", "against the traffic", "toward traffic", "towards traffic",
             "toward oncoming traffic", "towards oncoming traffic", "facing oncoming traffic", "with traffic",
             "with the traffic", "no sidewalk", "no sidewalks", "no pavement", "without a sidewalk",
             "without sidewalks", "which side of the road", "what side of the road", "which side of the street",
             "what side of the street"],
     "also": [["walk", "walking", "walker", "walkers", "jog", "jogging", "run", "running", "runner", "on foot",
               "pedestrian", "pedestrians", "stroller"]],
     "not": ["bike", "bikes", "biking", "cycling", "cyclist", "cyclists", "ride", "riding", "drive", "driving",
             "scooter", "skateboard", "horse"],
     "answers": [_facing_traffic],
     "ask": ""},
    {"id": "transport.cycling.with_traffic",
     "any": ["against traffic", "against the traffic", "facing traffic", "with traffic", "with the traffic",
             "toward traffic", "towards traffic", "wrong way", "wrong side of the road", "which side of the road",
             "what side of the road", "which side of the street", "what side of the street", "which direction"],
     "also": [_CYCLE + ["ride", "riding"]],
     "not": ["walk", "walking", "jog", "jogging", "run", "running", "pedestrian", "pedestrians", "horse", "stroller",
             "driving", "car"],
     "weight": 0.1,
     "answers": ["Ride with traffic, on the same side as the cars: the right in the US and most of Europe, the left in "
                 "the UK and Australia. Riding against traffic is illegal in most places and causes a lot of crashes, "
                 "because drivers pulling out or turning look the other way and you close on each other twice as "
                 "fast; it's the opposite of walking, where you face oncoming traffic."],
     "ask": ""},
    {"id": "transport.driving.yellow_duration",
     "any": ["how long", "how many seconds", "seconds", "duration", "last", "lasts", "length", "timing", "timed"],
     "also": [["yellow", "amber"],
              ["light", "lights", "signal", "signals", "stoplight", "stoplights", "traffic"]],
     "not": ["fog", "dashboard", "engine", "led", "bulb", "bulbs", "lamp", "plant", "plants", "sunlight", "flashing",
             "blinking", "flash", "blink", "jacket", "jackets", "fever", "skin", "teeth", "paint", "banana"],
     "answers": ["Usually 3 to 6 seconds: engineers time it to the speed limit, roughly a second for every 10 mph, so "
                 "about 3 seconds on a 30 mph street and 5 or 6 on a 55 mph road. In most US states you're within the "
                 "law if your front wheels cross the stop line before the light turns red."],
     "ask": ""},
    {"id": "transport.rail.stuck_train",
     "any": ["stuck in a tunnel", "stuck in the tunnel", "stopped in a tunnel", "stopped in the tunnel",
             "stuck between stations", "stopped between stations", "stuck underground", "train is stuck",
             "train gets stuck", "train got stuck", "stuck on the train", "stuck on a train", "stuck on the subway",
             "stuck on a subway", "stuck on the metro", "train broke down", "train breaks down", "trapped on",
             "evacuate", "evacuated", "evacuation"],
     "also": [["train", "trains", "subway", "metro", "tube", "underground", "tunnel", "tunnels", "carriage"]],
     "not": ["toy", "model", "dream", "dreams", "movie", "film", "game", "plane", "flight", "building", "fire drill",
             "hurricane", "elevator"],
     "answers": ["Stay on the train and stay put: a train stopped between stations is usually held for a signal or a "
                 "train ahead and moves again within minutes, and the crew will make announcements. Don't force the "
                 "doors or step onto the tracks; save the emergency intercom for real trouble like someone fainting "
                 "or smoke, and if the train has to be emptied, staff will walk everyone out."],
     "ask": ""},
    {"id": "transport.taxi.licensed_check",
     "any": ["licensed", "licenced", "legit", "legitimate", "real taxi", "real cab", "official taxi", "official cab",
             "fake taxi", "fake cab", "unlicensed", "unlicenced", "unmarked", "gypsy cab", "illegal taxi",
             "illegal cab", "pirate taxi", "tout", "touts"],
     "also": [["taxi", "taxis", "cab", "cabs", "taxi driver", "cab driver", "minicab", "minicabs"]],
     "not": ["uber", "lyft", "become", "apply", "start a", "my own taxi", "insurance", "how much"],
     "weight": 0.2,
     "answers": ["Check for the official signs: a roof light, the company name and a license or medallion number on "
                 "the car, a working meter, and the driver's ID card on display inside. At airports and stations, "
                 "take one from the official rank or queue, wave off anyone offering a ride inside the terminal, and "
                 "snap a photo of the plate before you get in."],
     "ask": ""},
    {"id": "transport.rail.couchette",
     "any": ["couchette", "couchettes"],
     "answers": ["A couchette is a shared compartment of four or six fold-down bunks with a sheet, pillow and "
                 "blanket, often with strangers, while a sleeper is a private cabin for one to three people with "
                 "proper beds, a washbasin and sometimes a shower. A couchette costs roughly half as much; pick the "
                 "sleeper if you want privacy and real sleep, or book a whole couchette if you're a family of four."],
     "ask": ""},
    {"id": "transport.driving.crosswalk_yield",
     "any": ["crosswalk", "crosswalks", "zebra crossing", "zebra crossings", "pedestrian crossing",
             "pedestrian crossings", "crossing pedestrians", "pedestrians crossing", "people crossing"],
     "also": [["stop for", "yield", "yield to", "give way", "have to stop", "do i have to", "must i", "right of way",
               "should i stop", "required to stop", "legally", "law", "ticket"]],
     "not": ["teach", "child", "kids", "daughter", "son", "school", "walk to", "dog"],
     "answers": ["Yes: drivers in every US state have to yield to people in a crosswalk, marked or unmarked, and many "
                 "states require a full stop while someone is in your half of the road or about to step in. Stop "
                 "far enough back that the next lane can see them too, and never pass a car that's stopped at a "
                 "crosswalk."],
     "ask": ""},
    {"id": "transport.walking.kids_hike_distance",
     "any": ["how far", "how long", "how many miles", "how many km", "how many kilometers", "distance", "too far",
             "too long"],
     "also": [_KIDS, ["hike", "hikes", "hiking", "trail", "trails", "nature walk", "walk", "walks", "walking"]],
     "not": ["school", "bus stop", "alone", "by themselves", "on their own", "drive", "car", "flight", "bike",
             "biking", "swim", "swimming", "treadmill", "stroller", "learn to walk", "start walking", "baby"],
     "answers": ["A rough guide is half a mile to a mile per year of age on an easy trail, so most 5-year-olds manage "
                 "2 to 4 miles with breaks, and younger kids less. Pick a loop with a payoff like a creek, a lookout "
                 "or a picnic spot, let them set the pace, and turn back while they're still having fun."],
     "ask": ""},
]
