"""Living with a hobby once you have one: finding time for it, staying motivated, selling what you make,
earning money from it, hobbies for introverts, and choosing the right hobby. Hobby ideas for a need
(relaxing, cheap, quick, with kids) are kinds.py's; selling photos is photography.py's."""

_HOBBY = ["hobby", "hobbies", "pastime*", "creative", "craft", "crafts", "crafting", "painting", "drawing", "knitting",
          "crochet", "sewing", "pottery", "woodworking", "baking", "writing", "music", "instrument", "guitar", "piano",
          "art", "gardening", "photography", "jewelry", "candle*", "handmade", "sketching", "embroidery", "quilting"]

# Things people make and sell: crafts and art, not writing, music or photos.
_MAKER = ["hobby", "hobbies", "craft", "crafts", "crafting", "creative", "art", "artwork", "painting", "paintings",
          "drawing", "drawings", "knitting", "crochet", "sewing", "pottery", "woodworking", "baking", "jewelry", "candle*",
          "soap", "handmade", "embroidery", "quilting", "quilts"]

ENTRIES = [
    {"id": "hobbies.life.find_time",
     "any": ["find time", "make time", "finding time", "making time", "no time", "busy schedule", "too busy", "fit it in",
             "fit a hobby", "fit in a hobby", "fit hobbies", "time for a hobby", "time for hobbies", "time for my hobby",
             "squeeze in", "work full time", "full time job"],
     "also": [_HOBBY + ["practice", "practicing", "projects"]],
     "not": ["gym", "workout*", "exercise", "workouts", "diet", "sleep", "kids homework", "date night", "partner",
             "relationship", "friends", "study", "studying"],
     "answers": ["Schedule it like an appointment: even 15 to 20 minutes three times a week is enough to make progress. "
                 "Pair it with something you already do, like sketching with your morning coffee or knitting during a TV "
                 "show, keep your supplies out and ready, and trade a bit of scrolling time for it. Small projects you "
                 "can finish in one sitting help too."]},
    {"id": "hobbies.life.motivation",
     "any": ["stay motivated", "keep motivated", "staying motivated", "keep myself motivated", "lose interest",
             "losing interest", "lost interest", "lose motivation", "lost motivation", "losing motivation",
             "lost my motivation", "stick with it", "stick with a hobby", "stick with my hobby", "stick to it",
             "stick to a hobby", "keep at it", "stay consistent", "keep going", "keep giving up", "always give up",
             "quit hobbies", "never finish", "give up on hobbies"],
     "also": [_HOBBY + ["learning", "practice", "practicing", "projects"]],
     "not": ["work", "job", "gym", "diet", "weight", "workout*", "exercise", "running", "study*", "school", "homework",
             "exam*", "run", "team", "coach*", "players", "athlete*", "sport*"],
     "answers": ["Pick small projects you can finish in a week, so you get regular wins, and keep a photo log or "
                 "sketchbook of your progress to look back on. A class, club or online challenge adds friends and "
                 "deadlines, and it's fine to switch projects or take a break when something stops being fun."]},
    {"id": "hobbies.life.sell_crafts",
     "any": ["sell my crafts", "selling my crafts", "sell crafts", "selling crafts", "sell my art", "selling my art",
             "sell my artwork", "sell my paintings", "selling my paintings", "sell my knitting", "sell my jewelry",
             "sell my candles", "sell my pottery", "sell handmade", "selling handmade", "sell things i make",
             "sell what i make", "sell my creations", "sell the things i make", "craft fair*", "etsy shop",
             "sell on etsy", "selling on etsy", "where can i sell", "where to sell", "where should i sell",
             "sell them", "selling them", "start selling", "sell some", "sell these"],
     "also": [_MAKER + ["make", "made", "creations", "etsy", "craft fair*"]],
     "not": ["photo", "photos", "photography", "pictures", "house", "home", "car", "used clothes", "old clothes",
             "furniture", "stocks", "shares", "crypto", "textbook*", "gold"],
     "answers": ["Etsy is the biggest marketplace for handmade things, and Instagram, a simple Shopify or Squarespace "
                 "shop, and local craft fairs, farmers markets and holiday markets are great places to sell too. Price "
                 "to cover materials, your time and the fees, take bright, simple photos in daylight, and start with a "
                 "few items you can make consistently."]},
    {"id": "hobbies.life.make_money",
     "any": ["make money", "making money", "earn money", "earning money", "side income", "side hustle",
             "turn my hobby into", "turn a hobby into", "turning my hobby into", "hobby into a business",
             "hobby into a job", "hobby into a career", "monetize", "profitable", "money from my hobby",
             "money from a hobby", "money with my hobby", "money from crafting", "money from my crafts",
             "money from my art", "money with my art"],
     "also": [_MAKER],
     "not": ["photo", "photos", "photography", "pictures", "stock market", "invest*", "crypto", "salary", "raise",
             "promotion", "job offer", "rent", "save money", "saving money", "budget*", "game dev*", "games",
             "youtube channel", "blog"],
     "answers": ["Yes, many people do: sell finished pieces on Etsy or at craft fairs, take custom orders and "
                 "commissions, teach beginner classes or workshops, or post tutorials on YouTube and Instagram. Start "
                 "small alongside your regular income, track what sells, and price to cover materials, fees and a fair "
                 "hourly rate."]},
    {"id": "hobbies.life.introvert",
     "any": ["introvert*", "introverted", "shy", "do alone", "do by myself", "do on my own", "on my own", "by myself",
             "solo", "solitary", "alone"],
     "also": [["hobby", "hobbies", "pastime*", "activities", "activity", "something to do", "things to do"]],
     "not": ["travel*", "trip*", "vacation", "holiday", "eat*", "restaurant", "movie*", "party", "dating", "camping",
             "hiking alone", "safe", "safety", "kids", "child", "children", "dog", "cat", "pet", "lonely", "loneliness",
             "home alone", "leave", "left alone"],
     "answers": ["Great hobbies for introverts and solo time are reading, journaling or creative writing, drawing and "
                 "watercolor, knitting or crochet, photography walks, gardening, puzzles, baking, learning an instrument "
                 "and hiking. They're calm and need no group, and online communities are there if you want to share "
                 "your work later."]},
    {"id": "hobbies.life.choose",
     "any": ["choose a hobby", "choose the right hobby", "choosing a hobby", "pick a hobby", "picking a hobby",
             "find a hobby", "find the right hobby", "finding a hobby", "find my hobby", "figure out what hobby",
             "decide on a hobby", "which hobby is right", "what hobby is right", "hobby that suits me",
             "know what hobby", "find a new hobby", "find new hobbies", "discover a hobby", "find a passion",
             "find my passion", "which hobby should i", "what hobby should i", "what hobby would suit"],
     "not": ["kids", "child", "children", "son", "daughter", "husband", "wife", "boyfriend", "girlfriend", "dad", "mom",
             "grandma", "grandpa", "parents", "gift"],
     "answers": ["Think about what you loved doing as a kid, how much time and money you have, and whether you want to "
                 "relax, move, make things or meet people. Then try two or three cheap options for a few weeks each, "
                 "through a beginner class, a library book or a kit, and keep the one you find yourself looking "
                 "forward to."]},
]
