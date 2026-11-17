"""Style inspiration and personal style beyond "where do I start" (the fashion.personal_style topic tip):
where to find inspiration, making a style more distinctive, style quizzes, and outfit ideas for a season
("I'm looking for some inspiration for my winter wardrobe. Any ideas?").

Season asks with a trend cue ("What's a popular trend this season?") stay with the trends module, which
scores above these entries; the seasonal activity lists (lists/ideas.py) step aside for wardrobe words.
"""

import re

from ._shared import has, has_phrase

STYLE =["style", "styles", "fashion", "outfit*", "wardrobe", "clothes", "clothing", "dress", "dressing", "look",
         "looks", "personal style"]
NOT = ["art", "artist*", "painter*", "painting*", "drawing*", "illustrat*", "sculpt*", "poet*", "writing",
       "writer*", "author*", "music*", "song*", "band*", "singing",
       "dance", "dancing", "photograph*", "cooking", "recipe*", "baking", "decor*", "interior*", "home", "room*",
       "garden*", "hair*", "haircut*", "makeup", "nail*", "tattoo*", "wedding theme", "party theme", "teaching",
       "parenting", "leadership", "logo", "website", "instagram feed", "handwriting"]

SEASONS = [
    (["spring", "springtime"],
     "For spring, build around light layers: a trench coat or denim jacket over a striped tee or fine knit, straight "
     "jeans or wide-leg trousers, midi skirts and shirt dresses, and loafers, ballet flats or white sneakers. Soft "
     "pastels, crisp white and florals feel fresh, and a light cardigan or scarf handles cool mornings."),
    (["summer", "summertime"],
     "For summer, stick to light, breathable linen and cotton: a linen shirt with relaxed shorts or trousers, a "
     "flowy midi or sundress with sandals, a white tee with light-wash jeans and sneakers, and easy matching sets. "
     "Add a straw hat or tote and sunglasses, and keep one light layer for air-conditioned rooms."),
    (["fall", "autumn"],
     "For fall, lean into layers and warm colors: chunky knits and cardigans over shirts or tees, a suede or "
     "leather jacket, a trench or wool coat, straight jeans or corduroys, and ankle or knee-high boots. Burgundy, "
     "olive, camel, rust and chocolate brown all work together, and a plaid scarf finishes it."),
    (["winter", "wintertime"],
     "For winter, start with a warm coat you love, like a long wool coat or a puffer, then layer merino or thermal "
     "basics under knits, turtlenecks and flannel shirts. Add dark jeans or wool trousers, waterproof boots, and a "
     "scarf, beanie and gloves; rich colors like burgundy, forest green and camel keep it from feeling dull."),
]
SEASON_WORDS = [w for words, _ in SEASONS for w in words]

# "I'm trying to find my personal style, but <a detail>": the detail decides. With no detail ("not sure where
# to start") the answer is "", so the fashion.personal_style topic tip answers.
_AGE = re.compile(r"\b(?:[2-7]0s|twenties|thirties|forties|fifties|sixties|seventies|over (?:30|40|50|60)|older)\b")
PERSONAL = [
    (["looks good on me", "look good on me", "looks best on me", "suits me", "suit me", "flatters me", "flatter me",
      "flattering", "works for me", "work for me", "what to wear", "what looks good", "what suits"],
     "Experiment and keep notes: try on shapes and colors you'd normally skip, take mirror photos, and notice which "
     "outfits make you stand taller or get compliments. Pieces that fit well at the shoulders and waist flatter "
     "almost everyone, and colors near your face that suit your skin's undertone make the biggest difference. Save "
     "looks you love on Pinterest too, and see what they share."),
    (["comfortable", "comfy", "comfort", "casual", "relaxed"],
     "Start from the comfortable pieces you already love and find polished versions of them: soft knits instead of "
     "sweatshirts, stretchy tailored trousers or dark jeans instead of joggers, and clean leather sneakers or "
     "loafers. A relaxed style still looks intentional when everything fits and sticks to a few colors that go "
     "together."),
    (["as a man", "as a guy", "for men", "for a man", "for guys", "men's", "mens", "male"],
     "Start with fit and a few classic basics: dark jeans, chinos, an oxford shirt, plain tees, a crewneck sweater, "
     "a navy blazer and white leather sneakers or boots. Notice which ones you reach for most and lean that way, "
     "toward classic, rugged, minimalist or streetwear, then add one signature touch, like a good watch, a great "
     "jacket or interesting shoes."),
    (["basics", "basic pieces", "essentials", "staples", "start with", "first pieces"],
     "Start with a few versatile basics in colors you like wearing: dark jeans, tailored trousers, plain tees, a "
     "white or striped shirt, a knit sweater, a blazer and clean sneakers or boots. Wear them for a few weeks, "
     "notice what you reach for most, and add pieces that push in that direction, whether that's classic, relaxed, "
     "minimalist or bold."),
    (["work", "office", "job", "professional"],
     "For work, settle on a uniform you can vary: tailored trousers or a skirt, crisp shirts or blouses, fine knits "
     "and a blazer in two or three colors you love. Then make it yours with one consistent touch, like a favorite "
     "color, statement glasses or a kind of jewelry, and match the polish of the best-dressed people in your office."),
    (["describe", "name my style", "call my style", "what is my style", "what my style is", "words for"],
     "Pick three words that sum up the outfits you love most, like 'relaxed, classic, earthy' or 'polished, minimal, "
     "bold'. If you want labels, the common ones are classic, minimalist, bohemian, preppy, romantic, edgy, "
     "streetwear and sporty, and most people mix two of them."),
]


def _personal(turn, ctx):
    if _AGE.search(turn.text):
        return ("A great style at any age starts with quality basics that fit the body you have now: tailored "
                "trousers, dark straight jeans, crisp shirts, fine knits and a great blazer and coat, in colors that "
                "flatter your skin and hair. Add one or two modern touches, like fresh sneakers or bold glasses, "
                "instead of chasing every trend.")
    for words, text in PERSONAL:
        if has_phrase(turn, words):
            return text
    return ""


def _season(turn, ctx):
    for words, text in SEASONS:
        if has(turn, words):
            return text
    return ""


ENTRIES = [
    {"id": "fashion.inspiration.personal",
     "any": ["personal style", "my style", "my own style", "own style", "find my style", "a style that", "style that",
             "my look", "a new look", "style inspiration", "fashion inspiration"],
     # Finding or changing a style, not a statement about it ("My style is casual. What shoes go with it?")
     "also": [["find", "finding", "figure out", "figuring out", "develop*", "discover*", "define", "defining",
               "build*", "create", "creating", "change", "changing", "update", "updating", "improve", "work on",
               "working on", "inspiration", "new look", "looking for"]],
     "not": NOT,
     "weight": -0.15,
     "answers": [_personal]},

    # "I'm looking for some inspiration for my wardrobe / my outfits / a new look": outfit formulas to copy. Below
    # the casual-outfit, work, occasion, travel and season entries, which answer when the message names those.
    {"id": "fashion.inspiration.outfits",
     "any": ["inspiration", "inspire*", "ideas", "outfit ideas", "fresh ideas", "new ideas"],
     "also": [["wardrobe", "outfit", "outfits", "closet", "my look", "new look", "new looks"]],
     "not": NOT + SEASON_WORDS + ["layer*", "casual", "everyday", "weekend*", "work", "office", "job", "wedding",
                                  "party", "date",
                                  "vacation", "travel*", "trip",
                                  "beach", "festival", "school", "college", "maternity", "kids", "baby", "costume*",
                                  "halloween", "organiz*", "storage", "declutter*", "capsule"],
     "weight": -0.2,   # "outfit ideas" also matches "ideas": two hits must stay below casual_outfits
     "answers": ["A few easy outfit formulas to start from: straight jeans, a striped tee and a blazer with loafers; a "
                 "midi skirt with a fine knit and ankle boots; tailored trousers with a crisp shirt and white sneakers; "
                 "or a simple dress with a denim jacket and sandals. Save looks you like on Pinterest or Instagram and "
                 "recreate them with pieces you already own, swapping in one new piece at a time."]},

    {"id": "fashion.inspiration.sources",
     "any": ["where can i find inspiration", "where to find inspiration", "where do i find inspiration",
             "where can i get inspiration", "where to get inspiration", "where do i get inspiration", "find inspiration",
             "get inspiration", "sources of inspiration", "inspiration sources", "who to follow", "accounts to follow",
             "who should i follow", "people to follow", "places to find"],
     "also": [["style", "fashion", "outfit*", "wardrobe", "clothes", "clothing", "dress", "dressing",
               "personal style"]],
     "not": NOT,
     "answers": ["Pinterest and Instagram are the easiest places: search a look you like, such as 'minimalist work "
                 "outfits' or '70s boho', and save what you love to a board. Street-style photos from fashion weeks, "
                 "Vogue Runway, outfit creators on TikTok, brand lookbooks from COS, Madewell or & Other Stories, and "
                 "films or style icons you admire all help. Then notice what you keep saving."]},

    {"id": "fashion.inspiration.unique",
     "any": ["unique", "stand out", "more interesting", "signature look", "signature style", "signature", "more original",
             "original", "less boring", "boring", "in a rut", "more personality"],
     "also": [STYLE],
     "not": NOT + ["wedding", "gift*", "present*", "name*", "business", "brand*", "costume*", "party"],
     "answers": ["Give your style a signature: one thing you repeat, like a favorite color, a kind of jewelry, a great "
                 "coat or bold glasses, so it shows up in most outfits. Mix pieces from different places, like vintage "
                 "or secondhand finds with your basics, tailor things to fit you exactly, and add details others skip, "
                 "like rolled sleeves, a silk scarf or interesting shoes."]},

    {"id": "fashion.inspiration.quiz",
     "any": ["quiz", "quizzes", "style test", "personality test", "test to find"],
     "also": [STYLE],
     "not": NOT,
     "answers": ["Online quizzes, like the one Stitch Fix uses, can give you a starting label such as classic, "
                 "minimalist, bohemian or streetwear, but your own closet tells you more. List the five pieces you "
                 "wear most and the outfits you feel best in, then look for what they share in color, fit and fabric; "
                 "a Pinterest board of saved looks works as a visual quiz too."]},

    {"id": "fashion.inspiration.season",
     # "Refresh / update my wardrobe for fall" stays with fashion.style.update_wardrobe.
     "any": ["inspiration", "inspire*", "ideas", "idea", "outfit ideas", "what to wear", "what should i wear", "pieces",
             "staples", "essentials"],
     "also": [SEASON_WORDS, ["wardrobe", "outfit*", "style", "fashion", "clothes", "clothing", "wear", "look",
                             "looks"]],
     "not": NOT + ["weather", "today", "tomorrow", "tonight", "rain*", "snow*", "hot", "cold", "heat", "freezing",
                   "vacation", "trip", "travel*", "beach", "wedding", "party", "interview", "work", "office", "school",
                   "kids", "baby", "dog", "cat", "garden*", "color*", "colour*"],
     "ask": "Is it more for work or weekends?",
     "answers": [_season]},
]
