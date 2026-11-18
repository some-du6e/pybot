"""Other aspects of the everyday shopping topics, round 2 (task #774): returning an online order in a
store, how long a refund takes, why online prices keep changing, researching a big purchase, driving
across town to save, the quietest time to shop, gift card etiquette, what to bring shopping with a
toddler, a child lost at the mall, whether the 50/30/20 split is realistic, budgeting on an uneven
income, a spreadsheet or an app, pesticides on organic farms, organic milk and meat, whether the bigger
pack is cheaper, student discounts on clothes, sale days of the week, spending the emergency fund on a
card balance, hearing about flash sales early, a scarf for a coat, and pantry staples."""

ENTRIES = [
    {"id": "shopping.returns.online_order_in_store",
     "any": ["return", "returns", "returned", "returning", "take it back", "take them back", "bring it back",
             "bring them back", "exchange it", "exchange them"],
     "also": [["online", "website", "app", "ordered", "delivered", "shipped", "on amazon"],
              ["store", "stores", "in store", "in person", "physical store", "brick and mortar", "location",
               "branch", "local store", "nearest store", "at the mall", "kohl's", "whole foods", "ups store"]],
     "not": ["return policy", "return policies", "tax", "taxes", "flight", "rental", "library", "rented",
             "how long", "refund take", "return shipping", "pay for shipping", "label"],
     "answers": ["Usually, yes, at chains that sell both online and in stores, like Target, Walmart, Best Buy, "
                 "Macy's, Gap and Nordstrom: bring the item, the order email or packing slip and the card you paid "
                 "with, and it's often quicker than mailing it back. Marketplace and third-party seller items and "
                 "online-only lines usually have to go back by mail. Amazon orders can be dropped off, often with "
                 "no box or label, at Whole Foods, Kohl's or a UPS Store."],
     "ask": ""},
    {"id": "shopping.returns.refund_timing",
     "any": ["refund", "refunds", "refunded", "my refund", "the refund"],
     "also": [["how long", "how many days", "how soon", "how quickly", "when will", "when do i", "when should i",
               "still waiting", "not received", "have not received", "have not gotten", "have not got",
               "not gotten", "taking so long", "taking forever", "take to", "normal wait"]],
     "not": ["tax", "taxes", "irs", "flight", "flights", "airline", "airlines", "ticket", "tickets", "hotel",
             "booking", "concert", "deposit", "insurance", "scam", "scammed", "how long do i have",
             "how many days do i have", "deadline", "window", "too late", "cancel", "cancelled", "canceled",
             "subscription", "gym"],
     "answers": ["Once the store has your return and processes it, a refund to a credit card usually shows up in "
                 "3 to 7 business days, and a debit card can take up to 10, depending on your bank. Returns by "
                 "mail add the shipping time, so allow about two weeks in all, while store credit and PayPal are "
                 "usually faster. If it's been longer since they confirmed the return, contact the store with "
                 "your return tracking number, then your card company."],
     "ask": ""},
    {"id": "shopping.prices.why_online_prices_change",
     "any": ["price change", "price changes", "price changed", "price changing", "prices change",
             "prices changed", "prices changing", "price keeps changing", "prices keep changing",
             "price keep changing", "price went up", "prices went up", "price goes up and down",
             "prices go up and down", "price fluctuates", "prices fluctuate", "dynamic pricing", "price jumped",
             "prices jumped", "price jumps", "price dropped and then", "price keeps going up", "keep changing",
             "keeps changing", "kept changing", "go up and down", "goes up and down", "fluctuate", "fluctuates",
             "fluctuating", "every time i check", "every time i look", "each time i check", "each time i look"],
     "also": [["online", "amazon", "website", "websites", "site", "sites", "app", "cart", "every time", "each time",
               "overnight", "hour", "hours", "day to day", "daily", "walmart", "best buy", "target"],
              ["price", "prices", "pricing", "cost", "costs"]],
     "not": ["flight", "flights", "airfare", "plane", "hotel", "hotels", "gas", "fuel", "stock", "stocks",
             "shares", "crypto", "bitcoin", "house", "houses", "housing", "rent", "uber", "lyft", "surge",
             "inflation", "tariff", "tariffs", "egg", "eggs"],
     "answers": ["It's dynamic pricing: big online stores like Amazon, Walmart and Best Buy reprice items by "
                 "algorithm many times a day, reacting to competitors, demand, stock levels and the season. "
                 "Prices usually aren't raised just because you looked before, though checking in a private "
                 "window costs nothing. A price tracker like CamelCamelCamel or Keepa shows an item's price "
                 "history, so you can set an alert and buy at a dip instead of guessing."],
     "ask": ""},
    {"id": "shopping.research.big_purchase",
     "any": ["big purchase", "big purchases", "large purchase", "large purchases", "major purchase",
             "major purchases", "big ticket item", "big ticket items", "expensive purchase", "expensive purchases"],
     "also": [["how many stores", "how many shops", "how many places", "how many websites", "how many sites",
               "research", "researching", "compare", "comparing", "comparison", "decide", "deciding",
               "decision", "before buying", "before i buy", "before i decide", "before making", "shop around",
               "shopping around", "reviews", "how do i choose", "how to choose"]],
     "not": ["credit card", "loan", "finance", "financing", "save up", "saving up", "budget for", "afford",
             "partner", "spouse", "husband", "wife", "talk to", "regret", "remorse", "impulse", "24 hour",
             "wait a day", "waiting period"],
     "answers": ["Check three kinds of sources: an independent review like Consumer Reports, Wirecutter or RTINGS "
                 "to pick the model, a price tracker or Google Shopping to find the lowest current price across "
                 "stores, and two or three retailers' pages for shipping, warranty and return terms. Past three or "
                 "four stores you rarely save more. Then buy when the price dips, or ask the store you prefer to "
                 "match the lowest one."],
     "ask": ""},
    {"id": "shopping.prices.drive_to_save",
     "any": ["drive to another store", "driving to another store", "drive to a different store",
             "driving to a different store", "drive across town", "driving across town", "drive farther",
             "drive further", "driving farther", "driving further", "out of my way", "worth the drive",
             "worth driving", "worth the gas", "worth the trip", "extra trip", "drive to save", "driving to save",
             "drive an hour", "drive 30 minutes", "drive 20 minutes", "across town", "other side of town",
             "farther away", "further away", "extra miles", "out of the way", "a few miles away"],
     "also": [["save", "saving", "cheaper", "deal", "discount", "price", "prices", "dollars", "bucks"],
              ["store", "stores", "shop", "shops", "costco", "walmart", "target", "aldi", "outlet", "outlets",
               "grocery", "groceries", "supermarket", "gas station", "cheaper gas"]],
     "not": ["commute", "move", "moving", "job", "school", "dealership", "national park", "beach", "airport",
             "concert", "wedding", "visit"],
     "answers": ["Count the trip as part of the price: a 10-mile round trip costs a few dollars in gas and wear "
                 "plus half an hour of your time. Saving $20 or more on one item is usually worth a short drive; a "
                 "30-minute trip for a few dollars isn't, and neither is driving miles out of your way to save 10 "
                 "cents a gallon on gas. Ask your nearby store to price match first, since many will, or combine "
                 "the trip with other errands."],
     "ask": ""},
    {"id": "shopping.when.quietest_time",
     "any": ["weekday", "weekdays", "least crowded", "less crowded", "not crowded", "not as crowded",
             "quietest time", "quietest day", "quietest days", "avoid the crowds", "avoid crowds",
             "beat the crowds", "busiest time", "busiest day", "busiest days", "less busy", "least busy",
             "not too busy"],
     "also": [["shop", "shopping", "store", "stores", "the mall", "mall", "malls", "grocery", "groceries",
               "supermarket", "shopping district", "outlet", "outlets", "costco", "target", "walmart", "ikea",
               "downtown", "shops", "boutiques"],
              ["best time", "best day", "best days", "better", "when", "what time", "which day", "what day",
               "weekday", "weekend", "weekends", "or"]],
     "not": ["parking", "park", "flight", "flights", "airport", "gym", "beach", "restaurant", "theme park",
             "disney", "museum", "zoo", "black friday", "christmas", "holiday", "holidays", "delivery", "online",
             "deals", "sale", "sales", "cheaper", "discount"],
     "answers": ["Weekday mornings are the quietest, especially Tuesday to Thursday soon after opening, when "
                 "shelves are freshly stocked and staff have time to help. Saturday afternoons are the busiest, "
                 "Sundays fill up after lunch, weekday evenings get the after-work rush, and the weeks before a "
                 "holiday are crowded every day. If a weekend is your only option, go right at opening or in the "
                 "last hour or two before closing."],
     "ask": ""},
    {"id": "shopping.gifts.gift_card_etiquette",
     "any": ["gift card", "gift cards", "giftcard", "giftcards", "gift certificate", "gift certificates"],
     "also": [["tacky", "rude", "lazy", "impersonal", "thoughtless", "cop out", "copout", "lame", "boring",
               "insulting", "personal enough", "too impersonal", "unthoughtful", "low effort", "no effort",
               "bad gift", "bad present", "good gift", "good present", "good idea", "appropriate", "acceptable",
               "weird", "awkward", "offensive", "okay to give", "ok to give", "fine to give", "alright to give",
               "all right to give"]],
     "not": ["expire", "expires", "expired", "expiration", "balance", "lost", "stolen", "scam", "scams",
             "scammer", "refund", "sell", "selling", "cash out", "fraud", "hacked", "pay with", "pay for", "irs",
             "use a gift card", "using a gift card"],
     "answers": ["Not at all: gift cards are one of the most-wanted gifts, especially for teens, students and "
                 "people who are hard to shop for. Make it personal by picking a store, restaurant or app they "
                 "love rather than a generic Visa card, and add a handwritten note or a small treat, like a coffee "
                 "shop card tucked into a mug. About $25 to $50 is plenty for a friend or coworker."],
     "ask": ""},
    {"id": "shopping.kids.what_to_bring_toddler",
     "any": ["what should i bring", "what to bring", "what do i bring", "what should i pack", "what to pack",
             "what do i need to bring", "what should i take", "what to take", "diaper bag", "bring with me",
             "bring along", "essentials"],
     "also": [["toddler", "toddlers", "baby", "babies", "infant", "little one", "little ones", "newborn",
               "preschooler", "2 year old", "3 year old", "two year old", "three year old"],
              ["shopping", "the mall", "mall", "store", "grocery", "groceries", "errands", "errand", "target",
               "costco", "walmart", "supermarket", "ikea"]],
     "not": ["birthday", "party", "plane", "flight", "trip", "travel", "vacation", "beach", "hospital", "daycare",
             "school", "camp", "sleepover", "zoo", "theme park", "disney", "restaurant", "wedding", "registry",
             "baby shower"],
     "answers": ["Pack snacks and a water cup, a couple of small toys or board books, wipes, a spare diaper and a "
                 "change of clothes, and bring the stroller or a carrier even if they like to walk. Go after a nap "
                 "and a meal, keep the trip short with a list, and give your toddler a job, like holding the list "
                 "or finding the bananas, so they feel part of it."],
     "ask": ""},
    {"id": "shopping.kids.lost_at_the_mall",
     "any": ["get lost", "gets lost", "got lost", "getting lost", "lost child", "lost kid", "lost kids",
             "get separated", "separated", "wander off", "wanders off", "wandered off", "lose sight",
             "lose track", "lose my kid", "lose my child", "lose my son", "lose my daughter", "lost my kid",
             "lost my child", "lost my son", "lost my daughter", "lose each other"],
     "also": [["mall", "malls", "store", "stores", "shopping", "supermarket", "grocery store", "department store",
               "shopping center", "costco", "target", "walmart", "ikea", "outlet"],
              ["kid", "kids", "child", "children", "son", "daughter", "toddler", "toddlers", "little one", "boy",
               "girl", "my 4 year old", "my 5 year old", "my 6 year old"]],
     "not": ["phone", "luggage", "bag", "wallet", "dog", "cat", "puppy", "car", "keys", "parking", "parked",
             "weight"],
     "answers": ["Before you go, snap a photo of what your child is wearing, write your phone number on their arm "
                 "or a wristband, and agree that if they get lost they stay put and ask a worker at a checkout, or "
                 "a mom with kids, for help. If it happens, tell the nearest employee or mall security right away: "
                 "most big stores and malls have a 'Code Adam' alert that watches the exits until the child is "
                 "found."],
     "ask": ""},
    {"id": "money.budget.fifty_thirty_twenty_realistic",
     "any": ["50 30 20", "fifty thirty twenty", "50 20 30"],
     "also": [["realistic", "unrealistic", "work", "works", "working", "possible", "doable", "achievable",
               "too hard", "cannot", "can not", "hard", "impossible", "expensive city", "rent is", "does not fit",
               "adjust", "modify", "change", "alternative", "instead", "really", "actually", "outdated", "still"]],
     "answers": ["It's a good starting point, not a law. In high-rent areas needs often take 60 to 70% of "
                 "take-home pay, so plenty of people run 60/20/20 or 70/20/10 and still do fine. The part worth "
                 "keeping is the order: cover needs, save something every month, even 5 to 10% to start, then "
                 "spend what's left on wants. Track a month of real spending and set your own split from that."],
     "ask": ""},
    {"id": "money.budget.irregular_income",
     "any": ["irregular income", "variable income", "uneven income", "inconsistent income", "unsteady income",
             "unpredictable income", "income changes", "income varies", "income vary", "income fluctuates",
             "income is not steady", "income is not consistent", "income is not stable", "income is irregular",
             "paid irregularly", "paycheck varies", "paychecks vary", "paycheck changes", "pay changes",
             "pay varies", "earnings vary", "different every month", "changes every month",
             "varies every month", "freelance income", "freelancer", "freelancing", "self employed", "gig work",
             "gig worker", "seasonal work", "commission only", "work on commission"],
     "also": [["budget", "budgeting", "budgets", "plan my money", "manage my money", "managing my money",
               "save money", "saving money", "bills"]],
     "not": ["tax return", "quarterly", "health insurance", "mortgage", "loan", "apartment", "landlord",
             "invoice", "invoices", "clients", "rates"],
     "answers": ["Build your budget on a lean month, not an average one: list the must-pay bills and make a "
                 "bare-bones plan your lowest typical income covers. In good months, park the extra in a separate "
                 "buffer account until it holds one to three months of expenses, then pay yourself the same "
                 "'salary' from it each month. If you're self-employed, set aside 25 to 30% of every payment for "
                 "taxes before anything else."],
     "ask": ""},
    {"id": "money.budget.spreadsheet_or_app",
     "any": ["spreadsheet", "spreadsheets", "excel", "google sheets", "pen and paper", "on paper"],
     "also": [["app", "apps", "budgeting app", "budget app", "ynab", "monarch", "everydollar", "software"],
              ["budget", "budgeting", "money", "expenses", "spending", "finances", "track"]],
     "answers": ["Either works; the best one is the one you'll keep up with. A spreadsheet (Google Sheets and "
                 "Excel have free budget templates) costs nothing, keeps your data private and bends to any setup, "
                 "but you enter every purchase yourself. Apps like YNAB, Monarch or EveryDollar link your "
                 "accounts, sort spending automatically and send reminders, but most cost about $8 to $15 a month "
                 "after a trial. Many people start with a sheet and switch if they stop updating it."],
     "ask": ""},
    {"id": "food.organic.pesticides_allowed",
     "any": ["pesticide", "pesticides", "spray", "sprays", "sprayed", "chemicals", "herbicide", "herbicides",
             "insecticide", "insecticides", "roundup", "glyphosate"],
     "also": [["organic"]],
     "not": ["garden", "gardening", "lawn", "yard", "weeds", "aphids", "houseplant", "houseplants", "my plants",
             "plants", "roses", "bugs", "pests", "homemade", "diy", "make my own", "cleaning", "cleaner",
             "cleaners", "dirty dozen", "which fruits", "which vegetables", "which produce", "worth", "skin",
             "shampoo", "makeup", "mattress", "cotton", "clothes"],
     "answers": ["Yes, but from a much shorter list: organic farmers can use natural or mined pesticides like "
                 "copper, sulfur, neem oil and Bt (a soil bacterium), plus a few approved synthetic ones, while "
                 "most synthetic pesticides and weedkillers are banned. Tests find organic produce carries fewer "
                 "and lower residues, though conventional produce is almost always within safety limits too. "
                 "Rinsing produce under running water removes much of what's on the surface either way."],
     "ask": "",
     # Ties with the general organic entry, whose answer says organic means no synthetic pesticides.
     "weight": 0.05},
    {"id": "food.organic.milk_and_meat",
     "any": ["organic milk", "organic meat", "organic chicken", "organic beef", "organic eggs", "organic dairy",
             "organic pork", "organic turkey", "organic cheese", "organic yogurt"],
     "also": [["worth", "better", "healthier", "difference", "different", "why", "pay extra", "pay more",
               "price", "expensive", "cost", "should i", "benefit", "benefits", "point"]],
     "answers": ["Organic milk and meat come from animals raised on organic feed with outdoor access and no "
                 "routine antibiotics or added hormones, but the nutrition is close to conventional; organic and "
                 "grass-fed milk has a little more omega-3. US rules already ban added hormones in chicken and "
                 "pork, so organic chicken buys better welfare and no antibiotics rather than a hormone "
                 "difference. Organic milk also lasts longer, since most of it is ultra-pasteurized."],
     "ask": ""},
    {"id": "shopping.unit_price.bigger_not_always_cheaper",
     "any": ["bigger size", "bigger sizes", "larger size", "larger sizes", "bigger package", "bigger packages",
             "larger package", "larger packages", "bigger box", "bigger boxes", "bigger bottle", "bigger bottles",
             "bigger pack", "bigger packs", "larger pack", "family size", "jumbo size", "jumbo pack",
             "value size", "value pack", "economy size", "bulk size", "the bigger one", "the larger one",
             "buying bigger", "buy bigger", "bigger container", "larger container"],
     "also": [["cheaper", "better deal", "better value", "save", "saving", "savings", "per ounce", "per unit",
               "unit price", "unit prices", "worth", "cost less", "costs less", "always", "value", "deal"]],
     "not": ["clothes", "shirt", "shoes", "pants", "jeans", "tv", "screen", "dog", "cat", "bed", "mattress",
             "car", "suv", "house", "apartment", "pizza"],
     "answers": ["Usually, but not always. Big packs often cost less per ounce, yet sales on the smaller size, "
                 "'family size' snacks and some cereals, sauces and detergents flip it, so check the unit price on "
                 "the shelf tag (price per ounce, pound or 100 g) every time. And the bigger pack only saves money "
                 "if you finish it before it goes stale, spoils or gets lost at the back of the cupboard."],
     "ask": ""},
    {"id": "shopping.deal.student_discount_clothes",
     "any": ["student discount", "student discounts", "students discount", "student deal", "student deals",
             "unidays", "student beans", "studentbeans"],
     "also": [["clothes", "clothing", "fashion", "shoes", "sneakers", "outfit", "outfits", "jeans", "brands",
               "stores", "shops", "retailers", "where", "which", "how can i", "how do i", "get"]],
     "not": ["laptop", "laptops", "macbook", "ipad", "computer", "computers", "electronics", "software", "train",
             "bus", "transit", "flight", "flights", "museum", "movie", "movies", "spotify", "amazon prime",
             "insurance", "phone plan", "apple", "microsoft", "adobe"],
     "answers": ["Sign up with UNiDAYS or Student Beans using your school email: they verify you once and unlock "
                 "student codes, usually 10 to 20% off, at brands like ASOS, Nike, Adidas, Levi's, J.Crew, "
                 "Madewell and Urban Outfitters. Many shops also give about 10% off in store if you show a student "
                 "ID, so ask at the register before you pay."],
     "ask": ""},
    {"id": "shopping.sales.best_day_of_week",
     "any": ["day of the week", "days of the week", "which day", "what day", "best day", "certain days",
             "certain day", "specific day", "specific days", "particular day", "particular days", "best days"],
     "also": [["sale", "sales", "deal", "deals", "markdown", "markdowns", "marked down", "mark down", "mark downs",
               "mark things down", "mark clothes down", "discount", "discounts", "cheaper", "clearance",
               "lowest prices"],
              ["shop", "shopping", "store", "stores", "clothes", "clothing", "buy", "retailers", "target",
               "kohl's", "walmart", "macy's", "old navy", "online"]],
     "not": ["flight", "flights", "airfare", "plane", "hotel", "hotels", "gas", "car", "cars", "tickets",
             "cruise", "grocery", "groceries", "supermarket", "black friday", "cyber monday", "prime day",
             "birthday", "year", "month", "season"],
     "answers": ["There's no magic day, but there are patterns: many stores mark clothes down early in the week, "
                 "Monday to Wednesday, after the weekend rush, and online sales and promo codes often launch "
                 "Thursday or Friday to catch weekend shoppers. So midweek mornings are a good time to check the "
                 "clearance racks in person. The surest way is to ask a salesperson when that store does its "
                 "markdowns; many will tell you."],
     "ask": ""},
    {"id": "money.emergency_fund.use_for_debt",
     "any": ["emergency fund", "emergency savings", "rainy day fund"],
     "also": [["use", "using", "dip into", "drain", "draining", "empty", "raid", "tap", "take money", "take out",
               "pull from", "wipe out", "spend"],
              ["credit card", "credit cards", "card balance", "debt", "debts", "loan", "loans", "student loan",
               "student loans", "car loan", "medical bill", "medical bills"]],
     "not": ["invest", "investing", "401k", "retirement", "house", "down payment", "wedding", "vacation"],
     "answers": ["Usually not all of it. Keep a starter cushion of about $1,000 or one month of expenses, then "
                 "putting anything above that toward a card that charges 20% or more makes sense, since no savings "
                 "account pays that much. Draining the fund completely just means the next car repair goes back "
                 "on the card. Once the card is paid off, send what you were paying it each month back into "
                 "savings."],
     "ask": ""},
    {"id": "shopping.deal.hear_about_sales_early",
     "any": ["flash sale", "flash sales", "lightning deal", "lightning deals", "sales", "sale", "deals",
             "flash deals", "promo codes", "coupons"],
     "also": [["before they happen", "before it happens", "before they start", "before it starts",
               "ahead of time", "in advance", "find out about", "hear about", "know about", "get notified",
               "be notified", "notification", "notifications", "alerts", "first to know", "early access",
               "heads up", "never miss", "stop missing", "keep missing", "always miss", "miss out on"]],
     "not": ["black friday", "cyber monday", "prime day", "price alert", "price drop", "flight", "flights",
             "airfare", "fake", "real deal", "actually a deal", "scam", "scams", "tickets", "concert"],
     "answers": ["Sign up for the email lists and app notifications of the stores you shop most, since flash "
                 "sales go to subscribers first, often with early access, and follow them on Instagram or TikTok. "
                 "Deal sites like Slickdeals and RetailMeNot let you set keyword alerts, and a price tracker like "
                 "Honey, Keepa or CamelCamelCamel pings you when a specific item drops. A separate email folder "
                 "keeps the promos from swamping your inbox."],
     "ask": ""},
    {"id": "fashion.accessories.scarf_with_coat",
     "any": ["scarf", "scarves", "scarfs"],
     "also": [["coat", "coats", "jacket", "jackets", "parka", "puffer", "overcoat", "trench", "peacoat"],
              ["match", "matches", "go with", "goes with", "pick", "choose", "color", "colour", "pair",
               "wear with", "style", "what kind", "which"]],
     "not": ["knit", "knitting", "crochet", "sew", "wash", "washing", "clean", "gift", "fold", "tie a",
             "how to tie", "wrap"],
     "answers": ["Contrast the coat: a patterned or bright scarf livens up a plain black, navy, gray or camel "
                 "coat, while a patterned or bold coat looks best with a solid scarf in one of its colors. Match "
                 "the weight and mood too: a chunky knit with a puffer or parka, a fine wool, cashmere or silk "
                 "scarf with a tailored wool coat. Neutral coats take almost anything, so the scarf is the easiest "
                 "place to add color."],
     "ask": ""},
    {"id": "shopping.list.pantry_staples",
     "any": ["pantry staples", "pantry staple", "pantry essentials", "pantry basics", "pantry items",
             "stock my pantry", "stock the pantry", "stock a pantry", "stocked pantry", "well stocked",
             "keep in the pantry", "keep in my pantry", "have in my pantry", "have in the pantry",
             "always have on hand", "keep on hand", "kitchen staples", "basic groceries"],
     "also": [["pantry", "kitchen", "cupboard", "cupboards", "groceries", "grocery", "food", "foods", "cook",
               "cooking", "meals", "on hand"]],
     "not": ["budget", "cheap", "tight", "dollars", "pest", "pests", "moths", "bugs", "ants", "mice", "organize",
             "organizing", "organization", "shelves", "shelf", "label", "labels", "containers", "emergency",
             "hurricane", "storm", "power outage", "baby", "dog", "cat", "office", "camping", "vegan", "keto",
             "gluten", "first aid", "medicine"],
     "answers": ["A good base that keeps for months: rice, pasta, oats, flour, canned tomatoes, beans, tuna and "
                 "broth, peanut butter, olive oil, vinegar, honey, salt, pepper and a few spices like garlic "
                 "powder, cumin, paprika and chili flakes, plus onions, garlic and potatoes. With those, eggs and "
                 "a bag of frozen vegetables, you can always pull together pasta, fried rice, a frittata or a bean "
                 "soup."],
     "ask": ""},
]
