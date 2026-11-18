"""How everyday things work: the fridge, microwave, zipper, soap, elevator, bicycle and the like.

"What is X used for?" answers live in pybot/glossary/everyday_objects.py; these entries answer
"how does X work / keep food cold / heat food". Buying advice and repairs belong to the home and
technology areas, so those words are excluded."""

_BUY_FIX = ["buy", "buying", "best", "brand*", "recommend*", "cost", "price", "cheap*", "broken", "not working",
            "stopped working", "repair*", "fix", "fixing", "noise", "noisy", "leak*", "smell*", "clean", "cleaning",
            "install*", "replace*", "size", "settings", "temperature should"]

ENTRIES = [
    {"id": "school.objects.fridge",
     "weight": 0.05,
     "any": ["refrigerator", "refrigerators", "fridge", "fridges", "freezer", "freezers"],
     "also": [["how", "why"], ["work", "works", "keep", "keeps", "stay", "cold", "cool", "colder", "cools", "freeze"]],
     "not": _BUY_FIX + ["how long", "leftover*", "food last", "last in", "safe", "store", "storing", "organize*",
                        "magnet*", "should i", "can i", "put", "keep my", "icing", "iced up", "frost*", "leak*",
                        "noise*", "noisy", "smell*", "how do i stop", "how can i stop", "how to stop", "not cold",
                        "not cooling", "not working", "stopped working"],
     "answers": ["A refrigerator keeps food cold by moving heat out of it rather than making cold. A special liquid, "
                 "the refrigerant, flows through pipes inside the fridge walls, where it evaporates and soaks up heat; "
                 "a compressor then squeezes it, and it releases that heat through the coils on the back, which is "
                 "why the back of a fridge feels warm."]},
    {"id": "school.objects.microwave",
     "weight": 0.05,
     "any": ["microwave", "microwaves", "microwave oven"],
     "also": [["how", "why"], ["work", "works", "heat", "heats", "cook", "cooks", "hot", "warm"]],
     "not": _BUY_FIX + ["popcorn", "how long", "minutes", "safe", "metal", "container*", "plastic", "egg", "eggs",
                        "rice", "potato*", "reheat*", "defrost*", "recipe*", "meal*", "mug cake", "can i", "should i"],
     "answers": ["A microwave oven heats food with microwaves, invisible radio-like waves made by a part called a "
                 "magnetron. The waves make the water molecules in food flip back and forth billions of times a "
                 "second, and that jiggling creates heat, so food warms from the moisture inside it; the metal box "
                 "and door screen keep the waves in."]},
    {"id": "school.objects.zipper",
     "any": ["zipper", "zippers", "zip"],
     "also": [["how"], ["work", "works", "close", "closes", "open", "fasten"]],
     "not": _BUY_FIX + ["stuck", "file", "files", "folder", "code", "zip code", "zip line", "zipline", "lock",
                        "broke", "split"],
     "answers": ["A zipper has two rows of tiny metal or plastic teeth with a hook on top and a hollow underneath. The "
                 "slider is a Y-shaped channel: pulling it up pushes the two rows together at an angle so each tooth "
                 "hooks into the one opposite, and pulling it down wedges them apart again."]},
    {"id": "school.objects.soap_cleans",
     "any": ["soap", "soaps"],
     "also": [["how", "why"], ["work", "works", "clean", "cleans", "kill", "kills", "remove", "removes", "germs",
                               "get rid"]],
     "not": _BUY_FIX + ["make soap", "making soap", "homemade", "recipe", "dish soap", "laundry", "skin type",
                        "eczema", "dry skin", "bar or liquid", "smell"],
     "answers": ["Soap cleans because each soap molecule has two ends: one end clings to water and the other to oil "
                 "and grease. When you lather up, the oily ends grab dirt, grease and germs and wrap around them, and "
                 "the water-loving ends let the rinse water carry them away; soap even breaks apart the fatty outer "
                 "layer of many viruses."]},
    {"id": "school.objects.elevator",
     "any": ["elevator", "elevators", "lift"],
     "also": [["how"], ["work", "works", "go up", "move", "moves"]],
     "not": _BUY_FIX + ["weight", "weights", "lifting", "lift weights", "face lift", "facelift", "ski lift", "chairlift",
                        "lift chair", "car", "ride", "give me a lift", "mood", "spirits", "gym", "pitch"],
     "answers": ["Most elevators hang from strong steel cables that run over a pulley wheel at the top of the shaft to "
                 "a heavy counterweight. An electric motor turns the wheel, and because the counterweight balances "
                 "the car, the motor only has to lift the difference; brakes grip the rails if anything goes wrong."]},
    {"id": "school.objects.bicycle",
     "any": ["bicycle", "bicycles", "bike", "bikes"],
     "also": [["how"], ["work", "works", "move", "moves", "go", "gears work", "stay up", "balance"]],
     "not": _BUY_FIX + ["learn to ride", "teach", "teaching", "commute", "commuting", "exercise", "workout", "lane",
                        "route", "trail", "helmet", "lock", "rent", "rental", "share", "tire pressure", "tyre",
                       "tire", "tires", "flat", "flats", "pump*", "inflat*", "puncture*", "chain", "chains", "brake",
                       "brakes", "squeak*", "squeal*", "rust*", "store", "storing", "storage"],
     "answers": ["When you push the pedals, they turn a toothed wheel called a chainring, and the chain carries that "
                 "turning to a smaller cog on the back wheel, so one turn of the pedals spins the wheel several "
                 "times. Gears change the size of the cogs to make pedaling easier uphill or faster on the flat, and "
                 "the spinning wheels help you stay balanced."]},
    {"id": "school.objects.telephone",
     "any": ["telephone", "telephones", "phone call", "phone calls", "phones work", "phone work", "cell phones work",
             "cell phone work", "mobile phones work"],
     "also": [["how"], ["work", "works", "voice", "voices", "travel", "send", "sends"]],
     "not": _BUY_FIX + ["plan", "plans", "carrier", "battery", "screen", "storage", "charger", "case", "app", "apps",
                        "scam*", "spam", "block", "interview", "anxiety", "etiquette", "before the telephone",
                        "before telephones", "before phones", "before the phone"],
     "answers": ["A phone's microphone turns the vibrations of your voice into an electrical signal. A cell phone then "
                 "sends that signal as radio waves to the nearest cell tower, the network passes it along to the "
                 "other person's phone, and its speaker turns the signal back into sound vibrations, all in a "
                 "fraction of a second."]},
    {"id": "school.objects.thermometer_works",
     "any": ["thermometer", "thermometers"],
     "also": [["how"], ["work", "works", "measure", "measures", "read", "rise", "rises"]],
     "not": _BUY_FIX + ["meat", "oven", "candy", "baby", "infant", "forehead", "ear", "dog", "cat", "pet"],
     "answers": ["A liquid thermometer works because liquids expand when they warm up: as the temperature rises, the "
                 "red alcohol or mercury in the bulb expands and climbs the thin tube, and you read the temperature "
                 "on the scale beside it. Digital thermometers instead use a small sensor whose electrical resistance "
                 "changes with temperature."]},
]
