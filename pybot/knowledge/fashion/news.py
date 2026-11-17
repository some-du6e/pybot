"""Fashion news the user shares ("I just got my first suit!", "My new sneakers arrived today!"): a
warm reaction, one useful care or styling point and a natural question. Only statements: a "?"
in the message means it is a question for the buying, care or styling entries.
"""

NEWS = ["just bought", "just got", "finally found", "finally bought", "finally got", "just picked up",
        "just ordered", "arrived today", "just arrived", "got a new", "bought a new", "got my first",
        "bought my first", "treated myself", "splurged on", "i love my new", "found a", "scored a", "got myself",
        "bought myself", "just found", "picked up a", "got some new", "bought some new", "new pair of",
        "came today", "came in the mail", "got for my", "gave me a", "got me a", "bought a", "got a", "bought an",
        "got an"]
NOT_NEWS = ["?", "need", "looking for", "want to buy", "should i", "help", "how do i", "how can i", "what should",
            "do not know", "not sure", "which", "what to", "what color", "what shoes", "what goes", "what would",
            "what do", "what kind", "how should", "how to wear", "how to style", "how to clean", "how to care",
            "how long", "how much", "how often", "advice", "tips", "ideas", "suggestions", "wondering",
            "broke", "broken", "ripped", "stain*", "lost", "stolen", "return", "refund", "too small", "too big",
            "does not fit", "hurt*", "blister*", "smell*", "shrunk", "faded", "hole", "holes", "tear", "torn", "rip",
            "engag*", "propos*", "wedding ring*", "ring light*", "doorbell", "onion ring*", "key ring*", "bag of",
            "bags of", "sleeping bag*", "punching bag*", "tea bag*", "trash bag*", "apple watch", "smartwatch*",
            "smart watch*", "fitbit", "garmin", "bathing suit*", "wetsuit*", "space suit*", "suit up", "coat of",
            "paint*", "dog", "dogs", "puppy", "cat", "kitten", "dress shirt*", "dress shoes", "dress pants",
            "car boot*", "promotion", "new job", "baby", "pregnan*"]


def _news(key, words, answer, extra_also=None, weight=0.2):
    also = [words] if extra_also is None else [words, extra_also]
    return {"id": "fashion.news." + key, "any": NEWS, "also": also, "not": NOT_NEWS, "weight": weight,
            "answers": [answer]}


ENTRIES = [
    _news("suit", ["suit", "suits", "tuxedo", "tux"],
          "Congratulations on the suit, that's a great milestone! If you haven't yet, have a tailor adjust the "
          "sleeves and hem, hang it on a wide, shaped hanger and give it a day's rest between wears. What's the first "
          "occasion you'll wear it to?"),
    _news("handbag", ["handbag", "handbags", "purse", "designer bag", "tote", "crossbody", "birkin", "bag"],
          "Congratulations, a new bag is such a treat! Store it stuffed with tissue in its dust bag, keep it out of "
          "direct sun, and condition the leather once or twice a year so it lasts for decades. Which one did you "
          "choose?"),
    _news("jeans", ["jeans", "pair of jeans", "denim"],
          "That's a great feeling, the perfect pair is hard to find! To keep them that way, wash them inside out in "
          "cold water only every 5 to 10 wears and hang them to dry. Which cut and wash did you go with?"),
    _news("dress", ["dress", "gown"],
          "What a lovely treat! Steam it the day before you wear it, plan your shoes and a light layer, and keep a "
          "stain pen in your bag on the night. What color is it?"),
    _news("boots", ["boots", "booties"],
          "Nice, new boots are always exciting! Treat leather or suede with a protector spray before the first wear, "
          "and break them in with a few short wears at home with thick socks. What style did you get?"),
    _news("sneakers", ["sneakers", "trainers", "kicks", "running shoes"],
          "Fun, there's nothing like a fresh pair! Give them a protector spray before you wear them out, and wipe off "
          "dirt right away with a damp cloth to keep them looking new. Which ones did you get?"),
    _news("watch", ["watch", "wristwatch"],
          "What a great gift! Have the strap or bracelet sized so it sits just above your wrist bone, keep it away "
          "from strong magnets, and if it's an automatic, plan a service every five years or so. What kind of watch "
          "is it?"),
    _news("coat", ["coat", "parka", "puffer", "overcoat", "peacoat"],
          "Love that, a coat you really like makes winter so much better! Hang it on a wide, shaped hanger, brush it "
          "off after wearing and have it cleaned only at the end of the season. What color did you pick?"),
    _news("leather_jacket", ["leather jacket"],
          "What a find! Wipe it with a damp cloth, then work in a leather conditioner to soften it, and let it air out "
          "for a day if it has a thrift-store smell. Keep it on a wide hanger away from heat. Is it vintage?"),
    _news("jewelry", ["necklace", "earrings", "bracelet", "ring", "jewelry", "jewellery"],
          "How lovely! Put it on last when you get ready, after perfume and lotion, and store it in a soft pouch or a "
          "lined box so it doesn't scratch or tangle. Was it a gift or a treat for yourself?"),
    {"id": "fashion.news.capsule",
     "any": ["started a capsule", "starting a capsule", "building a capsule", "made a capsule", "my capsule wardrobe",
             "going minimalist with my wardrobe"],
     "not": NOT_NEWS,
     "weight": 0.2,
     "answers": ["That's a great project! Start with what you already own, keep a short list of real gaps, and wear "
                 "your capsule for a month before buying anything new. How many pieces are you aiming for?"]},
    {"id": "fashion.news.sewing",
     "any": ["learned to sew", "learned how to sew", "learning to sew", "learning how to sew", "started sewing",
             "taking a sewing class", "bought a sewing machine", "got a sewing machine", "sew my own clothes",
             "making my own clothes"],
     "not": NOT_NEWS,
     "weight": 0.2,
     "answers": ["That's a fantastic skill to learn! Easy first projects are an elastic-waist skirt, pajama pants or a "
                 "simple tote, in a stable woven cotton that doesn't slip. What are you planning to make first?"]},
    {"id": "fashion.news.secondhand",
     "any": ["only buy secondhand", "only buy second hand", "only buy used", "only thrift", "buy nothing new",
             "no new clothes", "stop buying new clothes", "only shop secondhand", "only shop second hand",
             "only buy vintage"],
     "not": NOT_NEWS,
     "weight": 0.2,
     "answers": ["That's a great goal, for the planet and your budget! Keep a short list of what you need, visit thrift "
                 "and consignment shops early in the week, and set saved searches in your sizes on Vinted, Depop or "
                 "ThredUp. What's first on your list?"]},
    {"id": "fashion.news.piercing",
     "any": ["got my ears pierced", "got my ear pierced", "ears pierced", "ear pierced", "got a piercing",
             "new piercing", "got my nose pierced", "nose pierced", "got my cartilage pierced", "helix pierced"],
     "not": NOT_NEWS,
     "weight": 0.2,
     "answers": ["Exciting, congratulations! Keep the starter studs in for about 6 weeks (several months for cartilage), "
                 "clean them twice a day with saline, and avoid twisting them, swimming pools and sleeping on that "
                 "side. Which earrings are you looking forward to wearing?"]},
]
