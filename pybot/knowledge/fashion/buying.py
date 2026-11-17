"""Buying one item: "I'm looking for a new X. What color should I get? / What material is best? /
How much should I spend? / What should I look for?". Three aspect entries (color, material,
budget) answer for the item the message names; buying guides cover items shopping.py has none
for (sneakers, sweaters, dresses, dress shoes, belts, T-shirts, heels, sandals, eyeglasses).

Items are checked in order, so "dress shoes" comes before "dress" and "leather jacket" before
"jacket". Each aspect entry triggers only on the words of items it has an answer for, so its
answer function always finds one. Lists of popular styles or brands stay with the examples rows
(LIST_ASK in `not`).
"""

from ._shared import DECOR, has_phrase
from .shopping import LIST_ASK, LOOK

ITEMS = [
    ("dress_shoes", ["dress shoes", "dress shoe", "oxfords", "oxford shoes", "derbies", "derby shoes", "brogues"]),
    ("sneakers", ["sneakers", "sneaker", "trainers", "tennis shoes"]),
    ("boots", ["boots", "boot", "ankle boots", "chelsea boots"]),
    ("heels", ["heels", "pumps", "high heels", "stilettos"]),
    ("sandals", ["sandals", "sandal", "slides"]),
    ("leather_jacket", ["leather jacket", "leather jackets", "biker jacket", "moto jacket"]),
    ("winter_coat", ["winter coat", "winter coats", "coat", "coats", "parka", "parkas", "puffer", "puffer jacket",
                     "overcoat", "wool coat", "down jacket", "winter jacket"]),
    ("blazer", ["blazer", "blazers", "sport coat", "sports coat"]),
    ("suit", ["suit", "suits"]),
    ("jeans", ["jeans", "jean", "denim", "pair of jeans"]),
    ("sweater", ["sweater", "sweaters", "cardigan", "cardigans", "jumper", "knitwear", "pullover"]),
    ("tshirt", ["t shirt", "t shirts", "tee", "tees", "tshirt", "tshirts"]),
    ("dress", ["dress", "dresses", "gown", "gowns"]),
    ("handbag", ["handbag", "handbags", "purse", "purses", "tote", "totes", "tote bag", "crossbody", "bag", "bags"]),
    ("watch", ["watch", "watches", "wristwatch", "timepiece"]),
    ("sunglasses", ["sunglasses", "sunnies", "shades"]),
    ("eyeglasses", ["glasses", "eyeglasses", "frames", "spectacles"]),
    ("belt", ["belt", "belts"]),
]
_WORDS = dict(ITEMS)


def _item(turn, keys):
    for key, words in ITEMS:
        if key in keys and has_phrase(turn, words):
            return key
    return ""


def _words(table):
    return [w for key, words in ITEMS if key in table for w in words]


def _aspect(table):
    def answer(turn, ctx):
        return table.get(_item(turn, table), "")
    return answer


COLOR = {
    "jeans": "A dark indigo wash is the most versatile: it dresses up with a blazer and down with sneakers. Add a "
             "mid-blue for weekends and black jeans for evenings; light washes are fun for summer but look the most "
             "casual.",
    "handbag": "Black is the most versatile bag color, with tan or cognac a close second that looks softer with denim "
               "and summer clothes. Navy, burgundy, olive or gray make great second bags, and save bright colors for a "
               "small bag or clutch.",
    "sneakers": "White leather sneakers go with almost everything, from jeans to dresses and casual suits, and black "
                "is the low-maintenance alternative. Gray, beige or a retro colorway works well as a second pair.",
    "boots": "Dark brown is the most versatile boot color, working with jeans, chinos and most colors, while black "
             "suits dark outfits and dressier looks. Tan or a lighter brown suede is great for casual fall outfits.",
    "watch": "A steel case with a black, white or blue dial goes with everything. Wear it on a steel bracelet for "
             "versatility, or a brown or black leather strap matched to your shoes for dressier looks; gold suits warm "
             "skin tones and evening wear.",
    "suit": "Start with navy or charcoal gray: they suit interviews, weddings, funerals and the office and pair with "
            "almost any shirt and tie. Medium gray is the next pick, and save black for evenings and tan or light blue "
            "for summer.",
    "winter_coat": "Camel, navy, charcoal and black are the most versatile coat colors: they go over everything and hide "
                   "wear. Camel looks the most elegant, black is easiest with dark outfits, and a bright coat makes a "
                   "fun second one.",
    "dress": "For one dress that does everything, choose black, navy or a deep jewel tone like emerald or burgundy. "
             "For daytime and summer, soft pastels, florals or blue work well, and skip white or ivory if it's for a "
             "wedding.",
    "sweater": "Navy, gray, cream and camel are the most versatile sweater colors, since they go with jeans, chinos and "
               "every coat. Add a richer shade like forest green, burgundy or rust once you have the basics.",
    "sunglasses": "Black or tortoiseshell frames suit almost every face and outfit. Gray lenses keep colors true, brown "
                  "or amber lenses boost contrast for driving, and mirrored lenses are mostly a style choice.",
    "belt": "Get one black and one dark brown leather belt first, matched to your shoes, then a tan or cognac one for "
            "casual outfits. Keep the buckle in the same metal as your watch.",
    "dress_shoes": "Dark brown is the most versatile dress shoe color, working with navy, gray and brown suits, while "
                   "black is a must for black or charcoal suits and formal evenings. Burgundy or oxblood makes a sharp "
                   "third pair.",
    "tshirt": "White, gray, navy and black tees are the core of any wardrobe; add olive, cream or a soft pastel for "
              "variety once you have those.",
    "heels": "Nude (a shade close to your skin tone) and black are the most versatile heel colors, since they go with "
             "everything and lengthen the leg. Metallic gold or silver is great for evenings and weddings.",
    "leather_jacket": "Black is the classic leather jacket color and goes with everything; dark brown or cognac looks "
                      "softer and more vintage, and suede in tan is a casual alternative.",
    "blazer": "Navy is the most versatile blazer color, going with jeans, chinos and gray trousers, followed by charcoal "
              "and black; camel or tan is a great second blazer for spring and fall.",
}

MATERIAL = {
    "jeans": "Look for mostly cotton denim of about 12 to 14 oz: 100% cotton holds its shape and ages well, and 1 to 2% "
             "elastane adds comfort and stretch. Skip high-stretch blends with lots of polyester, which bag out at the "
             "knees.",
    "sweater": "Merino wool is the best all-rounder: soft, warm, breathable and often machine-washable on a wool cycle. "
               "Cashmere is softer and warmer but pills and costs more, lambswool is cozy and durable, cotton suits "
               "spring, and mostly acrylic sweaters pill and trap sweat.",
    "suit": "Choose 100% wool, ideally a worsted wool of about 9 to 11 oz, which breathes, drapes well and resists "
            "wrinkles year-round. Go for lighter tropical wool, linen or cotton in summer and flannel or tweed in "
            "winter, and skip polyester, which looks shiny and traps heat.",
    "winter_coat": "Down with a fill power of 600 or more is the warmest for its weight, and synthetic fill like "
                   "PrimaLoft stays warm when wet. For wool coats, look for at least 70% wool, and pick a windproof, "
                   "water-resistant shell for snow and rain.",
    "dress": "Cotton, linen and viscose are breathable for summer and daytime, jersey is comfortable and forgiving, and "
             "silk, satin or crepe drape beautifully for evenings and weddings. Check that lighter fabrics are lined, "
             "and avoid thin, clingy polyester.",
    "sneakers": "Full-grain leather sneakers last longest and wipe clean easily, suede looks softer but needs care, and "
                "canvas is light and cheap but wears out sooner. Knit uppers are the most breathable for walking all "
                "day.",
    "boots": "Full-grain leather is the most durable and can be waterproofed, while suede is softer but needs a protector "
             "spray. A Goodyear-welted sole can be replaced, and rubber lug soles grip best in rain and snow.",
    "handbag": "Full-grain or top-grain leather is the most durable and ages well, pebbled leather hides scratches, and "
               "saffiano is stiff and scratch-resistant. Canvas and nylon are light and affordable for travel; check "
               "the stitching and hardware too.",
    "tshirt": "Look for 100% cotton, ideally long-staple Supima or Pima, or a cotton-modal blend for a softer drape. "
              "Heavier tees of 180 gsm or more hold their shape; save thin polyester tees for sport.",
    "watch": "A stainless steel case is durable and easy to care for, titanium is lighter but pricier, and sapphire "
             "crystal resists scratches far better than mineral glass. Steel bracelets last longest, leather straps "
             "look dressier, and rubber or nylon suit sport and water.",
    "belt": "Choose full-grain leather, which lasts for years and ages well, over 'genuine' or bonded leather, which "
            "cracks, and pick a solid brass or steel buckle that won't peel.",
    "dress_shoes": "Full-grain calf leather with Goodyear welting is the gold standard: it lasts for years and can be "
                   "resoled. Suede suits casual looks, and avoid corrected-grain or bonded leather, which creases and "
                   "cracks.",
    "sunglasses": "Polycarbonate lenses are light and shatter-resistant, the best everyday and sports choice, while glass "
                  "lenses are the clearest and most scratch-resistant but heavier. Acetate frames are sturdy and come "
                  "in rich colors, and titanium or steel frames are light and thin.",
    "leather_jacket": "Lambskin is the softest and lightest, cowhide the toughest, and goatskin sits between. Full-grain "
                      "leather ages best, so skip 'genuine' or bonded leather, which peels.",
}

PRICE = {
    "jeans": "Around $50 to $120 buys well-made jeans that last, like Levi's, Madewell or Uniqlo's selvedge pairs, and "
             "$150 to $250 gets premium denim like AGOLDE, A.P.C. or Japanese raw selvedge. Below $30, the fabric thins "
             "and the stretch gives out fast.",
    "watch": "A great first watch costs $100 to $300, like a Seiko, Citizen or Orient automatic or a Timex or Casio "
             "quartz. $400 to $1,500 buys Swiss quality from Tissot, Hamilton or Longines, and luxury like Omega or "
             "Rolex starts around $5,000.",
    "suit": "Plan on $300 to $800 for a good off-the-rack wool suit from Suitsupply, J.Crew or Spier & Mackay, plus $50 "
            "to $150 for tailoring, which matters more than the label. Made-to-measure starts around $500 to $1,000.",
    "winter_coat": "A warm, well-made coat usually costs $150 to $400 from brands like Uniqlo, Columbia, L.L.Bean or "
                   "Patagonia, while premium down like Canada Goose runs $1,000 and up. Spend more if you face real "
                   "cold, since a good coat lasts many winters.",
    "boots": "Expect $150 to $400 for leather boots that last years and can be resoled, like Thursday, Blundstone, Dr. "
             "Martens or Red Wing; under $100 usually means glued soles and leather that cracks sooner.",
    "handbag": "A quality leather everyday bag costs about $150 to $500, from brands like Coach, Longchamp, Polene or "
               "Madewell, and designer bags start around $1,500. Pay for full-grain leather, solid hardware and even "
               "stitching rather than a logo.",
    "sneakers": "$60 to $150 covers most quality sneakers from Nike, Adidas, New Balance or Veja, while minimal leather "
                "pairs like Common Projects run $300 or more. Running shoes cost $100 to $160 and should be replaced "
                "every 500 to 800 km.",
    "sunglasses": "Even $20 sunglasses protect your eyes if they're labeled UV400 or 100% UV protection; $100 to $250 "
                  "buys better lenses, polarization and sturdier frames from Ray-Ban, Oakley or Costa.",
    "sweater": "$50 to $150 buys a good merino or cashmere sweater: Uniqlo merino around $40, Quince cashmere around $50 "
               "to $100, and J.Crew or Naadam a little more. Cheap acrylic sweaters pill within a season.",
    "dress": "$50 to $200 covers most everyday and wedding-guest dresses from shops like & Other Stories, Reformation or "
             "J.Crew. For a one-off formal event, renting from Rent the Runway costs a fraction of buying.",
    "dress_shoes": "$150 to $400 buys Goodyear-welted leather dress shoes that can be resoled, like Allen Edmonds, Loake, "
                   "Meermin or Beckett Simonon; cheaper glued shoes rarely last more than a couple of years of regular "
                   "wear.",
    "belt": "$40 to $100 buys a full-grain leather belt that lasts for years, from brands like Tanner Goods, Allen "
            "Edmonds or Levi's, while cheap 'genuine leather' belts tend to crack within a year or two.",
    "leather_jacket": "$300 to $800 buys a quality full-grain leather jacket from AllSaints, Schott or Wilsons, while "
                      "under $200 usually means thin or bonded leather. Good faux leather costs $50 to $150.",
}

GUIDE = {
    "sneakers": "Fit first: a thumb's width of room at the toe, a heel that doesn't slip and enough width that nothing "
                "pinches. Then check the materials (full-grain leather or a sturdy knit), a cushioned, removable insole "
                "and stitched rather than only glued soles; white leather is the most versatile everyday pick.",
    "sweater": "Check the label first: merino, cashmere or lambswool beat acrylic for warmth and wear. Then look for a "
               "dense knit that springs back when you stretch it, neat linked seams, ribbed cuffs and hem that hold "
               "their shape, and a fit that skims the body without pulling across the chest.",
    "dress": "Start with the occasion and the fit: it should sit right at the shoulders and bust and let you sit and "
             "walk comfortably. Check that the fabric isn't see-through or clingy, that lighter dresses are lined, and "
             "that the length suits the event; a simple shape in a solid color is the easiest to restyle.",
    "dress_shoes": "Look for full-grain leather, a Goodyear-welted or Blake-stitched sole that can be resoled, and a "
                   "snug heel with room to wiggle your toes. Black or dark brown oxfords are the most versatile first "
                   "pair, and buy in the afternoon, when feet are largest.",
    "belt": "Choose full-grain leather about 3 to 3.5 cm (1.25 to 1.5 inches) wide for dress trousers, a bit wider for "
            "jeans, and size up one or two from your waist size so it closes on the middle hole. Match its color and "
            "finish to your shoes.",
    "tshirt": "Look for 100% cotton or a cotton blend in a medium weight that isn't see-through, a collar that lies flat "
              "and springs back, and straight side seams. It should fit at the shoulders and end around the middle of "
              "your fly; pre-shrunk cotton keeps its size.",
    "heels": "Comfort comes from a block or mid heel (5 to 7 cm, or 2 to 3 inches), a cushioned insole, a toe box that "
             "doesn't pinch and a heel that sits under your heel bone. Leather uppers mold to your feet, and shop "
             "late in the day so they fit when your feet are largest.",
    "sandals": "Look for arch support and a contoured or cushioned footbed, like Birkenstock or Teva, adjustable straps "
               "that don't rub, and a grippy rubber sole. Leather straps soften with wear, and your heel shouldn't hang "
               "over the back edge.",
    "eyeglasses": "Pick frames about as wide as your face, with the top line near your brows and lenses centered on your "
                  "eyes, in a shape that contrasts your face shape. Ask for anti-reflective coating, and check they sit "
                  "comfortably on your nose and ears without pinching.",
}

COLOR_Q = ["what color", "what colors", "which color", "which colors", "what colour", "which colour",
           "color should i", "colour should i", "best color", "most versatile color", "color to get", "color to buy",
           "what shade", "which shade", "color is best", "colors are best", "color would", "color goes with most"]
MATERIAL_Q = ["what material", "which material", "best material", "material is best", "materials are best",
              "what fabric", "which fabric", "best fabric", "fabric is best", "made of", "what kind of leather",
              "which leather", "what type of leather", "what wool", "which wool", "type of material",
              "kind of material", "what materials", "fabrics are best"]
PRICE_Q = ["how much should i spend", "how much to spend", "how much should i pay", "how much should i budget",
           "how much is a good", "how much does a good", "how much do good", "how much for a good",
           "worth spending", "price range", "how expensive", "how much money", "budget for", "spend on",
           "how much do i need to spend", "how much do you need to spend", "reasonable price", "good price"]
ASKS = LOOK + ["what should i consider", "should i consider", "what do i need to know", "what should i know",
               "any tips", "any advice", "tips", "advice", "help me choose", "help me pick", "what matters",
               "how do i choose"]
# Recommendation asks ("can you recommend some sandals?") want named options: the examples rows.
# "What colors are popular this season?" is a trend ask (pybot/trends/), not a buying one.
TREND = LIST_ASK + ["this season", "this year", "right now", "lately", "these days", "in fashion", "fashionable",
                    "trendy", "trending", "in season", "this fall", "this spring", "this summer", "this winter"]
NOT_ITEM = ["laptop", "gym bag", "trash bag*", "garbage bag*", "sleeping bag*", "tea bag*", "paper bag*", "bag of",
            "bags of", "bean bag*", "punching bag*", "diaper bag*", "lawsuit*", "swimsuit*", "jumpsuit*", "wetsuit*",
            "tracksuit*", "car boot*", "boot camp", "reboot", "to watch", "watch the", "watch a", "watch my",
            "watch out", "movie*", "show*", "tv", "wine glass*", "picture frame*", "bed frame*", "dog", "cat",
            "hair", "paint*", "stain*", "clean*", "wash*", "repair*"] + DECOR


def _guide(key):
    words = _WORDS[key]
    return {"id": "fashion.buy.guide_" + key, "any": words, "also": [ASKS],
            "not": NOT_ITEM + LIST_ASK + COLOR_Q + MATERIAL_Q + PRICE_Q + ["wear with", "go with", "goes with",
                                                                         "wedding", "funeral", "interview*", "prom",
                                                                         "running", "hiking", "basketball"],
            "answers": [GUIDE[key]]}


ENTRIES = [
    {"id": "fashion.buy.color",
     "any": _words(COLOR),
     "also": [COLOR_Q],
     "not": NOT_ITEM + TREND + ["go with", "goes with", "match", "matches", "pair with", "wear with", "wedding",
                                "funeral", "interview*", "prom", "skin tone", "undertone", "hair color"],
     "weight": 0.15,
     "answers": [_aspect(COLOR)]},

    {"id": "fashion.buy.material",
     "any": _words(MATERIAL),
     "also": [MATERIAL_Q],
     "not": NOT_ITEM + TREND + ["hot", "summer", "heat", "humid", "cold", "winter weather", "sweat", "sweaty",
                                "sweating", "sleep", "sleeping", "pajama*"],
     "weight": 0.15,
     "answers": [_aspect(MATERIAL)]},

    {"id": "fashion.buy.budget",
     "any": _words(PRICE),
     "also": [PRICE_Q],
     "not": NOT_ITEM + TREND + ["rent*", "tailor*", "alter*", "repair*", "resell*", "sell*", "worth now",
                                "insurance"],
     "weight": 0.15,
     "answers": [_aspect(PRICE)]},
] + [_guide(key) for key in sorted(GUIDE)]
