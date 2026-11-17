"""Style inspiration and personal style beyond "where do I start" (the fashion.personal_style topic tip):
where to find inspiration, making a style more distinctive, style quizzes, and outfit ideas for a season
("I'm looking for some inspiration for my winter wardrobe. Any ideas?").

Season asks with a trend cue ("What's a popular trend this season?") stay with the trends module, which
scores above these entries; the seasonal activity lists (lists/ideas.py) step aside for wardrobe words.
"""

from ._shared import has

STYLE = ["style", "styles", "fashion", "outfit*", "wardrobe", "clothes", "clothing", "dress", "dressing", "look",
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


def _season(turn, ctx):
    for words, text in SEASONS:
        if has(turn, words):
            return text
    return ""


ENTRIES = [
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
     "any": ["inspiration", "inspire*", "ideas", "idea", "outfit ideas", "what to wear", "what should i wear", "pieces",
             "staples", "essentials", "update", "refresh"],
     "also": [SEASON_WORDS, ["wardrobe", "outfit*", "style", "fashion", "clothes", "clothing", "wear", "look",
                             "looks"]],
     "not": NOT + ["weather", "today", "tomorrow", "tonight", "rain*", "snow*", "hot", "cold", "heat", "freezing",
                   "vacation", "trip", "travel*", "beach", "wedding", "party", "interview", "work", "office", "school",
                   "kids", "baby", "dog", "cat", "garden*", "color*", "colour*"],
     "ask": "Is it more for work or weekends?",
     "answers": [_season]},
]
