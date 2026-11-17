"""After you order: tracking that has stopped updating, and how much to tip a grocery or food delivery
shopper or driver (package drivers included).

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
    return ("That's usually normal: packages often go several days without a new scan while they travel between "
            "hubs, especially over weekends and holidays. Give it 2 or 3 more business days. If it still hasn't "
            "moved after about a week, contact the seller, who can open a trace with the carrier and send a "
            "replacement or refund.")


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
    return ("For grocery delivery, 15 to 20% of the order is the usual tip, with at least $5 on small orders. Tip "
            "more for heavy items like cases of water or cat litter, big orders, stairs or bad weather. On "
            "Instacart and Shipt the shopper keeps the whole tip, and you can still change it in the app after "
            "delivery if the service was great or poor.")


ENTRIES = [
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
