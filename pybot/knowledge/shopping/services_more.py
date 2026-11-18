"""Mall services and money asks next to the shopping topics: cash machines, nursing rooms and family
restrooms, stroller and wheelchair loans; customs fees on overseas orders; balance transfers, what
replaced Mint, student discounts on tech, whether a site raises the price when you look again; wedding
registry gifts bought elsewhere and when to send the gift; sharing a warehouse-club membership.
Where the restrooms are is shopping.mall_map.restrooms."""

from ._shared import MALL

_PLACE = MALL + ["department store", "department stores", "outlet mall", "outlet malls", "shopping center",
                 "shopping centre", "food court", "target", "walmart", "costco", "ikea"]

ENTRIES = [
    {"id": "shopping.mall_map.atm",
     "any": ["atm", "atms", "cash machine", "cash machines", "cashpoint", "withdraw cash", "get cash", "take out cash",
             "cash back"],
     "also": [_PLACE],
     "not": ["fee for my bank", "card stuck", "card swallowed", "skimmer", "robbed", "work at"],
     "answers": ["Most malls have a few ATMs, usually near the food court, guest services and the main entrances, "
                 "and the directory or the mall's app marks them. Bank-branded machines cost less than the "
                 "stand-alone kind, which can charge $3 to $5, and grocery stores and drugstores give free cash "
                 "back at the register when you pay with a debit card."],
     "ask": ""},

    {"id": "shopping.mall_map.nursing_room",
     "any": ["family restroom", "family restrooms", "family bathroom", "family bathrooms", "nursing room",
             "nursing rooms", "lactation room", "lactation rooms", "lactation pod", "mothers room", "mother s room",
             "breastfeed", "breastfeeding", "breast feed", "nurse my baby", "pump", "pumping", "changing table",
             "changing tables", "baby changing", "change a diaper", "change my baby"],
     "also": [_PLACE + ["store", "stores", "shopping"]],
     "not": ["at home", "my bathroom", "buy a", "which pump", "best pump", "gas pump", "pump gas", "tire", "bike pump",
             "sump pump", "heat pump", "pool pump", "pump up"],
     "answers": ["Most big malls have them: family restrooms with changing tables and a nursing or lactation room "
                 "are usually by the food court or guest services, and some have private Mamava pods. Department "
                 "stores like Nordstrom often have a quiet lounge too, and in the US breastfeeding in public is "
                 "legal everywhere, so you're never limited to those rooms."],
     # Outranks the where-are-the-restrooms row (two groups, 0.67) on nursing-room asks.
     "weight": 0.12,
     "ask": ""},

    {"id": "shopping.mall_map.stroller_loan",
     "any": ["stroller", "strollers", "pushchair", "pushchairs", "wheelchair", "wheelchairs", "mobility scooter",
             "mobility scooters", "electric scooter", "kiddie car", "car stroller", "motorized cart"],
     "also": [_PLACE, ["rent", "rental", "rentals", "borrow", "loan", "loaner", "lend", "lends", "lending",
                       "available", "provide", "provides",
                       "offer", "offers", "free", "get one", "have them", "have one", "do they have"]],
     "not": ["buy a", "best stroller", "which stroller", "fold", "travel system"],
     "answers": ["Many malls lend or rent strollers, kid-car strollers and wheelchairs at guest services, free or "
                 "for a few dollars with an ID left as a deposit, and some have mobility scooters too. They're "
                 "first come, first served, so call or check the mall's website before a busy weekend."],
     "ask": ""},

    {"id": "shopping.online.customs_fees",
     "any": ["customs", "customs fee", "customs fees", "duty", "duties", "import tax", "import taxes", "import fee",
             "import fees", "import vat", "tariff", "tariffs", "de minimis", "brokerage fee"],
     "also": [["order", "orders", "ordering", "ordered", "buy", "buying", "bought", "package", "packages", "parcel",
               "parcels", "online", "website", "shipping", "shipped", "delivery", "ship", "from china", "from the uk",
               "from the us", "from europe", "from japan", "overseas", "abroad", "international", "another country",
               "temu", "shein", "aliexpress", "etsy", "ebay"]],
     "not": ["airport", "flight", "travel", "trip", "declare", "bring back", "carry on", "luggage", "suitcase",
             "cruise", "passport", "duty free", "duty-free", "jury duty", "heavy duty", "on duty", "off duty",
             "duties at work", "job duties", "my duties", "border crossing", "tariffs on cars", "economy", "trade war",
             "stock", "stocks", "sell", "selling", "my customers"],
     "answers": ["Possibly. Most countries charge import VAT or duty on overseas orders above a small threshold, and "
                 "the US ended its $800 duty-free allowance in 2025, so most packages from abroad now owe something. "
                 "Big sites often add it at checkout; otherwise the carrier, like DHL, FedEx or UPS, bills you before "
                 "delivery, sometimes plus a handling fee. Look for 'duties included' when you order."],
     "ask": ""},

    {"id": "shopping.money.balance_transfer",
     "any": ["balance transfer", "balance transfers", "balance transfer card", "balance transfer cards",
             "transfer my balance", "transfer a balance", "transfer the balance", "0% apr", "0 apr", "zero percent apr",
             "0% interest card", "0% interest credit card", "zero interest card", "zero interest credit card",
             "0 percent interest card"],
     "answers": ["A balance transfer card moves your existing credit card debt onto a new card at 0% interest for an "
                 "intro period, usually 12 to 21 months, for a one-time fee of about 3 to 5% of the amount. It "
                 "saves a lot if you clear the balance before the promo ends, when the regular rate of 20% or more "
                 "kicks in, so divide the debt by the months and pay that much, and don't add new charges."],
     "ask": ""},

    {"id": "shopping.money.mint_gone",
     "any": ["mint", "mint app", "intuit mint", "mint com"],
     "also": [["app", "apps", "budget", "budgeting", "still", "shut down", "shutting down", "shut", "replacement",
               "replace", "instead", "alternative", "alternatives", "gone", "closed", "discontinued", "available",
               "like mint", "used mint", "use mint", "using mint"]],
     "not": ["mint tea", "mint leaves", "mint leaf", "mint plant", "peppermint", "spearmint", "mint chocolate",
             "mint condition", "mint green", "grow mint", "growing mint", "mint julep", "mint sauce", "mojito", "breath",
             "toothpaste", "gum", "coin", "coins", "us mint", "the mint", "mint mobile", "mint chip", "ice cream",
             "recipe", "garden"],
     "answers": ["Mint is gone: Intuit shut it down in March 2024 and moved users to Credit Karma, which tracks "
                 "spending but has few budgeting tools. The usual replacements are Monarch Money (the closest match, "
                 "paid), YNAB for hands-on budgeting, Rocket Money for tracking and cancelling subscriptions, and "
                 "EveryDollar or Goodbudget for simple envelope budgets."],
     "ask": ""},

    {"id": "shopping.deal.student_discount",
     "any": ["student discount", "student discounts", "student pricing", "student price", "education pricing",
             "education discount", "educational discount", "edu discount", "college student discount", "unidays",
             "student beans", "teacher discount", "teacher discounts"],
     "also": [["laptop", "laptops", "macbook", "macbooks", "ipad", "ipads", "computer", "computers", "electronics",
               "apple", "dell", "hp", "lenovo", "microsoft", "samsung", "software", "headphones", "tech", "airpods",
               "tablet", "pc"]],
     "answers": ["Yes, it's worth using: Apple's education pricing takes about $100 off a MacBook and often adds a gift "
                 "card in the summer back-to-school promo, and Dell, HP, Lenovo, Samsung and Microsoft give students "
                 "and teachers about 5 to 10% off, more in back-to-school sales. You verify with a school email or "
                 "through UNiDAYS or Student Beans, and parents buying for a student usually qualify too."],
     "ask": ""},

    {"id": "shopping.deal.price_watching",
     "any": ["raise prices", "raise the price", "raises the price", "raised the price", "raising the price",
             "price goes up", "prices go up", "price went up", "price keeps going up", "jack up the price",
             "increase the price", "increased the price", "change the price", "change prices", "changes the price",
             "dynamic pricing", "personalized pricing", "surveillance pricing", "cookies", "incognito",
             "private browsing", "price keeps changing", "prices keep changing"],
     "also": [["look", "looking", "looked", "view", "viewed", "viewing", "check", "checking", "checked", "visit",
               "visited", "browsing", "search", "searching", "again", "track", "tracking", "history", "watch",
               "watching", "keep", "every time", "know i want"],
              ["online", "website", "websites", "site", "sites", "store", "stores", "amazon", "shop", "shopping", "item",
               "product", "flight", "flights", "hotel", "hotels", "app", "apps", "cart"]],
     "not": ["inflation", "why are prices", "gas", "rent", "stock", "stocks", "my prices", "my shop", "my store",
             "my etsy", "my business", "delete cookies", "clear cookies", "clear my cookies", "bake", "baking", "recipe"],
     "answers": ["Mostly no. Online prices do change, sometimes several times a day on Amazon or with demand for "
                 "flights and hotels, but for everyone at once; there's little evidence a shop raises the price "
                 "because you looked again, and incognito mode rarely changes what you see. To pay less, set a price "
                 "alert on Keepa, CamelCamelCamel or Google Shopping, and an item left in your cart sometimes brings "
                 "a discount email."],
     # Price words + looking again + a shop must beat the online-or-in-store comparison (compare, 0.82).
     "weight": 0.15,
     "ask": ""},

    {"id": "shopping.gift.registry_elsewhere",
     "any": ["registry", "registries"],
     "also": [["different store", "another store", "other store", "somewhere else", "elsewhere", "cheaper somewhere",
               "cheaper at", "found it cheaper", "lower price", "buy it at", "same item", "different website",
               "another website", "other website", "a different site", "another site", "on sale at", "cheaper online"]],
     "not": ["create", "make a registry", "set up", "start a registry", "my registry", "our registry"],
     "answers": ["Yes, buy the same item wherever it's cheaper, then go back to the registry and mark it as purchased "
                 "(most have a 'bought elsewhere' button) so nobody doubles up. Ship it to the couple with a gift "
                 "receipt or bring it yourself, and keep your receipt in case they need to exchange it."],
     "ask": ""},

    {"id": "shopping.gift.wedding_gift_timing",
     "any": ["wedding gift", "wedding gifts", "wedding present", "wedding presents", "gift for the wedding",
             "gift for their wedding", "registry gift"],
     "also": [["when", "how soon", "how early", "how late", "too late", "before the wedding", "after the wedding",
               "deadline", "timing", "a year", "months after", "weeks before", "send it", "mail it", "bring it",
               "bring the gift", "ship it", "bring a gift", "to the reception"]],
     "not": ["how much", "what to get", "what should i get", "ideas", "idea", "cost", "spend", "afford", "cash or",
             "thank you note", "thank you notes", "wrap", "wrapping"],
     "answers": ["Ideally before the wedding or within about three months after it. Etiquette allows up to a year, "
                 "but sooner is kinder, and having it shipped to the couple's home beats carrying a box to the "
                 "reception, where gifts can get lost. If you can't attend, send it around the wedding date with a "
                 "card."],
     # Must beat the wedding-planning timeline (occasions.wedding.timeline, 0.72) on "when" asks.
     "weight": 0.15,
     "ask": ""},

    {"id": "shopping.money.club_membership_share",
     "any": ["costco membership", "costco card", "costco memberships", "sam s club membership", "sams club membership",
             "bj s membership", "bjs membership", "warehouse club membership", "club membership", "membership card"],
     "also": [["share", "sharing", "shared", "split", "splitting", "friend", "friends", "roommate", "roommates",
               "neighbor", "neighbors", "household card", "second card", "extra card", "add someone", "add my",
               "use my card", "borrow", "lend", "guest", "guests", "bring someone"]],
     "not": ["gym", "netflix", "spotify", "streaming", "amazon prime", "prime membership", "cancel", "refund"],
     "answers": ["Partly. A Costco membership includes a free household card for one adult at the same address, and "
                 "Sam's Club and BJ's work about the same way, so a partner or roommate is covered. Sharing with a "
                 "friend elsewhere breaks the rules, and the photo on the card gets checked, so instead let one "
                 "member buy the bulk packs and split them and the cost."],
     "ask": ""},
]
