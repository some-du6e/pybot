"""Online orders, answered by what is asked: how long delivery takes, what shipping costs, what
express, overnight and same-day shipping mean, cancelling or changing an order, paying (cards,
PayPal, buy now pay later), whether clothes ordered online will fit, promo codes, trusting
reviews, and grocery delivery apps (how they work, what they cost).

List asks ("What shipping options / payment methods are there?") are examples rows in
pybot/knowledge/lists/tech_work.py, tracking a parcel and store policies ("Do you offer...?") are
live asks (pybot/live/shopping.py), and damaged or missing parcels are shopping.order.* in
orders.py.
"""

# The message is about an order placed online or a delivery.
ORDER = ["online", "order", "orders", "ordered", "ordering", "shipping", "shipped", "ship", "delivery",
         "delivered", "deliver", "package", "parcel", "website", "web site", "checkout", "amazon", "ebay", "etsy",
         "walmart", "target", "asos", "shein", "internet", "e commerce", "ecommerce"]

# Deliveries that are not a parcel from a shop.
NOT_PARCEL = ["pizza", "takeout", "take out", "takeaway", "restaurant", "restaurants", "uber eats", "doordash",
              "grubhub", "meal kit", "meal kits", "baby", "pregnan*", "passport", "visa", "license", "licence",
              "flight", "flights", "letter", "mail a letter", "speech", "presentation", "lecture", "class",
              "refund", "tax", "taxes"]

GROCERY_DELIVERY = ["grocery delivery", "groceries delivered", "deliver groceries", "delivering groceries",
                    "grocery delivery service", "grocery delivery services", "grocery app", "grocery apps",
                    "online grocery", "online groceries", "groceries online", "instacart", "shipt", "amazon fresh",
                    "walmart plus", "peapod", "freshdirect", "fresh direct", "ocado", "grocery pickup"]


def _delivery_kind(turn, ctx):
    t = turn.text
    if "same day" in t:
        return ("Same-day delivery means your order arrives the day you place it, often within a few hours, as "
                "long as you order before the cutoff, usually around noon. Amazon, Walmart, Target (through Shipt) "
                "and Best Buy offer it in many cities, often free for members or for about $5 to $10.")
    if "overnight" in t or "next day" in t:
        return ("Overnight or next-day shipping arrives the next business day if you order before the cutoff, "
                "usually early afternoon. It's the priciest option, often $20 to $40 for a small package, so keep "
                "it for things you need urgently.")
    if "standard" in t or "ground" in t:
        return ("Standard (ground) shipping is the cheapest default option: it usually takes 3 to 7 business days "
                "and is often free over a minimum order, such as $35 at Amazon, Target and Walmart.")
    if any(w in t for w in ("express", "expedited", "priority", "two day", "2 day")):
        return ("Express or expedited shipping is the faster paid option: it usually arrives in 1 to 3 business days "
                "instead of standard's 3 to 7, for about $10 to $25 extra depending on the store and the parcel. "
                "Order before the day's cutoff, often around noon, or it ships the next day.")
    return ("The fastest option is usually buying online for in-store pickup, often ready within an hour or two, or "
            "same-day delivery from Amazon, Walmart or Target where it's offered. Otherwise choose overnight or "
            "next-day shipping and order before the cutoff, usually around noon or early afternoon.")


def _cancel(turn, ctx):
    if turn.has_any(("address", "wrong address", "shipping address", "delivery address")):
        return ("Contact the store right away, since most can change the address only before the order ships; on "
                "Amazon you can edit it under Your Orders while it's still processing. If it has already shipped, "
                "the carrier's app (UPS My Choice, FedEx Delivery Manager or USPS) can often reroute it or hold it "
                "for pickup.")
    body = ("if it hasn't shipped yet: open the order in your account (on Amazon, Your Orders, then Cancel items) or "
            "contact customer service quickly, since many stores pack orders within hours. Once it has shipped, "
            "refuse the delivery or send it back as a return for a refund.")
    return ("Usually yes, " if turn.qtype == "yesno" else "You usually can, ") + body


_METHODS = (("paypal", "PayPal"), ("apple pay", "Apple Pay"), ("google pay", "Google Pay"), ("debit", "debit cards"),
            ("credit card", "credit cards"), ("amex", "American Express"), ("american express", "American Express"))


def _payment(turn, ctx):
    t = turn.text
    if any(w in t for w in ("buy now pay later", "pay later", "klarna", "afterpay", "affirm", "installments",
                            "instalments", "pay in 4", "pay in four")):
        return ("Many online stores offer buy now, pay later through Klarna, Afterpay, Affirm or PayPal Pay in 4, "
                "which split the price into four payments over six weeks, interest-free if you pay on time; longer "
                "Affirm plans can charge interest. Late fees and several plans at once add up fast, so use it only "
                "for things you could afford today.")
    if "cash" in t:
        return ("Online stores rarely take cash, but Walmart, Amazon (through PayCode at some stores) and a few "
                "others let you order online and pay cash in person. Prepaid Visa or Mastercard cards, bought with "
                "cash, work almost anywhere online too.")
    named = [name for word, name in _METHODS if word in t]
    if turn.qtype == "yesno" and named:
        return ("Yes, most big online stores take %s, and it shows up as an option at checkout when they do. Nearly "
                "all take Visa, Mastercard, American Express and Discover, and many add PayPal, Apple Pay, Google Pay "
                "and pay-later plans like Klarna. A credit card or PayPal gives you the strongest fraud and refund "
                "protection." % named[0])
    return ("Most online shops take Visa, Mastercard, American Express and Discover credit and debit cards, plus "
            "PayPal, Apple Pay and Google Pay, and many offer pay-later plans like Klarna or Afterpay. Paying by credit "
            "card or PayPal gives you the strongest fraud and refund protection.")


def _fit(turn, ctx):
    if turn.has_any(("does not fit", "do not fit", "did not fit", "doesnt fit", "wrong size", "too small",
                     "too big", "too tight", "too loose")):
        return ("Most stores let you return or exchange unworn clothes with the tags on within about 30 days, and "
                "many, like Zappos, Nordstrom, Old Navy and Amazon on most clothing, make returns free; start the "
                "return from your account or the order email to get a label. Check the policy before you buy, since "
                "some sites charge a fee or give only store credit.")
    return ("Measure your chest, waist, hips and inseam and compare them with that brand's size chart rather than "
            "your usual size, then read reviews for 'runs small' or 'runs large' and check the model's height and "
            "size in the photos. If you're between sizes, size up for fitted pieces, and favor stores with free "
            "returns.")


def _reviews(turn, ctx):
    if turn.has_any(("fake", "spot", "tell if", "tell whether", "paid reviews", "bots")):
        return ("Watch for a burst of short, gushing 5-star reviews posted within a few days, vague praise that never "
                "says how the product was used, reviewers who only ever give five stars, and the same phrases "
                "repeated. Sort by most recent, read the 3-star and 1-star reviews and look for buyers' photos, then "
                "cross-check with independent testers like Wirecutter, RTINGS or Consumer Reports.")
    if turn.has_any(("where", "which sites", "what sites", "best sites", "websites")):
        return ("Independent testers are the most reliable: Wirecutter, Consumer Reports and RTINGS for TVs, laptops "
                "and appliances, and Tom's Guide or The Verge for gadgets. Then skim buyer reviews on Amazon or Best "
                "Buy for long-term problems, and YouTube reviews to see the product in use.")
    lead = "Mostly, if you read them well: " if turn.qtype == "yesno" else "Read them with a filter: "
    return (lead + "sort by most recent, read the 3-star reviews, which tend to be the most balanced, and look for "
            "complaints that repeat and buyers' own photos. Be wary of a burst of short 5-star reviews posted in a few "
            "days, and cross-check big purchases with independent testers like Wirecutter, RTINGS or Consumer "
            "Reports.")


ENTRIES = [
    {"id": "shopping.online.delivery_time",
     "any": ["how long does delivery take", "how long does shipping take", "how long will delivery take",
             "how long will shipping take", "how long does it take to arrive", "how long will it take to arrive",
             "how long until it arrives", "how long does it take to ship", "how long will it take to ship",
             "how long does it take to get here", "how long will it take to get here", "how long does it take to deliver",
             "how long will it take to deliver",
             "when will it arrive", "when will they arrive", "when will it be delivered", "when will it come",
             "when will i get it", "when will i receive", "how soon will it arrive", "how fast is delivery",
             "how fast is shipping", "how fast will it arrive", "how quickly will it arrive", "delivery time", "delivery times", "shipping time", "shipping times",
             "how long is shipping", "how long is delivery", "how long do deliveries take",
             "how long do orders take", "arrive in time", "how long does shipping", "how long will shipping",
             "how long does delivery", "how long will delivery", "how long do deliveries", "how long do orders",
             "how long does an order", "how long do online orders"],
     "also": [ORDER],
     "not": NOT_PARCEL + ["grocery", "groceries", "furniture", "car", "cars", "invitation", "invitations"],
     "answers": ["Standard shipping in the US usually takes 3 to 7 business days, two-day or expedited shipping about "
                 "2 days, and overnight arrives the next business day if you order before the cutoff, often around "
                 "noon. Many cities also get same-day delivery from Amazon, Walmart and Target, and the checkout page "
                 "and confirmation email show your exact estimate."],
     "ask": ""},

    {"id": "shopping.online.shipping_cost",
     "any": ["how much is shipping", "how much does shipping cost", "how much will shipping cost", "how much is delivery",
             "how much does delivery cost", "how much will delivery cost", "shipping cost", "shipping costs",
             "cost of shipping", "cost to ship", "shipping fee", "shipping fees", "shipping charge", "shipping charges",
             "delivery fee", "delivery fees", "delivery charge", "delivery charges", "pay for shipping",
             "pay for delivery", "avoid shipping", "save on shipping", "free shipping", "free delivery",
             "shipping for free", "charge for shipping", "charge for delivery", "is shipping free"],
     "also": [ORDER],
     "not": NOT_PARCEL + GROCERY_DELIVERY + ["grocery", "groceries", "furniture", "mattress", "appliance",
                                             "appliances", "internationally", "international", "overseas", "abroad"],
     "answers": ["Many stores ship free over a minimum order, often $35 to $50 (Amazon, Target and Walmart start at $35 "
                 "for non-members), and memberships like Amazon Prime and Walmart+ make most shipping free. Otherwise "
                 "standard shipping usually runs about $5 to $10 and express or overnight $15 to $30 or more, so free "
                 "in-store pickup, or adding a small item you need to reach the threshold, saves the fee."],
     "ask": ""},

    {"id": "shopping.online.delivery_kind",
     "any": ["what is express shipping", "what does express shipping mean", "what is expedited shipping",
             "what does expedited mean", "what is standard shipping", "what is overnight shipping",
             "what is next day delivery", "what is two day shipping", "what is 2 day shipping",
             "what is same day delivery", "what does same day delivery mean", "what is ground shipping",
             "what is priority shipping", "how does same day delivery work", "how does express shipping work",
             "express shipping worth", "is express shipping", "is overnight shipping", "is same day delivery",
             "standard or express", "standard vs express", "standard versus express", "express or standard",
             "difference between standard and express", "difference between express and standard",
             "fastest shipping", "fastest delivery", "quickest shipping", "quickest delivery", "need it fast", "need it quickly", "need it by", "need it soon", "get it faster", "get it sooner",
             "faster shipping", "faster delivery", "rush shipping", "rush delivery", "express shipping",
             "expedited shipping", "overnight shipping", "same day delivery", "same day shipping", "next day delivery",
             "next day shipping", "two day shipping", "2 day shipping", "standard shipping", "ground shipping",
             "priority shipping", "express delivery", "standard delivery"],
     "also": [ORDER + ["express", "same day", "overnight", "next day"]],
     "not": NOT_PARCEL + ["grocery", "groceries"],
     "answers": [_delivery_kind],
     "ask": ""},

    {"id": "shopping.online.cancel",
     "any": ["cancel my order", "cancel an order", "cancel the order", "cancel this order", "cancel an online order",
             "cancel my online order", "cancel a purchase", "cancel my purchase", "cancel the purchase", "cancel it",
             "cancel them", "cancel an item", "change my order", "change the order", "change my shipping address",
             "change the shipping address", "change the delivery address", "change my delivery address",
             "change the address", "wrong address", "stop the order", "stop my order"],
     "also": [ORDER + ["bought", "purchase", "purchased"]],
     "not": NOT_PARCEL + ["subscription", "subscriptions", "membership", "gym", "appointment", "reservation",
                          "booking", "booked", "hotel", "trip", "ticket", "tickets", "cruise", "insurance", "plan",
                          "phone plan", "contract", "account", "credit card", "streaming", "netflix", "lesson"],
     "answers": [_cancel],
     "ask": ""},

    {"id": "shopping.online.payment",
     "any": ["can i pay with", "can i pay by", "can i pay using", "can i use paypal", "can i use apple pay",
             "can i use a debit card", "can i use my debit card", "pay with paypal", "pay by paypal", "pay with apple pay",
             "pay with google pay", "pay with a debit card", "pay with cash", "pay in cash", "cash on delivery",
             "pay in installments", "pay in instalments", "buy now pay later", "pay later", "klarna", "afterpay",
             "affirm", "pay in 4", "pay in four", "safest way to pay", "best way to pay", "how should i pay",
             "accept paypal", "accept apple pay", "take paypal", "take apple pay"],
     "also": [ORDER + ["shop", "shopping", "store", "stores", "buy", "buying", "purchase", "checkout", "paypal",
                       "klarna", "afterpay"]],
     "not": ["bill", "bills", "rent", "tax", "taxes", "loan", "loans", "mortgage", "tuition", "debt", "pay off",
             "salary", "paycheck", "toll", "tolls", "parking", "bus", "train", "taxi", "uber", "restaurant", "tip",
             "tipping", "rideshare", "fare", "fares", "abroad", "overseas", "travel", "trip", "vacation", "car", "cars",
             "house", "home", "college", "school", "wedding", "medical", "hospital", "doctor"],
     "answers": [_payment],
     "ask": ""},

    {"id": "shopping.online.fit",
     "any": ["what if it does not fit", "what if they do not fit", "if it does not fit", "if they do not fit",
             "it does not fit", "they do not fit", "does not fit", "do not fit", "did not fit", "will it fit",
             "will they fit", "if they will fit", "if it will fit", "if something will fit", "if clothes will fit",
             "whether it will fit", "whether they will fit", "wrong size", "too small",
             "too big", "fit me", "will not fit", "would not fit", "might not fit", "may not fit", "not going to fit",
             "worried about the fit", "worried about fit", "get the fit right"],
     # Which size to order is fashion.fit.measure; this row is the worry that it won't fit, and what then.
     "also": [["online", "order", "ordering", "ordered", "website", "web site", "delivery", "shipping", "shipped",
               "package", "internet", "amazon", "asos", "shein", "zara", "h m", "old navy"]],
     "not": NOT_PARCEL + ["car", "garage", "suitcase", "luggage", "carry on", "overhead", "parking", "couch", "sofa",
                          "furniture", "tv", "fridge", "room", "doorway", "bed", "mattress", "box", "boxes",
                          "printer", "hard drive", "storage", "return shipping", "pay for shipping", "pay to ship",
                          "pay to send", "who pays", "free returns", "shipping cost", "shipping fee", "label fee",
                          "pay for the return", "pay for returns", "charge me"],
     "answers": [_fit],
     "ask": ""},

    {"id": "shopping.online.codes",
     "any": ["discount code", "discount codes", "promo code", "promo codes", "coupon code", "coupon codes",
             "voucher code", "voucher codes", "promotional code", "promotional codes", "any coupons",
             "have any coupons", "find coupons", "get a coupon", "online coupons", "first order discount",
             "first time customer", "first time customers", "first time buyer", "new customer discount",
             "new customer discounts", "welcome discount"],
     "also": [ORDER + ["store", "stores", "shop", "shops", "shopping", "brand", "brands", "site", "sites", "buy",
                       "buying", "code", "codes", "coupon", "coupons", "discount", "discounts"]],
     "not": ["grocery", "groceries", "supermarket", "restaurant", "restaurants", "pizza", "food", "extreme couponing"],
     "answers": ["Search the store's name plus 'promo code' on RetailMeNot or Coupons.com, or add the free Honey or "
                 "Capital One Shopping extension, which tries working codes at checkout for you. Signing up for the "
                 "store's emails or app usually gets 10 to 20% off a first order, and leaving items in your cart "
                 "while signed in sometimes brings a discount email within a day or two."],
     "ask": ""},

    {"id": "shopping.online.reviews",
     "any": ["trust online reviews", "trust reviews", "trust the reviews", "trust customer reviews",
             "trust product reviews", "trust amazon reviews", "fake reviews", "fake review", "reviews reliable",
             "reviews trustworthy", "reviews accurate", "are reviews", "are online reviews", "reading reviews",
             "read reviews", "customer reviews", "product reviews", "online reviews", "amazon reviews",
             "spot fake", "check reviews", "find reviews", "find good reviews", "reliable reviews", "honest reviews",
             "unbiased reviews", "review sites", "review websites", "reviews are fake", "reviews are real",
             "reviews are legit", "reviews are genuine", "reviews are trustworthy", "reviews are reliable",
             "reviews are honest", "reviews are paid", "review is fake", "reviews on amazon", "product page"],
     "not": ["movie", "movies", "film", "films", "restaurant", "restaurants", "hotel", "hotels", "airbnb", "book",
             "books", "doctor", "doctors", "dentist", "contractor", "contractors", "plumber", "school", "college",
             "performance review", "write a review", "writing a review", "leave a review", "peer review",
             "code review", "annual review", "employee", "employees", "boss", "manager", "game", "games", "app store",
             "my business", "my shop", "my store", "bad review", "negative review"],
     "answers": [_reviews],
     "ask": ""},

    {"id": "shopping.online.benefits",
     "any": ["benefits of online shopping", "benefits of shopping online", "advantages of online shopping",
             "advantages of shopping online", "pros of online shopping", "pros of shopping online",
             "pros and cons of online shopping", "pros and cons of shopping online", "why shop online",
             "why should i shop online", "is online shopping better", "is it better to shop online",
             "disadvantages of online shopping", "disadvantages of shopping online", "downsides of online shopping",
             "downsides of shopping online", "cons of online shopping", "is online shopping worth it",
             "good things about online shopping", "why do people shop online"],
     "answers": ["Shopping online saves time and travel, lets you shop at any hour, and makes it easy to compare prices "
                 "and read reviews across far more stores than you could visit, with free delivery or pickup on many "
                 "orders. The trade-offs are waiting for delivery, not trying things on and the hassle of returns, so "
                 "check sizing and the return policy before you buy."],
     "ask": ""},

    {"id": "shopping.online.grocery_how",
     "any": ["how does it work", "how do they work", "how does that work", "how does this work", "how does instacart work",
             "how does shipt work", "how does amazon fresh work", "how does walmart plus work",
             "how does grocery delivery work", "how do grocery delivery services work", "how does the delivery work",
             "how does delivery work", "how do i use", "how to use", "how do i order", "how do i get started",
             "how do i sign up", "what do i need to do"],
     "also": [GROCERY_DELIVERY],
     "not": ["meal kit", "meal kits", "restaurant", "takeout", "pizza", "driver", "drive for", "shopper for",
             "work for", "job", "jobs", "earn", "make money"],
     "answers": ["You choose a store in the app or on the website, fill your cart and pick a delivery window; a shopper "
                 "picks your items, messages you about any substitutions and drops the bags at your door, often within "
                 "an hour or two. You pay the item prices, sometimes marked up a little, plus a delivery fee, a "
                 "service fee and a tip, unless a membership like Instacart+ or Walmart+ covers delivery."],
     "ask": ""},

    {"id": "shopping.online.grocery_cost",
     "any": ["cheapest", "cheaper", "most affordable", "least expensive", "best value", "best deal", "lowest fees",
             "lowest fee", "lowest price", "lowest prices", "lowest cost", "delivery fee",
             "delivery fees", "service fee", "service fees", "how much does it cost", "how much do they charge",
             "how much does instacart cost", "how much is instacart", "how much is walmart plus", "markup",
             "marked up", "fees", "expensive", "save money", "cost"],
     "also": [GROCERY_DELIVERY],
     "not": ["meal kit", "meal kits", "restaurant", "takeout", "pizza", "driver", "drive for", "shopper for",
             "work for", "job", "jobs", "earn", "make money", "worth it"],
     "answers": ["Walmart+ ($12.95 a month or $98 a year) is usually the cheapest for regular orders, with free delivery "
                 "over $35 and Walmart's low prices, and Instacart+ ($9.99 a month or $99 a year) waives delivery fees "
                 "over $35 at many stores. Without a membership, expect a $4 to $10 delivery fee plus service fees "
                 "and a tip, while free curbside pickup is cheapest of all."],
     "ask": ""},

    {"id": "shopping.online.grocery_schedule",
     "any": ["schedule a delivery", "schedule delivery", "schedule my delivery", "schedule the delivery",
             "delivery window", "delivery windows", "delivery slot", "delivery slots", "delivery time slot",
             "pick a time", "choose a time", "choose when", "in advance", "ahead of time", "same day",
             "how soon can", "how fast can", "how quickly can"],
     "also": [GROCERY_DELIVERY],
     "not": ["meal kit", "meal kits", "restaurant", "takeout", "pizza", "driver", "job", "jobs"],
     "answers": ["Yes: Instacart, Walmart, Amazon Fresh and most supermarket apps let you pick a delivery window at "
                 "checkout, often up to a week ahead, or take the soonest slot, sometimes within an hour or two. "
                 "Weekend mornings and the days before holidays fill up first, so book those early."],
     "ask": ""},

    {"id": "shopping.online.ebay_safe",
     "any": ["safe to buy", "safe to shop", "safe to order", "is ebay safe", "is ebay legit", "is ebay reliable",
             "trust ebay", "buy from ebay", "buying from ebay", "buy on ebay", "buying on ebay", "scammed on ebay",
             "ebay scam", "ebay scams"],
     "also": [["ebay"]],
     "not": ["sell", "selling", "seller fees", "my listing", "list an item"],
     "answers": ["Generally, yes: eBay's Money Back Guarantee covers items that don't arrive or aren't as described, as "
                 "long as you pay through eBay and never off the site. Buy from sellers with 98% or higher positive "
                 "feedback and plenty of sales, read the item condition and return policy, and for electronics look "
                 "for eBay Refurbished listings with a warranty."],
     "ask": ""},
]
