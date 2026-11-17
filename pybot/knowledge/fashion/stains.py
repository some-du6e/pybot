"""Getting stains out of clothes: grease and oil, red wine, coffee and tea, blood, ink, makeup,
grass and mud, tomato sauce, curry and mustard, chocolate and dairy, gum and wax, plus a general
answer. Sweat and deodorant stains are in care.py; carpets, sofas and other surfaces belong to
the home files, so every entry needs a stain ask and a clothes word and skips furniture and floors.
"""

ASK = ["stain*", "spot", "spots", "mark", "marks", "out of", "remove*", "removing", "get rid", "clean*",
       "spill*", "spilled", "spilt", "lift", "got", "dripped", "splash*", "get it off", "get off", "stuck",
       "come off", "off of", "take it off"]
CLOTHES = ["shirt*", "clothes", "clothing", "dress", "dresses", "jeans", "pants", "trousers", "blouse*", "top",
           "jacket*", "fabric*", "t shirt*", "tee", "sweater*", "garment*", "skirt*", "coat*", "suit", "tie",
           "uniform*", "jersey*", "hoodie*", "leggings", "scarf", "collar*", "sleeve*", "cotton", "silk", "wool",
           "polyester", "denim", "laundry", "sweatshirt*", "shorts", "onesie*", "bib"]
NOT_SURFACES = ["carpet*", "rug*", "couch*", "sofa*", "upholster*", "mattress*", "table*", "wood*", "counter*",
                "wall*", "grout", "tile*", "floor*", "car seat*", "seat*", "concrete", "driveway", "teeth", "tooth",
                "mug*", "cup*", "toilet*", "tub", "sink*", "deck", "patio", "pan", "pans", "pot", "pots", "oven*",
                "stove*", "granite", "marble", "pool", "sidewalk", "garage", "skin", "hands", "nails", "hair",
                "dog", "cat", "pillow*", "sheets", "duvet*", "curtain*", "leather couch", "cabinet*", "fridge", "car",
                "cars", "jar", "jars", "windshield", "dashboard", "recipe*"]


# Closes every stain answer, so no unrelated topic question ("How do you take your coffee?") is added.
QUESTION = "Is the stain fresh, or has it been through the dryer?"


def _stain(key, words, answer, extra_not=()):
    # The weight lets the named stain outrank the general answer, which scores 0.69 on "get the stain out".
    return {"id": "fashion.stain." + key, "any": words, "also": [ASK, CLOTHES],
            "not": NOT_SURFACES + list(extra_not), "answers": [answer + " " + QUESTION], "weight": 0.03}


ENTRIES = [
    _stain("grease", ["grease", "greasy", "oil", "oily", "butter", "salad dressing", "olive oil", "cooking oil",
                      "motor oil", "pizza", "fries", "bacon", "chain grease", "mayo", "mayonnaise"],
           "Blot off the excess, then cover fresh grease with cornstarch or baking soda for 15 minutes to soak up "
           "the oil. Work a drop of dish soap like Dawn into the stain, leave it for 10 minutes, and wash in the "
           "warmest water the label allows. Check it's gone before drying, since dryer heat sets oil stains.",
           ["hair oil", "oil change", "oil painting"]),
    _stain("red_wine", ["wine", "red wine", "sangria"],
           "Blot, don't rub, then rinse from the back with cold water. Dab on a mix of dish soap and hydrogen "
           "peroxide (on whites and colorfast fabric only) or an oxygen stain remover, leave it 15 minutes and "
           "wash in cold water; salt or club soda is a good first aid. Air-dry until the stain is fully gone."),
    _stain("coffee", ["coffee", "tea", "latte", "espresso", "cappuccino"],
           "Rinse the back of the stain under cold water right away, then rub in a little liquid laundry detergent "
           "or dish soap and let it sit 5 to 10 minutes before washing. For dried or milky coffee, soak in cool "
           "water with an enzyme detergent or a spoon of white vinegar first, and air-dry to check it's gone."),
    _stain("blood", ["blood", "bloody", "nosebleed", "period stain*", "period blood"],
           "Always use cold water, since hot water sets the protein into the fabric. Rinse from the back, then dab "
           "on hydrogen peroxide (whites and colorfast fabric) or rub in salt, saliva on a tiny spot, or an enzyme "
           "stain remover, and wash cool. Soak dried blood in cold salty water for a few hours first."),
    _stain("ink", ["ink", "pen", "pens", "ballpoint", "marker", "markers", "sharpie*", "highlighter*"],
           "Put a paper towel under the stain and dab rubbing alcohol (or hand sanitizer) on the ink with a cotton "
           "ball, working from the outside in, until no more ink lifts. Then rinse, rub in liquid detergent and "
           "wash. Test on a hidden spot first, and don't dry it until the mark is gone.",
           ["tattoo*", "printer"]),
    _stain("makeup", ["makeup", "make up", "foundation", "lipstick", "concealer", "mascara", "eyeliner",
                      "bronzer", "self tan*", "fake tan*", "spray tan*", "lip gloss", "blush", "eyeshadow"],
           "Dab liquid foundation or concealer with micellar water or a little dish soap and cool water, blotting "
           "rather than rubbing so it doesn't spread. For lipstick and oily makeup, work in dish soap or a dab of "
           "rubbing alcohol, rinse, and wash as usual; powder makeup usually just brushes or rinses out.",
           ["house foundation", "foundation repair", "brush*"]),
    _stain("grass", ["grass", "mud", "muddy", "dirt", "dirty knees", "clay"],
           "Let mud dry and brush it off first. For grass and dirt, rub in an enzyme stain remover or liquid "
           "detergent with an old toothbrush, leave it 15 to 30 minutes, and wash in the warmest water the fabric "
           "allows; a dab of white vinegar or rubbing alcohol helps lift stubborn grass. Check before drying.",
           ["lawn", "garden*", "shoe*", "sneaker*", "boots"]),
    _stain("tomato", ["ketchup", "tomato", "tomato sauce", "pasta sauce", "spaghetti sauce", "marinara",
                      "bbq sauce", "barbecue sauce", "hot sauce", "salsa", "pizza sauce", "chili", "soy sauce"],
           "Scrape off the excess and rinse from the back with cold water, then rub in dish soap and let it sit 10 "
           "minutes; a dab of white vinegar helps lift the red. Wash in cold water, and if a pink shadow stays, "
           "leave the damp spot in the sun for an hour, which fades tomato stains."),
    _stain("turmeric", ["curry", "turmeric", "mustard", "yellow stain from food"],
           "Scrape off the excess, rinse from the back with cold water, and work in dish soap to cut the oil. Then "
           "dab on rubbing alcohol or white vinegar, rinse, and dry the damp spot in direct sunlight, which bleaches "
           "turmeric (the yellow in curry and mustard) remarkably well. Wash as usual afterwards.",
           ["mustard yellow", "mustard colored", "mustard color"]),
    _stain("chocolate", ["chocolate", "ice cream", "milk", "baby formula", "spit up", "yogurt", "cheese",
                         "breast milk", "milkshake", "egg", "eggs", "vomit", "puke"],
           "Scrape off what you can and rinse from the back with cold water, since heat sets milk and egg proteins. "
           "Rub in an enzyme stain remover or liquid detergent, leave it 15 to 30 minutes, then wash in cool to "
           "warm water, and air-dry to check it's gone before using the dryer."),
    _stain("gum", ["gum", "chewing gum", "bubble gum", "wax", "candle wax", "crayon*", "sticker*", "glue",
                   "slime"],
           "Harden gum or wax with an ice cube, or put the garment in a bag in the freezer for an hour, then scrape "
           "it off with a dull knife. For wax, iron the leftover between paper towels on low heat to lift it out. "
           "Treat any residue with dish soap or rubbing alcohol, then wash.",
           ["gum disease", "gums", "hair"]),
    {"id": "fashion.stain.general",
     "any": ["stain", "stains", "stained", "stain out", "stains out"],
     "also": [CLOTHES],
     "not": NOT_SURFACES + ["sweat", "sweaty", "sweat stain*", "deodorant*", "armpit*", "underarm*", "pit stain*", "yellow stains",
                            "yellow stain", "wood stain", "stain the deck", "stain my deck", "stain the fence",
                            "stained glass", "teeth", "nail polish"],
     "answers": ["Act fast: blot the stain without rubbing, rinse it from the back with cold water, then work in a "
                 "little liquid detergent or dish soap and let it sit 10 to 15 minutes before washing in the "
                 "warmest water the label allows. Use an enzyme remover for food, sweat and blood, and air-dry until "
                 "it's gone, since dryer heat sets stains. " + QUESTION]},
]
