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
    {"id": "colors.names", "rank": 1,
     "any": ["pink", "red", "brown", "burgundy", "yellow", "green", "purple", "lilac", "lavender", "orange",
             "blue", "navy", "black", "white", "beige", "neon", "pastels", "pastel", "neutrals", "gray",
             "grey", "silver", "metallic*", "gold"],
     "not": _NOT + ["jewelry", "jewellery", "rings", "necklace*", "earring*", "bracelet*", "hoops",
                    "white jeans", "white sneaker*", "white shoes", "white cabinet*", "white kitchen*"],
     "answer": "Lately the big colors are warm browns from mocha to chocolate, burgundy and cherry red, "
               "butter yellow, soft blues, and sage or olive green, with cream and camel as the go-to "
               "neutrals. Brown has become the new black, so it's the easiest one to try first.",
     "still": [
         {"any": ["pink"],
          "answer": "Yes, pink is in style lately, from soft ballet pink to bright fuchsia. It looks most "
                    "current paired with brown, red or navy rather than with more pink."},
         {"any": ["red", "cherry red"],
          "answer": "Yes, red is one of the big colors lately, especially deep cherry red and burgundy, on "
                    "everything from sweaters and bags to shoes. A red accessory with neutrals is the "
                    "easiest way to wear it."},
         {"any": ["brown", "chocolate", "mocha"],
          "answer": "Yes, brown is one of the biggest colors lately, from mocha to chocolate, and it's "
                    "being worn like black. Try it with cream, burgundy or baby blue."},
         {"any": ["burgundy", "maroon", "wine color*"],
          "answer": "Yes, burgundy has been one of the standout colors lately, on coats, sweaters, bags "
                    "and shoes. It pairs beautifully with brown, cream and denim."},
         {"any": ["yellow", "butter yellow"],
          "answer": "Yes, soft butter yellow has been everywhere lately, especially in spring and summer, on "
                    "dresses, knits and bags. It looks fresh with white, denim or tan."},
         {"any": ["green", "sage", "olive"],
          "answer": "Yes, green is in style lately, especially olive, sage and deep forest green. Olive is "
                    "the easiest to wear, since it works like a neutral."},
         {"any": ["purple", "lilac", "lavender"],
          "answer": "Lilac and lavender come back every spring and are popular lately, while deep plum suits "
                    "fall. Soft purples look fresh with gray, white or denim."},
         {"any": ["neon"],
          "answer": "Full neon outfits have faded lately, but a single bright pop, like a lime or hot pink "
                    "bag or sneaker, still looks fun and current."},
         {"any": ["pastel*"],
          "answer": "Yes, pastels are in for spring and summer lately, especially butter yellow, baby blue, "
                    "mint and lilac. Wear one pastel with white or denim to keep it modern."},
         {"any": ["black", "all black"],
          "answer": "Black never goes out of style, though lately chocolate brown and navy are often worn in "
                    "its place. An all-black outfit still looks sharp and polished."},
         {"any": ["beige", "neutrals", "neutral", "cream", "camel"],
          "answer": "Yes, neutrals are very much in style lately, especially cream, camel and warm beige in "
                    "the quiet-luxury look. Mix textures like knit, suede and wool so it doesn't feel "
                    "flat."},
         {"any": ["gray", "grey"],
          "answer": "Gray is a classic neutral, though warmer shades like cream, camel and brown have been "
                    "more popular for clothes lately. Charcoal still looks sharp for coats and suits."},
         {"any": ["silver", "metallic*", "gold"],
          "answer": "Yes, metallics are in style lately, especially silver, which has made a big comeback, "
                    "on bags, shoes and party tops. One shiny piece with plain basics looks current."},
     ]},
]
