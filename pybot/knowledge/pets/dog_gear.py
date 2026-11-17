"""Gear for dogs: crates, leashes and collars, treats, pet cameras, automatic feeders, coats and
boots, life jackets, cooling mats, gates, teething chews, gifts for a new puppy owner. Without
these, "I'm looking for a pet camera for my dog" got photography cameras from the examples module.
Food, toy, bed, harness, brush and shampoo picks are elsewhere: dog_food.py, dog_health.py and
the examples lists (pybot/knowledge/lists/family_pets.py)."""

from .words import DOG, NOT_DOG, PUPPY

# The ask is for a product: buying, choosing or recommending one.
# The ask is for a product: buying, choosing or recommending one. Not bare "good", "get" or "need",
# which turn "my dog gets treats for good behavior" into a shopping ask.
_SHOP = ["looking for", "shopping for", "recommend*", "suggest*", "best", "which", "what kind", "what type",
         "what sort", "buy", "buying", "purchase", "brand", "brands", "options", "any ideas", "ideas", "worth it",
         "worth getting", "worth buying", "should i get", "should i buy", "a good", "any good", "good one",
         "good ones", "favorite", "favourite", "popular", "top rated", "need a", "need some", "need new",
         "want to get", "want to buy", "choose", "choosing", "pick out"]

# "the best way to get a dog used to a crate" is not shopping.
_NOT_SHOP = ["best way", "best time", "best age", "best practice*", "used to", "get used"]

ENTRIES = [
    {"id": "pets.dogs.gear_crate",
     "any": ["crate", "crates", "kennel", "kennels", "playpen*", "play pen*", "exercise pen*", "x pen*"],
     "also": [DOG, _SHOP + ["what size", "size", "big", "how big"]],
     "not": NOT_DOG + _NOT_SHOP + ["crate train*", "cry", "cries", "crying", "whin*", "bark*", "night", "potty", "pee*",
                       "boarding", "board", "vacation", "holiday", "trip", "away", "sitter*", "kennel cough"],
     "answers": ["A folding wire crate like the MidWest iCrate is the most popular pick: it's airy, easy to clean, and "
                 "comes with a divider so it can grow with a puppy. A plastic crate such as the Petmate Vari Kennel "
                 "feels more den-like and is what airlines require. Size it so your dog can stand, turn around and "
                 "lie down, but not much bigger, which helps with house training."],
     "ask": "How big will your dog be fully grown?"},
    {"id": "pets.dogs.gear_leash_collar",
     "any": ["leash", "leashes", "lead", "collar", "collars", "retractable", "long line"],
     "also": [DOG, _SHOP + ["too tight", "too loose", "how tight", "how loose", "fit", "fits", "fitting", "size",
                            "sizing"]],
     "not": NOT_DOG + _NOT_SHOP + ["pull", "pulls", "pulling", "lunge*", "walk nicely", "loose leash", "harness", "harnesses",
                       "flea collar*", "tick collar*", "shock collar*", "e collar*", "cone", "gps", "tracker*",
                       "training collar*", "bark collar*", "or a collar", "collar or", "versus", "vs"],
     "answers": ["For everyday walks, a 6-foot flat leash in nylon, leather or biothane gives the most control, and a "
                 "15 to 30-foot long line is great for practicing recall. Skip retractable leashes, which teach "
                 "pulling and can snap or burn. Pair it with a flat buckle collar, or a martingale for slim-headed "
                 "breeds that slip out, fitted so two fingers slide underneath, with an ID tag."],
     "ask": "How big is your dog, and do they pull?"},
    {"id": "pets.dogs.gear_treats",
     "any": ["treat", "treats", "training treat*", "snack", "snacks", "chews"],
     "also": [DOG, _SHOP + ["healthy", "low calorie", "natural", "homemade", "safe"]],
     "not": NOT_DOG + _NOT_SHOP + ["chocolate", "grape*", "raisin*", "onion*", "garlic", "xylitol", "trick or treat",
                       "treat him", "treat her", "treat my dog", "treatment*", "treat fleas", "treat worms",
                       "rawhide*", "bully stick*", "antler*", "bone", "bones"],
     "answers": ["Good healthy treats are small pieces of carrot, green beans, apple without seeds, blueberries or "
                 "plain cooked chicken, plus soft, pea-sized training treats like Zuke's Mini Naturals or "
                 "freeze-dried liver. Pick treats with a short ingredient list and no xylitol, and keep treats under "
                 "10% of your dog's daily calories, cutting meals a little on heavy training days."],
     "ask": "Are they mostly for training, or as a snack?"},
    {"id": "pets.dogs.gear_camera",
     "any": ["pet camera*", "dog camera*", "camera", "cameras", "cam", "webcam*", "watch my dog", "check on my dog",
             "check on him", "check on her", "see my dog"],
     "also": [DOG, _SHOP + ["at work", "while i am", "when i am", "away", "remotely", "from my phone", "app"]],
     "not": NOT_DOG + _NOT_SHOP + ["photo*", "pictures", "picture of", "selfie*", "instagram", "lens", "film"],
     "weight": 0.1,  # beats the devices module's camera picks, which are for photography
     "answers": ["Popular pet cameras are the Furbo and the Petcube Bites, which stream to your phone, let you talk to "
                 "your dog, toss treats and send bark alerts. If you just want to watch, a cheap indoor camera like a "
                 "Wyze Cam works well too. Look for a wide view, night vision and two-way audio, and put it where your "
                 "dog spends most of the day."],
     "ask": "Do you want to toss treats, or just watch?"},
    {"id": "pets.dogs.gear_feeder",
     "any": ["automatic feeder*", "auto feeder*", "timed feeder*", "smart feeder*", "food dispenser*", "feeder",
             "feeders", "water fountain*", "water dispenser*"],
     "also": [DOG],
     "not": NOT_DOG + _NOT_SHOP + ["slow feeder*", "puzzle feeder*", "bird feeder*"],
     "answers": ["Automatic feeders from PETLIBRO, WOpet and the PetSafe Smart Feed drop measured meals on a schedule, "
                 "and many add an app, a camera or a battery backup so a power cut doesn't skip dinner. Choose one "
                 "sized for your dog's portions, with a lid they can't pry open and a bowl that comes out for "
                 "washing. They're great for consistent mealtimes, but someone still needs to check in daily."],
     "ask": ""},
    {"id": "pets.dogs.gear_clothes",
     "any": ["raincoat*", "rain coat*", "rain jacket*", "coat", "coats", "jacket", "jackets", "sweater*", "jumper*",
             "boots", "booties", "shoes", "clothes", "outfit*", "pajamas"],
     "also": [DOG, _SHOP + ["does my dog need", "do dogs need", "should my dog wear", "should i put", "wear",
                            "wearing", "need one", "cold", "winter", "rain", "rainy", "snow", "chilly"]],
     "not": NOT_DOG + _NOT_SHOP + ["shed*", "brush*", "groom*", "coat type", "coat is", "his coat", "her coat", "their coat",
                       "its coat", "dog's coat", "puppy's coat", "the coat", "your coat", "shiny coat", "healthy coat",
                       "dull coat", "coat care", "double coat*", "chew*", "my shoes", "my boots", "costume*",
                       "halloween", "life jacket*", "life vest*", "float coat*"],
     "answers": ["Small, short-haired, thin and senior dogs, like greyhounds, chihuahuas and boxers, really benefit "
                 "from a coat in cold or wet weather, while huskies and other thick-coated breeds rarely need one. "
                 "Ruffwear and Hurtta make sturdy raincoats and jackets, and boots like Ruffwear Grip Trex protect "
                 "paws from salt and ice. Measure the back from collar to tail base and the chest at its widest."],
     "ask": "What breed is your dog?"},
    {"id": "pets.dogs.gear_life_jacket",
     "any": ["life jacket*", "life vest*", "lifejacket*", "float coat*", "flotation"],
     "also": [DOG],
     "not": NOT_DOG + _NOT_SHOP,
     "answers": ["Pick a dog life jacket with a strong grab handle on the back, a leash ring, bright colors and "
                 "reflective trim, and a float panel under the chin to keep the head up. The Ruffwear Float Coat and "
                 "Outward Hound Granby are popular choices. Measure the chest at its widest, check that it doesn't "
                 "rub under the legs, and let your dog try it in shallow water first."],
     "ask": ""},
    {"id": "pets.dogs.summer_heat",
     "any": ["cooling mat*", "cooling vest*", "cooling bandana*", "cooling bed*", "keep cool", "stay cool",
             "keep him cool", "keep her cool", "keep my dog cool", "cool down", "cool off", "hot weather",
             "heat wave", "heatwave", "heatstroke", "heat stroke", "overheat*", "too hot", "so hot", "hot pavement",
             "hot days", "summer heat", "hot summer"],
     "also": [DOG],
     "not": NOT_DOG + _NOT_SHOP + ["in heat", "goes into heat", "heat cycle*", "hot car", "parked car", "in the car"],
     "answers": ["In hot weather, walk early or late and test the pavement with your hand: if it's too hot to hold for "
                 "7 seconds, it's too hot for paws. Keep water and shade handy, and a pressure-activated gel cooling "
                 "mat or a raised mesh bed helps at home. Heavy panting, drooling, stumbling or bright red gums can "
                 "mean heatstroke, so cool your dog with lukewarm water and call a vet."],
     "ask": "What breed is your dog?"},
    {"id": "pets.dogs.gear_gate",
     "any": ["gate", "gates", "baby gate*", "dog gate*", "pet gate*", "keep him out", "keep her out",
             "keep my puppy out", "keep my dog out", "keep the dog out", "keep the puppy out"],
     "also": [DOG],
     "not": NOT_DOG + _NOT_SHOP + ["garden gate", "front gate", "airport", "boarding gate"],
     "answers": ["A pressure-mounted gate works for most doorways, while the top of the stairs needs a "
                 "hardware-mounted one that screws into the wall. Extra-tall gates suit big or jumpy dogs, and a "
                 "walk-through door like the Regalo Easy Step or Carlson Extra Wide saves stepping over it. Check the "
                 "bar gaps are too narrow for a small puppy to squeeze through."],
     "ask": "Is it for a doorway or the stairs?"},
    {"id": "pets.dogs.teething_chews",
     "any": ["chew", "chews", "chew toy*", "toy", "toys", "something to chew", "soothe", "help with teething",
             "for teething"],
     "also": [PUPPY, ["teething", "teethe", "teeth", "gums"]],
     "not": NOT_DOG + _NOT_SHOP + ["how many teeth", "baby teeth", "falling out"],
     "answers": ["For a teething puppy, try a puppy KONG, which uses softer rubber, stuffed with wet food and frozen, "
                 "Nylabone puppy chews, a knotted wet washcloth frozen overnight, or a chilled carrot. The cold soothes "
                 "sore gums. Skip hard bones, antlers and anything you can't dent with a fingernail, which can crack "
                 "teeth, and swap toys out before they break apart."],
     "ask": "How old is your puppy?"},
    {"id": "pets.dogs.gift",
     "any": ["gift", "gifts", "present", "presents", "stocking stuffer*"],
     "also": [DOG + ["dog lover*", "dog owner*", "dog mom", "dog dad"]],
     "not": NOT_DOG + _NOT_SHOP + ["birthday party", "party"],
     "answers": ["Good gifts for a dog owner are a stuffable KONG and a lick mat, a personalized ID tag or collar, a "
                 "cozy washable bed or blanket, and a gift card for a training class or a groomer. For a new puppy, "
                 "add teething toys and a bottle of enzyme cleaner like Nature's Miracle, which they'll definitely "
                 "use. A framed photo or custom pet portrait is a lovely keepsake."],
     "ask": "Is it for a new puppy, or an older dog?"},
]
