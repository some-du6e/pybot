"""Job interview outfit details: shoes, casual pieces (a yes or no first), what to avoid, colors
and whether to wear a tie. The general "what should I wear to an interview" answer is
work.interview.what_to_wear (pybot/knowledge/work/interviews.py, 0.69); these narrower entries
beat it at 0.77 only when the message names the detail.
"""

from ._shared import has, has_phrase

INTERVIEW = [["interview", "interviews", "interviewing", "job interview", "job interviews"]]
WEARISH = ["wear", "wearing", "wore", "dress", "dressed", "outfit*", "clothes", "clothing", "attire", "suit",
           "suits", "shirt", "blouse", "tie", "shoes", "blazer", "skirt", "trousers", "pants", "look"]
NOT_INTERVIEW = ["interview someone", "interview a", "interview candidates", "interviewing candidates",
                 "conduct an interview", "conducting interviews", "podcast", "celebrity", "visa", "rejected"]

_CASUAL = [
    (["jeans", "denim"],
     "Usually not: even at casual companies, dark chinos or tailored trousers look more serious than jeans. The "
     "exception is a startup or creative job where everyone wears them; then a dark, clean pair with a blazer and "
     "a crisp shirt can work. When in doubt, dress one step up."),
    (["sneakers", "trainers", "tennis shoes"],
     "Usually not: polished leather shoes, loafers or smart flats look more professional. At a casual tech or "
     "creative company, clean, minimal leather sneakers with chinos and a blazer can work, but never scuffed or "
     "athletic ones."),
    (["shorts"], "No, shorts are too casual for an interview, even at a relaxed company. Wear chinos or tailored "
                 "trousers, or a skirt or dress, with a collared shirt, blouse or fine knit and closed-toe shoes."),
    (["leggings", "yoga pants", "sweatpants", "joggers"],
     "No, they're too casual for an interview, even at a relaxed company. Wear tailored trousers, chinos or a "
     "knee-length skirt or dress with a blouse, collared shirt or fine knit, and closed-toe shoes."),
    (["flip flops", "sandals", "open toe", "open toed"],
     "Better not: closed-toe shoes look more professional, like loafers, oxfords, low pumps or smart flats. Even "
     "in summer, save sandals for after you've seen what people wear there."),
    (["t shirt", "t shirts", "tee", "hoodie", "hoodies", "graphic tee"],
     "Better not: a collared shirt, blouse or fine knit looks far more polished. At a very casual startup, a plain, "
     "crisp tee under a blazer can work, but skip hoodies and anything with a logo or slogan."),
]


def _casual(turn, ctx):
    for words, answer in _CASUAL:
        if has(turn, [w for w in words if " " not in w]) or has_phrase(turn, [w for w in words if " " in w]):
            return answer
    return ""


ENTRIES = [
    {"id": "fashion.interview.shoes",
     "any": ["shoe", "shoes", "heels", "flats", "loafers", "boots", "footwear", "oxfords", "pumps"],
     "also": INTERVIEW,
     "not": NOT_INTERVIEW + ["sneakers", "trainers", "sandals", "flip flops", "open toe", "tennis shoes"],
     "weight": 0.2,
     "answers": ["Wear clean, polished closed-toe shoes: black or dark brown leather oxfords or derbys with a suit, "
                 "loafers or suede desert boots for business casual, and low pumps, loafers or smart flats for "
                 "women. Skip sneakers (unless it's a very casual startup), open toes and anything scuffed or hard to "
                 "walk in."]},

    {"id": "fashion.interview.casual_piece",
     "any": ["jeans", "denim", "sneakers", "trainers", "tennis shoes", "shorts", "leggings", "yoga pants",
             "sweatpants", "joggers", "flip flops", "sandals", "open toe", "open toed", "t shirt", "t shirts", "tee",
             "hoodie", "hoodies", "graphic tee"],
     "also": INTERVIEW,
     "not": NOT_INTERVIEW,
     "weight": 0.2,
     "answers": [_casual]},

    {"id": "fashion.interview.dress",
     "any": ["a dress", "dresses", "wear a dress", "wearing a dress", "skirt", "skirts", "jumpsuit"],
     "also": INTERVIEW,
     "not": NOT_INTERVIEW + ["dress code", "dress shirt*", "dress shoes", "dress pants", "how to dress",
                             "dress for", "dress up", "dressed"],
     "weight": 0.2,
     "answers": ["Yes, a tailored dress is a great interview choice: a knee-length sheath, wrap or A-line dress in a "
                 "solid, muted color like navy, gray, black or burgundy, with sleeves or a blazer or cardigan over it "
                 "and closed-toe shoes. A pencil or A-line skirt with a blouse works too; skip anything tight, short "
                 "or low-cut."]},

    {"id": "fashion.interview.avoid",
     "any": ["not wear", "avoid wearing", "never wear", "should not wear", "what to avoid", "avoid",
             "mistakes", "do not wear", "faux pas", "too casual", "inappropriate"],
     "also": INTERVIEW + [WEARISH],
     "not": NOT_INTERVIEW + ["say", "saying", "questions", "answer*", "nervous", "late"],
     "weight": 0.2,
     "answers": ["Avoid anything wrinkled, stained or ill-fitting, plus jeans, shorts, sneakers, flip-flops, low-cut or "
                 "very short pieces, loud patterns or slogans, heavy perfume or cologne and noisy jewelry. Keep it "
                 "simple, clean and neutral, so the interviewer remembers you, not your outfit."]},

    {"id": "fashion.interview.color",
     "any": ["color", "colors", "colour", "colours", "what color", "which color"],
     "also": INTERVIEW + [WEARISH],
     "not": NOT_INTERVIEW + ["hair", "nails", "nail polish", "lipstick", "makeup", "resume", "paper", "folder",
                             "pen", "portfolio"],
     "weight": 0.2,
     "answers": ["Navy, charcoal and gray are the best interview colors: they read as confident and trustworthy, "
                 "especially with a white or light blue shirt or blouse. Black works for formal or creative fields, "
                 "and one muted accent, like a burgundy tie or a soft blue top, adds warmth. Skip bright red, orange "
                 "and busy patterns."]},

    {"id": "fashion.interview.tie",
     "any": ["tie", "a tie", "necktie", "neck tie"],
     "also": INTERVIEW,
     "not": NOT_INTERVIEW + ["tie the knot", "how to tie", "how do i tie", "tie a tie", "tie my tie", "knot*",
                             "color*", "colour*", "bow tie*", "tie up", "tie in", "ties to"],
     "weight": 0.2,
     "answers": ["Yes for most corporate, finance, law and sales interviews, where a suit and tie is expected. In a "
                 "business casual office a tie is optional but still looks sharp, and at a casual startup you can "
                 "skip it and wear a blazer with an open collar. If you're unsure, wear one; you can always take it "
                 "off before you go in."]},
]
