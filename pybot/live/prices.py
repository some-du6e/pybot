"""Everyday prices that move week to week and differ by store (eggs, milk, groceries). Gas and
fuel prices are transit.gas; flights and rides are in transit.py."""

_ITEMS = r"(?:eggs|milk|bread|butter|coffee|beef|chicken|groceries|food|bananas|avocados|meat|cheese)"

NEEDS = [
    {"id": "shop.grocery_prices",
     "any": [r"price of (?:a |an )?(?:dozen |gallon of |loaf of |pound of )?" + _ITEMS,
             r"(?:egg|milk|bread|grocery|food|coffee|beef|meat|butter) prices?",
             r"how much (?:is|are|does|do) (?:a |an )?(?:dozen eggs|eggs|gallon of milk|milk|loaf of bread|bread|groceries)",
             r"(?:eggs|milk|groceries|food) (?:so )?expensive"],
     "answers": [
         "Grocery prices change week to week and differ by store, so your store's app or website shows today's "
         "price at your branch, and the Flipp app compares weekly flyers near you. Store brands, weekly sales and "
         "warehouse clubs usually save the most.",
     ]},
]
