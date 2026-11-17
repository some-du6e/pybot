"""Drinks to have with a food: "What drink goes with pizza?", "What should I drink with tacos?", "Any good
drinks to serve with a curry?" Wine pairing is food.drinks.wine (drinks.py), so asks that name wine stay
there; sides for a main dish are cooking/kitchen_tips.py.
"""

from ._shared import NOT_FOOD_FOR, first

_PAIRS = [
    (("pizza", "pizzas"),
     "Pizza and a cold beer is the classic, a crisp lager or pale ale; cola, lemonade or sparkling water with "
     "lemon work too, and if you'd like wine, a light Italian red like Chianti or Sangiovese."),
    (("burger", "burgers", "hamburger", "hamburgers", "cheeseburger"),
     "Burgers go great with a cold beer, a milkshake, cola, root beer or iced tea, and if you want wine, a fruity "
     "red like Zinfandel or Malbec stands up to the grill flavor."),
    (("tacos", "taco", "burritos", "burrito", "mexican food", "nachos", "enchiladas", "fajitas"),
     "With tacos and other Mexican food, try a margarita, a Mexican lager like Modelo or Corona with lime, a "
     "michelada, or alcohol-free horchata, agua fresca or a Jarritos soda."),
    (("sushi", "sashimi", "japanese food", "ramen"),
     "Sushi pairs well with green tea, sake, a light Japanese lager like Asahi or Sapporo, or a crisp white wine; "
     "the clean flavors let the fish shine."),
    (("curry", "curries", "indian food", "tikka masala", "biryani", "spicy food", "thai food"),
     "With curry and other spicy dishes, a mango lassi, a cold lager, coconut water or masala chai cool things down, "
     "and an off-dry Riesling is the wine to try; high-alcohol drinks make the heat feel stronger."),
    (("bbq", "barbecue", "ribs", "brisket", "pulled pork", "grilled meat", "wings", "chicken wings"),
     "Barbecue goes with cold beer, sweet tea, lemonade or cola, and a bold red like Zinfandel or Syrah if you want "
     "wine."),
    (("chinese food", "dim sum", "dumplings", "stir fry", "fried rice", "noodles"),
     "Chinese food pairs nicely with jasmine or oolong tea, a light lager like Tsingtao, or an off-dry Riesling or "
     "Gewurztraminer, whose sweetness balances salty and spicy sauces."),
    (("steak", "steaks", "roast beef", "lamb"),
     "Steak calls for a bold red wine like Cabernet Sauvignon or Malbec; for beer, try a stout or amber ale, and "
     "for no alcohol, sparkling water with lime or a tart cherry spritzer."),
    (("seafood", "fish", "salmon", "shrimp", "oysters", "lobster", "crab"),
     "Seafood goes with crisp, light drinks: a Sauvignon Blanc or Pinot Grigio, a light lager or wheat beer, or "
     "sparkling water with lemon."),
    (("dessert", "desserts", "chocolate", "cake", "cookies", "brownies", "pie"),
     "With dessert, coffee or espresso, a glass of cold milk, hot chocolate, or a sweet wine like port with "
     "chocolate and Moscato with fruit desserts are all great matches."),
    (("brunch", "breakfast", "pancakes", "waffles", "eggs benedict"),
     "Brunch drinks: coffee, fresh orange juice, mimosas, a Bloody Mary, or iced tea and a fruit smoothie for an "
     "alcohol-free table."),
    (("pasta", "spaghetti", "lasagna", "italian food"),
     "With pasta, a tomato sauce likes a medium red such as Chianti, a cream sauce a Chardonnay, and pesto a crisp "
     "white; sparkling water with lemon or an Italian soda are great without wine."),
]

_FOODS = sorted({w for names, _ in _PAIRS for w in names})


def _pairing(turn, ctx):
    return first(turn, _PAIRS, "")


ENTRIES = [
    {"id": "food.pairing.drinks",
     "any": ["drink with", "drinks with", "drink to go with", "drinks to go with", "drink goes with",
             "drinks go with", "drink goes well with", "drinks go well with", "drink pairs with", "drinks pair with",
             "drink to have with", "drink to serve with", "drinks to serve with", "beverage with", "beverages with",
             "beverage to go with", "beverages to go with", "to drink with", "drink pairing", "drink pairings",
             "pair with", "pairs with", "pairs well with", "goes well with", "go well with"],
     # Both the food and a drink word: "What goes well with pasta?" alone asks for sides.
     "also": [_FOODS, ["drink", "drinks", "drinking", "beverage", "beverages", "beer", "beers", "soda", "cocktail",
                       "cocktails", "sip"]],
     "not": NOT_FOOD_FOR + ["wine", "wines", "medicine", "medication", "pills", "antibiotics", "side", "sides",
                            "side dish", "side dishes", "sauce", "sauces", "dip", "dips", "salad", "bread", "cheese",
                            "rice", "potatoes", "vegetables"],
     "answers": [_pairing]},
]
