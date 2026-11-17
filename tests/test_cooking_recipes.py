import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the recipe, tip or side-dish entry each should reach.
ROUTES = [
    ("Can you walk me through making marinara from scratch?", "cooking.recipe.tomato_sauce"),
    ("My son wants to bake chocolate chip cookies. What's an easy recipe?", "cooking.recipe.chocolate_chip_cookies"),
    ("How do I put together a homemade lasagna?", "cooking.recipe.lasagna"),
    ("What's the secret to good guacamole?", "cooking.recipe.guacamole"),
    ("How do you make mac and cheese on the stove?", "cooking.recipe.mac_and_cheese"),
    ("I want to make caramel sauce for my apple pie. How?", "cooking.recipe.caramel"),
    ("Can I make ice cream at home without an ice cream maker?", "cooking.recipe.no_churn_ice_cream"),
    ("What's the easiest way to make hummus?", "cooking.recipe.hummus"),
    ("How do I make French toast for breakfast?", "cooking.recipe.french_toast"),
    ("I'd love to learn to make a proper risotto.", "cooking.recipe.risotto"),
    ("Should I use Arborio for risotto or another kind of rice?", "cooking.recipe.risotto_rice"),
    ("Is homemade sushi hard to make?", "cooking.recipe.sushi"),
    ("What toppings should I put out for a taco night?", "cooking.recipe.taco_toppings"),
    ("My spaghetti sauce tastes too acidic. How do I fix it?", "cooking.recipe.sauce_acidity"),
    ("How do I make crispy chicken wings in the oven?", "cooking.recipe.chicken_wings"),
    ("What's the best way to reheat leftover rice?", "cooking.tips.reheat"),
    ("I scorched the bottom of my pot making rice. How do I clean the burnt pot?", "cooking.tips.burnt_pot"),
    ("My avocados are rock hard. How can I ripen them quickly?", "cooking.tips.ripen_avocado"),
    ("Is it okay to freeze homemade bread?", "cooking.tips.freeze_bread"),
    ("How many days will cooked rice keep in the fridge?", "cooking.tips.fridge_life"),
    ("My banana bread always sticks to the pan. What am I doing wrong?", "cooking.tips.cake_sticking"),
    ("What kind of beef should I buy for a slow cooker stew?", "cooking.tips.stew_cut"),
    ("Which wine should I use for a beef stew?", "cooking.tips.cooking_wine"),
    ("Guests arrive at 7. How do I keep the food warm until then?", "cooking.tips.keep_warm"),
    ("How do I keep frozen broccoli from going soggy when I cook it?", "cooking.tips.frozen_veg"),
    ("What vegetables go well with pork chops?", "meals.sides.for_main"),
    ("We're having burgers tonight. Any side dish ideas?", "meals.sides.for_main"),
]

# Messages from other areas that share words with these entries but must not get them.
NEAR_MISSES = [
    "How do I curry favor with my boss?",
    "How long does a fridge usually last?",
    "How do I learn to dance salsa?",
    "How do I clear cookies on my phone?",
    "What are the side effects of ibuprofen?",
    "Can I reheat breast milk?",
    "How do I keep my baby warm at night?",
    "My avocado tree isn't growing. Why?",
    "What wine goes with steak?",
    "What color goes with navy blue?",
    "Is guacamole healthy?",
    "Where can I get good sushi?",
    "How many calories are in a slice of lasagna?",
    "How do birds use their wings to fly?",
]


class CookingRecipesTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        prefixes = ("cooking.recipe.", "cooking.tips.", "meals.sides.")
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note
                self.assertFalse(note.startswith(prefixes), note)

    def test_recipes_give_amounts_and_temperatures(self):
        self.assertIn("375 F", self.ask("How do I make lasagna?").text)
        self.assertIn("condensed milk", self.ask("How do I make no churn ice cream?").text)

    def test_fridge_life_answers_the_food_asked(self):
        self.assertIn("1 to 2 days", self.ask("How long does raw chicken last in the fridge?").text)
        self.assertIn("3 to 4 days", self.ask("How long do leftovers last in the fridge?").text)


if __name__ == "__main__":
    unittest.main()
