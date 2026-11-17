import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the dish-ideas row each should reach.
ROUTES = [
    ("Which muffin flavors sell well at a school fair?", "food.dish_ideas.muffin_flavors"),
    ("Need a sauce for tonight's penne, what are my choices?", "food.dish_ideas.pasta_sauces"),
    ("Sunday brunch: what toppings can I serve on waffles?", "food.dish_ideas.breakfast_toppings"),
    ("What meat do people usually put in tacos?", "food.dish_ideas.taco_fillings"),
    ("Give me some quesadilla filling ideas.", "food.dish_ideas.quesadilla_fillings"),
    ("What goes in a good omelette?", "food.dish_ideas.omelet_fillings"),
    ("What types of stew are popular around the world?", "food.dish_ideas.stew_kinds"),
    ("Which curry is the mildest one to order?", "food.dish_ideas.curry_kinds"),
    ("What icing flavors go with a lemon cake?", "food.dish_ideas.frosting_flavors"),
    ("What are some mix ins for a pan of brownies?", "food.dish_ideas.brownie_add_ins"),
    ("Any fun cheesecake topping ideas for a party?", "food.dish_ideas.cheesecake_toppings"),
    ("How do I make mashed potatoes tastier for Thanksgiving?", "food.dish_ideas.mashed_potato_add_ins"),
    ("Toppings for loaded baked potatoes?", "food.dish_ideas.baked_potato_toppings"),
    ("What sauce would you put on a ribeye steak?", "food.dish_ideas.steak_sauces"),
    ("Is there a nice glaze for baked salmon?", "food.dish_ideas.fish_sauces"),
    ("What sauces work with grilled chicken breasts?", "food.dish_ideas.chicken_sauces"),
    ("Which fish is easiest for a beginner cook to bake?", "food.dish_ideas.fish_to_cook"),
    ("What do you eat hummus with besides pita?", "food.dish_ideas.hummus_pairings"),
    ("How can I jazz up a basic grilled cheese?", "food.dish_ideas.grilled_cheese_upgrades"),
    ("What could I add to plain white rice for more flavor?", "food.dish_ideas.rice_upgrades"),
]

# Method, problem, storage and yes/no asks about the same dishes, and other senses of the words.
NEAR_MISSES = [
    "At what temperature should muffins bake?",
    "Why do my brownies sink in the middle?",
    "How do I thicken a runny pasta sauce?",
    "How do I keep waffles crisp for a crowd?",
    "Which waffle iron should I buy?",
    "How long does taco meat keep in the fridge?",
    "How do I fold an omelette without tearing it?",
    "How long does beef stew take in a slow cooker?",
    "Can I make curry the day before?",
    "Should I put ice on my ankle or heat?",
    "How do I stop my cheesecake from cracking?",
    "How long should I boil potatoes for mash?",
    "How hot should the pan be for a steak?",
    "What fish are safe for a betta tank?",
    "Is store bought hummus healthy?",
    "Why is my rice always mushy?",
    "What side dishes go with steak?",
    "I'm making tacos tonight for my family. Any tips?",
    "I'm cooking stew for the first time tonight. Any ideas?",
    "How do I earn brownie points with my new boss?",
    "Who is the best player, Steph Curry or LeBron?",
    "Can my dog eat a little mashed potato?",
]


class DishIdeasTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=2).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse(self.ask(msg).note.startswith("food.dish_ideas."))


if __name__ == "__main__":
    unittest.main()
