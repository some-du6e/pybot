"""How to make and use a shopping list: organizing it, keeping it in an app, sticking to it and not
forgetting things; "What should I buy?" on a grocery run (the staples); "Can you remind me to buy milk?".

List asks for what to put on it ("What should be on my shopping list?") are the examples row
shop.grocery_list, and a list built from a meal plan is cooking.plan.shopping_list.
"""

import re

LIST = ["shopping list", "shopping lists", "grocery list", "grocery lists", "a list", "my list", "the list",
        "to do list", "list for the store", "list for shopping"]

_METHOD = ["organize", "organise", "organized", "organised", "organizing", "best way to make", "best way to do",
           "best way to write", "how do i make", "how should i make", "how to make", "how do i write",
           "how should i write", "how do i keep", "keep track", "use an app", "an app", "app", "apps",
           "on my phone", "digital", "stick to", "sticking to", "follow it", "stay on", "not on my list",
           "not on the list", "off my list", "off the list", "avoid forgetting",
           "not forget", "forget things", "forgetting things", "forget anything", "forgetting anything", "remember",
           "efficient", "efficiently", "faster", "quicker", "save time", "list app", "list apps",
           "shopping list app", "shopping list apps", "grocery list app", "grocery list apps", "app for my list",
           "app for shopping lists", "apps for shopping lists", "app for grocery lists", "apps for grocery lists"]


def _method(turn, ctx):
    if turn.has_any(("stick to", "sticking to", "follow it", "stay on", "not on my list", "not on the list",
                     "off my list", "off the list")):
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


_ITEM = re.compile(r"(?:remind me|remember) to (?:buy|get|pick up) ((?:some |the |a |an )?[a-z]+(?: [a-z]+)?)")


def _remind(turn, ctx):
    m = _ITEM.search(turn.text)
    item = m.group(1) if m else "milk"
    for stop in (" when", " at", " on", " from", " tomorrow", " today", " tonight", " later"):
        item = item.split(stop)[0]
    return ("I can't set reminders myself, but your phone can: say 'Hey Siri, remind me to buy %s when I get to the "
            "store' or ask Google Assistant, and both can pop up when you arrive. A shared list in AnyList, Google Keep "
            "or Apple Reminders works too, so anything you add now is there when you shop." % item)

_NOT_SHOPPING = ["to do list", "bucket list", "packing list", "reading list", "playlist", "playlists", "guest list",
                 "wish list", "gift list", "christmas list", "spotify", "music", "song", "songs", "chores",
                 "calendar", "contacts", "password", "passwords"]

_SHARE = ["share", "shared", "sharing", "both add", "both see", "both of us", "the two of us", "partner and i",
          "husband and i", "wife and i", "boyfriend and i", "girlfriend and i", "roommate", "roommates", "housemate",
          "housemates", "sync", "synced", "syncing", "duplicate", "duplicates", "twice", "on our phones", "on both phones", "both phones",
          "everyone can add", "anyone can add"]

_MASTER = ["master list", "always need", "always buy", "always get", "same stuff", "same things", "same items",
           "every week", "each week", "regular items", "my regulars", "recurring", "reusable list", "reuse",
           "template", "keep forgetting", "always forget", "forget to buy", "forgetting to buy", "forgot to buy",
           "forget to get", "forgetting to get", "run out of", "running out of", "go to list", "standard list",
           "basic list"]

ENTRIES = [
    # "Can my partner and I share one list?": a shared app, not what to put on it.
    {"id": "shopping.list.shared",
     "any": _SHARE,
     "also": [LIST + ["master list", "list app", "list apps", "grocery app", "grocery apps"]],
     "not": _NOT_SHOPPING,
     "answers": ["Yes: a shared list app keeps you both in sync. AnyList, OurGroceries and Bring! are free, update on "
                 "both phones the moment either of you adds or checks off an item, and can sort the list by aisle. "
                 "Google Keep, Apple Reminders (share the list with each other) and Alexa's shopping list work too."],
     "ask": ""},
    # "I keep forgetting the same things every week": a master list of staples you reuse.
    {"id": "shopping.list.master",
     "any": _MASTER,
     "also": [LIST + ["master list", "list of", "lists", "running list"]],
     "not": _NOT_SHOPPING + _SHARE,
     "answers": ["Write one master list of everything you buy most weeks, such as milk, eggs, fruit, toilet paper "
                 "and dish soap, and save it as a reusable list in an app like AnyList or Google Keep, where you "
                 "just uncheck items to start a new week, or print a stack of copies for the fridge. Look through "
                 "the fridge and pantry before each trip and cross off what you still have."],
     "ask": "Want help putting your staples together?"},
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
             "healthy choices", "good for me", "nutritious foods", "nutritious food", "healthy week", "healthier week",
             "eat healthy", "eat healthier", "eating healthy", "eating healthier", "healthy diet", "healthier diet",
             "healthy meals"],
     "also": [LIST + ["grocery shopping", "groceries", "cart", "basket"]],
     "not": ["snack", "snacks", "kids lunch", "lunchbox", "restaurant", "eating out", "dog", "cat", "pet"],
     "answers": ["For a healthier week, fill the cart with vegetables and fruit (fresh and frozen), lean proteins like "
                 "chicken, fish, eggs, beans and Greek yogurt, whole grains like oats, brown rice and whole-wheat "
                 "bread, and nuts, hummus or fruit for snacks. Shop the fresh sections first, then the pantry aisles."],
     "ask": "What meals are you planning this week?"},
    # "What should I buy?" on a grocery run: the staples, then the week's meals.
    {"id": "shopping.list.staples",
     "any": ["what should i buy", "what should i get", "what do i need to buy", "what to buy", "what should i pick up",
             "what to get", "what do i need to get", "what are the essentials", "what are some essentials",
             "essentials", "staples", "basics", "must haves", "must have items", "what should i stock up on",
             "stock up on", "what do i need"],
     "also": [["grocery", "groceries", "grocery store", "supermarket", "grocery shopping", "food shopping",
               "weekly shop", "for the week", "the store"]],
     "not": ["picnic", "party", "bbq", "barbecue", "to make", "recipe", "recipes", "for dinner", "for lunch",
             "for breakfast", "healthy", "healthier", "diet", "vegan", "vegetarian", "keto", "gluten", "baby",
             "newborn", "apartment", "dorm", "camping", "hurricane", "emergency", "storm", "thanksgiving",
             "christmas", "gift", "gifts", "present", "birthday", "for my mom", "for my dad", "dog", "cat", "pet",
             "app", "apps", "on sale", "deals", "organic", "bulk"],
     "answers": ["Stock the basics first: milk, eggs, bread, butter and cheese; fruit and vegetables you'll eat, like "
                 "bananas, apples, onions, carrots and salad greens; a couple of proteins such as chicken, ground beef, "
                 "beans or tofu; and pantry staples like rice, pasta, canned tomatoes, oats and cooking oil. Then add "
                 "what your planned meals need and anything you've run out of."],
     "ask": "What meals are you planning this week?"},
    # "Can you remind me to buy milk?": we can't, but the phone can, and a shared list keeps it.
    {"id": "shopping.list.remind",
     "any": ["remind me", "set a reminder", "reminder to buy", "reminder to get", "remember to buy",
             "remember to get", "remember to pick up", "reminders"],
     "also": [["buy", "get", "pick up", "store", "grocery", "groceries", "shopping", "supermarket", "list"]],
     "not": ["birthday", "appointment", "meeting", "medicine", "medication", "pills", "bill", "bills", "call",
             "homework", "deadline", "water", "drink"],
     "answers": [_remind],
     "ask": ""},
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
