"""Taking care of one item: "I just bought a new watch. How do I take care of it?", "How do I look after
my leather boots?", "Any tips on maintaining a backpack?". One entry; the answer is the routine for the
item the ask clause names, else the first item in the message ("I got a wool coat. How do I clean it?").

The job-specific entries in care.py (washing knits, cleaning sneakers, polishing shoes, washing jeans or
a down jacket, leather jackets, silk, linen) score higher and keep their asks; this entry's weight is
below theirs, so it only answers items and verbs they leave out. Buying guides step aside for care asks
(buying.py), so "I'm looking for tips on how to take care of my belt" gets care, not shopping advice.
"""

from ._shared import has_phrase

# Checked in order, so longer names come before the words inside them ("rain jacket" before "jacket",
# "dress shoes" before "dress", "swimsuit" before "suit").
ITEMS = [
    ("swimsuit", ["swimsuit", "swimsuits", "bathing suit", "bathing suits", "swimwear", "bikini", "bikinis",
                  "swim trunks", "swimming costume"]),
    ("rain_jacket", ["rain jacket", "rain jackets", "raincoat", "raincoats", "rain coat", "waterproof jacket",
                     "shell jacket", "gore tex jacket"]),
    ("leather_shoes", ["dress shoes", "dress shoe", "oxfords", "oxford shoes", "derbies", "brogues", "loafers",
                       "loafer", "leather shoes"]),
    ("sneakers", ["sneakers", "sneaker", "trainers", "tennis shoes", "running shoes"]),
    ("boots", ["boots", "boot"]),
    ("heels", ["heels", "high heels", "pumps", "stilettos"]),
    ("sandals", ["sandals", "sandal", "birkenstocks", "flip flops"]),
    ("flats", ["flats", "ballet flats"]),
    ("slippers", ["slippers", "slipper", "uggs", "house shoes"]),
    ("suit", ["suit", "suits", "tuxedo", "tuxedos", "tux"]),
    ("blazer", ["blazer", "blazers", "sport coat", "sports coat", "suit jacket"]),
    ("coat", ["winter coat", "winter coats", "wool coat", "wool coats", "overcoat", "overcoats", "peacoat",
              "pea coat", "trench coat", "trench", "coat", "coats", "parka", "parkas", "puffer", "puffer jacket",
              "puffer coat", "down jacket", "down coat", "winter jacket"]),
    ("jacket", ["jacket", "jackets", "denim jacket", "jean jacket", "bomber jacket", "bomber", "utility jacket",
                "windbreaker", "fleece jacket"]),
    ("jeans", ["jeans", "jean", "denim"]),
    ("hoodie", ["hoodie", "hoodies", "sweatshirt", "sweatshirts"]),
    ("sweater", ["sweater", "sweaters", "cardigan", "cardigans", "jumper", "jumpers", "knitwear", "knits"]),
    ("tshirt", ["t shirt", "t shirts", "tee", "tees", "tshirt", "tshirts", "graphic tee", "graphic tees"]),
    ("shirt", ["dress shirt", "dress shirts", "button down", "button downs", "button up", "button ups",
               "oxford shirt", "white shirt", "shirt", "shirts", "blouse", "blouses", "polo", "polos", "polo shirt"]),
    ("pajamas", ["pajamas", "pyjamas", "pjs", "sleepwear"]),
    ("leggings", ["leggings", "yoga pants", "activewear", "workout clothes", "gym clothes", "athletic wear"]),
    ("trousers", ["trousers", "pants", "slacks", "chinos", "khakis", "dress pants"]),
    ("skirt", ["skirt", "skirts"]),
    ("backpack", ["backpack", "backpacks", "rucksack", "book bag", "school bag"]),
    ("handbag", ["handbag", "handbags", "purse", "purses", "tote", "tote bag", "crossbody", "crossbody bag",
                 "clutch", "designer bag", "bag", "bags"]),
    ("wallet", ["wallet", "wallets", "card holder"]),
    ("watch", ["watch", "watches", "wristwatch", "timepiece", "automatic watch", "mechanical watch"]),
    ("glasses", ["glasses", "eyeglasses", "sunglasses", "spectacles"]),
    ("belt", ["belt", "belts"]),
    ("tie", ["tie", "ties", "necktie", "neckties", "silk tie"]),
    ("scarf", ["scarf", "scarves"]),
    ("hat", ["hat", "hats", "fedora", "felt hat", "straw hat", "panama hat", "sun hat", "beanie", "beanies",
             "baseball cap", "cap", "caps"]),
    ("gloves", ["gloves", "glove", "leather gloves", "mittens"]),
    ("dress", ["dress", "dresses", "gown", "gowns", "evening gown", "cocktail dress"]),
]

CARE = {
    "swimsuit": "Rinse it in cool, fresh water as soon as you're out of the pool or sea, since chlorine, salt and "
                "sunscreen eat away at the elastic. Hand-wash it with a little mild detergent, press the water out "
                "without wringing, roll it in a towel and dry it flat in the shade, never in the dryer. Rotating two "
                "suits gives the stretch time to recover.",
    "rain_jacket": "Wash it only when it's dirty or stops beading water: zip it up and use a cold, gentle cycle with a "
                   "technical wash like Nikwax Tech Wash, with no fabric softener, which clogs the membrane. Tumble "
                   "dry on low afterward to reactivate the water-repellent coating, and re-proof it with a spray-on "
                   "treatment when rain starts soaking in.",
    "leather_shoes": "Wipe them with a damp cloth after wearing, slip in cedar shoe trees to absorb moisture and hold "
                     "the shape, and give them a day off between wears. Every few weeks, clean and condition the "
                     "leather and buff in a cream polish that matches the color, and have a cobbler replace worn "
                     "heels and soles before the damage reaches the welt.",
    "sneakers": "Wipe off dirt after wearing and spot-clean marks with warm water, a little mild soap and a soft "
                "brush, then let them air-dry away from heat. A protector spray helps them repel stains, crumpled "
                "paper or cedar inserts keep their shape and absorb odor, and rotating two pairs lets each dry out. "
                "Skip the dryer, which warps soles and melts the glue.",
    "boots": "Brush off mud and road salt after every wear, and let wet boots dry slowly at room temperature, stuffed "
             "with newspaper, never against a heater. Condition leather boots every month or two, use a suede brush "
             "and protector spray on suede, and apply a waterproofing spray before winter. Store them with boot "
             "shapers or shoe trees, and resole good leather boots instead of replacing them.",
    "heels": "Store them in their box or a shoe bag so the heels and toes don't get scuffed, and stuff the toes with "
             "tissue to keep their shape. Have a cobbler replace the heel tips as soon as they wear down, before the "
             "metal shows, and add thin rubber sole guards for grip. Wipe leather pairs with a damp cloth and keep "
             "satin and suede out of the rain.",
    "sandals": "Wipe the footbed with a damp cloth and a little mild soap, then air-dry them in the shade; cork "
               "footbeds like Birkenstock's need a thin coat of cork sealer when the cork looks dry. Brush off sand "
               "after the beach, condition leather straps a couple of times a season, and keep suede sandals out of "
               "water.",
    "flats": "Wipe leather flats with a damp cloth and condition them every few months, and use a suede brush and "
             "protector spray on suede pairs. Rotate them so they dry out between wears, stuff them with tissue when "
             "you store them, and have a cobbler add rubber sole protectors so the thin soles last much longer.",
    "slippers": "Shake them out and air them often, and sprinkle a little baking soda inside overnight to keep them "
                "fresh. Clean sheepskin slippers like UGGs with a suede brush and a sheepskin cleaner, and put most "
                "fabric or knit pairs in a pillowcase on a cold, gentle wash, then air-dry them.",
    "suit": "Hang it on a wide, shaped hanger after each wear, empty the pockets, brush it with a soft clothes brush "
            "and give it a day's rest so the wool recovers. Steam out wrinkles instead of ironing, spot-clean small "
            "marks, and dry clean it only two or three times a year, since the chemicals wear the fabric; store it "
            "in a breathable garment bag.",
    "blazer": "Hang it on a wide, shaped hanger after each wear, empty the pockets and brush it with a soft clothes "
              "brush, then give it a day off so the fabric can recover. Steam out wrinkles instead of ironing, "
              "spot-clean small marks, and dry clean it only a few times a year, since the chemicals wear the fabric.",
    "coat": "Brush a wool coat after wearing to lift dust and lint, hang it on a wide, shaped hanger with room to "
            "breathe, and spot-clean marks with a damp cloth. Dry clean it only about once a season, ideally before "
            "you store it in a breathable garment bag with cedar. Down and puffer coats can go in a front-loading "
            "washer on a gentle cycle with down detergent, then tumble dry low with a few tennis balls.",
    "jacket": "Check the care label: most cotton, denim and nylon jackets wash fine zipped up and inside out on a "
              "cold, gentle cycle, then hang to dry. Spot-clean between washes and hang it on a sturdy hanger; "
              "leather, suede and waxed jackets should never go in the washer, just a damp cloth and their own "
              "conditioner or wax.",
    "jeans": "Wash them only every five to ten wears, inside out in cold water with similar colors, and hang them to "
             "dry instead of using the dryer, which fades the color and wears out the stretch. Spot-clean small "
             "marks, air them out between wears, and fix small holes and loose buttons early, before they spread.",
    "hoodie": "Wash it inside out in cold water with similar colors, zipped up if it has a zipper, and skip fabric "
              "softener, which flattens the fleece. Air-dry it or tumble dry on low to avoid shrinking and cracked "
              "prints, and fold it rather than hanging it so the shoulders don't stretch.",
    "sweater": "Wash wool and cashmere sweaters only every few wears, by hand in cool water with a wool detergent, "
               "then roll them in a towel and dry them flat. Fold them instead of hanging so they don't stretch, "
               "de-pill them with a fabric shaver, and store them clean with cedar to keep moths away.",
    "tshirt": "Wash tees inside out in cold water with similar colors, and hang or lay them flat to dry, since the "
              "dryer shrinks cotton and fades prints. Fold rather than hang them so the necklines and shoulders "
              "don't stretch, and treat underarm and collar stains before they set.",
    "shirt": "Unbutton shirts fully, pre-treat the collar and cuffs, and wash them in cool or warm water, then hang "
             "them to dry or take them out of the dryer while still a little damp. Iron while slightly damp and hang "
             "them on shaped hangers; a soak in an oxygen bleach like OxiClean keeps white shirts bright.",
    "pajamas": "Wash pajamas every three or four wears in cool or warm water on a gentle cycle, and tumble dry on low "
               "or line-dry so cotton doesn't shrink and flannel stays soft. Skip fabric softener on bamboo and "
               "modal, which coats the fibers, and wash silk pajamas by hand in cool water.",
    "leggings": "Wash leggings and activewear inside out in cold water, ideally in a mesh bag, with no fabric "
                "softener, which clogs the fabric's stretch and wicking. Hang them or lay them flat to dry instead of "
                "tumble drying, since heat breaks down the elastane, and keep them apart from towels and denim, "
                "which cause pilling.",
    "trousers": "Hang dress trousers by the hem or folded neatly over a hanger bar, brush them and let them rest "
                "between wears. Wash cotton chinos inside out in cold water and line-dry them, and dry clean wool "
                "trousers only a few times a year, steaming out creases in between.",
    "skirt": "Follow the care label: cotton, jersey and denim skirts usually wash fine on a cold, gentle cycle, while "
             "wool, silk and pleated skirts are best hand-washed or dry cleaned. Hang skirts by the waistband on clip "
             "hangers, and steam rather than iron pleats so they stay crisp.",
    "backpack": "Empty it and shake out the crumbs, then spot-clean it with a soft brush, warm water and mild soap; "
                "most fabric backpacks without a frame can go in a pillowcase on a cold, gentle wash. Always "
                "air-dry it open and upside down, never in the dryer, and brush the zippers clean so they keep "
                "running smoothly.",
    "handbag": "Store it stuffed with tissue paper in its dust bag, standing upright rather than hanging by the "
               "straps, and don't overfill it. Wipe leather with a damp cloth and condition it every few months, "
               "keep it out of the rain and direct sun, and clean the lining by turning it out and using a lint "
               "roller.",
    "wallet": "Don't overstuff it, which stretches the leather and the card slots, and try not to sit on it in a back "
              "pocket. Wipe it with a dry or barely damp cloth, condition leather once or twice a year, and keep it "
              "away from heat and water.",
    "watch": "Wipe it with a soft microfiber cloth often, and clean a steel bracelet with warm soapy water and a soft "
             "toothbrush if the watch is water resistant. Check its water rating before swimming, keep it away from "
             "strong magnets and leather straps away from water, and plan on a new battery every few years for a "
             "quartz watch or a service every five to ten years for a mechanical one.",
    "glasses": "Rinse the lenses under lukewarm water, wash them with a drop of dish soap and dry them with a clean "
               "microfiber cloth, never your shirt or paper towels, which scratch. Keep them in a hard case, set them "
               "down lenses up, and never leave them on a car dashboard, where the heat can warp frames and damage "
               "lens coatings.",
    "belt": "Hang it by the buckle or roll it loosely instead of folding it, which cracks the leather, and rotate "
            "between a couple of belts so the holes don't stretch. Wipe it with a damp cloth, condition the leather "
            "every few months, and keep it away from heat.",
    "tie": "Untie it after each wear by reversing the knot, never by pulling the narrow end through, then hang it on "
           "a tie rack or roll it loosely so the creases fall out. Steam out wrinkles instead of ironing, blot spills "
           "right away, and dry clean only when you really need to, since it flattens the silk.",
    "scarf": "Hand-wash wool, cashmere and silk scarves in cool water with a gentle detergent and dry them flat; "
             "cotton and acrylic ones can usually go on a cold, gentle cycle in a mesh bag. Store them folded in a "
             "drawer rather than hanging, and use a fabric shaver on any pilling.",
    "hat": "Handle it by the brim, not the crown, and store it upside down on its crown or in a hat box so the brim "
           "keeps its shape. Brush felt hats with a soft brush, keep straw hats dry, and let a wet hat dry at room "
           "temperature, away from heat. Baseball caps can be hand-washed in cool, soapy water and dried on a ball "
           "or a bowl.",
    "gloves": "Let wet gloves dry flat at room temperature, never on a radiator, and reshape leather gloves while "
              "they're still damp. Condition leather gloves once or twice a season, and hand-wash knit or fleece "
              "gloves in cool water with a gentle detergent, then dry them flat.",
    "dress": "Check the care label first: cotton, jersey and polyester dresses usually wash fine on a cold, gentle "
             "cycle inside a mesh bag, while silk, satin, lace and beaded dresses need hand-washing or dry cleaning. "
             "Hang it to dry, steam rather than iron, and store it on a padded hanger, with formal dresses in a "
             "breathable garment bag.",
}

ASK = ["take care of", "taking care of", "care for", "caring for", "look after", "looking after", "maintain",
       "maintaining", "maintenance", "keep it in good", "keep them in good", "keep it looking", "keep them looking",
       "make it last", "make them last", "last longer", "last for years", "care tips", "care routine", "upkeep",
       "clean", "cleaning", "wash", "washing"]

# Other things that are cared for or washed, and other senses of the item words.
NOT = ["dog", "dogs", "cat", "cats", "puppy", "kitten", "pet", "pets", "baby", "babies", "kid", "kids", "child",
       "children", "toddler", "plant*", "garden*", "lawn", "car", "cars", "house", "home", "kitchen", "bathroom",
       "carpet*", "rug", "rugs", "floor*", "sofa", "couch", "skin", "face", "hair", "teeth", "nails", "watch tv",
       "to watch", "watch the", "watch a", "watch my", "watch out", "watch over", "movie*", "show*", "tv", "laptop*",
       "phone*", "screen*", "smartwatch*", "apple watch", "fitbit", "gym bag*", "sleeping bag*", "tea bag*",
       "trash bag*", "garbage bag*", "bean bag*", "punching bag*", "diaper bag*", "wetsuit*", "tracksuit*",
       "lawsuit*", "jacket potato*", "dust jacket*", "life jacket*", "boot camp", "reboot", "car boot*",
       "tie dye*", "hair tie*", "zip tie*", "bottle cap*", "knee cap*", "ice cap*", "cap and gown",
       # Jobs care.py answers with more detail: stains, smells, shrinking, pilling, moths, storage, ironing.
       "stain*", "smell*", "stink*", "odor*", "odour*", "shrink*", "shrunk", "shrank", "pill*", "bobbl*",
       "moth*", "iron*", "wrinkl*", "dry cleaner*", "how to store", "how do i store", "storing"]

_WORDS = [w for _key, words in ITEMS for w in words]


def _item(turn):
    """The item the ask clause names, else the first one in the message."""
    for text in (" %s " % (turn.focus or ""), turn.padded):
        for key, words in ITEMS:
            if any((" " + w + " ") in text for w in words):
                return key
    return ""


def _care(turn, ctx):
    if has_phrase(turn, ["dress code", "how to dress", "how do i dress", "dress for", "dress up", "dress down"]):
        return ""   # "dress" the verb
    return CARE.get(_item(turn), "")


ENTRIES = [
    {"id": "fashion.care.item",
     "any": _WORDS,
     "also": [ASK],
     "not": NOT,
     "weight": -0.15,   # two item words ("down jacket", "jacket") must not outrank care.py
     "ask": "",
     "answers": [_care]},
]
