"""Wardrobe habits and everyday style questions: capsule wardrobe size, buying less, renting
clothes, making clothes last, wearing more color, general style tips (for men, women or anyone),
dressing professionally, what to wear working from home or on video calls, white after Labor Day,
denim on denim, upcycling, hemming without sewing, folding to save space, moth holes and
timeless pieces.

Shopping for one item, wardrobe essentials and decluttering are in shopping.py; care of one
fabric or item is in care.py.
"""

from ._shared import DECOR, WEAR, has

MEN = ["men", "man", "mens", "men's", "guy", "guys", "male", "gentleman", "gentlemen", "husband", "boyfriend"]
WOMEN = ["women", "woman", "womens", "women's", "lady", "ladies", "female", "girl", "girls", "wife", "girlfriend"]
# A star works only on a phrase's last word, so each form of "rent" is spelled out.
_RENTED = ["clothes", "clothing", "a dress", "dresses", "designer", "a designer", "designer clothes", "a gown",
           "outfits", "an outfit", "a suit", "a tux", "a tuxedo", "formal wear", "formalwear", "a formal",
           "a ball gown", "a prom dress", "a wedding guest dress"]
RENT = [verb + " " + thing for verb in ("rent", "renting", "rented", "rents") for thing in _RENTED]
CLOTHES = ["clothes", "clothing", "wardrobe", "closet", "outfit", "outfits", "garment*", "shirt*", "sweater*",
           "jeans", "trousers", "pants", "dress", "dresses", "fabric*", "wear", "wearing", "fashion"]


def _style_tips(turn, ctx):
    men, women = has(turn, MEN), has(turn, WOMEN)
    if men and not women:
        return ("Get the fit right first: shirts that end mid-fly, trousers with little or no break, and a tailor "
                "for hems and sleeves. Build around navy, gray, white and olive basics like dark jeans, chinos, oxford "
                "shirts, plain tees and a navy blazer, keep your shoes clean and your belt matched to them, and own "
                "fewer, better pieces rather than lots of cheap ones.")
    if women and not men:
        return ("Start with fit and a few quality basics, like tailored trousers, dark jeans, a white shirt, a fine "
                "knit, a blazer and a simple dress, in neutrals that mix. Then add personality one piece at a time, "
                "like a bold bag, earrings or shoes, define your waist with a belt or a tuck, and have trousers hemmed "
                "for the shoes you wear most.")
    return ("Fit matters more than price, so tailor key pieces and build on neutral basics like dark jeans, tailored "
            "trousers, a white shirt, plain tees, a knit sweater and a good jacket. Add one statement piece per "
            "outfit, match your leathers and metals, keep shoes clean, and wear the colors that suit your skin "
            "tone.")


ENTRIES = [
    {"id": "fashion.wardrobe.capsule_size",
     "any": ["how many pieces", "how many items", "how many clothes", "how many outfits", "number of pieces",
             "number of items", "how many things", "how many shirts", "how many pairs"],
     "also": [["capsule", "wardrobe", "closet", "clothes", "clothing", "own"]],
     "not": ["pack*", "suitcase", "trip", "travel*", "vacation", "holiday", "carry on", "luggage", "donate",
             "kids", "baby", "newborn", "toddler"],
     "answers": ["A typical capsule wardrobe has 30 to 40 pieces per season, counting shoes and outerwear but "
                 "usually not underwear, sleepwear or gym clothes. Stricter versions go smaller, like Project 333 "
                 "(33 items for three months) or the 10x10 challenge (10 pieces worn over 10 days). Build it on two "
                 "or three neutrals plus one or two accent colors so everything mixes."]},

    {"id": "fashion.wardrobe.buy_less",
     "any": ["stop buying", "buy less", "buying less", "buy fewer", "buying fewer", "shop less", "shopping less",
             "impulse buy*", "impulse shopping", "impulse purchase*", "shopping addiction", "shopaholic",
             "spend less on clothes", "spending less on clothes", "overspend*", "clothes i never wear",
             "clothes i do not wear", "things i never wear", "never end up wearing", "never wear them",
             "no buy", "shopping ban", "shopping habit*", "nothing to wear"],
     "also": [["clothes", "clothing", "fashion", "wardrobe", "closet", "outfits", "wear", "shopping"]],
     "not": ["grocer*", "food", "takeout", "coffee", "gadget*", "games", "makeup", "toys", "kids", "books",
             "wedding", "funeral", "interview*", "party", "date"],
     "answers": ["Shop from a list of real gaps, and before you buy anything ask whether it goes with at least three "
                 "things you own and whether you'd wear it 30 times. Wait 48 hours on anything you're unsure about, "
                 "unsubscribe from store emails and apps, and try a one-month no-buy to see what you actually reach "
                 "for."]},

    {"id": "fashion.wardrobe.rental",
     "any": RENT + ["clothing rental*", "clothes rental*", "rent the runway", "fashion rental*", "rental service*",
                    "nuuly", "by rotation", "borrow a dress", "borrowing a dress", "borrowed a dress"],
     "also": [["clothes", "clothing", "dress", "dresses", "outfit*", "gown*", "suit", "suits", "tux", "tuxedo*",
               "designer*", "fashion", "wardrobe", "wear", "formal*", "rent the runway", "nuuly", "by rotation"]],
     "not": ["car", "cars", "apartment*", "house", "equipment", "bike*", "storage", "boat*", "venue*",
             "costume*"],
     "answers": ["Clothing rental services like Rent the Runway, Nuuly and By Rotation lend designer pieces for a fee, "
                 "either for one event (usually a 4 to 8 day rental) or through a monthly subscription for a set "
                 "number of items. They handle the cleaning, you mail it back in a prepaid bag, and small accidents "
                 "are often covered. For suits and tuxedos, The Black Tux and Generation Tux rent by mail."]},

    {"id": "fashion.wardrobe.last_longer",
     "any": ["last longer", "clothes last", "clothing last", "make my clothes last", "extend the life", "lifespan of",
             "keep my clothes", "keep clothes", "take care of my clothes", "take care of clothes",
             "care for my clothes", "care for clothes", "looking new", "look new", "like new", "wear out",
             "wearing out", "worn out", "wears out"],
     "also": [CLOTHES],
     "not": ["shoe*", "sneaker*", "boots", "phone*", "battery", "car", "cars", "furniture", "tires", "tyres",
             "mattress*", "flowers", "bread", "produce", "lipstick", "makeup", "perfume", "tired", "exhausted",
             "baby", "toddler"] + DECOR,
     "answers": ["Wash less and more gently: wear jeans, sweaters and jackets several times between washes, turn "
                 "clothes inside out, use cold water and a mesh bag for delicates, and air-dry instead of tumble "
                 "drying, since heat wears out fibers and elastic. Hang shirts and tailoring on shaped hangers, fold "
                 "knits, and fix loose buttons, small holes and pilling early. Which pieces wear out fastest for you?"]},

    {"id": "fashion.wardrobe.more_color",
     "any": ["more color", "more colors", "more colour", "more colours", "more colorful", "more colourful",
             "wear color", "wear colors", "wearing color", "wearing colors", "wear bright", "wearing bright",
             "wear bold", "wearing bold", "add color", "add some color", "adding color", "pop of color",
             "pops of color", "colorful clothes", "colorful outfit*", "afraid of color", "scared of color",
             "nervous about color", "always wear black", "only wear black", "always wear neutrals",
             "only wear neutrals"],
     "also": [["wear", "wearing", "outfit*", "wardrobe", "clothes", "clothing", "dress", "style", "closet",
               "neutrals", "black", "fashion"]],
     "not": ["hair", "nails", "makeup", "garden*", "photo*", "art", "drawing", "food", "plate", "cake",
             "salad"] + DECOR,
     "answers": ["Start small: add color through accessories like a scarf, bag or sneakers, or one colored piece, like "
                 "a sweater, with your usual neutrals. Wear shades near your face that suit your undertone (jewel "
                 "tones like emerald, cobalt and burgundy flatter most people), and once that feels normal, pair "
                 "colors that sit next to each other on the color wheel, like blue and green."]},

    {"id": "fashion.wardrobe.style_tips",
     "any": ["fashion tips", "fashion tip", "style tips", "style tip", "styling tips", "fashion advice",
             "style advice", "styling advice", "fashion hacks", "style hacks", "fashion rules", "style rules",
             "dress well", "dressing well", "dress nicely", "dress nice", "dress stylish", "dress stylishly",
             "be stylish", "be more stylish", "fashion sense", "sense of style", "look sharp", "look good in clothes",
             "look stylish", "dress like a gentleman"],
     "not": ["hair*", "makeup", "nails", "interview*", "funeral", "wedding*", "photo*", "home", "decor*", "room",
             "baby", "babies", "toddler*", "kid", "kids", "dog*", "cat*", "cold", "winter", "summer", "hot",
             "rain*", "snow", "spring", "fall", "autumn", "body type", "body shape", "short", "tall", "petite",
             "plus size", "curvy", "older", "over 40", "over 50", "over 60", "budget", "cheap"],
     "answers": [_style_tips]},

    {"id": "fashion.wardrobe.professional",
     "any": ["dress professionally", "dress more professionally", "dressing professionally", "look professional",
             "look more professional", "looking professional", "professional wardrobe", "professional clothes",
             "professional clothing", "professional outfit*", "professional look", "work wardrobe",
             "office wardrobe", "work clothes", "office clothes", "dress for work", "dress for the office",
             "dressing for work", "dressing for the office", "polished at work", "dress better for work",
             "dress at work", "dress at the office"],
     "not": ["interview*", "first day", "new job", "uniform*", "nurse*", "scrubs", "construction", "safety",
             "hot", "summer", "winter", "cold", "remote", "home", "zoom", "video", "work out", "workout*",
             "working out", "gym", "linkedin", "headshot*", "photo*", "email*", "resume*", "voice", "phone"],
     "weight": 0.1,
     "answers": ["Build around tailored basics in neutral colors: well-fitting trousers or a knee-length skirt, "
                 "button-down shirts or blouses, fine knit sweaters, a blazer and polished leather shoes or loafers. "
                 "Keep everything pressed and well fitted, match the dressiest people in your office rather than the "
                 "most casual, and stick to simple jewelry or a good watch. What does your office usually wear?"]},

    {"id": "fashion.wardrobe.casual_friday",
     "any": ["casual friday*", "casual fridays", "dress down day*", "dress down friday*", "jeans day*",
             "dress down days"],
     "weight": 0.1,
     "answers": ["Casual Friday usually means a polished version of weekend wear: dark jeans or chinos with a "
                 "button-down, polo, fine knit or blouse, an optional blazer, and loafers, clean leather sneakers or "
                 "flats. Skip ripped jeans, athletic wear, flip-flops and graphic tees, and dress up if you have client "
                 "meetings."]},

    {"id": "fashion.wardrobe.work_from_home",
     "any": ["work from home", "working from home", "work remotely", "working remotely", "remote work",
             "home office", "wfh", "remote job", "work at home", "working at home"],
     "also": [WEAR + ["look professional", "get dressed", "getting dressed", "pajamas", "pyjamas", "sweatpants"]],
     "not": ["desk", "chair", "setup", "set up", "lighting", "internet", "wifi"],
     "weight": 0.15,
     "answers": ["Pick comfortable pieces that still look neat: soft knit trousers, joggers or dark jeans, a plain tee "
                 "or knit, and a collared shirt, blouse or cardigan you can throw on for video calls. Getting dressed, "
                 "even just out of pajamas, helps you switch into work mode, and solid colors look best on camera."]},

    {"id": "fashion.wardrobe.video_call",
     "any": ["video call*", "video interview*", "zoom", "zoom call*", "zoom meeting*", "zoom interview*",
             "teams call*", "teams meeting*", "virtual interview*", "online interview*", "remote interview*",
             "webcam", "on camera", "video meeting*", "virtual meeting*", "facetime", "skype"],
     "also": [WEAR + ["colors to wear", "color to wear", "what colors", "what color", "look good on"]],
     "weight": 0.15,
     "answers": ["Dress as you would in person, at least from the waist up: a solid shirt, blouse or blazer in "
                 "mid-tones like blue, green or burgundy looks best on camera, while bright white, black, tiny "
                 "stripes and busy patterns can wash you out or flicker. Wear real trousers in case you stand up, "
                 "and skip jewelry that clinks near the mic."]},

    {"id": "fashion.wardrobe.white_after_labor_day",
     "any": ["labor day", "labour day", "winter white*", "white in winter", "white in the winter", "white in fall",
             "white in the fall", "white in autumn", "white after", "white in the autumn"],
     "also": [["white", "wear", "wearing"]],
     "not": ["sale*", "weekend", "plans", "bbq", "barbecue", "parade", "off work", "bank*", "school", "mail",
             "wedding"],
     "answers": ["Yes, wear white whenever you like: the no-white-after-Labor-Day rule is an old etiquette idea from "
                 "the early 1900s that nobody follows now. In fall and winter, 'winter white' looks great in heavier "
                 "fabrics like wool, cashmere, corduroy and thick denim, paired with camel, gray or navy."]},

    {"id": "fashion.wardrobe.denim_on_denim",
     "any": ["denim on denim", "double denim", "denim with denim", "all denim", "head to toe denim",
             "canadian tuxedo", "jean jacket with jeans", "jeans with a denim jacket", "jeans with a jean jacket",
             "denim shirt with jeans", "jeans with a denim shirt", "denim and denim", "two denims",
             "denim jacket and jeans", "jean jacket and jeans", "denim shirt and jeans"],
     "weight": 0.1,
     "answers": ["Yes, denim on denim is back in style, and it's easy to get right: contrast the washes, like a light "
                 "denim shirt or jacket with dark jeans, or match one wash head to toe on purpose. Break it up with a "
                 "white or gray tee and brown leather boots or a belt, and avoid three slightly different blues. "
                 "Which washes do you have?"]},

    {"id": "fashion.wardrobe.upcycle",
     "any": ["upcycl*", "repurpos*", "refashion*", "diy clothes", "diy clothing", "old t shirts", "old shirts",
             "old jeans", "old clothes into", "turn old", "make new clothes", "reuse old clothes", "reuse clothes",
             "old sweaters"],
     "also": [["clothes", "clothing", "shirt*", "jeans", "t shirt*", "sweater*", "dress*", "fabric*", "wardrobe",
               "garment*"]],
     "not": ["furniture", "jar*", "bottle*", "pallet*", "tire*", "sell*", "donate*", "donation*", "charity"],
     "answers": ["Upcycling turns clothes you no longer wear into something new: crop old jeans into shorts or sew "
                 "them into a tote, turn T-shirts into tank tops, rags or a quilt, swap the buttons on a jacket, "
                 "patch or embroider over holes and stains, or dye a faded piece a darker color. Anything too worn "
                 "to save can go in a textile recycling bin. Do you sew, or would you rather skip the needle?"]},

    {"id": "fashion.wardrobe.hem_no_sew",
     "any": ["hem", "hems", "hemming", "hem tape", "hemming tape", "shorten*"],
     "also": [["without sewing", "no sew", "without a sewing machine", "without a needle", "without stitching",
               "tape", "iron on", "fusible", "glue", "quick fix", "temporary", "temporarily", "safety pin*",
               "do not sew", "cannot sew", "can not sew"],
              ["pants", "trousers", "jeans", "dress", "dresses", "skirt*", "sleeve*", "hem", "hems", "hemming",
               "leggings", "shorts", "slacks", "chinos"]],
     "not": ["curtain*", "drape*", "tablecloth*", "dog", "leash"],
     "answers": ["Use iron-on hemming tape (fusible web): fold the hem up to the length you want and press a crease, "
                 "slip the tape inside the fold, then press with a hot iron through a damp cloth for about 10 "
                 "seconds per section and let it cool. For a quick temporary fix, double-sided fashion tape, fabric "
                 "glue or a few safety pins on the inside work too. How much do you need to take up?"]},

    {"id": "fashion.wardrobe.fold",
     "any": ["fold*"],
     "also": [["clothes", "clothing", "shirts", "t shirts", "tees", "jeans", "sweaters", "pants", "trousers",
               "leggings", "socks", "underwear", "laundry"]],
     "not": ["pocket square*", "suitcase", "pack*", "luggage", "carry on", "fitted sheet*", "napkin*", "paper",
             "origami", "chair*", "table*", "stroller*", "map*", "towel*", "flag*", "bed sheet*", "sheets",
             "business", "poker", "trip", "trips", "travel*", "vacation*", "holiday*", "flight*"],
     "weight": 0.1,
     "answers": ["Use the file fold: fold each piece into a small rectangle that stands up on its own, then line them "
                 "up on edge in the drawer like files, so you can see everything and nothing gets buried. Roll "
                 "T-shirts, leggings and knits for shallow drawers, hang anything that wrinkles, and add drawer "
                 "dividers or small boxes to keep the rows upright. Are you working with drawers or shelves?"]},

    {"id": "fashion.wardrobe.moth_holes",
     "any": ["moth hole*", "holes from moths", "moth damage*", "moth eaten", "moths ate", "eaten by moths",
             "moths have eaten", "moths got", "holes in my sweater*", "hole in my sweater", "hole in a sweater",
             "holes in sweaters", "hole in my jumper", "hole in my cardigan", "holes in my wool", "hole in my wool",
             "holes in my cashmere", "hole in my cashmere", "darn a sweater", "darning", "darn a hole"],
     "weight": 0.1,
     "answers": ["Small moth holes can be darned with matching yarn or hidden with an iron-on knit patch or a bit of "
                 "embroidery, and a tailor or invisible-mending service can reweave bigger ones. Then freeze the "
                 "piece in a sealed bag for 72 hours to kill any eggs, vacuum the closet, and store knits clean in "
                 "sealed bags with cedar or lavender."]},

    {"id": "fashion.wardrobe.vintage_where",
     "any": ["vintage", "vintage clothes", "vintage clothing", "retro clothes", "secondhand designer"],
     "also": [["where", "buy", "buying", "shop", "shopping", "find", "store*", "online", "sites", "websites"]],
     "not": ["near me", "nearby", "car", "cars", "wine", "furniture", "decor*", "guitar*", "watch*", "camera*",
             "toys", "records", "vinyl", "jewelry", "sell*", "selling", "comics", "games", "consoles",
             "brand*", "label*"],  # "which vintage brands are worth looking for": fashion.vintage.brands
     "answers": ["Good places for vintage are local vintage and thrift shops, flea markets and estate sales, and online "
                 "Etsy, eBay, Depop and Vinted, plus curated sellers like Beyond Retro. Know your measurements, since "
                 "vintage sizes run small, check the seams, zips and underarms, and ask about returns before you "
                 "buy."]},

    {"id": "fashion.wardrobe.event_dress",
     "any": ["keep my dress", "keep the dress", "keep a dress", "dress looking good", "dress looking nice",
             "dress looking fresh", "dress from wrinkling", "dress wrinkle free", "dress from creasing", "keep my gown",
             "gown looking", "outfit looking good", "keep my outfit", "outfit looking nice", "outfit looking fresh",
             "dress stays nice", "dress stay nice", "dress clean all day"],
     "not": ["suit", "suits", "tux", "tuxedo"],
     "answers": ["Hang it in a breathable garment bag, steam out creases the day before (or hang it in a steamy "
                 "bathroom), and get dressed last so it stays clean. On the day, carry a stain pen, safety pins and "
                 "fashion tape, sit carefully, and blot any spill right away instead of rubbing. What's the dress made of?"]},

    {"id": "fashion.wardrobe.how_often_buy",
     "any": ["how often should i buy", "how often should you buy", "how often do people buy", "how often to buy",
             "how often should i replace", "how often should you replace", "when should i replace",
             "how often to replace", "how long should clothes last", "how long do clothes last"],
     "also": [["clothes", "clothing", "wardrobe", "shirts", "jeans", "underwear", "socks", "bras", "bra", "shoes",
               "sneakers", "outfits"]],
     "not": ["running shoes", "toothbrush*", "mattress*", "pillow*", "phone*", "tires", "car", "towels"],
     "answers": ["There's no set rule: replace things as they wear out rather than on a schedule. As a guide, socks and "
                 "underwear every 6 to 12 months, bras every 6 to 12 months of regular wear, tees every year or two, "
                 "jeans every few years, and good coats and leather shoes 5 to 10 years with care."]},

    {"id": "fashion.wardrobe.shoe_count",
     "any": ["pairs of shoes", "pair of shoes", "shoes", "sneakers"],
     "also": [["how many", "number of"]],
     "not": ["kids", "child*", "baby", "toddler*", "donate*", "running", "store*", "organiz*", "rack", "size*",
             "cost*", "price*", "brand*"],
     "weight": 0.1,
     "answers": ["Most people do well with 5 to 8 pairs: everyday sneakers, a dressy pair like oxfords, loafers or "
                 "heels, comfortable flats or loafers for work, boots for cold or rain, sandals for summer, and "
                 "athletic shoes. Rotating pairs lets each one dry out and last longer."]},

    {"id": "fashion.wardrobe.timeless",
     "any": ["timeless piece*", "timeless item*", "timeless clothes", "timeless clothing", "timeless fashion",
             "timeless wardrobe", "timeless style", "classic pieces", "classic items", "investment piece*",
             "never go out of style", "never goes out of style", "always in style", "classic wardrobe",
             "never out of style", "pieces that last"],
     "not": ["hair*", "furniture", "decor*", "car", "cars", "music", "song*", "movie*", "watch brand*"],
     "answers": ["Pieces that never go out of style are a trench coat, a navy blazer, a crisp white shirt, dark "
                 "straight-leg jeans, a little black dress, a camel or navy wool coat, a cashmere crewneck, a leather "
                 "jacket, white leather sneakers, loafers and a simple leather bag or watch. Buy these in good "
                 "fabric and the best fit you can afford."]},
]
