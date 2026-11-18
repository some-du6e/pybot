"""Shopping questions that fell back to "it depends" in the #203 sweep: sale seasons, return windows,
restocking fees, warranties, review red flags, buy-now-pay-later trouble, spending rules, sizing words,
why stores price and play music the way they do, haggling, furnishing a first home, and paying off a card.

Each entry is narrow: a named thing (restocking fee, 30-day rule, true to size) or a named thing plus the
shopping word that makes the sense clear (haggle + flea market, credit card + warranty).
"""

_SHOP = ["store", "stores", "shop", "shops", "item", "items", "thing", "things", "something", "stuff",
         "purchase", "purchases", "bought", "buy", "order", "orders", "ordered", "online", "amazon", "target",
         "walmart", "costco", "best buy", "clothes", "refund", "receipt", "retailer", "retailers"]


def _haggle(turn, ctx):
    if turn.has_any(("farmers market", "farmers markets", "farmer market", "produce stand", "farm stand")):
        return ("A little, politely, is fine, but don't push hard: farmers already set fair prices on thin "
                "margins. Your best chances are near closing time, when they'd rather not haul produce home, or "
                "when you buy a lot ('Could you do a deal if I take three?'). Paying cash and coming back every "
                "week often earns you extras without asking.")
    return ("Yes, haggling is expected at flea markets, yard sales and antique stalls. Ask 'Is that your best "
            "price?', offer about 20 to 30% below the tag, bundle several pieces for one price, carry small "
            "bills, and go late in the day, when sellers want to clear out. Thrift chains like Goodwill have "
            "fixed prices, though.")


def _paid_off(turn, ctx):
    if turn.has_any(("credit card", "credit cards", "my card", "my cards")):
        return ("Congratulations, that's a big win! Keep the card open, since closing it can lower your credit "
                "score, put one small bill on it that you pay in full each month, and send what you used to pay "
                "toward savings so the habit keeps working for you.")
    return ("Congratulations, that's a huge milestone! Keep the momentum by sending the amount you were paying "
            "each month to your next goal: an emergency fund of three to six months of costs first, then "
            "retirement or a big purchase.")


_RUNS_SMALL = {"shein": "Shein", "zara": "Zara", "h m": "H&M", "temu": "Temu", "aliexpress": "AliExpress",
               "fashion nova": "Fashion Nova"}


def _brand_sizes(turn, ctx):
    name = "That brand"
    for key, label in _RUNS_SMALL.items():
        if turn.has_any((key,)):
            name = label
            break
    return ("Yes, %s tends to run small, often by a full size, especially in fitted tops, dresses and jeans. "
            "Ignore the letter size and compare your bust, waist and hip measurements with each item's own "
            "size chart, read reviews with photos for fit notes, and size up if you're between sizes." % name)


ENTRIES = [
    {"id": "shopping.habits.january_sales",
     "any": ["january sale", "january sales", "january clearance", "new year sale", "new year sales",
             "new years sale", "new years sales", "white sale", "white sales", "post holiday sale",
             "post holiday sales", "after holiday sales", "post christmas sales", "after christmas sales"],
     "not": ["job", "jobs", "hiring", "car", "cars", "house", "houses"],
     "answers": ["For some things, yes: January is when stores clear winter stock and holiday leftovers, so "
                 "coats, boots, sweaters, bedding and towels (the old 'white sales'), Christmas decorations and "
                 "fitness gear are often 30 to 70% off. TVs, laptops and big appliances are usually cheaper "
                 "around Black Friday, though, so don't hold out for January on those."],
     "ask": ""},

    {"id": "shopping.habits.online_cheaper_why",
     "any": ["cheaper online", "cheaper on amazon", "cheaper on the website", "less online", "lower online",
             "online prices", "online price", "prices online", "price online"],
     "also": [["why", "how come", "reason", "reasons", "explain"]],
     "not": ["flight", "flights", "hotel", "hotels", "ticket", "tickets", "insurance", "gas", "fuel"],
     "answers": ["Online sellers skip a lot of a shop's costs, like rent, floor staff and shelf space, ship "
                 "from big warehouses, and know rivals are one click away, so they cut prices to win the "
                 "comparison; some chains also run web-only deals. Many stores, like Target and Best Buy, "
                 "will match their own website's price at the register if you show it."],
     "ask": ""},

    {"id": "shopping.habits.return_window",
     "any": ["return", "returns", "returning", "return window", "return policy", "return period",
             "return something", "return things", "return it", "send back", "send it back"],
     "also": [["how long", "how many days", "how much time", "time limit", "deadline", "window", "too late",
               "days do i have", "days to return"],
              _SHOP],
     "not": ["flight", "trip", "vacation", "work", "school", "library", "rental car", "tax", "taxes",
             "home from", "come back", "go back", "surgery", "baby", "maternity", "injury", "gift card",
             "mattress", "deposit",
             # How long the money takes to come back is returns.py's refund cell.
             "get a refund", "get my refund", "get the refund", "get my money", "get your money", "money back",
             "refund take", "refund takes", "refund to show", "refund to come", "refund to arrive",
             "refund to process", "refund to post", "receive my refund", "receive a refund", "see my refund",
             "see the refund", "refund come", "refund arrive", "refund show up"],
     "answers": ["It's usually 30 days, but it varies a lot by store: Amazon gives 30 days on most items, "
                 "Walmart and Target about 90 (closer to 30 for electronics), Best Buy only 15, and Costco "
                 "has no set limit except 90 days on electronics. Things bought in November and December often "
                 "get an extended window into January, and your receipt or the store's returns page has the "
                 "exact rules."],
     "ask": ""},

    {"id": "shopping.habits.restocking_fee",
     "any": ["restocking fee", "restocking fees", "restock fee", "restocking charge", "restocking"],
     "answers": ["A restocking fee is a charge, usually 10 to 25% of the price, that some stores take off your "
                 "refund when you return something that's been opened, like electronics, furniture, appliances "
                 "or special orders, to cover checking, repacking and reselling it at a discount. It's listed in "
                 "the return policy, so look before you buy; it usually doesn't apply to faulty or wrong items."],
     "ask": ""},

    {"id": "shopping.habits.manufacturer_warranty",
     "any": ["manufacturer warranty", "manufacturers warranty", "manufacturer s warranty", "factory warranty",
             "standard warranty", "limited warranty", "warranty cover", "warranty covers", "warranty usually cover",
             "warranty actually cover", "does a warranty", "what does a warranty", "warranty include"],
     "not": ["car", "cars", "vehicle", "truck", "house", "home warranty", "roof", "credit card", "extended"],
     "answers": ["A manufacturer's warranty covers defects in materials and workmanship, meaning parts that fail "
                 "under normal use, for a set time, usually one year on electronics and appliances and sometimes "
                 "longer on key parts like a motor or compressor. It doesn't cover drops, spills, normal wear, "
                 "misuse or repairs by someone unauthorized, and you'll need your receipt to prove the date."],
     "ask": ""},

    {"id": "shopping.habits.card_warranty",
     "any": ["credit card", "credit cards", "my card", "card benefits", "amex", "american express", "visa",
             "mastercard"],
     "also": [["warranty", "warranties", "extend warranties", "extended warranty", "purchase protection",
               "protect my purchase", "protect purchases"]],
     "focus": [["warranty", "warranties", "purchase protection", "protection", "cover", "covered", "extend"]],
     "answers": ["Many do. Lots of Visa Signature, World Mastercard and American Express cards add up to a year "
                 "to the maker's warranty when you pay with the card, and many also give purchase protection "
                 "against theft or damage for the first 90 to 120 days. Check your card's benefits guide, and "
                 "keep the receipt and statement in case you need to claim, before paying for an extended plan."],
     "ask": ""},

    {"id": "shopping.habits.all_five_star",
     "any": ["five star", "5 star", "perfect reviews", "perfect ratings", "all positive reviews",
             "only positive reviews", "only good reviews", "all good reviews", "no bad reviews",
             "no negative reviews"],
     "also": [["review", "reviews", "rating", "ratings", "rated"],
              ["only", "all", "every", "nothing but", "too good", "suspicious", "trust", "fake", "real",
               "legit", "no bad", "no negative"]],
     "not": ["hotel", "hotels", "restaurant", "restaurants", "uber", "driver", "airbnb", "movie", "movies"],
     "answers": ["Be a little wary. Real products almost always collect some 3- and 4-star reviews, so a page "
                 "of short, gushing 5-star ones, especially posted within days of each other or by reviewers "
                 "with few other reviews, often means paid or free-product reviews. Read the newest and the "
                 "critical reviews, look for buyers' photos, and treat a rating from only a handful of reviews "
                 "as unproven."],
     "ask": ""},

    {"id": "shopping.habits.bnpl_missed",
     "any": ["missed payment", "missed payments", "miss a payment", "missed a payment", "miss payments",
             "late payment", "late payments", "pay late", "can not pay", "cannot pay", "behind on payments",
             "late fee", "late fees", "do not pay"],
     "also": [["affirm", "klarna", "afterpay", "sezzle", "pay later", "pay in 4", "pay in four", "bnpl",
               "paypal pay in 4"]],
     "answers": ["Klarna and Afterpay usually charge a late fee of up to about $7 or $8 and pause your account, "
                 "so you can't make new purchases; Affirm charges no late fees but can report missed payments "
                 "to the credit bureaus. If it stays unpaid it can go to collections and hurt your credit "
                 "score, so pay as soon as you can or contact them in the app to move the date."],
     "ask": ""},

    {"id": "shopping.habits.wait_rule",
     "any": ["30 day rule", "thirty day rule", "24 hour rule", "48 hour rule", "72 hour rule", "one week rule",
             "wait 30 days", "wait a month before buying", "wait before buying", "wait before i buy",
             "sleep on it"],
     "also": [["shopping", "shop", "buy", "buying", "purchase", "purchases", "spend", "spending", "impulse",
               "money", "budget", "want", "cart"]],
     "not": ["dating", "relationship", "job", "tax", "taxes", "stock", "stocks"],
     "answers": ["When you want something you don't need, write it down with the price and the date, then wait "
                 "30 days before buying it. If you still want it and it fits your budget, go ahead; most "
                 "impulse wants fade long before then. For smaller things, a 24- or 48-hour version works the "
                 "same way, and leaving items in an online cart is an easy way to do it."],
     "ask": ""},

    {"id": "shopping.habits.no_spend",
     "any": ["no spend challenge", "no spend month", "no spend week", "no spend weekend", "no spend day",
             "no spend days", "no buy challenge", "no buy year", "no buy month", "spending freeze",
             "spending fast", "buying freeze", "shopping ban", "no spend"],
     "answers": ["A no-spend challenge is a set stretch, often a weekend, a week or a month, when you buy only "
                 "essentials like rent, bills, groceries and gas and nothing extra: no takeout, new clothes, "
                 "gadgets or online orders. Write your rules down first, unsubscribe from store emails, plan "
                 "free things to do, and put what you save toward a goal or a debt."],
     "ask": "How long are you thinking of trying it?"},

    {"id": "shopping.habits.brand_runs_small",
     "any": ["shein", "zara", "temu", "aliexpress", "fashion nova", "h m"],
     "also": [["size", "sizes", "sizing", "run small", "runs small", "run big", "runs big", "run large",
               "runs large", "fit small", "fits small", "smaller", "bigger", "size up", "size down"]],
     "not": ["return", "returns", "refund", "safe", "legit", "scam", "quality", "ethical", "shipping"],
     "answers": [_brand_sizes],
     "ask": ""},

    {"id": "shopping.habits.true_to_size",
     "any": ["true to size", "tts", "runs small", "runs large", "runs big", "run small", "run large",
             "fits small", "fits large"],
     "also": [["mean", "means", "meaning", "definition", "stand for", "what is", "what does"]],
     "answers": ["'True to size' means the item fits like your usual size, so you can order the size you "
                 "normally wear. 'Runs small' means it fits tighter or shorter than usual, so size up, and "
                 "'runs large' means size down. Reviewers judge it against their usual size, so check the "
                 "item's measurements too."],
     "ask": ""},

    {"id": "shopping.habits.store_music",
     "any": ["music", "songs", "playlist", "playlists", "background music", "christmas music"],
     "also": [["store", "stores", "shop", "shops", "mall", "malls", "supermarket", "supermarkets", "grocery",
               "grocery store", "retail", "retailers", "while you shop", "shopping", "clothing store",
               "clothing stores"],
              ["why", "how come", "reason", "play", "plays", "playing", "always"]],
     "not": ["my store", "my shop", "my cafe", "license", "copyright", "work", "job", "music store",
             "music stores", "record store", "record stores", "record shop", "instrument", "instruments",
             "guitar", "piano", "vinyl", "buy music", "sell music", "headphones", "while i shop", "app"],
     "answers": ["Music sets the pace and the mood, and both change how much people buy: slow, soft music makes "
                 "shoppers walk slower and stay longer, and in one classic supermarket study it lifted sales by "
                 "about 38%. Upbeat music suits quick shops and younger crowds, and familiar tunes make waits "
                 "feel shorter, so each chain picks its playlist on purpose."],
     "ask": ""},

    {"id": "shopping.habits.charm_pricing",
     "any": ["99", "99 cents", "charm pricing", "psychological pricing", "odd pricing", "97 cents", "end in 97",
             "ending in 97"],
     "also": [["price", "prices", "pricing", "priced", "price tag", "price tags", "cents", "end in", "ends in",
               "ending in", "end with", "ending with"],
              ["why", "how come", "reason", "trick", "point", "work", "works", "mean", "means"]],
     "not": ["percent", "phone", "iphone", "tickets", "app", "apps"],
     "answers": ["It's called charm pricing: we read prices left to right, so $9.99 feels closer to $9 than to "
                 "$10, and the store looks cheaper for the cost of one cent. Studies find prices ending in .99 "
                 "sell more, which is why nearly every shop uses them, while luxury brands stick to round "
                 "numbers to signal quality. At Costco, a price ending in .97 marks a clearance markdown."],
     "ask": ""},

    {"id": "shopping.habits.haggle_market",
     "any": ["haggle", "haggling", "haggled", "bargain", "bargaining", "negotiate", "negotiating", "barter",
             "ask for a discount", "ask for a lower price", "talk them down", "lower price", "better price",
             "better deal", "make an offer", "offer less"],
     "also": [["farmers market", "farmers markets", "farmer market", "produce stand", "farm stand",
               "flea market", "flea markets", "garage sale", "garage sales", "yard sale", "yard sales",
               "market stall", "craft fair", "antique", "antiques", "antique store", "antique shop",
               "estate sale", "estate sales", "swap meet"]],
     "answers": [_haggle],
     "ask": ""},

    {"id": "shopping.habits.negotiate_furniture",
     "any": ["negotiate", "negotiating", "haggle", "haggling", "lower price", "better price", "better deal",
             "talk them down", "bargain", "ask for a discount", "get a discount", "price down"],
     "also": [["furniture", "sofa", "sofas", "couch", "couches", "mattress", "mattresses", "appliance",
               "appliances", "dining table", "bed frame", "furniture store", "showroom", "floor model",
               "recliner", "sectional", "dresser"]],
     "not": ["marketplace", "craigslist", "used", "secondhand", "second hand", "rent", "landlord", "lease"],
     "answers": ["Usually, yes: furniture and mattresses carry big markups. Ask for the floor model or a "
                 "discontinued piece, often 20 to 50% off, ask them to match a rival's price or add free "
                 "delivery, and shop at month's end or on holiday weekends like Presidents Day and Memorial "
                 "Day, when salespeople have targets to hit. Be friendly, name your price, and be ready to walk "
                 "away."],
     "ask": ""},

    {"id": "shopping.habits.furnish_first_home",
     "any": ["need furniture", "furnish", "furnishing", "furniture for my", "buy furniture", "buying furniture",
             "get furniture", "no furniture", "furniture shopping"],
     "also": [["first house", "first home", "new house", "new home", "first apartment", "new apartment",
               "new place", "just moved", "moving into", "moved into", "empty", "first flat", "new flat"]],
     "not": ["kids room", "nursery", "office", "rent out", "airbnb"],
     "answers": ["Start with what you use every day: a good bed and mattress, a sofa or comfy chairs, and a "
                 "table to eat at, then add storage and decor slowly as you learn how you use each room. "
                 "Measure rooms, doorways and stairs before you buy, set a budget per room, and mix in "
                 "secondhand finds from Facebook Marketplace or estate sales, which are great for solid wood "
                 "dressers and tables."],
     "ask": "Which room do you want to tackle first?"},

    {"id": "shopping.habits.paid_off",
     "any": ["paid off", "paid it off", "paid them off", "debt free", "cleared my debt", "cleared our debt",
             "cleared my credit card", "last payment", "final payment"],
     "also": [["credit card", "credit cards", "my card", "my cards", "debt", "debts", "loan", "loans",
               "student loan", "student loans", "car loan", "balance", "mortgage", "free"]],
     "not": ["how do i", "how can i", "how to", "fastest way", "best way", "should i pay", "hard work",
             "practice", "training", "studying", "effort"],
     "answers": [_paid_off],
     "ask": ""},

    {"id": "shopping.habits.price_drop",
     "any": ["drop", "drops", "go down", "goes down", "come down", "comes down", "get cheaper", "gets cheaper",
             "price drop", "price drops", "go on sale", "goes on sale", "drop in price", "go down in price"],
     "also": [["price", "prices", "cheaper", "sale"],
              ["will", "going to", "soon", "predict", "tell if", "know if", "know when", "worth waiting",
               "should i wait", "how do i know", "how can i tell", "likely"]],
     "not": ["gas", "house", "houses", "home prices", "housing", "stock", "stocks", "flight", "flights",
             "hotel", "hotels", "egg", "eggs", "bitcoin", "crypto", "rent", "interest", "rates", "tv", "tvs",
             "television", "laptop", "laptops", "iphone", "car", "cars", "mattress", "black friday"],
     "answers": ["Check its price history: CamelCamelCamel and Keepa chart Amazon prices for months, and Google "
                 "Shopping shows whether today's price is low, typical or high. If it has dipped before around "
                 "sales like Prime Day or Black Friday, it likely will again, so set a price alert at your "
                 "target and wait; new models also push older ones down."],
     "ask": ""},
]
