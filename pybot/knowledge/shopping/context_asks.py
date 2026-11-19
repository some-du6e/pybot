"""Shopping asks that follow a personal sentence (task #928): "My husband buys whatever he sees. How
do we stop impulse buying at the mall?". Groceries have their own impulse row
(knowledge/food/groceries.py), which still wins there because its grocery group is more specific."""

ENTRIES = [
    {"id": "shopping.habits.impulse_general",
     "any": ["impulse buy", "impulse buys", "impulse buying", "impulse purchase", "impulse purchases",
             "impulse shopping", "impulse spending", "impulsive buying", "impulsive shopping", "impulsive spending",
             "impulsive purchases", "buy on impulse", "buying on impulse", "retail therapy", "stress shopping",
             "emotional shopping", "emotional spending", "shopping addiction", "addicted to shopping",
             "stop buying things", "stop buying stuff", "stop shopping so much", "buy things i do not need",
             "buy stuff i do not need", "buying things i do not need", "buying stuff i do not need",
             "buys things he does not need", "buys things she does not need", "buys whatever he sees",
             "buys whatever she sees", "buy whatever i see"],
     "not": ["is retail therapy", "is stress shopping", "is emotional shopping",
             "is emotional spending", "is shopping addiction", "is a shopping addiction",  # verdicts: retail_therapy
             "grocery", "groceries", "supermarket", "food shopping", "kids", "child", "children", "toddler",
             "teen", "teenager", "marketing", "psychology of", "stores trick", "why do stores"],
     "answers": ["Use a 24-hour rule: leave anything unplanned in the cart or on a wish list and buy it tomorrow only "
                 "if you still want it, or wait 30 days for big purchases. Shop with a list and a set amount of "
                 "cash, unsubscribe from store emails, delete saved cards from shopping apps, and notice when you "
                 "browse out of boredom or stress, since that's when most impulse buys happen."],
     "ask": "",
     "weight": 0.1},
]
