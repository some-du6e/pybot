"""Fit and proportion: how a suit, dress shirt, T-shirt, jeans or trousers should fit, bra size,
measuring yourself for online orders, sizing up or down, dressing for a body shape, looking
taller or slimmer, where tall and plus-size people shop, what a tailor can fix and how shoes
should fit.

"Fit" is a busy word ("fit in my carry-on", "get fit", "a good fit for the job"), so entries that
use it also need a garment and leave out packing and exercise words.
"""

from ._shared import WEAR, has

FIT = ["fit", "fits", "fitting", "fitted", "too big", "too small", "too tight", "too loose", "too long",
       "too short", "baggy", "how long should", "how tight should", "how loose should"]
NOT_FIT = ["fit in", "fit into", "fit through", "fitness", "get fit", "keep fit", "stay fit", "pack*", "suitcase",
           "luggage", "carry on", "anymore", "any more", "lose weight", "weight loss", "gym", "workout*", "exercise*",
           "where can i buy", "where to buy", "budget", "job", "role", "team"]
SUIT_WORDS = ["swimsuit*", "bathing suit*", "wetsuit*", "lawsuit*", "suit up", "suits me", "suit me", "suit my",
              "suit your", "follow suit", "space suit*", "tracksuit*", "jumpsuit*", "rent*"]


def _trousers(turn, ctx):
    if has(turn, ["jeans", "denim"]):
        return ("Jeans should sit at your waist without a belt and without gaping at the back, hug your seat without "
                "sagging or squeezing, and let you sit and crouch comfortably; you should just about pinch an inch of "
                "fabric at the thigh. The hem should touch the top of your shoe with a slight break, or skim the ankle "
                "for cropped styles, and most denim stretches a little with wear.")
    return ("Trousers should sit at your waist without a belt, lie flat across the front with no pulling at the "
            "pockets, and drape cleanly over your seat. The hem should just touch the top of your shoes with a slight "
            "break, or end right at the shoe with no break for slim, modern cuts, while cropped styles skim the ankle "
            "bone. A tailor can hem and take in the waist cheaply.")


_SHAPES = [
    (["pear", "pear shaped", "pear shape", "wide hips", "big hips", "wider hips", "thick thighs", "big thighs",
      "bottom heavy"],
     "To balance wider hips, draw the eye up with brighter or detailed tops, boat or square necklines and "
     "structured shoulders, and keep the lower half darker and simpler. A-line skirts and dresses, wide-leg or "
     "bootcut trousers and fit-and-flare shapes skim the hips nicely."),
    (["apple", "apple shaped", "apple shape", "big belly", "belly", "tummy", "midsection", "middle", "stomach"],
     "To flatter a fuller middle, go for V-necks, wrap and empire-waist dresses and fluid fabrics that skim rather "
     "than cling, with open, structured jackets that create a long vertical line. Straight or bootcut trousers with "
     "a flat front and a mid to high rise balance your shape, and show off your legs and arms."),
    (["hourglass", "curvy", "curves"],
     "Highlight your waist: wrap dresses, belted coats and dresses, high-waisted trousers and pencil skirts follow "
     "your curves, and fitted or stretchy fabrics work better than boxy ones. Keep necklines like V-necks and "
     "sweetheart cuts simple, and avoid shapeless, oversized pieces that hide your waist."),
    (["inverted triangle", "broad shoulders", "wide shoulders", "big shoulders", "top heavy"],
     "Balance broad shoulders by adding volume below the waist with A-line or full skirts, wide-leg or flared "
     "trousers and bolder prints on the bottom half, and keep tops simple with V-necks or scoop necks. Raglan "
     "sleeves and halter necks soften the shoulder line."),
    (["big bust", "large bust", "big chest", "large chest", "busty", "big boobs", "large breasts", "big breasts"],
     "Choose V-necks, scoop necks and wrap tops over high necklines, wear a well-fitted supportive bra, and pick tops "
     "that are tailored or belted at the waist so they don't tent from the bust. Skip busy details or pockets on the "
     "chest, and buy shirts to fit your bust, then have the waist taken in."),
    (["rectangle", "straight figure", "straight body", "athletic build", "athletic body", "boyish", "no curves",
      "no waist", "slim build", "skinny"],
     "To add curves, define your waist with belts, peplum tops and wrap dresses, and add volume at the shoulders or "
     "hips with ruffles, full skirts or wide-leg trousers. Layers and textures add shape too, while straight fits and "
     "shift dresses suit a sleek, modern look."),
]
_SHAPE_DEFAULT = ("Dress to balance your proportions and highlight what you like: put color, prints and details where "
                  "you want attention and keep the areas you'd rather downplay darker and simpler. Defining your waist "
                  "flatters most shapes, and fit matters most of all, so have key pieces tailored.")


def _shape(turn, ctx):
    for words, text in _SHAPES:
        for w in words:
            if (" " + w + " ") in turn.padded:
                return text
    return _SHAPE_DEFAULT


_FACES = [
    (["round face", "round faced", "face is round", "chubby face", "full face"],
     "Angular frames balance a round face: rectangular, square and wayfarer styles, or browline and geometric frames, "
     "add definition, while small round frames make it look rounder. Frames slightly wider than your face work best."),
    (["square face", "square faced", "face is square", "strong jaw", "square jaw", "angular face"],
     "Round, oval and aviator frames soften a square face and strong jaw, as do rimless or thin metal frames and cat-eye "
     "styles; skip boxy, sharply angular frames."),
    (["oval face", "oval faced", "face is oval"],
     "Lucky you: an oval face suits almost any frame, so go bold with wide wayfarers, oversized squares, aviators or "
     "geometric shapes, keeping the frame about as wide as the widest part of your face."),
    (["heart shaped face", "heart shape face", "heart face", "pointed chin", "wide forehead"],
     "Balance a heart-shaped face with frames that are wider at the bottom or light on top: aviators, round or oval "
     "frames, rimless styles and soft cat-eyes, and avoid heavy, top-heavy brows."),
    (["long face", "oblong face", "rectangular face", "narrow face", "face is long"],
     "Tall, deep frames shorten a long face: oversized squares, round frames and aviators, or styles with decorative "
     "temples and a low bridge that add width. Skip small, narrow frames."),
    (["diamond face", "diamond shaped face", "high cheekbones"],
     "Cat-eye, oval and rimless frames suit a diamond face with high cheekbones, as do browline frames that add width "
     "at the brow; avoid narrow frames that sit at cheekbone level."),
]
_FACE_DEFAULT = ("Pick frames that contrast with your face shape: angular frames for round faces, round or aviator "
                 "frames for square ones, bottom-heavy or rimless frames for heart shapes, and tall frames for long "
                 "faces. Oval faces suit almost anything, and the frame should be about as wide as your face.")


def _face(turn, ctx):
    for words, text in _FACES:
        for w in words:
            if (" " + w + " ") in turn.padded:
                return text
    return _FACE_DEFAULT


def _coat_fit(turn, ctx):
    if has(turn, ["leather", "denim", "jean", "bomber", "bombers"]):
        return ("A leather, denim or bomber jacket should be snug but not tight: shoulder seams at the edge of your "
                "shoulders, sleeves ending at the wrist bone, and a hem at the top of your hips or waistband. Leather "
                "softens and stretches a little, so size for a close fit over a tee or thin knit.")
    return ("A winter coat should close easily over a sweater or blazer without pulling at the buttons, with shoulders "
            "at or just past your own, sleeves covering your shirt cuffs to the base of your thumb, and room to raise "
            "and cross your arms. Hip to knee length keeps you warmest.")


ENTRIES = [
    {"id": "fashion.fit.suit",
     "any": ["suit", "suits", "blazer", "blazers", "suit jacket*", "sport coat*", "sports coat*"],
     "also": [FIT + ["sleeve length", "jacket length", "shoulders"]],
     "not": NOT_FIT + SUIT_WORDS + ["buy*", "cost*", "price*", "color*", "colour*", "tie", "ties", "shoes",
                                    "occasion", "wedding", "funeral", "interview"],
     "answers": ["The shoulder seams should end where your shoulders do, with no dents or overhang, and the buttoned "
                 "jacket should lie flat without pulling into an X. Sleeves should show about half an inch of shirt "
                 "cuff, the jacket should cover your seat, and the trousers should sit at the waist with little or no "
                 "break at the shoe. A tailor can fix sleeves, waist and hems, but not shoulders."]},

    {"id": "fashion.fit.dress_shirt",
     "any": ["dress shirt*", "button down*", "button up*", "shirt", "shirts", "oxford shirt*", "collared shirt*"],
     "also": [FIT + ["collar size", "neck size", "sleeve length"]],
     "not": NOT_FIT + ["suit", "suits", "blazer", "t shirt*", "tshirt*", "tee", "tees", "tie", "ties", "color*",
                       "colour*"],
     "answers": ["The collar should close with room for one or two fingers, the shoulder seam should sit at the edge of "
                 "your shoulder, and the cuffs should reach the base of your thumb, showing about half an inch past a "
                 "jacket sleeve. The body shouldn't billow or pull at the buttons, and the hem should stay tucked when "
                 "you raise your arms."]},

    {"id": "fashion.fit.t_shirt",
     "any": ["t shirt", "t shirts", "tshirt*", "tee", "tees"],
     "also": [FIT],
     "not": NOT_FIT + ["golf", "tee time", "print*", "design*"],
     "answers": ["The shoulder seam should sit right on your shoulder bone, the sleeves should end around mid-bicep and "
                 "hug lightly, and the hem should land around the middle of your fly, covering your waistband without "
                 "reaching past your hips. It should skim your chest and stomach without clinging or billowing."]},

    {"id": "fashion.fit.trousers",
     "any": ["jeans", "pants", "trousers", "chinos", "slacks", "khakis"],
     "also": [FIT + ["fit properly", "fit right", "fit well", "break", "length", "inseam", "hem"]],
     "not": NOT_FIT + ["suit", "suits", "where", "buy*", "brand*", "shoes", "color*", "colour*", "wash*", "ski",
                       "snow", "hiking", "potty", "diaper*", "toddler*", "baby", "kids", "son", "daughter", "tall"],
     "answers": [_trousers]},

    {"id": "fashion.fit.bra",
     "any": ["bra size", "bra sizes", "bra fit*", "right bra", "measure for a bra", "measure myself for a bra",
             "bra measurement*", "bra that fits", "bra fitting", "fitted for a bra", "my bra size", "cup size",
             "band size", "bra too tight", "bra is too tight", "sports bra size", "bra sizing", "bra size chart"],
     "answers": ["Measure snugly around your ribcage just under your bust for the band size, rounding to the nearest "
                 "inch, then loosely around the fullest part of your bust: each inch of difference is one cup size "
                 "(1 is A, 2 is B, 3 is C, 4 is D). The band should sit level and snug on the loosest hook, the "
                 "center should lie flat, and the cups shouldn't gap or spill. Many lingerie stores fit you for free."]},

    {"id": "fashion.fit.measure",
     "any": ["my size", "right size", "clothing size*", "clothes size*", "measure myself", "take my measurements",
             "my measurements", "size chart*", "sizing chart*", "sizes run", "runs small", "runs large",
             "run small", "run large", "true to size", "what size", "which size", "correct size"],
     "also": [["clothes", "clothing", "shirt*", "dress", "dresses", "jeans", "pants", "jacket*", "coat*", "online",
               "order*", "buy*", "shop*", "brand*", "top", "tops", "trousers", "sweater*", "fit"]],
     "not": ["ring", "rings", "shoe", "shoes", "sneakers", "boots", "bra", "tv", "screen", "monitor", "bike*",
             "frame", "mattress*", "bed", "rug*", "pizza", "dog", "cat", "crate", "tank", "font", "file", "photo*",
             "picture*", "image*", "paper", "suitcase", "luggage", "carry on", "baby", "diaper*", "between sizes",
             "size up", "size down", "helmet*", "glove*", "wetsuit*", "ski*"],
     "answers": ["Measure your chest or bust, waist, hips and inseam with a soft tape over light clothing, then compare "
                 "them with each brand's own size chart rather than your usual size, since sizing varies a lot. Read "
                 "reviews for 'runs small' or 'runs large', and check the return policy before you order."]},

    {"id": "fashion.fit.between_sizes",
     "any": ["between sizes", "in between sizes", "size up or down", "size up or size down", "should i size up",
             "should i size down", "go up a size", "go down a size", "order a size up", "order a size down",
             "a size bigger", "a size smaller", "size up for", "size down for", "do i size up", "do i size down"],
     "not": ["ring", "rings", "tv", "house", "apartment", "car", "bike*", "dog", "cat", "crate", "company",
             "business", "team"],
     "answers": ["Size up for fitted, non-stretch pieces like jeans, jackets, button-down shirts and shoes, especially "
                 "if you'll layer or want room to move, and size down for stretchy knits, leggings and things that "
                 "loosen with wear, like raw denim and leather. Taking clothes in is easier than letting them out, "
                 "so up is the safer bet."]},

    {"id": "fashion.fit.body_shape",
     "any": ["body type", "body types", "body shape", "body shapes", "my shape", "my figure", "pear shaped",
             "pear shape", "apple shaped", "apple shape", "hourglass", "rectangle shape*", "athletic build",
             "inverted triangle", "wide hips", "big hips", "broad shoulders", "big bust", "large bust", "big belly",
             "short torso", "long torso", "thick thighs", "flatter my", "flattering for", "what flatters",
             "flatters me", "dress for my", "my build", "my frame", "curvy figure", "busty", "no waist"],
     "also": [WEAR + ["style*", "flatter*", "look good", "outfit*", "cut", "cuts", "silhouette*", "wear", "tops",
                      "dresses", "pants", "trousers"]],
     "not": ["dog*", "cat*", "horse*", "car", "cars", "bike*", "mattress*", "workout*", "exercise*", "diet*",
             "lose weight", "weight loss", "gym", "train*", "eat", "eating", "yoga"] + ["figure skat*"],
     "answers": [_shape]},

    {"id": "fashion.fit.look_taller",
     "any": ["look taller", "appear taller", "seem taller", "look tall", "look less short", "elongate*",
             "lengthen my legs", "look longer", "longer legs", "look leggier", "short guy", "short guys", "short men",
             "short man", "short women", "short woman", "i am short", "petite", "short legs", "under 5 6",
             "5 foot", "five foot", "5 feet"],
     "also": [WEAR + ["style*", "look", "wear", "outfit*", "fashion", "brands"]],
     "not": ["hair", "posture", "grow", "growth", "height increase", "surgery", "kids", "child", "children",
             "son", "daughter", "dog", "cat", "short story", "short term", "brand*", "store*", "shops", "short on",
             "short of", "short notice"],
     "answers": ["Wear one color head to toe, or close tones, for one long line, and match your shoes to your trousers "
                 "or tights. High-rise trousers, slim straight legs with no break, V-necks, vertical stripes and "
                 "shorter, well-fitted jackets all lengthen you, and pointed shoes or a slight heel add height. Avoid "
                 "oversized pieces that swamp your frame."]},

    {"id": "fashion.fit.look_slimmer",
     "any": ["look slimmer", "look thinner", "slimming", "look skinnier", "look smaller", "hide my belly",
             "hide my stomach", "hide my tummy", "hide belly fat", "hide my weight", "look less fat", "look slim",
             "look less heavy", "camouflage my", "hide my love handles", "hide my double chin"],
     "also": [WEAR + ["style*", "look", "colors", "color", "wear", "outfit*", "fashion"]],
     "not": ["diet*", "exercise*", "workout*", "lose weight", "losing weight", "weight loss", "eat", "eating", "gym",
             "photo*", "picture*", "camera", "room", "car", "website"],
     "answers": ["Fit matters most: clothes that skim your body look slimmer than tight or baggy ones. Dark or one-color "
                 "outfits, V-necks, vertical lines like a long open cardigan or blazer, structured fabrics, high-rise "
                 "trousers with a straight or bootcut leg, and wrap or empire-waist dresses all create a longer, "
                 "leaner line. Save bold prints for the parts you want to show off."]},

    {"id": "fashion.fit.tall",
     "any": ["tall guy", "tall guys", "tall men", "tall man", "tall women", "tall woman", "tall girl", "tall girls",
             "i am tall", "6 foot", "6 feet", "six foot", "long legs", "long arms", "long inseam", "pants long enough",
             "trousers long enough", "jeans long enough", "sleeves long enough", "shirts long enough", "tall sizes",
             "tall sizing", "tall fit", "tall clothing", "clothes for tall", "clothing for tall", "big and tall",
             "always too short", "are always short", "never long enough", "not long enough", "6 1", "6 2", "6 3",
             "6 4", "6 5", "6 6", "6 7", "6 8"],
     "also": [WEAR + ["pants", "trousers", "sleeves", "brand*", "store*", "shop*", "fit", "find", "jeans", "shirts"]],
     "weight": 0.1,  # a height or "jeans long enough" outranks the generic where-to-shop list
     "not": ["look taller", "grow taller", "basketball", "bed", "desk", "chair", "car", "bike*", "plant*", "tree*",
             "dog", "cat", "short guy", "petite"],
     "answers": ["Look for tall ranges: men can try ASOS Tall, Gap and Old Navy Tall, J.Crew Tall, Banana Republic, "
                 "Bonobos, American Tall and Uniqlo's longer inseams online, and women Long Tall Sally, ASOS Tall, "
                 "Gap Tall and Abercrombie long lengths. Filter for 34 to 38 inch inseams and long sleeves, and buy "
                 "long, since a tailor can shorten but rarely lengthen."]},

    {"id": "fashion.fit.plus_size",
     "any": ["plus size*", "plus sized", "curvy women", "curvy girl*", "bigger sizes", "larger sizes",
             "extended sizes", "extended sizing", "big men", "big guys", "bigger guys", "larger women",
             "bigger women", "size 18", "size 20", "size 22", "size 24"],
     "also": [WEAR + ["brand*", "store*", "shop*", "find", "fit", "fits", "style*", "fashion", "tips", "advice",
                      "jeans", "dresses", "swimsuit*"]],
     "not": ["model*", "dog", "cat", "pizza", "tv", "bed", "mattress*"],
     "answers": ["Brands cut for plus sizes fit better than sized-up straight ranges: try Torrid, Eloquii, Universal "
                 "Standard, ASOS Curve, Lane Bryant, Old Navy and Good American, and for men DXL and the big and tall "
                 "ranges at Target, Amazon and Jos. A. Bank. Wrap dresses, high-waisted trousers, structured jackets "
                 "and V-necks flatter most figures, and a tailor can perfect the fit."]},

    {"id": "fashion.fit.tailor",
     "any": ["tailor", "tailors", "tailoring", "tailored", "alteration*", "altered", "alter my", "alter a",
             "hem my", "hemmed", "hemming", "take in", "taken in", "let out"],
     "also": [WEAR + ["pants", "trousers", "sleeves", "dress", "waist", "hem", "fix", "worth", "can a", "should i",
                      "how much"]],
     "not": ["resume", "cv", "cover letter", "tailored to", "tailor it to", "tailor my answer*", "tailor the",
             "lesson*", "workout*", "plan*", "message", "pitch", "content", "ads", "breath", "air", "dog", "cat",
             "stray", "deep breath", "class", "classes", "course", "courses", "high school", "college"],
     "answers": ["A good tailor can hem trousers and sleeves, take in or let out the waist and seat, slim trouser legs, "
                 "nip in a jacket's waist and shorten a dress or skirt, usually for $15 to $40 a job. Shoulders, jacket "
                 "length and anything that needs more fabric than the seams allow are hard or impossible to change, so "
                 "buy for the shoulders and tailor the rest."]},

    {"id": "fashion.fit.shoes",
     "any": ["shoes", "shoe", "boots", "sneakers", "heels", "loafers", "shoe size", "shoe sizes"],
     "also": [["fit", "fits", "fitting", "too big", "too small", "too tight", "too loose", "half size", "size",
               "sizes", "toe room", "at the toe", "toe box", "toes", "room at the front",
               "heel slip*", "slip off", "slipping off", "pinch*", "snug"]],
     "not": ["baby", "toddler", "kids", "child", "son", "daughter", "dog", "horse", "go with", "goes with", "match*",
             "wear with", "clean*", "wash*", "smell*", "break in", "breaking in", "stretch*", "brand*", "closet",
             "rack", "storage", "store", "suitcase", "luggage", "pack*", "fit in", "fit into"],
     "answers": ["Leave about a thumb's width (around 1 cm) between your longest toe and the front of the shoe, with "
                 "room to wiggle your toes, a heel that doesn't slip and no pinching across the widest part of your "
                 "foot. Shop in the afternoon, when feet are largest, in the socks you'll wear, and fit the bigger "
                 "foot; insoles or heel grips fix shoes that are slightly big."]},

    {"id": "fashion.fit.face_shape",
     "any": ["face shape", "my face", "round face", "square face", "oval face", "heart shaped face", "heart face",
             "long face", "oblong face", "diamond face", "narrow face", "chubby face", "strong jaw", "face type",
             "shape of my face"],
     "also": [["glasses", "sunglasses", "frames", "frame", "eyeglasses", "specs", "spectacles", "eyewear", "shades"]],
     "not": ["hair*", "beard*", "makeup", "contour*", "haircut*", "mask*", "sunscreen", "acne", "skin"],
     "answers": [_face]},

    {"id": "fashion.fit.coat",
     "any": ["coat", "coats", "overcoat*", "parka*", "puffer*", "peacoat*", "trench coat*", "leather jacket*",
             "denim jacket*", "jean jacket*", "bomber*", "winter jacket*", "rain jacket*"],
     "also": [["fit", "fits", "fitting", "too big", "too small", "too tight", "size up", "sizing", "what size",
               "how big", "should it be", "too long", "too short", "sleeve length", "sleeves"]],
     "not": ["fur", "dog*", "cat*", "paint*", "kid*", "child*", "baby", "toddler*", "closet", "storage", "zip*",
             "button* fell", "wash*", "clean*"],
     "answers": [_coat_fit]},

    {"id": "fashion.fit.maternity",
     "any": ["maternity", "pregnant", "pregnancy", "baby bump", "growing bump", "my bump", "bump is growing",
             "belly is growing", "growing belly", "expecting a baby", "while expecting"],
     "also": [WEAR + ["what to buy", "what should i buy", "fit", "fits", "bump", "wardrobe", "jeans", "leggings",
                      "dresses"]],
     "not": ["food", "eat*", "exercise*", "workout*", "doctor", "symptom*", "nausea", "test", "vitamin*", "sleep*",
             "travel*", "fly*", "photos", "photo shoot*", "pain", "safe to", "is it safe"],
     "answers": ["Stretchy basics carry you furthest: maternity jeans or leggings with a belly panel, a few longer tees "
                 "and tanks, wrap and empire-waist dresses, open cardigans and a comfortable, supportive bra. Many "
                 "stretchy regular dresses work too, so buy as you grow, borrow from friends or shop second-hand; Old "
                 "Navy, H&M Mama, ASOS Maternity and Seraphine are popular."]},
]
