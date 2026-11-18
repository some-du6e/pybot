"""Fixing a clothing or shoe problem, the aspect people ask once they own the thing: squeaky shoes, creases
across the toe, heels slipping out, shrinking something on purpose (not the prevent-shrinking answer in
care.py), workout clothes that still smell after washing, shine left by the iron, stopping yellow sweat
stains before they start (care.py removes them), whether stretch jeans should be bought snug, and how
vintage sizes compare with modern ones.
"""

SHOES = ["shoe", "shoes", "boots", "boot", "sneakers", "sneaker", "trainers", "loafers", "loafer", "oxfords",
         "heels", "flats", "pumps", "brogues", "derbies", "dress shoes", "sandals", "booties", "mules", "clogs",
         "converse", "vans", "jordans", "air force", "doc martens", "dr martens", "timberlands", "nikes",
         "birkenstocks", "uggs", "chelsea boots", "ankle boots", "work boots", "running shoes", "flip flops"]
SLIPPING = ["slip off", "slips off", "slipping off", "slip out", "slips out", "slipping out", "heel slip*",
            "fall off", "falls off", "falling off", "come off", "comes off", "coming off", "keep slipping",
            "keeps slipping", "slide off", "slides off", "sliding off", "too big", "too loose", "loose at the heel",
            "loose in the heel", "heel lift*", "my heel lifts", "heels lift"]
KIDS = ["baby*", "newborn*", "infant*", "toddler*", "child*", "kid*", "son", "son's", "daughter*"]

_SQUEAK = ("Find where the noise comes from first. A squeak from inside usually means the insole is rubbing, so "
           "lift it out and dust baby powder or cornstarch underneath; a creak from the leather upper stops with a "
           "little leather conditioner worked into the creases; and soles that squeal on smooth floors quiet down "
           "if you scuff them lightly with fine sandpaper. Let wet shoes dry fully, and take a squeaky heel or "
           "loose sole to a cobbler.")

_CREASES = ("Some creasing across the toe is normal once leather starts to bend, but you can keep it shallow: put "
            "cedar shoe trees in as soon as you take them off, make sure the shoes fit snugly, since extra room "
            "makes deeper creases, rotate pairs so each rests a day, and keep the leather conditioned so it flexes "
            "instead of cracking. For sneakers, crease guards inside the toe box help.")

_HEEL_SLIP = ("Stick heel grips, small padded inserts, inside the back of the shoe, or add a half insole or a "
              "tongue pad, which pushes your foot back into the heel; thicker socks help in sneakers and boots, "
              "and lace-ups hold better with a heel-lock lacing through the top eyelets. If they're a whole size "
              "too big, padding only goes so far, and swapping for half a size down is the real fix.")

_SHRINK = ("To shrink cotton on purpose, wash it on the hottest setting and tumble-dry on high, checking every 10 "
           "to 15 minutes; expect about half a size to a size, and repeat for a bit more. Cotton-polyester blends "
           "shrink much less and pure polyester barely at all, while wool felts unevenly in hot water, so for a "
           "sweater or anything pricey a tailor is the safer route.")

_GYM_SMELL = ("Synthetic workout fabrics trap body oils, so soak them for 30 minutes in one part white vinegar to "
              "four parts cold water, then wash them inside out in cold water with a sports or enzyme detergent. "
              "Skip fabric softener, which seals the smell in, don't overload the machine, air-dry them, and never "
              "leave sweaty clothes balled up in your gym bag.")

_IRON_SHINE = ("That shine is wool fibers flattened by the iron, and it usually lifts: dampen a press cloth with "
               "equal parts white vinegar and water, lay it over the shiny spot and press lightly with steam, "
               "never letting the iron touch the fabric, then brush the area with a soft clothes brush to raise "
               "the nap. Next time, iron dark wool inside out or under a press cloth.")

_PREVENT_PITS = ("Yellow pit stains come from the aluminum in antiperspirant mixing with sweat, so put it on at "
                 "night on dry skin, use a thin layer and let it dry fully before you dress, or switch to an "
                 "aluminum-free deodorant for white shirts. A thin cotton undershirt or stick-on sweat pads catch "
                 "the rest, and washing shirts soon after wearing keeps marks from setting.")

_JEANS_STRETCH = ("Jeans with stretch (1 to 3% elastane or spandex) loosen about half a size as you wear them, "
                  "so buy them snug: tight but buttonable without digging in, and they'll relax after a few "
                  "wears. Rigid 100% cotton denim gives less, mostly half an inch to an inch at the waist and a "
                  "little in the thighs, so it should feel firm but comfortable from day one.")

_VINTAGE_SIZE = ("Vintage sizes run much smaller than today's: a size 12 from the 1950s or 60s often fits like a "
                 "modern 6 or 8, because brands have relabeled sizes upward over the decades. Ignore the tag and go "
                 "by measurements: compare the seller's bust, waist and hip numbers, measured flat and doubled, "
                 "with a piece you own that fits, and allow an inch or two of ease.")

ENTRIES = [
    {"id": "fashion.shoes.squeak",
     "any": ["squeak*", "creak*", "squeal*"],
     "also": [SHOES],
     "not": ["brake*", "hinge*", "door*", "bed", "bike*", "car", "cars", "mouse", "mice", "guinea pig*", "toy*"],
     "ask": "",
     "answers": [_SQUEAK]},

    {"id": "fashion.shoes.creases",
     "any": ["crease*", "creasing", "wrinkl*"],
     "also": [SHOES],
     "not": ["suit", "suits", "shirt*", "trousers", "pants", "jacket*", "blazer*", "linen", "tie", "skirt", "face",
             "skin", "forehead", "paper", "sheets"],
     "ask": "",
     "answers": [_CREASES]},

    {"id": "fashion.shoes.heel_slip",
     # The ask often only says "How do I make them fit better?" or "How do I fix it?", so those words count as
     # hits (the ask then touches the entry), while the slipping itself stays required by the `also` group.
     "any": SLIPPING + ["fit better", "fit tighter", "fit snugly", "fit snugger", "stay on", "stay put",
                        "keep them on", "keep it on", "fix it", "fix them", "fix this", "stop it", "stop them",
                        "stop this", "heel grip*"],
     "also": [SHOES, SLIPPING],
     "not": KIDS + ["ice", "icy", "slippery", "traction", "stairs", "sole is", "sole came", "glue*", "calf", "calves",
                    "shaft"],
     "ask": "",
     "answers": [_HEEL_SLIP]},

    {"id": "fashion.care.shrink_on_purpose",
     "any": ["shrink it", "shrink them", "shrink my", "shrink a", "shrink the", "shrink this", "shrink clothes",
             "shrink on purpose", "shrink down", "shrink a size", "shrinking it", "shrinking them", "shrinking my",
             "make it smaller", "make them smaller", "make it shrink", "make them shrink", "get it to shrink",
             "get them to shrink", "intentionally shrink", "purposely shrink", "deliberately shrink"],
     "also": [["hoodie*", "sweatshirt*", "shirt*", "tee", "tees", "t shirt*", "jeans", "denim", "sweater*",
               "jumper*", "pants", "trousers", "joggers", "sweatpants", "dress", "top", "tops", "jacket", "cotton",
               "clothes", "it", "them", "too big", "too loose", "too baggy", "baggy", "oversized", "stretched out"]],
     "not": ["stop*", "prevent*", "avoid*", "keep it from", "keep them from", "without shrinking", "not shrink",
             "from shrinking", "will it shrink", "will they shrink", "does it shrink", "do they shrink",
             "unshrink*", "shrank", "shrunk", "how much", "will shrink", "would shrink",
             "might shrink", "going to shrink", "pores", "tumor*", "stomach", "belly", "waist line", "fat",
             "weight", "photo*", "image*", "picture*", "file*", "font*", "text", "window*", "screen*", "pdf",
             "partition*", "budget"],
     "weight": 0.1,   # outranks care.prevent_shrinking, which also matches "shrink"
     "ask": "",
     "answers": [_SHRINK]},

    {"id": "fashion.care.gym_clothes_smell",
     "any": ["smell*", "stink*", "odor*", "odour*", "funk*", "musty", "reek*", "sour", "body odor"],
     "also": [["workout", "workouts", "gym", "activewear", "athletic", "sports bra*", "leggings", "running",
               "exercise", "yoga", "training", "jersey", "jerseys", "compression", "sweaty", "athleisure",
               "polyester", "synthetic*", "dri fit", "base layer*", "cycling", "hiking"]],
     "not": ["shoe*", "sneaker*", "trainers", "boots", "feet", "foot", "breath", "mouth", "vagina*", "urine",
             "pee", "poop", "dog*", "cat*", "car", "fridge", "washing machine", "washer", "mat", "yoga mat",
             "towel*", "locker*"],
     "ask": "",
     "answers": [_GYM_SMELL]},

    {"id": "fashion.care.iron_shine",
     "any": ["shiny", "shine", "shiny patch*", "shiny spot*", "shiny mark*", "glossy", "iron mark*",
             "press mark*"],
     "also": [["iron", "ironed", "ironing", "irons", "pressing", "pressed", "suit", "suits", "trousers", "pants",
               "slacks", "jacket", "blazer", "wool", "skirt", "uniform"]],
     "not": ["shoe*", "boot*", "sneaker*", "leather", "polish*", "silver", "jewel*", "ring", "necklace", "hair",
             "skin", "face", "nose", "forehead", "makeup", "nail*", "car", "floor*", "wood*", "furniture", "pan",
             "pans", "metal", "chrome", "glass", "brass", "copper", "sun", "sunlight", "star*", "cast iron"],
     "ask": "",
     "answers": [_IRON_SHINE]},

    {"id": "fashion.care.prevent_sweat_stains",
     "any": ["sweat stain*", "pit stain*", "yellow stain*", "underarm stain*", "armpit stain*", "deodorant stain*",
             "deodorant mark*", "sweat mark*", "yellow pits", "yellow armpits", "yellow underarms",
             "deodorant streak*"],
     "also": [["prevent*", "stop*", "avoid*", "keep from", "keep them from", "keep it from", "keep getting",
               "stop getting", "from getting", "keep my", "keep your", "stop my", "undershirt*", "in the first place",
               "before they"]],
     "weight": 0.1,   # ties the removal entry care.sweat_stains otherwise; the prevent group keeps it narrow
     "not": ["get out", "get them out", "get it out", "remove", "removing", "removal", "clean", "cleaning",
             "wash out", "lift", "get rid"],
     "ask": "",
     "answers": [_PREVENT_PITS]},

    {"id": "fashion.fit.jeans_stretch",
     "any": ["stretch out", "stretch*", "loosen*", "size down", "size smaller", "a size smaller",
             "a size down", "go down a size", "size up", "a size bigger"],
     "also": [["jeans", "denim", "jean"], ["size*", "smaller", "tight", "tighter", "snug", "buy", "buying", "fit",
                                           "fits"]],
     "not": KIDS + ["stretch mark*", "yoga", "exercise*", "hamstring*", "shrink*", "shrank", "shrunk", "wash*",
                    "stretch them out", "stretch out my", "stretch my", "how do i stretch", "how to stretch",
                    "how can i stretch", "way to stretch", "jean jacket", "denim jacket"],
     "ask": "",
     "answers": [_JEANS_STRETCH]},

    {"id": "fashion.vintage.sizing",
     "any": ["size", "sizes", "sizing", "sized", "measurement*", "run small", "runs small", "fit", "fits"],
     "also": [["vintage", "retro", "1950s", "1960s", "1970s", "1940s", "50s", "60s", "70s", "40s"],
              ["clothes", "clothing", "dress", "dresses", "jacket", "jackets", "jeans", "coat", "coats", "skirt",
               "skirts", "shirt", "shirts", "pieces", "piece", "modern", "today", "label", "labels", "tag", "tags"]],
     "not": KIDS + ["shoe*", "ring*", "car*", "furniture", "lamp*", "watch*", "guitar*", "record*", "vinyl",
                    "poster*", "image*", "photo*", "font*", "band", "bike*"],
     "weight": 0.1,   # outranks the vintage styling entry, which matches any vintage clothes ask
     "ask": "",
     "answers": [_VINTAGE_SIZE]},
]
