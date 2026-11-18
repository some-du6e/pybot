"""Storm and outage asks that land on the wrong answer elsewhere (task #700, third batch): food in the
fridge when the power goes out, running a generator, downed power lines, opening windows for a
tornado, phones and plugged-in electronics in a thunderstorm, running out of hurricane names and
whether tornadoes get names."""

_STORM = ["thunderstorm*", "thunder", "lightning", "electrical storm*", "lightning storm*", "storm", "storms"]

_OUTAGE = ["power outage*", "power out", "power is out", "power goes out", "power went out", "power cut*",
           "blackout*", "lost power", "lose power", "losing power", "no power", "without power",
           "without electricity", "no electricity", "electricity goes out", "electricity went out",
           "electricity is out", "outage*", "power failure*", "power has been out", "power has gone out",
           "power was out", "power is off", "power was off", "power has been off", "power came back",
           "power comes back", "electricity has been out", "electricity was out", "power's out", "power's been out",
           "power's off", "power's gone out", "power's been off", "electricity's out"]

_FOOD = ["fridge", "fridges", "refrigerator*", "freezer*", "frozen food*", "food", "groceries", "milk", "meat",
         "leftovers", "perishable*", "chicken", "beef", "pork", "fish", "seafood", "eggs", "cheese", "yogurt",
         "ice cream", "thaw*"]

ENTRIES = [
    {"id": "weather.storms.fridge_food_outage",
     "any": _FOOD + _OUTAGE,
     "also": [_FOOD, _OUTAGE,
              ["how long", "safe", "still good", "spoil*", "go bad", "goes bad", "gone bad", "keep", "last",
               "lasts", "throw out", "throw away", "toss", "eat", "refreeze", "re freeze", "okay", "ok"]],
     "not": ["phone", "laptop", "insulin", "medicine", "medication*", "breast milk", "formula"],
     "answers": ["A closed fridge keeps food safe for about 4 hours, and a full freezer holds for about 48 hours "
                 "(24 if it's half full), as long as you keep the doors shut. After that, throw out meat, fish, "
                 "milk, eggs, soft cheese and leftovers that have sat above 4 °C (40 °F) for more than 2 hours. "
                 "Frozen food that still has ice crystals can go back in the freezer."],
     "ask": ""},

    {"id": "weather.storms.generator_safety",
     "any": ["generator", "generators", "garage", "indoors", "inside", "basement", "carbon monoxide", "fumes",
             "extension cord*", "wall outlet", "backfeed*", "exhaust"] + _OUTAGE,
     "weight": 0.08,
     "also": [["generator", "generators"],
              ["garage", "indoors", "inside", "basement", "house", "home", "porch", "shed", "window*",
               "carbon monoxide", "fumes", "safe", "safely", "safety", "where", "place", "put", "run", "running",
               "plug*", "extension cord*", "backfeed*", "wall outlet", "outage*", "power"]],
     "not": ["power plant*", "wind generator*", "name generator", "password generator", "random", "image generator",
             "ai", "van de graaff", "static", "electricity generation", "steam", "dynamo", "size", "sizes", "sized",
             "watt*", "kilowatt*", "how big", "buy", "buying", "best", "brand*", "cost", "costs", "price*",
             "recommend*", "solar generator*", "power station*", "inverter*", "noise", "quiet", "fuel", "gas tank"],
     "answers": ["Never run a generator inside a house, garage, basement or shed, even with the door open: it "
                 "makes carbon monoxide, which you can't see or smell and can kill in minutes. Set it outside at "
                 "least 6 m (20 feet) from the house, with the exhaust pointing away from doors and windows, plug "
                 "appliances into it with heavy-duty outdoor extension cords, never into a wall outlet, and put "
                 "battery carbon monoxide alarms near the bedrooms."],
     "ask": ""},

    {"id": "weather.storms.downed_power_line",
     "any": ["power line*", "powerline*", "power cable*", "electric line*", "electrical line*", "electric wire*",
             "electrical wire*", "live wire*", "utility line*", "utility pole*", "power pole*", "downed line*",
             "line down", "lines down", "wire down", "wires down", "line fell", "lines fell"],
     "also": [["down", "downed", "fallen", "fell", "falls", "fall", "falling", "came down", "come down",
               "knocked", "snapped", "sparking", "spark*", "lying", "on the ground", "tree", "trees", "branch*",
               "hanging", "sagging", "touching", "storm", "storms"]],
     "not": ["kite*", "install*", "bury", "buried", "cost", "price", "salary", "lineman", "career", "job",
             "internet", "fiber", "cable tv", "phone line*"],
     "answers": ["Stay at least 10 m (35 feet) away and treat it as live, even if it isn't sparking and the power "
                 "is out, and keep kids and pets back too. Don't touch the tree, a fence, a puddle or anything else "
                 "it's resting on; call 911 and your power company. If a line comes down on your car, stay inside "
                 "and call for help, and only get out if it catches fire, jumping clear with both feet together "
                 "and shuffling away."],
     "ask": ""},

    {"id": "weather.storms.tornado_windows",
     "any": ["window", "windows"],
     "also": [["tornado", "tornadoes", "tornados", "twister", "twisters"],
              ["open", "opening", "opened", "crack", "cracked", "pressure", "explode*", "exploding", "equaliz*",
               "equalis*", "should i", "do i", "leave"]],
     "not": ["window shopping", "operating system", "laptop", "computer"],
     "answers": ["No, leave them shut and get away from them. Opening windows to equalize the pressure is a myth: "
                 "houses are wrecked by the wind and flying debris, not by pressure, and the minutes spent at "
                 "the windows are minutes you need to take shelter. Go to the basement or an inside room on the "
                 "lowest floor, like a bathroom, closet or hallway, and cover your head."],
     "ask": ""},

    {"id": "weather.storms.phone_in_lightning",
     "any": ["phone", "phones", "cell phone*", "cellphone*", "mobile", "mobiles", "mobile phone*", "iphone*",
             "smartphone*", "landline*", "cordless phone*", "corded phone*"],
     "also": [_STORM,
              ["safe", "safely", "talk", "talking", "call", "calls", "attract*", "dangerous", "struck", "strike",
               "hit", "risk*", "okay to use", "ok to use", "electrocut*", "shock*"]],
     "not": ["photo*", "picture*", "pictures", "film*", "video*", "app", "apps", "alert*", "radar", "tracker",
             "screen", "case", "cover"],
     "answers": ["Yes, a cell phone or a cordless phone is safe to use indoors during a thunderstorm: phones "
                 "don't attract lightning. The risk is a corded landline, or a phone on a charger plugged into the "
                 "wall, because a strike can send a surge through the wiring. Outdoors the phone isn't the "
                 "danger, being outside is, so head inside when you hear thunder."],
     "ask": ""},

    {"id": "weather.storms.unplug_electronics",
     "any": ["unplug*", "plug", "plugs", "plugged", "surge protector*", "surge*", "power strip*"],
     "also": [_STORM,
              ["tv", "tvs", "television*", "computer*", "laptop*", "pc", "electronic*", "appliance*", "router*",
               "modem*", "console*", "xbox", "playstation", "fridge", "microwave", "everything", "things",
               "stuff", "anything", "devices", "device", "charger*", "gadgets"]],
     "not": ["phone", "phones", "cell phone*", "landline*"],
     "answers": ["Yes, unplug TVs, computers, game consoles and chargers before the storm arrives: a nearby strike "
                 "can send a surge through power, cable and phone lines that fries electronics, and an ordinary "
                 "surge protector won't stop a close hit. Once lightning is close, don't handle cords or "
                 "plugged-in devices; leave them and plug back in after the storm passes."],
     "ask": ""},

    {"id": "weather.storms.names_run_out",
     "any": ["run out", "runs out", "ran out", "running out", "out of names", "use up", "used up", "uses up",
             "end of the list", "greek letter*", "greek alphabet", "supplemental", "extra names", "more names",
             "too many storms", "more storms than"],
     "also": [["name", "names", "named", "naming", "list", "lists", "letters"],
              ["hurricane*", "storm", "storms", "tropical storm*", "cyclone*", "typhoon*", "alphabet"]],
     "answers": ["They move on to a backup list. Each year's Atlantic list has 21 names, skipping Q, U, X, Y and "
                 "Z, and when it ran out in 2005 and 2020 the extra storms got Greek letters, Alpha, Beta and so "
                 "on. Since 2021 the World Meteorological Organization uses a supplemental list of ordinary "
                 "names instead, because the Greek letters sounded alike and confused people."],
     "ask": ""},

    {"id": "weather.storms.tornado_names",
     "any": ["tornado", "tornadoes", "tornados", "twister", "twisters", "name", "names", "named", "naming"],
     "also": [["tornado", "tornadoes", "tornados", "twister", "twisters"],
              ["name", "names", "named", "naming"]],
     "not": ["movie", "film", "song", "band", "team", "sharknado", "drink", "cocktail", "ride", "roller coaster"],
     "answers": ["No, tornadoes don't get names. Most last only a few minutes and the US alone gets about 1,200 a "
                 "year, so there's no time to name one before it's gone; they're known afterward by the place "
                 "they hit and their EF rating, like the 2013 Moore, Oklahoma EF5 tornado. Names go to "
                 "hurricanes and big storms that last for days and need clear warnings."],
     "ask": ""},
]
