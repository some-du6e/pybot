"""Which fabric to wear: for hot or humid weather, for cold, when you sweat a lot, and for a summer
suit. Definitions of single fabrics are glossary terms (pybot/glossary/fashion.py) and fabric
pairs are in pybot/compare/fashion.py; workout clothes are in the fitness files.
"""

# Only fabric words: "what should I wear in hot weather?" belongs to the weather files.
FABRIC = ["fabric", "fabrics", "material", "materials", "textile*", "fiber", "fibers", "fibre", "fibres"]
NOT_FABRIC = ["sheet*", "bedding", "pillow*", "mattress*", "blanket*", "duvet*", "comforter*", "curtain*",
              "tent*", "car", "seat*", "roof*", "house", "insulation", "pan", "pans", "cook*", "oven*", "mask*",
              "sofa", "couch", "furniture", "rug*", "carpet*", "baby", "babies", "newborn*", "toddler*", "dog*",
              "cat*", "pet*", "plant*", "garden*", "pool", "building", "wall*", "window*", "phone case*",
              "sleeping bag*", "hammock*", "workout*", "gym", "running", "exercis*", "yoga", "hiking", "hike",
              "sleep", "sleeping", "pajama*", "pyjama*", "sleepwear", "nightgown*", "nightwear", "bedtime", "at night"]
HOT = ["hot", "heat", "summer", "humid", "humidity", "warm weather", "tropical", "coolest", "keep me cool",
       "stay cool", "keep cool", "heatwave", "heat wave", "desert", "breathable"]
# Whole words: "sweat*" would also match "sweater".
SWEAT = ["sweat", "sweats", "sweaty", "sweating", "perspire", "perspiring"]
COLD = ["cold", "winter", "warmest", "warmth", "freezing", "chilly", "keep me warm", "stay warm", "keep warm",
        "snow", "below zero"]


ENTRIES = [
    {"id": "fashion.fabric.hot_weather",
     "ask": "Are you dressing for a trip or for everyday?",
     "any": FABRIC,
     "also": [HOT, ["best", "good", "which", "what", "recommend*", "should", "coolest", "breathable"]],
     "not": NOT_FABRIC + COLD + SWEAT + ["suit", "suits", "blazer*", "pack*"],
     "answers": ["Linen is the coolest fabric for hot weather, followed by lightweight cotton like seersucker, "
                 "chambray, poplin and voile, and rayon or lyocell (Tencel), which feel silky and breathe well. Choose "
                 "loose fits and light colors, and skip heavy polyester and nylon for everyday wear, since they trap "
                 "heat; save moisture-wicking synthetics for sport."]},

    {"id": "fashion.fabric.cold_weather",
     "ask": "Will you be outdoors for long?",
     "any": FABRIC,
     "also": [COLD, ["best", "good", "which", "what", "recommend*", "should", "warmest"]],
     "not": NOT_FABRIC + HOT + SWEAT + ["warm weather", "suit", "suits", "pack*", "shovel*"],
     "answers": ["Wool is the warmest everyday fabric, and soft merino works as a base layer; cashmere and alpaca are "
                 "even warmer for their weight. Down is the warmest coat filling, fleece makes a light, cheap "
                 "mid-layer, and silk or synthetic thermals add warmth without bulk. Avoid cotton next to your skin "
                 "in real cold, since it holds sweat and chills you."]},

    {"id": "fashion.fabric.sweat",
     "any": ["sweat a lot", "sweat so much", "sweat easily", "sweaty", "sweat through", "sweating through",
             "excessive sweat*", "pit stains", "underarm sweat", "sweat marks", "show sweat", "shows sweat",
             "hide sweat", "sweat patches", "sweat stains show", "i sweat", "sweat too much", "sweating a lot"],
     "also": [["wear", "wearing", "fabric*", "material*", "clothes", "clothing", "shirt*", "outfit*", "color*",
               "colour*", "dress*", "blouse*"]],
     "not": ["remove", "get rid", "stain remov*", "wash*", "clean*", "out of", "dog*", "cat*", "night sweat*",
             "fever", "doctor", "medical", "hormon*", "menopause", "at night", "in my sleep", "sheets",
             "workout*", "gym", "exercis*", "running", "anxiety", "nervous"],
     "answers": ["Choose fabrics that wick and breathe: merino wool and moisture-wicking polyester or nylon blends pull "
                 "sweat away and dry fast, while loose linen and lightweight cotton breathe well for everyday wear. "
                 "Dark colors, white and busy prints hide damp patches better than gray or light blue, and a thin "
                 "undershirt protects your shirts. Is it mostly for work or everyday wear?"]},

    {"id": "fashion.fabric.sleepwear",
     "any": FABRIC,
     "also": [["sleep", "sleeping", "pajama*", "pyjama*", "sleepwear", "nightgown*", "nightwear", "nightie*",
               "bedtime", "at night", "lounge*"]],
     "not": ["sheet*", "bedding", "duvet*", "comforter*", "pillow*", "mattress*", "blanket*", "baby", "babies",
             "newborn*", "sleeping bag*", "curtain*", "dog*", "cat*", "tent*", "eye mask*", "mask*"],
     "answers": ["Breathable natural fibers sleep best: cotton jersey or crisp poplin is the all-round pick, bamboo and "
                 "modal feel silky and wick moisture if you run hot, silk is smooth and temperature-regulating, and "
                 "linen is coolest in summer. In winter, brushed cotton flannel is cozy; skip polyester and fleece if "
                 "you overheat at night. Do you prefer shorts sets or long pajamas?"]},

    {"id": "fashion.fabric.summer_suit",
     "any": ["suit", "suits", "blazer", "blazers", "sport coat*", "sports coat*", "tuxedo*"],
     "also": [["fabric*", "material*", "linen", "seersucker", "cotton", "wool", "lightweight", "breathable",
               "tropical wool", "made of", "unlined", "half lined"],
              ["summer", "hot", "heat", "warm weather", "warm", "humid", "outdoor", "beach", "tropical", "july",
               "august", "june", "desert"]],
     "not": ["swimsuit*", "wetsuit*", "bathing suit*", "lawsuit*", "jumpsuit*", "tracksuit*", "space suit*",
             "pack*", "stain*", "wash*", "clean*", "iron*", "wrinkle*", "store", "storage"],
     "weight": 0.2,
     "answers": ["For summer, pick breathable, lightweight fabrics: tropical wool (around 7 to 9 oz) looks sharp and "
                 "resists wrinkles, linen and linen blends are the coolest but crease easily, and cotton or seersucker "
                 "suits daytime and outdoor events. Choose a half-lined or unlined jacket in a light color like tan, "
                 "light gray or soft blue."]},
]
