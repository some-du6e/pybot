"""Household pests (task #97): ants, carpenter and flying ants, fruit flies, fungus gnats, drain flies,
house flies, mice, rats, cockroaches, bed bugs at home and on trips, clothes moths, pantry moths and
weevils, silverfish, spiders, wasps, bees, termites, mosquitoes, autumn invaders (stink bugs,
lady beetles), damp-lovers (centipedes, earwigs), animals in the attic and when to call pest control.

Each entry needs its pest plus a control word or a household place, so science asks ("How do ants
communicate?", "How many legs does a spider have?") and other senses (a computer mouse, a spider plant,
the cricket match) stay with their own modules. Garden pests are hobbies.garden.pests; fleas in the house
are pets.care.fleas_home; the generic "bugs in my house" ask keeps the home.pests topic tip and
home.choose.keep_bugs_out.
"""

# What a pest-control ask says: the goal or the trouble.
CONTROL = ["get rid", "rid of", "kill", "kills", "killing", "keep", "keeps", "stop", "prevent", "preventing",
           "deal with", "dealing with", "handle", "infest*", "problem", "problems", "issue", "trap", "traps",
           "bait", "baits", "spray", "control", "everywhere", "all over", "seeing", "keep seeing", "found",
           "finding", "noticed", "invad*", "coming in", "getting in", "what can i do", "what should i do",
           "what do i do", "naturally", "exterminat*", "keep away", "stay away", "go away"]
# Where people find them.
INDOORS = ["kitchen", "house", "home", "apartment", "flat", "condo", "bathroom", "basement", "attic", "garage",
           "walls", "wall", "pantry", "bedroom", "room", "cabinet*", "cupboard*", "counter*", "sink", "floor",
           "inside", "indoors", "closet", "bed", "mattress", "couch", "sofa", "carpet*", "dorm"]
PEST_ASK = CONTROL + INDOORS
# The pest-science and other-sense asks every entry stays off.
NOT_SCIENCE = ["how many legs", "life cycle", "lifecycle", "anatomy", "species",
               "school project", "for school", "homework", "science", "biology", "facts about", "fun fact*",
               "documentary", "cartoon", "movie", "film", "game", "games", "song", "pet store"]

ENTRIES = [
    {"id": "home.pests.ants",
     "any": ["ant", "ants", "sugar ants", "tiny ants", "little ants", "ant trail*", "trail of ants"],
     "also": [PEST_ASK],
     "not": NOT_SCIENCE + ["carpenter ant*", "flying ant*", "winged ant*", "ant farm*", "ant man", "ant-man",
                           "fire ant*", "anthill*", "ant hill*", "garden", "lawn", "plants", "aphid*"],
     "answers": ["Wipe their trail with a mix of vinegar and water to erase the scent they follow, keep counters "
                 "crumb-free and food sealed, then put ant bait stations along the trail instead of spraying. "
                 "The workers carry the slow-acting bait home to the nest, so after a few busy days they "
                 "usually disappear within a week or two. Seal the crack they come through once they stop."],
     "ask": "Where are they coming in?"},
    {"id": "home.pests.carpenter_ants",
     "any": ["carpenter ant*", "big black ants", "large black ants", "giant black ants", "black carpenter ant*"],
     "not": NOT_SCIENCE,
     "answers": ["Large black ants indoors, especially with little piles of sawdust near baseboards, window frames "
                 "or a deck, are usually carpenter ants nesting in damp or rotting wood. Fix the leak or moisture "
                 "first, replace soft wood, and set slow-acting ant bait along their trails; because the nest is "
                 "often inside a wall, a pest control company is the surest fix."],
     "ask": ""},
    {"id": "home.pests.flying_ants",
     "any": ["flying ant*", "winged ant*", "ants with wings", "flying termite*", "swarmers"],
     "not": NOT_SCIENCE,
     "answers": ["Flying ants are winged ants leaving a nest to mate, usually on a warm, humid summer day, and "
                 "outside they're harmless and gone in a day or two. Indoors, vacuum them up and look for where "
                 "they came from, since swarmers inside can mean a nest in the walls. Check they aren't termites: "
                 "ants have a pinched waist and bent antennae, termites a straight body and straight antennae."],
     "ask": ""},
    {"id": "home.pests.fruit_flies",
     "any": ["fruit fly", "fruit flies", "fruitflies", "fruit flys", "vinegar flies", "gnats", "tiny flies",
             "little flies", "small flies", "baby flies"],
     "also": [PEST_ASK + ["fruit", "bananas", "trash", "garbage", "bin", "compost"]],
     "not": NOT_SCIENCE + ["plant", "plants", "soil", "potting", "houseplant*", "drain", "drains", "shower",
                           "genetic*", "dna", "lab", "experiment*", "mosquito*"],
     "answers": ["Set a trap: a small bowl of apple cider vinegar with a drop of dish soap, covered with plastic "
                 "wrap poked with a few holes. Then remove what they breed in: move ripe fruit to the fridge, take "
                 "out the trash and rinse the recycling, and pour boiling water down the sink drain. With nothing "
                 "left to lay eggs in, they're usually gone within a week."],
     "ask": ""},
    {"id": "home.pests.fungus_gnats",
     "any": ["fungus gnat*", "gnats", "tiny flies", "little flies", "small flies", "fruit flies", "flies",
             "flying bugs", "little flying bugs", "tiny flying bugs", "black flies", "little black flies"],
     "also": [["plant", "plants", "soil", "potting soil", "potting mix", "pot", "pots", "houseplant*",
               "house plant*", "planter*", "seedling*", "succulent*"]],
     "not": NOT_SCIENCE + ["garden", "vegetable*", "tomato*", "aphid*", "outdoor*", "lawn", "power plant*", "leaf",
                           "leaves", "mealybug*", "spider mite*", "whitefl*", "white flies", "venus fly*",
                           "flytrap*", "fly trap plant*"],
     "answers": ["Those are fungus gnats, which breed in damp potting soil. Let the top 5 cm (2 inches) of soil "
                 "dry out between waterings, or water from the bottom, and stick yellow sticky traps in the pots "
                 "for the adults. To kill the larvae, water with one part 3% hydrogen peroxide to four parts "
                 "water, or soak mosquito bits (BTI) in your watering can."],
     "ask": ""},
    {"id": "home.pests.drain_flies",
     "any": ["drain fly", "drain flies", "moth fly", "moth flies", "sewer flies", "flies", "tiny flies",
             "little flies", "small flies", "gnats", "bugs", "little bugs", "tiny bugs"],
     "also": [["drain", "drains", "sink", "sinks", "shower", "showers", "bathtub", "tub", "pipe*", "plughole"]],
     "not": NOT_SCIENCE + ["plant*", "soil", "fruit", "bed bug*", "cockroach*", "roach*", "silverfish", "ants"],
     "answers": ["Small, fuzzy, moth-like flies around a drain breed in the gunk inside the pipe. Pour a pot of "
                 "boiling water down it, then scrub inside with a stiff pipe brush, or use half a cup of baking "
                 "soda and a cup of vinegar, wait 15 minutes and flush with hot water. Repeat daily for a week, "
                 "and tape over the drain overnight to see whether any still come up."],
     "ask": ""},
    {"id": "home.pests.house_flies",
     "any": ["house fly", "house flies", "houseflies", "housefly", "flies", "blow flies", "bluebottle*"],
     "also": [PEST_ASK + ["patio", "porch", "deck", "outside", "yard", "backyard"]],
     "not": NOT_SCIENCE + ["fruit", "drain*", "gnat*", "plant*", "soil", "fishing", "fly fishing", "time flies",
                           "flies by", "airline*", "flight*", "plane*", "flies to", "travel*", "trip", "horse*",
                           "cattle", "cow", "cows", "chicken*", "dog", "dogs", "lure*", "tiny flies",
                           "little flies", "small flies", "how do flies", "why do flies", "walk on"],
     "answers": ["Keep them out with intact window screens and door sweeps, and take away what draws them: empty "
                 "the trash often, bag food scraps, rinse the recycling and clean up pet waste outside. Indoors, "
                 "flypaper or a jar of sugar water with a paper funnel catches the rest, and on a patio a fan "
                 "keeps them off the table. A sudden swarm can mean something has died or rotted nearby."],
     "ask": ""},
    {"id": "home.pests.mice",
     "any": ["mice", "mouse", "a mouse", "rodent", "rodents", "mouse droppings", "mice droppings"],
     "also": [PEST_ASK + ["droppings", "chew*", "gnaw*", "scratching", "squeak*", "ceiling"]],
     "not": NOT_SCIENCE + ["computer", "laptop", "pc", "mac", "cursor", "click*", "right click", "wireless",
                           "bluetooth", "gaming", "keyboard*", "mouse pad*", "mousepad*", "scroll*", "pet mouse",
                           "pet mice", "pet rat*", "hamster*", "gerbil*", "guinea pig*", "mickey", "minnie",
                           "cat and mouse", "not working", "stopped working", "battery", "batteries", "usb",
                           "dpi", "lag*", "monitor", "screen", "mouse pointer"],
     "answers": ["Look for droppings and gnaw marks to see where they run, then set snap traps baited with peanut "
                 "butter along the walls, trigger end against the wall, and check them daily. Seal every gap "
                 "bigger than a pencil (about 6 mm) with steel wool and caulk, and keep food in glass or metal "
                 "containers. If you're still catching mice after two weeks, call pest control."],
     "ask": ""},
    {"id": "home.pests.rats",
     "any": ["rat", "rats", "rat droppings"],
     "also": [PEST_ASK + ["droppings", "chew*", "gnaw*", "scratching", "yard", "backyard", "garden", "compost",
                          "shed", "trash", "garbage", "bins"]],
     "not": NOT_SCIENCE + ["pet rat*", "my rat", "our rat", "fancy rat*", "rat terrier*", "rat race", "lab rat*",
                           "cage", "cages", "desert rat*", "pack rat"],
     "answers": ["Take away food first: use bins with tight lids, stop feeding birds for a while, pick up fallen "
                 "fruit and pet food, and keep compost in a closed bin. Set large snap traps or covered bait "
                 "stations along walls and fences where you see droppings, and seal gaps wider than about 12 mm "
                 "(half an inch) with steel mesh. Rats in walls or an attic are worth a pest control visit."],
     "ask": ""},
    {"id": "home.pests.cockroaches",
     "any": ["cockroach", "cockroaches", "roach", "roaches", "palmetto bug*", "water bug*"],
     "also": [PEST_ASK],
     "not": NOT_SCIENCE + ["survive", "nuclear", "radiation", "apocalypse", "how long can"],
     "answers": ["Use gel bait and bait stations rather than sprays, placed where roaches hide: under the sink, "
                 "behind the fridge and stove and in cabinet corners, plus a thin dusting of boric acid in cracks. "
                 "Fix leaks, don't leave dishes or pet food out overnight, and take the trash out daily. In an "
                 "apartment, tell your landlord, since roaches move between units and the building needs treating."],
     "ask": ""},
    {"id": "home.pests.bed_bugs",
     "any": ["bed bug", "bed bugs", "bedbug", "bedbugs"],
     "not": ["hotel*", "motel*", "travel*", "trip", "vacation", "holiday", "airbnb", "hostel*", "luggage",
             "suitcase*", "cruise"],
     "answers": ["Check the mattress seams, box spring and headboard for tiny reddish-brown bugs, rusty spots and "
                 "pale shed skins; itchy bites in a line or cluster are another clue. If you find them, call a "
                 "professional, since heat treatment or repeated treatments are what work. Meanwhile, wash and "
                 "dry your bedding on the hottest setting and zip the mattress into a bed bug encasement."],
     "ask": ""},
    {"id": "home.pests.bed_bugs_travel",
     "any": ["bed bug", "bed bugs", "bedbug", "bedbugs"],
     "also": [["hotel*", "motel*", "travel*", "trip", "vacation", "holiday", "airbnb", "hostel*", "luggage",
               "suitcase*", "cruise", "staying"]],
     "answers": ["In a new room, put your bag on the luggage rack or in the bathroom, then pull back the sheets "
                 "at the mattress corners and check the seams and headboard with your phone's flashlight for tiny "
                 "brown bugs or rusty spots. Back home, unpack outside the bedroom, put your clothes through a hot "
                 "dryer for 30 minutes, and vacuum the suitcase."],
     "ask": ""},
    {"id": "home.pests.clothes_moths",
     "any": ["moth", "moths", "moth holes", "moth larvae", "clothes moth*", "clothing moth*"],
     "also": [["clothes", "clothing", "closet*", "wardrobe*", "sweater*", "wool", "woolen*", "cashmere",
               "jumper*", "drawer*", "holes", "coat*", "suit*", "knit*", "fabric*", "scarf", "scarves"]],
     "not": NOT_SCIENCE + ["butterfl*", "caterpillar*", "light", "lights", "flame", "pantry", "flour", "rice",
                           "kitchen", "cereal", "food", "lamp*", "porch"],
     "answers": ["Small holes in wool, cashmere or silk, with silky tubes or tiny larvae in the folds, mean "
                 "clothes moths. Wash or dry-clean everything in that closet or drawer, or freeze items for a few "
                 "days, then vacuum the corners, shelves and floor. Store knits clean in sealed bags or bins with "
                 "cedar or lavender, and hang a pheromone trap to see when they're gone."],
     "ask": ""},
    {"id": "home.pests.pantry_moths",
     "any": ["pantry moth*", "pantry bug*", "pantry pest*", "meal moth*", "weevil", "weevils", "flour bug*",
             "flour beetle*", "moth", "moths", "bugs", "worms", "larvae", "webbing", "beetles"],
     "also": [["pantry", "flour", "rice", "cereal", "grain", "grains", "oats", "pasta", "cupboard*", "dry goods",
               "bird seed", "pet food", "dog food", "cat food", "kitchen cabinet*", "spices"]],
     "not": NOT_SCIENCE + ["clothes", "closet", "sweater*", "wool", "fruit flies", "ants", "cockroach*",
                           "roach*", "mice", "garden"],
     "answers": ["Throw out any flour, rice, cereal, nuts or dried fruit with webbing, clumps or tiny larvae, and "
                 "check every open package. Vacuum the shelves, especially the corners and shelf-pin holes, wipe "
                 "them with soapy water, then store dry goods in airtight glass or hard plastic containers. "
                 "Freezing new flour and grains for 4 days kills any eggs, and a pheromone trap catches stragglers."],
     "ask": ""},
    {"id": "home.pests.silverfish",
     "any": ["silverfish", "silver fish", "silverfishes", "firebrat*"],
     "not": ["aquarium*", "fish tank", "tank", "pond", "fishing", "goldfish"],
     "answers": ["Silverfish need damp, so cut the humidity first: run a dehumidifier or exhaust fan in the "
                 "bathroom and basement to stay under about 50% and fix any leaks. Clear out piles of paper, "
                 "cardboard and old books, store clothes and papers in plastic bins, and dust diatomaceous earth "
                 "or boric acid along baseboards and into cracks. Sticky traps show where they're hiding."],
     "ask": ""},
    {"id": "home.pests.spiders",
     "any": ["spider", "spiders", "spider webs", "cobwebs"],
     "also": [PEST_ASK + ["window*", "corners", "porch"]],
     "not": NOT_SCIENCE + ["spider plant*", "spider man", "spiderman", "spider-man", "spider veins", "bite",
                           "bites", "bitten", "venom*", "tarantula*", "pet", "solitaire", "spider mite*",
                           "plant*", "web design", "website"],
     "answers": ["Vacuum up webs, egg sacs and spiders regularly, in corners, under furniture and in the basement "
                 "and garage. Seal cracks around windows, doors and pipes and fix torn screens, and cut down on the "
                 "bugs they hunt by switching porch lights to yellow bulbs. Sticky traps along the walls catch the "
                 "rest, and peppermint oil spray is a mild repellent. Most house spiders are harmless."],
     "ask": ""},
    {"id": "home.pests.wasps",
     "any": ["wasp", "wasps", "hornet", "hornets", "yellow jacket*", "yellowjacket*", "wasp nest*",
             "hornet nest*", "paper wasp*"],
     "also": [["nest", "nests", "hive", "hives", "get rid", "rid of", "kill", "killing", "keep away",
               "keep them away", "around my", "near my", "near the", "porch", "deck", "eaves", "roof", "attic",
               "shed", "garage", "house", "home", "yard", "backyard", "patio", "door", "window", "windows",
               "swarm*", "everywhere", "garden", "balcony", "playground", "remove", "removing"]],
     "not": NOT_SCIENCE + ["stung", "sting hurts", "a sting", "the sting", "wasp sting*", "hornet sting*",
                           "allergic reaction", "swelling", "swollen", "itch*", "difference", "good for",
                           "benefit*", "pollinat*"],
     "answers": ["A small nest, about golf-ball size in early summer, you can spray yourself with a wasp and "
                 "hornet spray at dusk or night, when they're inside and calm, standing well back, then knock it "
                 "down the next day. Call pest control for a big nest, one inside a wall or in the ground (yellow "
                 "jackets), or if anyone at home is allergic to stings. Hanging a fake nest can keep new ones away."],
     "ask": ""},
    {"id": "home.pests.bees",
     "any": ["bee swarm*", "swarm of bees", "bees", "honey bees", "honeybees", "bumblebees", "bee nest*",
             "bee hive*", "beehive*", "carpenter bee*"],
     "also": [["nest", "nests", "hive", "hives", "swarm", "swarming", "get rid", "rid of", "kill", "remove",
               "removing", "walls", "wall", "roof", "attic", "chimney", "eaves", "shed", "house", "porch", "deck",
               "tree", "yard", "backyard", "garden shed", "under my"]],
     "not": NOT_SCIENCE + ["stung", "sting*", "allergic", "beekeeping", "keep bees", "keeping bees", "make honey",
                           "making honey", "harvest*",
                           "pollinat*", "save the bees", "attract*", "spelling bee*", "plants"],
     "answers": ["Don't spray honey bees: call a local beekeeper or bee removal service, since many will collect a "
                 "swarm for free, and a hanging swarm usually moves on by itself within a day or two. Bees nesting "
                 "inside a wall or roof need a pro to take out the comb too, or it rots and draws pests. Carpenter "
                 "bees boring into wood leave if you fill the holes and paint or stain the wood."],
     "ask": ""},
    {"id": "home.pests.termites",
     "any": ["termite", "termites", "termite damage", "termite inspection*"],
     "also": [PEST_ASK + ["signs", "sign", "damage", "inspect*", "wood", "mud tubes", "swarm*", "wings", "worried",
                          "think i have", "think we have", "deck", "foundation", "treatment", "treat"]],
     "not": NOT_SCIENCE + ["mound*", "queen", "africa*", "digest*", "colony size", "eat wood", "eats wood",
                           "how do termites", "why do termites"],
     "answers": ["Signs of termites are mud tubes on foundation walls, wood that sounds hollow when tapped, piles "
                 "of shed wings near windows and doors, and bubbling paint or sagging floors. If you see any, have "
                 "a licensed pest control company inspect the house, since termites need professional treatment "
                 "such as a soil barrier or bait system. Keep mulch, firewood and soil away from the siding."],
     "ask": ""},
    {"id": "home.pests.mosquitoes",
     "any": ["mosquito", "mosquitoes", "mosquitos", "skeeters"],
     "also": [PEST_ASK + ["yard", "backyard", "patio", "porch", "deck", "garden", "outside", "outdoors",
                          "eaten alive", "bbq", "barbecue", "pool", "balcony"]],
     "not": NOT_SCIENCE + ["malaria", "dengue", "zika", "disease*", "travel*", "trip", "camping", "hiking",
                           "itch*", "swell*", "bump*", "allerg*", "scratch*", "bitten by", "repellent for kids",
                           "baby", "infant"],
     "answers": ["Empty standing water every few days, since mosquitoes breed in anything that holds water for a "
                 "week: buckets, plant saucers, clogged gutters, birdbaths and kiddie pools. Put mosquito dunks "
                 "(BTI) in rain barrels and ponds, run a fan on the patio because they're weak fliers, and wear a "
                 "repellent with DEET, picaridin or oil of lemon eucalyptus at dawn and dusk."],
     "ask": ""},
    {"id": "home.pests.autumn_invaders",
     "any": ["stink bug*", "stinkbug*", "ladybug*", "lady bug*", "ladybird*", "lady beetle*", "asian beetle*",
             "boxelder bug*", "box elder bug*", "cluster fl*"],
     "also": [PEST_ASK + ["windows", "window", "window sill*", "windowsill*", "siding", "fall", "autumn"]],
     "not": NOT_SCIENCE + ["garden", "aphid*", "plants", "buy ladybugs", "release"],
     "answers": ["Stink bugs, lady beetles and boxelder bugs come inside in autumn to spend the winter, so seal "
                 "cracks around windows, doors, vents and siding in late summer and fix torn screens. Indoors, "
                 "vacuum them up (with a stocking over the hose end so the vacuum doesn't smell) or knock them into "
                 "soapy water, rather than squashing them. They don't bite, breed indoors or damage the house."],
     "ask": ""},
    {"id": "home.pests.damp_bugs",
     "any": ["centipede", "centipedes", "house centipede*", "earwig", "earwigs", "millipede", "millipedes",
             "crickets", "camel cricket*", "cave cricket*", "spider cricket*", "pill bug*", "pillbug*",
             "roly poly", "roly polies", "sowbug*", "sow bug*", "woodlice", "woodlouse"],
     "also": [PEST_ASK],
     "not": NOT_SCIENCE + ["garden", "plants", "lawn", "pet", "pets", "feeder", "reptile*", "gecko*", "lizard*"],
     "answers": ["Centipedes, earwigs, millipedes and camel crickets come indoors for damp, so run a dehumidifier "
                 "in the basement, fix leaks and keep mulch, leaf piles and firewood away from the foundation. "
                 "Seal gaps under doors and around basement windows, and set sticky traps along the walls. House "
                 "centipedes are harmless and even eat other bugs."],
     "ask": ""},
    {"id": "home.pests.attic_animals",
     "any": ["squirrel", "squirrels", "raccoon", "raccoons", "possum*", "opossum*", "bats", "a bat", "birds",
             "a bird", "animal", "animals", "critter*", "skunk*", "groundhog*"],
     "also": [["attic", "roof", "chimney", "eaves", "soffit*", "crawl space", "crawlspace", "in the walls",
               "in my walls", "in our walls", "under my deck", "under the deck", "under my porch",
               "under the porch", "under my shed", "under the shed", "under the house", "under our deck",
               "under our porch", "under our shed", "under our house", "under my house", "dryer vent",
               "in my garage"]],
     "not": NOT_SCIENCE + ["noise*", "sound*", "scratching noise*", "bird feeder*", "birdhouse*", "pet", "pets",
                           "dog", "dogs", "cat", "cats", "insulation", "stuffed animal*", "toy*", "christmas",
                           "decoration*", "fan", "vent fan", "solar"],
     "answers": ["Call a wildlife removal service rather than trapping it yourself, especially in spring, when "
                 "babies may be inside, and ask for a one-way exclusion door so the animal leaves on its own. Once "
                 "it's out, seal the entry hole with metal flashing or hardware cloth, cap the chimney and trim "
                 "branches back about 2 m (6 feet) from the roof. Bats are protected in many places, so leave "
                 "them to a pro."],
     "ask": ""},
    {"id": "home.pests.exterminator",
     "any": ["exterminator", "exterminators", "pest control", "pest control company", "pest company",
             "pest service*", "pest professional*", "pest guy", "bug guy", "fumigat*"],
     "not": ["garden", "vegetable*", "crops", "farm*", "career", "job", "jobs", "license to", "become"],
     "answers": ["Call one for termites, bed bugs, carpenter ants, rats, a wasp nest inside a wall, or any pest "
                 "that's still there after two or three weeks of baits and traps. Get two or three quotes from "
                 "licensed companies, ask what products they use and how safe they are around kids and pets, and "
                 "whether follow-up visits are included; a one-time treatment usually costs about $150 to $300."],
     "ask": ""},
]
