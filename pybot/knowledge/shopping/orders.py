"""After you buy: a delivery that arrived damaged or never came, returning without a receipt,
whether an extended warranty is worth it, and whether a store membership (Amazon Prime, Costco,
Sam's Club, Walmart+) pays off.

Order tracking ("where is my order?") is the live need shop.order (pybot/live/shopping.py), and
general return windows are the fallback topic shop.returns, so these entries need a specific problem.
"""

_ORDER = ["arrived", "came", "in the mail", "delivered", "delivery", "received", "package", "packages", "parcel",
          "parcels", "shipment", "order", "ordered", "online order", "refund", "return it", "send it back",
          "replacement", "amazon"]


def _missing(turn, ctx):
    if turn.has_any(("delivered", "says delivered", "marked as delivered", "stolen", "porch")):
        return ("Check around your door, mailroom and with neighbors, and look for a delivery photo or note in the "
                "tracking, since packages marked delivered sometimes turn up a day later. If it's still missing after "
                "a day or two, contact the seller rather than the carrier: Amazon and most stores will resend it or "
                "refund you, and your card issuer can step in if they won't.")
    return ("Check the tracking link in your confirmation email first: a package stuck in transit for a few days is "
            "usually just delayed. If it's past the delivery estimate, contact the seller, who can trace it with the "
            "carrier and resend or refund it; if they won't help, your card issuer or PayPal can.")


def _membership(turn, ctx):
    if turn.has_any(("costco", "sam's club", "sams club", "sam club", "bj's", "bjs", "warehouse club",
                     "warehouse clubs")):
        return ("It usually pays for itself if you spend around $100 or more a month there: bulk staples, gas, tires, "
                "glasses and the store brand (Kirkland at Costco, Member's Mark at Sam's Club) save a lot, and the fee "
                "is refundable if you cancel. It's less worth it if you live alone, have little storage or don't live "
                "near a warehouse.")
    if turn.has_any(("walmart+", "walmart plus")):
        return ("Walmart+ is worth it if you get groceries delivered a few times a month: free delivery on orders over "
                "$35 plus fuel discounts usually beat the fee after two or three orders. Try the free trial and count "
                "how often you'd use it.")
    return ("Amazon Prime is worth it if you order from Amazon at least once or twice a month or watch Prime Video: "
            "free fast shipping, Prime Video, Prime Day deals and photo storage add up quickly. If you order rarely, "
            "free shipping on larger orders may be enough; the free trial shows how much you'd use it.")


ENTRIES = [
    {"id": "shopping.order.damaged",
     "any": ["damaged", "broken", "arrived broken", "came broken", "defective", "dented", "cracked", "smashed",
             "wrong item", "wrong product", "wrong size", "missing parts", "missing pieces", "parts missing",
             "pieces missing", "not as described", "does not work", "did not work", "doesn't work"],
     "also": [_ORDER],
     "not": ["years ago", "year ago", "last year", "repair", "repaired", "car", "bone",
             "heart", "relationship", "friendship", "wifi", "internet", "website", "link", "app", "code", "promo",
             "coupon", "food", "pizza", "takeout", "meal", "restaurant", "luggage", "suitcase", "airline", "flight"],
     "answers": ["Take photos of the item and the box right away, then contact the seller through your order page or "
                 "customer service and ask for a replacement or refund: most stores fix it quickly, often without "
                 "needing the item back. If they won't, a dispute with your credit card or PayPal usually gets your "
                 "money back."],
     "ask": ""},

    {"id": "shopping.order.missing",
     "any": ["says delivered", "said delivered", "marked as delivered", "marked delivered", "shows delivered",
             "shows as delivered", "says it was delivered", "said it was delivered", "never arrived", "never came",
             "never showed up", "has not arrived", "have not arrived", "did not arrive", "not arrived yet",
             "has not come", "has not shown up", "never got", "never received", "did not receive", "lost package",
             "lost my package", "lost in the mail", "package was stolen", "package stolen", "stolen package",
             "porch pirate", "porch pirates", "missing package", "package is missing", "package missing",
             "was delivered but", "delivered but", "not on my porch", "not on the porch", "not at my door",
             "not at the door", "not in my mailbox",
             "still waiting for", "late package", "package is late", "order is late"],
     "also": [["package", "packages", "parcel", "parcels", "order", "orders", "ordered", "delivery", "shipment",
               "shipping", "mail", "amazon", "ups", "fedex", "usps", "dhl", "courier", "online"]],
     "not": ["food", "pizza", "doordash", "uber eats", "takeout", "grubhub", "meal", "restaurant", "luggage",
             "suitcase", "bag at the airport", "airline", "flight", "paycheck", "check", "tax refund", "letter",
             "email", "text", "reply", "response", "callback"],
     "answers": [_missing],
     "ask": ""},

    {"id": "shopping.order.no_receipt",
     "any": ["without a receipt", "without the receipt", "without receipt", "without my receipt", "no receipt",
             "lost the receipt", "lost my receipt", "lost receipt", "do not have the receipt",
             "do not have a receipt", "do not have my receipt", "threw away the receipt", "threw out the receipt",
             "without proof of purchase", "no proof of purchase"],
     "also": [["return", "returns", "returning", "exchange", "exchanging", "refund", "take it back", "take back",
               "bring it back", "store credit"]],
     "not": ["tax", "taxes", "expense", "expenses", "reimburse", "reimbursement", "warranty claim"],
     "answers": ["Often, yes: many stores can find the purchase from the card you paid with, and others give store "
                 "credit at the lowest recent price if you show ID. A gift receipt, the order email or a bank "
                 "statement can also work as proof. Policies vary a lot, so check the store's returns page or call "
                 "before you go."],
     "ask": "What are you trying to return?"},

    {"id": "shopping.buy.extended_warranty",
     "any": ["extended warranty", "extended warranties", "protection plan", "protection plans", "service plan",
             "service plans", "applecare", "apple care", "squaretrade", "geek squad protection",
             "accident protection", "product protection"],
     "also": [["worth", "worth it", "should i", "do i need", "need", "get", "buy", "buying", "good idea", "waste",
               "recommend", "pay for", "add", "offered", "offer", "pushing", "upsell"]],
     "not": ["what is an extended warranty", "what is a protection plan", "what does", "how long", "car",
             "vehicle", "home warranty", "house"],
     # The plan is the ask even when a device is named: the device modules answer the device itself.
     "weight": 0.2,
     "answers": ["Usually not: most products that fail do so in the first year, when the maker's warranty already "
                 "covers them, and stores sell these plans because they rarely pay out. Check your credit card too, "
                 "since many add an extra year of warranty for free. A plan can make sense for a phone or laptop "
                 "you might drop, if it covers accidental damage, like AppleCare+."],
     "ask": "What are you buying?"},

    {"id": "shopping.buy.membership",
     "any": ["worth it", "worth the money", "worth the cost", "worth the fee", "worth paying", "worth getting",
             "worth buying", "should i get", "should i buy", "should i sign up", "should i join", "should i subscribe",
             "should i cancel", "should i keep", "is it worth", "good deal", "good value", "pay off", "pays off",
             "pay for itself", "pays for itself", "do i need", "save money", "saves money", "save me money",
             "is it better to shop", "is it cheaper to shop", "better to shop at", "cheaper to shop at",
             "cheaper at", "better than a regular", "cheaper than a regular", "cheaper than the supermarket",
             "cheaper than the grocery store"],
     "also": [["amazon prime", "prime membership", "prime subscription", "costco", "sam's club", "sams club",
               "sam club", "bj's", "bjs", "warehouse club", "warehouse clubs", "walmart+", "walmart plus"]],
     "not": ["prime video only", "stock", "stocks", "shares", "job", "work at", "working at", "rotisserie",
             "hot dog", "food court", "gas station"],
     "answers": [_membership],
     "ask": "How often do you shop there?"},
]
