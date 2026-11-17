"""Storms: thunder and lightning safety, fear of storms, tornado and blizzard actions, floods,
hurricane season, storm names and whether climate change makes storms worse.

What a storm is and how it forms lives in pybot/knowledge/school/ (school.weather.*) and the
glossary; the general storm-prep list is the fallback's weather.storm_safety row. Entries here
answer one ask each, so every entry needs its ask words as well as a storm word.
"""

_STORM = ["storm", "storms", "stormy", "thunderstorm*", "thunder", "lightning", "electrical storm*"]
_PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten*", "pet", "pets"]

ENTRIES = [
    {"id": "weather.storms.names",
     "any": ["get their name*", "get its name", "get names", "get a name", "who names", "who name*", "named after",
             "how are storms named", "how are hurricanes named", "naming", "name list*", "list of names",
             "storm names", "hurricane names", "typhoon names", "retired names", "retire names", "retire a name",
             "names for storms", "names for hurricanes", "name storms", "name hurricanes", "name a storm",
             "name a hurricane", "have names", "have a name", "given names", "given a name", "pick the name*",
             "choose the name*", "names come from", "are named", "get named", "who decides", "decides the name*",
             "where do the names", "come up with the name*", "names chosen", "names picked"],
     "also": [["storm", "storms", "hurricane*", "typhoon*", "cyclone*", "tropical storm*", "winter storm*",
               "windstorm*"]],
     "answers": ["Hurricanes and tropical storms get their names from lists the World Meteorological "
                 "Organization keeps: names run in alphabetical order through each season and alternate between "
                 "men's and women's names. The Atlantic has six lists that repeat every six years, and the name of "
                 "an especially deadly storm, like Katrina or Sandy, is retired. Short names make warnings easier "
                 "to follow than numbers."],
     "ask": ""},

    {"id": "weather.storms.plumbing_in_lightning",
     "any": ["shower*", "bath", "baths", "bathe", "bathing", "bathtub", "tub", "wash the dishes", "washing dishes",
             "wash dishes", "do the dishes", "doing the dishes", "faucet", "plumbing", "landline", "corded phone",
             "plugged in", "plug in", "unplug"],
     "also": [_STORM],
     "not": _PETS + ["prepare*", "supplies", "flood*", "hurricane*"],
     "answers": ["It's safest to wait. Lightning that strikes a house can travel through metal pipes and the water "
                 "in them, so hold off on showers, baths and washing dishes until about 30 minutes after the last "
                 "thunder. Corded phones and plugged-in electronics carry the same risk, while a cell phone or a "
                 "laptop running on battery is fine to use."],
     "ask": ""},

    {"id": "weather.storms.lightning_distance",
     "any": ["how far away", "how far off", "how close", "count the seconds", "counting the seconds",
             "count seconds", "counting seconds", "seconds between", "distance", "close enough", "too close",
             "how near", "dangerously close", "striking distance", "getting closer", "coming closer"],
     "also": [["lightning", "thunder", "thunderstorm*", "the storm", "a storm", "storm is"]],
     "not": ["hurricane*", "tornado*", "inland", "drive", "driving", "evacuat*", "travel*"],
     "answers": ["Count the seconds between the flash and the thunder, then divide by 5 for miles or by 3 for "
                 "kilometers, since sound covers about a mile every 5 seconds. Ten seconds means the strike was "
                 "about 2 miles (3 km) away. At 30 seconds or less you're close enough to be struck, so get "
                 "indoors and wait 30 minutes after the last thunder before going back out."],
     "ask": ""},

    {"id": "weather.storms.fear",
     "any": ["scared", "scary", "afraid", "fear", "fears", "frightened", "frighten*", "terrified", "terrify*",
             "anxious", "anxiety", "panic*", "phobia", "calm", "calmer", "freak out", "freaks out", "freaked out",
             "cry", "cries", "crying", "scared of thunder", "afraid of thunder", "terrified of thunder",
             "scared of storms", "afraid of storms", "terrified of storms", "scared of thunderstorms",
             "afraid of thunderstorms", "terrified of thunderstorms", "fear of thunder", "fear of storms",
             "scared of lightning", "afraid of lightning"],
     "also": [_STORM],
     "not": _PETS + ["calm before", "safe", "safety", "prepare*", "prep", "supplies", "kit", "power outage",
                     "power goes out",
                     "flood*", "evacuat*", "hurricane*", "tornado*", "flight", "flying", "plane"],
     "answers": ["Storms can be scary, but you're very safe indoors: lightning almost never harms anyone inside a "
                 "closed house or car. Sit in a cozy room away from the windows, put on music or white noise to "
                 "soften the thunder, and keep busy with a game, a show or a call to a friend. Checking the radar "
                 "helps too, because most thunderstorms pass within an hour."],
     "ask": "Is it the noise of the thunder or the lightning that bothers you most?"},

    {"id": "weather.storms.tornado_action",
     "any": ["tornado*", "twister*"],
     "also": [["what should i do", "what do i do", "what to do", "what should we do", "what do we do",
               "where should i go", "where should we go", "where to go", "where do i go", "safest place",
               "safest room", "safe place", "safe room", "stay safe", "keep safe", "be safe", "safe", "safety",
               "shelter", "warning", "watch", "siren*", "hide", "take cover", "prepare*", "protect"]],
     "not": ["form", "forms", "formed", "made", "cause", "causes", "what is a tornado", "difference",
             "hurricane and a tornado", "tornado and a hurricane"],
     "answers": ["Take shelter right away in a basement or storm cellar, or else in a small windowless room on "
                 "the lowest floor, like a bathroom, closet or inner hallway. Crouch under something sturdy and "
                 "cover your head and neck. A tornado watch means conditions could produce one, so stay alert; a "
                 "warning means one has been seen or picked up on radar nearby, so act now. Mobile homes and cars "
                 "aren't safe: get to a sturdy building."],
     "ask": ""},

    {"id": "weather.storms.blizzard_prep",
     "any": ["blizzard*", "snowstorm*", "snow storm*", "winter storm*", "ice storm*", "nor'easter*", "noreaster*"],
     "also": [["prepare*", "prep", "ready", "get ready", "what should i do", "what do i do", "what to do",
               "what do i need", "what should i buy", "what should i get", "supplies", "stock up", "coming",
               "on the way", "on its way", "expected", "forecast*", "hit*", "safe"]],
     "not": ["drive", "driving", "car", "flight*", "fly", "flying", "ski*", "name*", "named"],
     "answers": ["Stock up before it hits: food and water for a few days, medicines, flashlights and batteries, "
                 "charged phones and power banks, and pet supplies. Fill up the car, keep a shovel and rock salt by "
                 "the door, and pile extra blankets where you can reach them in case the power goes out. Let "
                 "faucets drip if pipes might freeze, and once the snow starts, stay off the roads."],
     "ask": "Do you have a way to keep warm if the power goes out?"},

    {"id": "weather.storms.flood_prep",
     "any": ["flood", "floods", "flooding", "flash flood*", "floodwater*", "flood water*", "flood zone"],
     "also": [["prepare*", "prep", "protect", "ready", "what should i do", "what do i do", "what to do",
               "stay safe", "keep safe", "be safe", "safe", "worried", "worry", "risk", "warning", "sandbag*"]],
     "not": ["clean up", "cleanup", "clean", "cleaning", "insurance", "insure*", "mold", "mould", "dry out",
             "drying", "after the flood", "flooded", "bathroom", "toilet", "dishwasher", "washing machine",
             "phone", "inbox", "email*", "market"],
     "answers": ["Move documents, valuables and electronics upstairs or up high, clear gutters and drains, and put "
                 "sandbags or flood barriers at the doors if water is expected. Sign up for local alerts, know your "
                 "evacuation route, and turn off the power at the main switch if water starts coming in. Never walk "
                 "or drive through floodwater: just 15 cm (6 inches) of moving water can knock you off your feet."],
     "ask": "Is your home in a flood zone, or is this a one-off heavy storm?"},

    {"id": "weather.storms.hurricane_season",
     # Not "hurricane season": understanding/senses.py blanks that "season" for weather.* ids.
     "any": ["hurricane", "hurricanes", "typhoon", "typhoons", "cyclone season*", "tropical storms"],
     "also": [["when is", "when are", "when does", "when do", "when should", "what months", "which months",
               "what month", "which month", "time of year", "times of year", "how long does", "how long is",
               "start", "starts", "begin", "begins", "end", "ends", "peak", "most likely"]],
     "not": ["did", "was", "were", "katrina", "sandy", "harvey", "maria", "andrew", "irma", "ian", "helene",
             "milton", "evacuat*", "prepare*", "prep", "what should i do", "what to do", "safe", "safety",
             "name*", "named", "category", "eye", "power", "insurance", "shutters", "landfall"],
     "answers": ["In the Atlantic, hurricane season runs from June 1 to November 30 and peaks from mid-August to "
                 "mid-October, with September the busiest month. The eastern Pacific season starts on May 15, and "
                 "western Pacific typhoons can form in any month, though most come between July and November."],
     "ask": ""},

    {"id": "weather.storms.climate_change",
     "any": ["climate change", "global warming", "warming planet", "warmer planet", "warming climate"],
     "also": [["storm", "storms", "hurricane*", "typhoon*", "extreme weather", "weather events", "heat wave*",
               "heatwave*", "flood*", "drought*", "wildfire*", "downpour*", "rainfall"],
              ["worse", "stronger", "more intense", "intense", "more frequent", "more often", "more common",
               "increase*", "getting worse", "making", "make", "cause", "causing", "affect*", "linked", "behind"]],
     "answers": ["It's making many of them worse. Warmer air holds about 7% more moisture for every 1 °C of "
                 "warming, so downpours and flooding get heavier, and warmer oceans feed stronger hurricanes, "
                 "with a bigger share reaching the top categories. Heat waves and droughts are becoming more "
                 "frequent too, although the total number of hurricanes each year hasn't clearly gone up."],
     "ask": ""},

    {"id": "weather.storms.lightning_outdoors",
     "any": ["outside", "outdoors", "caught out", "caught outside", "in a car", "in the car", "in my car",
             "inside a car", "in a tent", "camping", "hiking", "on a hike", "golf*", "swimming", "pool", "beach",
             "open field", "field", "under a tree", "tree", "trees", "on the water", "boat", "umbrella"],
     "also": [["lightning", "thunderstorm*", "thunder", "electrical storm*"]],
     "not": _PETS + ["count", "seconds", "how far", "distance", "smell*", "photo*", "picture*"],
     "answers": ["Get inside a building or a hard-topped car as fast as you can: a car's metal shell carries a strike "
                 "around you to the ground. If you're stuck in the open, keep away from tall trees, hilltops, water "
                 "and metal fences and keep heading for shelter. Wait 30 minutes after the last thunder before going "
                 "back out."],
     "ask": ""},

    {"id": "weather.storms.lightning_twice",
     "any": ["same place twice", "same spot twice", "same place more than once", "strike twice", "strikes twice",
             "struck twice", "hit twice", "same place again", "same spot again"],
     "also": [["lightning"]],
     "answers": ["Yes, and it often does. Lightning tends to hit the tallest, most pointed thing around, so tall "
                 "buildings, towers and trees get struck again and again: the Empire State Building is hit about "
                 "20 to 25 times a year. People have been struck more than once too, so the old saying is a myth."],
     "ask": ""},

    {"id": "weather.storms.safest_room",
     "any": ["safest place", "safest room", "safest spot", "safest part", "safe place", "safe room", "safe spot",
             "where should i go", "where should we go", "where to go", "where do i go", "where do we go",
             "where to hide", "where should i hide", "where should we hide", "where to shelter"],
     "also": [["storm", "storms", "thunderstorm*", "hurricane*", "high wind*", "strong wind*", "severe weather",
               "lightning", "typhoon*", "cyclone*"]],
     "not": ["tornado*", "twister*", "outside", "outdoors", "camping", "car"],
     "answers": ["An inside room on the lowest floor, away from windows and glass doors, like a bathroom, closet or "
                 "hallway in the middle of the house. In a hurricane, put as many walls as you can between you and "
                 "the outside and stay low. In an ordinary thunderstorm any room is fine, as long as you stay off "
                 "corded phones and out of the shower."],
     "ask": ""},

    {"id": "weather.storms.hurricane_evacuate",
     "any": ["evacuate", "evacuating", "evacuation*", "leave town", "leave my home", "leave my house", "leave home",
             "ride it out", "riding it out", "stay or go", "stay or leave", "stay put", "shelter in place"],
     "also": [["hurricane*", "typhoon*", "cyclone*", "tropical storm*", "storm surge", "storm"]],
     "not": ["wildfire*", "fire", "flood insurance"],
     "answers": ["If officials order an evacuation for your zone, go, and leave early, before roads jam and the wind "
                 "picks up. Water from storm surge and flooding causes most hurricane deaths, so coastal and "
                 "low-lying areas are told to leave first, along with anyone in a mobile home. Look up your "
                 "evacuation zone now, keep the tank full and a bag packed, and plan where you'd stay inland."],
     "ask": ""},

    {"id": "weather.storms.hurricane_home",
     "any": ["window", "windows", "protect my windows", "protect the windows", "protect windows", "shutter*",
             "plywood", "board up", "boarding up", "protect my house",
             "protect my home", "protect our house", "protect our home", "protect the house", "secure my house",
             "secure my home", "storm proof", "hurricane proof"],
     "also": [["hurricane*", "typhoon*", "cyclone*", "tropical storm*", "high wind*"]],
     "not": ["car", "insurance", "flood*"],
     "answers": ["Hurricane shutters or impact-rated windows protect best; otherwise cover windows with exterior "
                 "plywood about 16 mm (5/8 inch) thick, cut to fit and screwed into the frame. Taping windows doesn't "
                 "help. Bring in or tie down patio furniture, grills and bins, trim weak branches, clear the gutters, "
                 "and keep interior doors closed during the storm."],
     "ask": ""},

    {"id": "weather.storms.hurricane_categories",
     "any": ["categories", "category", "saffir simpson", "cat 1", "cat 2", "cat 3", "cat 4", "cat 5", "scale"],
     "also": [["hurricane*", "typhoon*", "tropical storm*"]],
     "answers": ["Hurricanes are rated 1 to 5 on the Saffir-Simpson scale by their strongest sustained winds: "
                 "Category 1 starts at 119 km/h (74 mph) and Category 5 is 252 km/h (157 mph) or more. Category 3 "
                 "and up are major hurricanes that can cause devastating damage. The scale only measures wind, so "
                 "even a Category 1 can bring deadly flooding."],
     "ask": ""},

    {"id": "weather.storms.hail_car",
     "any": ["hail", "hailstorm*", "hail storm*", "hailstones"],
     "also": [["car", "cars", "vehicle", "truck", "windshield", "windscreen", "dent", "dents", "dented", "paint"]],
     "not": ["insurance", "claim", "repair cost*"],
     "answers": ["Hail can dent the body and crack the windshield, especially stones the size of a golf ball or "
                 "bigger, so if hail is forecast, move the car into a garage, a carport or a covered parking deck. "
                 "With no cover nearby, a padded car cover or thick blankets help. If it starts while you're "
                 "driving, pull over somewhere safe, stay inside and keep away from the windows."],
     "ask": ""},

    {"id": "weather.storms.hail_size",
     "any": ["how big", "how large", "largest", "biggest", "heaviest", "size", "sizes", "record"],
     "also": [["hail", "hailstone*", "hail stone*"]],
     "not": ["car", "cars", "vehicle", "truck", "windshield", "roof", "insurance"],
     "answers": ["Most hail is pea- to marble-sized, but strong supercell thunderstorms can make stones bigger than "
                 "a softball. The record in the US fell in Vivian, South Dakota, in 2010: a hailstone 20 cm "
                 "(8 inches) across that weighed nearly 0.9 kg (almost 2 pounds)."],
     "ask": ""},
]
