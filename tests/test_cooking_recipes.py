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
    ("Can you teach me how to make cinnamon buns from scratch?", "cooking.recipe.cinnamon_rolls"),
    ("I want to bake a carrot cake for Easter. How do I make one?", "cooking.recipe.carrot_cake"),
    ("Is there an easy way to make naan at home?", "cooking.recipe.naan"),
    ("How do you make a really good chicken salad for sandwiches?", "cooking.recipe.chicken_salad"),
    ("What's the trick to a smooth hollandaise?", "cooking.recipe.hollandaise"),
    ("How do I cook red lentils for dal?", "cooking.recipe.lentils"),
    ("I've got a bag of frozen prawns. How should I cook them?", "cooking.recipe.frozen_shrimp"),
    ("How do I make quick pickled red onions?", "cooking.recipe.quick_pickles"),
    ("My gravy curdled. Can I save it?", "cooking.fix.split_sauce"),
    ("My stew tastes bland. How do I give it more flavor?", "cooking.fix.bland"),
    ("Why won't my meringue reach stiff peaks?", "cooking.fix.egg_whites"),
    ("Can you get sick from eating raw brownie batter?", "cooking.safety.raw_dough"),
    ("My pork chop is a bit pink in the middle. Is that safe?", "cooking.safety.pink_meat"),
    ("Is it okay to use eggs past the date on the carton?", "cooking.safety.eggs_fresh"),
    ("How long can pizza sit out before it goes bad?", "cooking.safety.sit_out"),
    ("How do I carve a roast chicken?", "cooking.tech.carve"),
    ("Should I dry brine my turkey?", "cooking.tech.brine"),
    ("What size baking dish should I use for lasagna?", "cooking.equip.lasagna_pan"),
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
    "My parents split up last year. How do I cope?",
    "How do I carve a pumpkin for Halloween?",
    "What do brine shrimp eat in my aquarium?",
    "I always feel left out at work. What should I do?",
    "I'm stuck in a traffic jam. Any tips?",
    "How do I make a yogurt face mask?",
    "How do I find my zest for life again?",
    "How big is a typical lasagna serving?",
    "What is couscous made of?",
]


class CookingRecipesTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        prefixes = ("cooking.recipe.", "cooking.tips.", "meals.sides.", "cooking.fix.", "cooking.safety.raw",
                    "cooking.safety.pink", "cooking.safety.eggs", "cooking.safety.fish", "cooking.safety.sit",
                    "cooking.tech.zest", "cooking.tech.carve", "cooking.tech.brine", "cooking.equip.lasagna")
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
