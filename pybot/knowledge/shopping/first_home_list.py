"""The shopping list for a first apartment or a first place of one's own.

The fallback topic home.first_apartment gives the same essentials when nothing matches; a weekly
grocery list is lists.py and kitting out a kitchen is cooking.equip.kitchen_essentials_generic.
"""

ENTRIES = [
    {"id": "shopping.first_home.list",
     "any": ["first apartment", "first place", "own place", "first flat", "my first home", "new apartment",
             "moving out", "moved out", "move out", "first house", "moving into my", "moved into my",
             "living alone", "live alone", "living on my own", "on my own for the first time"],
     "also": [["shopping list", "list", "essentials", "basics", "necessities", "checklist", "what to buy",
               "what should i buy", "what do i need", "need to buy", "need to get", "should i buy", "should i get",
               "must haves", "must have", "things to buy", "stuff to buy", "stock up", "supplies", "buy first",
               "get first", "household items"]],
     "not": ["mortgage", "down payment", "loan", "lease", "landlord", "deposit", "decorat*", "roommate*",
             "insurance", "dorm", "college", "pet", "dog", "cat", "plant", "plants", "furniture"],
     "answers": ["Start with what you'll need the first night: toilet paper, hand soap, a shower curtain, towels, "
                 "sheets and a pillow, and a few easy meals. Then add cleaning supplies (dish soap, sponges, trash "
                 "bags, an all-purpose spray), light bulbs, a basic toolkit, a first-aid kit and a starter kitchen: "
                 "one pan, one pot, a sharp knife, a cutting board, plates, mugs and utensils. Pantry staples like "
                 "oil, salt, rice and pasta can wait for your first big grocery run."],
     "ask": ""},
]
