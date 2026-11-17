"""Decorating the home for a season or a holiday: summer, spring, winter after the holidays, Easter, the
Fourth of July, Valentine's Day, and swapping decor through the year. Fall, Halloween and Christmas
decor are in furnishing.py. Asks for summer decorations got the summer activities list."""

_PLACE = ["home", "house", "porch", "patio", "deck", "balcony", "living room", "dining room", "bedroom", "kitchen",
          "table", "tablescape", "mantel", "mantle", "front door", "entryway", "apartment", "yard", "garden", "ideas",
          "idea", "tips", "how", "what", "decor", "suggestion*", "budget", "cheap", "easy", "simple", "where", "cozy",
          "fresh", "bright"]
_NOT_DECOR = ["outfit*", "fashion", "clothes", "clothing", "wear", "wearing", "nails", "makeup", "wedding*", "cake*",
              "cookie*", "cupcake*", "classroom", "office", "bulletin board", "door decorating contest"]

# A season row also answers "How can I decorate my patio for summer?": a decorate word, the season and
# a place or ask word, so a decorate word alone ("decorate my bedroom") never reaches it.
_DECORATE = ["decorat*", "decor", "redecorat*", "spruce up", "dress up my", "freshen up my"]

ENTRIES = [
    {"id": "home.decor.summer",
     "any": ["summer decor*", "summer decorat*", "decorate for summer", "decorating for summer", "decorations for summer",
             "decor for summer", "summer theme*", "summer vibe*", "summery", "summer look", "summer touch*",
             "beach decor*", "beachy decor*", "coastal decor*", "tropical decor*", "decorate for the summer",
             "decorating for the summer", "summer home decor*", "summer refresh"] + _DECORATE,
     "also": [["summer", "summertime", "summery", "beach", "beachy", "coastal", "tropical"], _PLACE],
     "not": _NOT_DECOR + ["party food", "menu", "playlist", "camp*", "christmas", "halloween", "fall", "autumn"],
     "answers": ["Go light and bright: swap heavy throws for linen or cotton in white, blue, coral or citrus colors, fill "
                 "vases with fresh flowers, lemons or greenery, and add natural textures like rattan, jute rugs and "
                 "seagrass baskets. Seashells or driftwood bring a beach feel, and string lights or lanterns on the "
                 "porch or patio make summer evenings festive."]},
    {"id": "home.decor.spring",
     "any": ["spring decor*", "spring decorat*", "decorate for spring", "decorating for spring", "decorations for spring",
             "decor for spring", "spring theme*", "spring vibe*", "springtime decor*", "spring look", "spring touch*",
             "spring refresh", "spring home decor*", "freshen up my home for spring", "freshen up for spring"] + _DECORATE,
     "also": [["spring", "springtime"], _PLACE],
     "not": _NOT_DECOR + ["clean", "cleaning", "declutter*", "garden plan*", "planting", "plant in", "easter",
                           "spring break"],
     "answers": ["Bring the outdoors in: tulips, daffodils or blossom branches in vases, potted herbs on the windowsill, "
                 "pastel or fresh green pillows and throws, and a wreath of greenery or flowers on the front door. Swap "
                 "heavy curtains for sheer ones and clear the surfaces so the light and color stand out."]},
    {"id": "home.decor.winter",
     "any": ["winter decor*", "winter decorat*", "decorate for winter", "decorating for winter", "decorations for winter",
             "decor for winter", "winter theme*", "winter vibe*", "wintry decor*", "winter look", "winter touch*",
             "decor after christmas", "decorations after christmas", "decorate after christmas",
             "decorate after the holidays", "decorating after the holidays", "decor after the holidays",
             "january decor*", "winter home decor*", "hygge decor*", "hygge home", "cozy winter"] + _DECORATE,
     "also": [["winter", "wintry", "january", "february", "hygge", "after christmas", "after the holidays"], _PLACE],
     "not": _NOT_DECOR + ["clothes", "coat*", "boots", "tires", "car", "prepar*", "winteriz*", "heating", "heat",
                           "christmas tree", "for christmas", "for the holidays", "winter holiday*", "hanukkah",
                           "holiday party", "holiday season"],
     "answers": ["Keep the coziness without the Christmas: chunky knit and faux fur throws, flannel or velvet pillows, "
                 "white, cream and deep green tones, pinecones, birch logs and evergreen branches in a vase, and plenty "
                 "of candles and warm string lights. A thick rug and flannel sheets make the coldest months feel "
                 "snug."]},
    {"id": "home.decor.easter",
     "any": ["easter decor*", "easter decorat*", "decorate for easter", "decorating for easter", "decorations for easter",
             "decor for easter", "easter theme*", "easter table", "easter centerpiece*", "easter wreath*"],
     "not": _NOT_DECOR + ["egg hunt", "basket ideas", "basket stuffer*", "recipe*", "brunch menu", "dinner menu"],
     "answers": ["Fill a vase with blossom branches or tulips and hang painted eggs from them, set out a bowl of dyed or "
                 "wooden eggs, and add a pastel table runner with a bunny or carrot centerpiece. A floral wreath on the "
                 "door, moss, small potted flowers and paper garlands finish the look, and kids love decorating the "
                 "eggs themselves."]},
    {"id": "home.decor.fourth_of_july",
     "any": ["fourth of july decor*", "4th of july decor*", "july 4th decor*", "july fourth decor*",
             "fourth of july decorat*", "4th of july decorat*", "july 4th decorat*", "independence day decor*",
             "independence day decorat*", "decorate for the fourth", "decorate for the 4th", "decorating for the fourth",
             "decorating for the 4th", "patriotic decor*", "patriotic decorat*", "red white and blue decor*"],
     "not": _NOT_DECOR + ["fireworks", "recipe*", "food", "dessert*", "menu"],
     "answers": ["Go red, white and blue: bunting on the porch railing, a flag or star wreath on the door, star-shaped "
                 "string lights, and mason jars of red and white flowers with mini flags on the table. Striped napkins, "
                 "a watermelon or berry centerpiece and buckets of ice for drinks make the cookout festive."]},
    {"id": "home.decor.valentines",
     "any": ["valentine decor*", "valentines decor*", "valentine's decor*", "valentine's day decor*",
             "valentines day decor*", "valentine decorat*", "valentines decorat*", "valentine's day decorat*",
             "valentines day decorat*", "decorate for valentine*", "decorating for valentine*", "romantic decor*"],
     "not": _NOT_DECOR + ["gift*", "date idea*", "dinner idea*", "card*"],
     "answers": ["Keep to red, pink and white: a heart garland or banner, roses or pink tulips in a vase, candles, a heart "
                 "wreath on the door, and a few pink or red pillows and throws. Paper hearts on the windows or a jar of "
                 "little love notes on the table is a sweet, cheap touch."]},
    {"id": "home.decor.seasonal_swaps",
     "any": ["seasonal decor*", "seasonal decorat*", "decorate for each season", "decorate for every season",
             "decorating for each season", "decorating for the seasons", "decor for every season", "change my decor",
             "changing my decor", "decor every season", "swap my decor", "switch up my decor", "rotate my decor",
             "decor for the seasons", "decorate for the seasons"],
     "not": _NOT_DECOR,
     "answers": ["Keep a neutral base and swap just a few things each season: pillows, throws, a wreath, a centerpiece and "
                 "flowers. Pastels and fresh blooms suit spring, linen, citrus and coastal touches summer, pumpkins, "
                 "plaids and candles fall, and evergreens, knit throws and warm lights winter. Store each season's "
                 "pieces in one labeled bin so the swap takes an hour."]},
]
