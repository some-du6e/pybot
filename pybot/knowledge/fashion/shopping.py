"""Buying clothes well: what to look for in a leather jacket, a winter coat or a first suit,
dressing on a budget, thrift shopping, selling clothes, getting into streetwear, judging quality,
clearing out a closet, the pieces every wardrobe needs and comfortable shoes for long days.

"What are some popular X" lists belong to pybot/knowledge/lists/fashion.py (examples module); these
entries answer the advice asks around them ("what should I look for", "where do I start").
Shopping in general (online shopping, deals, returns) belongs to the shopping topics.
"""

from ._shared import has, has_phrase

BUY = ["look for", "buy", "buying", "choose", "choosing", "pick", "new", "good", "best", "quality", "invest*",
       "worth", "recommend*", "suggest*", "brand*", "should i get", "need", "shopping for", "first"]
CARE = ["clean*", "care", "caring", "condition*", "wrinkle*", "crease*", "stain*", "wash*", "dry*", "store*",
        "storing", "repair*", "fix*", "keep my", "steam*", "iron*"]
MEN = ["man", "men", "guy", "guys", "male", "husband", "boyfriend", "gentleman", "his"]
WOMEN = ["woman", "women", "girl", "girls", "female", "lady", "ladies", "wife", "girlfriend", "her"]


def _essentials(turn, ctx):
    if has(turn, MEN) or has_phrase(turn, ["for men"]):
        return ("Every man's wardrobe should have dark jeans, chinos, white and navy tees, an oxford shirt, a crewneck "
                "sweater, a navy blazer, a dark suit, a versatile jacket or coat, white leather sneakers, brown boots "
                "or loafers, and a leather belt and simple watch. Buy fewer, better pieces that fit well.")
    if has(turn, WOMEN) or has_phrase(turn, ["for women"]):
        return ("Key pieces for a woman's wardrobe are well-fitting dark jeans, tailored trousers, white and striped "
                "tees, a crisp button-down, a fine knit sweater, a little black dress, a blazer, a trench or wool coat, "
                "white sneakers, ankle boots, flats or loafers, and a structured everyday bag.")
    return ("A versatile base covers most days: dark jeans, tailored trousers, plain white and black tees, a "
            "button-down shirt, a knit sweater, a blazer, a trench or wool coat, white sneakers and leather boots or "
            "loafers, mostly in neutrals that mix. Build from there with a few colors and accessories you love.")


def _comfy_shoes(turn, ctx):
    if has(turn, ["heels", "heel", "pumps"]):
        return ("Block heels under 3 inches, wedges and kitten heels are the easiest to wear all day; look for padded "
                "insoles, a roomier toe box and an ankle strap for stability, from brands like Naturalizer, Sam "
                "Edelman, Vionic and Cole Haan. Gel inserts help with longer events.")
    if has(turn, ["travel", "traveling", "travelling", "trip", "vacation", "sightseeing", "europe", "city"]):
        return ("For days of walking, cushioned sneakers like Hoka, On, Allbirds or New Balance 990s, or smart walking "
                "shoes from Ecco, Clarks or Merrell, keep your feet happy; break them in before you go and pack a "
                "second pair so each can dry out.")
    return ("For long days on your feet, look for cushioned, supportive soles, a roomy toe box and good arch support: "
            "Hoka, Brooks and On sneakers, Dansko clogs (a nurse favorite), Birkenstock or Clarks for casual jobs, "
            "and Cole Haan, Rockport or Vionic for dressier offices. Cushioned insoles and rotating two pairs help too.")


_BRANDS = [
    (["t shirt", "t shirts", "tshirt", "tshirts", "tee", "tees"],
     "For tees that last, try Uniqlo Supima and U (very affordable), Hanes Beefy-T and Comfort Colors (tough and "
     "cheap), J.Crew, Everlane and Buck Mason in the mid-range, and Sunspel or James Perse at the top end. Heavier "
     "100% cotton, around 180 gsm or more, holds its shape best."),
    (["jeans", "denim"],
     "Levi's (501 and 511), Wrangler and Lee are reliable classics, Madewell, AGOLDE and Abercrombie are loved for "
     "women's fits, Uniqlo is a great budget pick, and Nudie, A.P.C. and Naked & Famous make sturdy raw denim."),
    (["sweater", "sweaters", "knitwear", "cashmere", "jumper", "jumpers", "cardigan", "cardigans"],
     "Uniqlo (merino and cashmere at low prices), Quince and Naadam (affordable cashmere), J.Crew, Everlane, L.L.Bean "
     "and Patagonia make sweaters that last, with Johnstons of Elgin at the high end. Look for 100% wool or cashmere "
     "with a tight, dense knit."),
    (["boots", "boot"],
     "Red Wing, Blundstone, Dr. Martens, Thursday Boot Co., Timberland and Clarks Desert Boots are known for boots that "
     "last, and Allen Edmonds and R.M. Williams at the high end; Goodyear-welted soles can be resoled for years."),
    (["socks"],
     "Darn Tough (with a lifetime guarantee), Smartwool and Bombas make socks that last, and Uniqlo and Hanes are solid "
     "budget picks; merino wool blends stay comfortable and resist odor."),
    (["underwear", "boxers", "briefs"],
     "Uniqlo AIRism, Calvin Klein, Tommy John, Saxx, MeUndies and Hanes are popular for comfort and durability; look for "
     "cotton-modal blends or merino for breathability."),
    (["dress shoes", "leather shoes", "oxfords", "loafers"],
     "Allen Edmonds, Loake, Meermin, Grenson and Crockett & Jones make leather shoes that last for years, with Cole "
     "Haan and Clarks as comfortable mid-priced picks; Goodyear-welted soles can be resoled."),
]
_BRANDS_DEFAULT = ("Brands known for quality at fair prices include Uniqlo, J.Crew, Everlane, L.L.Bean, Patagonia, "
                   "Levi's, COS and Madewell, with Ralph Lauren and Barbour as long-lasting classics. Natural fabrics, "
                   "tight stitching and good returns matter more than the label.")


def _quality_brands(turn, ctx):
    for words, text in _BRANDS:
        for w in words:
            if (" " + w + " ") in turn.padded:
                return text
    return _BRANDS_DEFAULT


LOOK = ["look for", "what to look for", "what should i look for", "choose", "choosing", "pick the right",
        "find the right", "find a good", "what to consider", "things to consider", "how do i pick", "how to pick",
        "how do i choose", "how to choose", "worth it", "worth the money", "tips for buying", "buying tips",
        "before buying", "before i buy", "when buying", "when shopping", "shopping for", "what makes a good",
        "how do i find", "important", "what should i consider", "should i consider", "what do i need to know",
        "what should i know", "any tips", "any advice", "help me choose", "help me pick", "what matters",
        # "I'm looking for a new backpack, but I'm not sure where to start."
        "where to start", "where do i start", "where should i start", "where to begin", "where do i begin",
        "where should i begin", "help me decide"]
LIST_ASK = ["style", "styles", "trend*", "popular", "types of", "kinds of", "in fashion", "in style", "current",
            "brands", "brand"]


def _boots(turn, ctx):
    if has(turn, ["snow", "winter", "cold", "ice", "icy"]):
        return ("For snow, look for fully waterproof boots with insulation (200 to 400 g, or a rating for the cold you "
                "expect), a grippy lugged rubber sole, a gusseted tongue to keep snow out and room for thick socks. "
                "Sorel, Columbia, Kamik and The North Face make reliable pairs.")
    if has(turn, ["rain", "rainy", "wellies", "wellington", "wellingtons"]):
        return ("Good rain boots are natural rubber or neoprene with sealed seams, a grippy sole and enough room for "
                "warm socks; ankle styles are easier to wear daily, tall ones keep puddles out. Hunter, Bogs, Sperry and "
                "Kamik are popular picks.")
    if has(turn, ["hiking", "hike", "hikes", "trail", "trails", "trekking"]):
        return ("For hiking, look for waterproof uppers like Gore-Tex, ankle support, a grippy outsole such as Vibram, a "
                "snug heel and a thumb's width at the toe; try them on in the afternoon with hiking socks and break them "
                "in before a long trip. Merrell, Salomon, Keen and Lowa are popular.")
    return ("Look for full-grain leather, a Goodyear-welted or stitched sole that can be resoled, a snug heel with room "
            "for your toes, and decide between Chelsea boots (easy and sleek), lace-up work boots (sturdy) and chukkas or "
            "desert boots (casual). Blundstone, Red Wing, Thursday, Dr. Martens and Clarks are reliable.")


ENTRIES = [
    {"id": "fashion.shop.quality_brands",
     "any": ["brand", "brands", "label", "labels", "who makes", "companies", "company makes"],
     "also": [["quality", "well made", "last", "lasts", "long lasting", "durable", "hold up", "holds up"],
              ["t shirt*", "tshirt*", "tee", "tees", "jeans", "denim", "sweater*", "knitwear", "cashmere", "jumper*",
               "cardigan*", "boots", "socks", "underwear", "boxers", "briefs", "dress shoes", "leather shoes",
               "oxfords", "loafers", "clothes", "clothing", "basics"]],
     "not": ["phone*", "laptop*", "tv", "car", "cars", "appliance*", "furniture", "mattress*", "tool*", "food",
             "coffee", "dog", "cat", "tires", "luggage", "suitcase*"],
     "answers": [_quality_brands]},

    {"id": "fashion.shop.leather_jacket",
     "any": ["leather jacket", "leather jackets", "faux leather jacket*", "biker jacket*", "moto jacket*"],
     "also": [BUY],
     "not": CARE + ["style it", "wear it", "wear with", "how to style", "how to wear", "outfit*", "go with",
                    "popular styles", "types of"],
     "answers": ["Look for full-grain or top-grain leather, lambskin for softness or cowhide for toughness, rather "
                 "than 'genuine' or bonded leather, which are lower grades. It should be snug at the shoulders, with "
                 "sleeves ending at your wrist bone and room for a sweater, and sturdy metal zips. A black or dark "
                 "brown biker or cafe racer cut is the most versatile; AllSaints and Schott are classic picks."]},

    {"id": "fashion.shop.winter_coat",
     "any": ["winter coat*", "warm coat*", "winter jacket*", "warmest coat*", "warmest jacket*", "parka", "parkas",
             "down jacket*", "down coat*", "puffer coat*", "puffer jacket*", "coat for winter", "jacket for winter",
             "coat for cold", "jacket for cold", "coat for the cold", "warm jacket*"],
     "also": [BUY + ["warm*", "stay warm", "keep me warm", "cold", "freezing", "snow"]],
     "not": CARE + ["dog", "car", "popular styles", "types of", "trend*", "in style", "stylish", "style",
                    "styles"],
     "answers": ["For real warmth, choose a down or synthetic-insulated parka that covers your hips, with a hood, a "
                 "windproof and water-resistant shell and, for down, a fill power of 600 or more. For city wear, a "
                 "coat with at least 70% wool over a warm layer looks smarter. Uniqlo, Columbia, Patagonia, The North "
                 "Face and Canada Goose cover budgets from low to high."]},

    {"id": "fashion.shop.suit",
     "any": ["first suit", "suit color", "suit colour", "color suit", "colour suit", "one suit", "only one suit",
             "buy a suit", "buying a suit", "new suit", "get a suit", "getting a suit", "suit shopping",
             "shopping for a suit", "invest in a suit", "good suit", "a suit for", "suit for work",
             "suit should i get", "suit should i buy", "kind of suit", "type of suit"],
     "also": [["color*", "colour*", "first", "look for", "buy*", "choose", "choosing", "pick", "get", "should",
               "recommend*", "brand*", "where", "which", "what kind", "what type", "budget", "versatile",
               "suggest*", "tips", "advice", "consider"]],
     "not": CARE + ["rent*", "swimsuit*", "wetsuit*", "lawsuit*", "jumpsuit*", "tracksuit*", "suit me", "suit my",
                    "suits me", "tie", "ties", "shoes", "socks", "belt"],
     "answers": ["Start with navy or charcoal gray: both work for interviews, weddings, funerals and the office, and "
                 "pair with almost any shirt and tie. Choose a single-breasted, two-button jacket in a mid-weight wool "
                 "you can wear most of the year, buy for the shoulders, and budget for a tailor to fix the sleeves, "
                 "waist and hem. Suitsupply, Spier & Mackay and J.Crew are solid picks."]},

    {"id": "fashion.shop.budget",
     "any": ["on a budget", "budget", "cheap", "cheaply", "affordable", "affordably", "without spending",
             "spend less", "save money", "for less", "low cost", "tight budget", "broke", "inexpensive",
             "frugal", "without breaking the bank", "not a lot of money", "little money",
             # "My closet needs a refresh, but I don't have a lot of money."
             "have a lot of money", "have much money", "not much money", "without much money", "limited budget",
             "low budget", "student budget", "want to spend a lot", "want to spend much", "spending a fortune",
             "spend a fortune", "costs a fortune", "cost a fortune"],
     "also": [["wardrobe", "clothes", "clothing", "outfit*", "dress well", "dress better", "fashion", "stylish",
               "closet", "look good", "clothes shopping", "shopping for clothes", "style"]],
     "not": ["brand*", "store*", "shops", "where to buy", "where can i buy", "which stores", "wedding*", "travel*",
             "trip", "food", "groceries", "meal*", "dinner", "house", "home", "decor*", "gift*", "baby",
             "school uniform*", "funeral", "party", "app", "apps", "phone", "laptop", "hair"],
     "answers": ["Buy second-hand first, at thrift and consignment stores or on Vinted, Depop, Poshmark and ThredUp, "
                 "and get basics like tees, jeans and knits from Uniqlo, Old Navy or H&M. Shop end-of-season sales "
                 "with a short list of what you need, choose versatile neutrals that mix, and judge each buy by cost "
                 "per wear: a $60 jacket worn 100 times beats a $15 top worn twice."]},

    {"id": "fashion.shop.thrift",
     "any": ["thrift*", "secondhand", "second hand", "consignment store*", "consignment shop*", "vintage store*",
             "vintage shop*", "goodwill", "charity shop*", "op shop*", "salvation army"],
     "also": [["tips", "how to", "how do i", "what to look for", "advice", "best way", "find", "finds", "good at",
               "better at", "shopping", "first time", "secrets", "tricks"]],
     "not": ["sell*", "donate", "donating", "furniture", "book*", "car", "cars", "electronics", "phone*", "laptop*",
             "bike*", "baby gear", "toys", "kitchen", "decor", "store near", "near me", "open a", "start a",
             "business"],
     "answers": ["Go often and early in the week, when new stock goes out, and check every section, since men's, "
                 "women's and kids' racks all hide finds. Look for natural fabrics like wool, silk, linen and leather "
                 "and good brands, check seams, zips, armpits and hems for damage, and try things on or bring a tape "
                 "measure. Stores in wealthier neighborhoods often get the best donations."]},

    {"id": "fashion.shop.sell",
     "any": ["sell my clothes", "sell clothes", "selling clothes", "sell my old clothes", "sell old clothes",
             "sell used clothes", "sell my used clothes", "resell clothes", "reselling clothes", "sell designer",
             "sell my designer", "sell my shoes", "sell sneakers", "sell my sneakers", "sell my handbag*",
             "sell my purse*", "sell my bag*", "consign my", "sell clothing", "sell my clothing",
             "clothes i do not wear", "clothes i no longer wear"],
     "not": ["donate", "business", "start a", "open a", "brand", "my own clothing line"],
     "answers": ["Poshmark, Depop and Vinted are the easiest apps for everyday clothes, eBay works for everything, and "
                 "ThredUp sells for you if you mail in a bag, for a smaller cut. For designer pieces try The RealReal, "
                 "Vestiaire Collective or a local consignment store, and for sneakers StockX or GOAT. Clean, well-lit "
                 "photos and honest measurements sell faster."]},

    {"id": "fashion.shop.streetwear",
     "any": ["streetwear", "street wear", "hypebeast", "street style", "urban style", "skater style"],
     "also": [["start", "get into", "getting into", "begin", "beginner", "basics", "essentials", "how to", "how do i",
               "where", "tips", "dress", "outfit*", "look", "build", "advice", "wardrobe"]],
     "not": ["what is", "what does", "definition", "mean", "history", "photograph*"],
     "answers": ["Start with the basics: a few heavyweight graphic tees, a good hoodie, relaxed cargo pants or straight "
                 "jeans, and one pair of classic sneakers like Nike Dunks, Air Force 1s or New Balance 550s. Then "
                 "follow brands like Stussy, Carhartt WIP, Supreme, Palace, Kith and Aime Leon Dore, and build outfits "
                 "by pairing one statement piece with plain basics."]},

    {"id": "fashion.shop.quality",
     "any": ["good quality", "high quality", "well made", "quality clothes", "quality clothing", "cheaply made",
             "poorly made", "badly made", "tell if clothes", "tell if clothing", "signs of quality",
             "quality of clothes", "quality of clothing", "quality garment*", "last longer", "clothes that last",
             "clothing that lasts", "quality pieces", "quality fabric*",
             # "Refreshing my closet with pieces that will last."
             "pieces that last", "pieces that will last", "clothes that will last", "items that will last",
             "things that will last", "built to last", "last for years", "long lasting", "durable clothes",
             "durable clothing", "durable pieces"],
     "also": [["clothes", "clothing", "garment*", "shirt*", "jacket*", "coat*", "sweater*", "jeans", "dress",
               "dresses", "shoes", "fabric*", "tell", "check", "spot", "know if", "pieces"]],
     "not": ["brand*", "store*", "where", "food", "furniture", "sleep", "air", "water", "video", "photo*", "tool*",
             "mattress*", "coffee", "battery", "phone", "laptop", "car", "tires", "paint", "washing machine"],
     "answers": ["Check the fabric first: natural fibers like cotton, wool, linen and silk, or a dense weave that "
                 "doesn't let much light through, last longer. Then look at the seams, which should be straight, "
                 "tight and finished, with patterns lining up, sturdy buttons with spare thread, metal zips and some "
                 "extra seam allowance for alterations. Good pieces feel heavy and spring back when stretched."]},

    {"id": "fashion.shop.declutter",
     "any": ["declutter my closet", "declutter my wardrobe", "declutter closet", "declutter wardrobe",
             "declutter clothes", "declutter my clothes", "decluttering my closet", "decluttering my wardrobe",
             "clean out my closet", "clear out my wardrobe", "clear out my closet", "too many clothes",
             "closet clean out", "purge my closet", "purge my wardrobe", "get rid of clothes",
             "which clothes to keep", "what clothes to keep", "clothes to get rid of", "edit my wardrobe"],
     "answers": ["Take everything out and sort it into keep, sell or donate, repair and toss piles: keep what fits now, "
                 "what you love and what you've worn in the past year. Sell good pieces on Vinted or Poshmark and donate "
                 "the rest. Then hang everything facing one way and flip a hanger after each wear; after six months, "
                 "the unflipped ones can go."]},

    {"id": "fashion.shop.essentials",
     "any": ["every man", "every guy", "every woman", "every girl", "wardrobe essentials", "wardrobe staples",
             "wardrobe basics", "must have pieces", "must haves", "must have", "essential pieces", "key pieces",
             "build a wardrobe", "building a wardrobe", "start a wardrobe", "starter wardrobe", "capsule wardrobe",
             "basic wardrobe", "wardrobe from scratch", "new wardrobe", "start over with my wardrobe"],
     "also": [["wardrobe", "closet", "clothes", "clothing", "own", "have", "pieces", "start", "need"]],
     "not": ["kitchen", "tool*", "makeup", "skincare", "baby", "nursery", "camping", "hiking", "travel*", "pack*",
             "trip", "college dorm", "dorm", "accessor*",
             # "I'm keeping up with the trends. What are this season's must-haves?" wants trend pieces
             # (fashion.style.trends_into_style), not basics.
             "keep up with", "keeping up with", "latest trends", "fashion trends", "on trend"],
     "answers": [_essentials]},

    {"id": "fashion.shop.comfortable_shoes",
     "any": ["comfortable", "comfy", "comfiest", "comfort", "standing all day", "on my feet all day", "on my feet for",
             "walking all day", "do not hurt", "shoes for nurses", "shoes for teachers", "shoes for work",
             "all day",
             # commuting on foot: "What shoes should I wear for walking to work?"
             "walking to work", "walk to work", "walking around", "walk around", "lots of walking",
             "a lot of walking", "walking shoes", "shoes for walking", "standing", "stand all day", "commute",
             "commuting", "on the subway", "on the train", "for travel", "for traveling", "for travelling",
             "travel shoes", "long walk", "long walks", "for walking", "sightseeing"],
     "also": [["shoes", "shoe", "sneakers", "flats", "heels", "boots", "loafers", "footwear", "clogs", "pumps"]],
     "not": ["running", "hiking", "gym", "workout", "kids", "child", "son", "daughter", "dog", "plantar", "doctor",
             "pain", "bunion*", "clean*", "wash*", "smell*"],
     "weight": 0.2,
     "answers": [_comfy_shoes]},

    {"id": "fashion.shop.sunglasses",
     "any": ["sunglasses", "sunnies", "sun glasses", "shades"],
     "also": [LOOK + ["polarized", "uv", "uv400", "protect*", "expensive", "cheap", "good pair", "quality"]],
     "not": LIST_ASK + ["face shape", "my face", "round face", "square face", "lamp*", "window*", "paint*",
                        "of gray", "of grey", "invent*", "history"],
     "answers": ["Make sure they block 100% of UV rays (UV400), which matters more than price, and choose polarized "
                 "lenses to cut glare for driving and the beach. Gray lenses keep colors true, brown boost contrast, "
                 "and frames should suit your face shape and sit snugly without pinching. Ray-Ban, Oakley, Warby "
                 "Parker and Costa are reliable picks."]},

    {"id": "fashion.shop.watch",
     "any": ["watch", "watches", "wristwatch*", "timepiece*"],
     "also": [LOOK + ["automatic", "quartz", "mechanical", "movement", "first watch", "invest*", "good watch",
                      "nice watch", "quality"]],
     "not": LIST_ASK + ["smartwatch*", "smart watch*", "apple watch", "fitbit", "garmin", "watch party", "to watch",
                        "watch out", "watch my", "watch the", "watch a", "watch over", "bird watch*", "movie*", "show*",
                        "tv", "film*", "binge", "series", "netflix", "game", "watch for", "watch while"],
     "answers": ["Decide on the movement first: quartz is accurate, cheap and low-maintenance, while automatic "
                 "(mechanical) watches are the enthusiast's choice and need servicing every 5 to 10 years. A 36 to "
                 "42 mm case suits most wrists, sapphire crystal resists scratches, and 100 m water resistance covers "
                 "swimming. Seiko, Tissot, Orient, Casio and Hamilton offer great value."]},

    {"id": "fashion.shop.jeans",
     "any": ["jeans", "denim", "pair of jeans"],
     "also": [LOOK + ["new jeans", "good jeans", "best jeans", "perfect jeans", "right jeans", "perfect pair"]],
     "not": LIST_ASK + ["wear with", "go with", "goes with", "wash*", "fit properly", "how should", "shoes",
                        "jacket", "skirt", "shirt", "shorts", "wedding", "funeral", "invent*", "history",
                        "too long", "too tight", "too big"],
     "answers": ["Start with fit and rise: straight-leg is the most versatile cut, a mid or high rise is the most "
                 "comfortable, and the waist should fit without a belt. One to two percent elastane adds comfort while "
                 "100% cotton holds its shape and ages well, and a dark, even wash looks smartest. Try a few brands, "
                 "since Levi's, Madewell, Uniqlo and AGOLDE all fit differently."]},

    {"id": "fashion.shop.boots",
     "any": ["boots", "boot", "pair of boots", "rain boots", "snow boots", "hiking boots", "wellies"],
     "also": [LOOK + ["good pair", "last", "lasts", "durable", "invest*", "quality", "warmest", "waterproof"]],
     "not": LIST_ASK + ["car boot*", "boot camp*", "computer", "reboot", "go with", "wear with", "clean*", "polish*",
                        "break in", "breaking in", "smell*", "stretch*", "football boots", "soccer", "cowboy"],
     "answers": [_boots]},

    {"id": "fashion.shop.handbag",
     "any": ["handbag*", "purse*", "tote", "totes", "tote bag*", "crossbody", "work bag*", "everyday bag*",
             "designer bag*", "leather bag*"],
     "also": [LOOK + ["invest*", "first designer", "last", "durable", "good quality"]],
     "not": LIST_ASK + ["clean*", "care", "condition*", "organize*", "organise*", "what is in", "what to put",
                        "carry on", "luggage", "diaper"],
     "answers": ["Look for full-grain or top-grain leather, tight, even stitching, smooth zips and solid hardware, and a "
                 "lined interior with pockets. Pick the size and strap for your day, a tote that fits a laptop for work "
                 "or a crossbody for errands and travel, in a neutral that goes with everything. Coach, Longchamp, "
                 "Madewell and Polene are great mid-range picks."]},

    {"id": "fashion.shop.swimsuit",
     "any": ["swimsuit*", "bathing suit*", "swimwear", "bikini*", "one piece", "one pieces", "tankini*",
             "swim trunks", "board shorts"],
     "also": [LOOK + ["flatter*", "body type", "support", "supportive", "big bust", "tummy", "my body", "my figure",
                      "my shape", "curvy", "coverage", "modest", "tips", "advice", "confident"]],
     # "styles" alone is not here: "What are some flattering styles?" is this answer; "popular styles" is the list's.
     "not": ["trend*", "popular", "types of", "wash*", "clean*", "invent*", "history", "pool rules",
             "swim lesson*", "swimming lesson*"],
     "answers": ["Choose by what you want from it: underwire or a halter neck for bust support, ruching, high-waisted "
                 "bottoms or a one-piece with tummy control for coverage, and high-cut legs to lengthen your legs. "
                 "Look for chlorine-resistant fabric with at least 15% spandex, a full lining and adjustable straps, "
                 "and rinse it in cool water after every swim."]},

    {"id": "fashion.shop.rain_jacket",
     "any": ["raincoat*", "rain jacket*", "rain coat*", "waterproof jacket*", "rain shell*"],
     "also": [LOOK + ["good", "best", "breathable", "recommend*", "suggest*", "need", "new", "quality"]],
     "not": LIST_ASK + ["wash*", "clean*", "reproof*", "rewaterproof*", "dog", "kids", "toddler", "pack*"],
     "answers": ["Look for a fully waterproof shell, like Gore-Tex or a rating of 10,000 mm or more, with taped seams, "
                 "a hood with a brim, pit zips or vents so you don't overheat, and a length that covers your hips. "
                 "Patagonia's Torrentshell, The North Face, Marmot, Columbia and Rains are reliable across budgets."]},
]
