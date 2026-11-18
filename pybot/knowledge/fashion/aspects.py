"""Fashion asks about one specific aspect that other areas used to take: comfortable work trousers
for sitting (not desk ergonomics), dressing when petite (not eye contact), mixing and matching a
packed wardrobe (not where to stay), polishing athleisure for video calls (not camera setup),
cleaning jewelry (not cozy rooms), dressing up a plain bag, feeling confident in a bold piece,
cufflinks with a tux, stains on silk, telling whether a brand is ethical, finding new designers and
how runway trends reach the shops.

Each entry names the garment or item plus the aspect, so a bare "desk", "video call" or "Mexico"
in the context does not pull these in, and the aspect words sit in `any` so the entry matches the
ask clause itself ("What cuts should I look for?" after "I'm petite").
"""

from ._shared import has_phrase

_PETITE = {
    "blazer": "With blazers and oversized jackets, keep the shoulder seam at your own shoulder and the hem "
              "around the hip, push or roll the sleeves to show your wrists, and wear something slim underneath, "
              "like straight jeans or a fitted knit, so the volume stays on top.",
    "dress": "In dresses, a defined waist and a hem just above the knee, or a midi that ends at the narrowest "
             "part of the calf, keep your proportions; V-necks and wrap styles add length.",
    "jeans": "In jeans, go high-rise with a straight or slim leg, hemmed at the ankle or with no break, and avoid "
             "wide cuffs or heavy stacking at the hem.",
    "trousers": "In trousers, go high-waisted with a straight or slim cut that stops right at the ankle bone or a "
                "touch higher, and keep shoes the same shade as the trousers to stretch the leg line.",
    "coat": "In coats, pick one that ends at the hip or just above the knee, with a nipped waist or a belt, "
            "rather than a long, boxy one that cuts you off mid-calf.",
}
_PETITE_WORDS = [
    ("blazer", ["blazer", "blazers", "oversized", "jacket", "jackets", "suit jacket"]),
    ("coat", ["coat", "coats", "trench", "parka"]),
    ("dress", ["dress", "dresses", "skirt", "skirts", "midi", "maxi"]),
    ("jeans", ["jeans", "denim"]),
    ("trousers", ["trousers", "pants", "slacks", "chinos", "trouser", "leggings", "wide leg"]),
]


_PETITE_GARMENTS = ["trousers", "trouser", "pants", "jeans", "slacks", "chinos", "blazer", "blazers", "jacket",
                    "jackets", "coat", "coats", "dress", "dresses", "skirt", "skirts", "jumpsuit*", "oversized", "cut",
                    "cuts", "length", "lengths", "hem", "hems", "rise", "inseam"]


def _petite(turn, ctx):
    tip = ""
    for key, words in _PETITE_WORDS:
        if has_phrase(turn, words):
            tip = " " + _PETITE[key]
            break
    if not tip:
        tip = " " + _PETITE["trousers"]
    return ("Shop petite ranges first, since they shorten the rise, sleeves and shoulders as well as the hem, and "
            "have anything else taken up by a tailor." + tip)


_JEWELRY = {
    "pearl": "Wipe pearls with a soft, slightly damp cloth after wearing and let them dry flat; never soak them or "
             "use jewelry cleaner, vinegar or an ultrasonic machine. Put them on after perfume and hairspray, and "
             "have a strand restrung every few years.",
    "green": "That green mark is copper in the metal reacting with sweat and lotion; it's harmless and washes off. "
             "Paint the inside with clear nail polish, take the piece off for washing, swimming and workouts, or "
             "switch to stainless steel, sterling silver or solid gold.",
    "silver": "A treated silver cloth lifts light tarnish in a minute or two. For heavier tarnish, line a bowl with foil, add a "
              "tablespoon each of baking soda and salt and some hot water, soak the piece for a few minutes, then "
              "rinse and dry it well. Skip this on pieces with pearls or soft stones, and store silver in a zip "
              "bag to slow tarnish.",
    "gold": "Soak it for 15 to 20 minutes in warm water with a few drops of mild dish soap, brush gently with a "
            "soft toothbrush, then rinse and pat dry with a lint-free cloth. Avoid bleach, chlorine and "
            "toothpaste, which scratch and weaken gold, and take soft stones like opals or emeralds to a jeweler.",
}


def _jewelry(turn, ctx):
    if has_phrase(turn, ("pearl", "pearls")):
        return _JEWELRY["pearl"]
    if has_phrase(turn, ("green", "costume", "fake", "cheap", "turns my skin", "turning my skin",
                                           "my finger", "fashion jewelry")):
        return _JEWELRY["green"]
    if has_phrase(turn, ("silver", "sterling", "tarnish", "tarnished", "tarnishing")):
        return _JEWELRY["silver"]
    return _JEWELRY["gold"]


_ETHICS_LABOR = ("Ask for outside proof rather than the word 'ethical': Fair Trade Certified factories, Fair Wear "
                 "Foundation membership, SA8000 or B Corp status. Look the brand up on the Good On You app and in the "
                 "Fashion Transparency Index, and trust it more if it names the factories it uses and commits in "
                 "public to a living wage. Vague claims with no named factories or audits are a red flag.")
_ETHICS_ECO = ("Look for specific, certified claims instead of words like 'eco' or 'conscious': GOTS for organic "
               "cotton, Bluesign or OEKO-TEX for safer dyes and chemicals, and recycled-content labels with a "
               "percentage. Check the brand on the Good On You app, and be wary of a small 'green' capsule from a "
               "brand that still releases thousands of new styles a year.")


def _ethics(turn, ctx):
    if has_phrase(turn, ("worker", "workers", "wage", "wages", "labor", "labour", "sweatshop",
                                           "sweatshops", "factory", "factories", "fairly", "fair trade", "child")):
        return _ETHICS_LABOR
    if has_phrase(turn, ("sustainable", "sustainability", "eco", "green", "greenwashing",
                                           "environment", "environmental", "planet", "organic", "recycled")):
        return _ETHICS_ECO
    return _ETHICS_LABOR


_TROUSERS = ["pants", "trousers", "slacks", "chinos", "waistband", "waistbands", "jeans", "work pants",
             "dress pants", "office pants", "work trousers", "office trousers"]
_BAGS = ["tote", "totes", "tote bag", "tote bags", "bag", "bags", "backpack", "backpacks", "purse", "purses",
         "handbag", "handbags", "crossbody", "clutch"]
_STAIN = ["stain*", "spill*", "spilled", "spilt", "spot", "spots", "mark", "marks", "coffee", "wine", "grease",
          "greasy", "oil", "makeup", "sweat", "deodorant", "water spot*", "blot*", "splash*"]

ENTRIES = [
    {"id": "fashion.aspect.comfy_work_trousers",
     "any": ["waistband", "waistbands", "work pants", "work trousers", "office pants", "office trousers",
             "dress pants", "slacks", "comfortable for sitting", "comfy for sitting", "digs in", "dig in",
             "digging in", "digs into", "digging into", "cuts into", "cutting into"],
     "also": [_TROUSERS,
              ["comfortable", "comfy", "comfort", "uncomfortable", "sit", "sitting", "sits", "seated", "desk",
               "dig in", "digs in", "digging in", "digs into", "digging into", "cuts into", "cutting into",
               "tight", "too tight", "squeez*", "all day"]],
     "not": ["maternity", "pregnan*", "kid*", "son", "son's", "daughter*", "toddler*", "baby*", "construction",
             "hiking", "ski", "snow", "motorcycle", "chair", "office chair", "monitor", "keyboard"],
     "answers": ["Look for trousers with some stretch, like ponte knit, stretch chinos or wool with a little "
                 "elastane, and a higher rise at the back so the waistband doesn't dig in when you sit. Elastic-back "
                 "or side-adjuster waistbands help a lot, and so does sizing up in the waist and having the hips "
                 "taken in. Pull-on dress joggers look tailored too."]},

    {"id": "fashion.aspect.petite",
     "any": ["petite", "petites", "swamp me", "swamps me", "swamp my", "swallow me", "swallows me",
             "swallow my", "drown in", "drowning in", "look shorter", "looking shorter", "look stumpy",
             "looking stumpy", "look lost", "looking lost", "overwhelm my frame", "small frame"],
     # A garment or cut must be named (a bare "I'm petite, what should I wear?" is fit.look_taller's); the second
     # group lets "How do I wear one?" count as asking about it.
     "also": [_PETITE_GARMENTS, _PETITE_GARMENTS + ["wear", "wearing", "style", "styling", "pull off", "look for"]],
     "not": ["hair", "haircut", "dog*", "cat", "cats", "cat's", "pupp*", "horse", "bike", "bicycle", "car", "kid*",
             "child*", "son", "son's", "daughter*", "plant*", "font", "screen"],
     "weight": 0.1,
     "answers": [_petite]},

    {"id": "fashion.aspect.capsule_packing",
     "any": ["mix and match", "mix match", "capsule", "carry on", "carryon", "carry on only", "pack light",
             "packing light", "light packer", "one bag", "rewear", "rewearing", "re wear", "outfit repeat*",
             "repeat outfits", "versatile pieces"],
     "also": [["outfit", "outfits", "clothes", "clothing", "wardrobe", "pieces", "wear", "dresses", "tops",
               "capsule", "resort wear", "looks"],
              ["pack", "packing", "trip", "vacation", "holiday", "resort", "all inclusive", "cruise", "week",
               "weekend", "suitcase", "carry on", "carryon", "travel", "traveling", "travelling", "honeymoon",
               "getaway", "beach"]],
     "not": ["toiletr*", "liquids", "laptop", "camera", "medication*", "baby*", "toddler*", "kid*", "dog*", "cat",
             "cats", "cat's"],
     "weight": 0.1,
     "answers": ["Build it on one neutral base, like white, beige, navy or black, so every top goes with every "
                 "bottom, then add color with two or three prints or accessories. For a week, about two bottoms, "
                 "four or five tops, one dress or jumpsuit that dresses up at night, a cover-up or sarong and two "
                 "pairs of shoes is plenty; wear the bulkiest pieces on the plane."]},

    {"id": "fashion.aspect.polished_athleisure",
     "any": ["athleisure", "loungewear", "lounge wear", "sweatpants", "sweats", "joggers", "leggings", "hoodie",
             "hoodies", "sweatshirt", "sweatshirts", "activewear", "gym clothes", "comfy clothes", "polished",
             "more put together", "elevate", "elevated", "less sloppy"],
     "also": [["athleisure", "loungewear", "lounge wear", "sweatpants", "sweats", "joggers", "leggings", "hoodie*",
               "sweatshirt*", "activewear", "gym clothes", "workout clothes", "comfy clothes", "pajamas",
               "pyjamas", "work from home", "wfh", "working from home", "remote job", "remotely"],
              ["polished", "put together", "elevate", "elevated", "dress up", "dressier", "smarter", "smart",
               "professional", "presentable", "sharp", "chic", "classy", "nicer", "less sloppy", "sloppy",
               "video call*", "zoom", "on camera", "teams call*", "meetings"]],
     "not": ["gym bag", "camera settings", "lighting", "microphone", "mic", "background"],
     "answers": ["Keep the comfort but swap in sharper pieces: a fitted quarter-zip, knit polo or fine merino "
                 "sweater instead of a hoodie, dark solid joggers or ponte pants, and clean white leather sneakers. "
                 "On camera only your top half shows, so a soft unstructured blazer or a collared shirt under a knit "
                 "does most of the work, and navy, grey and black read best on screen."]},

    {"id": "fashion.aspect.clean_jewelry",
     "any": ["jewelry", "jewellery", "silver", "sterling", "necklace", "necklaces", "bracelet", "bracelets",
             "earring", "earrings", "pendant", "pendants", "chain", "chains", "ring", "rings", "pearls", "pearl",
             "anklet", "bangle", "bangles", "locket"],
     "also": [["clean", "cleaning", "clean it", "polish", "polishing", "tarnish*", "shine", "shiny", "sparkle",
               "dull", "dark", "darker", "black", "blackened", "discolor*", "discolour*", "green", "grimy",
               "dirty", "restore", "brighten", "lost its shine", "oxidiz*"]],
     "not": ["silverware", "cutlery", "silver lining", "silver hair", "grey hair", "gray hair", "hair", "car",
             "teeth", "bathtub", "tub", "toilet", "doorbell", "phone", "boxing", "onion*", "key ring", "keyring",
             "olympic*", "medal*", "chain saw", "chainsaw", "bike chain", "bicycle chain", "food chain", "supply chain",
             "chain store*", "restaurant chain*", "dog*", "collar", "fish", "tree ring*", "ring light", "sink",
             "faucet", "tap", "mirror", "oven", "stove", "pan", "pans", "kettle", "makeup", "screen", "teapot*",
             "tray", "trays", "candlestick*", "flatware", "spoon*", "fork*", "platter*", "coin", "coins", "trophy",
             # A ring stain on furniture or a cup, and the green ring around an egg yolk.
             "table", "tables", "wood", "wooden", "furniture", "countertop*", "counter", "coaster*", "mug", "mugs",
             "cup", "cups", "water ring*", "egg", "eggs", "yolk*"],
     "answers": [_jewelry]},

    {"id": "fashion.aspect.dress_up_bag",
     "any": _BAGS,
     "also": [["plain", "boring", "less plain", "basic", "personaliz*", "personalis*", "customiz*", "customis*",
               "decorat*", "jazz up", "jazz it up", "spice up", "spice it up", "liven up", "liven it up",
               "more interesting", "unique", "personality", "stand out", "more fun", "dress it up", "dress up"]],
     "not": ["sleeping bag", "tea bag", "teabag", "punching bag", "bean bag", "beanbag", "trash bag", "garbage bag",
             "plastic bag", "plastic bags", "grocery bag", "lunch", "airbag", "golf bag", "ziploc", "zip bag",
             "freezer bag", "diaper bag", "nappy", "dog*", "cat", "cat's", "gift bag", "goodie bag", "party bag", "bag of",
             "bags of", "under my eyes", "eye bags", "eyes"],
     "answers": ["Clip on a bag charm or a fun keychain, tie a silk scarf around a handle, or add a few enamel pins "
                 "or iron-on patches; fabric paint or simple embroidery works well on canvas. A colorful or "
                 "chain strap changes the look fast too, and with jeans and tees one bright accent is enough."]},

    {"id": "fashion.aspect.confident_bold",
     "any": ["self conscious", "feel awkward", "feel silly", "feel weird", "feel stupid", "people staring",
             "people stare", "people will stare", "people look at me", "everyone looks at me", "too bold",
             "too loud", "too flashy", "brave enough", "feel confident wearing", "confident wearing",
             "confidence to wear", "nervous to wear", "nervous about wearing", "scared to wear", "afraid to wear",
             "embarrassed to wear", "shy about wearing"],
     "also": [["wear", "wearing", "wore", "jacket", "coat", "dress", "skirt", "outfit*", "color", "colour",
               "colors", "colours", "bold", "bright", "red", "yellow", "pink", "print", "prints", "pattern*",
               "hat", "hats", "heels", "shoes", "clothes", "style", "statement", "lipstick", "sequin*"]],
     "not": ["swimsuit", "bikini", "swimwear", "body", "weight", "skin", "acne", "scar*", "braces", "glasses",
             "hearing aid*", "speak*", "presentation", "dance", "dancing", "sing*", "gym", "workout", "date",
             "teeth", "smile", "voice"],
     "weight": 0.2,
     "answers": ["Give it a few easy outings first, like a grocery run or coffee with a friend, so you get used to "
                 "it before a big day. Keep the rest of the outfit plain and familiar so it's the only loud thing, "
                 "and remember that people notice far less than you think; by the fourth or fifth wear it will feel "
                 "like part of you."]},

    {"id": "fashion.aspect.cufflinks",
     "any": ["cufflink", "cufflinks", "cuff link", "cuff links", "shirt studs", "tuxedo studs", "french cuff",
             "french cuffs", "double cuff", "double cuffs"],
     "also": [["tux", "tuxedo", "tuxedos", "suit", "suits", "shirt", "shirts", "black tie", "formal", "wedding",
               "gala", "wear", "wearing", "need", "buttons", "cuffs", "cuff", "do i", "should i", "which"]],
     "not": ["make cufflinks", "making cufflinks", "sell*"],
     "weight": 0.1,
     "answers": ["For black tie, wear cufflinks: a proper tuxedo shirt has French (double) cuffs, and a simple "
                 "silver, gold, onyx or mother-of-pearl pair is the classic choice, ideally matching your shirt "
                 "studs. With a regular suit and a shirt with button cuffs, plain buttons are perfectly fine."]},

    {"id": "fashion.aspect.silk_stain",
     "any": ["silk", "silk tie", "silk blouse", "silk dress", "silk shirt", "silk scarf", "silk top", "satin"],
     "also": [_STAIN, _STAIN + ["clean", "cleaning", "clean it", "get it out", "get out", "remove", "removing",
                                "lift", "treat", "wash", "washing", "save", "rescue", "ruin*", "damag*"]],
     "not": ["pillowcase*", "sheets", "silk road", "silkworm*", "spider*", "corn", "tofu", "flower*", "plant*",
             "wall", "walls", "rug", "carpet", "couch", "sofa"],
     "weight": 0.2,
     "answers": ["Press a clean cloth on it to soak up what you can, without rubbing, which roughs up the fibers "
                 "and spreads the mark, then dab with cool water and a little detergent made for silk or wool and let "
                 "it air-dry. Try it on a hidden spot first. For a tie or anything labeled dry clean only, or a mark "
                 "that won't budge, let a dry cleaner handle it and say what the stain is."]},

    {"id": "fashion.aspect.ethical_brand",
     "any": ["ethical", "ethically", "fair wage*", "living wage*", "workers", "garment workers", "sweatshop*",
             "greenwash*", "fair trade", "fairtrade", "labor practices", "labour practices", "factory conditions",
             "child labor", "child labour", "treat their workers", "treating workers", "treats workers",
             "actually sustainable", "really sustainable", "truly sustainable", "genuinely sustainable"],
     "also": [["brand", "brands", "company", "companies", "label", "labels", "fashion", "clothes", "clothing",
               "retailer*", "store", "stores", "shop", "shops", "designer*"]],
     "not": ["coffee", "chocolate", "tea", "bananas", "food", "grocer*", "phone*", "laptop*", "tech", "electronics",
             "makeup", "cosmetics", "skincare", "my workers", "my employees", "my staff", "employer", "boss",
             "hire", "hiring", "manager", "salary", "job", "jobs"],
     "answers": [_ethics]},

    {"id": "fashion.aspect.emerging_designers",
     "any": ["up and coming", "emerging", "new designers", "young designers", "independent designers",
             "indie designers", "indie brands", "small brands", "independent brands", "lesser known",
             "under the radar", "before they get popular", "before they blow up", "before they are popular",
             "before they get big", "niche brands", "niche designers", "unknown designers", "next big designer"],
     "also": [["designer", "designers", "brand", "brands", "label", "labels", "fashion"]],
     "not": ["artist*", "band", "bands", "musician*", "singer*", "rapper*", "author*", "game", "games", "app*",
             "startup*", "stock*", "crypto", "tech", "makeup", "skincare", "beer", "wine", "coffee", "furniture"],
     "answers": ["Watch the LVMH Prize and CFDA/Vogue Fashion Fund finalists and the newer names on the London and "
                 "Copenhagen fashion week schedules, and browse concept stores like Dover Street Market, SSENSE and "
                 "Machine-A, which stock young labels early. Graduate shows from Central Saint Martins and Parsons "
                 "are good places to spot them first too."]},

    {"id": "fashion.aspect.runway_to_store",
     "any": ["runway", "runways", "catwalk", "catwalks", "designer trends", "trickle down", "trickle"],
     "also": [["store", "stores", "shops", "high street", "mall", "fast fashion", "zara", "h m", "mango",
               "cheaper", "affordable", "afford", "trickle*", "regular", "mainstream", "budget", "copy", "copies",
               "copied", "dupe", "dupes", "knock off*", "knockoff*", "everyday people", "normal people", "reach",
               "make it to", "end up in", "end up at", "filter down"]],
     "not": ["airport", "plane", "planes", "flight", "airplane", "model", "models", "modeling", "modelling",
             "become a", "walk"],
     "answers": ["High-street chains study the shows and turn the wearable ideas, like a color, silhouette or "
                 "print, into their own versions within weeks to a few months: Zara, H&M, Mango and ASOS simplify the "
                 "cuts and swap in cheaper fabrics. By the next season the looks that sold best reach department stores, and the "
                 "most-copied ones become that year's high-street trends."]},
]
