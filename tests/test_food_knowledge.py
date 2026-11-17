import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the food entry each should reach.
ROUTES = [
    # cuisines: dishes, desserts and breakfasts
    ("I've never tried Vietnamese food. What should I order?", "food.cuisine.vietnamese"),
    ("What are some traditional Turkish foods?", "food.cuisine.turkish"),
    ("We're going to an Ethiopian restaurant tonight. What's good there?", "food.cuisine.ethiopian"),
    ("Which Peruvian dishes are worth trying?", "food.cuisine.peruvian"),
    ("What's Greek food like?", "food.cuisine.greek"),
    ("Name a few classic British dishes.", "food.cuisine.british"),
    ("What's a famous Moroccan dish?", "food.cuisine.moroccan"),
    ("My friend cooks Filipino food. What dishes should I ask her about?", "food.cuisine.filipino"),
    ("What are some popular Italian desserts?", "food.cuisine.italian.sweets"),
    ("Any traditional German dessert you'd recommend?", "food.cuisine.german.sweets"),
    ("What sweets do people eat in Brazilian bakeries?", "food.cuisine.brazilian.sweets"),
    ("What does a typical French breakfast look like?", "food.cuisine.french.breakfast"),
    ("What do Japanese people usually eat for breakfast?", "food.cuisine.japanese.breakfast"),
    # desserts
    ("Any no-bake dessert ideas for a hot weekend?", "food.desserts.occasion"),
    ("What desserts are traditional at Christmas?", "food.desserts.occasion"),
    ("I need a dessert for a big potluck. What travels well?", "food.desserts.occasion"),
    ("What cake flavors are popular for weddings?", "food.desserts.cake_occasion"),
    ("Which Christmas cookies should I bake for a cookie exchange?", "food.desserts.christmas_cookies"),
    ("What are some of the most loved kinds of pie?", "food.desserts.pies"),
    ("What toppings go best on an ice cream sundae?", "food.desserts.ice_cream_toppings"),
    # meals
    ("Any ideas for a fun brunch menu?", "food.meals.breakfast_kind"),
    ("What can I cook with a pound of ground beef?", "food.meals.with_ingredient"),
    ("My bananas are going brown. What can I do with them?", "food.meals.with_ingredient"),
    ("What can I make with leftover rotisserie chicken?", "food.meals.with_ingredient"),
    ("What should I cook for a romantic dinner at home?", "food.meals.special_dinner"),
    ("We're hosting a dinner party on Saturday. What main course should I make?", "food.meals.special_dinner"),
    ("I'm cooking for some guests. What can I make with zucchini?", "food.meals.with_ingredient"),
    ("What soup is good when you have a cold?", "food.meals.soup_kind"),
    ("What's a good dressing for a green salad?", "food.meals.salad_dressing"),
    # drinks
    ("Which tea helps you fall asleep?", "food.drinks.tea_for"),
    ("What tea is good for a sore throat?", "food.drinks.tea_for"),
    ("Which juices are the healthiest?", "food.drinks.healthy_juice"),
    ("How do I make a protein smoothie after the gym?", "food.drinks.smoothie_kind"),
    ("What wine goes well with salmon?", "food.drinks.wine"),
    ("I'm new to beer. What styles should I try?", "food.drinks.beer"),
    ("What's a nice warm drink for a cold evening?", "food.drinks.hot"),
    ("What are some refreshing drinks for a hot day?", "food.drinks.summer"),
    ("What can I drink instead of soda?", "food.drinks.soda_swaps"),
    # snacks
    ("What snacks should we get for movie night?", "food.snacks.occasion"),
    ("What's a light snack I can have late at night?", "food.snacks.occasion"),
    ("Is popcorn actually a healthy snack?", "food.snacks.popcorn"),
    ("Which nuts are the healthiest to snack on?", "food.snacks.nuts"),
    # eating out
    ("What's the difference between a diner and a cafe?", "food.eating_out.compare"),
    ("Is a pub the same thing as a bar?", "food.eating_out.compare"),
    ("How much should I tip a waiter in the US?", "food.eating_out.tipping"),
    ("I'm going to a fancy restaurant for the first time. Any etiquette tips?", "food.eating_out.fine_dining"),
    # facts and flavors
    ("Where did pizza originally come from?", "food.facts.origin.pizza"),
    ("Who invented the sandwich?", "food.facts.origin.sandwich"),
    ("What's the origin of sushi?", "food.facts.origin.sushi"),
    ("Which country do potatoes come from?", "food.facts.origin.potatoes"),
    ("What is the hottest pepper in the world?", "food.facts.hottest_pepper"),
    ("Why is saffron so expensive?", "food.facts.expensive_spice"),
    ("What spices go into Indian cooking?", "food.cuisine.indian.flavors"),
    ("Is Korean food usually spicy?", "food.cuisine.korean.flavors"),
    ("I don't like spicy food. What should I order at a Thai place?", "food.cuisine.thai.flavors"),
    ("I'm looking for a quick dinner idea.", "food.meals.one_idea"),
    # favorites
    ("What's your favorite dessert?", "food.favorites"),
    ("Do you like spicy food?", "food.favorites"),
    ("If you could only eat one kind of fruit, which would it be?", "food.favorites"),
]

# Entry ids from pybot/knowledge/food/ (the examples rows use "food.desserts", "food.cuisines" without a dot).
OURS = ("food.cuisine.", "food.meals.", "food.desserts.", "food.drinks.", "food.snacks.", "food.eating_out.")

# Messages from other areas that share food words but must not get a food answer.
NEAR_MISSES = [
    "I'm learning Spanish. What are some good words to know first?",
    "What's the best way to learn Italian quickly?",
    "My German shepherd won't eat his food. What should I do?",
    "Can dogs eat cheese as a snack?",
    "What should I feed my cat for breakfast?",
    "How do I clear cookies in Chrome?",
    "What's a tipping point in climate science?",
    "Any tips for my first day at a new restaurant job?",
    "What's a pie chart used for?",
    "Is it bad to skip breakfast?",
    "What should I eat before a marathon?",
    "What should I eat when I have the flu?",
    "What are some good books about Greek mythology?",
    "I want to start a food truck business. Where do I start?",
    "How do I bake a cake without eggs?",
    "Why did my cake sink in the middle?",
    "How long do I boil pasta?",
    "What's a good tea tree oil for acne?",
    "How do I get rid of a beer belly?",
    "What's the best way to treat acne?",
    "I'm thinking about becoming vegetarian. Is it healthy?",
    "What are some good conversation starters for a date?",
    "What should I wear to a fancy restaurant?",
    "What should I wear to a dinner party?",
    "Why am I always hungry?",
    "How do I polish my shoes?",
    "Can you recommend a good Thai massage place?",
    "What are some popular French phrases for travelers?",
    "What's a Russian twist exercise?",
    "Should I drink warm water in the morning?",
    "Which nuts and bolts do I need for a bookshelf?",
    "My son has a fever. What's the best way to treat it?",
    "I want to cook a healthy meal for my family tonight, but I'm not sure where to start.",
    "Friends are coming for dinner and I want the plates to look impressive. Any tips?",
    "How do you eat with chopsticks without dropping everything?",
    "Do you prefer working from home or the office?",
    "Where did Steph Curry start his career?",
    "Where can I get good sushi?",
    "Where should I store bread so it stays fresh?",
]


# Definition asks answered from pybot/glossary/food_world.py, and a word each answer must contain.
DEFINITIONS = [
    ("My date picked a bistro for Friday. What is a bistro exactly?", "paris"),
    ("What's a gastropub?", "pub"),
    ("I keep hearing about moussaka. What is it?", "eggplant"),
    ("What is bibimbap?", "rice"),
    ("What's a churro?", "fried dough"),
    ("What does omakase mean?", "chef"),
    ("Have you heard of pavlova?", "meringue"),
    ("Do you know what horchata is?", "rice"),
    ("What's a peach cobbler?", "biscuit"),
    ("What is a flat white?", "espresso"),
]
NOT_DEFINED_HERE = ["What is a mole on my skin?", "What's a cobbler?", "What does mate mean?"]


class FoodKnowledgeTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(OURS) or note == "food.favorites", note)

    def test_definitions(self):
        for msg, needle in DEFINITIONS:
            with self.subTest(msg=msg):
                r = self.ask(msg)
                self.assertEqual(r.module, "glossary")
                self.assertIn(needle, r.text.lower())

    def test_ambiguous_names_need_food_context(self):
        for msg in NOT_DEFINED_HERE:
            with self.subTest(msg=msg):
                self.assertNotIn("food_world", self.ask(msg).note or "")
                self.assertNotIn("dessert", self.ask(msg).text.lower())

    def test_answers_name_real_things(self):
        self.assertIn("pho", self.ask("What's a popular Vietnamese dish?").text.lower())
        self.assertIn("injera", self.ask("What should I order at an Ethiopian restaurant?").text)
        self.assertIn("Tiramisu", self.ask("What are some classic Italian desserts?").text)
        self.assertIn("20%", self.ask("How much should I tip at a restaurant?").text)
        self.assertIn("Cabernet", self.ask("What wine goes with steak?").text)

    def test_variant_follows_the_ask(self):
        self.assertIn("Christmas", self.ask("What are some popular Christmas desserts?").text)
        self.assertIn("No-bake", self.ask("Any no-bake dessert ideas?").text)
        self.assertIn("chamomile", self.ask("What's a good tea before bed?").text)
        self.assertIn("ginger", self.ask("What tea should I drink when I have a sore throat?").text)
        self.assertIn("winter", self.ask("What's a hearty soup for a cold winter night?").text.lower())

    def test_place_comparison_names_both(self):
        text = self.ask("What's the difference between a brasserie and a bistro?").text
        self.assertIn("brasserie", text.lower())
        self.assertIn("bistro", text.lower())
        self.assertIn("kind of restaurant", self.ask("Is a gastropub different from a restaurant?").text)


if __name__ == "__main__":
    unittest.main()
