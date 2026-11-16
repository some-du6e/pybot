"""Fitness, sports, hobbies, crafts, toys and kids' crazes, apps, tech, cars, travel, weddings and
gifts: what is popular lately."""

TRENDS = [
    {"id": "life.fitness", "rank": 2,
     "any": ["fitness", "workout*", "work out", "working out", "exercise*", "gym", "training", "home gym*",
             "fitness trend*", "get fit", "getting fit", "fitness craze*"],
     "not": ["workout clothes", "gym clothes", "gym wear", "workout outfit*", "gym outfit*", "workout gear",
             "fitness tracker*", "dog training", "potty training", "crate training", "puppy training",
             "training my dog", "fitness app*", "workout app*", "workout music", "workout playlist*",
             "workout song*", "gym music"],
     "answer": "Lately the big fitness trends are strength training (especially for women), reformer and mat "
               "Pilates, walking workouts like 10,000 steps or incline treadmill walks, run clubs, and "
               "wearables that track sleep and recovery. Lifting weights two or three times a week is the "
               "trend with the most lasting payoff."},
    {"id": "life.fitness_classes", "rank": 3,
     "any": ["fitness class*", "workout class*", "exercise class*", "gym class*", "classes at the gym",
             "group class*", "boutique fitness", "studio class*"],
     "answer": "Lately the most popular fitness classes are reformer Pilates, hot yoga, indoor cycling, HIIT "
               "and strength circuits like Orangetheory or F45, and dance cardio. Reformer Pilates is the "
               "one with the biggest buzz, and most studios offer a cheaper first class."},
    {"id": "life.sports", "rank": 2,
     "any": ["sport", "sports", "pickleball", "padel", "racket sport*", "racquet sport*"],
     "not": ["sports car*", "sports bra*", "sports drink*", "sportswear", "sports game*", "video game*"],
     "answer": "Lately pickleball is the fastest-growing sport around, with padel close behind, and women's "
               "sports like basketball, soccer and volleyball are drawing record crowds and TV audiences. "
               "Pickleball is the easiest to try, since it's quick to learn and courts are popping up "
               "everywhere."},
    {"id": "life.hobbies", "rank": 2,
     "any": ["hobby", "hobbies", "pastime*", "past time*", "things to do", "activities", "activity",
             "new skill*", "free time"],
     "not": ["kids activities", "activities for kids", "toddler*", "baby", "babies", "physical activity"],
     "answer": "Hobbies that have taken off lately include pickleball, crochet and knitting, pottery, run "
               "clubs, journaling, jigsaw puzzles, birdwatching, and baking projects like sourdough. "
               "Crochet is a great one to start, since a hook, some yarn and a YouTube tutorial are all you "
               "need."},
    {"id": "life.crafts", "rank": 3,
     "any": ["craft*", "crafting", "diy", "diys", "art project*", "crochet*", "knitting"],
     "not": ["craft beer*", "aircraft", "spacecraft", "witchcraft", "minecraft", "watercraft"],
     "answer": "Lately the big crafts are crochet (especially amigurumi animals and granny squares), "
               "friendship bracelets, pottery and air-dry clay, punch needle, junk journaling, and "
               "thrift-flip sewing projects. Granny squares are a great first crochet project, since you "
               "can join them into almost anything."},
    {"id": "life.toys", "rank": 3,
     "any": ["toy*", "christmas list*", "wish list*", "stocking stuffer*", "kids gift*", "gifts for kids",
             "gift for kids", "presents for kids", "gift for my son", "gift for my daughter", "plushie*",
             "collectible*"],
     "not": ["dog toy*", "cat toy*", "pet toy*", "chew toy*", "toy poodle*", "toy breed*"],
     "answer": "Lately the toys kids love most are LEGO sets, Squishmallows, Pokemon cards, Bluey toys, "
               "Magna-Tiles, and collectible blind-box figures like Labubu, plus Nintendo Switch games for "
               "older kids. LEGO and Magna-Tiles are the safest bets, since kids keep playing with them for "
               "years."},
    {"id": "life.kids_crazes", "rank": 2,
     "any": ["kids", "kid", "children", "child", "teens", "teen", "teenager*", "tween*", "gen z", "gen alpha",
             "young people", "my son", "my daughter", "students", "middle schoolers", "high schoolers",
             "school kids", "grandkids", "grandchildren"],
     "not": ["toy*", "kids clothes", "clothes", "clothing", "fashion", "wear", "wearing", "outfit*", "style",
             "styles", "shoes", "sneakers", "hair*", "names", "baby name*", "music", "song*", "show*",
             "movie*", "book*", "game*"],
     "answer": "Lately kids and teens are into Roblox, Minecraft and Fortnite, Pokemon cards, Squishmallows "
               "and blind-box collectibles like Labubu, friendship bracelets, Stanley-style tumblers, and "
               "whatever dance or challenge is going around on TikTok. Asking your kids what their friends "
               "are into is the quickest way to keep up."},
    {"id": "life.apps", "rank": 2,
     "any": ["app", "apps", "social media", "social network*", "social platform*", "tiktok", "instagram",
             "snapchat", "platform*"],
     "not": ["budget*", "fitness app*", "workout app*", "dating app*", "language app*", "learning app*",
             "meditation app*", "banking", "bank", "note taking", "notes app*", "photo editing", "weather app*",
             "app store", "apply", "application*", "streaming platform*", "platform shoe*", "platform sneaker*",
             "platform boot*", "platform bed*", "train platform*"],
     "answer": "Lately the apps most people are on are TikTok, Instagram, YouTube and WhatsApp, with Threads "
               "and Bluesky as newer places to post, CapCut for video editing, and AI assistants like "
               "ChatGPT for everyday questions. If you just want to keep up with friends, Instagram and "
               "WhatsApp cover most people."},
    {"id": "life.dating_apps", "rank": 3, "any": ["dating app*", "dating site*", "online dating"],
     "answer": "Lately the most popular dating apps are Hinge, Tinder and Bumble, with Hinge the favorite for "
               "people wanting something serious, and many people are also turning to in-person events "
               "like run clubs and speed dating. A few clear, recent photos and a specific prompt answer "
               "help most on any app."},
    {"id": "life.tech", "rank": 2,
     "any": ["tech", "technology", "gadget*", "device*", "electronics", "smart home", "wearable*",
             "headphones", "earbuds", "smartwatch*", "laptop*", "tablet*"],
     "not": ["kitchen gadget*", "medical device*", "fitness tracker*"],
     "answer": "Lately the big tech trends are AI assistants built into phones, laptops and apps, smart "
               "glasses like the Ray-Ban Meta, smart rings and watches for health tracking, foldable phones, "
               "and handheld gaming PCs like the Steam Deck. If you want one useful upgrade, good "
               "noise-cancelling earbuds are hard to beat."},
    {"id": "life.cars", "rank": 2,
     "any": ["car", "cars", "vehicle*", "suv", "suvs", "truck", "trucks", "pickup*", "ev", "evs",
             "electric car*", "electric vehicle*", "hybrid*", "car brand*", "car model*", "car color*",
             "minivan*"],
     "not": ["car seat*", "toy car*", "car wash*", "car insurance", "car loan*", "car rental*", "rental car*",
             "car seats", "car sick", "car ride*"],
     "answer": "Lately the most popular cars are compact SUVs like the Toyota RAV4, Honda CR-V and Tesla Model "
               "Y, hybrids of all kinds, and pickups like the Ford F-150, which has been America's "
               "best-selling vehicle for decades. Hybrids are the big trend, since they save fuel without "
               "the charging hassle of a full EV."},
    {"id": "life.travel", "rank": 2,
     "any": ["travel*", "destination*", "vacation*", "trip*", "getaway*", "places to visit", "places to go",
             "where to go", "where people are going", "tourist spot*", "honeymoon*", "spring break"],
     "not": ["travel size*", "travel insurance", "travel pillow*", "travel bag*", "travel gear", "trip over",
             "tripping"],
     "answer": "Lately the most popular destinations are Japan, Italy, Portugal, Greece, Mexico and Iceland, "
               "with cooler summer 'coolcations' in places like Norway and Scotland, and Albania and Vietnam "
               "rising as great-value picks. Japan is the standout favorite, especially for food and cherry "
               "blossom season."},
    {"id": "life.wedding", "rank": 2,
     "any": ["wedding*", "bride*", "bridal", "bridesmaid*", "groom*", "reception*", "elopement*"],
     "not": ["wedding dress*", "wedding gown*", "wedding ring*", "wedding band*", "groom my", "grooming",
             "wedding guest outfit*", "wear to a wedding", "wear to the wedding", "dog*"],
     "answer": "Lately the big wedding trends are smaller, more personal guest lists, colorful florals instead "
               "of all white, late-night snacks and dessert bars, film photographers and live event "
               "painters, and palettes like sage with ivory, dusty blue or terracotta. Choosing the one or "
               "two that feel like you matters more than following them all."},
    {"id": "life.wedding_colors", "rank": 3,
     "any": ["wedding*", "bride*", "bridal", "bridesmaid*", "reception*"],
     "also": [["color*", "colour*", "palette*", "theme*", "scheme*", "decor*", "flowers", "florals"]],
     "not": ["wedding dress*", "wedding gown*", "dog*"],
     "answer": "Lately popular wedding colors are sage green with ivory, dusty blue and navy, terracotta and "
               "rust for fall, burgundy with blush, and soft pastels for spring, usually with lots of "
               "greenery. Picking one main color plus a neutral like ivory or champagne keeps it "
               "elegant."},
    {"id": "life.gifts", "rank": 2,
     "any": ["gift*", "present*", "stocking stuffer*", "christmas list*", "wish list*", "birthday idea*"],
     "not": ["gifts for kids", "gift for kids", "kids gift*", "presents for kids", "gift for my son",
             "gift for my daughter", "presentation*", "present tense", "presently", "gift card*"],
     "answer": "Gifts people have loved lately include Stanley or Owala tumblers, Lululemon belt bags, Kindle "
               "e-readers, cozy weighted blankets, nice candles or skincare sets, and experience gifts like "
               "concert tickets or a cooking class. Tell me who it's for and their interests, and I can "
               "narrow it down."},
    {"id": "life.jobs", "rank": 2,
     "any": ["job", "jobs", "career*", "skill*", "profession*", "occupation*", "major", "majors",
             "degree*", "industry", "industries", "line of work", "field to go into", "fields"],
     "not": ["dog*", "cat", "cats", "cooking skill*", "social skill*", "motor skill*", "skill tree"],
     "answer": "Lately the most in-demand jobs are in healthcare (nurses, physician assistants and home "
               "health aides), software, data and AI, cybersecurity, renewable energy, and skilled trades "
               "like electricians, plumbers and HVAC technicians. Skills that pay off in almost any field "
               "are data analysis, working well with AI tools and clear communication."},
]
