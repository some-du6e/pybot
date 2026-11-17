"""How to make and use a shopping list: organizing it, keeping it in an app, sticking to it and not
forgetting things.

What to put on the list (staples, essentials) is the examples row shop.grocery_list and the fallback
topic food.shopping_list, and a list built from a meal plan is cooking.plan.shopping_list, so these
entries answer the method asks only.
"""

LIST = ["shopping list", "shopping lists", "grocery list", "grocery lists", "a list", "my list", "the list",
        "to do list", "list for the store", "list for shopping"]

_METHOD = ["organize", "organise", "organized", "organised", "organizing", "best way to make", "best way to do",
           "best way to write", "how do i make", "how should i make", "how to make", "how do i write",
           "how should i write", "how do i keep", "keep track", "use an app", "an app", "app", "apps",
           "on my phone", "digital", "stick to", "sticking to", "follow it", "stay on", "avoid forgetting",
           "not forget", "forget things", "forgetting things", "forget anything", "forgetting anything", "remember",
           "efficient", "efficiently", "faster", "quicker", "save time", "list app", "list apps",
           "shopping list app", "shopping list apps", "grocery list app", "grocery list apps", "app for my list",
           "app for shopping lists", "apps for shopping lists", "app for grocery lists", "apps for grocery lists"]


def _method(turn, ctx):
    if turn.has_any(("stick to", "sticking to", "follow it", "stay on")):
        return ("Eat before you go, set a spending limit, and take a basket instead of a cart if it's a small shop. "
                "Skip the end-of-aisle displays, shop the list in store order so you're not wandering, and allow one "
                "planned treat so the list doesn't feel too strict.")
    if turn.has_any(("forget", "forgetting", "remember", "keep track")):
        return ("Keep one running list on your phone or the fridge and add things the moment they run low, then check "
                "the fridge and pantry before you leave. Planning the week's meals first means every ingredient lands "
                "on the list, and a shared app keeps the whole household adding to it.")
    if turn.has_any(("app", "apps", "an app", "use an app", "on my phone", "digital")):
        return ("An app helps: AnyList, OurGroceries, Bring! and Google Keep let you share one list with your household, "
                "sort it by aisle and reuse past lists. Paper works fine too, as long as it lives somewhere everyone "
                "can add to it all week, like the fridge.")
    return ("Group it by store section (produce, bakery, meat, dairy, frozen, pantry, household) in the order you walk "
            "the store, and keep it on your phone in a shared app like AnyList or Google Keep so you can add things the "
            "moment you run out. Check the fridge and pantry before you go so you only buy what's missing.")


def _help(turn, ctx):
    if turn.has_any(("healthy", "healthier", "eat better", "eating better", "eat healthy", "eat healthier",
                     "clean eating", "lose weight", "losing weight", "diet")):
        return ("Sure! For a healthier week, fill the cart with vegetables and fruit (fresh and frozen), lean proteins "
                "like chicken, fish, eggs, beans and Greek yogurt, whole grains like oats, brown rice and whole-wheat "
                "bread, and nuts, hummus or fruit for snacks. Plan four or five dinners first so nothing goes to waste.")
    if turn.has_any(("budget", "cheap", "cheaply", "save money", "saving money", "tight on money", "low on money",
                     "broke", "afford", "frugal")):
        return ("Sure! A budget list that stretches far: rice, pasta, oats, dried or canned beans and lentils, eggs, "
                "frozen vegetables, bananas, apples, carrots, onions and potatoes, canned tomatoes, peanut butter and "
                "store-brand milk and bread. Plan meals around what's on sale this week and check the pantry first.")
    return ("Sure! Start with the meals you're planning this week and anything you've run out of, then add the "
            "staples: milk, eggs, bread, fruit and vegetables, a protein like chicken, fish or beans, rice or pasta, "
            "and snacks. Group it by store section so you shop in one pass.")


_HELP_ASKS = ["help me make a shopping list", "help me make a grocery list", "help me make a list",
              "help me with a shopping list", "help me with a grocery list", "help me with my shopping list",
              "help me with my grocery list", "help me write a shopping list", "help me write a grocery list",
              "help me make my shopping list", "help me make my grocery list", "help me put together a list",
              "help me put together a shopping list", "make me a shopping list", "make me a grocery list",
              "write me a shopping list", "write me a grocery list", "help me plan my shopping",
              "help me plan my grocery"]

ENTRIES = [
    {"id": "shopping.list.help",
     "any": _HELP_ASKS,
     "not": ["packing list", "to do list", "guest list", "playlist", "bucket list", "wish list", "christmas list",
             "camping", "trip", "travel", "baby", "college", "dorm", "wedding", "party"],
     "answers": [_help],
     "ask": "What meals are you planning this week?"},
    # A bare help ask after a sentence about writing a shopping list: the list is in the context, not the ask.
    {"id": "shopping.list.help_bare",
     "any": ["can you help me", "could you help me", "can you help", "could you help", "help me out",
             "any help", "where do i start", "where should i start", "any ideas", "any suggestions"],
     "also": [["shopping list", "grocery list", "make a list", "need a list", "write a list", "a list", "my list"],
              ["shopping", "store", "grocery", "groceries", "supermarket"]],
     "not": ["packing list", "to do list", "guest list", "playlist", "bucket list", "wish list", "christmas list",
             "pros and cons", "reading list", "camping", "trip", "travel", "baby", "college", "dorm", "wedding",
             "party", "staples", "essentials", "organize", "organise", "app", "apps", "stick to", "budget app"]
            + _HELP_ASKS,
     "answers": [_help],
     "ask": "What meals are you planning this week?"},
    {"id": "shopping.list.healthy",
     "any": ["healthy foods", "healthy food", "healthier foods", "healthier food", "healthy things", "healthy items",
             "healthy options", "healthy staples", "healthy groceries", "healthier options", "healthier choices",
             "healthy choices", "good for me", "nutritious foods", "nutritious food"],
     "also": [LIST + ["grocery shopping", "groceries", "cart", "basket"]],
     "not": ["snack", "snacks", "kids lunch", "lunchbox", "restaurant", "eating out", "dog", "cat", "pet"],
     "answers": ["For a healthier week, fill the cart with vegetables and fruit (fresh and frozen), lean proteins like "
                 "chicken, fish, eggs, beans and Greek yogurt, whole grains like oats, brown rice and whole-wheat "
                 "bread, and nuts, hummus or fruit for snacks. Shop the fresh sections first, then the pantry aisles."],
     "ask": "What meals are you planning this week?"},
    {"id": "shopping.list.method",
     "any": _METHOD,
     "also": [LIST + ["shopping", "grocery shopping", "groceries"]],
     "not": ["to do list", "bucket list", "packing list", "reading list", "playlist", "guest list", "wish list",
             "gift list", "christmas list", "staples", "essentials", "what should i buy", "what to buy",
             "what should i put", "what to put", "what should be on", "meal plan", "meal plans", "meal planning",
             "recipe", "recipes", "budget app", "budgeting app", "clothes", "outfit", "online shopping app",
             "shopping app", "shopping apps", "store app", "coupon", "coupons", "cashback", "cash back", "deals",
             "spending", "expenses", "money", "online", "checkout", "check out"],
     "answers": [_method],
     "ask": ""},
]
