"""Snacks: healthy snacks, high-protein, sweet, salty, late-night, movie-night, kids' and on-the-go
snacks, popcorn and nuts. "What are rice cakes?" and "what is trail mix?" are glossary terms
(pybot/glossary/food_cooking.py); party food is in meals.py.
"""

from ._shared import HEALTHY, KIDS, NOT_FOOD_FOR, PICKS, first

_SNACK_DEFAULT = (
    "Popular snacks range from chips, popcorn, pretzels and cheese with crackers to fruit, nuts, trail mix, granola "
    "bars, yogurt and veggies with dip. For something filling that won't leave you sluggish, pair a protein with "
    "fiber: an apple with peanut butter, hummus with carrots, or cheese with whole-grain crackers.")

_HEALTHY_SNACKS = (
    "Good healthy snacks: an apple or banana with a spoon of peanut butter, a small handful of almonds (about 30 g), "
    "Greek yogurt with berries, carrot, cucumber or pepper sticks with hummus, air-popped popcorn, a hard-boiled egg, "
    "or cheese with whole-grain crackers. Pairing protein with fiber keeps you full the longest.")

SNACK_VARIANTS = [
    (("party", "parties", "guests", "game day", "super bowl", "crowd"),
     "Crowd-pleasing party snacks: chips with guacamole and salsa, a cheese and charcuterie board, pigs in a blanket, "
     "chicken wings, popcorn, pretzel bites with cheese dip, veggie platters with ranch, and a big bowl of mixed nuts. "
     "Put out a few bowls around the room so people don't crowd one table."),
    (("movie", "movies", "film", "netflix", "tv night", "binge"),
     "Movie night classics: a big bowl of popcorn (try melted butter and Parmesan, or cinnamon sugar), nachos with "
     "cheese and salsa, candy like M&M's or gummy bears, pretzel bites, pizza rolls, and a sweet-and-salty mix of "
     "popcorn, pretzels and chocolate chips."),
    (("late night", "late at night", "at night", "before bed", "midnight", "bedtime", "evening"),
     "If you're hungry late, keep it light: a banana or a few cherries, a small bowl of yogurt, a handful of nuts, "
     "whole-grain toast with peanut butter, cottage cheese, or a small bowl of oatmeal. Skip heavy, spicy or sugary "
     "snacks right before bed; they can upset your sleep."),
    (("protein", "high protein", "post workout", "after the gym", "after workout", "muscle"),
     "High-protein snacks: Greek yogurt (about 15 g in a small tub), cottage cheese, hard-boiled eggs (6 g each), "
     "beef or turkey jerky, edamame, roasted chickpeas, string cheese, a protein bar, or tuna on crackers."),
    (KIDS + ("after school",),
     "Kid-friendly snacks: apple slices with peanut butter, cheese sticks, yogurt tubes, 'ants on a log' (celery with "
     "peanut butter and raisins), mini muffins, popcorn for kids over four, banana 'sushi' rolled in a tortilla, and "
     "halved grapes for little ones."),
    (("road trip", "travel", "traveling", "flight", "plane", "hiking", "hike", "camping", "on the go", "car"),
     "Snacks that travel well: trail mix, jerky, granola or protein bars, apples and clementines, cheese sticks, "
     "crackers, nut butter packets, dried fruit and pretzels. Pack a refillable water bottle too."),
    (("sweet", "sugar craving", "chocolate", "sweet tooth"),
     "Sweet snacks that aren't over the top: a couple of squares of dark chocolate, frozen grapes, dates stuffed with "
     "peanut butter, Greek yogurt with honey, apple slices with caramel dip, trail mix with chocolate chips, or a "
     "banana with a little Nutella."),
    (("salty", "savory", "savoury", "crunchy", "chips", "crisps"),
     "For a salty, crunchy fix: popcorn, pretzels, roasted chickpeas or edamame with sea salt, olives, cheese and "
     "crackers, seaweed snacks, salted nuts, or veggie chips with salsa or hummus."),
    (HEALTHY + ("work", "office", "desk", "school", "study", "studying", "afternoon", "between meals", "filling"),
     _HEALTHY_SNACKS),
]


# Occasions narrower than a plain snack list (the last row, healthy, is the examples module's own row).
SNACK_OCCASIONS = sorted({p for phrases, _ in SNACK_VARIANTS[:-1] for p in phrases})
SNACK_WORDS = ["snack", "snacks", "snacking", "something to munch", "munchies", "munch on", "nibble on",
               "something to nibble", "nibbles"]
NOT_SNACK = NOT_FOOD_FOR + ["why", "stop snacking", "snacking too much", "snack too much", "binge eating",
                            "emotional eating", "snack bar", "vending", "snack time", "business", "sell", "selling"]


def _snack(turn, ctx):
    return first(turn, SNACK_VARIANTS, _SNACK_DEFAULT)


def _popcorn(turn, ctx):
    if turn.has_any(("make", "pop", "stove", "stovetop", "without a microwave", "pot", "kernels")):
        return ("Heat 2 tablespoons of oil in a large pot over medium-high heat with 3 kernels in it; when they pop, "
                "add 1/3 cup of kernels, cover, and shake the pot every few seconds. Take it off the heat when the "
                "popping slows to 2 seconds apart, then salt it right away. That makes about 8 cups.")
    return ("Air-popped popcorn is a whole grain with about 30 calories and over a gram of fiber per cup, so it's one "
            "of the better snacks; it's the butter, salt and sugar that add up. Try it with a little olive oil and "
            "Parmesan, chili and lime, nutritional yeast, or cinnamon sugar.")


ENTRIES = [
    {"id": "food.snacks.ideas",
     "any": SNACK_WORDS + ["snack ideas", "snack options", "healthy snack", "healthy snacks"],
     "also": [PICKS + ["eat", "have", "grab", "bring", "pack", "make", "buy", "keep", "munch", "something", "craving",
                       "hungry", "work", "office", "school"]],
     "not": NOT_SNACK + SNACK_OCCASIONS,
     "weight": -0.1,
     "answers": [_snack]},
    {"id": "food.snacks.occasion",
     "any": SNACK_OCCASIONS,
     "also": [SNACK_WORDS],
     "not": [w for w in NOT_SNACK if w not in ("toddler", "toddlers")] + ["dog", "dogs", "cat", "cats", "pet",
                                                                          "pets", "sweet potato", "car seat"],
     "weight": 0.16,
     "answers": [_snack]},
    {"id": "food.snacks.popcorn",
     "any": ["popcorn"],
     "also": [PICKS + ["healthy", "toppings", "topping", "seasoning", "seasonings", "flavor", "flavors", "make",
                       "pop", "is popcorn", "calories", "snack"]],
     "not": NOT_FOOD_FOR + ["popcorn lung", "popcorn ceiling", "popcorn machine", "popcorn maker", "popcorn stitch",
                            "movie theater near", "teeth", "stuck", "popcorn movie*", "popcorn film*",
                            "popcorn flick*", "popcorn blockbuster*"],
     "answers": [_popcorn]},
    {"id": "food.snacks.nuts",
     "any": ["nuts", "almonds", "walnuts", "cashews", "pistachios", "peanuts", "pecans", "macadamia", "hazelnuts",
             "brazil nuts", "mixed nuts"],
     "also": [["healthy", "healthiest", "best", "good for", "snack", "snacks", "snacking", "how many", "handful",
               "a day", "per day", "which nuts", "what nuts", "types of nuts", "nutritious"]],
     "not": NOT_FOOD_FOR + ["allergy", "allergic", "allergies", "nuts and bolts", "go nuts", "going nuts",
                            "drive me nuts", "driving me nuts", "drives me nuts", "squirrel", "squirrels", "tree",
                            "trees", "grow", "growing", "lug nuts", "wing nuts", "bolts", "screws", "roast", "roasting",
                            "toast", "toasting", "peanut butter"],
     "answers": ["Nuts are a great snack, rich in healthy fats, protein and fiber. Almonds are high in vitamin E, "
                 "walnuts in plant omega-3s, pistachios have the fewest calories per nut, and one or two Brazil nuts "
                 "cover a day's selenium. Stick to a small handful, about 30 g (1 oz), and pick unsalted or lightly "
                 "salted ones."]},
]
