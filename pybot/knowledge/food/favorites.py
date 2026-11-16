"""The bot's own food favorites: "What's your favorite cuisine?", "Do you have a favorite dessert?",
"If you could eat one food forever, what would it be?". The reply makes a friendly pick, says why
in a few concrete words and hands the question back.
"""

from ._shared import NOT_FOOD_FOR, first

FAVORITES = [
    (("cuisine", "cuisines", "type of food", "kind of food", "types of food", "kinds of food", "food culture",
      "style of food", "country food"),
     "I'd have to say Italian: a simple plate of pasta with good tomatoes, olive oil and basil is hard to beat, and "
     "every region has its own dishes, from Roman carbonara to Sicilian cannoli. Thai is a close second for the way "
     "it balances sweet, sour, salty and spicy. What's yours?"),
    (("ice cream", "gelato", "ice cream flavor", "flavor of ice cream"),
     "Pistachio gelato, with salted caramel a close second. A scoop of good vanilla with hot fudge is hard to argue "
     "with too. What flavor do you go for?"),
    (("cake", "cakes"),
     "Carrot cake with cream cheese frosting: moist, warmly spiced and not too sweet. A dark chocolate layer cake "
     "comes a close second. Do you have a favorite?"),
    (("dessert", "desserts", "sweet", "sweets", "treat"),
     "Tiramisu: coffee-soaked ladyfingers, mascarpone cream and a dusting of cocoa, rich but light at the same time. "
     "A warm apple crumble with vanilla ice cream comes close. What's your go-to dessert?"),
    (("fruit", "fruits"),
     "Mango, when it's perfectly ripe and juicy; it's great on its own, in smoothies or with sticky rice. Fresh "
     "strawberries in summer come close. What's yours?"),
    (("snack", "snacks"),
     "Popcorn: it's light, crunchy and easy to dress up with Parmesan, chili and lime, or a little cinnamon sugar. "
     "Apple slices with peanut butter are my healthier pick. What do you like to snack on?"),
    (("drink", "drinks", "beverage", "beverages"),
     "A good cup of coffee in the morning and a cold glass of lemonade with mint on a hot afternoon. What do you "
     "like to drink?"),
    (("breakfast",),
     "A veggie omelet with toast on a weekday, and on weekends, pancakes with berries and maple syrup. What's your "
     "favorite breakfast?"),
    (("pizza", "pizza topping", "pizza toppings", "topping", "toppings"),
     "A classic margherita: tomato, fresh mozzarella and basil on a blistered crust, which shows off a good pizza "
     "better than anything. Pepperoni with hot honey is a close second. What's your go-to?"),
    (("vegetable", "vegetables", "veggie", "veggies"),
     "Roasted broccoli: crisp at the edges, with garlic, lemon and a little Parmesan. Sweet potatoes are a close "
     "second. Which do you like?"),
    (("spicy", "hot food", "heat"),
     "Yes, I love a bit of heat: a fiery Thai green curry, Sichuan mapo tofu with numbing peppercorns, or tacos with a "
     "smoky chipotle salsa. Where do you land on the spice scale?"),
    (("coffee", "tea"),
     "Coffee in the morning, ideally a smooth flat white, and a cup of peppermint or chamomile tea in the evening. "
     "Which are you, coffee or tea?"),
    (("cookie", "cookies"),
     "A chewy chocolate chip cookie with a sprinkle of sea salt, still a little warm. What's your favorite kind?"),
]

_DEFAULT = (
    "Pizza is hard to beat: a thin, blistered crust with tomato, mozzarella and basil, or loaded with whatever you "
    "like. A good bowl of ramen is a close second on a cold day. What's your favorite?")


def _favorite(turn, ctx):
    return first(turn, FAVORITES, _DEFAULT)


ENTRIES = [
    {"id": "food.favorites",
     "any": ["your favorite", "your favourite", "your favorites", "your favourites", "your fav", "your fave",
             "favorite of yours", "do you have a favorite", "do you have a favourite", "do you like", "do you love",
             "do you enjoy", "do you prefer", "would you choose", "would you pick", "you like to eat",
             "if you could eat", "if you could only eat", "what would you eat", "you prefer", "your go to",
             "your top pick", "your pick", "your personal favorite"],
     "also": [["cuisine", "cuisines", "food", "foods", "dish", "dishes", "meal", "meals", "dessert", "desserts",
               "cake", "cakes", "ice cream", "gelato", "fruit", "fruits", "snack", "snacks", "drink", "drinks",
               "beverage", "breakfast", "pizza", "eat", "sweet", "sweets", "vegetable", "vegetables", "cookie",
               "cookies", "topping", "toppings", "spicy", "coffee", "tea"]],
     "not": NOT_FOOD_FOR + ["how do you", "how do i", "how to", "how can i", "how should i", "with chopsticks",
                            "dog food", "cat food", "pet food", "fish food", "food chain", "food web", "movie",
                            "movies", "song", "songs", "book", "books", "color", "colour", "team", "sport", "game",
                            "games", "show", "shows", "restaurant", "restaurants", "brand", "brands", "recipe",
                            "recipes", "your food", "your diet", "eat healthy", "eating healthy"],
     "weight": 0.1,
     "answers": [_favorite]},
]
