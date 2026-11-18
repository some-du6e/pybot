"""Putting outfits together: the shirt for a suit color, whether to wear a tie to a wedding, mixing
and matching, casual outfit ideas, dressing at any age, what suits you, updating a wardrobe for
a season, comfortable clothes for work and jeans for a body type.

Tie colors, shoes for a suit and color pairs are in styling.py; body shapes in fit.py.
"""

from ._shared import DECOR, WEAR, garment_color, has, has_phrase

MEN = ["men", "man", "mens", "men's", "guy", "guys", "male", "gentleman", "husband", "boyfriend"]
WOMEN = ["women", "woman", "womens", "women's", "lady", "ladies", "female", "girl", "wife", "girlfriend"]
SUIT = ["suit", "suits", "tuxedo", "tux", "blazer", "sport coat"]
WARM = ["summer", "spring", "warm", "hot", "beach", "vacation", "july", "august", "june"]
COOL = ["fall", "autumn", "winter", "cold", "chilly", "christmas", "december", "january", "november", "october"]

_SHIRT_BY_SUIT = {
    "navy": "With a navy suit, a white or light blue shirt is the classic choice, and pale pink, lavender or light "
            "gray add a softer touch. Keep the shirt lighter than the suit, and add a burgundy, gold or patterned "
            "tie for contrast.",
    "charcoal": "A charcoal suit works with a white, light blue, pale pink or lavender shirt, and a crisp white shirt "
                "looks sharpest for evening. Keep the shirt light and let the tie add the color.",
    "gray": "A gray suit goes with white, light blue, pink and lavender shirts, and a light gray suit can take a navy "
            "or chambray shirt for a relaxed look. White is the safest pick for a wedding or the office.",
    "black": "A black suit looks best with a crisp white shirt, the classic pairing for evening events; light gray or "
             "pale blue also work. Save a black shirt for parties, and pick a silver, gray or jewel-tone tie.",
    "brown": "A brown suit pairs well with white, cream, light blue and pale pink shirts, and a soft green or "
             "lavender works for a daytime event. Keep the shirt light so the warm brown stands out.",
    "tan": "A tan or beige suit goes with a white, light blue or pale pink shirt for summer, and a navy shirt or "
           "chambray for more contrast. Brown shoes and a light tie, or no tie, finish it.",
    "blue": "A blue suit pairs with a white, pale pink, light gray or lavender shirt; skip shirts in a similar blue, "
            "which blur together. White plus a burgundy or brown tie is a sharp default.",
    "green": "A green suit looks great with a white, cream, pale pink or light blue shirt; keep the shirt simple and "
             "pick a brown, burgundy or patterned tie.",
    "burgundy": "A burgundy suit goes with a white, pale pink or light blue shirt by day, and a black shirt for an "
                "evening party. Keep the tie dark or skip it.",
}
_SHIRT_DEFAULT = ("A white or light blue shirt goes with every suit color, so it's always the safe pick. Pale pink and "
                  "lavender add color to navy, gray and charcoal suits, and the shirt should be lighter than the suit "
                  "so the tie can add the contrast.")


def _shirt(turn, ctx):
    color = garment_color(turn, SUIT)
    return _SHIRT_BY_SUIT.get(color, _SHIRT_DEFAULT)


def _casual(turn, ctx):
    men, women = has(turn, MEN), has(turn, WOMEN)
    if has(turn, WARM):
        return ("For warm days: a linen shirt with chino or denim shorts and sandals, a sundress or midi skirt with a "
                "tank and sneakers, or wide-leg linen trousers with a fitted tee. Light colors, breathable cotton and "
                "linen, sunglasses and a straw bag or cap finish the look. Is it for the city or the beach?")
    if has(turn, COOL):
        return ("For cooler days: jeans with a chunky knit and ankle boots, a flannel or overshirt over a tee with "
                "chinos, or a turtleneck with wide-leg trousers and loafers, topped with a wool coat, puffer or "
                "leather jacket and a scarf. How cold does it get where you are?")
    if men and not women:
        return ("Easy casual looks for men: dark jeans with a white tee, an overshirt or bomber and white sneakers; "
                "chinos with an oxford shirt and loafers or desert boots; or a crewneck over a collared shirt with "
                "jeans and boots. Keep the fit trim but not tight, and match your belt to your shoes. Do you lean classic or "
                "streetwear?")
    return ("Easy casual outfits: straight jeans with a white tee, a denim or utility jacket and white sneakers; "
            "chinos with a striped shirt and loafers; a slip skirt or wide-leg trousers with a fine knit and flats; or "
            "a sweatshirt over a collared shirt with jeans and boots. Mix one relaxed piece with one polished one. Do you lean "
            "classic, sporty or boho?")


def _by_age(turn, ctx):
    if has(turn, MEN) and not has(turn, WOMEN):
        return ("Keep it classic and well fitted: dark jeans and chinos without extra bagginess, oxford shirts, merino "
                "knits, a navy blazer or unstructured jacket, and good leather shoes or clean minimal sneakers. Update "
                "one thing at a time, like modern glasses or a better-fitting jacket, and have a tailor fix sleeves "
                "and hems.")
    return ("Focus on fit and fabric over trends: tailored trousers, dark straight or wide-leg jeans, a crisp shirt, "
            "fine knits, a great blazer and a quality coat, in colors that flatter your skin and hair now. Add one "
            "modern touch, like fresh sneakers, bold glasses or statement earrings, and skip anything too tight, too "
            "short or shapeless.")


def _update(turn, ctx):
    if has(turn, ["work", "office", "job", "career", "professional", "workplace"]):
        return ("Build a small work capsule first: two pairs of tailored trousers or a skirt, three or four "
                "button-downs, blouses or fine knits, one blazer that goes with everything, and one pair of polished "
                "shoes, all in navy, gray, black or camel so every piece mixes. Then add color through a sweater or "
                "accessories, and buy quality over quantity.")
    if has(turn, WARM):
        return ("Start by packing away heavy knits and coats, then fill gaps with light layers like a trench or denim "
                "jacket, linen shirts and trousers, a few tees in white and soft colors, a midi skirt or dress, and "
                "white sneakers or sandals. Add one or two current pieces, like a pastel knit or ballet flats, rather "
                "than buying a whole new wardrobe.")
    if has(turn, COOL):
        return ("Store your summer pieces, then check your coat, boots and knits first: a warm wool coat or puffer, "
                "ankle or knee boots, a couple of merino or chunky sweaters, and dark jeans or wool trousers. Add one "
                "current piece in a rich color like burgundy, olive or chocolate brown, and a scarf to tie it "
                "together.")
    return ("Start with a closet edit: keep what fits and what you love, and donate the rest. Then list the gaps, like "
            "good jeans, a blazer, a white shirt or comfortable shoes, and buy a few versatile pieces in colors that "
            "mix, adding one or two current pieces a season instead of overhauling everything.")


def _exercise(turn, ctx):
    if has(turn, ["running", "run", "runs", "jogging", "jog", "marathon", "5k", "10k"]):
        return ("For running, choose technical fabrics that wick sweat, like polyester, nylon or merino: running shorts "
                "or tights, a light fitted tee or tank, a supportive sports bra and cushioned running socks, plus "
                "proper running shoes. Skip cotton, which soaks up sweat and chafes, and add a light wind layer when "
                "it's cool.")
    return ("Activewear made from breathable, moisture-wicking fabrics is the most comfortable: tops and leggings, "
            "joggers or shorts in polyester, nylon or merino with some stretch, plus a supportive sports bra and proper "
            "athletic shoes. Skip cotton, which soaks up sweat and stays heavy and damp. What kind of workouts do you do "
            "most?")


_JEANS = [
    (["pear", "wide hips", "big hips", "thick thighs", "big thighs", "larger thighs", "bigger hips", "bottom heavy",
      "triangle"],
     "High-rise bootcut, flared and wide-leg jeans balance wider hips and thighs, and a dark straight leg works too. "
     "Look for a contoured waistband that doesn't gap at the back, and skip very light washes or fading on the hips."),
    (["apple", "belly", "tummy", "stomach", "midsection", "round middle"],
     "Mid- to high-rise straight or bootcut jeans with some stretch are the most comfortable and flattering, ideally "
     "with a wide, flat waistband. Dark washes and tops that skim the hips keep a smooth line."),
    (["hourglass", "curvy", "curves"],
     "High-rise jeans with stretch follow your curves best: skinny, slim-straight and flared cuts all work, and a "
     "contoured or 'curvy fit' waistband stops the back from gaping."),
    (["athletic", "muscular", "straight figure", "rectangle", "no curves", "boyish"],
     "Relaxed cuts add shape to a straight or athletic frame: boyfriend, mom, barrel and wide-leg jeans, or a "
     "high-rise flare. For muscular thighs, look for athletic or relaxed-taper fits with room in the seat and thigh."),
    (["petite", "short legs", "short", "five foot", "5 foot", "5'"],
     "High-rise jeans lengthen your legs: slim straight, cropped straight or a flare worn with a small heel. Buy "
     "petite lengths (around a 28 inch inseam) so they don't bunch, and skip heavy cuffs."),
    (["tall", "long legs", "six foot", "6 foot", "6'"],
     "Look for long or tall inseams (34 to 36 inches) in straight, wide-leg or flared cuts, which suit long legs; "
     "Levi's, Gap, Abercrombie and ASOS Tall carry long lengths."),
]


def _jeans(turn, ctx):
    for words, answer in _JEANS:
        if has(turn, [w for w in words if " " not in w]) or has_phrase(turn, [w for w in words if " " in w]):
            return answer
    if has(turn, MEN) and not has(turn, WOMEN):
        return ("Slim-straight jeans suit most men: go athletic or relaxed taper if you have muscular thighs, straight "
                "or relaxed if you're broader, and slim if you're lean, with a mid rise and little or no break at the "
                "hem.")
    return ("For most shapes, a high-rise straight leg in a dark wash is the safest bet. Bootcut, flared and wide-leg "
            "jeans balance wider hips, slim and skinny fits suit straighter frames, and relaxed or athletic fits make "
            "room for muscular thighs; whatever the cut, the waist shouldn't gap and the seat shouldn't sag.")


ENTRIES = [
    {"id": "fashion.style.shirt_for_suit",
     "any": ["shirt", "shirts", "dress shirt*", "shirt color*", "shirt colour*", "color shirt", "colour shirt"],
     "also": [SUIT, ["color", "colors", "colour", "colours", "what shirt", "which shirt", "shirt color*",
                     "kind of shirt", "type of shirt", "shirt goes", "shirt go", "shirt to wear", "shirt should",
                     "shirt would", "shirt looks", "shirts go", "shirts look"]],
     "not": ["tie", "ties", "necktie*", "bow tie*", "shoe*", "sock*", "belt*", "pocket square*", "t shirt*",
             "polo*", "jumpsuit*", "swimsuit*", "lawsuit*", "wetsuit*", "tracksuit*", "stain*", "wash*", "iron*",
             "fit", "fits", "fitting", "tailor*", "size*"] + DECOR,
     "weight": 0.2,
     "answers": [_shirt]},

    {"id": "fashion.occasion.wedding_tie",
     "any": ["wear a tie", "need a tie", "wearing a tie", "tie required", "without a tie", "skip the tie", "no tie",
             "go without a tie", "tie necessary", "need to wear a tie", "tie or no tie", "tie or not", "wear ties",
             "tie optional", "have to wear a tie", "should i wear a tie", "do i need a tie", "tie needed"],
     "also": [["wedding", "weddings", "reception", "ceremony"]],
     "not": ["black tie", "white tie", "bow tie*", "color*", "colour*", "groom", "groomsmen", "best man", "knot*",
             "how to tie", "how do i tie"],
     "weight": 0.2,
     "answers": ["Usually yes: a tie is the safe choice for most weddings, especially formal, evening and religious "
                 "ones. For a casual, daytime, beach or rustic wedding, an open collar with a suit or blazer is fine. "
                 "If the invitation says cocktail, wear one; if it says black tie, wear a bow tie."]},

    {"id": "fashion.occasion.wedding_shoes",
     "any": ["shoe", "shoes", "footwear", "heels", "flats", "loafers", "oxfords", "dress shoes", "pumps", "wedges"],
     "also": [["wedding", "weddings", "reception", "wedding guest*"]],
     "not": ["suit", "suits", "tux", "tuxedo", "sneakers", "trainers", "bride", "bridal", "groom", "groomsmen",
             "bridesmaid*", "my wedding", "our wedding", "wedding dress*", "wedding shoes for the bride", "dance*",
             "blister*", "hurt*", "pain", "stain*", "clean*", "polish*"],
     "weight": 0.2,
     "answers": ["For men, polished leather oxfords or loafers: black for evening and dark suits, brown with navy, gray "
                 "or tan suits for daytime. For women, block heels, wedges or dressy flats beat stilettos for "
                 "standing, dancing and grass, and nude, metallic or a shade from your dress goes with most "
                 "outfits."]},

    {"id": "fashion.style.mix_and_match",
     "any": ["mix and match", "mixing and matching", "mix and matching", "mix n match", "more outfits",
             "create outfits", "put together outfits", "put outfits together", "put together an outfit",
             "putting outfits together", "putting together outfits", "make outfits", "build outfits",
             "outfit combinations", "combine my clothes", "combine clothes", "pair my clothes", "remix my wardrobe",
             "new outfits from", "outfits out of", "outfits from my", "outfits with what i have"],
     "not": DECOR + ["food", "recipe*", "furniture", "paint*", "fonts", "patterns", "prints"],
     "answers": ["Build around a base of neutrals, like navy, black, white, gray, camel and denim, so most tops go with "
                 "most bottoms, then add one or two accent colors. Pair one fitted piece with one relaxed one, repeat a "
                 "color between your top and shoes or accessories, and change the look with layers, a belt or "
                 "different shoes. What colors make up most of your wardrobe?"]},

    {"id": "fashion.style.casual_outfits",
     "any": ["casual outfit*", "outfit ideas", "outfit idea", "outfit inspiration", "weekend outfit*",
             "everyday outfit*", "casual look*", "outfits for the weekend", "weekend look*", "casual wear",
             "casual clothes", "everyday look*", "simple outfit*", "easy outfit*", "cute outfit*", "casual style",
             "laid back outfit*", "relaxed outfit*", "outfits for everyday", "everyday wear"],
     "not": ["baby", "babies", "toddler*", "dog*", "costume*", "halloween", "uniform*", "layer*", "work",
             "office", "job", "workplace", "professional", "interview*"],
     "answers": [_casual]},

    {"id": "fashion.wardrobe.style_by_age",
     "any": ["over 40", "over 50", "over 60", "over 70", "in my 40s", "in my 50s", "in my 60s", "in my 70s",
             "in your 40s", "in your 50s", "in your 60s", "older women", "older woman", "older men", "older man",
             "older people", "middle aged", "middle age", "seniors", "for my age", "age appropriate", "dress my age",
             "at my age", "after 40", "after 50", "after 60", "40 year old", "50 year old", "60 year old",
             "older ladies", "mature women", "age gracefully", "dress your age", "dressing my age", "retired",
             "in my forties", "in my fifties", "in my sixties", "late forties", "late fifties", "early fifties",
             "early sixties", "mid forties", "mid fifties", "late 40s", "late 50s", "early 50s", "early 60s",
             "mid 40s", "mid 50s"],
     "also": [WEAR + ["style", "stylish", "fashion", "fashionable", "look good", "wardrobe", "tips"]],
     "not": ["skin*", "makeup", "hair*", "exercise*", "workout*", "diet", "health*", "job", "career", "dating"],
     "weight": 0.1,
     "answers": [_by_age]},

    {"id": "fashion.style.what_suits_me",
     "any": ["looks good on me", "look good on me", "looks best on me", "look best on me", "suits me", "suit me",
             "flatters me", "flattering on me", "what styles suit", "which styles suit", "styles that suit",
             "styles suit me", "clothes that suit", "what suits my", "clothes look good on me", "what to wear for me",
             "what flatters", "styles look good on me", "what looks good", "know what looks good"],
     "not": ["glasses", "frames", "sunglass*", "hair*", "haircut*", "makeup", "color*", "colour*", "hat", "hats",
             "face shape", "job", "career", "car", "dog", "jeans", "swimsuit*", "bikini*", "dress for my body",
             "body type", "body shape", "personal style", "my style", "own style", "find my style", "style is",
             "figure out my style", "sense of style", "aesthetic*", "trend*", "wardrobe"],
     "answers": ["Try on a few different shapes and notice which make you look and feel best: most people look good "
                 "in pieces that fit at the shoulders and waist, end at a flattering point, like the hip or just "
                 "below the knee, and come in colors that suit their undertone. Photograph outfits you love, find what "
                 "they share, and build around those cuts and colors. Which pieces do you feel best in now?"]},

    {"id": "fashion.style.update_wardrobe",
     "any": ["update my wardrobe", "updating my wardrobe", "refresh my wardrobe", "refreshing my wardrobe",
             "revamp my wardrobe", "wardrobe update", "wardrobe refresh", "overhaul my wardrobe",
             "update my closet", "refresh my closet", "update my style", "change my style", "new wardrobe",
             "reinvent my style", "wardrobe makeover", "style makeover", "spring wardrobe", "summer wardrobe",
             "fall wardrobe", "winter wardrobe", "autumn wardrobe"],
     "not": ["budget", "cheap", "afford*", "trend*", "sustainab*", "eco", "ethical", "personal style", "body",
             # money and lasting quality have entries of their own (shopping.py)
             "money", "spend", "spending", "expensive", "fortune", "frugal", "broke", "will last", "that last",
             "built to last", "last for years", "long lasting", "durable", "quality",
             "home", "room", "decor*", "kitchen", "color*", "colour*", "popular", "inspiration", "capsule",
             "essential*", "pack*", "kids", "baby"],
     "weight": 0.15,
     "answers": [_update]},

    {"id": "fashion.style.comfortable_work",
     "any": ["comfortable", "comfy", "comfort", "stretchy", "stretch"],
     "also": [["work", "office", "job", "workplace", "business casual", "professional", "meetings"],
              WEAR + ["pieces", "work clothes", "workwear", "office clothes"]],
     "not": ["shoe*", "sneaker*", "boots", "heels", "flats", "footwear", "work out", "workout*", "working out",
             "gym", "exercis*", "chair*", "desk*", "mattress*", "pillow*", "home", "remote", "from home", "nurse*",
             "scrubs", "construction", "uniform*", "pregnan*", "maternity"],
     "weight": 0.15,
     "answers": ["Look for polished pieces with some stretch: ponte or knit trousers that look tailored, stretch chinos, "
                 "a soft knit blazer instead of a structured one, merino or cotton knits, and wrinkle-resistant shirts "
                 "or blouses. Pair them with loafers, flats or leather sneakers if your office allows, and keep a "
                 "cardigan at your desk for chilly air conditioning. Is your office more corporate or casual?"]},

    {"id": "fashion.style.exercise_clothes",
     "any": ["comfortable clothes", "comfy clothes", "comfortable clothing", "comfortable outfit*",
             "comfortable workout clothes", "comfortable gym clothes", "comfortable activewear", "clothes for exercising",
             "clothes for working out", "clothes to exercise in", "clothes to work out in", "clothes for the gym",
             "workout clothes", "gym clothes", "exercise clothes", "athletic clothes", "running clothes",
             "clothes for running", "clothes to run in", "what to wear to the gym", "what to wear for running",
             "what to wear while exercising", "what to wear to exercise", "what to wear to work out"],
     "also": [["exercis*", "workout*", "work out", "working out", "gym", "running", "jogging", "run", "runs",
               "fitness", "training", "cycling", "spin class", "athletic", "cardio", "aerobics", "zumba",
               "weightlifting", "lifting weights"]],
     "not": ["brand*", "store*", "where to buy", "cheap", "affordable", "budget", "yoga", "pilates", "hik*",
             "baby", "toddler", "dog", "pregnan*", "wash*", "smell*", "odor*", "stink*", "clean*"],
     "weight": 0.1,
     "answers": [_exercise]},

    {"id": "fashion.style.travel_clothes",
     "any": ["comfortable clothes", "comfy clothes", "comfortable clothing", "comfortable outfit*", "travel clothes",
             "travel outfit*", "clothes for traveling", "clothes for travelling", "clothes to travel in",
             "what to wear while traveling", "what to wear when traveling", "what to wear while travelling",
             "travel wardrobe", "sightseeing outfit*", "what to wear sightseeing", "vacation wardrobe",
             "vacation outfit*", "vacation clothes", "outfits for vacation", "outfits for my trip", "trip outfit*"],
     "also": [["travel*", "trip", "trips", "vacation", "sightseeing", "road trip", "touring", "tour", "holiday"]],
     "not": ["pack*", "suitcase", "luggage", "carry on", "plane", "flight", "flying", "airport", "pregnan*",
             "baby", "toddler", "dog", "beach", "cruise", "paris", "london", "rome", "italy", "japan", "europe"],
     "weight": 0.1,
     "answers": ["Go for stretchy, wrinkle-resistant pieces you can layer: joggers or stretch chinos, dark jeans with a "
                 "little stretch, merino or cotton tees (merino resists odor for days), a zip-up or cardigan, a light "
                 "packable jacket and broken-in sneakers or slip-ons. Stick to a few colors that mix, so every top "
                 "goes with every bottom. Where are you headed?"]},

    {"id": "fashion.style.work_dresses",
     "any": ["dress", "dresses"],
     "also": [["work", "office", "job", "workplace", "professional", "business casual", "meetings", "the office",
               "corporate"]],
     "not": ["dress code", "dress up", "dress down", "how to dress", "dressed", "dressing", "dress for success",
             "dress shirt*",
             "dress shoes", "dress pants", "dress trousers", "dress socks", "interview*", "holiday party",
             "christmas party", "wedding", "funeral", "first day", "remote", "home", "dress well", "dress better",
             "dress professionally", "nurse*", "uniform*", "wash*", "clean*", "iron*", "stain*", "rent*",
             # "dress" the verb: "I'm trying to dress more professionally for work"
             "to dress", "i dress", "you dress", "we dress", "should dress", "dress more", "dress less",
             "dress smart*", "dress casual*", "dress formal*", "dress appropriate*", "dress conservative*",
             "dress modest*", "dress the part", "dress nice*", "dress sharp*",
             # "work" the verb: "I'm apple-shaped. What dress styles work best for me?" is a body-shape ask
             "work best", "works best", "work for me", "works for me", "work on me", "work well on"],
     "weight": 0.1,
     "answers": ["Sheath, wrap, shift and A-line dresses in solid colors or small prints suit most offices: knee-length "
                 "or a little below, with sleeves or a cardigan or blazer over sleeveless styles. Pair them with pumps, "
                 "loafers or flats, and skip anything clingy, sheer or low-cut."]},

    {"id": "fashion.fit.jeans_body",
     "any": ["jeans", "jean", "denim"],
     "also": [["body type", "body shape", "my shape", "my figure", "my body", "pear", "apple", "hourglass", "petite",
               "curvy", "athletic build", "big thighs", "thick thighs", "wide hips", "short legs", "belly", "tummy",
               "muscular legs", "flatter*", "flattering", "tall", "short", "my build"]],
     "not": ["jacket*", "shorts", "skirt*", "wash*", "shrink*", "stretch out", "stain*", "brand*", "history",
             "shirt*", "dress"],
     "weight": 0.15,
     "answers": [_jeans]},
]

