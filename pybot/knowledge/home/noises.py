"""Odd noises around the house, the likely cause first, then the quick check and when to call
someone: a washing machine banging in the spin, a squeaking dryer, a grinding dishwasher, a
popping water heater, banging pipes (water hammer), a furnace that booms on, AC buzzing or
hissing, a buzzing freezer or ice maker, a humming microwave, a ticking or wobbling ceiling fan,
and a house that creaks at night. A noisy fridge stays with the fallback row home.fridge.
Noise words are spelled out instead of starred so "pop*" can't match "popular"."""

NOISE = ["noise", "noises", "noisy", "loud", "louder", "sound", "sounds", "bang", "bangs", "banging", "banged",
         "thump", "thumps", "thumping", "knock", "knocks", "knocking", "rattle", "rattles", "rattling", "clunk",
         "clunks", "clunking", "squeak", "squeaks", "squeaking", "squeaky", "squeal", "squeals", "squealing",
         "grind", "grinds", "grinding", "screech", "screeching", "scraping", "rumble", "rumbles", "rumbling",
         "hum", "hums", "humming", "buzz", "buzzes", "buzzing", "click", "clicks", "clicking", "tick", "ticks",
         "ticking", "pop", "pops", "popping", "crackle", "crackles", "crackling", "hiss", "hisses", "hissing",
         "whistle", "whistles", "whistling", "gurgle", "gurgles", "gurgling", "boom", "booms", "booming",
         "roar", "roaring", "whine", "whines", "whining", "shaking", "shakes", "vibrating", "vibrates",
         "vibration", "wobble", "wobbles", "wobbling", "wobbly", "walking", "jumping", "chirping"]
NOT_SHOP = ["quiet", "quietest", "quieter", "buy", "buying", "recommend*", "decibel*", "db", "best",
            "dog*", "cat", "cats", "cat's", "puppy", "kitten*", "pet", "pets", "pet's", "baby", "babies", "baby's",
            "toddler*",
            "scared", "afraid", "neighbor*", "neighbour*", "car", "car's", "cars"]

ENTRIES = [
    {"id": "home.noise.washer",
     "any": NOISE + ["shake", "shakes", "walk across", "walks across", "moves across", "moving across", "jumps",
                     "off balance", "unbalanced", "out of balance"],
     "also": [["washing machine*", "washer", "washers", "washer dryer*", "clothes washer*", "front loader*",
               "top loader*"]],
     "not": NOT_SHOP + ["pressure washer*", "power washer*", "dishwasher*", "faucet", "tap"],
     "answers": ["Banging in the spin cycle almost always means an unbalanced load: stop it, spread the wet clothes "
                 "evenly or pair a heavy item like a comforter with towels, and spin again. If it bangs with normal "
                 "loads, check it's level (adjust the feet until it doesn't rock) and, on a new machine, that the "
                 "shipping bolts were taken out. A loud rumble or grinding that grows with speed points to worn drum "
                 "bearings, a job for a repair person."]},

    {"id": "home.noise.dryer",
     "any": NOISE,
     "also": [["dryer", "dryers", "tumble dryer*", "clothes dryer*"]],
     "not": NOT_SHOP + ["hair dryer*", "blow dryer*", "hand dryer*", "salad", "washer", "washing machine*"],
     "answers": ["Squeaking or squealing usually comes from worn drum rollers, the idler pulley or the drive belt, "
                 "thumping from a flat spot on a roller, and scraping from worn drum glides. First unplug it and "
                 "check the drum and lint trap for coins, buttons or a bra wire, which cause most rattles. Roller and "
                 "belt kits are cheap and doable with a screwdriver and a video guide, or call a repair person."]},

    {"id": "home.noise.dishwasher",
     "any": NOISE,
     "also": [["dishwasher", "dishwashers"]],
     "not": NOT_SHOP,
     "answers": ["Some humming while it drains and the spray arm knocking a tall pan are normal. Grinding usually "
                 "means something hard, like glass, a bone or a fruit pit, is caught near the filter or chopper: turn "
                 "it off, take out the bottom rack and filter, and clear the sump. Grinding with little water in the "
                 "tub points to a failing wash pump, and loud humming with no draining to a blocked drain pump, both "
                 "jobs for a repair person."]},

    {"id": "home.noise.water_heater",
     "any": NOISE,
     "also": [["water heater*", "hot water heater*", "hot water tank*", "water tank*", "hot water cylinder*",
               "boiler", "boilers"]],
     "not": NOT_SHOP + ["kettle", "radiator*", "pipes"],
     "answers": ["Popping or rumbling from a tank water heater is usually sediment: minerals settle on the bottom and "
                 "water trapped under them boils. Flush the tank once a year (more with hard water) by turning off "
                 "the power or gas, attaching a hose to the drain valve and draining it until the water runs clear. "
                 "If it's over 10 years old, noisy and starting to leak, plan for a replacement; a boiler that bangs "
                 "needs a service and descale."]},

    {"id": "home.noise.pipes",
     "any": NOISE + ["water hammer"],
     "also": [["pipes", "pipe", "plumbing", "water pipes", "water hammer"]],
     "not": ["drain pipe*", "exhaust pipe*", "car", "car's", "tailpipe", "bagpipe*", "pipe organ", "smoke", "frozen",
             "radiator*", "heating pipes", "gurgl*", "drain*"],
     "answers": ["A bang when you shut a tap quickly or the washing machine stops filling is water hammer: the moving "
                 "water slams to a stop. Have a plumber fit water hammer arrestors near the noisy fixture and check "
                 "the water pressure, which should be under about 80 psi (5.5 bar), adding a pressure-reducing valve "
                 "if it's higher. Pipes that rattle also need clips or foam padding where they hang loose."]},

    {"id": "home.noise.furnace",
     "any": NOISE,
     "also": [["furnace", "furnaces", "heating system", "ductwork", "ducts", "blower", "heat comes on",
               "heat turns on", "heating comes on", "heating turns on"]],
     "not": NOT_SHOP + ["radiator*", "boiler", "water heater*", "ac", "a c", "air conditioner*"],
     "answers": ["A loud bang or boom as the burners light is delayed ignition, where gas builds up before it catches, "
                 "usually from dirty burners: turn the furnace off and call a technician, since it can crack the heat "
                 "exchanger. Milder pops or ticks from the ducts as they warm and cool are normal metal expansion. "
                 "Squealing usually means a worn blower belt or motor bearing, and rattling a loose panel or screw."]},

    {"id": "home.noise.ac",
     "any": NOISE,
     "also": [["ac", "a c", "ac unit*", "air conditioner*", "air conditioning", "central air", "window unit*",
               "mini split*", "heat pump*", "condenser"]],
     "not": NOT_SHOP + ["car", "car's", "phone", "laptop", "fridge", "refrigerator"],
     "answers": ["A buzzing outdoor unit that won't start often has a failing capacitor or contactor, and hissing or "
                 "bubbling can mean a refrigerant leak; both are jobs for a technician. Squealing usually points to "
                 "a worn fan motor or belt, rattling to loose panels or twigs in the fan, and a click at startup is "
                 "normal unless it repeats nonstop. Switch it off if you hear grinding or a loud bang, since running "
                 "it can wreck the compressor."]},

    {"id": "home.noise.freezer",
     "any": NOISE,
     "also": [["freezer", "freezers", "deep freezer*", "chest freezer*", "ice maker*", "icemaker*"]],
     "not": NOT_SHOP + ["fridge", "refrigerator"],
     "answers": ["A steady hum from the compressor and the odd gurgle or crack during defrost are normal. A loud buzz "
                 "from a freezer with an ice maker often means it's trying to fill with no water hooked up, so switch "
                 "the ice maker off. Otherwise make sure it's level and not touching the wall, vacuum the condenser "
                 "coils, and listen for the fan scraping on ice at the back, which means it needs defrosting."]},

    {"id": "home.noise.microwave",
     "any": NOISE + ["spark*", "arcing"],
     "also": [["microwave", "microwaves"]],
     "not": NOT_SHOP + ["popcorn"],
     "answers": ["A low hum while it runs is normal. A loud buzz, a grinding turntable or a hum with no heating means a "
                 "part is failing (often the magnetron, diode or turntable motor), and sparks usually mean metal "
                 "inside or a damaged cover on the inside wall. Stop using it and don't open the case yourself, since "
                 "the capacitor can hold a dangerous charge even unplugged; repairs often cost close to a new one."]},

    {"id": "home.noise.ceiling_fan",
     "any": NOISE,
     "also": [["ceiling fan*"]],
     "not": NOT_SHOP + ["direction", "clean*", "dust*"],
     "answers": ["Turn it off and tighten every screw: the blade screws, the brackets holding each blade and the "
                 "canopy at the ceiling, since loose screws cause most clicks and wobbles. If it still wobbles, use "
                 "the balancing kit that came with it, or a cheap one, to clip a small weight onto the blade that "
                 "steadies it. A hum often comes from a regular dimmer switch, which needs a fan-rated speed control "
                 "instead."]},

    {"id": "home.noise.house_creaks",
     "any": ["creak", "creaks", "creaking", "creaky", "cracking sound*", "cracking noise*", "popping", "groan",
             "groans", "groaning", "noises at night", "noise at night", "noises", "sounds at night"],
     "also": [["house", "home", "attic", "roof", "walls", "ceiling", "new house", "new home", "my house makes",
               "our house"]],
     "not": ["floor", "floors", "floorboard*", "stairs", "door", "doors", "hinge*", "bed", "knee*", "joint*",
             "back", "neck", "bones", "knuckle*", "foundation", "neighbor*", "neighbour*", "party", "music", "dog*",
             "cat*", "baby", "kid*", "mouse", "mice", "rat", "rats", "squirrel*", "raccoon*", "bat", "bats",
             "pipes", "furnace", "ac", "fridge", "water heater", "stomach", "tummy", "belly", "ear", "ears", "head",
             "chest", "breathing", "snor*", "body", "jaw", "hip", "hips", "shoulder*", "car", "car's"],
     "answers": ["Creaks and pops at night are usually the house cooling down: wood framing, roof trusses, ducts and "
                 "pipes expand in the day's warmth and contract as the temperature drops, which is normal, especially "
                 "in a new house that's still settling. Noises right as the heat comes on are ducts warming up. New "
                 "cracks in walls, doors that start sticking or a sagging ceiling are worth a look from an "
                 "inspector."]},
]
