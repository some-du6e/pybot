"""Where to buy a kind of thing: the stores and sites people use for furniture, home decor,
mattresses, clothes, shoes, groceries, books, gifts, toys, beauty, sports and outdoor gear,
kitchenware, jewelry, plants, baby gear, art and craft supplies, glasses, bikes, appliances and pet
supplies.

"Near me" and "in my area" asks are live (pybot/live/places.py), electronics shops are
technology.apps.electronics and second-hand shopping is fashion.shop.thrift, so they stay out.
Name only chains that are still trading: Joann and Party City closed in 2025.
"""

WHERE = ["where can i buy", "where can i get", "where can i find", "where should i buy", "where should i get",
         "where should i shop", "where should i look", "where should i go", "where do i buy", "where do i get",
         "where do people buy", "where do people usually buy", "where do you recommend", "where to buy",
         "where to get", "where to shop", "where to look", "where is the best place", "where is a good place",
         "best place to buy", "best places to buy", "good place to buy", "good places to buy", "best place to get",
         "good place to get", "best place to shop", "good place to shop", "good places to shop", "which store",
         "which stores", "what store", "what stores", "which shop", "which shops", "what shops", "which website",
         "which websites", "what website", "what websites", "which sites", "best stores", "good stores",
         "best store", "good store", "best websites", "good websites", "stores that sell", "shops that sell",
         "places to shop", "recommend a store", "recommend any stores", "recommend some stores",
         "recommend a good store", "best selection", "online stores", "online shops"]

NOT_LOCAL = ["near me", "nearby", "in my area", "around here", "close to me", "local", "in town", "open now",
             "right now", "today", "tonight", "second hand", "secondhand", "thrift", "vintage", "pre owned",
             "preowned", "preloved", "pre loved", "consignment", "resale", "rent", "rental", "borrow"]


def _row(id_, things, answer, extra_not=(), weight=0.15):
    # A where-to-buy ask: the modules for the thing itself answer what to choose, not where to shop.
    return {"id": "shopping.where." + id_, "any": WHERE, "also": [things], "not": NOT_LOCAL + list(extra_not),
            "weight": weight, "answers": [answer], "ask": ""}


ENTRIES = [
    _row("furniture",
         ["furniture", "couch", "couches", "sofa", "sofas", "sectional", "dining table", "bed frame", "dresser",
          "bookshelf", "bookcase", "office chair", "coffee table", "nightstand"],
         "For furniture, IKEA and Wayfair are the budget-friendly picks, Target and Amazon cover basics, Ashley and "
         "Living Spaces sell whole rooms, and West Elm, Crate & Barrel and Pottery Barn are the step up. Facebook "
         "Marketplace and estate sales are great for solid second-hand pieces.",
         ["outdoor furniture", "patio"]),
    _row("decor",
         ["home decor", "decor", "wall art", "rug", "rugs", "curtains", "throw pillows", "cushions", "picture frames",
          "lamps", "home goods", "homeware", "homewares", "decorations for my home", "candles"],
         "For home decor, HomeGoods and TJ Maxx have ever-changing finds at low prices, Target and IKEA cover the "
         "basics, World Market is good for global pieces, and West Elm, Anthropologie and Pottery Barn for a "
         "polished look. Etsy is great for handmade art and prints.",
         ["christmas", "halloween", "party"]),
    _row("mattress",
         ["mattress", "mattresses"],
         "Online brands like Casper, Purple, Saatva, Nectar and Tuft & Needle ship to your door with trials of 100 "
         "nights or more, Costco sells well-reviewed mattresses with an easy return policy, and Mattress Firm or a "
         "local store lets you lie on several before you choose."),
    _row("clothes",
         ["clothes", "clothing", "outfits", "jeans", "dresses", "shirts", "tops", "sweaters", "jackets", "coats",
          "workwear", "work clothes", "office clothes", "t shirts", "leggings"],
         "For clothes, Uniqlo, H&M, Zara and Gap are good for basics, Old Navy and Target for budget picks, Nordstrom "
         "and Macy's for many brands under one roof, and ASOS or Amazon online. TJ Maxx and Marshalls sell brands at a "
         "discount, and ThredUp or Poshmark are great second-hand.",
         ["baby", "kids clothes", "kid clothes", "children's clothes", "toddler", "wedding dress", "prom"]),
    _row("shoes",
         ["shoes", "sneakers", "boots", "heels", "sandals", "footwear", "loafers"],
         "For shoes, DSW, Famous Footwear and Foot Locker have big selections, Zappos and Nordstrom offer free "
         "returns online, and brand stores like Nike, Adidas, New Balance and Clarks carry full ranges. For running "
         "shoes, a specialty running store will watch you run and fit you properly."),
    _row("groceries",
         ["groceries", "grocery", "food shopping", "cheap food", "fresh produce", "organic food", "organic produce"],
         "Aldi and Lidl have the lowest everyday prices, Costco and Sam's Club are best for bulk, Trader Joe's for "
         "affordable specialty items, Walmart and Target for one-stop trips, and Whole Foods or a co-op for organic. "
         "A farmers market is best for seasonal produce.",
         ["delivery", "deliver", "online", "app"]),
    _row("books",
         ["books", "a book", "this book", "novels", "a novel", "paperbacks", "used books", "ebooks", "e books",
          "audiobooks"],
         "Bookshop.org sells online while supporting independent bookstores, Amazon and Barnes & Noble have the "
         "biggest range, ThriftBooks and AbeBooks are cheap for used copies, and the Libby app lets you borrow "
         "e-books and audiobooks free with a library card.",
         ["textbook", "textbooks", "recipe", "recipes", "comic book", "coloring book", "flight", "flights",
          "hotel", "hotels", "tickets", "appointment"]),
    _row("gifts",
         ["gifts", "gift", "presents", "present", "unique gifts", "gift ideas", "stocking stuffers"],
         "For gifts, Etsy has handmade and personalized pieces, Uncommon Goods is full of unusual ideas, and Target, "
         "Amazon and Nordstrom cover the classics. A local boutique or museum shop often has something nobody else "
         "will give.",
         ["gift card", "gift cards", "wrap", "wrapping"]),
    _row("toys",
         ["toys", "toy", "lego", "legos", "kids toys", "educational toys"],
         "Target, Walmart and Amazon have the widest range of toys, the LEGO Store and Barnes & Noble are good for "
         "older kids, and independent toy shops or brands like Melissa & Doug and Fat Brain Toys are great for "
         "quality wooden and educational toys.",
         ["dog", "dogs", "cat", "cats", "pet", "pets"]),
    _row("beauty",
         ["makeup", "make up", "skincare", "skin care", "beauty products", "cosmetics", "perfume", "fragrance",
          "fragrances", "nail polish"],
         "Sephora and Ulta carry the most brands and reward points, drugstores like CVS and Walgreens and Target have "
         "affordable lines such as e.l.f., CeraVe and Maybelline, and brand websites often sell exclusive sets. Ulta "
         "also stocks drugstore brands next to high-end ones."),
    _row("sports_gear",
         ["sports equipment", "sports gear", "sporting goods", "camping gear", "hiking gear", "outdoor gear",
          "fitness equipment", "gym equipment", "workout gear", "camping equipment", "hiking boots", "tent",
          "tents", "workout clothes", "athletic wear", "activewear"],
         "Dick's Sporting Goods and Academy Sports carry gear for most sports, REI is the go-to for camping and "
         "hiking (with a great return policy for members), and Amazon and Walmart cover the basics cheaply. For "
         "bikes, golf clubs or running shoes, a specialty shop will fit you properly."),
    _row("kitchenware",
         ["kitchenware", "kitchen supplies", "cookware", "pots and pans", "kitchen gadgets", "kitchen knives",
          "knives", "kitchen tools", "bakeware", "dinnerware", "utensils", "kitchen stuff"],
         "Target, HomeGoods and IKEA are good for affordable kitchen basics, Williams Sonoma and Sur La Table for "
         "higher-end cookware and knives, and Amazon or Costco for brands like Lodge, OXO and Le Creuset at good "
         "prices. Restaurant supply stores sell sturdy pans and sheet trays cheaply."),
    _row("jewelry",
         ["jewelry", "jewellery", "earrings", "necklace", "necklaces", "bracelet", "bracelets", "engagement ring",
          "engagement rings", "wedding ring", "wedding rings", "wedding bands"],
         "For jewelry, Etsy has handmade and personalized pieces, Mejuri and Kendra Scott are popular for everyday "
         "fine jewelry, and department stores like Macy's and Nordstrom carry many brands. For an engagement ring, a "
         "local jeweler or Blue Nile online, with a GIA or IGI grading report for the stone."),
    _row("plants",
         ["plants", "houseplants", "house plants", "indoor plants", "succulents", "seedlings", "vegetable seeds",
          "flower seeds", "trees", "shrubs"],
         "A local nursery or garden center has the healthiest plants and the best advice, Home Depot and Lowe's are "
         "cheap for basics, Trader Joe's and IKEA sell low-cost houseplants, and online shops like The Sill and "
         "Bloomscape ship potted plants to your door.",
         ["power plant", "plant based", "plant-based"]),
    _row("baby",
         ["baby clothes", "baby stuff", "baby gear", "baby items", "baby products", "stroller", "strollers",
          "car seat", "car seats", "crib", "cribs", "nursery furniture", "diapers", "kids clothes", "kid clothes",
          "children's clothes", "toddler clothes"],
         "Target, Walmart and Amazon carry most baby brands, Carter's and Old Navy are great for affordable baby and "
         "kids' clothes, and Target's Cat & Jack line has a one-year return guarantee. Facebook Marketplace and "
         "consignment shops are good for used gear, but buy car seats new.",
         ["registry"]),
    _row("crafts",
         ["art supplies", "craft supplies", "crafts supplies", "yarn", "fabric", "sewing supplies", "paints",
          "acrylic paint", "watercolors", "oil paints", "canvases", "scrapbooking supplies", "beads"],
         "Michaels and Hobby Lobby carry most craft and art basics (watch for their coupons), Blick Art Materials is "
         "best for artist-grade paint and paper, Amazon covers the rest, and a local yarn or fabric shop has better "
         "quality and good advice.",
         ["wall paint", "house paint", "paint my", "paint the", "walls", "car", "fabric softener"]),
    _row("glasses",
         ["eyeglasses", "prescription glasses", "new glasses", "pair of glasses", "contact lenses", "contacts lenses",
          "reading glasses", "eyewear"],
         "Warby Parker and Zenni sell prescription glasses online for far less than most opticians, Costco Optical "
         "and Target Optical are good value in person, and your eye doctor's office is best for complex "
         "prescriptions. Contacts are cheapest from 1-800 Contacts, Costco or your insurer's partner store."),
    _row("bikes",
         ["bike", "bikes", "bicycle", "bicycles", "e bike", "e bikes", "ebike", "ebikes"],
         "A local bike shop is best for getting the right size and free tune-ups, REI and Trek or Specialized "
         "dealers carry quality bikes, and Costco, Target and Walmart sell budget ones. For used bikes, try Facebook "
         "Marketplace and check the frame size and the brakes before you pay.",
         ["exercise bike", "stationary bike", "spin bike", "peloton"]),
    _row("appliances",
         ["appliances", "appliance", "washer", "dryer", "fridge", "refrigerator", "dishwasher", "washing machine",
          "stove", "oven", "microwave"],
         "Home Depot and Lowe's have frequent appliance sales and deliver with haul-away of the old one, Best Buy and "
         "Costco are good value (Costco adds extra warranty coverage), and local appliance stores often price-match "
         "and service what they sell."),
    _row("pet_supplies",
         ["pet supplies", "dog food", "cat food", "pet food", "dog toys", "cat toys", "dog supplies", "cat supplies",
          "cat litter", "dog bed", "cat tree"],
         "Chewy has the biggest range with autoship discounts, Petco and PetSmart are best for shopping in person "
         "(and grooming), Costco is cheap for bulk food and beds, and an independent pet store often stocks quality "
         "brands and gives good advice."),
]
