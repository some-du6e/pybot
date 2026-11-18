"""Paying for groceries with benefits online: SNAP (EBT) at delivery and pickup services. Which delivery
service to pick is shopping.online.grocery_delivery; fees and memberships are order_help.py."""

ENTRIES = [
    {"id": "shopping.grocery.snap_online",
     "any": ["snap", "ebt", "ebt card", "food stamps", "snap benefits", "food benefits", "wic"],
     "also": [["online", "delivery", "deliver", "delivered", "instacart", "amazon", "amazon fresh", "walmart",
               "walmart com", "aldi", "kroger", "target", "app", "apps", "pickup", "curbside", "order", "ordering",
               "shipt", "doordash"]],
     "not": ["snap a", "snap photos", "snap pictures", "snapchat", "snap peas", "snap pea", "snapped",
             "apply for", "qualify", "eligible", "how much do i get", "renew"],
     "answers": ["Yes, in nearly every state: the USDA's SNAP online program lets you pay with your EBT card at "
                 "Amazon, Walmart, Kroger, Aldi and many stores on Instacart, for delivery or pickup. SNAP covers "
                 "the food itself but not delivery or service fees or tips, so keep another card on file for those; "
                 "WIC online ordering is still limited to a few states."],
     "ask": ""},
]
