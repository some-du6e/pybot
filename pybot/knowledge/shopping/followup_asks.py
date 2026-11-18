"""Whether organic food costs more, asked after an organic-vs-conventional answer (task #751). Also
answers the same ask as a first message."""

ENTRIES = [
    {"id": "shopping.organic.price",
     "any": ["organic"],
     "also": [["expensive", "more expensive", "cost more", "costs more", "cost", "costs", "price", "prices",
               "pricey", "pricier", "cheaper", "cheap", "how much more", "worth the money", "worth the price",
               "worth the extra", "budget", "afford"]],
     "not": ["fertilizer*", "compost", "garden*", "grow", "growing", "farm", "farming", "certif*", "chemistry",
             "molecule*", "compound*", "cotton", "mattress*", "clothes", "clothing", "makeup", "skincare",
             "shampoo", "traffic", "seo", "reach", "followers", "baby formula"],
     "answers": ["Usually, yes: organic groceries cost about 20 to 50 percent more on average, and organic meat, milk "
                 "and eggs can cost nearly double, because organic farms need more labor, get smaller yields and pay "
                 "for certification. To save, buy organic for produce on the Dirty Dozen list, like strawberries, "
                 "spinach and apples, buy conventional for the Clean Fifteen, like avocados, onions and pineapple, "
                 "and try store-brand organic lines."]},
]
