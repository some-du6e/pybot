"""What to look for when buying a personal care product: "What should I look for in a sunscreen?",
"How do I choose a good toothbrush?", "Running out of conditioner, any tips for picking a new one?".
One entry; the answer is the row for the product the ask clause names, else the first product in the
message (the ask often points back: "...what should I look for when buying a new one?").

Using, applying or making a product is not a buying ask and stays out, as do pet, baby and carpet
shampoos. Household appliances have their own buying cells (modules/home_things.py).
"""

# (phrases naming the product, the answer). Checked in order, so narrower names come first.
ROWS = [
    (["dry shampoo"],
     "Pick a dry shampoo for your hair color: tinted ones for dark hair don't leave a white cast, and a fine "
     "aerosol spray is easier to blend than a powder. Look for rice or tapioca starch to soak up oil, and skip "
     "heavy fragrance if your scalp is sensitive."),
    (["shampoo", "shampoos"],
     "Pick a shampoo for your hair and scalp type: a gentle, sulfate-free one for dry, curly or color-treated hair, "
     "a clarifying or volumizing one for oily or fine hair, and one with zinc pyrithione or ketoconazole, like Head "
     "& Shoulders or Nizoral, for dandruff. A short ingredient list without heavy fragrance is kinder to a "
     "sensitive scalp, and a pricier bottle isn't necessarily better."),
    (["conditioner", "conditioners"],
     "Match conditioner to your hair: a lightweight, volumizing one for fine or oily hair, and a richer, moisturizing "
     "one with oils or shea butter for dry, thick, curly or color-treated hair. Silicones add shine but can build "
     "up, and whichever you choose, put it on the lengths and ends rather than the scalp."),
    (["sunscreen", "sunscreens", "sunblock", "sun cream", "suntan lotion", "sun lotion", "spf"],
     "Look for broad-spectrum protection, which covers UVA and UVB, with SPF 30 or higher, and water resistance (40 "
     "or 80 minutes) for swimming or sweating. Mineral sunscreens with zinc oxide or titanium dioxide suit "
     "sensitive skin, and a light, non-comedogenic lotion is best for daily use on your face."),
    (["moisturizer", "moisturizers", "moisturiser", "moisturisers", "face cream", "lotion", "lotions", "body lotion"],
     "Choose by skin type: a light, oil-free gel or lotion labeled non-comedogenic for oily or acne-prone skin, and a "
     "richer cream with ceramides, hyaluronic acid or glycerin for dry skin. Fragrance-free is safest for sensitive "
     "skin, and a daytime one with SPF 30 saves a step."),
    (["face wash", "face washes", "facial cleanser", "cleanser", "cleansers", "facial wash"],
     "Pick a gentle cleanser for your skin type: a foaming or gel one with salicylic acid for oily or acne-prone "
     "skin, and a creamy, hydrating one for dry or sensitive skin, ideally fragrance-free. Your face should feel "
     "clean but not tight afterward; if it does, the cleanser is too harsh."),
    (["body wash", "body washes", "shower gel", "bar soap", "soap"],
     "For dry or sensitive skin, choose a mild, fragrance-free body wash or a moisturizing bar, like Dove or "
     "Cetaphil, with glycerin, ceramides or shea butter. Skip harsh antibacterial soaps for everyday use, and a "
     "salicylic acid wash helps if you get body acne."),
    (["toothpaste", "toothpastes"],
     "Pick a fluoride toothpaste with the ADA Seal of Acceptance; that matters more than any other claim on the "
     "tube. Choose a sensitivity formula with potassium nitrate, like Sensodyne, if cold drinks hurt, and treat "
     "whitening or tartar-control versions as optional extras."),
    (["electric toothbrush", "electric toothbrushes", "toothbrush", "toothbrushes"],
     "Get a soft-bristled toothbrush with a head small enough to reach your back teeth, since hard bristles wear down "
     "enamel and gums. An electric one with a two-minute timer and a pressure sensor, like an Oral-B or Sonicare, "
     "cleans a bit better, and replace the brush or head every three months."),
    (["mouthwash", "mouthwashes", "mouth wash"],
     "Pick a mouthwash for the job: one with fluoride to strengthen enamel and fight cavities, or an antiseptic one "
     "with cetylpyridinium chloride or essential oils, like Listerine, for plaque and bad breath. Alcohol-free "
     "versions don't sting or dry your mouth, and look for the ADA Seal."),
    (["deodorant", "deodorants", "antiperspirant", "antiperspirants"],
     "First decide whether you want an antiperspirant, whose aluminum cuts sweat, or a deodorant, which only stops "
     "odor. For sensitive skin, look for fragrance-free and baking-soda-free formulas, and if you sweat heavily, a "
     "clinical-strength antiperspirant put on at night works best."),
    (["electric shaver", "electric shavers", "electric razor", "electric razors", "razor", "razors"],
     "A multi-blade cartridge razor with a pivoting head and a lubricating strip is easiest for most people, while a "
     "safety razor costs less per shave and is kinder to sensitive or bump-prone skin. An electric shaver is "
     "quickest if you shave daily, and fresh blades every 5 to 10 shaves prevent nicks and irritation."),
    (["hair dryer", "hair dryers", "hairdryer", "hairdryers", "blow dryer", "blow dryers"],
     "Look for about 1,800 watts or more, at least two heat and speed settings and a cool-shot button. Ceramic or "
     "ionic models dry faster with less frizz and heat damage, and a concentrator nozzle helps with sleek styles "
     "while a diffuser suits curls."),
]

PRODUCTS = [p for phrases, _ in ROWS for p in phrases]

# A guidance ask, before the purchase.
CHOOSE_ASK = ["look for", "looking for in", "looking for when", "what to consider", "things to consider",
              "should i consider", "consider when", "choose", "choosing", "pick", "picking", "select", "selecting",
              "shopping for", "when buying", "when i buy", "when you buy", "before buying", "before i buy",
              "buying a", "buying new", "buying the", "buying some", "buy a", "buy new", "buy the", "buy some",
              "what kind of", "which kind of", "what type of", "which type of", "find a good", "find the right",
              "a good one", "the right one", "key things", "important things", "features"]

NOT = ["how do i use", "how to use", "how often", "how much", "how many", "make my own", "homemade", "diy", "recipe*",
       "dog", "dogs", "cat", "cats", "pet", "pets", "puppy", "kitten", "horse", "baby", "babies", "carpet*", "rug",
       "rugs", "upholster*", "car", "cars", "shampooer", "apply", "applying", "reapply", "expire*", "expired",
       "sell", "selling", "my business", "store to buy", "where to buy", "where can i buy", "where do i buy",
       "cheapest place", "brand name", "pharmacist told", "prescri*",
       # Other senses of a product word: the house, the car, the garden, the laundry.
       "air conditioner*", "air conditioning", "ac unit*", "leather conditioner", "fabric conditioner",
       "soil", "pool", "dish*", "laundry", "detergent*", "floor*", "window*", "cleaning", "clean my",
       "clean the", "soap making", "make soap"]


def _first(text, rows):
    padded = " " + text + " "
    for phrases, answer in rows:
        if any((" " + p + " ") in padded for p in phrases):
            return answer
    return None


def choose_product(turn, ctx):
    return _first(turn.focus or "", ROWS) or _first(turn.text, ROWS)


ENTRIES = [
    {"id": "shop.personal_care.choose",
     "any": PRODUCTS,
     "also": [CHOOSE_ASK],
     "not": NOT,
     "answers": [choose_product],
     "ask": ""},
]
