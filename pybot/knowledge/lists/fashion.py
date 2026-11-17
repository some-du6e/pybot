"""Fashion: clothes, shoes, bags, colors, brands and styles."""

# Items with rows of their own: the general and seasonal trend rows step aside when one is named
# ("I'm looking for a new backpack. What are some stylish options?").
ITEM_ROWS = ["backpack*", "bag", "bags", "handbag*", "purse*", "wallet*", "watches", "sunglasses", "glasses", "hat", "hats", "beanie*", "cap", "caps", "scarf", "scarves", "gloves", "jewelry", "earrings", "necklace*", "coat", "coats", "parka*", "puffer*", "boots", "sandals", "sneakers", "swimsuit*", "swimwear", "bikini*", "perfume*", "fragrance*", "belt", "belts", "tie", "ties", "necktie*", "shorts",
             "sock", "socks", "glove", "mittens", "vest", "vests", "waistcoat*", "jumpsuit*", "romper*", "slipper",
             "slippers", "heels", "pumps", "flats", "ring", "rings", "polo shirt*", "polos", "sweater", "sweaters",
             "cardigan*", "knitwear", "blazer", "blazers", "denim jacket*", "jean jacket*", "leggings", "raincoat*",
             "rain jacket*", "eyeglasses", "accessor*",
             # rows in fashion_items.py
             "shirt", "shirts", "blouse*", "button down*", "dress shirt*", "chinos", "khakis", "tank top*",
             "camisole*", "crop top*", "mules", "clogs", "cufflink*", "belt bag*", "fanny pack*", "bum bag*",
             "tracksuit*", "sweatsuit*", "sports bra*", "robe", "robes", "bathrobe*", "underwear", "boxers",
             "boxer brief*", "briefcase*", "work bag*", "laptop bag*", "messenger bag*", "headband*",
             "claw clip*", "scrunchie*", "hair accessor*", "bow tie*", "engagement ring*", "wedding band*",
             "wedding ring*", "tights", "stockings", "pantyhose", "umbrella*", "boat shoe*", "sarong*", "kaftan*",
             "swim cover*", "rash guard*", "bra", "bras", "shapewear", "spanx", "scrubs", "duffel*", "weekender*",
             "travel bag*", "lipstick*", "lip gloss*", "nail polish*", "makeup", "sundress*", "windbreaker*",
             "shacket*", "beret*", "anklet*", "pendant*", "corduroy*", "graphic tee*", "kids clothes",
             "toddler clothes", "baby clothes", "flower girl*"]

# "I'm looking for new shoes for my husband. What are some popular styles?": rows below answer men with
# men's pieces (no mom jeans, ballet flats or statement earrings). Messages about both keep the general list.
_MEN = frozenset(["men", "man", "mens", "men's", "guy", "guys", "male", "gentleman", "gentlemen", "husband",
                  "boyfriend", "dad", "father", "brother", "menswear"])
_WOMEN = frozenset(["women", "woman", "womens", "women's", "lady", "ladies", "girl", "girls", "female", "wife",
                    "girlfriend"])


def _by_gender(general, men):
    def answer(turn, ctx):
        words = turn.wordset
        return men if words & _MEN and not words & _WOMEN else general
    return answer


# Colored things that are not outfits: "What's the best color for a car in summer?", "What color helmet is most
# visible in winter?", "Which colors are in for Christmas decorations?" get no seasonal wardrobe palette.
NOT_OUTFIT_COLORS = ["car", "cars", "truck*", "suv", "suvs", "van", "vans", "vehicle*", "bike", "bikes", "bicycle*",
                     "motorcycle*", "scooter*", "helmet*", "boat*", "paint*", "wall", "walls", "room", "rooms",
                     "house", "home", "kitchen*", "bedroom*", "bathroom*", "living room", "decor*", "furniture",
                     "couch*", "sofa*", "curtain*", "rug", "rugs", "door", "doors", "cabinet*", "porch*", "deck",
                     "fence*", "garden*", "flower*", "plant*", "tulip*", "nail*", "hair*", "makeup", "lipstick*",
                     "eyeshadow*", "cake*", "frosting", "icing", "cookie*", "wedding theme*", "wedding colors",
                     "party theme*", "table setting*", "tablescape*", "invitation*", "logo*", "website*",
                     "graphic*", "poster*", "phone*", "light", "lights", "ornament*", "wrapping", "candle*",
                     "sky", "sunset*", "bird*", "foliage"]

# Brands for one kind of item: (item words, answer). The brand row below picks the first item the
# message names, so "What are some popular handbag brands?" gets brands, not handbag styles.
_ITEM_BRANDS = [
    (["handbag", "handbags", "purse", "purses", "tote", "totes", "crossbody"],
     "Popular handbag brands range from Coach, Michael Kors, Kate Spade and Tory Burch (accessible) and Longchamp, "
     "Polene and Mulberry (mid-range) to Louis Vuitton, Gucci, Prada, Chanel and Hermes for luxury. Coach and "
     "Longchamp totes are classic everyday picks."),
    (["jeans", "denim"],
     "Popular jeans brands are Levi's (the 501 and 511 are classics), Wrangler and Lee, Madewell, AGOLDE, Abercrombie "
     "and Good American for women's fits, Uniqlo and Gap for budget basics, and A.P.C. and Nudie for raw denim."),
    (["hiking boots", "hiking boot", "hiking shoes", "trail shoes", "walking boots", "hiking footwear"],
     "Popular hiking boot brands are Merrell (the Moab is a bestseller), Salomon, Keen, Columbia and Vasque, with "
     "Lowa, Scarpa and La Sportiva for serious mountain boots. Try them on late in the day with your hiking socks."),
    (["boots", "boot", "booties"],
     "Popular boot brands are Dr. Martens, Timberland, Blundstone, Red Wing, Clarks, UGG and Sorel, with Frye and "
     "Thursday Boot Co. for leather boots and Sam Edelman and Steve Madden for women's fashion boots."),
    (["jewelry", "jewellery", "necklace", "necklaces", "earrings", "bracelet", "bracelets", "rings"],
     "Popular jewelry brands range from Mejuri, Pandora, Kendra Scott and Monica Vinader for everyday gold and silver "
     "to Swarovski for sparkle and Tiffany & Co., Cartier and Van Cleef & Arpels for luxury pieces."),
    (["swimsuit", "swimsuits", "swimwear", "bikini", "bikinis", "bathing suit", "bathing suits", "swim trunks"],
     "Popular swimwear brands are Speedo and TYR for swimming, Seafolly, Billabong, Roxy and Solid & Striped for beach "
     "styles, Andie and Summersalt for supportive one-pieces, and Aerie and Cupshe for budget picks."),
    (["sunglasses", "shades", "eyewear"],
     "Popular sunglasses brands are Ray-Ban (the Wayfarer and Aviator), Oakley for sport, Persol, Maui Jim and Costa "
     "for polarized lenses, Warby Parker and Quay for affordable styles, and Gucci, Prada and Tom Ford for designer "
     "frames."),
    (["suit", "suits", "tuxedo", "tuxedos"],
     "Popular suit brands are Suitsupply and Spier & Mackay (great value), J.Crew, Banana Republic and Indochino (made "
     "to measure), Hugo Boss and Brooks Brothers (classic), and Tom Ford and Zegna at the luxury end."),
    (["dress shoes", "oxfords", "heels", "pumps"],
     "Popular dress shoe brands are Allen Edmonds, Cole Haan, Johnston & Murphy, Loake and Meermin for men, and Sam "
     "Edelman, Stuart Weitzman, Naturalizer and Steve Madden for women's heels and flats."),
    (["dress", "dresses", "gown", "gowns"],
     "Popular dress brands are Reformation, Free People, Anthropologie, ASOS and & Other Stories for everyday and "
     "occasion dresses, Zara and H&M for affordable trends, and Self-Portrait and Diane von Furstenberg (the wrap "
     "dress) for special events."),
    (["coat", "coats", "parka", "parkas", "puffer", "puffers", "winter jacket", "winter jackets"],
     "Popular winter coat brands are The North Face, Patagonia, Columbia and Uniqlo for everyday warmth, Canada Goose, "
     "Moncler and Arc'teryx at the high end, and Aritzia's Super Puff for style; Max Mara is famous for wool coats."),
    (["jacket", "jackets"],
     "Popular jacket brands are The North Face, Patagonia and Columbia for outdoor jackets, Levi's for denim, AllSaints "
     "and Schott for leather, Barbour for waxed cotton, and Zara and Uniqlo for affordable everyday styles."),
    (["lingerie", "bra", "bras", "underwear"],
     "Popular lingerie brands are Victoria's Secret, Aerie, Savage X Fenty and Skims, ThirdLove and Natori for "
     "well-fitting bras, Calvin Klein for basics, and Agent Provocateur and La Perla for luxury."),
    (["sweater", "sweaters", "knitwear", "cardigan", "cardigans", "jumper", "jumpers"],
     "Popular sweater brands are Uniqlo (merino and cashmere at low prices), J.Crew, Everlane and Quince (affordable "
     "cashmere), L.L.Bean and Patagonia for cozy knits, and Naadam and Ralph Lauren for classic, long-lasting pieces."),
    (["hoodie", "hoodies", "sweatshirt", "sweatshirts"],
     "Popular hoodie and sweatshirt brands are Champion, Carhartt, Nike, Adidas and Russell Athletic for classics, "
     "Essentials by Fear of God and Stussy for streetwear, and Uniqlo, Gap and Hanes for affordable basics."),
    (["sandal", "sandals", "flip flops", "slides"],
     "Popular sandal brands are Birkenstock (the Arizona slide), Teva and Chaco for sporty sandals, Havaianas for "
     "flip-flops, Ancient Greek Sandals and Sam Edelman for dressier pairs, and Clarks and Vionic for comfort."),
    (["loafers", "loafer", "moccasins"],
     "Popular loafer brands are G.H. Bass (the Weejun penny loafer), Gucci (the horsebit), Sebago, Cole Haan and Allen "
     "Edmonds, with Sam Edelman and Dr. Martens for women's and chunky styles."),
    (["pajamas", "pyjamas", "pajama", "loungewear", "sleepwear"],
     "Popular pajama and loungewear brands are Eberjey, Lake Pajamas and Skims for soft sets, Barefoot Dreams for cozy "
     "knits, Brooklinen and Parachute for cotton and linen, and Old Navy and Gap for budget picks."),
    (["hat", "hats", "cap", "caps", "beanie", "beanies"],
     "Popular hat brands are New Era and '47 for baseball caps, Carhartt for beanies, Kangol for berets and bucket "
     "hats, Stetson for cowboy hats and fedoras, and Brixton and Lack of Color for fedoras and wide brims."),
    (["scarf", "scarves"],
     "Popular scarf brands are Acne Studios and Johnstons of Elgin for wool, Burberry for the classic check, Hermes "
     "for silk squares, and Uniqlo, J.Crew and Madewell for affordable everyday scarves."),
]
_STREETWEAR_BRANDS = ("Popular streetwear brands are Supreme, Stussy, Palace and A Bathing Ape (BAPE), Off-White and "
                      "Fear of God (and its cheaper Essentials line), Kith, Carhartt WIP, Aime Leon Dore and Corteiz, "
                      "plus Nike, Jordan and Adidas for sneakers. Stussy and Carhartt WIP are the easiest place to "
                      "start on a budget.")
# Brands for a style: "...fashion brands to check out? I like minimalist styles." (streetwear has its own row)
_STYLE_BRANDS = [
    (["streetwear", "street wear", "street style", "hypebeast", "skater"], _STREETWEAR_BRANDS),
    (["minimalist", "minimalism", "clean lines", "scandinavian"],
     "For minimalist style, try COS, Arket, Uniqlo U and Everlane for affordable basics, Aritzia, Vince and Theory in "
     "the middle, and Toteme, The Row and Jil Sander at the luxury end, all built on clean cuts and neutral colors."),
    (["boho", "bohemian", "hippie", "flowy"],
     "For boho style, try Free People, Anthropologie, Faithfull the Brand, Spell, Doen and Ulla Johnson for flowy "
     "dresses, prints and embroidery, with Mango and H&M for cheaper versions of the look."),
    (["preppy", "ivy league", "old money", "country club"],
     "For preppy style, try Ralph Lauren, J.Crew, Brooks Brothers, Vineyard Vines, Tommy Hilfiger and Lacoste, with "
     "Abercrombie and Gap for cheaper oxford shirts, chinos, polos and cable knits."),
    (["plus size", "plus sized", "curvy", "extended sizes", "extended sizing", "bigger sizes", "larger sizes"],
     "Popular plus-size brands are Torrid, Eloquii, Universal Standard, Lane Bryant, ASOS Curve and Good American, "
     "with Old Navy, Madewell and J.Crew offering extended sizes in their regular styles."),
]
_ITEM_BRANDS += _STYLE_BRANDS
# "Which clothing brands would you suggest for my husband?"
_BRAND_MEN = ("Brands worth checking out for men are Uniqlo and J.Crew for basics, Buck Mason and Todd Snyder for "
              "elevated classics, Taylor Stitch and Faherty for casual shirts, Bonobos for chinos and suits, COS and "
              "Arket for minimal pieces, and Carhartt WIP and Stussy for streetwear.")
_BRAND_DEFAULT = ("Popular clothing brands range from Uniqlo, H&M and Old Navy for budget basics to Levi's, J.Crew, "
                  "Madewell and Everlane in the mid-range and Ralph Lauren, Burberry and Gucci at the high end.")


_BRANDS_GENERAL = ("Brands worth checking out are Uniqlo and Everlane for quality basics, Zara and H&M for affordable "
                   "trends, Reformation and Ganni for fresh, playful pieces, COS, Aritzia and & Other Stories for "
                   "modern minimalist style, Levi's and Madewell for denim, and Patagonia for outdoor-inspired wear.")


def _style_brands(turn):
    """The brands for a style the message names (streetwear, minimalist, boho, preppy, plus size), or ""."""
    for words, text in _STYLE_BRANDS:
        if any((" " + w + " ") in turn.padded for w in words):
            return text
    return ""


def _fashion_brands(turn, ctx):
    words = turn.wordset
    style = _style_brands(turn)
    if style:
        return style
    if words & _MEN and not words & _WOMEN:
        return _BRAND_MEN
    return _BRANDS_GENERAL


_LOUNGE = ("Popular loungewear includes joggers or sweatpants, hoodies and sweatshirts, soft cotton T-shirts, leggings, "
           "matching knit lounge sets, pajama sets and cozy cardigans. Look for soft, breathable fabrics like cotton, "
           "modal or fleece.")
# "Comfy clothes to lounge in at home: which brands are good?"
_LOUNGE_BRANDS = ("For comfy clothes at home, popular brands are Skims and Barefoot Dreams for ultra-soft sets, "
                  "Lululemon, Vuori and Alo for joggers and hoodies, Eberjey for pajamas, and Uniqlo, Aerie, Gap and "
                  "Old Navy for affordable basics in cotton, modal or fleece.")
_BRAND_WORDS = frozenset(["brand", "brands", "label", "labels", "companies", "company", "makers"])


def _loungewear(turn, ctx):
    if set((turn.focus or "").split()) & _BRAND_WORDS:
        return _LOUNGE_BRANDS
    return _LOUNGE


_TRENDS = ("Styles that keep coming back are wide-leg trousers, oversized blazers, straight-leg jeans, white sneakers, "
           "trench coats, slip skirts and quiet-luxury basics in neutral tones, with pops of color like burgundy or "
           "cobalt. Adding one trendy piece to classic basics is the easiest way to look current.")
# "Tell me about trends in menswear. What's popular?"
_TRENDS_MEN = ("Men's styles that keep coming back are straight and relaxed jeans, pleated trousers, overshirts and "
               "chore jackets, knit polos and quarter-zips, white leather or retro sneakers, and loafers, in earthy "
               "browns, olive, navy and cream. A good overshirt over a plain tee is an easy upgrade.")
_TRENDS_TEENS = ("Teens love baggy jeans and cargo pants, oversized hoodies and graphic tees, retro sneakers like "
                 "Adidas Sambas and Nike Dunks, mini Uggs, sporty pieces from Lululemon and Nike, and thrifted "
                 "vintage finds. Comfort and a relaxed fit matter more than any one brand.")
_TEENS = frozenset(["teen", "teens", "teenager", "teenagers", "tween", "tweens", "teenage"])


def _trends(turn, ctx):
    words = turn.wordset
    if words & _TEENS:
        return _TRENDS_TEENS
    if words & _MEN and not words & _WOMEN:
        return _TRENDS_MEN
    return _TRENDS


def _item_brands(turn, ctx):
    for words, text in _ITEM_BRANDS:
        for w in words:
            if (" " + w + " ") in turn.padded:
                return text
    return _BRAND_DEFAULT


LISTS = [
    {"id": "fashion.handbags",
     "any": ["handbag*", "purse*", "tote*", "clutch*", "crossbody*", "shoulder bag*", "designer bag*"],
     "answers": ["Popular handbag styles are the tote (roomy, great for work), crossbody (hands-free and "
                 "secure), shoulder bag, satchel, clutch for evenings, hobo bag, bucket bag and mini backpack. "
                 "A neutral crossbody or tote in black, tan or cream goes with almost everything."]},
    {"id": "fashion.jeans",
     "any": ["jean", "jeans", "denim"],
     "answers": [_by_gender(
         "Popular jean styles are straight-leg, skinny, slim, bootcut, wide-leg, flared, mom jeans, boyfriend jeans "
         "and relaxed or baggy fits. Straight-leg and wide-leg are the most versatile, and a dark wash looks "
         "smartest for going out or the office.",
         "Popular men's jean fits are straight-leg (Levi's 501 is the classic), slim, slim-tapered, athletic "
         "(roomier in the thigh), relaxed and loose or baggy fits, plus bootcut to wear over boots. A dark "
         "straight or slim-tapered pair is the most versatile, from the office to the weekend.")]},
    {"id": "fashion.loafers",
     "any": ["loafer*", "moccasin*"],
     "answers": ["Popular loafer styles are penny loafers (the classic strap with a slot), tassel loafers, "
                 "horsebit loafers (with a metal bar, made famous by Gucci), chunky lug-sole loafers and soft "
                 "driving moccasins. Brown or black leather penny loafers are the most versatile."]},
    {"id": "fashion.shoes",
     "any": ["shoe", "shoes", "footwear", "shoe style*", "types of shoe*"],
     "not": ["athletic", "running", "gym", "sport*", "dress shoe*", "formal", "hiking", "basketball",
             "tennis shoe*", "work shoe*", "horse*", "brand*",
             # "What shoes are best for driving?" is about pedals and grip, not styles: shoes for a purpose
             # get the comfort, occasion and gear entries, and this row keeps "what styles are popular?"
             "driving", "drive", "drivers", "pedal*", "flight attendant*", "cycling", "biking", "flat feet",
             "plantar*", "best for", "good for", "best shoes", "good shoes", "suitable", "safest", "safe",
             "most comfortable", "for walking", "for travel", "for traveling", "for travelling", "airport",
             "security", "skateboard*", "longboard*", "scooter*", "truck*", "delivery", "pilot*", "uber",
             "should i wear", "should we wear", "do i wear", "can i wear", "to wear", "wear on", "wear in"],
     "answers": [_by_gender(
         "Popular shoe styles include white sneakers, loafers, ankle boots, Chelsea boots, ballet flats, sandals, "
         "mules and classic pumps. A pair of white leather sneakers and some ankle boots cover most casual outfits.",
         "Popular men's shoe styles include white leather sneakers, penny loafers, Chelsea and desert boots, "
         "oxfords and derbies for dressing up, and boat shoes or slides for summer. White sneakers plus brown "
         "leather boots or loafers cover most outfits.")]},
    {"id": "fashion.athletic_shoes",
     "any": ["athletic shoe*", "running shoe*", "sneaker*", "trainers", "tennis shoe*", "sports shoe*",
             "gym shoe*", "workout shoe*", "athletic footwear", "shoe brand*", "running sneaker*"],
     "answers": ["Popular athletic shoe brands are Nike, Adidas, New Balance, Asics, Brooks, Hoka and "
                 "Saucony. For running, Brooks, Asics and Hoka are known for comfort and support, while Nike "
                 "and Adidas lead for everyday sneakers. A running store can check your gait and fit."],
     "pick": "The best pair is the one that fits your foot: try a few on at a running store, ideally late in the day."},
    {"id": "fashion.dress_shoes",
     "any": ["dress shoe*", "formal shoe*", "oxford*", "brogue*"],
     "answers": ["Classic dress shoes are Oxfords (the most formal, with closed lacing), Derbys, brogues, monk "
                 "straps and leather loafers. A pair of black or dark brown leather Oxfords works for "
                 "weddings, interviews and the office."]},
    {"id": "fashion.boots",
     "any": ["boot", "boots", "bootie*"],
     "not": ["car boot*", "boot camp*", "computer", "hiking"],
     "answers": [_by_gender(
         "Popular boot styles are Chelsea boots, ankle boots, combat boots, knee-high boots, lace-up work boots like "
         "Timberlands, cowboy boots and shearling boots like Uggs. Chelsea and ankle boots are the easiest to wear "
         "with jeans or dresses.",
         "Popular men's boot styles are Chelsea boots, chukka and desert boots, lace-up work boots like Red Wing and "
         "Timberland, combat boots like Dr. Martens, and cowboy boots. A brown leather or suede Chelsea or chukka is "
         "the easiest to wear with jeans and chinos.")]},
    {"id": "fashion.seasonal_colors_fall",
     "any": ["color*", "colour*", "shade*", "palette*"],
     "also": [["fall", "autumn"]],
     "not": ["leaves", "leaf", "tree*"] + NOT_OUTFIT_COLORS,
     "answers": ["Classic fall colors are burgundy and deep wine, rust and burnt orange, olive and forest "
                 "green, mustard yellow, camel and chocolate brown, with navy and charcoal as neutrals. A camel "
                 "coat or a burgundy sweater is an easy way to wear them."]},
    {"id": "fashion.seasonal_colors_spring",
     "any": ["color*", "colour*", "shade*", "palette*"],
     "also": [["spring", "summer"]],
     "not": NOT_OUTFIT_COLORS,
     "answers": ["Spring and summer favorites are soft pastels like lavender, mint and baby blue, crisp white, "
                 "butter yellow, coral, sage green and bright cobalt. Pair one bright shade with white or "
                 "beige for an easy fresh look."]},
    {"id": "fashion.seasonal_colors_winter",
     "any": ["color*", "colour*", "shade*", "palette*"],
     "also": [["winter", "holiday season", "christmas"]],
     "not": NOT_OUTFIT_COLORS,
     "answers": ["Winter wardrobes lean on black, charcoal, navy and camel, with jewel tones like emerald, "
                 "sapphire and deep burgundy, and icy white or cream for contrast. A jewel-tone sweater or "
                 "scarf brightens a dark coat."]},
    {"id": "fashion.scarves",
     "any": ["scarf", "scarves", "shawl*", "pashmina*"],
     "answers": ["The most popular scarf colors are camel, cream, gray, black, burgundy and classic plaid, which go "
                 "with almost any coat, plus a bright red or mustard for a pop of color. Chunky knit and blanket "
                 "scarves are the cozy winter picks, while silk squares and light cotton wraps suit spring."]},
    {"id": "fashion.trends",
     "any": ["fashion trend*", "trend*", "in style", "in fashion", "fashionable", "runway*", "fashion look*",
             "what people are wearing", "stylish"],
     "not": ["music", "tech*", "food", "diet*", "fitness", "workout*", "hair*", "nail*", "makeup", "decor*",
             "interior*", "home", "stock*", "market*", "social media", "video*", "song*",
             # "art trends", "travel trends", "baby name trends" are other areas
             "art", "arts", "artist*", "painting*", "drawing*", "photograph*", "architecture", "graphic design",
             "web design", "car", "cars", "travel*", "tourism", "baby name*", "education*", "teaching", "business*",
             "app", "apps", "gaming", "game*", "movie*", "film*", "tv", "book*", "dance*", "garden*", "pet*",
             "dog*", "cat*", "sport*", "health*", "parenting", "finance", "investing", "real estate",
             "housing"] + ITEM_ROWS,
     "answers": [_trends],
     "now": "For each season's runway looks, Vogue Runway and the 'new in' pages of big stores show what's current."},
    {"id": "fashion.summer_trends",
     "any": ["fashion trend*", "trend*", "in style", "in fashion", "fashionable", "popular look*", "styles", "looks", "outfit*",
             "what to wear", "what people are wearing"],
     "also": [["summer", "spring", "warm weather", "hot weather", "beach"]],
     "not": ["hair*", "nail*", "makeup", "decor*", "home", "food", "drink*", "color*", "colour*"] + ITEM_ROWS,
     "answers": ["Summer looks that come back every year are breezy linen shirts and trousers, flowy midi dresses "
                 "and skirts, crochet and knit tops, white and soft pastel colors, relaxed shorts, strappy sandals "
                 "or espadrilles, and straw bags and hats. A linen set or a simple slip dress is an easy way to "
                 "look current."]},
    {"id": "fashion.fall_trends",
     "any": ["fashion trend*", "trend*", "in style", "in fashion", "fashionable", "popular look*", "styles", "looks", "outfit*",
             "what to wear", "what people are wearing"],
     "also": [["fall", "autumn", "winter", "cold weather"]],
     "not": ["hair*", "nail*", "makeup", "decor*", "home", "food", "drink*", "color*", "colour*"] + ITEM_ROWS,
     "answers": ["Fall and winter looks that come back every year are long wool coats, chunky knit sweaters, "
                 "leather or suede jackets, knee-high and Chelsea boots, turtlenecks, plaid and houndstooth, and "
                 "rich colors like burgundy, olive, camel and chocolate brown. Layering a sweater over a collared "
                 "shirt is an easy classic."]},
    {"id": "fashion.loungewear",
     "any": ["loungewear", "lounge wear", "comfortable clothes", "comfy clothes", "clothes to wear at home",
             "clothes for home", "pajama*", "sweatpants", "joggers", "lounge set*", "comfortable outfit*"],
     "not": ["exercis*", "workout*", "work out", "working out", "gym", "running", "yoga", "hik*", "sport*",
             "to work", "for work", "at work", "office", "job", "workplace", "pregnan*", "maternity", "travel*",
             "trip", "vacation", "plane", "flight", "camping", "camp", "outdoors", "trail*", "backpacking", "heatwave", "hot day", "car ride", "bus ride", "long drive", "sightseeing",
             # Settings comfort.py answers ("comfortable clothes for hot weather / a long day on my feet / school"),
             # and sleep (fashion.fabric.sleepwear): loungewear is for home and bare asks.
             "hot", "heat", "summer", "humid*", "warm weather", "tropical", "cold", "freezing", "chilly", "winter",
             "snow*", "fall", "autumn", "spring", "walking", "on my feet", "on your feet", "theme park",
             "amusement park", "drive", "driving", "train ride", "school", "class", "classes", "college", "campus",
             "university", "garden*", "yard work", "sleep*", "bed", "bedtime", "nurs*", "shift", "shifts", "scrubs"],
     "answers": [_loungewear]},
    {"id": "fashion.sweatshirts",
     "any": ["sweatshirt*", "hoodie*", "crewneck*", "pullover*"],
     "answers": ["Popular styles are classic crewneck sweatshirts, pullover and zip-up hoodies, oversized or "
                 "boxy fits, quarter-zips, chunky cable-knit sweaters and cardigans. Champion, Carhartt, Nike "
                 "and Uniqlo make great everyday basics in gray, navy, black and cream."]},
    {"id": "fashion.celebrity_lines",
     "any": ["celebrity fashion*", "celebrity brand*", "celebrity clothing*", "celebrity line*", "fashion line*",
             "celebrity label*", "clothing line*"],
     "answers": ["Well-known celebrity fashion lines include Skims (Kim Kardashian's shapewear and "
                 "loungewear), Savage X Fenty (Rihanna's lingerie), The Row (Mary-Kate and Ashley Olsen's "
                 "luxury label), Victoria Beckham's label, and earlier hits like Yeezy and Beyonce's Ivy Park. "
                 "The Row and Victoria Beckham are respected high-fashion houses in their own right."]},
    {"id": "fashion.accessories",
     "any": ["accessor*"],
     "not": ["phone*", "computer*", "laptop*", "car", "camera*", "kitchen*", "gaming", "guitar*", "violin*", "piano*",
             "drum*", "instrument*", "ukulele*", "tablet*", "console*", "bike*", "bicycle*", "bathroom*", "home",
             "house", "dog*", "cat*", "pet*", "aquarium*", "tank", "vacuum*", "drill*", "tool*", "printer*"],
     "answers": [_by_gender(
         "Popular accessories include a classic watch, layered necklaces, statement earrings, a leather belt, "
         "sunglasses, a silk scarf, hats like baseball caps or wide-brim fedoras, and a structured handbag. One "
         "statement piece, like bold earrings or a bright bag, can lift a simple outfit.",
         "Popular men's accessories are a good watch, a leather belt that matches your shoes, sunglasses like "
         "Ray-Ban Wayfarers, a slim wallet or card holder, a simple chain or signet ring, a cap or beanie, and a "
         "leather or canvas bag. A good watch and a matching belt lift any outfit.")]},
    {"id": "fashion.dresses",
     "any": ["dress", "dresses", "dress style*", "sundress*", "sun dress*", "cocktail dress*", "maxi dress*", "midi dress*", "slip dress*"],
     "not": ["dress shoe*", "dress code*", "how to dress", "wedding dress*", "dress up", "dress pants",
             "dress trousers", "dress slacks", "dress shirt*", "dress socks", "dress watch*", "dress boot*"],
     "answers": ["Popular dress styles include the wrap dress, A-line, shift, slip dress, maxi, midi, sheath, "
                 "fit-and-flare and the little black dress. A wrap or A-line dress flatters most body shapes "
                 "and works for both day and evening."]},
    {"id": "fashion.wedding_dresses",
     "any": ["wedding dress*", "bridal gown*", "wedding gown*", "bridal dress*"],
     "answers": ["Popular wedding dress silhouettes are the A-line (flattering on almost everyone), ball gown, "
                 "mermaid, trumpet, sheath, tea-length and boho styles with lace. Strapless, V-neck and "
                 "off-the-shoulder necklines are the most requested."]},
    {"id": "fashion.jackets",
     "any": ["jacket*", "coat", "coats", "outerwear", "parka*", "windbreaker*", "shacket*", "bomber*", "anorak*", "fleece jacket*"],
     "not": ["life jacket*", "paint", "coat of paint", "sugar coat*"],
     "answers": ["Popular jackets and coats include the denim jacket, leather jacket, trench coat, puffer, "
                 "wool overcoat, bomber, blazer and parka. A trench or wool coat dresses up an outfit, while "
                 "a denim or leather jacket goes with almost anything casual."]},
    {"id": "fashion.hats",
     "any": ["hat", "hats", "cap", "caps", "beanie*", "beret*", "bucket hat*", "sun hat*", "straw hat*", "panama hat*", "trucker hat*", "cowboy hat*"],
     "not": ["hard hat*", "ice cap*", "bottle cap*", "salary cap*", "knee cap*"],
     "answers": ["Popular hat styles are baseball caps, beanies, bucket hats, fedoras, wide-brim sun hats, "
                 "berets, Panama hats and cowboy hats. A neutral beanie for winter and a wide-brim or bucket "
                 "hat for summer cover most needs."]},
    {"id": "fashion.watches",
     "any": ["watch brand*", "watches", "wristwatch*", "watch for men", "watch for women", "new watch", "a watch",
             "good watch", "nice watch", "first watch", "dress watch*", "luxury watch*"],
     "not": ["movie*", "show*", "tv", "film*", "watch party", "watch list", "watchlist", "neighborhood watch",
             "night watch", "watch dog*", "watchdog*", "keep watch", "on watch", "to watch"],
     "answers": ["Popular watch brands range from Casio, Timex and Seiko (affordable and reliable) to Tissot "
                 "and Citizen (mid-range) and Rolex, Omega, TAG Heuer and Cartier for luxury. For smartwatches, "
                 "the Apple Watch, Samsung Galaxy Watch and Garmin lead the pack."]},
    {"id": "fashion.sandals",
     "any": ["sandal", "sandals", "slides", "flip flops", "espadrille*"],
     "not": ["water slide*", "playground", "slides for", "powerpoint", "presentation*"],
     "answers": ["Popular sandal styles are slides, flip-flops, flat strappy sandals, sporty sandals like Tevas and "
                 "Chacos, cork footbed sandals like Birkenstocks, espadrilles, and block-heel or wedge sandals for "
                 "dressier looks. Birkenstock Arizonas and Teva Hurricanes are comfortable all-day favorites."]},
    {"id": "fashion.t_shirts",
     "any": ["t shirt*", "tshirt*", "tees", "tee shirt*", "basic tee*", "plain tee*", "white tee*", "graphic tee*", "band tee*", "graphic t shirt*", "vintage tee*"],
     "not": ["golf", "design*", "print*", "custom*", "slogan*", "make my own"],
     "answers": ["Great T-shirts come from Uniqlo (Supima and U tees, very affordable), Hanes Beefy-T and Comfort "
                 "Colors (tough and cheap), J.Crew, Everlane and Buck Mason in the mid-range, and Sunspel or James "
                 "Perse at the premium end. Look for 100% cotton or a heavier weight, around 180 gsm or more, which "
                 "holds its shape."]},
    {"id": "fashion.backpacks",
     "any": ["backpack*", "rucksack*", "book bag*", "bookbag*", "laptop bag*"],
     "not": ["hiking", "hike", "camping", "trek*", "backpacking", "mountain*", "trail*"],
     "answers": ["Popular backpacks are the Herschel Little America (classic and stylish), the Fjallraven Kanken "
                 "(boxy and iconic), JanSport and The North Face Borealis for school and commuting, Osprey for travel, "
                 "and Bellroy or Peak Design for laptops and work. A padded laptop sleeve and comfortable straps "
                 "matter most for daily use."]},
    {"id": "fashion.winter_coats",
     "any": ["winter coat*", "winter jacket*", "warm coat*", "warm jacket*", "parka*", "puffer*", "down jacket*",
             "down coat*", "peacoat*", "overcoat*", "wool coat*"],
     "answers": ["Popular winter coat styles are the down puffer and the longer parka for real cold, the wool "
                 "overcoat and peacoat for the city and work, the duffle coat, the shearling or teddy coat, and a "
                 "trench with a warm liner. A hip-length parka with a hood is the warmest everyday pick."]},
    {"id": "fashion.wallets",
     "any": ["wallet", "wallets", "card holder*", "cardholder*", "money clip*", "billfold*"],
     "not": ["digital wallet*", "crypto*", "apple wallet", "google wallet", "app", "apps", "bitcoin", "e wallet",
             "lost my wallet", "stolen"],
     "answers": ["Popular wallet styles are the classic leather bifold, slim card holders, trifolds, zip-around "
                 "wallets, money clips and phone-case wallets. Bellroy, Ridge and Fossil are favorites for men, and "
                 "Kate Spade, Coach and Michael Kors for women; a slim card holder is the easiest everyday upgrade."]},
    {"id": "fashion.fragrances",
     "any": ["perfume*", "fragrance*", "cologne*", "signature scent*", "eau de"],
     "not": ["candle*", "laundry", "detergent", "home", "room", "car", "allerg*", "headache*", "dog", "cat",
             "diffuser*", "soap", "lotion", "fragrance free", "unscented", "essential oil*"],
     "answers": ["Popular fragrances include Chanel No. 5 and Coco Mademoiselle, Dior J'adore and Miss Dior, YSL "
                 "Libre, Marc Jacobs Daisy and Maison Margiela Replica, and for men Dior Sauvage, Bleu de Chanel, "
                 "Acqua di Gio and Versace Eros. Test a scent on your skin and wait a few hours before you buy."]},
    {"id": "fashion.suits",
     "any": ["suit", "suits", "suit style*", "styles of suit*", "types of suit*"],
     "not": ["swimsuit*", "bathing suit*", "wetsuit*", "lawsuit*", "jumpsuit*", "tracksuit*", "space suit*",
             "suit me", "suits me", "suit my", "suit your", "follow suit", "card*", "best suited", "suit up"],
     "answers": ["Popular suit styles are the single-breasted two-button (the most versatile), the double-breasted, "
                 "the three-piece with a waistcoat, slim and relaxed modern fits, and the tuxedo for black tie. Navy "
                 "and charcoal suit almost every occasion, while tan or light blue linen suits summer weddings."]},
    {"id": "fashion.trousers",
     "any": ["pants", "trousers", "slacks", "pant style*", "trouser style*", "corduroy*", "cargo pants", "cargos", "linen pants", "linen trousers", "wide leg pants", "wide leg trousers", "palazzo pants"],
     "not": ["yoga pants", "sweatpants", "leggings", "jeans", "ski pants", "snow pants", "hiking", "potty",
             "diaper*", "pajama*", "rain pants"],
     "answers": ["Popular trouser styles are wide-leg and straight-leg trousers, slim cigarette pants, pleated "
                 "trousers, chinos, cargo pants, flared trousers and relaxed joggers. A pair of high-waisted "
                 "wide-leg or straight trousers in black, navy or camel goes from the office to the weekend."]},
    {"id": "fashion.skirts",
     "any": ["skirt", "skirts", "skirt style*"],
     "not": ["tennis skirt*", "golf skirt*", "baseboard*", "skirting", "car", "table skirt*"],
     "answers": ["Popular skirt styles are the satin midi slip skirt, A-line, pencil, pleated, wrap, denim mini and "
                 "flowy maxi skirts. A neutral satin or pleated midi works with sneakers, boots or heels, and a "
                 "denim skirt is the easiest casual pick."]},
    {"id": "fashion.magazines",
     "any": ["fashion magazine*", "style magazine*", "fashion blog*", "fashion publication*", "magazines about fashion"],
     "answers": ["Popular fashion magazines are Vogue, Harper's Bazaar, Elle, Marie Claire, InStyle and W, with GQ and "
                 "Esquire for men's style and Vanity Fair for culture and fashion. Most publish free online, and Vogue "
                 "Runway covers every major collection."]},
    {"id": "fashion.luxury_brands",
     "any": ["luxury brand*", "luxury fashion brand*", "luxury fashion", "luxury label*", "luxury designer*",
             "luxury clothing", "high end brand*", "high end fashion", "high fashion brand*", "designer label*",
             "fashion house*"],
     "weight": 0.05,
     "answers": ["The best-known luxury fashion houses are Louis Vuitton, Chanel, Hermes, Gucci, Dior, Prada, Saint "
                 "Laurent and Balenciaga, with Burberry, Versace, Fendi, Valentino and Bottega Veneta close behind. "
                 "Hermes and Chanel bags hold their value best."]},
    {"id": "fashion.item_brands",
     "any": ["handbag*", "purse*", "tote", "totes", "crossbody", "jeans", "denim", "boots", "booties", "jewelry",
             "jewellery", "necklace*", "earrings", "bracelet*", "swimsuit*", "swimwear", "bikini*", "bathing suit*",
             "sunglasses", "eyewear", "suit", "suits", "tuxedo*", "dress shoes", "oxfords", "heels", "pumps", "dress",
             "dresses", "gown*", "coat", "coats", "parka*", "puffer*", "winter jacket*", "jacket", "jackets",
             "winter coat*", "wool coat*", "trench coat*", "down jacket*", "puffer jacket*", "rain jacket*",
             "leather jacket*", "denim jacket*",
             "lingerie", "bra", "bras", "underwear", "sweater*", "knitwear", "cardigan*", "jumper*", "hoodie*",
             "sweatshirt*", "sandal*", "flip flops", "loafer*", "moccasin*", "pajama*", "pyjama*", "loungewear",
             "sleepwear", "hat", "hats", "beanie*", "scarf", "scarves",
             "minimalist", "minimalism", "boho", "bohemian", "preppy", "old money", "plus size", "plus sized", "curvy"],
     "also": [["brand", "brands", "label", "labels", "designer", "designers", "companies", "makers", "who makes"]],
     "not": ["swimsuit model*", "lawsuit*", "jumpsuit*", "tracksuit*", "wetsuit*", "suit me", "suits me",
             "car"],
     "answers": [_item_brands]},
    {"id": "fashion.sunglasses",
     "any": ["sunglass*", "shades", "eyewear"],
     "answers": ["Popular sunglasses styles are aviators, wayfarers, round frames, cat-eye, oversized and "
                 "sporty wraparounds. Ray-Ban, Oakley, Persol and Warby Parker are well-known brands; whatever "
                 "you pick, look for 100% UV protection (UV400)."]},
    {"id": "fashion.jewelry",
     "any": ["jewelry", "jewellery", "jewel*", "necklace*", "earring*", "bracelet*", "anklet*", "pendant*", "charm bracelet*", "brooch*", "locket*", "choker*"],
     "not": ["tone*", "heist"],
     "answers": ["Popular jewelry pieces are dainty gold necklaces for layering, small hoop and stud earrings, "
                 "tennis bracelets, signet and stacking rings, pearl earrings and charm bracelets. Gold-tone "
                 "pieces are very popular, and simple studs plus one necklace work every day."]},
    {"id": "fashion.fabrics",
     "any": ["fabric*", "textile*", "material*"],
     "also": [["cloth*", "fashion", "wear", "outfit*", "dress*", "shirt*", "sew*", "garment*", "fabric*",
               "textile*"]],
     "not": ["furniture", "outdoor", "toy*", "build*", "construct*", "roof*", "house", "home"],
     "answers": ["Common clothing fabrics are cotton (soft and breathable), linen (cool for summer), wool "
                 "(warm), silk (smooth and elegant), denim, polyester (durable and wrinkle-resistant), rayon "
                 "or viscose, and spandex for stretch. Choose cotton or linen for hot weather and wool or "
                 "fleece for winter."]},
    {"id": "fashion.brands",
     "any": ["fashion brand*", "clothing brand*", "clothes brand*", "designer brand*", "brands of clothes",
             "brands of clothing", "fashion label*", "clothing store*", "clothes store*", "fashion house*",
             "luxury brand*", "places to buy clothes", "stores to buy clothes"],
     "answers": [_fashion_brands]},
    {"id": "fashion.styles",
     "any": ["fashion style*", "clothing style*", "styles of fashion", "style of fashion", "aesthetic*",
             "personal style*", "types of style*", "fashion aesthetic*", "styles of clothing"],
     "answers": ["Popular fashion styles include classic (tailored, timeless basics), casual, streetwear, "
                 "bohemian (flowy fabrics and earthy prints), minimalist, preppy, athleisure, vintage and "
                 "grunge. Most people mix two, like minimalist basics with a few streetwear pieces."]},
    {"id": "fashion.swimwear",
     "any": ["swimsuit*", "swimwear", "bathing suit*", "bikini*", "swim trunk*"],
     "answers": [_by_gender(
         "Popular swimwear styles include one-pieces (often with cut-outs or a scoop back), bikinis like the triangle, "
         "bandeau and high-waisted styles, tankinis, rash guards for sun protection, and board shorts or swim trunks. "
         "High-waisted bottoms and one-pieces are flattering and comfortable.",
         "Popular men's swimwear styles are swim trunks with a 5- to 7-inch inseam, longer board shorts for surfing, "
         "tailored swim shorts that pass for regular shorts, and jammers or briefs for lap swimming. Quick-dry trunks "
         "with a mesh liner in navy or a small print suit most guys.")]},
    {"id": "fashion.wardrobe_basics",
     "any": ["wardrobe essential*", "wardrobe staple*", "wardrobe basic*", "capsule wardrobe*",
             "closet staple*", "closet essential*", "basic pieces", "essential pieces", "basics"],
     "also": [["wardrobe", "closet", "clothes", "clothing", "outfit*", "fashion", "wear"]],
     "answers": ["Wardrobe staples worth owning are a white button-down shirt, plain T-shirts, well-fitting "
                 "dark jeans, tailored trousers, a navy or black blazer, a knit sweater, a little black "
                 "dress, a trench coat, white sneakers and ankle boots. Neutral colors make everything mix "
                 "and match."]},
    {"id": "fashion.designers",
     "any": ["fashion designer*", "designer", "designers", "clothing designer*"],
     "not": ["interior*", "graphic*", "web*", "game*", "landscape*", "kitchen*", "brand*", "bag*", "handbag*"],
     "answers": ["Famous fashion designers include Coco Chanel, Christian Dior, Yves Saint Laurent, Giorgio "
                 "Armani, Ralph Lauren, Calvin Klein, Vera Wang, Donatella Versace and Alexander McQueen. "
                 "Chanel's little black dress and Dior's 'New Look' changed how women dressed in the 20th "
                 "century."]},
    {"id": "fashion.hairstyles",
     "any": ["hairstyle*", "haircut*", "hair style*", "hair cut*", "hairdo*", "hair idea*"],
     "answers": ["Popular hairstyles include the bob and the longer lob, layered cuts with curtain bangs, the "
                 "pixie cut, beach waves, sleek ponytails and braids, and for men the fade, crew cut, textured "
                 "crop and buzz cut. A stylist can suggest the version that suits your face shape and hair "
                 "texture."]},
    {"id": "fashion.tattoos",
     "any": ["tattoo*"],
     "answers": ["Popular tattoo designs are fine-line flowers and botanicals, small symbols like hearts, stars "
                 "and moons, script with a name or date, animals, mandalas and geometric patterns, butterflies, "
                 "and traditional designs like roses, anchors and swallows. Start small, in a spot that's easy to "
                 "cover if you're unsure."]},
    {"id": "fashion.sustainable_brands",
     "any": ["brand*", "company", "companies", "label*", "stores", "fashion", "clothing", "clothes"],
     "also": [["sustainable", "ethical", "eco friendly", "eco", "slow fashion", "organic", "fair trade",
               "environmentally friendly", "sustainably", "sustainability", "ethically", "eco conscious"]],
     "answers": ["Popular sustainable fashion brands are Patagonia (repairs and resells its gear), Everlane, "
                 "Reformation, Eileen Fisher, Pact (organic cotton basics), Veja sneakers, People Tree and "
                 "Thought. Buying secondhand on Vinted, ThredUp or Depop is the most sustainable option of all."]},
    {"id": "fashion.work_outfits",
     "any": ["outfit*", "clothes", "pieces", "essentials", "staples", "wardrobe"],
     "also": [["work", "office", "business casual", "professional", "workplace", "job interview*"]],
     "not": ["workout*", "work out", "working out"],
     "answers": ["Business casual staples are tailored trousers or chinos, button-down shirts and blouses, a "
                 "blazer, knit sweaters and cardigans, a simple sheath or wrap dress, dark jeans for casual Fridays, "
                 "and loafers, flats or low heels. Neutral colors like navy, gray, black and camel mix easily."]},
    {"id": "fashion.mens_staples",
     "any": ["wardrobe essential*", "essentials", "staples", "basics", "pieces", "clothes", "clothing"],
     "also": [["men", "man", "mens", "guy*", "male", "boyfriend", "husband"]],
     "not": ["gift*", "present*", "shoe*", "brand*", "label*"],
     "answers": ["Men's wardrobe staples are well-fitting dark jeans, chinos, white and navy T-shirts, an oxford "
                 "button-down shirt, a merino or cotton sweater, a navy blazer, a casual jacket like a bomber or "
                 "denim jacket, white leather sneakers, brown boots or loafers, and a simple watch."]},
    {"id": "fashion.womens_shoes",
     "any": ["shoe*", "footwear", "heels", "flats"],
     "also": [["women", "woman", "womens", "ladies", "her", "my wife", "my girlfriend"]],
     "not": ["athletic", "running", "gym", "sport*", "gift*"],
     "answers": ["Popular women's shoe styles are white sneakers, ballet flats, block heels, ankle boots, loafers, "
                 "mules, strappy sandals, knee-high boots and classic pumps. Block heels and loafers are the "
                 "comfiest dressy options."]},

    # One row per item that had no list of its own (each word is also in ITEM_ROWS).
    {"id": "fashion.belts",
     "any": ["belt", "belts", "leather belt*", "dress belt*", "waist belt*"],
     "not": ["seat belt*", "seatbelt*", "belt bag*", "black belt in", "get my black belt", "earn a black belt", "earning a black belt",
             "karate", "judo", "taekwondo", "jiu jitsu", "martial art*", "conveyor*", "timing belt*", "serpentine",
             "fan belt*", "drive belt*", "asteroid belt*", "kuiper", "bible belt", "rust belt", "sun belt",
             "tool belt*", "weight belt*", "lifting belt*", "weightlifting", "belt sander*", "treadmill*",
             "championship", "title belt*", "wrestling", "boxing", "under my belt", "under your belt", "belt it out"],
     "answers": ["Popular belt styles are the classic leather dress belt in black or brown with a simple buckle, "
                 "casual belts in suede or full-grain leather, braided and woven stretch belts for summer, reversible "
                 "belts, western belts with a statement buckle, and wide or skinny waist belts for cinching dresses "
                 "and coats. A black and a brown leather belt cover most outfits."]},
    {"id": "fashion.ties",
     "any": ["tie", "ties", "necktie*", "silk tie*", "knit tie*"],
     "not": ["bow tie*", "bowtie*", "black tie", "white tie", "tie dye*", "zip tie*", "cable tie*", "hair tie*",
             "twist tie*", "tie down*", "tie rod*", "tie the knot", "tie a tie", "tie my tie", "how to tie",
             "how do i tie", "tie breaker*", "tiebreaker*", "tie game*", "in a tie", "ended in a tie", "tie score*",
             "family ties", "ties with", "ties to", "tie in", "tie up", "tie it", "railroad", "railway",
             "shoelace*", "laces", "knot*", "tie my shoes", "tie shoes", "tomato*", "plants"],
     "answers": ["Popular ties are classic silk ties in solid navy, burgundy or gray, repp stripes, small dots, paisley "
                 "and subtle checks, plus knit ties with a square end and textured wool or grenadine ties for a "
                 "relaxed look. Widths of about 7 to 8 cm (2.75 to 3.25 inches) look current, and a navy and a "
                 "burgundy tie go with almost every suit."]},
    {"id": "fashion.shorts",
     "any": ["shorts", "chino shorts", "denim shorts", "jean shorts", "cargo shorts", "bermuda shorts", "cutoffs"],
     "not": ["youtube*", "tiktok", "video*", "film*", "reels", "short film*", "short story", "short stories",
             "swim shorts", "board shorts", "boardshorts", "swim trunk*",
             # shorts for a sport: "What shorts are best for cycling?" wants padded bike shorts
             "cycling", "cyclist*", "bike", "biking", "bicycle*", "running", "jogging", "hiking", "basketball",
             "soccer", "gym", "workout*", "training", "yoga", "tennis", "spin class*"],
     "answers": ["Popular shorts are chino shorts with a 5 to 7 inch inseam, denim cutoffs and jean shorts, relaxed "
                 "linen and drawstring shorts, athletic and running shorts, cargo shorts, longer Bermuda shorts, and "
                 "tailored high-waisted shorts for women. Khaki or navy chino shorts go with almost any summer top."]},
    {"id": "fashion.socks",
     "any": ["sock", "socks", "dress socks", "ankle socks", "no show socks", "wool socks", "crew socks"],
     "not": ["sock puppet*", "windsock*", "knock your socks", "knocks your socks",
             # "What socks are good for long flights?" wants compression socks, not sock styles
             "flight", "flights", "flying", "fly", "plane", "airplane", "compression", "swelling", "swollen",
             "circulation", "diabetic", "running", "cycling", "ski", "skiing"],
     "answers": ["Popular socks are cotton crew socks in plain colors or fun patterns, no-show and ankle socks for "
                 "sneakers and loafers, merino wool socks like Darn Tough and Smartwool for hiking and winter, thin "
                 "dress socks that match your trousers, and compression socks for flights and long shifts. Bombas "
                 "and Stance are well-loved everyday brands."]},
    {"id": "fashion.gloves",
     "any": ["gloves", "glove", "mittens", "mitts", "winter gloves", "leather gloves"],
     "not": ["boxing", "garden*", "rubber", "latex", "nitrile", "disposable", "baseball", "softball", "batting",
             "goalkeeper*", "goalie", "golf", "dish*", "oven", "work gloves", "welding", "cycling", "bike",
             "lifting", "gym", "weightlifting", "medical", "surgical", "cleaning", "hockey", "lacrosse",
             "football", "mma", "oven mitt*", "catcher*"],
     "answers": ["Popular winter gloves are leather gloves lined with cashmere, wool or fleece for a smart look, knit "
                 "wool gloves and mittens for casual wear, touchscreen gloves that work with your phone, and "
                 "insulated waterproof ski gloves for real cold. Mittens are the warmest, since your fingers share "
                 "heat."]},
    {"id": "fashion.vests",
     "any": ["vest", "vests", "waistcoat*", "gilet*", "puffer vest*", "sweater vest*", "fleece vest*"],
     "not": ["life vest*", "safety vest*", "high vis*", "hi vis*", "reflective", "weighted vest*", "bulletproof",
             "tactical", "running vest*", "hydration vest*", "fishing vest*", "dog", "dogs", "cooling vest*"],
     "answers": ["Popular vests are puffer vests to layer over a sweater or flannel, fleece vests like Patagonia's, "
                 "sweater vests over a collared shirt, quilted and utility vests, and tailored waistcoats to wear "
                 "with a suit or on their own. A navy or black puffer vest is the most versatile pick for fall."]},
    {"id": "fashion.jumpsuits",
     "any": ["jumpsuit*", "romper*", "playsuit*", "boilersuit*", "boiler suit*", "overalls", "dungarees",
             "coveralls"],
     "not": ["baby", "babies", "newborn*", "toddler*", "infant*", "work overalls", "painter*", "mechanic*"],
     "answers": ["Popular jumpsuit styles are wide-leg jumpsuits that work for weddings and dinners, wrap-front styles "
                 "that define the waist, utility and boiler suits in cotton twill, denim jumpsuits and overalls, and "
                 "short rompers for summer. A black wide-leg jumpsuit with heels or flats is an easy dressy outfit."]},
    {"id": "fashion.slippers",
     "any": ["slipper", "slippers", "house shoe*", "house slipper*"],
     "not": ["glass slipper*", "slipper orchid*", "lobster*", "cinderella"],
     "answers": ["Popular slippers are sheepskin styles like UGG's Tasman, Scuffette and Coquette, classic moccasin "
                 "slippers from Minnetonka or L.L.Bean, Birkenstock's cozy Boston clog, memory-foam slides and clogs, "
                 "and knit or fleece bootie slippers. Pick a pair with a rubber sole if you step outside often."]},
    {"id": "fashion.heels",
     "any": ["heels", "high heels", "heeled shoe*", "pumps", "stiletto*", "kitten heel*", "block heel*",
             "slingback*", "wedges", "platform shoes"],
     "not": ["heel pain", "heel spur*", "cracked heel*", "achilles", "plantar", "breast pump*", "water pump*",
             "pool pump*", "sump pump*", "fuel pump*", "heat pump*", "bike pump*", "air pump*", "insulin",
             "golf", "potato*", "lemon*", "lime*", "cheese", "fries", "recipe*", "dog"],
     "answers": ["Popular heel styles are classic pointed pumps, block heels (the comfiest for long events), kitten "
                 "heels, strappy heeled sandals, slingbacks, mules and wedges for outdoor events. A black or nude "
                 "block-heel pump about 5 to 7 cm (2 to 3 inches) high works for the office and evenings alike."]},
    {"id": "fashion.flats",
     "any": ["flats", "ballet flat*", "flat shoe*", "mary jane*", "pointed flat*"],
     "not": ["apartment*", "rent*", "landlord*", "flatmate*", "studio*", "bedroom*", "flat tire*", "flat tyre*",
             "flat feet", "mud flats", "salt flats", "tidal flats", "mudflats", "flat screen*", "flat iron*",
             "flat lay*", "london", "uk", "buy a flat", "flat in", "flats in", "mortgage*"],
     "answers": ["Popular flats are classic ballet flats (including Mary Janes and mesh styles), pointed-toe flats for "
                 "the office, loafers, slingback flats, flat mules and sporty ballet sneakers. Black or nude leather "
                 "ballet flats go with jeans, dresses and work trousers, and a cushioned insole makes all-day wear "
                 "easier."]},
    {"id": "fashion.rings",
     "any": ["ring", "rings", "signet ring*", "stacking ring*", "statement ring*", "cocktail ring*"],
     "not": ["engagement*", "wedding*", "proposal*", "propos*", "boxing ring", "onion ring*", "ring light*",
             "doorbell*", "ring camera*", "ringtone*", "ring road*", "key ring*", "keyring*", "phone*", "saturn",
             "planet*", "tree ring*", "lord of the rings", "rings of", "ring of fire", "olympic ring*", "ringworm",
             "teething", "napkin ring*", "piston ring*", "o ring*", "smart ring*", "oura", "rings a bell",
             "ring a bell", "circus", "binder*", "bell*", "ring finger"],
     "answers": ["Popular ring styles are thin stackable bands, signet rings, chunky gold dome rings, birthstone and "
                 "solitaire rings, pearl rings, and open or adjustable rings. Two or three thin bands on one finger "
                 "make an easy stack, and solid gold, sterling silver or gold vermeil won't turn your skin green."]},
    {"id": "fashion.polos",
     "any": ["polo shirt*", "polos", "polo"],
     "not": ["water polo", "polo match*", "polo club*", "polo game*", "polo horse*", "polo pony", "polo ponies",
             "horse*", "marco polo", "vw polo", "volkswagen", "car", "cars", "polo player*", "play polo",
             "polo field*"],
     "answers": ["Popular polo styles are the classic cotton pique polo that Lacoste and Ralph Lauren made famous, "
                 "knit polos with an open collar, long-sleeve polos, slim performance polos for golf, and retro "
                 "striped ones. Navy, white and black are the most versatile, and it should end around mid-fly so "
                 "it looks right untucked."]},
    {"id": "fashion.knitwear",
     "any": ["sweater", "sweaters", "cardigan*", "jumper", "jumpers", "knitwear", "knit sweater*", "turtleneck*",
             "cashmere sweater*", "wool sweater*", "knits"],
     "not": ["ugly christmas sweater*", "christmas sweater*", "holiday sweater*", "ugly sweater*", "dog*", "cat*",
             "pet*", "knitting pattern*", "knit a sweater", "knitting a sweater", "how to knit", "sweater weather",
             "jumper cable*", "jump*", "horse*"],
     "answers": ["Popular sweater styles are crewnecks and V-necks in merino or cashmere, chunky cable knits and "
                 "fisherman sweaters, turtlenecks and mock necks, quarter-zips, button-up cardigans, and Fair Isle "
                 "patterns for winter. A fine merino crewneck in navy, gray or cream layers over a collared shirt "
                 "and dresses up or down."]},
    {"id": "fashion.denim_jackets",
     "any": ["denim jacket*", "jean jacket*", "trucker jacket*"],
     "answers": ["Popular denim jackets are the classic trucker jacket (Levi's Type III is the icon), oversized "
                 "boyfriend styles, cropped jackets that hit at the waist, sherpa-lined jackets for colder days, and "
                 "black, white or light-wash versions. A mid-blue trucker roomy enough for a hoodie underneath works "
                 "with almost everything."]},
    {"id": "fashion.blazers",
     "any": ["blazer", "blazers", "sport coat*", "sports coat*", "sports jacket*"],
     "answers": ["Popular blazer styles are the classic navy single-breasted blazer, oversized boyfriend blazers, "
                 "double-breasted blazers, unstructured linen or cotton blazers for summer, and tweed or corduroy for "
                 "fall. A navy or black single-breasted blazer goes over jeans, chinos or a dress, so it's the one to "
                 "buy first."]},
    {"id": "fashion.eyeglasses",
     "any": ["glasses", "eyeglasses", "eyeglass*", "spectacles", "prescription glasses", "reading glasses",
             "glasses frame*", "eyeglass frame*", "glasses style*", "frames for my glasses"],
     "not": ["sunglass*", "wine glass*", "wine glasses", "drinking glass*", "glasses of", "magnifying",
             "3d glasses", "vr", "smart glasses", "safety glasses", "shot glasses", "beer glasses", "glassware",
             "water", "cocktail*", "champagne", "pint*", "contact*", "lasik", "eye exam*", "prescription change",
             "eye doctor*", "optometrist*", "blue light"],
     "answers": ["Popular eyeglass frames are thin metal and wire frames, oversized round and square acetate frames, "
                 "clear and tortoiseshell frames, cat-eye frames and classic rectangles. Warby Parker, Ray-Ban and "
                 "Zenni are popular for good value; pick frames about as wide as your face, with the top line near "
                 "your brows. What shape is your face?"]},
    {"id": "fashion.leggings",
     "any": ["leggings", "legging", "yoga pants"],
     "not": ["dog", "horse*", "riding"],
     "answers": ["Popular leggings are high-waisted styles with a wide waistband, buttery-soft yoga leggings like "
                 "Lululemon's Align, squat-proof compression leggings for workouts, flared leggings, fleece-lined "
                 "leggings for winter, and pairs with side pockets for your phone. Black is the most versatile, and "
                 "thicker, matte fabric looks best worn out."]},
    {"id": "fashion.raincoats",
     "any": ["raincoat*", "rain coat*", "rain jacket*", "rainwear", "waterproof jacket*", "waterproof coat*"],
     "not": ["dog", "dogs", "kids", "baby", "toddler"],
     "answers": ["Popular raincoat styles are the classic trench coat for the city, packable shells from Patagonia, "
                 "Columbia and The North Face for travel and hiking, Scandinavian rubberized coats from Rains and "
                 "Stutterheim, Barbour's waxed jackets, and hooded parkas that cover your hips. For real downpours, "
                 "pick a fully waterproof fabric with taped seams."]},

    {"id": "fashion.streetwear_brands",
     "any": ["streetwear brand*", "streetwear label*", "street wear brand*", "streetwear companies", "streetwear stores",
             "skate brand*", "streetwear clothing brand*", "hypebeast brand*",
             # "I'm looking for information about streetwear. What are some popular brands?"
             "streetwear", "street wear", "hypebeast"],
     "also": [["brand", "brands", "label", "labels", "companies", "stores", "makers"]],
     "answers": [_STREETWEAR_BRANDS]},

    # Kinds of things and people in fashion.
    {"id": "fashion.necklines",
     "any": ["neckline*", "neck line*", "neck style*", "neck types", "types of necks", "styles of necks"],
     "weight": 0.02,
     "answers": ["Common necklines are the crew neck (round and close to the neck), V-neck, scoop, boat or bateau (a "
                 "wide line across the collarbones), square, sweetheart (shaped like the top of a heart), halter, "
                 "off-the-shoulder, cowl, turtleneck and mock neck. A V-neck lengthens the neck and torso, while boat "
                 "and square necks balance narrow shoulders. Which neckline are you considering?"]},
    {"id": "fashion.icons",
     "any": ["fashion icon*", "style icon*", "best dressed", "fashion legend*", "most stylish", "stylish celebrit*",
             "fashionable celebrit*", "celebrity style*", "best dressed celebrit*"],
     "answers": ["Famous style icons include Audrey Hepburn, Grace Kelly, Jackie Kennedy, Marilyn Monroe and Princess "
                 "Diana, James Dean and Steve McQueen for classic menswear, David Bowie and Prince for daring looks, "
                 "and today Rihanna, Zendaya, Harry Styles and Timothee Chalamet. Audrey Hepburn's little black dress "
                 "in Breakfast at Tiffany's is one of the most copied looks ever."]},
    {"id": "fashion.schools",
     "any": ["fashion school*", "fashion college*", "fashion design school*", "fashion design program*",
             "fashion program*", "fashion universit*", "fashion degree*", "schools for fashion", "study fashion",
             "fashion course*", "fashion design course*", "colleges for fashion"],
     "answers": ["Top fashion schools include Parsons and the Fashion Institute of Technology (FIT) in New York and "
                 "SCAD in Savannah; in Europe, Central Saint Martins and the London College of Fashion, the Institut "
                 "Francais de la Mode in Paris, the Royal Academy of Fine Arts in Antwerp, and Istituto Marangoni and "
                 "Polimoda in Italy; and Bunka Fashion College in Tokyo. Most ask for a portfolio of sketches and "
                 "sewing projects."]},
    {"id": "fashion.influencers",
     "any": ["fashion influencer*", "style influencer*", "fashion blogger*", "style blogger*", "fashion youtuber*",
             "fashion creator*", "fashion account*", "style account*", "fashion instagram*", "fashion tiktok*",
             "fashion youtube*", "menswear youtube*", "style youtuber*"],
     "weight": 0.02,
     "answers": ["Well-known fashion influencers include Chiara Ferragni, Aimee Song (Song of Style), Leonie Hanne, "
                 "Camila Coelho and Julie Sarinana (Sincerely Jules), with Matilda Djerf and Emma Chamberlain popular "
                 "with younger fans and Alexa Chung for classic British style. For menswear, He Spoke Style and "
                 "Gentleman's Gazette on YouTube are great guides."]},
]
