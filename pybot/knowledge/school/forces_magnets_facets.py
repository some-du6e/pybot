"""Forces and magnets asks the basics miss (task #591), often relayed ("My kid asked me..."): why it's
hard to stop or walk on ice, why the Moon and satellites don't fall, what friction does to a rolling
ball, tire and shoe treads, a balloon let go, cutting a magnet, what makes a magnet, magnets losing
strength, Earth's field (where it comes from, protection, flips, magnetic vs true north), maglev
trains and floating toys, and dogs lining up north-south to poop.

forces_basics.py and heat_electricity_basics.py hold the basics (falling, floating, Newton's laws,
compass, what magnets stick to, poles); the glossary defines friction, gravity and magnetism, and
these entries stay off plain definitions. Every answer is a fact, so "ask": "" keeps the context's
follow-up question off it."""


def _has(turn, *words):
    return any(w in turn.wordset for w in words)


# ---- ice ----

_ICE_CAR = ("Ice gives your tires far less friction to grip: its surface is smooth and coated with a thin film of "
            "water, so the rubber can't dig in the way it bites into rough pavement. The brakes only stop the wheels "
            "turning; it's the grip between tire and road that actually slows the car, so on ice it keeps sliding, "
            "and stopping can take up to ten times as far.")
_ICE_FEET = ("Ice is slippery because its surface is very smooth and covered by a thin film of liquid water that "
             "works like a lubricant, so there's little friction between your shoes and the ground. Without that "
             "grip your foot slides instead of pushing off, which is why sand, salt and studded soles help.")


def _ice(turn, ctx):
    if _has(turn, "car", "cars", "tire", "tires", "tyre", "tyres", "brake", "brakes", "braking", "drive", "driving",
            "drove", "road", "roads", "truck", "bike", "wheels", "vehicle", "van"):
        return _ICE_CAR
    return _ICE_FEET


# ---- orbits ----

_MOON = ("Gravity pulls the Moon toward us all the time, so it really is falling, but at the same time it races "
         "sideways at about 1 km (0.6 miles) every second. As it falls, it travels so far sideways that Earth's "
         "curved surface drops away beneath it, so it misses us again and again; that never-ending fall around a "
         "planet is an orbit. Satellites and the space station stay up the same way.")
_SATELLITE = ("Satellites stay up because they're falling around Earth, not hovering: they move sideways so fast, "
              "about 28,000 km/h (17,500 mph) for the space station, that as gravity pulls them down, Earth's curved "
              "surface falls away beneath them just as quickly. That's what an orbit is, and without the sideways "
              "speed they'd drop straight down.")


def _orbit(turn, ctx):
    if _has(turn, "moon") and not _has(turn, "satellite", "satellites", "iss"):
        return _MOON
    return _SATELLITE


# ---- friction on a rolling or sliding thing ----

def _friction(turn, ctx):
    text = ("Friction is the force that pushes back whenever two surfaces rub or roll against each other: tiny bumps "
            "on each one catch and drag on the other, turning the motion into a little heat. A rolling ball keeps "
            "pressing into the surface and getting tugged back, so it loses a bit of speed every moment until it "
            "stops.")
    if _has(turn, "carpet", "carpets", "rug", "rugs"):
        return text + (" Carpet is full of soft loops that squash under the ball and catch on it, far more than a "
                       "smooth floor does, so on carpet it stops much sooner.")
    if _has(turn, "grass", "lawn", "field"):
        return text + " Grass bends and drags on a ball, so it slows much faster than on a paved court."
    if _has(turn, "ice", "icy"):
        return text + " Smooth ice has very little friction, which is why things glide so far on it."
    return text + " On a smoother surface it rolls farther, and with no friction at all it would never stop."


# ---- treads ----

def _treads(turn, ctx):
    if _has(turn, "shoe", "shoes", "boot", "boots", "sneaker", "sneakers", "sole", "soles", "cleats"):
        return ("The grooves in a sole squeeze water out of the way and give the rubber edges something to bite "
                "with, so your shoe keeps gripping on wet or loose ground instead of sliding. It's the same reason "
                "tires have treads.")
    return ("Treads give water somewhere to go: the grooves channel it out from under the tire so the rubber stays "
            "pressed against the road. On a smooth tire a film of water can build up and lift it off the road, "
            "called hydroplaning, and the car skids; the grooves and edges also bite into snow and mud for grip.")


# ---- Earth's magnetic field ----

_FIELD_PROTECT = ("It shields us from the solar wind, the stream of charged particles pouring off the Sun, steering "
                  "most of it around the planet. Without it, the solar wind would slowly strip away the atmosphere, "
                  "as happened on Mars, and the particles that slip in near the poles light up the sky as auroras.")
_FIELD_FLIP = ("Yes: every few hundred thousand years, on average, Earth's magnetic north and south swap places. The "
               "last full flip was about 780,000 years ago, a reversal takes a thousand years or more, and plants "
               "and animals came through hundreds of them with no sign of mass extinctions.")
_FIELD_NORTH = ("Not quite: magnetic north, where a compass points, wanders and sits hundreds of kilometers from the "
                "geographic North Pole. It has been drifting from northern Canada toward Siberia at up to about 50 km "
                "(30 miles) a year, which is why maps print a compass correction called declination.")
_FIELD_ORIGIN = ("Earth's outer core is a churning sea of molten iron, and as the planet spins, that flowing metal "
                 "sets up electric currents, which in turn make the magnetic field. It's called the geodynamo, and it "
                 "has kept running for billions of years.")


def _earth_field(turn, ctx):
    if _has(turn, "protect", "protects", "protecting", "protection", "shield", "shields", "without", "need",
            "important", "solar", "radiation"):
        return _FIELD_PROTECT
    if _has(turn, "flip", "flips", "flipped", "flipping", "reverse", "reverses", "reversal", "reversals", "switch",
            "switches", "swap", "swaps"):
        return _FIELD_FLIP
    if "true north" in turn.text or _has(turn, "geographic", "wander", "wanders", "drift", "drifts", "drifting",
                                         "moving", "moves", "shift", "shifts", "shifting"):
        return _FIELD_NORTH
    return _FIELD_ORIGIN


# ---- maglev ----

_MAGLEV_HOW = ("Maglev trains float on magnetic force instead of rolling on wheels: magnets under the train and in the "
               "guideway push or pull it about 1 to 10 cm (up to 4 inches) off the track, and other magnets switched "
               "on and off in sequence pull it forward. With nothing rubbing, there's no wheel friction, so they "
               "glide quietly at 300 to 600 km/h.")
_MAGLEV_WHY_NOT = ("Maglev lines cost far more to build than ordinary railways, because they need a whole new, "
                   "precisely built guideway packed with magnets or coils, and they can't use existing tracks or "
                   "stations. That's why only a few run today, in China and Japan, where a 500 km/h line between "
                   "Tokyo and Nagoya is being built.")
_MAGLEV_SPEED = ("The Shanghai airport maglev, the first high-speed one in passenger service, opened in 2004 and runs "
                 "at up to 300 km/h (186 mph), and it used to reach 431 km/h. In tests, Japan's SCMaglev hit 603 km/h "
                 "(375 mph) in 2015, the record for any train.")
_MAGLEV_TOY = ("A floating globe or speaker has an electromagnet whose pull a sensor adjusts thousands of times a "
               "second, holding the magnet in the toy at just the right height. With fixed magnets alone it would "
               "always flip over or fall, so the electronics are what keep it hovering.")


def _maglev(turn, ctx):
    if _has(turn, "toy", "toys", "globe", "desk", "speaker", "plant", "pot", "lamp", "bulb", "top"):
        return _MAGLEV_TOY
    if _has(turn, "fast", "faster", "fastest", "speed", "speeds", "quick", "record"):
        return _MAGLEV_SPEED
    if "why do not" in turn.text or "why are not" in turn.text or "why is not" in turn.text or _has(
            turn, "expensive", "cost", "costs", "everywhere", "common", "rare"):
        return _MAGLEV_WHY_NOT
    return _MAGLEV_HOW


ENTRIES = [
    # ---- forces ----
    {"id": "school.forces.ice_slippery",
     "any": ["ice", "icy", "black ice", "frozen road*", "frozen sidewalk*", "frozen pavement"],
     "also": [["stop", "stopping", "brake", "brakes", "braking", "grip", "slide", "slid", "slides", "sliding", "skid",
               "skids", "skidded", "skidding", "slip", "slips", "slipped", "slipping", "slippery", "spin out",
               "spun out", "traction"],
              ["why", "how come", "what makes", "harder", "longer", "physics"]],
     "not": ["ice cream", "ice cube*", "iced", "ice maker", "ice pack*", "ice bath*", "drink*", "hockey", "rink",
             "figure skat*", "how do i", "how can i", "how to", "how should i", "tips", "safely", "should i",
             "what should", "insurance", "tickets", "fault"],
     "ask": "",
     "weight": 0.1,
     "answers": [_ice]},
    {"id": "school.forces.orbit_not_falling",
     "any": ["moon", "satellite", "satellites", "space station", "iss"],
     "also": [["fall", "falls", "falling", "fall down", "falls down", "crash*", "fall to earth",
               "fall into", "stay up", "stays up", "stay in orbit", "stays in orbit", "keep orbiting", "keeps orbiting",
               "fall on us", "hit the earth", "hit earth", "stay in the sky", "stays in the sky", "orbit", "orbits",
               "orbiting"],
              ["why", "how", "how come", "what keeps", "what stops", "what holds"]],
     "not": ["phase*", "full moon", "new moon", "crescent", "tide", "tides", "eclipse*", "moon landing*", "moonlight",
             "honeymoon", "crater*", "far side", "dark side", "same side", "color", "orange", "red", "size",
             "how far", "distance", "moving away", "drifting away", "made of", "rocket*", "launch*", "tv", "internet",
             "dish", "phone", "gps", "starlink", "asleep", "sleep*", "baby", "werewolf*", "moon cake*", "mooncake*",
             "fell asleep", "in love"],
     "ask": "",
     "answers": [_orbit]},
    {"id": "school.forces.friction_slows",
     "any": ["friction", "stop rolling", "stops rolling", "eventually stops", "eventually stop", "keep rolling",
             "keeps rolling", "roll forever", "rolls forever", "slows down and stops", "slow down and stop",
             "slow down", "slows down", "come to a stop", "comes to a stop"],
     "also": [["ball", "balls", "marble", "marbles", "toy car*", "puck", "wheel", "wheels", "cart", "box", "book",
               "sled", "skateboard", "rolling", "roll", "rolls", "slide", "sliding", "carpet", "grass", "floor",
               "rug", "surface", "surfaces"],
              ["what does", "how does", "why", "how come", "actually", "explain", "what makes", "work", "works"]],
     "not": ["between us", "relationship*", "family", "coworker*", "team", "conflict", "marriage", "politics",
             "engine", "rash", "chafing", "skin", "blister*", "lube", "lubricant", "joint*", "knee", "knees", "hip",
             "brakes", "bowling score", "computer", "laptop", "phone", "internet", "wifi", "metabolism", "aging",
             "heart", "breathing", "traffic", "speed limit", "music", "song", "tempo", "video"],
     "ask": "",
     "weight": 0.1,
     "answers": [_friction]},
    {"id": "school.forces.treads",
     "any": ["tread", "treads", "grooves", "groove", "tread pattern", "tread patterns"],
     "also": [["tire", "tires", "tyre", "tyres", "shoe", "shoes", "boot", "boots", "sneaker*", "sole", "soles", "cleats"],
              ["why", "how come", "what is the point", "purpose", "what do", "for"]],
     "not": ["depth", "penny", "replace*", "worn", "bald", "how long", "last", "buy", "brand*", "best", "cost",
             "price*", "rotate", "rotation", "pressure", "record*", "vinyl", "music", "dance", "treadmill*"],
     "ask": "",
     "answers": [_treads]},
    {"id": "school.forces.balloon_let_go",
     "any": ["balloon", "balloons", "balloon rocket*", "balloon car*"],
     "also": [["let go", "let it go", "let go of", "release*", "fly around", "flies around", "zoom*", "whiz*",
               "whizz*", "shoot*", "fly away", "flies away", "fly off", "flies off", "zip*", "propel*", "rocket",
               "fly across", "flies across", "flying around", "takes off", "balloon rocket*", "balloon car*"],
              ["why", "how", "how come", "what makes", "explain"]],
     "not": ["birthday", "party", "decor*", "helium", "hot air", "pop", "pops", "popped", "popping", "garland",
             "arch", "animal*", "water balloon*", "float*", "sky", "lantern*", "angioplasty", "medical", "stomach",
             "payment", "mortgage", "loan"],
     "ask": "",
     "answers": ["Air rushes out of the open neck, and pushing that air backward pushes the balloon forward, the same "
                 "equal-and-opposite reaction from Newton's third law that drives a rocket. It zigzags because the "
                 "floppy neck keeps flapping and changing the direction of the jet, and it stops once the stretched "
                 "rubber has squeezed all the air out."]},

    # ---- magnets ----
    {"id": "school.magnets.cut_in_half",
     "any": ["cut a magnet", "cut the magnet", "cut magnets", "break a magnet", "broke a magnet", "break the magnet",
             "broke the magnet", "magnet in half", "magnets in half", "magnet breaks", "magnet broke",
             "split a magnet", "snap a magnet", "magnet into pieces", "magnet in two", "cut it in half",
             "break it in half", "broke it in half", "broken magnet"],
     "also": [["magnet", "magnets", "magnetic"]],
     "ask": "",
     "answers": ["You get two smaller magnets, each with its own north and south pole. However many times you cut "
                 "it, every piece ends up with both poles, because each atom inside acts like a tiny magnet; nobody "
                 "has ever found a north pole on its own."]},
    {"id": "school.magnets.what_makes_magnetic",
     "any": ["what makes a magnet", "what makes magnets", "why are magnets magnetic", "why is a magnet magnetic",
             "what makes something magnetic", "what makes metal magnetic", "what makes metals magnetic",
             "why are some metals magnetic", "why is iron magnetic", "where does magnetism come from",
             "what causes magnetism", "what makes things magnetic", "how do magnets work", "how does a magnet work",
             "how magnets work", "how do magnets actually work", "how does magnetism work", "magnetic domains",
             "inside a magnet"],
     "not": ["earth", "planet", "mri", "therapy", "bracelet*", "fridge door", "speaker*", "motor*", "maglev"],
     "ask": "",
     "weight": 0.2,
     "answers": ["Every electron acts like a tiny magnet. In most materials those tiny magnets point every which way "
                 "and cancel out, but in iron, nickel and cobalt they line up together in small regions called "
                 "domains, and when most of the domains in a piece point the same way, the whole thing becomes a "
                 "magnet that pulls on other iron."]},
    {"id": "school.magnets.lose_strength",
     "any": ["lose their magnetism", "lose its magnetism", "lose magnetism", "lose strength", "lose their strength",
             "lose its strength", "get weaker", "gets weaker", "weaken", "weakens", "wear out", "run out", "last forever",
             "demagnetize*", "demagnetise*", "lost its magnetism", "lost their magnetism", "stop being magnetic",
             "stopped being magnetic", "stopped sticking", "stop sticking", "not as strong"],
     "also": [["magnet", "magnets", "magnetic"]],
     "not": ["card", "credit card", "phone", "battery", "mri", "therapy", "bracelet*", "mattress", "insole*",
             "eyelash*"],
     "ask": "",
     "answers": ["Yes, magnets can weaken, but slowly: a good permanent magnet loses only a tiny fraction of its "
                 "strength over decades. Heat is the quickest way to ruin one, since above a certain temperature, its "
                 "Curie point, its domains fall out of line, and dropping it, hammering it or holding a strong "
                 "magnet against it the wrong way can scramble them too."]},
    {"id": "school.magnets.earth_field",
     "any": ["magnetic field", "magnetic fields", "magnetic poles", "magnetic pole", "magnetic north", "magnetism",
             "magnetosphere"],
     "also": [["earth", "earth's", "earths", "planet", "our planet", "world"],
              ["why", "cause*", "come from", "comes from", "make*", "create*", "generate*", "produce*", "protect*",
               "shield*", "solar wind", "without", "need", "important", "flip*", "revers*", "switch*", "swap*",
               "true north", "geographic", "wander*", "drift*", "move", "moves", "moving", "shift*"]],
     "not": ["bird*", "turtle*", "pigeon*", "animal*", "dog", "dogs", "whale*", "fish", "bees", "compass app",
             "northern lights", "aurora*", "mri", "therapy"],
     "ask": "",
     "weight": 0.15,
     "answers": [_earth_field]},
    {"id": "school.magnets.maglev",
     "any": ["maglev", "maglevs", "magnetic levitation", "levitat*", "floating train*", "magnetic train*",
             "trains that float", "float on magnets", "floats on magnets"],
     "also": [["maglev", "maglevs", "magnet", "magnets", "magnetic", "train", "trains", "levitation", "levitate*",
               "levitating", "toy", "globe", "speaker"]],
     "not": ["yoga", "meditat*", "magic", "magician*", "trick", "dream*", "ghost*", "witch*", "harry potter", "spell*",
             "ticket*", "book", "booking", "tour*", "visit*", "ride", "riding", "itinerary", "airport transfer",
             "hotel", "take the maglev", "taking the maglev", "can i take", "should i take", "how much", "price*",
             "schedule", "timetable", "worth it", "metro", "subway", "taxi", "luggage"],
     "not_qtypes": ["definition"],
     "ask": "",
     "weight": 0.2,
     "answers": [_maglev]},
    {"id": "school.magnets.dog_north_south",
     "any": ["magnetic", "magnetism", "magnetic field", "north south", "north to south", "compass", "magnet",
             "magnets", "earth's field"],
     "also": [["dog", "dogs", "puppy", "puppies"],
              ["poop*", "pee*", "potty", "bathroom", "business", "circle*", "squat*", "face", "faces", "facing",
               "line up", "lines up", "align*", "direction"]],
     "ask": "",
     "weight": 0.1,
     "answers": ["Possibly, yes. Researchers followed 70 dogs for two years and found they mostly lined their bodies "
                 "up along the north-south axis to do their business, an effect that vanished on days when Earth's "
                 "magnetic field was disturbed. Nobody knows for sure why it would matter to them, and the circling "
                 "itself is mostly about tamping down a comfortable, safe spot."]},
]
