"""Dressing goals people set up as context ("I'm trying to dress warmer this winter, but still look
stylish", "Can I wear sneakers with a dress?"): staying warm without bulk, sneakers with dresses and
skirts, a bridesmaid's shoes and accessories, a wardrobe for a new job, must-have accessories and
finding a tailor. What to wear to an occasion is in occasions.py and events.py."""

WARM = ["warm", "warmly", "warmer", "warmth", "winter", "cold", "colder", "freezing", "chilly", "snow", "snowy"]
CLOTHES = ["dress", "dressing", "wear", "wearing", "outfit*", "clothes", "clothing", "layer*", "coat", "coats",
           "jacket*", "sweater*", "style", "stylish", "look"]
NOT_BODY = ["muscle*", "lift*", "gym", "workout*", "protein", "weight*", "diet*", "calorie*", "bulk up", "bulking",
            "car", "house", "home", "room", "bedroom", "dog*", "cat*", "puppy", "baby", "babies", "newborn*",
            "toddler*", "sleep*", "bed", "blanket*", "tent*"]
SNEAKERS = ["sneaker*", "trainers", "tennis shoe*", "white shoes", "canvas shoes", "converse", "vans"]
DRESSES = ["dress", "dresses", "sundress*", "skirt", "skirts", "maxi dress*", "midi dress*", "slip dress*"]

ENTRIES = [
    {"id": "fashion.goal.warm_not_bulky",
     "ask": "Is it for everyday wear or a special occasion?",
     # The goal, not a style word: "a stylish winter coat" or "a puffy coat" is a shopping ask for the lists.
     "any": ["bulky", "bulkiness", "without the bulk", "without bulk", "less bulk", "marshmallow", "michelin man",
             "still look stylish", "still look good", "still look cute", "still look nice", "still look chic",
             "still look put together", "still be stylish", "still be fashionable", "stay stylish", "but stylish",
             "yet stylish", "look frumpy", "looking frumpy", "feel frumpy"],
     "also": [WARM, CLOTHES],
     "not": NOT_BODY + ["summer", "hot weather", "heat", "rain*", "boots for", "what boots"],
     "answers": ["Thin, warm layers beat one thick one: a fitted merino or thermal base layer, a fine wool or "
                 "cashmere knit, and a tailored wool coat or a slim down jacket on top. Let accessories carry the "
                 "warmth (a scarf, gloves, a beanie, wool socks and lined boots), and pick a coat that's belted or "
                 "shaped at the waist so it doesn't swallow you."]},

    {"id": "fashion.goal.sneakers_with_dress",
     "ask": "What kind of dress is it?",
     "any": SNEAKERS,
     "also": [DRESSES],
     # "dress" as a verb ("how should I dress with white sneakers?") is not a dress
     "not": ["dress shoe*", "dress code", "running", "gym", "workout*", "wash*", "clean*", "dress up", "dress down",
             "dress them", "how to dress", "how do i dress", "how should i dress", "wedding", "funeral", "formal",
             "black tie", "gala", "prom", "color*", "colour*"],
     "weight": 0.2,
     "answers": ["Yes, sneakers look great with casual dresses and skirts: clean white leather low-tops, slim retro "
                 "styles or classic canvas pairs work with sundresses, T-shirt dresses, slip dresses and denim or "
                 "midi skirts. Keep them minimal and spotless, add a denim jacket or a cardigan, and save heels or "
                 "flats for formal and evening dresses."]},

    {"id": "fashion.goal.bridesmaid",
     "ask": "Has the bride chosen a color palette yet?",
     "any": ["bridesmaid*", "maid of honor", "matron of honor"],
     "also": [["shoe*", "heels", "flats", "sandals", "wedges", "jewelry", "jewellery", "earrings", "necklace*",
               "accessor*", "bag", "clutch", "wear", "wearing", "outfit*", "what to wear"]],
     "not": ["speech*", "toast*", "gift*", "duties", "responsibilit*", "bachelorette", "hen party", "shower",
             "groomsm*", "best man"],
     "answers": ["Follow the bride's lead first: she usually picks the dress or a color palette, so check with her "
                 "before buying shoes or jewelry. Choose comfortable block heels, wedges or dressy flats in nude, "
                 "metallic or the dress color, since you'll stand through the ceremony and photos, break them in "
                 "beforehand, and keep jewelry simple unless she has a matching set in mind."]},

    {"id": "fashion.goal.new_job_wardrobe",
     "ask": "What's the dress code at the new place?",
     "any": ["work wardrobe", "office wardrobe", "wardrobe for work", "wardrobe for my new job", "work clothes",
             "clothes for work", "clothes for my new job", "outfits for work", "work outfits", "office clothes",
             "professional wardrobe", "business wardrobe"],
     "also": [["new job", "new role", "new position", "first job", "starting", "start", "just got", "just started",
               "first day", "first week", "new career"]],
     # Office clothes only: site, kitchen and ward jobs have their own gear
     "not": ["interview*", "uniform*", "scrubs", "steel toe*", "safety boot*", "construction", "warehouse",
             "kitchen", "chef*", "nurse*", "nursing", "hospital", "restaurant", "server", "waiter*", "waitress*",
             "farm*", "outdoors", "outdoor*"],
     "weight": 0.1,
     "answers": ["Start small and see what colleagues wear in your first week, then build a mix-and-match base in "
                 "two or three neutrals: two pairs of tailored trousers or a skirt, four or five tops or shirts, a "
                 "blazer, a fine knit sweater and one pair of comfortable smart shoes. Add a few pieces each payday "
                 "rather than buying everything at once."]},

    {"id": "fashion.goal.accessories_essentials",
     "ask": "Do you lean toward gold or silver?",
     "any": ["must have accessor*", "essential accessor*", "accessories every", "basic accessor*", "key accessor*",
             "accessories should i own", "accessories should i have", "accessories i need", "staple accessor*",
             "accessories to own", "accessory essentials"],
     "not": ["phone", "laptop", "car", "camera", "kitchen", "bathroom", "gaming", "console", "dog", "cat"],
     "weight": 0.1,
     "answers": ["The accessories that do the most work are a simple watch, a leather belt that matches your shoes, a "
                 "neutral everyday bag, classic sunglasses, a soft scarf, and small gold or silver studs or hoops "
                 "with one delicate necklace. Keep the metals consistent and add one statement piece, like bold "
                 "earrings, when an outfit needs it."]},

    # "Different stores have different sizes for the same measurements": no standard sizing, so go by the chart.
    {"id": "fashion.goal.sizes_vary",
     "ask": "Which kind of clothes are you shopping for?",
     "any": ["different sizes", "different sizing", "sizes vary", "sizing varies", "size varies", "sizes differ",
             "sizing differs", "sizes are different", "sizing is different", "sizes are inconsistent",
             "sizing is inconsistent", "inconsistent siz*", "vanity sizing", "sizes are all over",
             "sizing is all over", "size in one store", "size at one store", "different size in every",
             "different size at every", "same size fits differently", "sizes are not the same", "no standard size*",
             "sizes so inconsistent", "sizing so inconsistent", "sizes so different", "sizes inconsistent",
             "sizes vary so much", "sizing vary"],
     "also": [["clothes", "clothing", "shopping", "store", "stores", "shop", "shops", "brand", "brands", "jeans",
               "pants", "trousers", "dress", "dresses", "shirt*", "tops", "measurements", "medium", "small", "large"]],
     "not": ["ring", "rings", "bra", "bras", "tv", "screen*", "monitor*", "pizza*", "coffee", "drink*", "font*",
             "paper", "battery", "batteries", "tire*", "bike*", "shoe*", "sneaker*", "boots", "baby", "babies"],
     "weight": 0.1,
     "answers": ["That's normal: there's no standard sizing, and every brand cuts to its own chart, so a medium in "
                 "one store can be a large in another. Measure your chest or bust, waist, hips and inseam, compare "
                 "them with each store's size chart instead of the label, read reviews for 'runs small' or 'runs "
                 "large', and note your size in the brands that fit you."]},

    {"id": "fashion.goal.tailor",
     "ask": "What do you want altered?",
     "any": ["tailor", "tailors", "seamstress*", "alterations", "alteration shop*", "get it altered",
             "get them altered", "have it altered"],
     "also": [["find", "good", "choose", "pick", "look for", "trust", "recommend*", "how much", "cost", "worth",
               "where"]],
     "not": ["tailor my resume", "tailor your resume", "tailor a resume", "tailor my cv", "tailored to",
             "tailor it to", "tailor the", "cover letter*"],
     "answers": ["Ask well-dressed friends or a good menswear or bridal shop who they use, read recent reviews, and "
                 "test a new tailor with a simple job like hemming trousers. A good one pins the garment on you, "
                 "tells you honestly what can and can't be fixed, and quotes a price and date up front; a basic hem "
                 "usually costs about $15 to $25."]},
]
