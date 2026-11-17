"""How theme park rides and park visits work, as facts: "How do roller coasters stay on the track?", "How does
Lightning Lane work?", "How do water slides work?", "How often are rides inspected?", "What is a launched
coaster?", "Why do rides close when it's windy?", "Can I bring my dog to Disney World?". These asks reached the
theme park topic tip (0.05), a venues cell for another facet (ticket prices for "how much does a coaster cost
to build", coaster physics for bumper cars) or another sense of a word (presentation slides, the physics of
lightning and wind). Visit advice (crowds, tickets, height limits, what to bring) is the venues tables';
ride records and the first coaster are outings.py's and stage_facts.py's; whether a skip-the-line pass is
worth it is outings.py's."""

_COASTER = ["roller coaster*", "rollercoaster*", "coaster*"]
_RIDES = _COASTER + ["ride", "rides", "thrill ride*", "attraction*", "drop tower*", "ferris wheel*"]
# Named parks and park words, without a bare "park" (dog park, parking, national park).
_PARK = ["theme park*", "amusement park*", "water park*", "waterpark*", "disney*", "universal", "six flags",
         "cedar point", "legoland", "busch gardens", "seaworld", "dollywood", "epic universe", "magic kingdom",
         "epcot", "hollywood studios", "animal kingdom", "alton towers", "knott's berry farm", "funfair*",
         "carnival*", "county fair*", "state fair*"]
_WATER = ["water park*", "waterpark*", "water slide*", "waterslide*", "aquapark*", "aqua park*", "splash pad*",
          "pool", "pools", "flume*", "lazy river*", "wave pool*"]
# Coasters in games, toys and school projects, and life's ups and downs, are not park rides.
_NOT_TOY = ["tycoon", "planet coaster", "minecraft", "roblox", "lego", "k nex", "knex", "marble*", "toy", "toys",
            "cardboard", "paper", "popsicle", "emotional", "emotions", "my life", "mood*", "feelings"]
_WORKS = ["how", "why", "what is", "what are", "what does", "what do", "work", "works", "explain*", "mean"]

ENTRIES = [
    {"id": "ent.ride_facts.coaster_track",
     "any": ["stay on the track*", "stays on the track*", "stay on their track*", "stay on its track*",
             "off the track*", "off the rails", "fly off", "flying off", "fall off", "falling off", "fall out*",
             "falling out", "upside down", "in a loop", "through a loop", "through the loop",
             "loops work", "loop work", "do loops", "go through loops", "going through a loop"],
     "also": [_COASTER + ["loop ride*", "upside down ride*", "thrill ride*", "rides"]],
     "not": _NOT_TOY + ["bike*", "bicycle*", "horse*", "motorcycle*", "skateboard*", "scooter*", "train set*"],
     "answers": ["Coaster cars can't leave the track because each wheel assembly clamps the rail from three "
                 "sides: running wheels on top, upstop wheels underneath and guide wheels on the side, so the "
                 "train stays locked on even upside down. In a loop, your speed presses you into the seat, so "
                 "riders stay put through the inversion, and the lap bar or harness is there as a backup."],
     "ask": ""},
    {"id": "ent.ride_facts.lightning_lane",
     "any": ["lightning lane*", "genie", "genie plus", "multi pass*", "single pass*"],
     "also": [_PARK + ["lightning lane*", "rides", "ride"], _WORKS + ["book*", "use", "using", "buy*"]],
     "not": ["worth", "aladdin", "movie*", "film*", "robin williams", "lamp", "wish*", "ski*", "snowboard*"],
     "answers": ["Lightning Lane is Disney's paid line-skip: you buy it in the Disney app for your park day, "
                 "book return times for rides, and at your time you scan in at the Lightning Lane entrance and "
                 "usually wait 5 to 15 minutes instead of an hour. Multi Pass lets you hold three bookings at "
                 "once and book another after each one, Single Pass buys one entry to a headline ride like TRON, "
                 "and prices change by date."],
     "ask": ""},
    {"id": "ent.ride_facts.express_how",
     "any": ["express pass*", "universal express", "fast lane*", "flash pass*", "fastpass*", "fast pass*",
             "skip the line pass*", "line skip*", "skip the line"],
     "also": [_PARK + ["rides", "ride", "roller coaster*"], _WORKS + ["use", "using"]],
     "not": ["worth", "lightning lane*", "genie", "airport*", "security", "tsa", "highway*", "freeway*",
             "motorway*", "driving", "traffic", "lane change*", "toll*", "museum*", "zoo", "ikea"],
     "answers": ["A skip-the-line pass sends you through a separate, much shorter queue at each ride: Universal "
                 "Express gives one quick entry per ride (Unlimited lets you re-ride), and Six Flags and Cedar "
                 "Fair parks sell their own versions, the Flash Pass and Fast Lane, checked by a wristband or "
                 "app scan at the entrance. You buy it per day on top of admission, prices climb on busy dates, "
                 "and a few rides can be left out, so check the list first."],
     "ask": ""},
    {"id": "ent.ride_facts.water_slides",
     "any": ["water slide*", "waterslide*", "body slide*", "tube slide*", "slides", "slide"],
     "also": [_WATER, ["how", "why", "work", "works", "so fast", "how fast", "water on", "water down",
                       "slippery", "friction"]],
     "not": ["presentation*", "powerpoint", "slideshow*", "google slides", "slide deck*", "keynote", "playground*",
             "microscope*", "landslide*", "mudslide*", "slide into", "slider*", "baseball", "slip and slide",
             "install*", "buy*", "backyard", "inflatable*", "diy", "build*"],
     "answers": ["A water slide is a smooth fiberglass chute with a pump that sends water to the top and lets it "
                 "stream down the whole way, so you ride a thin film of water with almost no friction while "
                 "gravity does the rest. The height and steepness of the drops set your speed, bigger slides use "
                 "tubes or rafts, and each one ends in a splash pool or a long run-out lane that slows you down."],
     "ask": ""},
    {"id": "ent.ride_facts.wave_pool",
     "any": ["wave pool*", "make waves", "make the waves", "making waves", "makes waves", "makes the waves",
             "waves work"],
     "also": [_WATER],
     "not": ["ocean*", "beach*", "surf lesson*", "radio", "microwave*", "sound wave*"],
     "answers": ["A wave pool makes its waves at the deep end, where machines push water into the pool in "
                 "pulses: big fans blow air into chambers that force the water out, or paddles and plungers "
                 "shove it forward. The waves roll toward the shallow, sloped end like a beach, and most pools "
                 "run in cycles of about ten minutes of waves and then a calm break."],
     "ask": ""},
    {"id": "ent.ride_facts.inspections",
     "any": ["inspect*", "maintenance", "maintained", "maintain*", "safety check*", "checked", "check the rides",
             "check rides", "test the rides", "test rides", "tested", "safety test*"],
     "also": [_RIDES, ["how often", "often", "how do", "how are", "how is", "who", "how", "daily", "every day",
                       "regularly", "do they", "does anyone"]],
     "not": _NOT_TOY + ["car", "cars", "bike*", "bicycle*", "motorcycle*", "horse*", "scooter*", "uber", "lyft",
                        "taxi*", "elevator*", "escalator*", "playground*", "home", "house", "chimney", "furnace",
                        "ride share*", "rideshare*", "car ride*", "bus ride*", "train ride*", "mower*", "lawn*",
                        "ride on", "skates", "car seat*"],
     "answers": ["Rides are checked every day: before the park opens, maintenance crews walk the track and inspect "
                 "the wheels, restraints, brakes and sensors, then run test cycles, often with water-filled "
                 "dummies, before anyone boards. Parts are replaced on a set schedule, rides get a deep overhaul "
                 "in the off-season, and most US states and insurers also send inspectors at least once a year."],
     "ask": ""},
    {"id": "ent.ride_facts.design_build",
     "any": ["design*", "build*", "built", "construct*", "engineer*", "come up with", "invent new", "create new",
             "plan new", "cost to build", "costs to build"],
     "also": [_COASTER + ["ride", "rides", "attraction*", "new rides", "new ride"],
              _PARK + _COASTER + ["parks", "imagineer*"]],
     "not": _NOT_TOY + ["career", "job", "jobs", "become", "degree", "study", "studying", "college", "major",
                        "bike*", "bicycle*", "horse*", "car", "cars", "build up", "building up", "muscle*",
                        "stamina", "endurance", "training", "costume*", "cosplay*", "sandcastle*", "fort", "game",
                        "games", "video game*", "app", "website", "my own", "backyard", "diy", "kids", "child*",
                        "when was", "when were", "when did", "what year", "how old", "oldest", "first roller coaster",
                        "first coaster"],
     "answers": ["A new coaster takes about two to four years from idea to opening: the park picks the spot and "
                 "the thrills it wants, and a ride maker such as Intamin, B&M, Vekoma or RMC designs the track on "
                 "computers, modeling the speed and g-forces on riders at every point. The steel track is made in "
                 "a factory and bolted together on site, then tested for weeks with water-filled dummies; a big "
                 "coaster costs about $10 million to over $30 million."],
     "ask": ""},
    {"id": "ent.ride_facts.wind_closures",
     "any": ["windy", "wind", "winds", "gust*", "lightning", "thunder*", "storm*"],
     "also": [_RIDES, ["close*", "closed", "closing", "shut*", "stop*", "down", "not running", "not open"]],
     "not": ["lightning lane*", "wind down", "winding down", "bike*", "kite*", "sailing", "boat*", "emotional"],
     "answers": ["Rides shut in high winds because gusts can push cars off their designed speeds and sway tall "
                 "structures, so each ride has a wind limit from its maker, often around 30 to 40 mph, and the "
                 "tallest coasters and Ferris wheels close first. Outdoor rides also stop whenever lightning is "
                 "within about 5 to 10 miles, and most reopen within an hour, so wait nearby rather than leave."],
     "ask": ""},
    {"id": "ent.ride_facts.launch",
     "any": ["launch*", "linear motor*", "hydraulic*", "catapult*"],
     "also": [_COASTER + ["ride", "rides"], _WORKS + ["how fast"]],
     "not": _NOT_TOY + ["rocket*", "nasa", "spacex", "product*", "app", "website", "business", "startup*", "boat*",
                        "when did", "when was", "when does", "when will", "opening day", "opened"],
     "answers": ["A launched coaster skips the slow chain lift and shoots the train from a standstill to full "
                 "speed in a few seconds, using rows of electromagnets (linear motors) under the track or a "
                 "hydraulic catapult that reels it forward on a cable. Formula Rossa in Abu Dhabi hits 149 mph in "
                 "under five seconds, and VelociCoaster in Orlando and Top Thrill 2 in Ohio are famous launches."],
     "ask": ""},
    {"id": "ent.ride_facts.bumper_cars",
     "any": ["bumper car*", "dodgem*"],
     "also": [["how", "why", "what", "work", "works", "powered", "power", "electric*", "move", "go"]],
     "answers": ["Classic bumper cars run on electricity: a pole on the back touches a charged wire mesh in the "
                 "ceiling and the metal floor completes the circuit, powering a small electric motor in each car. "
                 "Newer ones use a floor of alternating metal strips or batteries instead, and the thick rubber "
                 "ring around each car soaks up the bumps."],
     "ask": ""},
    {"id": "ent.ride_facts.pets",
     "any": ["pet", "pets", "dog", "dogs", "puppy", "service dog*", "service animal*", "emotional support animal*"],
     "also": [_PARK, ["allowed", "allow", "bring", "take", "come", "kennel*", "welcome", "friendly", "can i",
                      "can we", "do they", "leave"]],
     "not": ["dog park*", "pet store*", "petting zoo*", "movie*", "film*", "character*", "cartoon*", "costume*",
             "national park*", "hotel*", "resort hotel*"],
     "answers": ["Theme parks don't allow pets inside, only trained service dogs (emotional support animals "
                 "usually don't count), but some big parks have a place to leave them for the day: Disney World "
                 "has the Best Friends Pet Care resort and Universal Orlando a kennel by the parking garage. "
                 "Book ahead, bring vaccination records and plan a midday walk."],
     "ask": ""},
    {"id": "ent.ride_facts.pregnancy",
     "any": ["pregnant", "pregnancy", "expecting a baby", "weeks pregnant", "months pregnant", "baby bump",
             "trimester"],
     "also": [_RIDES + _PARK],
     "not": ["car ride*", "bus ride*", "train ride*", "bike*", "bicycle*", "cycling", "horse*", "riding", "flight*",
             "plane*", "road trip*"],
     # Above the venues ride picks (0.64): a pregnant visitor's "which rides?" needs this answer.
     "weight": 0.1,
     "answers": ["Most roller coasters, drop towers, spinning rides, simulators and big water slides post a warning "
                 "against riding while pregnant, because sudden jolts and lap bars across the belly can harm the "
                 "pregnancy, so skip anything with that sign. Gentle rides are usually fine, like carousels, "
                 "trains, slow boat rides and shows; the park's ride guide or app lists them, and it's worth "
                 "checking with your doctor too."],
     "ask": ""},
    {"id": "ent.ride_facts.park_food",
     "any": ["what food", "what kind of food", "what kinds of food", "food options", "food choices", "what to eat",
             "what can i eat", "where to eat", "where should we eat", "where should i eat", "how is the food",
             "is the food", "good food", "best food", "best snack*", "famous food*", "must eat", "must try food*",
             "what snacks", "what foods", "food like", "food there", "food at"],
     "also": [_PARK],
     "not": ["bring", "pack", "own food", "outside food", "cooler", "allowed", "picnic", "festival*", "allerg*",
             "gluten", "vegan", "vegetarian", "kosher", "halal", "diet*", "budget", "cheap", "save money"],
     "answers": ["Park food is mostly classic fast food, like burgers, chicken tenders, pizza, fries and hot dogs, "
                 "plus treats such as funnel cakes, churros, ice cream and giant turkey legs, and big resorts add "
                 "sit-down restaurants and signature snacks like Disney's Dole Whip and Universal's Butterbeer. "
                 "Expect about $15 to $25 for a meal, so a refillable water bottle and a few snacks save money."],
     "ask": ""},
]
