"""Saving money on groceries: the general plan, store brands, unit prices, what to buy in bulk, cheap
staples and cheap healthy foods, loyalty cards, the best time to shop, ordering online, discount
grocers, impulse buys and a typical grocery budget.

Coupons, cashback apps and shopping in season are in pybot/knowledge/cooking/planning.py, budget
meals and meal planning methods in the other cooking files, and "is buying in bulk cheaper?" in the
food.bulk verdict cells, so the general entry here leaves those asks to them.
"""

from ._shared import NOT_FOOD_FOR

GROCERY = ["grocery", "groceries", "grocery store", "grocery stores", "grocery shopping", "supermarket",
           "supermarkets", "food shopping", "food shop", "weekly shop", "food bill", "food budget", "grocery bill",
           "grocery budget", "food costs", "food spending", "shopping for food", "on food", "food"]

# Asks that a narrower entry or another file answers better than the general savings plan.
_NARROW = ["coupon", "coupons", "couponing", "cashback", "cash back", "rebate", "in season", "seasonal",
           "store brand", "store brands", "generic", "name brand", "name brands", "unit price", "unit prices",
           "in bulk", "bulk", "costco", "loyalty", "rewards card", "meal plan", "meal planning", "impulse",
           "aldi", "lidl", "online", "delivery", "best day", "best time", "how much should i spend"]

# "What cheap groceries should I buy?" is a staples ask, not a savings plan.
_STAPLES_ASK = ["cheap groceries", "cheap food", "cheap foods", "cheapest", "cheap staples", "cheap things",
                "cheap ingredients", "what to buy", "what should i buy", "staples", "budget staples",
                "budget groceries", "budget food", "budget foods", "affordable food", "affordable foods"]

NOT_SHOPPING = ["restaurant", "restaurants", "eating out", "dining out", "takeout", "take out", "travel", "trip",
                "vacation", "wedding", "party", "near me", "in my area"]


def _bulk(turn, ctx):
    if turn.has_any(("benefit", "benefits", "advantage", "advantages", "pros", "why", "worth it")):
        return ("Buying in bulk usually cuts the unit price by 20 to 30% on staples you use a lot, like rice, oats, "
                "beans, pasta, frozen vegetables and toilet paper, and it means fewer trips and less packaging. It "
                "only pays off if you'll use it up before it spoils and have room to store it.")
    return ("Buy in bulk what keeps and what you use a lot: rice, oats, dried beans and lentils, pasta, flour, canned "
            "tomatoes, frozen vegetables and fruit, coffee, nuts (stored in the freezer), and household basics like "
            "toilet paper, detergent and trash bags. Skip big packs of fresh produce, dairy, spices and oils you "
            "won't finish before they spoil or go stale.")


ENTRIES = [
    {"id": "food.grocery.save",
     "any": ["save money", "saving money", "save on", "saving on", "save more", "spend less", "spending less",
             "cut costs", "cut down on", "cut back on", "cut my", "lower my", "reduce my", "on a budget",
             "tight budget", "budget", "budgeting", "cheaper", "frugal", "less money", "money saving", "cost less",
             "afford", "stretch my"],
     "also": [GROCERY],
     "not": NOT_FOOD_FOR + _NARROW + _STAPLES_ASK + NOT_SHOPPING + ["meal", "meals", "recipe", "recipes", "dinner", "dinners",
                                                    "lunch", "lunches", "breakfast", "healthy", "healthier"],
     "answers": ["The biggest savings come from planning: check what you already have, plan the week's meals around "
                 "the store's sales and shop from a list, so nothing goes to waste. Then buy store brands (often 20 "
                 "to 30% cheaper), compare unit prices on the shelf tags, choose seasonal and frozen produce, cook "
                 "big batches for leftovers, and never shop hungry."]},

    {"id": "food.grocery.store_brands",
     "any": ["store brand", "store brands", "own brand", "own brands", "own label", "generic brand", "generic brands",
             "generic food", "generic foods", "generic products", "generic groceries", "generics", "buy generic",
             "buying generic", "go generic", "name brand", "name brands", "brand name", "brand names", "off brand",
             "private label", "store label", "supermarket brand", "supermarket brands", "house brand",
             "house brands", "kirkland", "great value", "big brands"],
     "not": NOT_FOOD_FOR + ["medicine", "medicines", "medication", "medications", "drug", "drugs", "pill", "pills",
                            "ibuprofen", "tylenol", "advil", "acetaminophen", "paracetamol", "prescription",
                            "pharmacy", "vitamins", "supplements", "clothes", "clothing", "shoes", "sneakers", "jeans",
                            "makeup", "skincare", "electronics", "laptop", "laptops", "phone", "phones", "tv",
                            "headphones", "car", "cars", "tires", "tools", "furniture", "mattress", "printer", "ink",
                            "batteries", "designer", "handbag", "handbags", "perfume", "diapers", "wipes",
                            "formula", "painkiller*", "pain reliever*", "aspirin", "antihistamine*",
                            "allergy pills", "cold medicine", "contact lenses", "glasses"],
     "answers": ["Store brands are usually just as good: they're often made in the same factories as the big names, "
                 "have to meet the same safety standards, and cost about 20 to 30% less. They're an easy swap for "
                 "staples like flour, sugar, rice, pasta, canned goods, frozen vegetables, milk, spices and cereal; "
                 "if you don't like one, just switch back for that item."]},

    {"id": "food.grocery.unit_price",
     "any": ["unit price", "unit prices", "unit pricing", "price per ounce", "price per pound", "price per unit",
             "cost per unit", "price per kilo", "price per kg", "price per gram", "price per 100"],
     "answers": ["The unit price is the cost per ounce, pound, 100 g or item, usually in small print on the shelf tag. "
                 "Compare that instead of the sticker price: bigger packs are often, but not always, cheaper per "
                 "unit, and it's the only fair way to compare sizes, sale items and store brands. Just check that "
                 "both tags use the same unit."]},

    {"id": "food.grocery.bulk_items",
     "any": ["should i buy in bulk", "to buy in bulk", "worth buying in bulk", "good to buy in bulk",
             "best bought in bulk", "buy in bulk", "buying in bulk", "bulk buying", "buy at costco",
             "buy from costco", "get at costco", "buy at sams club", "buy at sam s club"],
     "also": [["what", "which", "items", "things", "foods", "products", "list", "staples"]],
     "not": NOT_FOOD_FOR + ["cheaper", "save money", "is it", "membership", "near me", "business", "t shirts",
                            "printing", "wholesale"],
     "answers": [_bulk]},

    {"id": "food.grocery.cheap_healthy",
     "any": ["cheap", "cheapest", "inexpensive", "affordable", "budget", "on a budget", "low cost", "tight budget",
             "broke", "expensive", "not much money", "little money", "save money", "saving money",
             "without spending", "a lot of money", "less money", "frugal", "costs too much", "cost too much"],
     "also": [["healthy", "healthier", "healthiest", "nutritious", "eat well", "eat better", "eat healthy",
               "eating healthy", "healthy eating", "good for you", "eat clean", "eating clean", "balanced diet"],
              ["food", "foods", "groceries", "grocery", "eat", "eating", "buy", "ingredients", "staples", "diet",
               "shopping", "shop", "supermarket"]],
     "not": NOT_FOOD_FOR + NOT_SHOPPING + ["meal ideas", "meals", "recipe", "recipes", "dinner", "dinners", "lunch",
                                          "lunches", "breakfast", "breakfasts", "snack", "snacks", "fast food"],
     "answers": ["Some of the cheapest healthy foods are oats, eggs, dried or canned beans and lentils, brown rice, "
                 "frozen vegetables and berries, bananas, carrots, cabbage, potatoes, canned tuna or salmon, peanut "
                 "butter and plain yogurt. Build meals around those, buy store brands and seasonal produce, and cook "
                 "in batches so nothing goes to waste."]},

    {"id": "food.grocery.cheap_staples",
     "any": ["cheap groceries", "cheap food", "cheap foods", "cheapest food", "cheapest foods", "cheapest groceries",
             "cheap staples", "budget staples", "budget groceries", "budget food", "budget foods", "inexpensive food",
             "inexpensive foods", "affordable food", "affordable foods", "affordable groceries",
             "cheap things to buy", "cheap ingredients", "budget friendly food", "budget friendly foods",
             "budget friendly groceries", "cheap essentials", "groceries on a budget", "food on a budget"],
     "not": NOT_FOOD_FOR + NOT_SHOPPING + ["fast food", "flights", "meal ideas", "meals", "recipe", "recipes",
                                          "dinner", "dinners"],
     "weight": 0.1,
     "answers": ["Cheap staples that go a long way: rice, pasta, oats, dried beans and lentils, eggs, potatoes, onions, "
                 "carrots, cabbage, bananas, frozen vegetables, canned tomatoes and tuna, peanut butter, flour, and "
                 "chicken thighs or a whole chicken. With a few spices those make chili, curries, fried rice, soups "
                 "and pasta sauces for very little per serving."]},

    {"id": "food.grocery.loyalty",
     "any": ["loyalty card", "loyalty cards", "loyalty program", "loyalty programs", "loyalty programme",
             "rewards card", "rewards cards", "store card", "store cards", "rewards program", "rewards programs",
             "club card", "clubcard", "membership card", "member prices", "points card", "nectar card"],
     "also": [["grocery", "groceries", "supermarket", "supermarkets", "store", "stores", "shop", "shopping",
               "weekly shop", "food", "kroger", "safeway", "tesco", "sainsbury s", "worth it", "worth"]],
     "not": ["airline", "airlines", "hotel", "hotels", "flight", "flights", "miles", "credit card", "credit cards",
             "frequent flyer", "starbucks", "coffee shop", "restaurant", "restaurants", "clothes", "clothing"],
     "answers": ["They're usually worth it for stores you shop at regularly: they're free, and many supermarkets now "
                 "give their sale prices, digital coupons and fuel points only to members, which adds up quickly "
                 "over a year. The trade-off is that the store tracks what you buy, so don't let personalized offers "
                 "tempt you into extras."]},

    {"id": "food.grocery.best_time",
     "any": ["best day", "best days", "best time", "cheapest day", "cheapest time", "what day", "which day",
             "what time of day", "when is the best", "when should i go", "when to go"],
     "also": [["grocery", "groceries", "grocery shopping", "supermarket", "supermarkets", "food shopping",
               "weekly shop", "shop for food"]],
     "not": ["open", "opens", "close", "closes", "closing", "hours", "near me", "today", "tomorrow", "holiday",
             "holidays", "christmas", "thanksgiving", "delivery"],
     "answers": ["Weekday mornings are the sweet spot: stores are quiet and freshly stocked, and many US chains start "
                 "their weekly sales on Wednesday, so midweek you can sometimes catch both the old and new deals. "
                 "Evenings are good for markdowns on bakery items, meat and ready meals, while weekends, especially "
                 "Sunday afternoons, are the busiest."]},

    {"id": "food.grocery.online",
     "any": ["online", "delivery", "delivered", "instacart", "pickup", "pick up", "curbside", "click and collect",
             "order groceries", "ordering groceries", "grocery app", "grocery apps"],
     "also": [["grocery", "groceries", "supermarket", "supermarkets", "food shopping", "weekly shop"],
              ["cheaper", "save", "saving", "money", "worth", "expensive", "cost", "costs", "fees", "budget",
               "pros and cons", "better"]],
     "not": ["near me", "in my area", "services in", "restaurant", "restaurants", "takeout", "meal kit",
             "meal kits", "hellofresh", "job", "jobs", "driver", "drivers"],
     "answers": ["It can be: shopping online makes it easy to stick to your list, compare unit prices and skip impulse "
                 "buys, which often saves more than the fees. Free curbside pickup is usually the cheapest option, "
                 "while delivery apps like Instacart add delivery and service fees, a tip and sometimes higher item "
                 "prices, so compare the total with an in-store trip."]},

    {"id": "food.grocery.discount_stores",
     "any": ["aldi", "lidl", "discount grocer", "discount grocers", "discount supermarket", "discount supermarkets",
             "discount grocery store", "discount grocery stores", "cheapest grocery store", "cheapest grocery stores",
             "cheapest supermarket", "cheapest supermarkets", "cheaper grocery store", "cheaper supermarket",
             "budget supermarket", "budget supermarkets", "budget grocery store", "trader joes", "trader joe s",
             "winco", "grocery outlet"],
     "not": ["near me", "in my area", "open", "hours", "job", "jobs", "work at", "working at", "hiring", "stock",
             "shares", "careers"],
     "answers": ["Discount grocers like Aldi and Lidl are usually the cheapest for everyday staples, often 20 to 30% "
                 "below big supermarkets, because they stock mostly their own brands, keep stores small and have you "
                 "bag your own groceries. Walmart is also cheap on basics, warehouse clubs like Costco win for bulk "
                 "buys, and comparing weekly ads helps you pick."]},

    {"id": "food.grocery.impulse",
     "any": ["impulse buy", "impulse buys", "impulse buying", "impulse purchase", "impulse purchases",
             "impulse shopping", "overspend", "overspending", "spend too much", "spending too much", "buy too much",
             "buying too much", "stick to my list", "stick to a list", "stick to the list", "stick to my budget",
             "stick to a budget", "things i do not need", "stuff i do not need", "junk i do not need",
             "do not need", "buying junk", "buy junk", "extra stuff", "extras"],
     "also": [["grocery", "groceries", "supermarket", "supermarkets", "food shopping", "weekly shop",
               "grocery store", "food", "shopping list"]],
     "not": NOT_FOOD_FOR + ["online", "amazon", "clothes", "clothing", "shoes", "restaurant", "restaurants",
                            "eating out", "takeout"],
     "answers": ["Shop from a list, set a budget before you go, and eat first so you're not shopping hungry. Keep a "
                 "running total on your phone, skip the aisles you don't need, and remember that the priciest "
                 "brands sit at eye level and the treats by the checkout are there on purpose."]},

    {"id": "food.grocery.how_much",
     "any": ["how much should i spend", "how much should we spend", "how much should a family spend",
             "how much should a couple spend", "how much should one person spend", "how much should a single person spend",
             "how much should two people spend", "how much do people spend", "how much do families spend",
             "how much do most people spend", "how much does the average family spend",
             "how much does the average person spend", "how much does an average family spend",
             "how much money should i spend", "how much to spend", "normal to spend", "average grocery bill",
             "average grocery budget", "average food budget", "normal grocery bill", "reasonable grocery budget",
             "good grocery budget", "typical grocery bill", "typical grocery budget"],
     "also": [GROCERY],
     "not": NOT_FOOD_FOR + NOT_SHOPPING,
     "answers": ["In the US, USDA food plans put a thrifty grocery budget at roughly $300 a month per adult and a "
                 "moderate one at around $400 to $450, with young kids costing less; many households spend about 10 "
                 "to 15% of take-home pay on food. Track a month of receipts first, then set a weekly budget and plan "
                 "meals to fit it."]},
]
