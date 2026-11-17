"""Snags and side questions of everyday travel (task #597): something dropped on the tracks, a bus
that drives past the stop, a carpool partner who keeps you waiting, bundling car insurance, being
ticketed for driving too slowly, flashing traffic lights, walking home after dark, a daily step
target and the smoothest seat in turbulence.

transit_aspects.py answers flagging a bus down and how far back to stand on a platform;
driving.py answers why jams form and what a steady yellow light means."""

_ITEMS = ["phone", "phones", "keys", "key", "wallet", "bag", "purse", "earbud", "earbuds", "airpod", "airpods",
          "headphones", "glasses", "sunglasses", "card", "ticket", "hat", "umbrella", "something", "ring", "toy",
          "laptop", "book", "stuff", "item", "things", "scarf", "glove", "shoe"]

_CARPOOL = ["carpool", "carpools", "carpooling", "car pool", "car pooling", "carpool buddy", "carpool partner",
            "ride share", "rideshare", "ride to work", "rides to work", "lift to work", "lifts to work",
            "drives me to work", "drive me to work", "drive to work together", "commute together", "ride in together",
            "picks me up", "pick me up", "picking me up", "picked me up"]

_LIGHT_NOT = ["dashboard", "engine", "router", "modem", "battery", "charger", "phone", "smoke", "alarm", "printer",
              "tv", "laptop", "fridge", "washer", "dryer", "dishwasher", "microwave", "oven", "xbox", "playstation",
              "camera", "school bus", "ambulance", "police", "siren", "christmas", "my house", "headlight",
              "headlights", "led", "bulb", "bulbs", "lamp", "eye", "eyes", "vision", "smoke detector"]


def _flashing(turn, ctx):
    words = turn.wordset
    red = "red" in words
    yellow = not words.isdisjoint(("yellow", "amber", "orange"))
    if "why" in words or "night" in words or (red and yellow):
        return ("Late at night many signals switch to flashing because traffic is too light for a full cycle: "
                "flashing yellow on the main road means slow down and go ahead with care, and flashing red on the "
                "side street works like a stop sign, so nobody sits at a red light facing an empty road.")
    if red:
        return ("A blinking red works the same as a stop sign: stop completely, wait your turn, and pull out once "
                "nobody is coming. Signals flash red overnight on quiet side streets or while they're being "
                "repaired, and a light that's completely dark counts as an all-way stop.")
    return ("A flashing yellow means slow down and go ahead with care, giving way to anyone already in the "
            "intersection or the crosswalk; you don't have to stop. A flashing yellow arrow lets you turn left once "
            "oncoming cars and walkers are clear.")


_YES_NO_START = ("is ", "are ", "should ", "would ", "will ", "do ", "does ", "can ")


def _night_walk(turn, ctx):
    tips = ("stick to busy, well-lit main streets even if it takes a few minutes longer, keep your phone put away "
            "and one ear free, and walk like you know where you're going. Share your live location with a friend, "
            "and if a block feels wrong, step into an open shop and call a ride.")
    if (turn.focus or turn.text).lower().startswith(_YES_NO_START):
        return "It depends on the area, but you can make it a lot safer: " + tips
    return tips[0].upper() + tips[1:]


def _steps(turn, ctx):
    if not turn.wordset.isdisjoint(("mile", "miles", "km", "kilometer", "kilometers", "kilometre", "kilometres")):
        return ("A mile is roughly 2,000 to 2,500 steps and a kilometer about 1,300 to 1,500, depending on your "
                "stride: taller people and brisk walkers cover it in fewer steps.")
    return ("Around 7,000 to 10,000 steps a day is a good target for most adults: the health payoff climbs steeply "
            "up to about 7,000 or 8,000 and levels off near 10,000, a little lower for people over 60. If you're "
            "nearer 4,000 now, add about 1,000 a day every week or two rather than jumping straight to 10,000.")


ENTRIES = [
    {"id": "transport.transit.dropped_on_tracks",
     "any": ["the tracks", "train tracks", "subway tracks", "metro tracks", "railway tracks", "railroad tracks",
             "rail tracks", "tube tracks", "track bed", "trackbed", "down the gap", "into the gap",
             "between the train and the platform", "off the platform", "under the train", "on the rails",
             "onto the rails"],
     "also": [["drop", "drops", "dropped", "dropping", "fell", "fall", "falls", "fallen", "slipped", "knocked",
               "lost", "blew", "rolled"],
              _ITEMS],
     "not": ["model train*", "toy train*", "race track", "running track", "train set", "playlist", "music", "song",
             "songs", "album", "spotify", "audio", "cover your tracks"],
     "answers": ["Don't climb down for it, however close it looks: trains can arrive within seconds and many lines "
                 "have a live third rail. Tell station staff or use the platform help point instead; workers fish "
                 "phones and keys out with long grabber tools between trains, sometimes right away and sometimes "
                 "after service ends, and anything else goes to lost property."],
     "ask": ""},
    {"id": "transport.bus.passed_by",
     "any": ["drove past", "drives past", "drive past", "driving past", "drove right past", "drives right past",
             "drove straight past", "drives straight past", "drove by", "drives by", "drove right by", "went past",
             "goes past", "went right past", "went straight past", "passed me", "passes me", "passed us",
             "passed right by", "passed me by", "did not stop", "does not stop", "never stopped", "would not stop",
             "will not stop", "skipped my stop", "skips my stop", "skip my stop", "skipped the stop", "skip the stop", "skipped me", "left me behind",
             "kept going", "keeps going", "kept driving", "pass up", "passed up", "pass ups"],
     "also": [["bus", "buses", "bus driver", "streetcar", "tram", "shuttle"]],
     "not": ["school bus", "taxi", "cab", "uber", "lyft", "ambulance", "police", "driving test", "bus stop sign"],
     "weight": 0.12,
     "answers": ["That's called a pass-up, and it's worth reporting: note the time, the stop and the route, plus the "
                 "bus number if you caught it, and send it through the transit agency's app, website or customer "
                 "line. Next time stand at the curb where the driver can see you and wave as it comes, and check the "
                 "live tracker, since a full bus often has another close behind."],
     "ask": ""},
    {"id": "transport.carpool.late_partner",
     "any": ["always late", "is late", "are late", "running late", "late again", "late every", "keeps being late",
             "keep being late", "shows up late", "show up late", "makes me late", "making me late", "made me late",
             "never on time", "never ready", "not ready", "keeps me waiting", "keep me waiting", "kept me waiting",
             "wait for him", "wait for her", "wait for them", "waiting for him", "waiting for her",
             "waiting for them", "always waiting", "minutes late"],
     "also": [_CARPOOL],
     "not": ["kids", "children", "son", "daughter", "custody", "school", "daycare", "meeting", "meetings", "class",
             "rent", "payment", "paycheck", "period", "flight", "date", "uber", "lyft", "taxi", "cab"],
     "answers": ["Set one clear rule together: a wait limit, say five minutes, and a text by a fixed time whenever "
                 "anyone's running behind. If it keeps happening, say it plainly and privately, like 'I need to be "
                 "at my desk by 8:30, can we leave 10 minutes earlier?', and if nothing changes, it's fair to drive "
                 "yourself on those days or find another carpool."],
     "ask": ""},
    {"id": "transport.insurance.bundle",
     "any": ["bundle", "bundles", "bundling", "bundled", "multi policy", "multipolicy", "multi car", "same insurer",
             "same company", "same provider", "one insurer", "combine", "combined", "combining"],
     "also": [["insurance", "insurer", "insurers", "policy", "policies", "coverage", "premium", "premiums"],
              ["car", "cars", "auto", "home", "house", "homeowners", "renters", "renter", "condo", "vehicle",
               "vehicles", "motorcycle"]],
     "not": ["health insurance", "travel insurance", "pet insurance", "dental", "internet", "cable", "phone plan"],
     "answers": ["Usually, yes: most insurers take about 5 to 25% off when your car and home or renters policies are "
                 "with them, and putting a second car on the same policy often saves more. A bundle isn't always the "
                 "cheapest, though, since a standalone policy elsewhere can still beat it, so get quotes both ways "
                 "and compare the totals before you switch."],
     "ask": ""},
    {"id": "transport.road.too_slow",
     "any": ["too slow", "too slowly", "driving slow", "drive slow", "drives slow", "driving slowly", "drive slowly",
             "slow drivers", "slow driver", "slower than the speed limit", "below the speed limit",
             "under the speed limit", "under the limit", "below the limit", "minimum speed", "minimum speeds",
             "speed minimum", "impeding traffic", "holding up traffic"],
     "also": [["ticket", "tickets", "fine", "fines", "fined", "illegal", "legal", "law", "laws", "allowed",
               "pulled over", "get pulled", "cop", "cops", "police", "minimum speed", "minimum speeds",
               "speed minimum", "impeding traffic"]],
     "not": ["internet", "wifi", "computer", "laptop", "phone", "metabolism", "walk", "walking", "runner", "running",
             "learner", "elderly", "my dad", "my mom", "my father", "my mother", "grandpa", "grandma"],
     "answers": ["Yes, it can happen. Many highways post a minimum speed, often 40 or 45 mph, and most US states let "
                 "police ticket a driver who goes so far below the flow of traffic that it holds others up, "
                 "especially in the left lane. If you'd rather take it slower, stay in the right lane and keep at or "
                 "above the posted minimum."],
     "ask": ""},
    {"id": "transport.street.flashing_signal",
     "any": ["flash", "flashes", "flashing", "blink", "blinks", "blinking"],
     "also": [["yellow", "amber", "red", "orange"],
              ["traffic light", "traffic lights", "light", "lights", "signal", "signals", "stoplight", "stoplights",
               "stop light", "stop lights", "intersection", "intersections"]],
     "not": _LIGHT_NOT,
     "answers": [_flashing],
     "ask": ""},
    {"id": "transport.walking.night_safety",
     "any": ["at night", "after dark", "late at night", "night time", "nighttime", "in the dark", "late night"],
     "also": [["walk", "walking", "walks", "walk home", "walking home", "on foot", "stroll", "strolling"],
              ["safe", "safer", "safely", "safety", "unsafe", "dangerous", "danger", "alone", "by myself",
               "on my own", "scared", "nervous", "worried", "afraid", "precautions"]],
     "not": ["dog", "dogs", "puppy", "sleepwalk*", "baby", "sleep", "sleeping", "insomnia", "run", "running", "jog",
             "jogging", "bike", "biking", "cycling", "hike", "hiking", "trail", "trails", "camping", "drive",
             "driving"],
     "answers": [_night_walk],
     "ask": ""},
    {"id": "transport.walking.steps_target",
     "any": ["how many steps", "steps a day", "steps per day", "steps each day", "steps every day", "steps daily",
             "daily steps", "daily step", "step goal", "step count", "step target", "10000 steps", "10 000 steps",
             "10k steps"],
     "also": [["walk", "walking", "walks", "a day", "per day", "daily", "each day", "every day", "should i", "aim",
               "goal", "target", "healthy", "enough", "mile", "miles", "km", "kilometer", "kilometers", "kilometre",
               "kilometres"]],
     "weight": 0.1,
     "not": ["dance", "stairs", "staircase", "recipe", "process", "steps to", "first steps", "baby", "toddler",
             "program", "12 steps", "twelve steps", "tower", "temple", "pyramid", "climb", "dog", "dogs"],
     "answers": [_steps],
     "ask": ""},
    {"id": "transport.air.turbulence_seat",
     "any": ["turbulence", "bumpy", "bumps", "bumpiness"],
     "also": [["seat", "seats", "sit", "sitting", "row", "rows", "where to sit", "where should i sit", "which part",
               "part of the plane", "best place", "front", "back", "wing", "wings", "middle"],
              ["plane", "planes", "flight", "flights", "flying", "fly", "airplane", "aeroplane", "jet", "cabin",
               "airline", "aircraft"]],
     "not": ["road", "car", "bus", "boat", "ship", "ferry", "cruise", "train"],
     "weight": 0.12,
     "answers": ["Sit over the wings, roughly the middle rows of the cabin: the plane pivots around that point, so "
                 "you feel the least bouncing there, while the last few rows get bounced the most and the front "
                 "rows are a close second. Wherever you sit, keep your belt loosely fastened whenever you're in "
                 "your seat."],
     "ask": ""},
]
