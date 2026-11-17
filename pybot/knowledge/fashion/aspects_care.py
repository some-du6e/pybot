"""Fashion care and dress-code aspects the general entries miss: washing so clothes don't fade, shrink
or pill (the single-problem entries step aside when the ask is how to wash), water spots on leather
and suede, how long a dress should be for a dress code, stylish winter accessories, and what a
celebrity line is best known for. (Replacing running shoes belongs to the sports module's
running.maintenance row.)
"""

from ._shared import has_phrase

_WASH = {
    "jeans": "Wash denim as rarely as you can, every five to ten wears, and spot-clean in between. When you do, "
             "flip the jeans inside out, use cold water, the delicate setting and a detergent for dark colors, then "
             "line-dry them: dryer heat is the main thing that shrinks denim and strips its dye.",
    "fleece": "Pills come from rubbing, so cut the friction: flip it inside out, wash it cool on the delicate "
              "setting with other soft clothes rather than towels or denim, and use little or no softener. Let it "
              "air-dry or tumble on low, and use a fabric shaver on any pills that still appear.",
    "knit": "Hand-wash it or use the wool program with cool water and a wool detergent, then press the water out "
            "in a rolled towel instead of wringing and lay it flat to dry. Heat and agitation are what shrink and "
            "pill knits, so keep them out of the dryer and wash them only every few wears.",
    "stretch": "Flip them inside out and use a cool, gentle wash, ideally in a mesh bag, with no fabric softener, "
               "then hang them up: heat breaks down the spandex that keeps them snug and opaque.",
    "general": "Heat and friction are what fade, shrink and pill clothes, so flip them inside out, wash cool on the "
               "delicate setting with similar fabrics, and line-dry rather than tumble. Washing less often and "
               "using a detergent made for darks or delicates helps too.",
}
_WASH_WORDS = [
    ("jeans", ["jeans", "denim"]),
    ("fleece", ["hoodie", "hoodies", "sweatshirt", "sweatshirts", "fleece", "joggers", "sweatpants"]),
    ("knit", ["sweater", "sweaters", "jumper", "jumpers", "cardigan", "cardigans", "knit", "knits", "wool",
              "cashmere", "merino"]),
    ("stretch", ["leggings", "activewear", "yoga pants", "gym clothes", "workout clothes", "sports bra*"]),
]


def _wash(turn, ctx):
    for key, words in _WASH_WORDS:
        if has_phrase(turn, words):
            return _WASH[key]
    return _WASH["general"]


_LENGTH = [
    (["black tie optional"],
     "Black tie optional means a floor-length gown is welcome but not required: an elegant cocktail dress, a "
     "dressy midi or chic evening separates in a rich fabric like satin, silk or velvet are just as correct. Go "
     "long if you'd like to match the most formal guests."),
    (["black tie", "white tie"],
     "Black tie usually means floor-length: an evening gown, or at the least a very elegant midi in a rich fabric "
     "like satin or velvet. Save knee-length cocktail dresses for cocktail or black-tie-optional invitations."),
    (["daytime", "afternoon", "day time", "morning", "brunch", "lunch", "day wedding", "garden party", "outdoor"],
     "For a daytime event, knee-length or midi is right, even when the invitation says cocktail; save floor-length "
     "for evening and black tie. Lighter fabrics and colors, like crepe, cotton-silk, florals or pastels, suit the "
     "afternoon better than sequins or velvet."),
    (["cocktail"],
     "Cocktail dresses sit at the knee or just below it, or go to midi length; a floor-length gown is too formal "
     "and a very short mini too casual. A dressy jumpsuit works too."),
    (["semi formal", "semiformal"],
     "Semi-formal means knee-length to midi: a cocktail dress, a dressy midi or smart separates. Floor-length is "
     "usually too much unless it's a formal evening event."),
    (["formal", "gala", "evening"],
     "Formal evening events call for a floor-length gown or a very elegant midi; knee-length works only for "
     "semi-formal and cocktail dress codes."),
]
_LENGTH_DEFAULT = ("Knee-length to midi works for most dressy events: cocktail, semi-formal and daytime weddings. "
                   "Floor-length gowns are for black tie and formal evening events, and minis suit parties and "
                   "nights out.")


def _length(turn, ctx):
    for words, text in _LENGTH:
        if has_phrase(turn, words):
            return text
    return _LENGTH_DEFAULT


_SPOTS_SUEDE = ("Let it dry naturally away from heat, then brush the nap with a suede brush. If marks stay, dab the "
                "whole panel evenly with a damp cloth so it dries one shade, let it dry and brush again, or rub them "
                "with a suede eraser, then finish with a suede protector spray.")
_SPOTS_LEATHER = ("Dampen the whole marked panel evenly with a barely damp cloth, seam to seam, so it dries one "
                  "shade instead of leaving rings, then let it air-dry away from heat, stuffed with paper to hold its "
                  "shape. Once it's dry, rub in a little leather conditioner; a protector spray helps it shed rain.")


_WET = ["water spot*", "water stain*", "water mark*", "watermark*", "rain spot*", "rain stain*", "rain mark*",
        "got wet", "caught in the rain", "got rained on", "soaked", "wet"]


def _spots(turn, ctx):
    return _SPOTS_SUEDE if has_phrase(turn, ["suede", "nubuck"]) else _SPOTS_LEATHER


_CELEB = [
    (["savage x fenty", "savage fenty"],
     "Savage X Fenty, Rihanna's lingerie line, is loved for its lace bra-and-panty sets, bodysuits, robes and "
     "loungewear in a wide size range; a matching set or a satin robe makes an easy gift."),
    (["fenty beauty"],
     "Fenty Beauty's best sellers are the Pro Filt'r foundation, the Gloss Bomb lip gloss and the Killawatt "
     "highlighter; Gloss Bomb is the classic gift because it suits almost everyone."),
    (["skims"],
     "Skims, Kim Kardashian's label, made its name with shapewear and sculpting bodysuits, and its best sellers "
     "include the stretchy Fits Everybody collection, Cozy Knit loungewear and the ribbed Soft Lounge dresses. "
     "Loungewear is the safest gift, since the sizing is forgiving."),
    (["good american"],
     "Good American, Khloé Kardashian's brand, is best known for its Good Legs and Good Waist jeans in a wide range "
     "of sizes, plus its bodysuits, activewear and swimwear."),
    (["rare beauty"],
     "Rare Beauty, Selena Gomez's line, is best known for its Soft Pinch liquid blush, plus the Positive Light "
     "highlighter and the Kind Words lipsticks and liners."),
    (["rhode"],
     "Rhode, Hailey Bieber's skincare line, is best known for its Peptide Lip Treatment and the Peptide Glazing "
     "Fluid, along with the phone case that holds a lip tint."),
    (["kylie cosmetics"],
     "Kylie Cosmetics is best known for its Lip Kits, a matte liquid lipstick with a matching liner, plus its "
     "glosses and pressed-powder blushes."),
    (["yeezy", "yeezys"],
     "Yeezy was best known for the Adidas Yeezy Boost 350 and 700 sneakers and the Yeezy Slides. Adidas ended the "
     "partnership in 2022, so most pairs now sell through resale sites like StockX and GOAT."),
    (["victoria beckham"],
     "Victoria Beckham's label is known for polished tailoring, like wide-leg trousers and sharp blazers, and "
     "fitted midi dresses; her VB Body knitwear and beauty range are the more affordable ways in."),
]


def _celeb(turn, ctx):
    for words, text in _CELEB:
        if has_phrase(turn, words):
            return text
    return _CELEB[2][1]


_CELEB_NAMES = [w for words, _ in _CELEB for w in words]

ENTRIES = [
    {"id": "fashion.aspect.wash_to_keep",
     "any": ["fade", "fades", "faded", "fading", "shrink", "shrinks", "shrinking", "shrank", "shrunk", "pilling",
             "pills", "bobbling", "bobbles", "looking new", "look new", "looks new", "stays soft", "stay soft",
             "keep their shape", "keep its shape", "losing shape", "lose their shape", "baggy", "stretched out",
             "stretch out"],
     "also": [["wash", "washes", "washed", "washing", "how should i be washing", "laundry", "launder*", "dryer",
               "tumble dry*", "in the wash", "every wash", "after washing"]],
     "not": ["hair", "tattoo*", "paint", "tan", "sheets", "towels", "car", "deck", "fence", "dog", "cat",
             "medicine", "medication", "vitamin*"],
     "weight": 0.1,
     "answers": [_wash]},

    {"id": "fashion.aspect.dress_length",
     "any": ["how long should my dress", "how long should the dress", "how long should a dress", "dress length",
             "length of my dress", "length of the dress", "hemline", "hem length", "knee length", "floor length",
             "full length", "floor length gown", "full length gown", "long gown", "midi", "maxi", "mini dress",
             "short dress", "long dress", "gown"],
     "also": [["cocktail", "semi formal", "semiformal", "black tie", "black tie optional", "white tie", "formal",
               "daytime", "afternoon", "day wedding", "evening", "gala", "dress code", "invitation", "invite",
               "wedding"]],
     "not": ["prom", "graduation", "bride", "bridesmaid*", "my wedding dress", "wedding dress shopping",
             "kids", "daughter", "flower girl"],
     "weight": 0.2,
     "answers": [_length]},

    {"id": "fashion.aspect.water_spots_leather",
     "any": _WET,
     "also": [["leather", "suede", "nubuck"],
              # the ask is often only "How can I clean it?" or "Can I save them?"
              _WET + ["clean", "cleaning", "clean it", "fix", "fixing", "get rid of", "get them out", "get it out",
                      "remove", "removing", "save", "rescue", "ruin*", "restore", "treat", "dry", "drying"]],
     "not": ["couch", "sofa", "car seat*", "seats", "chair", "furniture", "steering", "dog", "dogs", "puppy", "cat",
             "collar", "leash", "harness", "saddle", "horse", "car", "notebook", "book", "journal", "phone case"],
     "weight": 0.1,
     "answers": [_spots]},

    {"id": "fashion.aspect.winter_accessories",
     "any": ["accessories", "accessory", "accessorize", "accessorise", "accessorizing"],
     "also": [["winter", "cold weather", "chilly", "cold", "freezing", "snow", "snowy"]],
     "not": ["car", "phone", "camera", "kitchen", "bathroom", "home", "dog", "dogs", "cat", "pet", "pets",
             "christmas tree", "bike", "bicycle", "ski gear", "laptop", "console", "gaming"],
     "weight": 0.15,
     "answers": ["A big wool or cashmere scarf, worn as a blanket wrap or looped, a ribbed beanie or wool beret, "
                 "and leather gloves lined with wool or cashmere look polished and keep you warm. Add leather or "
                 "suede ankle boots, and keep it all in one color family, like camel, grey or cream, for the most "
                 "put-together look."]},

    {"id": "fashion.aspect.celebrity_line",
     "any": _CELEB_NAMES,
     "also": [["popular", "best", "bestseller*", "best seller*", "most loved", "favorite*", "favourite*", "gift",
               "gifts", "present", "birthday", "buy", "get her", "get him", "worth it", "known for", "famous for",
               "recommend*", "items", "pieces", "products", "line", "brand"]],
     "not": ["rhode island", "stock", "shares", "lawsuit", "controversy", "net worth"],
     "weight": 0.1,
     "answers": [_celeb]},
]
