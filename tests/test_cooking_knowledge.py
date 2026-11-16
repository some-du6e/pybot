import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the cooking entry each should reach.
ROUTES = [
    ("How long should I roast carrots and parsnips for?", "cooking.oven.roast_vegetables"),
    ("Which vegetables are best for roasting?", "cooking.oven.best_roasting_vegetables"),
    ("How long does it take to roast a whole chicken?", "cooking.oven.whole_chicken"),
    ("What temperature should I bake chicken breasts at?", "cooking.oven.chicken_pieces"),
    ("How do I cook chicken breast in a pan without drying it out?", "cooking.fry.pan_chicken"),
    ("My pot roast always comes out tough. What am I doing wrong?", "cooking.oven.pot_roast"),
    ("How long do I cook a 15 pound turkey?", "cooking.oven.turkey"),
    ("How do I make hard boiled eggs that are easy to peel?", "cooking.boil.eggs"),
    ("My spaghetti always sticks together. Any advice?", "cooking.boil.pasta"),
    ("What's the water to rice ratio for white rice?", "cooking.boil.rice"),
    ("How long should I boil cubed potatoes for potato salad?", "cooking.boil.potatoes"),
    ("What's the best oil for deep frying fish?", "cooking.fry.oil_choice"),
    ("Can I fry with olive oil?", "cooking.fry.olive_oil"),
    ("Can I reuse oil after frying?", "cooking.fry.reuse_oil"),
    ("I've never made a stir-fry. How hot should the wok be?", "cooking.fry.stir_fry"),
    ("How do I cook a steak in a cast iron pan?", "cooking.fry.steak"),
    ("What temperature is medium rare for steak?", "cooking.safety.steak_doneness"),
    ("How can I tell if chicken is done without a thermometer?", "cooking.safety.done_check"),
    ("Should I use plastic or wooden cutting boards?", "cooking.safety.cutting_boards"),
    ("What's the fastest safe way to defrost ground beef?", "cooking.safety.thaw"),
    ("Do you need to wash chicken before cooking it?", "cooking.safety.wash_chicken"),
    ("What do I need to make a chocolate cake?", "cooking.bake.cake_ingredients"),
    ("Can I make cookies without a mixer?", "cooking.bake.no_mixer"),
    ("Any easy ideas for decorating cupcakes?", "cooking.bake.decorate_cake"),
    ("What can I use instead of eggs in muffins?", "cooking.bake.egg_substitute"),
    ("What's the difference between baking soda and baking powder?", "cooking.bake.soda_vs_powder"),
    ("Why did my cake sink in the middle?", "cooking.bake.cake_sank"),
    ("Why didn't my bread dough rise?", "cooking.bake.bread_rise"),
    ("Is cast iron better than non-stick?", "cooking.equip.pan_materials"),
    ("How do I season a cast iron skillet?", "cooking.equip.cast_iron_care"),
    ("Should I get a gas or charcoal grill?", "cooking.equip.grill_types"),
    ("What is a bench scraper for?", "cooking.equip.bench_scraper"),
    ("Do I need a meat thermometer?", "cooking.equip.thermometer"),
    ("What kitchen knives does a beginner need?", "cooking.equip.knives"),
    ("How do I light a charcoal grill without lighter fluid?", "cooking.grill.lighting"),
    ("How do I make pulled pork in the slow cooker?", "cooking.grill.smoking"),
    ("How long should I marinate chicken?", "cooking.grill.marinate"),
    ("I added too much salt to my soup. How do I fix it?", "cooking.tech.too_salty"),
    ("What spices go well with chicken?", "cooking.tech.spice_pairings"),
    ("What are some food safety tips when handling raw meat?", "cooking.safety.handle_raw_meat"),
    ("How do I make my roast potatoes really crispy?", "cooking.oven.roast_vegetables"),
    ("How do I keep meatballs from falling apart?", "cooking.oven.meatballs"),
    ("How long should I boil hot dogs?", "cooking.fry.sausages"),
    ("How do I make crispy french fries at home?", "cooking.fry.homemade_fries"),
    ("How do I keep chicken from getting dry?", "cooking.tech.juicy_chicken"),
    ("How long do I knead bread dough?", "cooking.bake.knead"),
    ("How do I make pizza dough from scratch?", "cooking.bake.pizza"),
    ("I'm making green beans for dinner. How should I cook them?", "cooking.tech.cook_vegetable"),
    ("How do you prepare kale so it isn't tough?", "cooking.tech.cook_vegetable"),
    ("How long should beef stew simmer?", "cooking.tech.stew"),
    ("What kind of flour should I use for bread?", "cooking.bake.which_flour"),
    ("How do I make brownies fudgy instead of cakey?", "cooking.bake.brownies"),
    ("What's the difference between a chef's knife and a santoku?", "cooking.equip.knives"),
    ("I'm making pasta tonight. How long should I boil it?", "cooking.boil.pasta"),
]

# Messages from other areas that mention cooking words but must not get a cooking answer.
NEAR_MISSES = [
    "My boss keeps grilling me with questions in meetings. Any tips?",
    "We're cooking up a plan for a surprise party.",
    "Can dogs eat boiled eggs?",
    "How do I change the oil in my car?",
    "I want to visit Turkey next summer. What should I see?",
    "How do I clear cookies in my browser?",
    "My knee is swollen, should I keep icing it?",
    "I'm a heavy smoker and want to quit, how do I start?",
    "How do I care for my cast iron plant?",
    "What's a good pocket knife for camping?",
    "My ribs hurt when I cough.",
    "How do I defrost my freezer?",
    "What's the best way to invest in stocks?",
    "How long should I rest between sets at the gym?",
    "What is convection in science?",
    "What vegetables are easiest to grow?",
    "How do I make my bread last longer?",
    "How can I keep my kitchen knives organized?",
    "What should the water temperature be in my fish tank?",
    "I want to start playing basketball, what equipment do I need?",
    "My dog ate a hot dog, is that okay?",
    "Why does my cat knead my blanket?",
    "I have a cold. Is chicken soup good for me?",
    "How do I handle a difficult coworker?",
    "What wedges should I use for golf?",
    "How do I prepare for the putting greens at golf?",
    "How do I learn Blender for 3D modeling?",
    "I've been stewing over this argument all day.",
    "How do I earn brownie points with my boss?",
    # Asks for dishes, flavors or sides belong to the meal-ideas entries, not to technique answers.
    "I want to make pasta for my family tonight. What sauce should I make?",
    "I'm planning to bake muffins for breakfast. Any suggestions for flavors?",
    "I'm making chili for a party. What sides go well with it?",
    "Any ideas for cooking with spinach?",
]


class CookingKnowledgeTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse(self.ask(msg).note.startswith("cooking."))

    def test_answers_carry_numbers(self):
        self.assertIn("425 F", self.ask("What temperature do I roast potatoes at?").text)
        self.assertIn("165 F", self.ask("What internal temperature does chicken need to reach?").text)
        self.assertIn("350", self.ask("What oil and temperature should I use to fry chicken wings?").text)

    def test_yes_no_asks_open_with_yes(self):
        self.assertTrue(self.ask("Can I bake a cake by hand if I have no mixer?").text.startswith("Yes"))
        self.assertTrue(self.ask("Is it okay to cook with olive oil?").text.startswith("Yes"))
        self.assertFalse(self.ask("How do I make a cake without a mixer?").text.startswith("Yes"))

    def test_pan_comparison_names_both_materials(self):
        text = self.ask("Should I buy a stainless steel or a non-stick frying pan?").text
        self.assertIn("Stainless steel", text)
        self.assertIn("Non-stick", text)

    def test_pan_brand_question_names_brands(self):
        self.assertIn("Lodge", self.ask("What's the best frying pan brand?").text)

    def test_cast_iron_rust_gets_rust_fix(self):
        self.assertIn("steel wool", self.ask("My cast iron pan got rusty. How do I restore it?").text)

    def test_onion_why_explains(self):
        self.assertIn("sulfur", self.ask("Why do onions make you cry?").text)


if __name__ == "__main__":
    unittest.main()
