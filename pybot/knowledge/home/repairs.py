"""Small repairs around the house: drywall holes, squeaks, sticking drawers, cabinet doors, dead outlets,
tripped breakers, caulk and gutters. Each answer is the fix itself, with when to stop and call a pro."""

ENTRIES = [
    {"id": "home.repair.drywall_hole",
     "any": ["hole in the wall", "hole in my wall", "hole in our wall", "holes in the wall", "holes in my wall",
             "hole in drywall", "hole in the drywall", "hole in my drywall", "holes in drywall", "patch drywall",
             "patching drywall", "patch the drywall", "drywall patch*", "patch a hole", "patch holes",
             "patch the hole", "patching holes", "patching a hole", "fill holes", "fill a hole", "fill the holes",
             "fill nail holes", "filling holes", "nail holes", "screw holes", "dent in the wall", "repair drywall",
             "fix drywall", "drywall repair*", "doorknob hole", "hole in plaster", "plaster wall*", "spackle",
             "spackling", "hole in a wall"],
     "not": ["golf", "hole in one", "black hole*", "ozone", "sock*", "jeans", "pocket"],
     "answers": ["For nail and screw holes, press in lightweight spackle with a putty knife, let it dry, sand it smooth "
                 "and touch up the paint. For a hole up to about 10 cm (4 inches), stick a self-adhesive mesh patch "
                 "over it, spread two or three thin coats of joint compound a little past the edges, sanding between "
                 "coats, then prime and paint. Bigger holes need a new piece of drywall cut in."]},
    {"id": "home.repair.squeaky_door",
     "any": ["squeak*", "creak*"],
     "also": [["door", "doors", "hinge", "hinges", "cabinet", "cabinets", "gate"]],
     "not": ["floor", "floors", "floorboard*", "stairs", "stair", "bed", "shoes", "sneakers", "brakes", "car",
             "chair"],
     "answers": ["Lift out the hinge pin by tapping it up from below with a nail and hammer, wipe it clean, coat it "
                 "with petroleum jelly, white lithium grease or a few drops of oil, and tap it back in. Swing the door "
                 "a few times to spread it. If it still squeaks, tighten the hinge screws, since a loose hinge rubs."]},
    {"id": "home.repair.squeaky_floor",
     "any": ["squeak*", "creak*"],
     "also": [["floor", "floors", "floorboard*", "stairs", "stair", "steps", "staircase"]],
     "not": ["shoes", "sneakers", "car", "basketball"],
     "answers": ["Work talcum powder or baby powder into the gaps between squeaky floorboards to stop them rubbing. If "
                 "a board is loose, drive a trim-head screw through it into the joist below and fill the hole, or use "
                 "a kit like Squeeeeek No More, which works through carpet too. From an unfinished basement, a wood "
                 "shim glued between the joist and subfloor stops it from below."]},
    {"id": "home.repair.sticking_drawer",
     "any": ["stick*", "stuck", "jam*", "hard to open", "hard to close", "will not close", "does not close",
             "will not open", "does not open", "difficult to open", "not sliding", "does not slide",
             "will not slide", "slide smoothly", "glide"],
     "also": [["drawer", "drawers", "dresser"]],
     "not": ["junk drawer*", "organiz*", "organis*", "declutter*", "sticker*", "sticky note*"],
     "answers": ["For a wooden drawer, rub candle wax or a dry bar of soap along the runners and the bottom edges; that "
                 "fixes most sticking. Check for something caught behind it and tighten any loose screws on the "
                 "slides. Metal slides just need cleaning and a spray of dry silicone lubricant, and in humid weather "
                 "a dehumidifier stops wood from swelling."]},
    {"id": "home.repair.cabinet_door",
     "any": ["sag*", "crooked", "uneven", "will not close", "does not close", "not closing", "will not stay shut",
             "will not stay closed", "misaligned", "out of line", "hangs", "hanging", "loose", "falling off",
             "fell off", "adjust*", "line up", "lines up", "gap"],
     "also": [["cabinet door*", "cupboard door*", "cabinet", "cabinets", "cupboard", "cupboards", "kitchen cabinet*"]],
     "not": ["organiz*", "organis*", "paint*", "clean*", "medicine cabinet", "cabinet minister", "filing cabinet",
             "storage"],
     "answers": ["Most kitchen cabinets have European hinges with two or three adjustment screws: the one nearest the "
                 "door moves it left and right, the back one moves it in and out, and some have a third for up and "
                 "down. Turn them a quarter turn at a time until the door lines up. If a screw just spins, pack the "
                 "hole with wooden toothpicks and glue, let it dry and drive the screw back in."]},
    {"id": "home.repair.dead_outlet",
     "any": ["outlet*", "socket*", "power point*", "receptacle*", "plug point*", "wall plug*"],
     "also": [["stopped working", "not working", "is not working", "does not work", "will not work", "quit working",
               "no power", "dead", "spark*", "buzz*", "warm", "hot", "burning smell", "scorch*", "nothing works",
               "not getting power", "no electricity", "loose"]],
     "not": ["mall", "malls", "outlet store*", "factory outlet*", "outlet shopping", "media outlet*", "news outlet*",
             "creative outlet*", "outlet for", "emotional outlet*", "car", "usb c", "eye socket*", "wrench",
             "socket set"],
     "answers": ["First check whether a wall switch controls it, then look for a GFCI outlet nearby (the kind with "
                 "test and reset buttons, often in the kitchen, bathroom, garage or outside) and press reset, since "
                 "one GFCI can cut power to several outlets. Next check the breaker panel for a tripped breaker. If it "
                 "still has no power, or it's warm, buzzing or scorched, stop using it and call an electrician."]},
    {"id": "home.repair.circuit_breaker",
     "any": ["circuit breaker*", "breaker keeps tripping", "breaker trips", "breaker tripped", "tripped breaker*",
             "tripped a breaker", "tripped the breaker", "reset a breaker", "reset the breaker", "reset my breaker",
             "reset breaker*", "flip the breaker", "breaker box", "breaker panel", "fuse box", "electrical panel",
             "blown fuse", "blew a fuse", "fuse blew", "fuse keeps blowing", "trips the breaker",
             "tripping the breaker", "breaker keeps", "breaker switch", "power keeps tripping", "trip switch",
             "rcd keeps tripping", "consumer unit"],
     "not": ["car", "fuse in my car", "circuit training"],
     "answers": ["Open the panel and look for the switch sitting in the middle or off position. Turn off or unplug "
                 "what was running on that circuit, then push the breaker firmly to off and back to on. If it trips "
                 "again right away or keeps tripping, the circuit is overloaded or has a fault, so move some devices "
                 "to another circuit or call an electrician."]},
    {"id": "home.repair.caulk",
     "any": ["caulk*", "recaulk*", "re caulk*", "sealant", "silicone sealant", "silicone seal", "reseal the tub",
             "reseal the bath", "reseal the shower", "seal around the tub", "seal around the bath"],
     "not": ["car", "windshield", "aquarium", "boat"],
     "answers": ["Cut out the old caulk with a utility knife or a caulk-removal tool, clean the joint with rubbing "
                 "alcohol and let it dry completely. Run painter's tape along both sides, squeeze in a thin, steady "
                 "bead of 100% silicone kitchen-and-bath caulk, smooth it with a wet finger, pull the tape off right "
                 "away and wait 24 hours before using the shower."]},
    {"id": "home.repair.gutters",
     "any": ["gutter*", "downspout*", "eavestrough*", "eaves trough*"],
     "not": ["bowling", "gutter ball*", "in the gutter", "gutter press", "guttermouth"],
     "answers": ["Clean gutters at least twice a year, in late spring and late fall after the leaves drop, and more "
                 "often under pine or oak trees. Set a sturdy ladder on level ground with someone steadying it, never "
                 "lean out past the rails, scoop the debris into a bucket with gloves or a gutter scoop, then flush "
                 "with a hose to check the downspouts drain. For a two-story roof, hiring a pro is usually worth it."]},
    {"id": "home.repair.diy_basics",
     "any": ["basic repairs", "basic home repairs", "simple repairs", "repairs every homeowner", "home repairs i can do",
             "repairs can i do myself", "repairs i can do myself", "fix things around the house",
             "fix things myself", "handy around the house", "learn diy", "learn to fix", "learn basic repairs",
             "basic diy skills", "diy skills"],
     "answers": ["The handful worth learning are fixing a running toilet (usually a new flapper), unclogging a drain "
                 "with a plunger or plastic snake, patching nail holes with spackle, replacing a faucet washer, "
                 "resetting a tripped breaker, re-caulking a tub and swapping a light fixture with the power off. "
                 "A basic kit of screwdrivers, a hammer, pliers, a tape measure, a level and a utility knife covers "
                 "most of them."]},

    {"id": "home.repair.stripped_screw",
     "any": ["stripped screw*", "screw is stripped", "screw stripped", "stripped the screw", "stripped a screw",
             "stripped head", "screw head is stripped", "screw will not come out", "screw does not come out",
             "stuck screw", "remove a screw", "get a screw out", "stripped screw hole*", "screw hole is stripped",
             "screw keeps spinning", "screw just spins", "screw spins", "rounded screw", "screw head is rounded"],
     "not": ["car", "laptop", "phone", "glasses", "eyeglasses"],
     "answers": ["Press a wide rubber band flat between the screwdriver and the screw head for extra grip, then push hard "
                 "while turning slowly. If that fails, tap a slightly bigger bit into the head, or use a cheap screw "
                 "extractor bit in a drill set to reverse. For a stripped hole in wood, pack it with wooden toothpicks "
                 "and glue, snap them flush and drive the screw back in."]},
    {"id": "home.repair.sticking_door",
     "any": ["stick", "sticks", "sticking", "stuck", "rubs", "rubbing", "scrapes", "scraping", "drags", "dragging",
             "hard to close", "hard to open", "will not close", "does not close", "will not latch", "does not latch",
             "not latching", "will not shut", "does not shut", "swollen", "swells", "jams", "jammed"],
     "also": [["door", "doors", "front door", "back door", "bedroom door", "bathroom door", "door frame", "doorframe",
               "interior door"]],
     "not": ["cabinet door*", "cupboard door*", "car door*", "fridge door", "refrigerator door", "oven door",
             "dishwasher door", "shower door*", "sliding door*", "garage door*", "sticker*", "lock*", "key", "keys",
             "kid*", "child*", "toddler", "dog", "cat", "pet*", "locked out"],
     "answers": ["Tighten the hinge screws first, especially on the top hinge, since a sagging door rubs the frame; if a "
                 "screw just spins, swap it for a 3-inch screw that bites into the stud. Look for the shiny rub mark to "
                 "see where it catches. If humidity has swollen the wood, sand or plane that edge a little in drier "
                 "weather and seal it with paint, and move the strike plate if it won't latch."]},
    {"id": "home.repair.find_stud",
     "any": ["find a stud", "find the stud", "find the studs", "finding a stud", "find studs", "locate a stud",
             "locate studs", "stud finder", "wall stud*", "hang shelves", "hang a shelf", "hanging shelves",
             "put up shelves", "put up a shelf", "mount shelves", "mount a shelf", "floating shelf", "floating shelves",
             "install shelves", "install a shelf", "wall anchor*", "drywall anchor*", "hang a tv", "mount a tv",
             "mount my tv", "mounting a tv", "tv mount", "hang something heavy", "hang heavy", "mount on the wall",
             "mounting on drywall"],
     "not": ["earring*", "jewelry", "horse", "football", "tire*", "tyre*", "boots", "studs and"],
     "answers": ["Studs usually sit 16 inches (40 cm) apart, center to center, so once you find one the rest follow. A "
                 "stud finder is easiest; without one, knock for a solid sound, look for nail dimples in the "
                 "baseboard, or slide a strong magnet over the wall to find the drywall screws. Screw shelves and TV "
                 "mounts into studs where you can, and use toggle bolts or heavy-duty anchors rated for the weight "
                 "elsewhere."]},
]
