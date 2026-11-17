"""Everyday street and transit asks with no answer before (task #450): traffic and the environment,
what traffic-light colors, arrows and flashing lights mean and why those colors, booking a ride to
the airport, planned maintenance and track work on a transit line, and what to wear for a day on
foot in a city."""

_LIGHTS = ["traffic light", "traffic lights", "traffic signal", "traffic signals", "stoplight", "stoplights",
           "stop light", "stop lights"]

ENTRIES = [
    {"id": "transport.street.traffic_environment",
     "any": ["environment", "environmental", "pollution", "pollute", "polluting", "pollutes", "emissions", "carbon",
             "co2", "climate", "air quality", "smog", "greenhouse", "eco", "planet"],
     "also": [["traffic", "traffic jam", "traffic jams", "congestion", "congested", "rush hour", "gridlock", "idling",
               "idle", "stop and go"]],
     "not": ["website", "web", "air traffic", "internet", "noise"],
     "answers": ["Traffic is hard on the environment: stop-and-go driving and idling burn more fuel per mile than "
                 "steady driving, so jams pump out extra CO2 along with the nitrogen oxides and fine particles behind smog and asthma, and people living "
                 "near busy roads breathe the most of it. Transportation is the largest source of greenhouse gases in "
                 "the US, about 28%, so carpooling, transit, cycling and EVs all help."],
     "ask": ""},
    {"id": "transport.street.light_colors",
     "any": _LIGHTS,
     "also": [["color", "colors", "colour", "colours", "three", "four", "3", "4", "arrow", "arrows", "mean", "means",
               "meaning", "stand for"]],
     "not": ["invent*", "history", "first", "who made", "timed", "timing", "sensor", "sensors", "broken", "camera",
             "right on red", "christmas", "string lights", "decor*"],
     "answers": ["Standard traffic lights have three colors: red means stop, yellow (amber) means the light is about to "
                 "turn red, so stop if you safely can, and green means go when the way is clear. Lights with a fourth "
                 "section add turn arrows: a green arrow gives you a protected turn, a flashing yellow arrow lets you "
                 "turn after yielding to oncoming traffic, and a red arrow means no turning yet."],
     "ask": ""},
    {"id": "transport.street.light_color_choice",
     "any": _LIGHTS,
     "also": [["why", "reason", "how come", "chosen", "picked", "chose"],
              ["red", "green", "yellow", "amber", "color", "colors", "colour", "colours"]],
     "not": ["three", "four", "3", "4", "arrow", "arrows", "flash", "flashes", "flashing", "blink", "blinks", "blinking", "others", "some", "longer", "long",
             "so long", "wait"],
     "answers": ["Traffic lights borrowed their colors from railway signals: red has long meant danger and can be seen "
                 "from far away, so it means stop, and green became the go color after railroads dropped white, which "
                 "was too easy to confuse with other lights. Yellow sits between as the warning because it stands out "
                 "from both, and red is always on top so color-blind drivers can tell by position."],
     "ask": ""},
    {"id": "transport.street.flashing_red",
     "any": ["flashing red", "blinking red", "red light flashing", "red lights flashing", "flashing red light",
             "flashing red lights", "traffic lights are out", "traffic light is out", "signal is out",
             "signals are out"],
     "also": [_LIGHTS + ["light", "lights", "intersection", "intersections", "signal", "signals", "drive", "driving",
                         "driver"]],
     "not": ["dashboard", "engine", "router", "modem", "battery", "charger", "phone", "smoke", "alarm", "printer", "tv",
             "laptop", "fridge", "washer", "dryer", "dishwasher", "microwave", "oven", "xbox", "playstation", "camera",
             "school bus", "ambulance", "police", "siren", "christmas", "my house", "home"],
     "answers": ["A flashing red light means the same as a stop sign: come to a full stop, then go when it's your turn "
                 "and the way is clear. If the signals are out completely, treat the intersection as an all-way stop, "
                 "and a flashing yellow means slow down and go through with care."],
     "ask": ""},
    {"id": "transport.street.ride_to_airport",
     "any": ["taxi", "taxis", "cab", "cabs", "car service", "car services", "uber", "lyft", "rideshare", "ride share",
             "shuttle", "shuttles", "limo", "limousine", "ride", "rides", "driver"],
     "also": [["airport", "airports"],
              ["options", "option", "service", "services", "company", "companies", "book", "booking", "recommend",
               "recommendation", "recommendations", "good one", "good ones", "reliable", "find", "arrange", "schedule",
               "reserve", "know any", "know of any", "suggest", "suggestions"]],
     "not": ["cheaper", "versus", "vs", "better than", "tip", "tipping", "safe", "safety", "how much", "cost", "price",
             "fare", "luggage", "train", "bus", "subway", "metro", "parking", "park", "in advance", "ahead of time",
             "need to book", "have to book", "should i book", "how far ahead", "how early"],
     "answers": ["For the airport, you can schedule an Uber or Lyft ride the night before, book a local taxi company by "
                 "phone or app, many of which have flat airport rates, or take a shared shuttle van or your hotel's free "
                 "shuttle. For an early flight or lots of bags, a pre-booked car service is the most reliable, and "
                 "it's worth booking ahead at busy times."],
     "ask": "What time is your flight?"},
    {"id": "transport.street.transit_maintenance",
     "any": ["maintenance", "track work", "trackwork", "engineering work", "engineering works", "planned work",
             "planned works", "repairs", "repair work", "construction", "closures", "closure", "shut down",
             "shutdown", "service changes", "upgrades", "upgrade work"],
     "also": [["subway", "subways", "metro", "train", "trains", "tube", "underground", "light rail", "tram", "trams",
               "rail", "railway", "line", "lines", "transit", "station", "stations", "commuter rail"],
              ["any", "going on", "planned", "scheduled", "today", "tonight", "tomorrow", "this weekend", "weekend",
               "right now", "currently", "closed", "affected", "happening", "is there", "are there"]],
     "not": ["car", "my car", "bike", "bicycle", "how often", "cost", "costs", "career", "job", "jobs", "mechanic",
             "toy", "model", "elevator", "escalator", "bus driver", "history", "built", "invent*", "projects",
             "being built", "new line", "new lines", "expansion"],
     "answers": ["I can't see your city's service alerts, but your transit agency's app or website lists planned "
                 "maintenance, track work and weekend closures, usually with the replacement shuttle buses and detours. "
                 "Google Maps and Citymapper also route around closed sections, so check the night before and again "
                 "before you leave."],
     "ask": ""},
    {"id": "transport.street.walking_outfit",
     "any": ["wear", "wearing", "dress", "dressed", "outfit", "outfits", "clothes", "clothing", "put on", "shoes"],
     "also": [["walk around", "walking around", "walking tour", "walking tours", "sightseeing", "explore the city",
               "exploring the city", "explore the town", "walk all day", "walking all day", "lot of walking",
               "lots of walking", "day of walking", "on foot", "walk to work", "walking to work", "walk the city",
               "walking the city", "walk downtown", "walking downtown"]],
     "not": ["hike", "hiking", "trail", "trails", "wedding", "interview", "date", "funeral", "party", "gym", "run",
             "running", "baby", "dog", "dogs", "puppy", "beach", "ski", "skiing", "snow", "rain", "raining", "cold",
             "winter", "hot", "heat"],
     "answers": ["Comfortable, broken-in walking shoes or sneakers matter most, with breathable layers you can take off "
                 "as the day warms up. Check the forecast: bring a light rain jacket or small umbrella if showers are "
                 "possible, or a hat, sunglasses and sunscreen if it's sunny, and carry a small crossbody bag or "
                 "backpack to keep your hands free."],
     "ask": ""},
]
