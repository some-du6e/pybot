"""Looking after clothes and shoes: cleaning sneakers, suede and leather, polishing shoes,
pilling, washing knits, shrinking (stopping it and fixing it), storing seasonal clothes, wrinkles
without an iron, ironing a shirt, washing jeans, breaking in shoes, smelly shoes, sweat stains,
down jackets, fading darks, dingy whites, lint and pet hair, stuck zips, waterproofing, caps,
silk, dry cleaning and hand washing.

Each entry names the garment and the job. General laundry (sorting loads, detergent, the washing
machine itself) stays with the home topics; suit care is a fallback topic in topics/leisure.py.
"""

SKIN = ["face", "skin", "forehead", "eyes", "eye", "botox", "retinol", "aging", "anti aging", "wrinkle cream",
        "neck", "hands", "fingers", "dog", "puppy", "cat"]
SHOPPING = ["buy", "buying", "best", "recommend*", "suggest*", "brand*", "which", "where can i get", "price*",
            "cost*", "worth"]


ENTRIES = [
    {"id": "fashion.care.sneakers",
     "any": ["sneakers", "sneaker", "trainers", "canvas shoes", "white shoes", "shoes", "converse", "vans",
             "tennis shoes", "running shoes", "air force 1*", "white soles", "soles"],
     "also": [["clean*", "wash*", "dirty", "stain*", "scuff*", "white again", "whiten*", "yellowed", "yellowing",
               "grime", "muddy", "mud", "grass stain*"]],
     "not": ["suede", "nubuck", "dress shoes", "leather shoes", "boots", "smell*", "odor*", "odour*", "stink*",
             "floor*", "carpet*", "car", "dog", "cat", "house", "kitchen"],
     "answers": ["Remove the laces and insoles, brush off loose dirt, then scrub the uppers and soles with warm water, "
                 "a little dish soap and an old toothbrush; a magic eraser or a baking soda paste lifts scuffs from "
                 "white rubber soles. Wash the laces separately, stuff the shoes with paper and air-dry away from "
                 "heat. Canvas pairs can go through a cold, gentle wash in a pillowcase."]},

    {"id": "fashion.care.suede",
     "any": ["suede", "nubuck"],
     "also": [["clean*", "care", "caring", "protect*", "wet", "rain", "water", "stain*", "dirty", "brush*", "spray",
               "salt", "mark*", "scuff*", "restore", "maintain*", "look after", "take care", "waterproof*"]],
     "not": SHOPPING,
     "answers": ["Brush suede regularly with a suede brush, working in one direction to lift the nap, rub marks away "
                 "with a suede eraser, and treat it with a waterproofing spray before you wear it. If it gets wet, "
                 "blot it, stuff it with paper and let it dry naturally away from heat, then brush it back up; a "
                 "little white vinegar on a cloth lifts salt stains."]},

    {"id": "fashion.care.leather_shoes",
     "any": ["polish my shoes", "polish shoes", "polishing shoes", "polish my boots", "polish boots", "shine my shoes",
             "shine shoes", "shoe polish", "leather shoes", "dress shoes", "leather boots", "oxfords", "loafers"],
     "also": [["polish*", "shine", "shining", "care", "caring", "clean*", "condition*", "maintain*", "look after",
               "take care", "scuff*", "crease*", "last longer", "dull"]],
     "not": SHOPPING + ["suede", "nubuck", "break in", "breaking in", "smell*", "odor*", "odour*", "stretch*",
                        "with a", "go with", "wear with"],
     "answers": ["Wipe off dust with a damp cloth, then rub a thin layer of cream polish that matches the color into "
                 "the leather in small circles, let it dry for 10 minutes and buff with a horsehair brush; a little "
                 "wax polish on the toes adds a shine. Use cedar shoe trees and rotate pairs so they dry out between "
                 "wears, and condition the leather every few months."]},

    {"id": "fashion.care.leather_jacket",
     "any": ["leather jacket*", "leather coat*", "leather bag*", "leather purse*", "leather handbag*",
             "leather pants", "leather skirt*"],
     "also": [["clean*", "care", "caring", "condition*", "wrinkle*", "crease*", "stain*", "soften*", "store*",
               "maintain*", "look after", "take care", "wash*", "rain", "wet", "dry"]],
     "not": SHOPPING + ["style", "styling", "wear with", "outfit*"],
     "answers": ["Wipe it down with a damp cloth, treat marks with a little leather cleaner or saddle soap, and "
                 "condition it once or twice a year so it stays soft and doesn't crack. Hang it on a wide padded "
                 "hanger away from heat and direct sun, never put it in the washing machine, and let rain dry off "
                 "naturally at room temperature."]},

    {"id": "fashion.care.pilling",
     "any": ["pilling", "pills", "pill", "bobbles", "bobbling", "bobbly", "fuzz balls", "fuzzballs", "lint balls",
             "fabric balls", "little balls", "fuzzy balls", "fuzzies"],
     "also": [["sweater*", "jumper*", "cardigan*", "knit*", "wool", "cashmere", "clothes", "clothing", "shirt*",
               "leggings", "fabric", "pants", "trousers", "fleece", "hoodie*", "sheets"]],
     "not": ["medicine", "medication", "vitamin*", "pill bottle*", "birth control", "sleeping pill*", "doctor",
             "dose", "take a pill", "swallow*", "pill organizer"],
     "answers": ["Shave the pills off with a fabric shaver or a sweater comb, laying the knit flat and working "
                 "gently, or skim it lightly with a disposable razor. To slow it down, wash knits inside out on a "
                 "cold, gentle cycle or by hand, skip the dryer, and rest sweaters between wears, since friction is "
                 "what causes pilling."]},

    {"id": "fashion.care.knits",
     "any": ["wool sweater*", "wool jumper*", "wool", "cashmere", "merino", "knitwear", "knits", "sweater",
             "sweaters", "jumper", "jumpers", "cardigan", "cardigans"],
     "also": [["wash*", "hand wash*", "laundry", "launder*", "dry clean*", "clean*", "care for", "take care",
               "look after", "dry it", "drying", "fold", "hang", "hanging"]],
     "not": ["shrunk", "shrank", "unshrink", "stretch it back", "pilling", "pills", "bobbles", "moth*", "store*",
             "storing", "knit a", "knitting", "crochet*", "steel wool", "dog", "cat", "sheep", "rug", "carpet*",
             "blanket*", "socks",
             # A wool coat, suit or blazer is brushed and dry cleaned, not hand-washed (care_items.py).
             "coat", "coats", "overcoat*", "peacoat*", "jacket*", "blazer*", "suit", "suits", "trousers", "pants"],
     "answers": ["Hand-wash wool and cashmere in cool water with a wool or gentle detergent, swish for a few minutes "
                 "without rubbing, and press out the water without wringing. Roll it in a towel to soak up the rest "
                 "and dry it flat in its shape, away from heat. Most knits only need washing every few wears; fold "
                 "them rather than hanging so they don't stretch."]},

    {"id": "fashion.care.unshrink",
     "any": ["shrunk", "shrank", "unshrink", "shrunken", "stretch it back", "stretch back", "got smaller",
             "too small after"],
     "also": [["sweater*", "jumper*", "shirt*", "t shirt*", "jeans", "dress", "wool", "cashmere", "cotton", "clothes",
               "clothing", "hoodie*", "pants", "top", "wash", "dryer", "laundry", "cardigan*"]],
     "not": ["budget", "economy", "market", "brain", "gums", "tumor", "glacier*"],
     "answers": ["You can often rescue it: soak it for 30 minutes in lukewarm water with a big squirt of hair "
                 "conditioner or baby shampoo, gently squeeze the water out without rinsing, then stretch it back "
                 "into shape a little at a time and dry it flat, weighted or pinned at the edges. It works best on "
                 "wool and cotton."]},

    {"id": "fashion.care.prevent_shrinking",
     "any": ["shrink", "shrinks", "shrinking", "shrinkage"],
     "also": [["clothes", "clothing", "sweater*", "jumper*", "jeans", "shirt*", "t shirt*", "cotton", "wool", "wash*",
               "laundry", "dryer", "dress", "hoodie*", "leggings", "pants", "linen"]],
     "not": ["shrunk", "shrank", "unshrink", "shrink wrap*", "therapist", "violet", "economy", "budget", "tumor",
             "fibroid*", "pores", "brain", "glacier*", "ice", "population", "muscle*", "fat"],
     "answers": ["Heat is the main culprit, so wash in cold water on a gentle cycle and air-dry or tumble on low, "
                 "especially cotton and wool. Hand-wash knits or use the wool cycle, dry sweaters flat, and follow "
                 "the care label; buying pre-shrunk cotton, or a size up in 100% cotton, helps too."]},

    {"id": "fashion.care.storage",
     "any": ["store my winter clothes", "store winter clothes", "storing winter clothes", "store my summer clothes",
             "store summer clothes", "storing summer clothes", "store clothes", "storing clothes", "store my clothes",
             "store sweaters", "store my sweaters", "store coats", "store my coats", "put away winter",
             "put away my winter", "pack away", "seasonal clothes", "off season clothes", "out of season clothes",
             "clothes moths", "moth holes", "moths", "moth", "mothballs", "vacuum bag*", "vacuum seal*"],
     "not": ["garden*", "plant*", "light*", "food", "pantry", "flour", "rice", "kitchen", "cereal", "caterpillar*",
             "butterfl*", "lamp", "porch"],
     "answers": ["Wash or dry-clean everything first, since moths and stains go for body oils and food spots, and make "
                 "sure it's completely dry. Fold knits into breathable cotton bags or lidded bins with cedar blocks "
                 "or lavender sachets, hang coats in cloth garment bags, and keep it all somewhere cool, dry and "
                 "dark, not a damp basement or hot attic. Skip vacuum bags for wool and down, which need to breathe."]},

    {"id": "fashion.care.linen",
     "any": ["linen"],
     "also": [["iron*", "wrinkl*", "creas*", "crumpled", "steam*", "wash*", "dry", "dryer", "shrink*", "care for",
               "take care", "clean*"]],
     "not": ["sheets", "bedding", "duvet*", "pillow*", "tablecloth*", "napkin*", "curtain*", "closet", "cupboard"],
     "weight": 0.1,
     "answers": ["Linen creases easily and a little rumple is part of its charm, so casual linen can skip the iron. For a "
                 "crisp look, iron it while it's still slightly damp on the hot linen setting, or steam it. Wash it in "
                 "cool or warm water on gentle, and line-dry or tumble on low and pull it out damp to limit shrinking "
                 "and creases."]},

    {"id": "fashion.care.smell_fresh",
     "any": ["smell fresh", "smell good", "smell nice", "smell better", "musty", "mildew*", "stinky", "smelly",
             "smells bad", "smell bad", "odor", "odour", "odors", "body odor", "bo smell", "sour smell",
             "stink", "stinks"],
     "also": [["clothes", "clothing", "laundry", "shirts", "shirt", "towels", "wardrobe", "closet", "workout clothes",
               "gym clothes", "jeans", "sweaters", "jacket", "hoodie"]],
     "not": ["shoe*", "sneaker*", "boots", "feet", "foot", "dog*", "cat*", "fridge", "car", "house", "room",
             "carpet*", "breath", "mouth", "armpit*", "deodorant*", "drain*", "dishwasher*", "washing machine",
             "washer", "basement", "mattress*"],
     "answers": ["Use a little less detergent (too much traps odor), add half a cup of white vinegar to the rinse or "
                 "baking soda to the wash for musty or sweaty smells, and dry everything quickly and completely. Wash "
                 "workout clothes soon after wearing, inside out in cool water, and store clothes with some airflow "
                 "and a cedar block or lavender sachet."]},

    {"id": "fashion.care.wrinkles",
     "any": ["wrinkl*", "creased", "creases", "crinkl*", "without an iron", "without ironing", "no iron",
             "do not have an iron", "dewrinkl*", "wrinkly"],
     "also": [["clothes", "clothing", "shirt*", "dress", "dresses", "pants", "trousers", "blouse*", "skirt*",
               "fabric", "linen", "outfit", "suit", "suits", "jacket", "iron"]],
     "not": SKIN + ["pack*", "suitcase", "luggage", "travel*", "trip", "sheets", "bedding", "duvet", "curtain*",
                    "paper", "leather", "tablecloth*"],
     "answers": ["Hang it in the bathroom while you take a hot shower, then smooth it with your hands, or use a "
                 "handheld steamer if you have one. A spritz of water and a firm tug works on cotton, and 10 minutes "
                 "in the dryer with a damp towel or a few ice cubes releases most creases. A hair dryer or flat iron "
                 "handles small spots like collars."]},

    {"id": "fashion.care.ironing",
     "any": ["iron a shirt", "iron my shirt", "iron a dress shirt", "iron shirts", "iron my shirts", "ironing a shirt",
             "ironing shirts", "iron my clothes", "iron clothes", "ironing clothes", "iron trousers", "iron my pants",
             "iron pants", "iron a dress", "iron a blouse", "how to iron", "how do i iron", "how do you iron",
             "iron properly", "ironing tips", "way to iron"],
     "not": ["golf", "iron deficiency", "iron supplement*", "iron rich", "anemi*", "cast iron", "iron man",
             "steel", "metal", "iron age", "curling iron", "flat iron", "hair", "iron out", "ironing out"],
     "answers": ["Iron it slightly damp, on the heat setting for its fabric, in this order: the collar (underside "
                 "first), the cuffs, the sleeves, the shoulder yoke, the back and then the two front panels, working "
                 "around the buttons. Hang it straight away, buttoned at the top, so it doesn't crease again."]},

    {"id": "fashion.care.jeans",
     "any": ["jeans", "denim"],
     "also": [["wash", "washes", "washing", "washed", "launder*", "clean", "cleaning", "in the wash", "between washes"]],
     "not": ["shrink*", "stain*", "fade*", "fading", "bleed*", "grease", "ink", "blood", "oil", "dye", "dyed",
             "stretch*", "hem", "smaller", "tighter", "looser", "dry clean*", "dog", "dogs", "cat", "cats", "pet",
             "pets", "boots", "shoes", "sneakers", "jacket"],
     "answers": ["Every 5 to 10 wears is plenty for most jeans, unless they're stained or smell. Turn them inside out, "
                 "wash in cold water with similar colors, and hang them to dry, which keeps the color and fit; raw "
                 "denim is often left 3 to 6 months before its first wash. In between, air them out or spot-clean."]},

    {"id": "fashion.care.break_in",
     "any": ["break in", "breaking in", "broken in", "break them in", "break these in", "stretch my shoes",
             "stretch shoes", "stretch my boots", "stretch boots", "shoes are too tight", "boots are too tight",
             "new shoes hurt", "new boots hurt", "give me blisters", "giving me blisters"],
     "also": [["shoes", "shoe", "boots", "boot", "heels", "sneakers", "loafers", "oxfords", "doc martens",
               "dr martens", "docs", "flats", "sandals", "birkenstocks", "leather", "clogs"]],
     "not": ["house", "home", "car", "burglar*", "thief", "thieves", "computer", "account", "hack*", "glove*",
             "mitt", "horse"],
     "answers": ["Wear them around the house for an hour or two at a time with thick socks, flexing the toes and "
                 "heels, and build up before a long day out. For leather, a shoe stretcher, or warming tight spots "
                 "with a hair dryer while wearing thick socks, helps them mold to your feet, and blister plasters or "
                 "moleskin on rub points protect you while they soften."]},

    {"id": "fashion.care.shoe_odor",
     "any": ["shoes", "shoe", "sneakers", "trainers", "boots", "insoles", "slippers"],
     "also": [["smell*", "odor*", "odour*", "stink*", "stinky", "funky", "musty", "deodori*"]],
     "not": ["fungus", "athlete* foot", "infection", "doctor", "medical", "dog", "puppy", "cat", "chew*", "closet",
             "room", "car", "house",
             # smelly feet need foot care too (school.health.foot_odor covers feet and shoes)
             "feet smell", "smelly feet", "foot odor", "foot odour", "feet stink", "stinky feet", "sweaty feet"],
     "answers": ["Sprinkle baking soda inside and leave it overnight, then shake it out; dryer sheets or cedar shoe "
                 "trees also absorb odor. Let each pair dry for a full day between wears, wash or replace the "
                 "insoles, wear moisture-wicking socks, and put washable sneakers through a cold, gentle wash. A "
                 "spray of rubbing alcohol kills the bacteria behind the smell."]},

    {"id": "fashion.care.sweat_stains",
     "any": ["sweat stain*", "yellow stain*", "armpit stain*", "pit stain*", "deodorant stain*", "deodorant mark*",
             "underarm stain*", "yellow armpit*", "yellow pit*", "collar stain*", "ring around the collar",
             "deodorant streak*", "yellow underarm*", "sweat marks"],
     "answers": ["On white shirts, scrub in a paste of baking soda, hydrogen peroxide and a little dish soap with an "
                 "old toothbrush, leave it for an hour, then wash in cool water, and skip the dryer until the stain "
                 "is gone. For colors, use white vinegar or an enzyme stain remover instead. Letting deodorant dry "
                 "fully before you dress helps prevent new stains."]},

    {"id": "fashion.care.down_jacket",
     "any": ["down jacket*", "puffer jacket*", "puffer coat*", "puffer", "puffers", "down coat*", "parka*",
             "down vest*", "puffy jacket*", "puffy coat*"],
     "also": [["wash*", "clean*", "dry it", "drying", "dryer", "laundry", "launder*", "fluff*", "clumped", "clumps",
               "clumpy"]],
     "answers": ["Most down jackets wash well at home: zip it up, use a front-loading machine on a gentle, cold "
                 "cycle with a down detergent, and rinse twice. Then tumble dry on low with two or three clean "
                 "tennis or dryer balls for a couple of hours, until no clumps are left, so the down fluffs back up."]},

    {"id": "fashion.care.fading",
     "any": ["fading", "faded", "fade", "fades", "from fading", "keep black clothes black", "keep blacks black",
             "keep my black", "losing color", "losing their color", "lose their color", "bleeding color*",
             "colors bleed*", "color bleed*", "dye bleed*"],
     "also": [["clothes", "clothing", "black", "jeans", "shirt*", "t shirt*", "dark*", "laundry", "wash*", "colors",
               "colours", "leggings", "pants", "dress*"]],
     "not": ["hair", "tattoo*", "photo*", "picture*", "paint*", "furniture", "sofa", "couch", "teeth", "tooth",
             "memory", "memories", "tan", "bruise*", "scar*", "signal", "music", "song", "light*", "screen",
             "car", "flag", "curtain*", "wallpaper", "ink"],
     "answers": ["Wash darks inside out in cold water with a detergent for dark colors, on a short, gentle cycle, and "
                 "line-dry them out of direct sun, since heat, friction and sunlight fade dye. Wash new, bright or "
                 "dark pieces separately the first few times, and a color-catcher sheet stops dye from bleeding onto "
                 "the rest of the load."]},

    {"id": "fashion.care.whites",
     "any": ["keep whites white", "keep my whites white", "keep white clothes white", "whites white", "dingy",
             "grey whites", "gray whites", "whites gray", "whites grey", "whites look", "whiten my clothes",
             "whiten clothes", "brighten whites", "brighten my whites", "white clothes yellow", "white shirts yellow",
             "white shirt yellow", "whites yellow", "yellowed whites", "white clothes white", "white shirts white",
             "white shirt white", "make whites", "get whites"],
     "not": ["teeth", "tooth", "sneakers", "shoes", "trainers", "soles", "grout", "tile*", "bathtub", "sink",
             "car", "paint*", "eyes"],
     "also": [["white", "whites", "shirt", "shirts", "clothes", "clothing", "laundry", "socks", "tees", "t shirts",
               "t shirt", "blouse", "blouses", "towels", "sheets", "uniform", "uniforms", "sneakers"]],
     "weight": 0.15,  # "make ... white" also fits school.colors.mixing (0.67)
     "answers": ["Wash whites on their own in warm water (hot for sturdy cotton), with half a cup of baking soda or an "
                 "oxygen bleach like OxiClean added to the drum, and don't overload the machine. Soak dingy pieces "
                 "for a few hours in oxygen bleach first, use less fabric softener, and dry them in the sun, which "
                 "brightens them naturally."]},

    {"id": "fashion.care.lint",
     "any": ["lint", "pet hair", "dog hair", "cat hair", "fuzz", "fluff", "pilled fluff"],
     "also": [["clothes", "clothing", "black pants", "sweater*", "coat", "jacket", "shirt*", "pants", "trousers",
               "suit", "dress", "leggings", "outfit", "off my", "laundry", "fabric"]],
     "not": ["dryer vent", "lint trap", "lint filter", "fire", "sofa", "couch", "carpet*", "furniture", "car",
             "vacuum*", "grooming", "shedding", "shed", "brush my dog", "brush my cat", "belly button", "bed",
             "bedding", "rug*"],
     "answers": ["A sticky lint roller is the quickest fix, and a damp rubber glove or a slightly wet sponge swiped "
                 "over the fabric pulls off pet hair well. Before washing, tumble clothes for 10 minutes on no heat "
                 "with a dryer sheet or wool balls to loosen hair, and wash darks inside out with similar fabrics so "
                 "they pick up less lint."]},

    {"id": "fashion.care.zipper",
     "any": ["zipper", "zippers", "zip"],
     "also": [["stuck", "jammed", "broke", "broken", "split*", "separat*", "came off", "fell off", "fix", "fixing",
               "repair*", "will not", "does not", "keeps", "snag*", "caught"]],
     "not": ["tent", "sleeping bag", "luggage", "suitcase", "file", "files", "zip file*", "zip code*", "zip line*",
             "zipline*", "zip tie*", "ziploc*", "zip it", "compress*"],
     "answers": ["Rub the teeth around the stuck spot with a graphite pencil, a bar of soap, lip balm or a little "
                 "candle wax, then wiggle the slider gently instead of yanking it. If the zipper splits open behind "
                 "the slider, squeeze the slider's sides very slightly with pliers so it grips again; a missing tooth "
                 "or torn tape needs a tailor or a new zip."]},

    {"id": "fashion.care.waterproofing",
     "any": ["waterproof my boots", "waterproof boots", "waterproof my shoes", "waterproof shoes", "waterproofing spray",
             "waterproof spray", "make my boots waterproof", "make my shoes waterproof", "waterproof my jacket",
             "reproof", "rewaterproof", "water repellent", "waterproofing my", "waterproof leather"],
     "not": SHOPPING + ["phone", "watch", "tent", "deck", "basement", "roof", "wood", "camera", "mascara"],
     "answers": ["Clean and dry them first, then work a wax or cream like Nikwax or Sno-Seal into leather boots, "
                 "paying attention to the seams, or use a waterproofing spray on suede, fabric and mesh, two light "
                 "coats from about 15 cm away. Let them dry overnight and reapply every few months, or when water "
                 "stops beading on the surface."]},

    {"id": "fashion.care.cap",
     "any": ["wash a hat", "wash my hat", "clean a hat", "clean my hat", "wash a cap", "wash my cap", "clean a cap",
             "clean my cap", "baseball cap", "baseball caps", "baseball hat", "baseball hats", "ball cap",
             "wash hats", "clean hats"],
     "also": [["wash*", "clean*", "sweat*", "stain*", "dirty"]],
     "answers": ["Hand-wash it in a sink of cool water with a little gentle detergent, scrubbing the sweatband and "
                 "stains with a soft toothbrush, then rinse and let it air-dry on a rounded shape like a rolled towel "
                 "so it keeps its form. Skip the dryer, and spot-clean wool felt hats or caps with cardboard brims "
                 "instead of soaking them."]},

    {"id": "fashion.care.silk",
     "any": ["silk"],
     "also": [["wash*", "clean*", "care", "caring", "iron*", "stain*", "dry it", "drying", "hand wash*", "launder*",
               "look after", "take care"]],
     "not": ["pillowcase*", "sheets", "silk road", "silkworm*", "spider*", "corn", "tofu", "flower*", "plant*",
             "paint*", "tie", "ties", "necktie*"],  # a silk tie is steamed and spot-cleaned, not washed (care_items.py)
     "answers": ["Hand-wash silk in cool water with a little silk or gentle detergent, swish it for a couple of "
                 "minutes, and rinse with a splash of white vinegar to restore its shine. Roll it in a towel and hang "
                 "or lay it flat to dry out of the sun, iron it inside out on low while slightly damp, and dry-clean "
                 "anything labeled dry clean only."]},

    {"id": "fashion.care.dry_cleaning",
     "any": ["dry clean*", "dry cleaner*"],
     "also": [["how often", "should i", "do i need", "can i wash", "at home", "worth it", "really need", "only",
               "instead", "without"]],
     "not": ["business", "open a", "start a", "price*", "cost*", "near me", "nearby", "hours", "open"],
     "answers": [
         "Suits, coats and dry-clean-only wool, silk or structured pieces only need dry cleaning two to four times a "
         "year, or after a stain, since the chemicals wear fabric out. In between, brush and air them, steam out "
         "wrinkles and spot-clean. Many knits and silks labeled 'dry clean' rather than 'dry clean only' can be "
         "hand-washed in cool water instead."]},

    {"id": "fashion.care.hand_wash",
     "any": ["hand wash clothes", "hand wash my clothes", "handwash clothes", "wash clothes by hand",
             "wash my clothes by hand", "washing clothes by hand", "hand washing clothes", "hand wash delicates",
             "hand wash a", "hand wash my", "hand wash things", "wash by hand"],
     "not": ["dishes", "car", "baby bottles", "hands", "pots", "pans"],
     "answers": ["Fill a sink with cool or lukewarm water and a small squirt of gentle detergent, submerge the clothes, "
                 "swish them for a few minutes and let them soak for 15 to 30 minutes. Drain, rinse in clean water "
                 "until no suds are left, press the water out without wringing, then roll each piece in a towel and "
                 "dry it flat or on a hanger."]},
]
