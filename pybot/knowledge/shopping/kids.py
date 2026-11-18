"""Shopping with kids, answered by what is asked: keeping them busy, the begging for toys and candy,
meltdowns in the store, and keeping them safe in a crowd.

General "tips for shopping with kids" is the fallback topic shop.with_kids, a lost or wandering
child is shopping.trip.lost_child (trips.py), and gifts for children are shopping.gift.kids.
"""

from ._shared import MALL

KIDS = ["kids", "kid", "children", "child", "toddler", "toddlers", "son", "daughter", "little one", "little ones",
        "preschooler", "preschoolers", "my boys", "my girls", "grandkids", "grandchildren", "4 year old",
        "3 year old", "2 year old", "5 year old", "6 year old"]

# Where the trip goes: a store, the supermarket, the mall, errands. Not "buy": "my son keeps asking me to buy him a
# phone" is not a shopping trip.
TRIP = MALL + ["shop", "shopping", "store", "stores", "the store", "boutique", "department store", "supermarket",
               "grocery", "groceries", "grocery store", "target", "walmart", "costco", "errands", "checkout", "aisle",
               "aisles", "trip to the store"]

# A gift for the child, or the child's own shopping habits as a teenager, is another topic.
_NOT = ["gift", "gifts", "present", "presents", "birthday", "christmas list", "online", "allowance", "teen",
        "teenager", "teenagers", "sell", "selling", "lemonade stand"]


ENTRIES = [
    {"id": "shopping.kids.entertain",
     "any": ["keep them entertained", "keep them busy", "keep them occupied", "keep them happy", "keep them interested",
             "keep my kids entertained", "keep my kids busy", "keep the kids busy", "keep the kids entertained",
             "keep my son busy", "keep my daughter busy", "keep my toddler busy", "entertain them", "entertain my",
             "entertained", "occupied", "get bored", "gets bored", "bored", "make it fun", "fun for them",
             "fun for the kids", "fun for kids", "games to play", "involve them", "get them involved", "help me shop",
             "let them help"],
     "also": [KIDS, TRIP],
     "not": _NOT + ["lost", "safe", "safety", "meltdown", "tantrum"],
     "answers": ["Give them a job: finding items on the list, weighing the fruit, crossing things off or handing over "
                 "the coupons. Play quick games like I spy or a color and letter hunt in the aisles, bring a snack and "
                 "a small toy or book for the checkout line, keep the trip short, and save a fun stop, like the play "
                 "area or a bakery cookie, for the end."],
     "ask": "How old are the kids?"},

    {"id": "shopping.kids.begging",
     "any": ["asking for everything", "asks for everything", "ask for everything", "asking for things",
             "asking for toys", "asking for candy", "keeps asking", "keep asking", "begging", "beg for", "begs for",
             "whining", "whines", "wants everything", "want everything", "wants toys", "wants candy", "want toys",
             "want candy", "say no", "saying no", "toys at the checkout", "candy at the checkout", "buy me",
             "stop asking", "every toy", "everything they see", "everything he sees", "everything she sees",
             "beg", "begs"],
     "also": [KIDS, TRIP],
     # A tantrum or meltdown when told no is shopping.kids.meltdown's ask, not the begging itself.
     "not": _NOT + ["lost", "safe", "safety", "tantrum", "tantrums", "meltdown", "meltdowns", "melts down",
                    "throws a fit", "throw a fit", "threw a fit"],
     "answers": ["Set the rule before you go: 'Today we're buying food for the week, not toys,' and agree on one small "
                 "treat or a set amount they can spend. When they ask, say 'Let's add it to your wish list' instead of "
                 "a flat no, praise them when they stick to the plan, and stay calm and consistent if they push, "
                 "since giving in once teaches that begging works."],
     "ask": ""},

    {"id": "shopping.kids.meltdown",
     "any": ["meltdown", "meltdowns", "melt down", "melts down", "tantrum", "tantrums", "throw a fit", "throws a fit",
             "threw a fit", "freak out", "freaks out", "screams", "screaming", "cries", "crying", "loses it",
             "lose it", "acting up", "acts up", "misbehave", "misbehaves", "behave", "behaves", "behavior"],
     "also": [KIDS, TRIP],
     "not": _NOT + ["lost", "baby crying at night", "sleep"],
     "answers": ["Head meltdowns off by shopping after a meal and a nap, keeping the trip short and giving a two-minute "
                 "warning before you leave a fun spot. If one starts, stay calm, move somewhere quieter, name the "
                 "feeling ('You're upset we can't buy the toy') and don't give in; if it doesn't pass in a few "
                 "minutes, it's fine to leave the cart with staff and step outside."],
     "ask": "How old are the kids?"},

    {"id": "shopping.kids.safety",
     "any": ["keep them safe", "keep my kids safe", "keep the kids safe", "keep my child safe", "keep my son safe",
             "keep my daughter safe", "keep my toddler safe", "keeping them safe", "keeping my kids safe",
             "keeping the kids safe", "keeping kids safe", "keeping my child safe", "keep kids safe", "safety tips",
             "stay safe", "be safe",
             "safe at the mall", "safe in the store", "safe while shopping", "safe when shopping", "safe in crowds",
             "safe in a crowd", "stay close", "stay together", "stay with me", "stay near me", "crowds", "crowded"],
     "also": [KIDS, TRIP],
     "not": _NOT + ["car seat", "food", "allergy", "allergies", "sunscreen", "pool", "beach", "covid", "flu",
                    "parking lot"],
     "answers": ["Snap a photo of your kids before you go so you know what they're wearing, dress them in something "
                 "bright and put your phone number on a wristband or their arm. Keep little ones in the cart or "
                 "stroller, agree on a meeting spot with older kids, and teach them to stay put and ask a store worker "
                 "or a mom with kids for help if you get separated."],
     "ask": ""},
]

# When to go: "What's the best time of day to take a toddler grocery shopping?"
ENTRIES.append(
    {"id": "shopping.kids.best_time",
     "any": ["best time", "good time", "better time", "what time", "time of day", "best day", "best days",
             "when should i go", "when should we go", "when is the best", "when to go", "morning or",
             "afternoon or", "least crowded"],
     "also": [KIDS + ["baby", "babies", "infant", "newborn"], TRIP],
     "not": _NOT + ["nap time", "bedtime"],
     "answers": ["Go in the morning, after breakfast or a nap, when they're fed and rested, ideally on a weekday "
                 "when the store is quiet. Skip the late-afternoon slump and the hour before meals or naps, keep the "
                 "trip under an hour, and bring a snack and something for them to hold or do."],
     "ask": ""})
