"""How often to wash clothes: "How often should I wash my bras?", "Can I wear a hoodie twice before
washing it?", "How many times can you wear pajamas between washes?". One entry; the answer is the row
for the item the ask clause names, else the first item in the message, else the general rule. A
second entry answers whether new or secondhand clothes need a wash before the first wear.

Jeans keep fashion.care.jeans, and bedding, towels and the rest of the house keep the home how-often
tables (home/cleaning.py, home/routines.py), which skip clothes.
"""

# (phrases naming the item, the answer). Checked in order, so narrower names come first: "sports bra"
# before "bra", "bathing suit" before "suit", "dress shirt" before "dress", "workout clothes" and
# "baby clothes" before plain "clothes".
ROWS = [
    (["sports bra", "sports bras"],
     "Wash a sports bra after every workout, since sweat and bacteria build up fast. Use cold water and a mesh bag, "
     "skip fabric softener, and let it air-dry so the elastic lasts."),
    (["bra", "bras", "bralette", "bralettes"],
     "Wash a bra every two to three wears, or after any day you sweat a lot, and give it a day off between wears so "
     "the elastic recovers. Hand-wash it or use a mesh bag on the gentle cycle, and let it air-dry instead of using "
     "the dryer."),
    (["underwear", "boxers", "briefs", "panties", "knickers", "socks", "sock", "undies"],
     "Wash underwear and socks after every wear, since they hold sweat and bacteria, even when they look clean. "
     "Warm water is fine for cotton, and a fresh pair every day is the rule."),
    (["workout clothes", "gym clothes", "exercise clothes", "athletic clothes", "athletic wear", "activewear",
      "running clothes", "sweaty clothes", "yoga clothes", "sports clothes", "gym gear", "workout gear"],
     "Wash workout clothes after every session, since sweat lets odor-causing bacteria build up quickly. Turn them "
     "inside out, use cold water, skip fabric softener, which traps smells in synthetic fabric, and don't leave them "
     "damp in a gym bag."),
    (["leggings", "yoga pants", "tights"],
     "Wash leggings after every one or two wears, and after every workout, since they sit tight against your skin. "
     "Turn them inside out, wash in cold water without fabric softener and hang them to dry so they keep their "
     "stretch."),
    (["swimsuit", "swimsuits", "bathing suit", "bathing suits", "swimwear", "bikini", "bikinis", "swim trunks"],
     "Rinse a swimsuit in cool fresh water after every swim, then hand-wash it with a little mild detergent, since "
     "chlorine, salt and sunscreen wear out the elastic. Lay it flat to dry in the shade, never in the dryer."),
    (["scrubs", "work uniform", "work uniforms", "uniform", "uniforms", "work clothes"],
     "Wash scrubs and work uniforms after every shift, in the warmest water the label allows, especially if you work "
     "in healthcare or food service. Keep them apart from the rest of your laundry if they've been around germs or "
     "grease."),
    (["baby clothes", "baby's clothes", "babies clothes", "onesie", "onesies"],
     "Wash baby clothes after every wear, since spit-up, drool and leaks soak in even when you can't see them. A "
     "gentle, fragrance-free detergent is kindest to a baby's skin."),
    (["t shirt", "t shirts", "tshirt", "tshirts", "tee", "tees", "tank top", "tank tops", "undershirt", "undershirts",
      "camisole", "camisoles", "cami", "camis"],
     "Wash T-shirts, tank tops and undershirts after every wear, since they sit against your skin and soak up sweat. "
     "If you only wore one for a few hours on a cool day, you can air it out and wear it once more."),
    (["pajamas", "pajama", "pyjamas", "pyjama", "pjs", "pj", "sleepwear", "nightgown", "nightgowns", "nightie"],
     "Wash pajamas every three or four wears, or after one or two if you sweat at night. Showering before bed keeps "
     "them fresh longer, and hanging them up instead of stuffing them under the pillow lets them air out."),
    (["hoodie", "hoodies", "sweatshirt", "sweatshirts", "fleece", "sweatpants", "joggers"],
     "Wash a hoodie, sweatshirt or sweatpants every three to five wears, or after any time you sweat in them. Turn "
     "them inside out and use cold water to keep prints from cracking and the fleece from pilling."),
    (["sweater", "sweaters", "jumper", "jumpers", "cardigan", "cardigans", "knitwear", "pullover", "pullovers"],
     "Wash sweaters every four to six wears if you wear a top underneath, and air them out between wears; wool and "
     "cashmere can go even longer because they resist odors. Wash sooner if one smells or gets a stain."),
    (["suit", "suits", "blazer", "blazers", "sport coat", "sport coats"],
     "Dry-clean a suit or blazer only two or three times a season, or when it's stained, since cleaning wears the "
     "fabric. Between wears, brush it, hang it on a shaped hanger and let it rest a day."),
    (["jacket", "jackets", "coat", "coats", "parka", "parkas", "windbreaker", "windbreakers", "puffer"],
     "Wash or clean jackets and coats a few times a season, plus once before you put them away for the year. In "
     "between, spot-clean marks and hang them to air out, and check the care label, since wool coats and down "
     "jackets need gentler cleaning."),
    (["dress shirt", "dress shirts", "button down", "button downs", "button up", "button ups", "blouse", "blouses",
      "shirt", "shirts", "polo", "polos", "top", "tops"],
     "Wash shirts and blouses after one or two wears, and after every wear if you sweated; collars and underarms "
     "show dirt first. Hang them up right after you take them off so they air out between wears."),
    (["dress", "dresses", "skirt", "skirts"],
     "Wash a casual dress or skirt after two or three wears, and after every wear if it sits close to your skin or "
     "you sweated in it. Formal or delicate ones can go several wears with airing out and spot-cleaning between "
     "cleanings."),
    (["pants", "trousers", "slacks", "chinos", "khakis", "shorts", "overalls"],
     "Wash pants and shorts every three to five wears, unless they're stained, sweaty or smell. Chinos, trousers and "
     "slacks keep their shape and color longer when you hang them between wears instead of washing them each time."),
]

GENERAL = ("Wash underwear, socks, T-shirts, workout clothes and anything you sweat in after every wear. Bras and "
           "pajamas can go two or three wears, and jeans, sweaters, pants and jackets several wears, as long as they "
           "don't smell or have stains. Washing less often helps clothes last longer.")

CLOTHES = ["clothes", "clothing", "outfit", "outfits", "garment", "garments", "wardrobe"]

# An ask about how often, or how many wears before a wash.
WASH_ASK = ["how often", "how frequently", "how regularly", "how many times", "how many wears", "how many days",
            "after every wear", "after each wear", "after one wear", "after every use", "after each use",
            "every wear", "each wear", "before washing", "before i wash", "before you wash", "between washes",
            "rewear", "re wear", "wear again", "wear it again", "wear them again", "wear twice", "wear it twice",
            "wear them twice", "more than once", "every time i wear", "each time i wear", "every time you wear",
            "once a week", "every day", "every week"]

WASH = ["wash", "washing", "washed", "washes", "launder", "laundered", "laundering", "clean", "cleaned"]

ITEMS = CLOTHES + [p for phrases, _ in ROWS for p in phrases]

NOT = ["jeans", "denim", "hair", "face", "hands", "body", "car", "dog", "dogs", "cat", "cats", "pet", "pets", "sheets",
       "bedding", "towel", "towels", "pillow", "pillows", "pillowcase*", "blanket*", "comforter*", "duvet*",
       "curtain*", "rug", "rugs", "mattress*", "washing machine*", "washer", "dryer", "dishes", "car seat*",
       "stroller*", "shoes", "sneakers", "hat", "hats", "cap", "caps", "backpack*", "makeup", "brush", "brushes",
       "new clothes", "before wearing", "first time", "top of", "on top", "top load*", "top loader", "laptop",
       "tabletop", "stovetop", "countertop*", "mask*", "retainer*", "cast iron"]


def _first(text, rows):
    padded = " " + text + " "
    for phrases, answer in rows:
        if any((" " + p + " ") in padded for p in phrases):
            return answer
    return None


def how_often_wash(turn, ctx):
    return _first(turn.focus or "", ROWS) or _first(turn.text, ROWS) or GENERAL


FIRST_WEAR = ["before wearing", "before i wear", "before you wear", "before we wear", "before he wears",
              "before she wears", "before they wear", "before putting", "before i put", "before the first wear",
              "first wear", "before first use", "before using"]
NEW = ["new", "brand new", "just bought", "store bought", "thrift*", "secondhand", "second hand", "used",
       "hand me downs", "hand me down"]


def wash_new(turn, ctx):
    lead = "Yes, it's worth it" if turn.qtype == "yesno" else "It's worth it"
    return (lead + ", especially for anything worn against your skin: new clothes can carry excess dye, finishing "
            "chemicals and germs from people who tried them on in the store, and a first wash shows you early if a "
            "color bleeds. Thrifted and secondhand clothes should always get a wash first.")


ENTRIES = [
    {"id": "fashion.wash_often",
     "any": WASH_ASK,
     "also": [WASH, ITEMS],
     "not": NOT,
     "answers": [how_often_wash],
     "ask": ""},
    # "Should I wash new clothes before wearing them?"
    {"id": "fashion.wash_new_clothes",
     "any": FIRST_WEAR,
     "also": [WASH, NEW],
     "not": ["jeans", "denim", "raw", "shoes", "sneakers", "dog", "cat", "pet*", "car", "dish*", "pan", "pans", "pot",
             "pots", "cast iron", "knife", "knives", "bottle*", "pump", "hair", "makeup", "brush*", "mask*"],
     "answers": [wash_new],
     "ask": ""},
]
