"""School topics beyond their definitions: the aspects people ask next, alone or right after "What
is a sound wave?" (how vibrations become sound, whether sound needs a medium),
whether Earth's magnetic field changes, kinds of communities and online communities, why diversity
helps a neighborhood, where rain goes besides runoff and why runoff matters, protecting
ecosystems, what affects a life cycle and how people change other species' life cycles, the
y-intercept, whether air is matter, atoms and molecules, cloning, the liver in digestion, digital
communication, whether earthquakes can strike anywhere, when simple machines were first used,
whether time passes the same everywhere, how many elements there are and who lives on the tundra.
Plain definitions ("What is runoff?") stay in the glossary (pybot/glossary/)."""

_SOUND = ["sound wave", "sound waves", "soundwave", "soundwaves", "speed of sound", "does sound", "can sound",
          "sound travel", "sound travels", "sound move", "sound moves", "sound need", "sound needs",
          "sound to travel", "sound be heard", "sound is", "sound go", "sound goes", "sound work"]
_MACHINE_NOT = ["car", "cars", "engine", "phone", "washer", "washing machine", "dryer", "fridge", "refrigerator",
                "laptop", "computer", "fan", "tire", "tires", "brake", "brakes", "steering", "dishwasher",
                "my house", "pipes", "walls"]
_EARTH = ["earth", "earth's", "earths", "planet", "our planet", "world", "compass", "compasses", "north pole",
          "south pole", "magnetic north", "north magnetic pole", "south magnetic pole"]
_LIFE_CYCLE = ["life cycle", "life cycles", "lifecycle", "lifecycles"]
_LIFE_CYCLE_NOT = ["product", "products", "software", "project", "projects", "customer", "customers", "battery",
                   "batteries", "brand", "marketing", "business", "sales", "star", "stars", "data", "app",
                   "development", "employee", "employees", "policy", "loan"]
_QUAKE = ["earthquake", "earthquakes", "quake", "quakes", "tremor", "tremors"]

ENTRIES = [
    {"id": "school.sound.vibrations_to_sound",
     "any": ["vibration", "vibrations", "vibrate", "vibrates", "vibrating", "sound wave", "sound waves",
             "soundwave", "soundwaves"],
     "also": [["make sound", "makes sound", "make a sound", "makes a sound", "create sound", "creates sound",
               "produce sound", "produces sound", "become sound", "becomes sound", "turn into sound",
               "turns into sound", "make noise", "makes noise", "create noise", "how do we hear", "how we hear",
               "hear sound", "hear sounds", "hear them", "hear it", "make sounds", "create sounds"]],
     "not": _MACHINE_NOT + ["massage", "phone vibrat*", "good vibrations", "vibes"],
     "answers": ["Sound starts with something vibrating, like a guitar string, a drum skin or your vocal cords. "
                 "Each vibration pushes on the air next to it, squeezing and stretching it, and that pattern "
                 "travels outward as a pressure wave. When the wave reaches your ear it makes your eardrum vibrate "
                 "the same way, and your inner ear turns those vibrations into nerve signals your brain hears as "
                 "sound."]},
    {"id": "school.sound.needs_medium",
     "any": ["medium", "need air", "needs air", "something to travel through", "travel through", "travels through",
             "move through", "moves through", "in water", "through water", "underwater", "through solids",
             "in solids", "through metal", "through walls", "through liquids"],
     "also": [_SOUND],
     "not": ["in space", "outer space", "vacuum", "on the moon", "medium rare", "medium heat", "spirit medium",
             "psychic", "speaker", "speakers", "headphone*", "earbud*", "soundbar", "sound bar", "music",
             "swim*", "pool", "neighbor*", "neighbour*", "apartment", "soundproof*"],
     "answers": ["Sound always needs a medium to travel through: a gas like air, a liquid like water or a solid "
                 "like wood or metal, because it's a vibration passed from particle to particle. It actually "
                 "moves faster through water (about 1,500 meters a second) and steel (about 5,900) than through "
                 "air (about 343), since their tightly packed particles pass the vibration along more quickly."]},
    {"id": "school.earth.magnetic_field_changes",
     "any": ["magnetic field", "magnetic fields", "magnetic north", "magnetic pole", "magnetic poles",
             "geomagnetic field"],
     "also": [["always the same", "the same", "same", "always", "strong", "change", "changes", "changing", "changed",
               "constant", "stable", "stay the same", "stays the same", "move", "moves", "moving", "moved", "drift*",
               "wander*", "weaken*", "weaker", "stronger", "shift*", "over time", "forever", "permanent"],
              _EARTH],
     "not": ["flip*", "revers*", "swap*", "switch*", "trade places", "same as", "bar magnet*", "like a magnet",
             "fridge", "magnet therapy", "mri", "bracelet*", "phone", "bird*", "turtle*", "animal*"],
     "answers": ["No, it's always changing a little. Magnetic north wanders by tens of kilometers a year, lately "
                 "from northern Canada toward Siberia, and the field's strength rises and falls over the "
                 "centuries; it has weakened by about 9% in the past 200 years. Every few hundred thousand years "
                 "the whole field flips so a compass would point south, most recently about 780,000 years ago."]},
    {"id": "school.community.types",
     "any": ["community", "communities"],
     "also": [["types", "type", "kinds", "kind", "different", "rural", "urban", "suburban", "examples", "example"]],
     "not": ["event*", "service*", "college*", "garden*", "center*", "centre*", "theater*", "theatre*",
             "volunteer*", "pool*", "league*", "church*", "gated", "retirement", "senior*", "housing",
             "apartment*", "plant*", "ecosystem*", "organism*", "species", "biolog*", "microb*", "bacteria",
             "animal*", "online", "discord", "reddit", "gaming", "game*", "hobby", "hobbies", "fitness", "gym",
             "outreach", "program*", "project*", "health", "clinic*", "resource*", "helper*", "worker*",
             "diversity", "diverse", "move to", "moving to", "relocat*", "should i", "best"],
     "answers": ["Communities are usually sorted by where people live: rural communities are farms and small towns "
                 "with lots of open land, urban communities are busy cities with many people close together, and "
                 "suburban communities are mostly homes and shops just outside a city. People also form "
                 "communities around something they share rather than a place, like a culture, a religion, a "
                 "school, a hobby or an online group."]},
    {"id": "school.community.online",
     "any": ["online community", "online communities", "virtual community", "virtual communities",
             "internet community", "internet communities", "digital community", "digital communities"],
     "not": ["find", "join", "joining", "recommend*", "best", "good", "for my", "where can", "build", "building",
             "start", "starting", "grow", "growing", "manage*", "moderat*", "safe", "safety", "kids", "child"],
     "answers": ["Online communities form around something people share on the internet, like a hobby, a game, a "
                 "health condition or a school, and they gather in forums, Discord servers, Reddit threads or "
                 "Facebook groups. Members may never see each other face to face, but they still swap advice, back "
                 "each other up and keep shared rules, much like a neighborhood."]},
    {"id": "school.community.diversity_benefits",
     "any": ["diversity", "diverse"],
     "also": [["community", "communities", "neighborhood", "neighborhoods", "neighbourhood", "neighbourhoods",
               "town", "towns", "city", "cities", "society", "country"],
              ["benefit*", "good", "important", "importance", "why", "help", "helps", "advantage*", "positive",
               "matter", "matters", "value", "strength*", "stronger", "better"]],
     "not": ["workplace", "work", "job", "jobs", "team", "teams", "hiring", "employer*", "company", "companies",
             "biodiversity", "plant*", "species", "ecosystem*", "gut", "portfolio", "invest*", "stock*", "diet",
             "food", "crop*", "garden*", "genetic*", "admission*", "university", "dei", "school", "class",
             "classroom"],
     "answers": ["A mix of cultures, ages and backgrounds gives a neighborhood more ideas, skills and businesses, "
                 "from new restaurants and shops to festivals and markets. Kids who grow up around different kinds "
                 "of people tend to be more open-minded and less likely to stereotype, and neighbors learn from "
                 "each other's traditions. It works best when there are shared places, like parks, libraries and "
                 "street events, where people actually meet."]},
    {"id": "school.water.not_all_runoff",
     "any": ["runoff", "rainwater", "rain water"],
     "also": [["all the rain", "all rain", "all the water", "all of the rain", "all rainwater", "all the rainwater",
               "all of it", "where does", "where do", "what happens", "soak*", "absorb*", "groundwater",
               "into the ground", "into the soil", "become runoff", "becomes runoff", "turn into runoff"]],
     "not": ["gutter*", "downspout*", "rain barrel*", "election*", "fertilizer*", "pavement", "paved", "concrete",
             "asphalt", "parking lot*", "basement", "yard", "drink*", "collect*", "harvest*", "plants",
             "garden*", "tank", "tanks"],
     "answers": ["Not all of it. When rain falls, some soaks into the soil and seeps down to become groundwater, "
                 "some is taken up by plant roots or evaporates back into the air, and only the water the ground "
                 "can't absorb runs off. Runoff flows downhill into streams, rivers, lakes and finally the ocean, "
                 "and there's far more of it from roofs and pavement than from forests and fields."]},
    {"id": "school.water.runoff_matters",
     "any": ["runoff"],
     "also": [["important", "importance", "matter", "matters", "good", "bad", "harm*", "helpful", "why", "role",
               "need", "benefit*", "planet", "environment", "nature", "useful", "problem", "problems"]],
     "not": ["election*", "where does", "where do", "all the rain", "all rain", "pavement", "paved", "concrete",
             "asphalt", "parking lot*", "fertilizer*", "farm*", "gutter*", "downspout*", "yard", "basement"],
     "answers": ["Runoff is a big part of the water cycle: it refills the streams, rivers, lakes and reservoirs "
                 "that people, animals and plants depend on, and carries water back to the ocean. Too much of it "
                 "causes trouble, though, since fast runoff erodes soil, floods streets and washes fertilizer, oil "
                 "and litter into rivers, which is why towns build storm drains and rain gardens."]},
    {"id": "school.eco.protect",
     "any": ["ecosystem", "ecosystems"],
     "also": [["protect*", "help protect", "help save", "help keep", "how can we help", "how can i help",
               "save", "conserve", "preserve", "keep healthy", "what can we do", "what can i do", "can we do",
               "can i do"]],
     "not": ["aquarium*", "fish tank*", "terrarium*", "tech", "apple", "app", "apps", "startup*", "business*",
             "gut", "digital", "software", "smart home", "garden ecosystem", "pond"],
     "answers": ["Protect habitat first: support parks and nature reserves, plant native plants and leave some "
                 "wild corners in yards. Cut pollution by using fewer pesticides and fertilizers, never pouring "
                 "oil or chemicals down drains, and picking up litter, especially plastic near water. Saving water "
                 "and energy eases the pressure too, and local cleanups and tree plantings are an easy way to "
                 "pitch in."]},
    {"id": "school.life_cycles.factors",
     "any": _LIFE_CYCLE,
     "also": [["factor*", "affect*", "effect*", "influence*", "speed up", "slow down", "slower", "faster",
               "weather", "temperature", "climate", "shorter", "longer"]],
     "not": _LIFE_CYCLE_NOT + ["human", "humans", "people", "we", "pollution", "pesticide*", "stages", "stage"],
     "answers": ["Temperature is a big one: warmth speeds up growth, so insects and frogs develop faster in a hot "
                 "summer, while cold slows them down or pauses them. Food and water matter too, since a hungry "
                 "caterpillar or a dry tomato plant grows slowly, and so do daylight, predators, disease and the "
                 "genes each living thing inherits. For plants, sunlight, soil nutrients and rain decide how fast "
                 "they flower and fruit."]},
    {"id": "school.life_cycles.human_effects",
     "any": _LIFE_CYCLE,
     "also": [["human", "humans", "people", "we", "pollution", "pesticide*"],
              ["affect*", "effect*", "impact*", "change", "changes", "influence*", "disrupt*", "harm*", "help",
               "helps"]],
     "not": _LIFE_CYCLE_NOT + ["human life cycle", "stages of the human", "stages of human", "during", "puberty",
                              "aging", "adulthood", "our life cycle"],
     "answers": ["In lots of ways, good and bad. Farming and gardening help some plants and animals grow and breed, "
                 "and conservation programs raise endangered species like sea turtles to give them a head start. "
                 "But clearing habitat, pollution, pesticides and climate change can stop eggs hatching, kill "
                 "larvae or shift when plants flower, so the insects and birds that rely on them miss their "
                 "timing."]},
    {"id": "school.maths.y_intercept",
     "any": ["y intercept", "y intercepts", "intercept", "intercepts"],
     "not": ["x intercept*", "football", "pass", "passes", "ball", "phone", "call", "calls", "missile*"],
     "answers": ["The y-intercept is the spot where a line meets the y-axis, which is the value of y when x is "
                 "0. The equation y = mx + b holds both numbers: b gives the intercept and m the steepness, so "
                 "y = 2x + 3 meets the y-axis at 3 and climbs 2 for every step of 1 to the right. The slope says "
                 "how steep the line is, and the intercept says where it starts."]},
    {"id": "school.matter.air_is_matter",
     "any": ["air matter", "air is matter", "air made of matter", "air considered matter", "air count as matter",
             "air a type of matter", "air a form of matter", "air have mass", "air has mass", "air weigh",
             "air weighs", "weight of air", "does air weigh", "air take up space", "air takes up space",
             "is gas matter", "gas is matter", "gases are matter", "are gases matter", "gas a form of matter",
             "gas a type of matter", "gas have mass", "gases have mass", "air have weight", "air has weight"],
     "answers": ["Yes. Air counts as matter: it has mass and fills space even though you can't see it, which is "
                 "why a balloon swells when you blow into it, and a liter of air weighs a little over a gram. It's "
                 "a mix of gases, mostly nitrogen (about 78%) and oxygen (about 21%), and the weight of all the air "
                 "above us is what we feel as air pressure."]},
    {"id": "school.chem.atoms_molecules",
     "any": ["molecule", "molecules"],
     "also": [["atom", "atoms"]],
     "not": ["mole", "moles", "compound*", "element*", "cell", "cells", "dna"],
     "answers": ["Atoms are the single building blocks, and when two or more of them bond together you get a "
                 "molecule. Water is two hydrogen atoms joined to one oxygen atom (H2O), and the oxygen we breathe "
                 "is a pair of oxygen atoms (O2). Which atoms join, and how they're arranged, decides what the "
                 "substance is."]},
    {"id": "school.genetics.cloning",
     "any": ["cloning", "clone", "clones", "cloned"],
     "also": [["genetic*", "genes", "gene", "dna", "dolly", "sheep", "animal", "animals", "pet", "pets", "dog",
               "dogs", "cat", "cats", "human", "humans", "related", "identical", "twin", "twins", "science",
               "scientist*", "biology", "cell", "cells", "organism*", "what is", "what about",
               "how does cloning", "cloning work", "how is cloning", "clone an animal"]],
     "not": ["phone", "voice", "website", "site", "repo", "repository", "git", "github", "hard drive", "ssd",
             "drive", "disk", "card", "key", "fob", "sim", "app", "apps", "software", "laptop", "computer",
             "windows", "mac", "cutting*", "houseplant*", "propagat*", "clone wars", "star wars", "trooper*",
             "game", "games", "outfit", "style", "look", "plant", "plants", "pothos", "succulent*", "tomato*",
             "cannabis", "iphone", "android", "ipad", "pc", "account", "profile"],
     "answers": ["Cloning means making a new living thing with exactly the same DNA as another, so it's very much "
                 "a part of genetics. Scientists cloned Dolly the sheep in 1996 by moving the DNA from an adult "
                 "sheep's cell into an egg cell whose own DNA had been removed, and cattle, horses and even pets "
                 "have been cloned since. Nature makes clones too: identical twins share the same DNA."]},
    {"id": "school.body.liver_digestion",
     "any": ["liver", "liver's", "livers"],
     "also": [["digest*", "digestion", "digestive", "bile", "role", "function", "functions", "job", "purpose",
               "what does the liver do", "what does your liver do", "liver do", "liver does"]],
     "not": ["cook*", "recipe*", "fry*", "chicken liver*", "beef liver", "calf", "pate", "onion*", "dog", "dogs",
             "cat", "cats", "pet", "pets", "cod liver", "eat liver", "eating liver", "fatty liver",
             "liver disease", "cirrhosis", "alcohol*", "drink*", "detox*", "cleanse*", "liver spots",
             "transplant*", "hepatitis", "blood test", "supplement*", "liverpool"],
     "answers": ["The liver makes bile, a greenish-yellow liquid stored in the gallbladder and squeezed into the "
                 "small intestine, where it breaks fat into tiny droplets so enzymes can digest it. It also "
                 "processes the nutrients your intestines absorb, stores sugar and some vitamins for later, and "
                 "filters out toxins and worn-out blood cells. At about 1.5 kg, it's the largest organ inside "
                 "your body."]},
    {"id": "school.earth.quakes_anywhere",
     "any": ["anywhere", "everywhere", "any place", "anyplace", "every country", "every continent",
             "all over the world", "where i live", "my area", "around here", "any country"],
     "also": [_QUAKE],
     "not": ["safe", "safety", "prepare*", "kit", "what do i do", "what should i do", "insurance", "travel*",
             "trip", "visit*"],
     "answers": ["Small earthquakes can happen almost anywhere, but big ones are far more common along the edges of "
                 "tectonic plates, like the Ring of Fire around the Pacific, California, Japan, Turkey and the "
                 "Himalayas. Places in the middle of a plate, like most of Australia, Brazil or the central US, get "
                 "fewer and weaker quakes, though old faults there can still slip: the New Madrid quakes of 1811 "
                 "and 1812 shook Missouri hard."]},
    {"id": "school.machines.first_used",
     "any": ["simple machine", "simple machines"],
     "also": [["first used", "first invented", "first made", "the first", "history", "invent*", "ancient",
               "oldest", "how long have", "how old", "when were", "when was", "when did", "egypt*", "pyramid*",
               "greek*", "discover*", "came from", "origin*", "been around", "long ago"]],
     "not": ["examples at home", "around the house", "in my house", "in the kitchen", "how do they work",
             "types", "six", "6"],
     "answers": ["People have used simple machines since prehistoric times: stone axes and spear points are "
                 "wedges, and levers and ramps moved heavy loads long before anyone wrote about them. The "
                 "Egyptians and Mesopotamians used ramps, levers and wedges to build pyramids and temples about "
                 "4,500 years ago, the wheel and axle appeared around 3500 BC, and the Greek scientist Archimedes "
                 "worked out the math of levers and pulleys in the 200s BC."]},
    {"id": "school.time.same_everywhere",
     "any": ["time the same everywhere", "time always the same", "time is always the same",
             "time the same for everyone", "time is the same everywhere", "time pass the same",
             "time passes the same", "time move at the same", "time flow the same", "time flows the same",
             "time is relative", "is time relative", "time relative", "time different everywhere",
             "time the same in space", "time the same on other planets"],
     "not": ["time zone*", "timezone*", "clock change*", "daylight", "country", "countries", "state", "states",
             "usa", "europe", "uk", "australia", "canada", "city", "cities", "o clock", "what time is it",
             "right now", "flies", "fly", "united states"],
     "answers": ["Not quite. Einstein's relativity showed that time passes more slowly the faster you move and the "
                 "stronger the gravity around you. In everyday life the difference is tiny but real: clocks on GPS "
                 "satellites run about 38 millionths of a second a day fast compared with clocks on the ground, so "
                 "the system has to correct for it, and astronauts on the space station age a tiny bit slower than "
                 "we do."]},
    {"id": "school.chem.how_many_elements",
     "any": ["elements", "element"],
     "also": [["how many"],
              ["periodic table", "there are", "are there", "known", "exist", "in the world", "universe",
               "natural*", "discovered"]],
     "not": ["design", "art", "story", "stories", "plot", "fire", "water", "air", "earth", "wind", "zodiac",
             "chinese", "feng shui", "html", "web", "page", "array", "list", "set", "matrix", "film", "movie",
             "novel", "dance", "music", "song", "body", "human body"],
     "answers": ["The periodic table holds 118 known elements, from hydrogen (number 1) to oganesson (number "
                 "118). The first 94 turn up in nature, at least in tiny traces, and the rest have only been made "
                 "in labs, often lasting a fraction of a second. The four newest, nihonium, moscovium, tennessine "
                 "and oganesson, got their names in 2016."]},
    {"id": "school.climate.tundra_people",
     "any": ["tundra"],
     "also": [["people", "humans", "anyone", "live there", "live in", "lives", "inhabit*", "inuit", "sami",
               "indigenous", "nomad*", "who lives", "towns", "cities", "villages"]],
     "not": ["toyota", "truck", "animal", "animals", "plant", "plants", "wildlife", "bird", "birds", "insect*"],
     "answers": ["Yes, though not many. The Inuit in Canada, Alaska and Greenland, the Sami in northern "
                 "Scandinavia and the Nenets in Siberia have made the Arctic tundra their home for thousands of "
                 "years, and the Nenets still herd reindeer across it. There are towns there today too, like "
                 "Utqiagvik in Alaska and Norilsk in Russia, built around fishing, mining and oil."]},
]
