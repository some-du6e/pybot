"""After you order: tracking that has stopped updating, how much to tip a grocery or food delivery
shopper or driver (package drivers included), and grocery delivery problems: unwanted substitutions,
missing or damaged items, and whether a delivery membership pays off.

A package marked delivered but missing is shopping.order.missing (orders.py); delivery speed and cost
are shopping.online.* (online.py); restaurant tipping is food.eating_out.tipping.
"""

STATUS = ["not updated", "has not updated", "have not updated", "had not updated", "did not update",
          "is not updating", "not updating", "no updates", "no update", "stuck", "in transit", "label created",
          "pre transit", "pre shipment", "same status", "has not moved", "not moving", "has not changed",
          "not changed", "still says", "still shows", "no movement", "no new scan", "no scans", "not been scanned",
          "has not been scanned", "tracking number does not work", "tracking is not working", "no tracking"]

PARCEL = ["tracking", "tracked", "shipped", "shipment", "package", "packages", "parcel", "parcels", "usps", "ups",
          "fedex", "dhl", "courier", "royal mail", "canada post", "order", "orders", "delivery", "label created"]


def _tracking(turn, ctx):
    if turn.has_any(("label created", "pre transit", "pre shipment", "not been scanned", "has not been scanned",
                     "no scans", "tracking number does not work", "tracking is not working", "no tracking")):
        return ("'Label created' means the seller printed a shipping label but the carrier hasn't scanned the box "
                "yet, so tracking stays blank. Give it 2 or 3 business days; if it still hasn't moved, ask the "
                "seller to confirm it was handed over, since until it is, the problem is theirs to fix.")
    return ("Usually that's nothing to worry about: a parcel can ride a truck or plane for days between scans, and "
            "weekends and holidays stretch the gap. Wait about three more business days. If there's still no new "
            "scan after roughly a week, ask the seller to file a lost-package claim with the carrier; as the "
            "carrier's customer, they can resend it or refund you.")


TIP = ["how much to tip", "how much should i tip", "how much do i tip", "how much do you tip", "how much tip",
       "should i tip", "do i tip", "do you tip", "do i need to tip", "do i have to tip", "supposed to tip",
       "expected to tip", "tipping", "gratuity", "tip the shopper", "tip my shopper", "tip the driver",
       "tip my driver", "tip the delivery", "tip for delivery", "delivery tip", "tip amount", "normal tip",
       "standard tip", "good tip", "how big a tip", "leave a tip", "tip percentage", "tip on"]

COURIER = ["instacart", "shipt", "shopper", "shoppers", "doordash", "door dash", "uber eats", "grubhub",
           "postmates", "deliveroo", "just eat", "gopuff", "delivery driver", "delivery drivers", "delivery person",
           "delivery guy", "courier", "couriers", "grocery delivery", "groceries delivered", "amazon fresh",
           "walmart plus", "food delivery", "delivery app", "delivery apps", "amazon driver", "ups driver",
           "fedex driver", "mail carrier", "mailman", "package driver", "delivery"]


def _tip(turn, ctx):
    if turn.has_any(("amazon driver", "ups driver", "fedex driver", "mail carrier", "mailman", "package driver",
                     "packages", "package")) and not turn.has_any(("instacart", "shipt", "groceries", "grocery")):
        return ("You don't need to tip package drivers for everyday deliveries. A cold drink on a hot day or a "
                "small holiday gift is a kind thank-you; USPS carriers may accept gifts worth up to $20 but no cash, "
                "and Amazon lets you send its drivers a free $5 thank-you through Alexa or the app.")
    if turn.has_any(("doordash", "door dash", "uber eats", "grubhub", "postmates", "deliveroo", "just eat",
                     "food delivery", "takeout", "take out", "pizza", "restaurant", "meal", "dinner", "lunch")):
        return ("For food delivery, tip 15 to 20% of the order, and at least $3 to $5 even on a small one; add more "
                "for bad weather, a long drive or a big order. On DoorDash and Uber Eats the driver keeps the whole "
                "tip, and a low one can mean nobody accepts your order quickly.")
    return ("The usual tip is 15 to 20% of the grocery total, and no less than about $5 when the order is small. Go "
            "higher when the shopper hauls heavy things like water cases or cat litter, climbs stairs, or delivers "
            "in rain or snow. Instacart and Shipt shoppers keep every cent of the tip, and you can adjust it in the "
            "app after delivery.")


GROCERY_APP = ["instacart", "shipt", "shopper", "shoppers", "grocery delivery", "groceries delivered",
               "delivered groceries", "grocery order", "grocery orders", "amazon fresh", "walmart delivery",
               "walmart plus", "walmart+", "doordash", "door dash", "uber eats", "gopuff", "grubhub", "delivery app",
               "delivery apps", "delivery order", "delivery service", "delivery services"]


def _membership(turn, ctx):
    if turn.has_any(("doordash", "door dash", "dashpass", "uber eats", "uber one", "grubhub")):
        return ("DashPass and Uber One cost about $10 a month and drop the delivery fee on orders over about $12 to "
                "$15, so they pay off if you order takeout three or more times a month. Service fees and tips still "
                "apply, and both often come free for a while with certain credit cards.")
    return ("It pays off if you order groceries about twice a month or more: Instacart+ costs about $99 a year and "
            "drops the delivery fee on orders over $35, and Walmart+ costs about the same, adding free shipping and "
            "fuel discounts. If you order only now and then, paying per delivery or using free curbside pickup is "
            "cheaper.")


ENTRIES = [
    {"id": "shopping.order.grocery_substitutions",
     "any": ["substitute", "substitutes", "substitution", "substitutions", "substituted", "swapped",
             "replaced my", "replaced the", "replacement item", "replacement items", "do not replace", "wrong brand",
             "different brand"],
     "also": [GROCERY_APP],
     "not": ["recipe", "recipes", "baking", "bake", "cooking", "teacher", "player", "players", "coach"],
     "answers": ["Before you check out, set a preferred backup for each item, or choose 'don't replace', and keep the "
                 "app open while your shopper works, since Instacart, Shipt and most others let you approve or reject "
                 "swaps in the chat. If an unwanted substitute still arrives, report it in the order's help section "
                 "within a day or two and that item is usually refunded."],
     "ask": ""},
    {"id": "shopping.order.grocery_missing",
     "any": ["missing", "left out", "never got", "did not get", "did not come", "was not in", "were not in",
             "not in the bag", "not in my order", "damaged", "crushed", "broken eggs", "arrived broken",
             "came broken", "was broken", "were broken", "spoiled", "rotten", "melted",
             "leaking", "leaked", "expired", "wrong items", "wrong item", "someone else's"],
     "also": [GROCERY_APP],
     "not": ["recipe", "recipes", "tip", "tipping", "substitute", "substitution", "substitutions", "substituted"],
     "answers": ["Report it in the app within a day or two: on Instacart, Shipt, Walmart and Amazon Fresh, open the "
                 "order, pick the missing or damaged items and choose a refund or credit, which usually comes back "
                 "automatically. A quick photo helps for damaged or spoiled items, and you don't need to contact the "
                 "store, since the app handles it."],
     "ask": ""},
    {"id": "shopping.order.delivery_membership",
     "any": ["membership", "memberships", "subscription", "subscriptions", "instacart+", "instacart plus",
             "walmart+", "walmart plus", "dashpass", "uber one", "shipt membership", "monthly fee", "annual fee",
             "yearly fee"],
     # A bare "Is Walmart Plus worth it?" is the whole membership (shopping.buy.membership); this entry
     # needs a delivery word to take it.
     "also": [[w for w in GROCERY_APP if not w.startswith("walmart")]
              + ["delivery", "deliveries", "dashpass", "uber one", "instacart+", "instacart plus"],
              ["worth", "worth it", "pay for itself", "pays for itself", "pay off", "save money", "saves money",
               "cheaper", "should i get", "should i sign up", "should i pay", "good deal", "a deal", "benefits",
               "what do i get"]],
     "not": ["costco", "sam's club", "bj's", "gym", "netflix", "spotify", "streaming", "prime", "amazon prime",
             "meal kit", "meal kits", "hellofresh", "hello fresh", "blue apron", "home chef", "factor",
             "subscription box", "subscription boxes", "wine", "newspaper", "magazine"],
     "answers": [_membership],
     "ask": "How often do you order?"},

    {"id": "shopping.order.tracking_stuck",
     "any": STATUS,
     "also": [PARCEL],
     "not": ["app update", "software update", "phone update", "windows update", "update my phone", "flight",
             "luggage", "suitcase", "visa", "passport", "application status", "job application", "loan",
             "refund status", "tax refund", "stuck in traffic", "car", "elevator", "zipper", "jar", "drain"],
     "answers": [_tracking],
     "ask": ""},
    {"id": "shopping.order.delivery_tip",
     "any": TIP,
     "also": [COURIER],
     "not": ["restaurant", "waiter", "waitress", "server", "bartender", "hairdresser", "haircut", "barber", "salon",
             "taxi", "cab", "uber ride", "lyft", "hotel", "housekeeping", "movers", "moving company", "contractor",
             "nail", "nails", "massage", "tattoo", "valet", "tour guide", "abroad", "overseas", "furniture delivery",
             "appliance delivery", "tips for", "any tips", "some tips", "tips on", "tips to", "a few tips"],
     "answers": [_tip],
     "ask": ""},
]
