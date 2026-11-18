"""Other aspects of the everyday shopping topics, found by asking the dev topics another way: trying
things on in a store and buying online, when seasonal clothes hit clearance, why milk sits at the back
and how supermarkets are laid out, cash or an off-registry gift, vanity sizing, what 'natural' means on
a label, store credit cards, credit or debit for safety, and paying off debt or saving first."""

import re


def _has(turn, words):
    text = " %s " % re.sub(r"[^a-z0-9' ]+", " ", turn.text)
    return any((" %s " % w) in text for w in words)


SEASON_CLOTHES = ["summer clothes", "summer clothing", "summer stuff", "summer dresses", "summer wear", "winter clothes",
                  "winter clothing", "winter coat", "winter coats", "winter wear", "winter boots", "spring clothes",
                  "spring clothing", "fall clothes", "fall clothing", "autumn clothes", "swimsuit", "swimsuits",
                  "swimwear", "bathing suit", "bathing suits", "coats", "boots", "sandals", "shorts", "sweaters",
                  "jackets", "seasonal clothes", "seasonal clothing"]

_SEASONS = (
    (["summer", "swimsuit", "swimsuits", "swimwear", "bathing suit", "bathing suits", "sandals", "shorts"],
     "Summer clothes go on clearance from mid-July through August, as stores clear space for fall stock, and the "
     "deepest markdowns, often 50 to 70% off, land in late August and around Labor Day. Swimsuits follow the same "
     "curve: the Fourth of July sales are the first good dip, and early September has the leftovers for the least."),
    (["winter", "coat", "coats", "boots", "sweaters", "jackets"],
     "Winter coats, boots and sweaters go on clearance after the holidays: sales start right after Christmas, and "
     "the steepest markdowns come in late January and February, once spring stock arrives. Black Friday has decent "
     "early deals, but the best prices on leftover sizes are at the end of the season."),
    (["spring"],
     "Spring clothes hit clearance in May and June, as summer stock takes over the floor, with the deepest cuts "
     "just before the July sales; Memorial Day weekend is usually the first big markdown."),
    (["fall", "autumn"],
     "Fall clothes are marked down from late October through November, and Black Friday and the weeks after it "
     "usually bring the lowest prices before winter stock fills the racks."),
)


def _clearance(turn, ctx):
    for words, answer in _SEASONS:
        if _has(turn, words):
            return answer
    return ("Clothes go on clearance at the end of each season, about six to eight weeks after they arrive: summer "
            "in July and August, winter after the holidays in January, with the steepest markdowns just before the "
            "next season's stock lands.")


_CASH = ["cash", "money", "a check", "a cheque", "gift card", "gift cards"]


def _registry(turn, ctx):
    if _has(turn, _CASH):
        return ("Yes, cash or a check is a perfectly good wedding gift, and many couples prefer it, especially if they "
                "already live together. Put it in a card with a warm note, hand it over at the reception or mail it "
                "beforehand, and don't feel you have to match the registry's prices; a registry is a guide, not a "
                "rule.")
    return ("Not at all: a registry is a guide, not a rule, and a thoughtful gift off the list, or cash in a card, is "
            "perfectly polite. Pick something in the spirit of what they asked for, like a nicer version of a small "
            "registry item, or go in on a bigger gift with friends, and include a gift receipt so they can swap it.")


_FLAVOR = ["natural flavor", "natural flavors", "natural flavour", "natural flavours", "naturally flavored",
           "naturally flavoured", "natural flavoring", "natural flavorings"]


_NOT_NATURAL = ["natural disaster", "natural disasters", "natural gas", "natural hair", "natural light",
                "natural selection", "natural remedy", "natural remedies", "natural birth", "naturally curly",
                "natural wine", "makeup", "skincare", "skin care", "shampoo", "cosmetic", "cosmetics", "deodorant",
                "supplement", "supplements", "natural sugar", "natural sugars", "natural history", "natural resources",
                "natural fiber", "natural fibers", "natural look", "natural numbers", "dog food", "cat food",
                "candle", "candles", "perfume", "essential oil", "essential oils"]


_TRAVEL = ["travel", "traveling", "travelling", "abroad", "overseas", "trip", "vacation", "holiday", "hotel",
           "rental car", "foreign", "another country"]


def _credit_or_debit(turn, ctx):
    if _has(turn, _TRAVEL):
        return ("Use a credit card for most spending abroad: pick one with no foreign transaction fee, and it gives "
                "you fraud protection and covers hotel and rental-car holds without freezing your own cash. Keep a "
                "debit card for ATM cash, from bank-owned machines, and always choose to pay in the local currency "
                "when a card terminal asks.")
    return ("A credit card is safer, especially online: if the number is stolen, US law caps what you owe at $50 and "
            "most cards make it $0, and it's the bank's money at stake while they investigate. A debit card draws "
            "straight from your checking account, so a thief can empty it and you may wait days or weeks to get the "
            "money back. A virtual card number, Apple Pay or Google Pay hides your real number for extra safety.")


ENTRIES = [
    {"id": "shopping.etiquette.showrooming",
     "any": ["try on", "trying on", "try things on", "try clothes on", "try it on", "try them on", "tried on",
             "showroom", "showrooming", "see it in person", "look at it in the store", "test it in the store",
             "check it out in the store", "in a store and then", "in the store and then", "in store and then",
             "in person and then"],
     "also": [["online", "cheaper online", "on amazon", "website", "web"],
              ["rude", "wrong", "ethical", "unethical", "okay", "ok", "fair", "bad", "frowned upon", "allowed",
               "mean", "guilty", "bad form"]],
     "not": ["return", "returns", "refund", "makeup", "lipstick", "tester", "testers", "at home", "without trying",
             "cannot try", "can not try", "fit", "fits", "size", "sizes", "sizing"],
     "answers": ["It isn't rude: it's so common it has a name, showrooming, and stores expect it. Be considerate, "
                 "though: rehang what you try, don't tie up a salesperson if you've already decided to buy online, "
                 "and ask whether the store will match the online price, since many chains will, which saves you "
                 "shipping and return hassles. If a small local shop gave you real help, buying from them keeps it "
                 "around."],
     "ask": ""},
    {"id": "shopping.sales.clearance_timing",
     "any": ["clearance", "go on sale", "goes on sale", "on sale", "end of season sale", "end of season sales",
             "end of season", "markdown", "markdowns", "marked down", "cheapest time", "best time to buy",
             "discounted"],
     "also": [SEASON_CLOTHES,
              ["when", "what time", "what month", "which month", "best time", "how soon", "how long until"]],
     "not": ["school uniform", "uniforms", "online order"],
     "answers": [_clearance],
     "ask": ""},
    {"id": "shopping.store.milk_at_back",
     "any": ["milk", "dairy", "eggs", "the essentials", "staples"],
     "also": [["back of the store", "at the back", "in the back", "far end", "back wall", "far corner",
               "rear of the store", "back corner", "back of the supermarket", "back of the grocery store",
               "very back", "farthest"],
              ["why"]],
     "not": ["fridge", "refrigerator", "freezer", "fridge door", "cupboard", "pantry", "carton", "cows",
             "cow", "store milk", "keep milk", "keep eggs", "store eggs"],
     "answers": ["Partly so you walk past everything else: milk, eggs and the other staples most people come in for "
                 "sit at the back, so you pass aisles of other things on the way and pick up extras. There's a "
                 "practical reason too, since the coolers sit by the back storage rooms and loading dock where "
                 "refrigerated deliveries come in. Shop with a list and you'll skip most of the detour buys."],
     "ask": ""},
    {"id": "shopping.store.layout_tricks",
     "any": ["layout", "laid out", "designed", "arranged", "candy at the checkout", "at the checkout",
             "near the entrance", "at the entrance", "at eye level", "flowers at the front", "produce at the front",
             "produce section first", "bakery smell", "smell of bread"],
     "also": [["grocery store", "grocery stores", "supermarket", "supermarkets"], ["why"]],
     "not": ["milk", "eggs", "job", "work", "cashier", "self checkout", "bag", "bags", "coupon", "coupons"],
     "answers": ["Supermarkets are laid out to keep you walking and browsing: produce and flowers sit by the entrance "
                 "to set a fresh, slow-down mood, staples like milk and eggs go at the back so you pass everything "
                 "else, the priciest brands sit at eye level with cheaper ones on the bottom shelf, and candy waits "
                 "at the checkout for impulse buys. Shopping from a list beats most of it."],
     "ask": ""},
    {"id": "shopping.gifts.registry_cash_or_off_list",
     "any": _CASH + ["off registry", "off the registry", "not on the registry", "not on their registry",
                     "not on the list", "off the list", "outside the registry", "instead of the registry"],
     "also": [["registry", "registries", "wedding", "bridal shower", "baby shower", "wedding gift", "wedding gifts"],
              ["instead", "rather than", "okay", "ok", "rude", "acceptable", "tacky", "appropriate", "fine",
               "allowed", "is it bad", "frowned upon", "weird", "impolite"]],
     "not": ["how much", "how big", "amount", "average", "budget", "afford", "cost of", "pay for the wedding",
             "paying for", "venue", "catering", "save money", "cheap wedding", "make money", "my wedding",
             "our wedding", "our registry", "my registry"],
     "answers": [_registry],
     "ask": "",
     "weight": 0.1},
    {"id": "fashion.sizing.vanity",
     "any": ["vanity sizing", "vanity size", "vanity sizes", "vanity sized"],
     "answers": ["Vanity sizing is when brands label clothes a size or more smaller than their real measurements, "
                 "because shoppers like buying a smaller number. US women's sizes aren't standardized, so the same "
                 "waist can be a 4 at one brand and an 8 at another, and sizes have crept larger for decades. Go by "
                 "each brand's size chart in inches or centimeters rather than the number on the tag."],
     "ask": ""},
    {"id": "food.labels.natural_claim",
     "any": ["natural", "all natural", "100% natural"],
     "also": [["label", "labels", "labeled", "labelled", "labeling", "packaging", "package", "packages", "on the box",
               "box says", "food", "foods", "products", "claim", "claims", "ingredient", "ingredients", "snacks",
               "cereal", "juice", "chips", "yogurt", "groceries"],
              ["mean", "means", "meaning", "what is", "what does", "anything", "actually", "really", "worth",
               "better", "healthier", "trust", "regulated", "difference", "good for"]],
     "not": _NOT_NATURAL + _FLAVOR,
     "answers": ["Very little: in the US, 'natural' on a food label has no legal definition, and the FDA only expects "
                 "it to mean nothing artificial or synthetic was added, so it says nothing about pesticides, GMOs, "
                 "sugar or how healthy the food is. On meat and poultry the USDA does require 'natural' to mean "
                 "minimally processed with no artificial ingredients. 'USDA Organic' is the label with real rules "
                 "behind it."],
     "ask": ""},
    {"id": "food.labels.natural_flavors",
     "any": _FLAVOR,
     "also": [["what", "mean", "means", "meaning", "bad", "healthy", "healthier", "safe", "really", "actually",
               "better", "difference", "worse", "avoid"]],
     "not": _NOT_NATURAL,
     "answers": ["'Natural flavors' are flavorings extracted from real plant or animal sources, like fruit, spices, "
                 "meat or yeast, then blended in a lab, often with solvents and preservatives; artificial flavors are "
                 "made synthetically but can be chemically identical. Neither is meaningfully healthier, and the "
                 "label doesn't have to list what's in them, which matters mostly if you're vegan or have allergies."],
     "ask": ""},
    {"id": "shopping.credit.store_cards",
     "any": ["store card", "store cards", "store credit card", "store credit cards", "retail card",
             "retail credit card", "department store card", "department store credit card", "store's credit card",
             "sign up for their credit card", "sign up for the credit card", "open a store card",
             "apply for their credit card", "redcard", "off your first purchase", "off my first purchase",
             "off the first purchase", "first purchase discount", "discount if i open", "discount if i sign up",
             "discount for signing up"],
     "also": [["discount", "off", "percent off", "first purchase", "sign up", "signing up", "apply", "open",
               "opening", "worth", "good idea", "bad idea", "credit score", "should i"]],
     "not": ["gift card", "gift cards", "lost", "stolen", "declined", "fraud", "hacked", "save my card", "save card",
             "pay my bill", "payment due"],
     "answers": ["Only if you'll pay the balance in full every month: store cards often charge 30% APR or more, so "
                 "carrying even a small balance quickly wipes out the 20% you saved. Each one is also a hard credit "
                 "check and a new account, which dips your score a little and lowers your average account age. If "
                 "you shop there often and pay in full, take the discount and set up autopay; otherwise skip it."],
     "ask": "",
     "weight": 0.15},
    {"id": "shopping.payment.credit_or_debit",
     "any": ["credit or debit", "debit or credit", "credit card or debit", "credit card or a debit",
             "debit card or credit", "debit card or a credit", "credit vs debit", "debit vs credit",
             "credit versus debit", "debit versus credit", "credit card instead of debit",
             "debit card instead of credit", "credit card than debit", "credit card over debit", "credit or a debit"],
     "also": [["online", "shopping", "safer", "safe", "safest", "fraud", "secure", "protection", "protect", "scam",
               "scams", "hacked", "website", "websites", "internet", "travel", "abroad", "overseas", "hotel",
               "rental car", "gas station", "gas pump", "trip", "vacation"]],
     "answers": [_credit_or_debit],
     "ask": "",
     "weight": 0.1},
    {"id": "money.debt.pay_off_or_save",
     "any": ["debt", "debts", "credit card", "credit cards", "loan", "loans", "balance"],
     "also": [["save", "saving", "savings", "emergency fund", "invest", "investing", "401k", "401 k", "retirement"],
              ["first", "before", "or", "priority", "prioritize", "which", "instead", "versus", "vs"],
              ["pay off", "paying off", "pay down", "paying down", "payoff", "get out of debt", "debt free",
               "pay it off", "pay them off"]],
     "not": ["bankruptcy", "collections", "collection agency", "loan application", "apply for a loan",
             "get a loan", "approved"],
     "answers": ["Do both, in order: first save a small starter emergency fund, about $1,000 or one month of expenses, "
                 "so a surprise bill doesn't land on the card, and take any employer 401(k) match. Then put every "
                 "spare dollar on high-interest debt like credit cards, highest rate first, since 20%+ interest beats "
                 "any savings return. Once that's gone, grow savings to three to six months of expenses; low-rate "
                 "debt like a mortgage can stay on schedule."],
     "ask": ""},
]
