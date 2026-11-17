"""A clothes-shopping trip, answered by what is asked: going alone or with a friend, setting a
budget for it, and what to wear to go shopping.

Getting ready for the trip and general tips are shopping.trip.clothes_prep and clothes_tips
(trips.py); what to buy, fit, style and second-hand shopping are fashion entries.
"""

from ._shared import CLOTHES, MALL

_TRIP = CLOTHES + MALL + ["shopping", "shop", "clothes shopping", "go shopping", "going shopping", "fitting room",
                          "try on", "trying on"]

_NOT = ["gift", "gifts", "present", "presents", "online", "groceries", "grocery", "wedding dress", "prom"]


ENTRIES = [
    {"id": "shopping.clothes.with_friend",
     "any": ["alone or with a friend", "alone or with friends", "with a friend or alone", "with friends or alone",
             "go alone", "go by myself", "shop alone", "shopping alone", "shop by myself", "shopping by myself",
             "bring a friend", "take a friend", "bring someone", "take someone", "shopping buddy",
             "shop with a friend", "shopping with a friend", "shopping with friends", "shop with friends",
             "go with a friend", "go with friends", "go with someone"],
     "also": [_TRIP],
     "not": _NOT + ["kids", "children", "toddler", "date", "boyfriend", "girlfriend", "husband", "wife"],
     "answers": ["Bring a friend whose taste you trust if you want honest opinions in the fitting room and a fun day "
                 "out; go alone when you have a focused list, since friends can rush you or talk you into things. A "
                 "good middle ground is shopping solo and texting fitting-room photos to a friend."],
     "ask": ""},

    {"id": "shopping.clothes.budget",
     "any": ["set a budget", "make a budget", "plan a budget", "how much should i spend", "how much to spend",
             "how much do people spend", "clothing budget", "clothes budget", "budget for clothes",
             "budget for new clothes", "budget for clothing", "stay on budget", "stay within budget",
             "stay within my budget", "stick to a budget", "stick to my budget", "not overspend", "avoid overspending",
             "keep from overspending", "how much is reasonable"],
     "also": [CLOTHES + ["clothes shopping", "shopping trip", "shopping spree", "wardrobe"]],
     "not": _NOT + ["groceries", "food", "rent", "wedding", "vacation", "trip to", "christmas", "birthday"],
     "answers": ["A common guide is about 5% of your take-home pay for clothes, so around $150 a month on $3,000. "
                 "Before the trip, list what you actually need, give each item a price limit, and bring a set amount "
                 "on one card or in cash; leaving room for one fun piece makes the budget easier to keep."],
     "ask": ""},

    {"id": "shopping.clothes.what_to_wear",
     "any": ["what should i wear to go shopping", "what to wear to go shopping", "what should i wear shopping",
             "what to wear shopping", "what should i wear to the mall", "what to wear to the mall",
             "wear to go shopping", "wear to the mall", "wear for shopping", "wear when shopping",
             "wear when i go shopping", "wear while shopping", "outfit for shopping", "outfit for a shopping trip",
             "outfit for the mall", "dress for shopping", "wear on a shopping trip", "wear for a shopping trip"],
     "not": ["kids", "children", "toddler", "baby"],
     "answers": ["Wear clothes that come off and on easily: slip-on shoes or sneakers you can walk in all day, leggings "
                 "or easy jeans, and a thin fitted top you can try layers over. Bring or wear the shoes and underwear "
                 "you'd pair with what you're buying, like heels for a dress, and carry a cross-body bag to keep your "
                 "hands free."],
     "ask": ""},
]
