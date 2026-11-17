"""Accessories: starting with jewelry, layering necklaces, rings and bracelets, statement pieces,
men's accessories, accessorizing an outfit, a watch for a suit, pocket squares, tie length and
width, and hats for a face shape. "Popular X" lists of each item are rows in
pybot/knowledge/lists/fashion.py; tie colors and knots are in styling.py.
"""

from ._shared import has, has_phrase

MEN = ["men", "man", "mens", "men's", "guy", "guys", "male", "gentleman", "gentlemen", "husband", "boyfriend",
       "dad", "father"]
NOT_GADGETS = ["phone*", "car", "cars", "computer*", "laptop*", "camera*", "kitchen*", "gaming", "console*",
               "bike", "bikes", "bicycle*", "gift*", "present*", "room", "rooms", "home", "house", "apartment",
               "desk", "decor*", "christmas tree", "aquarium", "tank"]

_MENS = ("The core men's accessories are a good watch (a simple steel or leather-strap one goes with almost "
         "everything), a leather belt that matches your shoes, quality sunglasses and a slim wallet or card holder. "
         "Add a scarf and leather gloves in winter, a tie bar or pocket square with suits, and maybe one ring or "
         "bracelet, but keep it to a few pieces.")


def _layering(turn, ctx):
    if has(turn, ["ring", "rings"]):
        return ("Start with two or three thin bands on one finger, and leave a finger or two bare between stacks so "
                "your hand doesn't look crowded. Mix textures, like a plain band, a twisted one and a small stone, "
                "keep one main metal, and put the chunkiest ring at the base.")
    if has(turn, ["bracelet", "bracelets", "bangle", "bangles", "cuff", "cuffs"]):
        return ("Pair a watch or one statement bangle with two or three thinner pieces, like a chain, a beaded "
                "bracelet and a slim cuff, on the same wrist. Mix textures but keep a shared metal or color, and "
                "leave the other wrist bare or nearly bare.")
    return ("Wear two or three necklaces at different lengths, about 5 cm (2 inches) apart, like a 40 cm (16-inch) "
            "chain, a 45 cm (18-inch) pendant and a 50 cm (20-inch) longer chain. Mix chain textures but keep one "
            "metal, put the most delicate piece shortest, and use a layering clasp to stop tangles.")


def _accessorize(turn, ctx):
    if has(turn, ["scarf", "scarves"]):
        return ("A scarf is the easiest accessory: knot a silk square at the neck with a white tee or blouse, loop a "
                "long scarf once over a coat, tie one on your bag handle, or wear it as a headband. Pick one that "
                "repeats a color from your outfit, or use a printed scarf to bring color to all-black or neutral "
                "clothes.")
    if has(turn, ["dress", "dresses", "gown", "lbd"]):
        return ("Match accessories to the neckline: a pendant or no necklace with a V-neck, statement earrings with "
                "a high or strapless neckline. Add a belt to define the waist, a clutch or small structured bag, and "
                "one metal throughout; with a little black dress, a pop of color in the shoes or bag looks great.")
    if (has(turn, MEN) or has(turn, ["suit", "suits", "tuxedo", "tux"])) and not has(turn, ["women", "woman",
                                                                                           "ladies", "girls"]):
        return _MENS
    return ("Pick one focal point, like statement earrings, a bold bag or a silk scarf, and keep everything else "
            "simple. Repeat one color or metal across your pieces, match your belt to your shoes, and use a belt to "
            "define your waist; a watch, a structured bag and simple gold or silver jewelry lift even jeans and a "
            "tee.")


def _watch(turn, ctx):
    if has(turn, ["suit", "suits", "tuxedo", "tux", "formal", "wedding", "office", "business", "interview",
                  "black tie", "dressy"]) or has_phrase(turn, ["dress watch", "dress watches"]):
        return ("A dress watch suits a suit best: a slim case of about 36 to 40 mm that slides under your shirt "
                "cuff, a simple white, silver or black dial and a leather strap that matches your shoes and belt, or "
                "a plain steel bracelet. Skip chunky sports watches and smartwatches for formal events.")
    return ("Match the watch to the outfit's formality: a slim leather-strap or plain steel dress watch with "
            "tailoring, a steel sports or diver's watch for smart casual, and a canvas, rubber or field watch for "
            "weekends. Match a leather strap to your belt and shoes, and the case metal to your other jewelry.")


_HAT_SHAPES = [
    (["round face", "round faces", "chubby face", "full face", "round shaped face"],
     "Hats with height and angles flatter a round face: a fedora or trilby with a taller crown and an asymmetric "
     "brim, a structured baseball cap, or a slouchy beanie worn back on the head. Skip round crowns and tight, "
     "round beanies that echo your face shape."),
    (["square face", "square faces", "square jaw", "strong jaw", "angular face"],
     "Soft, rounded shapes balance a square face: a fedora with a rounded crown, a floppy wide-brim sun hat, a "
     "cloche or a slouchy beanie, worn slightly tilted. Avoid very angular, flat-topped hats like boaters."),
    (["long face", "long faces", "oblong face", "rectangle face", "rectangular face", "narrow face", "thin face"],
     "A long face looks best in hats that add width, not height: wide-brim sun hats, cloches, bucket hats and "
     "berets worn low on the forehead. Skip tall crowns and hats perched on the back of your head."),
    (["heart face", "heart shaped face", "heart shape face", "triangle face", "pointed chin"],
     "A heart-shaped face suits medium brims that balance a wider forehead: a cloche, a fedora with a mid-width "
     "brim, or a beret worn to one side. Avoid very wide brims, which make the chin look smaller."),
    (["oval face", "oval faces", "oval shaped face"],
     "An oval face suits almost any hat, from fedoras and boaters to baseball caps, berets and wide-brim sun "
     "hats. Just keep the brim no wider than your shoulders."),
]


def _hat(turn, ctx):
    for names, answer in _HAT_SHAPES:
        if has_phrase(turn, names):
            return answer
    return ("Choose a hat that balances your face: fedoras and structured caps add angles to a round face, soft "
            "rounded brims soften a square one, wide brims worn low suit a long face, and an oval face can wear "
            "almost anything. Keep the brim in proportion to your shoulders, and try hats on in a full-length "
            "mirror.")


ENTRIES = [
    {"id": "fashion.accessory.jewelry_start",
     "any": ["jewelry", "jewellery"],
     "also": [["start*", "begin*", "beginner*", "basics", "first pieces", "build*", "new to", "never wear",
               "never wore", "do not wear", "wear more", "everyday", "essential*", "staples"]],
     "not": ["clean*", "polish*", "tarnish*", "storage", "store my", "organiz*", "box", "sell*", "business",
             "make jewelry", "making jewelry", "jewelry making", "design*", "allerg*", "metal*", "mix*", "layer*",
             "stack*", "gift*", "brand*"],
     "answers": ["Start with a few everyday pieces in one metal: small gold or silver hoops or studs, a fine chain "
                 "necklace, and a simple ring or bracelet you can wear daily. Choose solid gold, sterling silver or "
                 "gold vermeil, which don't tarnish or irritate skin, then add one statement piece, like bold "
                 "earrings, for going out."]},

    {"id": "fashion.accessory.layering_jewelry",
     "any": ["layer*", "stack*"],
     "also": [["necklace*", "chain", "chains", "jewelry", "jewellery", "rings", "bracelet*", "bangle*", "pendant*"]],
     "not": ["clothes", "outfit*", "shirt*", "sweater*", "jacket*", "coat*", "cake*", "lasagna*", "food*",
             "hair*", "makeup", "supply chain*", "bike chain*", "chainsaw*", "snow chains", "tires", "ozone"],
     "answers": [_layering]},

    {"id": "fashion.accessory.statement_piece",
     "any": ["statement necklace*", "statement earring*", "statement jewelry", "statement jewellery",
             "bold necklace*", "chunky necklace*", "bib necklace*", "statement ring*"],
     "answers": ["Let the statement piece be the star: wear a bold necklace with a plain, solid top and a simple "
                 "neckline, like a crew neck or strapless top for a bib necklace or a V-neck for a long pendant, "
                 "and keep earrings small or skip them. With statement earrings, skip the necklace and pull your "
                 "hair back."]},

    {"id": "fashion.accessory.mens",
     "any": ["accessor*"],
     "also": [MEN],
     "not": NOT_GADGETS + ["accessory dwelling*", "accessory to"],
     "weight": 0.1,
     "answers": [_MENS]},

    {"id": "fashion.accessory.accessorize",
     "any": ["accessorize*", "accessorise*", "accessorizing", "accessorising"],
     "not": NOT_GADGETS,
     "weight": 0.1,
     "answers": [_accessorize]},

    # "What accessories go with my black dress?", "jewelry to wear with a V-neck dress": what to add to the
    # outfit, not only which colors match it (fashion.style.colors_with).
    {"id": "fashion.accessory.for_outfit",
     "any": ["accessories", "accessory", "jewelry", "jewellery"],
     "also": [["go with", "goes with", "go well with", "goes well with", "go best with", "goes best with",
               "pair with", "pairs with", "pair well with", "pairs well with", "look good with", "looks good with",
               "work with", "works with", "wear with", "to wear with", "match", "matches", "to match", "complement*",
               "finish off"],
              ["dress", "dresses", "gown", "gowns", "lbd", "outfit", "outfits", "suit", "suits", "tuxedo",
               "jumpsuit", "jeans", "top", "blouse", "skirt", "neckline", "v neck", "strapless"]],
     "not": NOT_GADGETS + ["hair accessor*", "bathroom", "dog", "cat"],
     "weight": 0.1,
     "answers": [_accessorize]},

    {"id": "fashion.accessory.watch",
     "any": ["watch", "watches", "wristwatch*", "dress watch*", "timepiece*"],
     "also": [["suit", "suits", "tuxedo", "tux", "formal", "black tie", "wedding", "office", "business",
               "interview", "go with", "goes with", "match", "matches", "pair with", "wear with", "wear a watch",
               "wearing a watch", "outfit*", "dressy", "casual"]],
     "not": ["tv", "movie*", "film*", "show*", "game*", "watch party", "watch the", "watch a", "to watch",
             "watching", "watch it", "watch out", "watch my", "watch your", "neighborhood watch", "battery",
             "strap replacement", "repair*", "fix*", "band size", "brand*", "smartwatch*", "apple watch",
             "fitness", "steps", "sleep"],
     "weight": 0.1,
     "answers": [_watch]},

    {"id": "fashion.accessory.pocket_square",
     "any": ["pocket square*", "pocket handkerchief*", "pocket hanky", "pocket hankie*", "pocket kerchief*"],
     "answers": ["The simplest fold is the flat or TV fold: fold the square into a rectangle the width of your "
                 "breast pocket and let a straight strip, about 1 cm (half an inch), show. For a relaxed look, use "
                 "the puff: pinch the middle, lift it and tuck the corners in. Pick a color that complements your "
                 "tie without matching it exactly; white linen goes with almost any suit."]},

    {"id": "fashion.accessory.tie_length",
     "any": ["tie length", "length of a tie", "length of my tie", "long should a tie", "long should my tie",
             "long should ties", "long should your tie", "tie width", "width of a tie", "width of my tie",
             "wide should a tie", "wide should my tie", "wide should ties", "where should a tie",
             "where should my tie", "where should your tie", "tie too long", "tie too short", "tie is too long",
             "tie is too short", "end of the tie", "end of my tie", "tie hit", "tie hits", "tie end",
             "skinny tie or", "wide tie or", "slim tie or"],
     "answers": ["The tip of your tie should just touch the top or middle of your belt buckle, never stop above the "
                 "waistband or hang below the buckle. For width, match your lapels: about 7 to 9 cm (2.75 to 3.5 "
                 "inches) is classic, slimmer 5 to 6 cm ties suit slim suits and narrow builds, and broad-chested "
                 "men look better in wider ones."]},

    {"id": "fashion.accessory.hat_face_shape",
     "any": ["hat", "hats", "cap", "caps", "beanie*", "fedora*", "sun hat*", "bucket hat*", "beret*", "cloche*"],
     "also": [["face shape", "face shapes", "round face", "square face", "oval face", "long face", "oblong face",
               "heart face", "heart shaped face", "heart shape face", "triangle face", "rectangle face",
               "rectangular face", "narrow face", "thin face", "chubby face", "full face", "angular face",
               "square jaw", "strong jaw", "pointed chin", "my face", "face type", "big face", "small face",
               "big head", "small head", "round shaped face", "oval shaped face"]],
     "not": ["haircut*", "hairstyle*", "glasses", "eyeglasses", "frames", "sunglass*", "makeup", "beard*",
             "hard hat*", "bottle cap*", "contour*"],
     "answers": [_hat]},
]
