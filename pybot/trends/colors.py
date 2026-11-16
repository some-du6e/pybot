"""Color palettes for clothes, overall and per season. Rank 1: an item row that mentions its own
colors (scarves, nails, paint, weddings) wins over these."""

_COLORS = ["color*", "colour*", "palette*", "hue*", "shade", "shades of"]
_NOT = ["paint*", "wall*", "room*", "kitchen*", "bathroom*", "bedroom*", "home", "house", "decor*",
        "interior*", "hair*", "nail*", "car", "cars", "wedding*", "lipstick*", "eyeshadow*", "makeup",
        "cabinet*", "front door*", "eye color*", "skin"]

TRENDS = [
    {"id": "colors.overall", "rank": 1, "any": _COLORS, "not": _NOT,
     "answer": "Lately the big colors are warm browns from mocha to chocolate, burgundy and cherry red, "
               "butter yellow, soft blues, and sage or olive green, with cream and camel as the go-to "
               "neutrals. Brown has become the new black, so it's the easiest one to try first."},
    {"id": "colors.spring", "rank": 1, "any": _COLORS, "not": _NOT, "also": [["spring", "springtime", "easter"]],
     "answer": "For spring, the big colors lately are soft pastels like butter yellow, baby blue, mint and "
               "lilac, plus crisp white and a pop of cherry red. Butter yellow has been everywhere, and it "
               "looks fresh with white, denim or tan."},
    {"id": "colors.summer", "rank": 1, "any": _COLORS, "not": _NOT,
     "also": [["summer", "summertime", "hot weather", "warm weather", "beach"]],
     "answer": "For summer, the big colors lately are bright and fresh: crisp white, butter yellow, coral "
               "and tangerine, aqua and turquoise, and hot pink, with sandy linen neutrals in between. "
               "Pair one bright piece with white or tan so it feels easy rather than loud."},
    {"id": "colors.fall", "rank": 1, "any": _COLORS, "not": _NOT + ["fall asleep"], "also": [["fall", "autumn"]],
     "answer": "For fall, the big colors lately are warm and rich: chocolate brown, burgundy and deep "
               "cherry red, olive and forest green, camel and rust, with cream as the soft neutral. "
               "Burgundy and brown look especially current together."},
    {"id": "colors.winter", "rank": 1, "any": _COLORS, "not": _NOT,
     "also": [["winter", "wintertime", "cold weather", "holiday*", "christmas"]],
     "answer": "For winter, the big colors lately are deep and rich: burgundy, chocolate brown, forest "
               "green and navy, with cream, camel and icy gray as neutrals and a pop of red for the "
               "holidays. A cream or camel coat over darker layers looks especially current."},
]
