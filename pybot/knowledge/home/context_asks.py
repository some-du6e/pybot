"""Home asks that follow a personal sentence (task #928): "My toddler keeps poking at the outlets.
What are the best outlet covers?", "My elderly mom lives alone. What's a good security camera for
her house?", "We just bought a house from the 1960s. When should old wiring be replaced?", "My cat
licks everything. Is vinegar safe to clean with?". Before this file they went to the context's row
(discount stores for "outlets", grandparents living alone, first-home news, pets.general) or fell
back, because no home row matched the ask itself. Triggers sit in the ask clause."""

_PETS = ["cat", "cats", "kitten", "kittens", "dog", "dogs", "puppy", "puppies", "pet", "pets"]

_KIDS = ["baby", "babies", "toddler", "toddlers", "kid", "kids", "child", "children", "childproof*",
         "babyproof*", "baby proof*", "child proof*", "crawling", "crawler", "poking", "little one*", "fingers"]


def _pet_cleaners(turn, ctx):
    if turn.has_any(("vinegar",)):
        return ("Yes, white vinegar diluted about half and half with water is one of the safest cleaners to use "
                "around cats and dogs, and the smell fades once it dries. The ones to avoid are essential oils, "
                "pine oil cleaners and anything with phenol, and never mix bleach with vinegar or ammonia. "
                "Whatever you use, keep pets off floors and counters until they're dry.")
    return ("Diluted white vinegar, baking soda, plain dish soap and unscented cleaners labeled pet-safe are the "
            "gentlest choices around cats and dogs. Avoid essential oils, pine oil cleaners and anything with "
            "phenol, rinse bleach well if you use it, and keep pets off floors and counters until they're dry.")


ENTRIES = [
    {"id": "home.safety.outlet_covers",
     "any": ["outlet cover*", "outlet plug*", "outlet cap*", "plug cover*", "socket cover*", "outlet protector*",
             "sliding outlet*", "self closing outlet*", "tamper resistant outlet*", "tamper resistant receptacle*",
             "outlets", "outlet", "electrical outlet*", "power outlet*", "wall outlet*", "socket", "sockets"],
     "also": [_KIDS],
     "not": ["mall", "malls", "store", "stores", "shop", "shopping", "clothes", "warm", "hot", "spark*", "buzz*",
             "burn*", "smell*", "gfci", "tripping", "trips", "dead", "not working", "stopped working", "usb",
             "charger", "travel", "adapter*", "media", "news"],
     "answers": ["Sliding covers that replace the whole faceplate are the safest: they snap shut by themselves when "
                 "you unplug something, so there's no loose cap for a toddler to pull out and put in their mouth. "
                 "Plug-in plastic caps are cheap but easy to lose and a choking risk once a child can pry them "
                 "out, and if you're replacing outlets anyway, tamper-resistant ones (marked TR) have built-in "
                 "shutters."],
     "ask": "",
     "weight": 0.1},
    {"id": "home.security.camera_picks",
     "any": ["security camera*", "security cam", "security cams", "home camera*", "indoor camera*",
             "outdoor camera*", "doorbell camera*", "video doorbell*", "camera system*", "camera setup",
             "camera set up", "ring doorbell", "nest cam*", "wyze", "arlo", "eufy", "home security system*",
             "security system*", "alarm system*"],
     "also": [["good", "best", "which", "what", "recommend*", "setup", "set up", "pick", "choose", "buy", "get",
               "worth", "simple", "easy", "cheap", "affordable"]],
     "not": ["placement", "where to put", "where should i put", "where do i put", "hack*", "privacy", "legal",
             "neighbor*", "neighbour*", "dash cam*", "baby monitor*", "webcam*", "laptop", "car", "monthly fee*",
             "how do they work", "how does it work", "wifi down", "offline", "battery life"],
     "answers": ["A video doorbell plus one or two Wi-Fi cameras on the front door and main entrance covers most "
                 "homes. Ring, Google Nest, Arlo, Eufy and Wyze all work from a phone app so family can check in "
                 "remotely, and Eufy and Wyze can store clips locally without a monthly fee. For an older parent, "
                 "pick one with two-way talk and simple alerts, and add a smart lock so family or carers can get "
                 "in."],
     "ask": "",
     "weight": 0.1},
    {"id": "home.electrical.old_wiring",
     "any": ["old wiring", "wiring", "rewire", "rewiring", "knob and tube", "aluminum wiring", "aluminium wiring",
             "cloth wiring", "fuse box", "electrical panel", "breaker panel", "old electrical"],
     "also": [["replace*", "replacing", "update*", "upgrade*", "redo", "when", "how old", "how long", "last",
               "lifespan", "old", "older", "original", "dangerous", "safe", "1940s", "1950s", "1960s", "1970s",
               "old house", "older house", "old home", "older home", "worth"]],
     "not": ["car", "guitar", "speaker*", "network", "ethernet", "router", "tv", "headphone*", "christmas light*",
             "string light*", "trailer", "boat", "lamp", "doorbell", "thermostat", "light switch", "ceiling fan",
             "cost to", "how much"],
     "answers": ["Have an electrician inspect it if the house is over 40 years old, and plan to rewire if you find "
                 "knob-and-tube or cloth-covered wiring, aluminum branch wiring or a fuse box. At any age, warning "
                 "signs are flickering lights, warm or buzzing outlets, breakers that trip often, a burning smell "
                 "and two-prong outlets throughout. Modern copper wiring can last 50 years or more, so age alone "
                 "isn't the deadline."],
     "ask": "",
     "weight": 0.1},
    {"id": "home.clean.pet_safe_cleaners",
     "any": ["vinegar", "cleaning product*", "cleaning spray*", "cleaner", "cleaners", "disinfectant*",
             "floor cleaner*", "all purpose cleaner*", "clean with", "cleaning with", "mopping", "mop the floor*",
             "cleaning supplies"],
     "also": [_PETS,
              ["safe", "safer", "safest", "toxic", "poison*", "harmful", "harm", "dangerous", "okay", "ok", "bad for",
               "pet friendly", "pet safe"]],
     "not": ["ear", "ears", "flea*", "drink*", "eat*", "ate", "food", "fur", "coat", "shampoo", "pee", "urine",
             "poop", "vomit", "puke", "deterrent", "repel*", "keep off", "litter box", "teeth", "paw*", "bowl*",
             "toy*", "cage", "tank", "aquarium", "spray him", "spray her", "bath"],
     "answers": [_pet_cleaners],
     "ask": "",
     "weight": 0.1},
    {"id": "home.decor.gray_walls",
     "any": ["gray walls", "grey walls", "gray wall", "grey wall", "gray room", "grey room", "gray couch",
             "grey couch", "gray sofa", "grey sofa", "gray paint", "grey paint", "gray living room",
             "grey living room", "gray bedroom", "grey bedroom", "gray kitchen", "grey kitchen", "gray floors",
             "grey floors", "gray carpet", "grey carpet", "greige"],
     "also": [["color*", "colour*", "accent*", "go with", "goes with", "match*", "pair*", "warm* up", "decor",
               "curtain*", "rug", "rugs", "pillows", "cushions", "brighten*", "cozier", "warmer"]],
     "not": ["pants", "suit", "dress", "shirt", "jeans", "hair", "shoes", "sweater", "tie", "jacket", "skirt",
             "outfit", "eyes", "car", "cat", "dog", "nails", "mold", "mould", "stain*", "clean*"],
     "answers": ["With warm grays (greige, with beige undertones), try cream, navy, sage green, mustard or blush; "
                 "with cool blue-grays, crisp white, charcoal, soft blue, emerald or yellow. Add warmth with wood, "
                 "brass and warm white bulbs, and repeat your accent color two or three times around the room so "
                 "it looks planned."],
     "ask": "",
     "weight": 0.1},
    {"id": "home.clean.marker_on_wood",
     "any": ["marker", "markers", "sharpie", "sharpies", "permanent marker", "pen marks", "pen mark", "ink"],
     "also": [["table", "tables", "wood", "wooden", "furniture", "desk", "dresser", "coffee table", "dining table",
               "hardwood", "wood floor*", "cabinet*", "chair", "chairs"],
              ["off", "remove*", "get rid", "clean*", "out", "erase", "lift"]],
     "not": ["wall", "walls", "couch", "sofa", "carpet", "rug", "clothes", "shirt", "skin", "hand", "hands",
             "whiteboard", "leather", "fabric", "printer", "tattoo*", "pool table", "sign", "label*"],
     "answers": ["On finished wood, rub the mark with a little rubbing alcohol on a cotton pad, or scribble over it "
                 "with a dry-erase marker and wipe both off right away, which lifts most permanent marker. For "
                 "what's left, gently rub a dab of non-gel toothpaste or baking soda paste along the grain, then "
                 "wipe with a damp cloth and dry it; test on a hidden spot first."],
     "ask": "",
     "weight": 0.1},
    {"id": "home.water.chlorine_taste",
     "any": ["chlorine", "chlorinated", "tastes like bleach", "smells like bleach", "bleach taste", "bleach smell",
             "chemical taste", "tastes like chemicals", "smells like chemicals", "chloramine"],
     "also": [["tap water", "water", "drinking water", "faucet", "tap", "sink", "kitchen tap"]],
     "not": ["pool", "pools", "swimming", "swim", "hot tub", "spa", "hair", "skin", "laundry", "clothes", "fish",
             "aquarium", "chlorine dioxide", "garden", "plants", "shower filter", "bottled"],
     "answers": ["Yes, it's safe: a chlorine taste just means your utility disinfects the water, and the levels "
                 "allowed are far below anything harmful. To get rid of the taste, chill a jug of it uncovered in "
                 "the fridge for a few hours, or use a carbon filter pitcher like a Brita, which takes out most of "
                 "the chlorine taste and smell."],
     "ask": "",
     "weight": 0.1},
]
