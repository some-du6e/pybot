"""Hosting at home: a guest bathroom, a fast tidy before people arrive, overnight guests with no spare
room, a welcoming home, housewarmings and parties in a small place. Family stays (in-laws, grandparents)
are family.visit.* in pybot/knowledge/family/relationships.py; dinner menus are cooking's."""

_GUESTS = ["guest", "guests", "company", "visitor", "visitors", "visiting", "coming over", "people over",
           "friends over", "arrive", "arriving", "party", "in laws", "houseguest*", "house guest*", "host", "hosting"]

ENTRIES = [
    {"id": "home.host.guest_bathroom",
     "any": ["guest bathroom*", "guest bath", "powder room*", "guest toilet*", "half bath", "guest loo",
             "bathroom for guests", "bathroom for my guests", "bathroom for our guests"],
     "not": ["clean*", "paint*", "remodel*", "renovat*", "tile*", "decorat*"],
     "answers": ["Set out fresh hand towels and a full towel set for overnight guests, hand soap, a spare roll of "
                 "toilet paper where they can see it and a plunger tucked nearby. Little extras help: a small basket "
                 "of travel toiletries (toothbrush, toothpaste, razor, pads), tissues, a candle or spray, and a trash "
                 "can with a lid. Clear your own things out of the drawers and shower."]},
    {"id": "home.host.quick_tidy",
     "any": ["quick tidy", "quickly tidy", "quick clean*", "clean up fast", "clean quickly", "clean fast",
             "tidy up fast", "tidy fast", "last minute clean*", "speed clean*", "clean in 15 minutes",
             "clean in 30 minutes", "clean in an hour", "clean up quickly", "tidy up quickly", "clean the house fast",
             "clean the house quickly", "clean my house fast", "clean my house quickly", "tidy the house fast",
             "tidy the house quickly", "look clean", "presentable", "look tidy"],
     "also": [_GUESTS + ["hurry", "before", "house", "home", "apartment", "flat", "place", "minutes", "an hour"]],
     "not": ["car", "office", "desk", "kitchen sink", "oven", "microwave", "fridge", "inbox"],
     "answers": ["Focus on what guests will see: sweep the clutter from the entry, living room and kitchen into a laundry "
                 "basket and stash it in a bedroom. Wipe the bathroom sink, mirror and toilet, put out a fresh hand "
                 "towel and take out the trash. Load the dishwasher, wipe the counters, vacuum the main walkway and "
                 "open a window or light a candle."]},
    {"id": "home.host.no_spare_room",
     "any": ["no spare room", "no guest room", "without a guest room", "without a spare room", "do not have a guest room",
             "do not have a spare room", "do not have a spare bedroom", "no spare bedroom", "no extra room",
             "no extra bedroom", "nowhere for guests to sleep", "nowhere for them to sleep", "where will guests sleep",
             "where should guests sleep", "where will they sleep", "where can they sleep", "air mattress",
             "sofa bed", "pull out couch", "pullout couch", "futon", "on the couch", "spare bed"],
     "also": [["guest", "guests", "overnight", "stay", "staying", "visitors", "visiting", "visit", "sleep over",
               "sleepover", "put them up", "host", "hosting", "friend", "friends", "come over", "coming"]],
     "not": ["camping", "buy", "best air mattress", "which", "back pain", "comfortable to sleep", "sleep on the couch",
             "sleeping on the couch", "partner", "husband", "wife", "boyfriend", "girlfriend", "fight", "argument",
             "dog", "cat", "kids", "party"],
     "answers": ["A good air mattress or sofa bed in the living room works fine with a few touches: fresh sheets, an "
                 "extra blanket and pillow, a towel set and a lamp or night-light nearby. Clear a chair or corner for "
                 "their bag, use a curtain or folding screen for a little privacy, and leave a charger and the Wi-Fi "
                 "password out. Agree on a morning routine so everyone knows when the bathroom is free."]},
    {"id": "home.host.welcoming",
     "any": ["welcoming", "welcome", "feel at home", "make guests", "make my guests", "make our guests",
             "make them comfortable", "good host", "great host", "better host", "hostess", "host well",
             "hospitable"],
     "also": [["guest", "guests", "visitor", "visitors", "company", "friends", "people over", "houseguest*",
               "house guest*", "hosting"],
              ["home", "house", "apartment", "flat", "place", "room", "living room", "entry", "entryway", "condo"]],
     "not": ["in laws", "mother in law", "father in law", "parents", "mom", "mum", "dad", "grandparent*", "grandma",
             "grandpa", "family", "relatives", "baby", "newborn", "puppy", "dog", "cat", "kitten", "pet", "neighbor*",
             "neighbour*", "new hire", "coworker*", "colleague*", "team", "office", "work", "class", "school",
             "wedding", "speech", "card", "message", "sign", "mat"],
     "answers": ["Start at the door: a clear entry with a spot for coats and shoes, good light and a fresh smell set "
                 "the tone. Offer a drink straight away, make sure everyone has a comfortable seat and put some soft "
                 "music on. For overnight guests, add fresh sheets, a towel set, a charger, the Wi-Fi password and a "
                 "glass of water by the bed, and tell them to help themselves in the kitchen."]},
    {"id": "home.host.housewarming",
     "any": ["housewarming", "house warming", "housewarming party", "home warming", "flat warming", "flatwarming"],
     "also": [["host*", "throw*", "plan*", "tips", "having", "have a", "party", "organize", "organise", "ideas", "food",
               "invite*", "what should i serve", "how do i"]],
     "not": ["gift*", "present*", "bring", "wear", "outfit", "dress", "card", "message", "wine", "what to get",
             "invited to", "going to"],
     "answers": ["Keep it casual: an open-house window of 3 or 4 hours lets people drop in when it suits them, and "
                 "finger food, a big-batch drink and a few snacks are all you need. Unpack and tidy the main rooms, "
                 "then give short tours so guests can see the place, and put on a playlist. Let people know gifts "
                 "are optional, and keep a spot clear for coats."]},
    {"id": "home.host.housewarming_gift",
     "any": ["housewarming gift*", "house warming gift*", "housewarming present*", "gift for a housewarming",
             "bring to a housewarming", "bring to a house warming", "gift for a new home", "new home gift*",
             "gift for someone who just moved", "gift for new homeowner*", "gift for first time homeowner*",
             "gift for a new homeowner*", "gift for a first time homeowner*", "present for a new homeowner*",
             "gift for their new house", "gift for their new home", "gift for their new apartment",
             "present for their new house", "housewarming party gift*", "invited to a housewarming"],
     "answers": ["Good housewarming gifts are a hard-to-kill plant like a pothos or snake plant, a nice candle, a bottle "
                 "of wine with a good opener, a wooden cutting board, quality dish towels, a fun doormat or a basket "
                 "of local treats. A gift card for a hardware store or a nearby restaurant is always welcome after "
                 "a move."]},
    {"id": "home.host.small_space_party",
     "any": ["party", "parties", "get together", "gathering", "guests over", "people over", "friends over",
             "host", "hosting", "entertain", "entertaining"],
     "also": [["small apartment", "small space", "small house", "tiny apartment", "small flat", "studio", "small living room",
               "limited space", "not much space", "small place", "tiny place", "tiny house", "studio apartment",
               "one bedroom", "small home", "little space"]],
     "not": ["dinner party menu", "recipe*", "cook*", "kids party", "birthday", "outfit", "wear", "dress"],
     "answers": ["Clear the floor: move extra chairs, side tables and anything breakable into the bedroom and push "
                 "furniture toward the walls so people can move around. Set food and drinks in separate spots, like "
                 "the kitchen counter and a side table, so guests spread out, and use the bed for coats. Floor "
                 "cushions and stools add seating, and lamps and string lights make it feel cozy."]},
    {"id": "home.host.dinner_party_home",
     "any": ["dinner party", "dinner parties", "dinner guests", "guests for dinner", "people over for dinner",
             "friends over for dinner", "host dinner", "hosting dinner", "host a dinner", "hosting a dinner"],
     "also": [["home ready", "house ready", "apartment ready", "place ready", "get my home", "get my house",
               "get the house", "prepare my home", "prepare my house", "prepare the house", "set up", "set the table",
               "table setting", "lay the table", "seating", "decorat*", "ambiance", "ambience", "atmosphere",
               "centerpiece*", "centrepiece*", "lighting", "candles", "prep my house", "prep my home"]],
     "not": ["menu", "recipe*", "dish", "dishes to", "what to cook", "what should i cook", "what should i make",
             "food", "wine pairing", "dessert"],
     "answers": ["Clean the rooms guests will use, the entry, living room, bathroom and dining area, the day before, and "
                 "set the table the night before: plates, cutlery from the outside in, glasses on the right, napkins "
                 "and a low centerpiece so people can see each other. Clear a spot for coats, chill the drinks, swap "
                 "overhead lights for lamps and candles and make a playlist. Cook ahead so you're out of the "
                 "kitchen when guests arrive."]},
]
