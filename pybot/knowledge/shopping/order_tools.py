"""Order tools: price trackers and alerts for an item you're watching, and getting a parcel to a
locker, a pickup point or another address when you won't be home. Whether a sale price is real
stays with shopping.deal.real_sale, the best month to buy with shopping.buy.best_time, and
cancelling an order or fixing its address before it ships with shopping.online.cancel."""

DELIVERY = ["package", "packages", "parcel", "parcels", "deliver", "delivers", "delivered", "delivery",
            "deliveries", "order", "orders", "ordered", "shipment*", "shipped", "shipping", "courier*", "ups", "usps",
            "fedex", "dhl", "royal mail", "evri", "dpd", "amazon", "arrive", "arrives", "arriving"]
DROP = ["drop", "drops", "dropped", "dropping", "lower", "lowers", "goes down", "go down", "comes down",
        "come down", "on sale", "goes on sale", "go on sale", "cheaper", "discount*", "reduced", "falls", "fall"]
NOTIFY = ["notify", "notified", "notifies", "notification*", "alert", "alerts", "alerted", "email me", "emails me",
          "tell me when", "tells me when", "let me know when", "lets me know when", "know when", "track", "tracks",
          "tracking", "keep an eye", "watch", "watching", "monitor*", "ping me", "warn me", "heads up"]
SALE_CHECK = ["real sale", "real deal", "really a deal", "fake sale*", "fake discount*", "inflated", "countdown",
              "good deal", "worth it", "black friday", "best time", "what month", "which month", "time of year",
              "stock", "stocks", "shares", "crypto", "bitcoin", "gas price*", "gas prices", "house price*",
              "home prices", "rent", "flight*", "airfare*", "plane ticket*", "hotel*"]

_TRACKERS = ("Use a price tracker: CamelCamelCamel or Keepa for Amazon, and Google Shopping's price tracking, "
             "Honey or PriceSpy for other shops. Add the item, set the price you'd pay, and you'll get an email or "
             "app alert when it drops, along with a price-history chart that shows whether today's price is "
             "actually low.")

ENTRIES = [
    {"id": "shopping.order_tools.price_alert",
     "any": ["price drop*", "price alert*", "price tracker*", "price tracking", "price track*", "price watch*",
             "track price*", "track the price*", "tracking the price*", "tracking price*", "track prices",
             "down in price", "drops in price", "drop in price", "price history", "price histories",
             "price chang*", "camelcamelcamel", "keepa"],
     "not": SALE_CHECK,
     "answers": [_TRACKERS],
     "ask": "",
     "weight": 0.2},
    {"id": "shopping.order_tools.price_notify",
     "any": ["price", "prices", "on sale", "goes on sale", "go on sale", "cheaper"],
     "also": [DROP, NOTIFY],
     "not": SALE_CHECK,
     "answers": [_TRACKERS],
     "ask": ""},
    {"id": "shopping.order_tools.locker_pickup",
     "any": ["locker", "lockers", "pickup point*", "pick up point*", "pickup location*", "pick up location*",
             "collection point*", "access point*", "pickup counter", "parcel shop*", "pick it up at",
             "pick up at the store", "store pickup", "in store pickup", "click and collect"],
     "also": [DELIVERY],
     "not": ["gym", "school", "locker room*", "pool", "work locker", "dorm", "combination", "lock", "wedding",
             "groceries", "grocery", "curbside"],
     "answers": ["Usually, yes, as long as it hasn't shipped: open the order in your account or the store's app "
                 "and switch the address to an Amazon Locker, a UPS Access Point, a FedEx or post office pickup "
                 "spot, or the store itself. Once it's on its way, the carrier's app or website can usually still "
                 "redirect it to a pickup point for free."],
     "ask": ""},
    {"id": "shopping.order_tools.hold_redirect",
     "any": ["not be home", "not going to be home", "not be there", "not be around", "not home", "be at work",
             "at work all", "away when", "be away", "out of town", "on vacation", "on holiday", "hold it",
             "hold my package*", "hold my parcel*", "held at", "hold at", "hold for pickup", "redirect*", "reroute*",
             "re route*", "deliver it to my work", "deliver to my work", "delivered to my work", "deliver it to work",
             "delivered to work", "to my work", "to my office", "to my job", "to work instead", "to the office",
             "safe place", "leave it with", "different day", "another day"],
     "also": [DELIVERY,
              ["can", "could", "instead", "can i", "could i", "can they", "how do i", "how can i", "what can i do",
               "what should i do",
               "options", "is there a way", "possible", "should i", "what do i do", "best way"]],
     "not": ["locker", "lockers", "pickup point*", "pick up point*", "pickup location*", "pick up location*",
             "collection point*", "access point*", "parcel shop*", "store pickup", "click and collect",
             "food delivery", "takeout", "take out", "pizza", "groceries", "grocery", "baby", "pregnan*", "speech",
             "presentation", "mail forwarding", "moving", "move house", "plant*", "pet", "pets", "dog", "cat",
             "steal*", "stolen", "porch pirate*", "missing", "never arrived", "late", "delayed", "tip", "tipping"],
     "answers": ["Ask the carrier to hold or move it: in the USPS, UPS or FedEx app (or Royal Mail, Evri and DPD in "
                 "the UK) you can have it held at a post office or pickup point, sent to another address like your "
                 "work, or delivered on a different day. If it hasn't shipped yet, change the address on the order "
                 "itself, or leave a safe place or a neighbor in the delivery notes."],
     "ask": ""},
]
