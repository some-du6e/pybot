"""Judging a deal before you buy: whether a timed or "was $X" sale is real, price-finding and cash-back
extensions and apps (safe? worth it?), buy-one-get-one maths, store loyalty points (do they expire?),
and whether an unknown seller is trustworthy.

When sale events fall is deals.py, the best month to buy an item is timing.py, comparing prices on one
item is prices.py, and outlets are shopping.trip.outlet (trips.py).
"""

import re

DEAL = ["deal", "deals", "sale", "sales", "discount", "discounts", "discounted", "price", "prices", "bargain",
        "bargains", "offer", "offers", "markdown", "marked down", "percent off", "off"]

# Asking whether the deal is any good, not where to find one.
JUDGE = ["good deal", "great deal", "good price", "great price", "real", "really", "actually", "genuine",
         "genuinely", "legit", "fake", "scam", "trick", "tricks", "gimmick", "pressure", "rush", "worth", "tell",
         "know if", "know whether", "how do i know", "check", "trust", "price history", "cheaper", "cheapest",
         "lowest", "inflated", "marketing", "should i buy", "should i wait", "too good to be true"]


def _real(turn, ctx):
    if turn.has_any(("original price", "regular price", "list price", "was price", "compare at", "crossed out",
                     "strikethrough", "slashed", "inflated", "fake sale", "fake sales", "fake discount",
                     "fake discounts")):
        return ("Treat the crossed-out 'was' price as marketing: many stores list a high original price the item "
                "rarely sold for. Look up the real price history on Keepa or CamelCamelCamel for Amazon, or the "
                "price-tracking graph in Google Shopping, and compare two or three other stores. If it has sold for "
                "this much or less before, the discount isn't special.")
    return ("Look up the item's price history before the timer runs out: Keepa and CamelCamelCamel chart Amazon "
            "prices over months, and Google Shopping tracks other stores. If it has been this cheap before or "
            "another store matches it, the countdown is just there to rush you. A good deal is a price near its "
            "all-time low on something you already meant to buy.")


def _extension(turn, ctx):
    if turn.has_any(("rakuten", "ibotta", "fetch", "topcashback", "cashback", "cash back", "rebate", "rebates")):
        return ("Yes, the big cash-back apps are legit: Rakuten, TopCashback and Ibotta are paid a commission by the "
                "store when you shop through them and pass part of it to you, usually 1 to 10%. Activate the offer "
                "before you check out, expect payouts by PayPal or check every few months, and don't let the cash "
                "back talk you into buying more.")
    if turn.has_any(("safe", "safety", "secure", "privacy", "private", "data", "permission", "permissions", "legit",
                     "trust", "trustworthy", "scam", "scams", "virus", "malware", "hack", "hacked", "spy", "track me")):
        return ("The well-known ones, like Honey, Capital One Shopping, Rakuten and Keepa, are safe to install, but "
                "they work by reading the pages you shop on, so get them only from the official Chrome or Firefox "
                "store, check the permissions they ask for, and skip unknown ones that want access to every site. "
                "They do find coupons and cheaper sellers, but compare the price yourself before you buy.")
    return ("The most useful free ones are Keepa or CamelCamelCamel for Amazon price history and price-drop alerts, "
            "Honey or Capital One Shopping to test coupon codes and show cheaper sellers at checkout, and Rakuten "
            "for a few percent cash back at thousands of stores. Install them from the official browser store and "
            "they mostly run on their own.")


_PCT = re.compile(r"(?:get one|get 1|get the second|second one|2nd one|second item)(?: for)? (\d{2}) (?:percent )?off")


def _bogo(turn, ctx):
    t = turn.text
    if turn.has_any(("buy two get one", "buy 2 get 1", "3 for 2", "three for two")):
        return ("Buy two, get one free works out to a third off each item, about 33% off, as long as you take all "
                "three. It beats a straight 25% discount, but only if you'd really use three; if you need one, you "
                "pay full price and save nothing.")
    m = _PCT.search(t)
    pct = int(m.group(1)) if m else (50 if turn.has_any(("half off", "half price", "50 off")) else 0)
    if pct and pct < 100:
        each = pct / 2.0
        each_s = ("%d" % each) if each == int(each) else ("%.1f" % each)
        return ("Buy one, get one %d%% off works out to %s%% off each item when you buy both, so it's the same as a "
                "straight %s%% discount, and only if you'd buy two anyway. If you only need one, the plain "
                "discount is better, since the BOGO saves you nothing on a single item." % (pct, each_s, each_s))
    if turn.has_any(("free", "bogof", "2 for 1", "two for one", "1 free")):
        return ("Buy one, get one free is half off each item when you take both, the best of the common multi-buy "
                "deals, but only if you'll use the second one before it goes off. If you need just one, you pay "
                "full price, so it's only a saving on things you'd buy two of anyway.")
    return ("Do the maths per item: buy one, get one free is 50% off each, buy one, get one 50% off is 25% off each, "
            "and buy two, get one free is about 33% off each. They're only real savings if you'd buy that many "
            "anyway; for a single item, a straight discount always wins.")


def _points(turn, ctx):
    if turn.has_any(("expire", "expires", "expired", "expiring", "expiration", "expiry", "go away", "disappear",
                     "lose them", "lose my", "keep saving", "save them", "saving them", "hold on", "hoard",
                     "how long", "last forever", "use them or lose")):
        return ("Many store programs do expire points, often after 6 to 12 months without a purchase, or at the end "
                "of each month, quarter or year (grocery fuel points are usually the shortest). Check the terms in "
                "the store's app or your account. One small purchase usually resets an inactivity clock, but since "
                "programs can cut what points are worth, it's better to redeem them than to hoard.")
    return ("Spend points on things you'd buy anyway, like groceries, fuel or gift cards, load the store app's "
            "digital coupons before each trip, and watch for bonus-point weeks. Check when your points expire in "
            "the app, and redeem them regularly instead of saving them up, since programs can change what they're "
            "worth.")


_SELLER = ["seller", "sellers", "store", "stores", "shop", "shops", "website", "websites", "site", "sites",
           "retailer", "retailers", "vendor", "vendors", "merchant", "merchants", "listing", "listings",
           "marketplace", "third party", "company"]


def _seller(turn, ctx):
    if turn.has_any(("amazon", "walmart", "ebay", "third party", "marketplace")) and \
            turn.has_any(("seller", "sellers", "third party")):
        return ("Check the seller's own rating and recent reviews (click their name under the 'Buy' box), favor "
                "items 'shipped by' or 'fulfilled by' the marketplace, and read the return terms. Paying through "
                "the site keeps its buyer guarantee, so never pay a seller outside it or by gift card or wire.")
    return ("Look the seller up on Trustpilot or Google with the word 'reviews' or 'scam', check that the site lists "
            "a real address, phone number and return policy, and pay by credit card or PayPal so you can dispute "
            "the charge if nothing arrives. A price far below every other store is the biggest warning sign.")


# The price fell after you bought it: a price adjustment.
_DROP = ("price dropped", "price drops", "price went down", "price has dropped", "dropped in price", "went on sale",
         "gone on sale", "marked down", "get the difference", "refund the difference", "the difference back",
         "price adjustment", "price adjustments", "price protection")


def _price_match(turn, ctx):
    if turn.has_any(_DROP + ("after i bought", "after buying", "after i buy", "dropped", "drops", "went down",
                             "goes down", "lower price after", "cheaper after", "already bought")):
        return ("Often, yes: Target and Best Buy refund the difference if their own price drops within about 14 days "
                "of purchase (Best Buy during the return window), so bring your receipt or ask online chat. Where a "
                "store won't adjust, returning the item and buying it again at the new price does the same.")
    return ("Many big stores do: Best Buy and Target match the current price at Amazon and other major retailers on "
            "the identical, in-stock item, and Walmart matches its own website in store. Show the lower price on "
            "your phone at checkout or customer service; marketplace sellers, lightning deals and membership prices "
            "usually don't count.")


ENTRIES = [
    {"id": "shopping.deal.price_match",
     "any": ["price match", "price matching", "price matches", "price matched", "match the price", "match a price",
             "match prices", "match the lower price", "match a lower price", "match amazon", "match walmart",
             "match online prices", "price adjustment", "price adjustments", "price protection"],
     "not": ["credit card", "credit cards", "hotel", "hotels", "flight", "flights", "airline", "booking"],
     "answers": [_price_match],
     "ask": "What are you buying?"},
    {"id": "shopping.deal.price_adjust",
     "any": list(_DROP),
     "also": [["bought", "buy", "purchased", "purchase", "ordered", "receipt", "week later", "days later",
               "day after", "store", "target", "best buy", "walmart", "amazon", "kohl's", "macy's"]],
     "not": ["credit card", "credit cards", "hotel", "hotels", "flight", "flights", "airline", "booking", "stock",
             "stocks", "shares", "gas", "house", "home", "rent", "when do", "when does", "when will", "best time"],
     "answers": [_price_match],
     "ask": ""},
    {"id": "shopping.deal.real_sale",
     "any": ["lightning deal", "lightning deals", "flash sale", "flash sales", "flash deal", "flash deals",
             "countdown", "count down", "timer", "timers", "ticking clock", "limited time", "deal of the day",
             "daily deal", "daily deals", "price history", "fake sale", "fake sales", "fake discount",
             "fake discounts", "original price", "regular price", "list price", "was price", "compare at",
             "crossed out", "strikethrough", "slashed", "inflated", "really a deal", "actually a deal",
             "real deal", "real discount", "actually a good deal", "really a good deal", "actually good deals",
             "genuine deal", "genuinely a deal", "actually cheaper", "real sale", "real sales"],
     "also": [DEAL, JUDGE],
     "not": ["car dealer", "dealership", "flight", "flights", "airfare", "hotel", "hotels", "house", "home",
             "apartment", "rent", "mortgage", "stock", "stocks", "crypto", "cooking", "oven", "kitchen timer",
             "egg timer", "workout", "interval", "new year", "rocket", "outlet", "outlets"],
     "answers": [_real],
     "ask": "What are you thinking of buying?"},
    {"id": "shopping.deal.extensions",
     "any": ["browser extension", "browser extensions", "extension", "extensions", "add on", "add ons", "addon",
             "addons", "plugin", "plugins", "plug in", "plug ins", "honey", "capital one shopping", "rakuten",
             "keepa", "camelcamelcamel", "coupon finder", "coupon finders", "coupon app", "coupon apps",
             "cashback app", "cashback apps", "cash back app", "cash back apps", "cashback site", "cashback sites",
             "cash back site", "cash back sites", "price tracker", "price trackers", "price tracking app",
             "ibotta", "fetch rewards", "topcashback", "retailmenot"],
     "also": [["price", "prices", "cheaper", "cheapest", "coupon", "coupons", "deal", "deals", "discount",
               "discounts", "cashback", "cash back", "shopping", "shop", "save", "saving", "savings", "checkout",
               "promo", "codes", "code", "rebate", "rebates", "rakuten", "ibotta", "keepa", "camelcamelcamel",
               "capital one shopping", "topcashback", "retailmenot", "fetch rewards"]],
     "not": ["hair", "eyelash", "eyelashes", "lash", "lashes", "deadline", "tax", "visa", "loan", "mortgage",
             "lease", "extension cord", "extension cords", "house", "home addition", "mustard", "raw honey",
             "manuka", "bee", "bees", "beekeeping", "recipe", "recipes", "baby", "babies", "toddler", "cough",
             "tea", "sugar", "syrup", "sweetener", "glazed", "pancakes", "honey bun", "honeymoon", "honeycrisp",
             "honeydew", "sweetie", "car", "lens"],
     "answers": [_extension],
     "ask": "Do you mostly shop on Amazon or at other stores?"},
    {"id": "shopping.deal.bogo",
     "any": ["bogo", "bogof", "buy one get one", "buy 1 get 1", "buy one get 1", "buy two get one", "buy 2 get 1",
             "2 for 1", "two for one", "3 for 2", "three for two", "b1g1", "multibuy", "multi buy"],
     "answers": [_bogo],
     "ask": ""},
    {"id": "shopping.deal.loyalty_points",
     "any": ["loyalty points", "reward points", "rewards points", "store points", "fuel points", "gas points",
             "points expire", "points to expire", "points expiring", "points piling", "points card",
             "points cards", "rewards account", "loyalty account", "loyalty program", "loyalty programs",
             "loyalty card", "loyalty cards", "rewards program", "rewards programs", "points program",
             "my points", "the points", "those points", "these points", "points balance"],
     "also": [["grocery", "groceries", "supermarket", "store", "stores", "shop", "shopping", "retailer", "target",
               "walmart", "kroger", "safeway", "cvs", "walgreens", "sephora", "ulta", "starbucks", "costco",
               "loyalty", "rewards", "redeem", "redeeming", "expire", "expires", "expiring", "expiration"]],
     "not": ["credit card", "credit cards", "airline", "airlines", "miles", "frequent flyer", "hotel", "hotels",
             "game", "games", "score", "scored", "scoring", "basketball", "football", "debate", "points of view",
             "bullet points", "talking points", "point of sale", "license", "driving"],
     "answers": [_points],
     "ask": ""},
    {"id": "shopping.deal.seller_trust",
     "any": ["trustworthy", "trust", "trusted", "legit", "legitimate", "reputable", "scam", "scams", "scammy",
             "sketchy", "shady", "reliable", "real store", "real company", "a real business", "safe to buy",
             "safe to order", "safe to shop", "fake store", "fake website", "fake site"],
     "also": [_SELLER],
     "not": ["contractor", "plumber", "mechanic", "electrician", "babysitter", "nanny", "dog walker", "landlord",
             "apartment", "rental", "dating", "doctor", "therapist", "news", "source", "sources", "wikipedia",
             "dealer", "dealership", "used car", "breeder", "puppy", "kitten", "charity", "job", "recruiter",
             "employer", "investment", "crypto", "loan", "lender", "email", "text message", "phone call",
             "eggs", "meat", "fish", "app store", "password", "ticket", "tickets", "concert", "concerts", "festival",
             "resale", "ethical", "ethically", "workers", "sweatshop", "sustainable", "sustainability",
             "fair trade"],
     "answers": [_seller],
     "ask": "What are you thinking of buying?"},
]
