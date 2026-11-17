import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry each should reach.
ROUTES = [
    ("Is there a way to tell if the oil is hot enough without a thermometer?", "cooking.basics.oil_ready"),
    ("How hot does oil need to be for deep frying fries?", "cooking.basics.oil_ready"),
    ("I keep having trouble getting my dough to rise. Any idea why?", "cooking.bake.bread_rise"),
    ("My bread dough barely rose overnight.", "cooking.bake.bread_rise"),
    ("I have a stale baguette. How do I turn it into breadcrumbs?", "cooking.basics.breadcrumbs"),
    ("My chili tastes too mild. How do I give it more of a kick?", "cooking.basics.add_heat"),
    ("Why do cookie recipes tell you to cream the butter and sugar first?", "cooking.basics.creaming"),
    ("The cake recipe says to fold in the flour. How do I do that?", "cooking.basics.folding"),
    ("What is the point of blanching green beans before freezing them?", "cooking.basics.blanching"),
    ("Is it safe to bake lasagna in a Pyrex dish?", "cooking.basics.glass_in_oven"),
    ("What are the biggest mistakes home cooks make?", "cooking.basics.cooking_mistakes"),
    ("What mistakes do people usually make when baking cakes?", "cooking.basics.baking_mistakes"),
    ("I'm new to baking. What should I try first?", "cooking.basics.beginner_baking"),
    ("Which sugar should I use for baking cookies?", "cooking.basics.sugar_types"),
    ("What kinds of salt should every kitchen have?", "cooking.basics.salt_types"),
    ("I've never done meal prep before. How do I get started?", "cooking.basics.meal_prep_start"),
    ("I ran out of parchment paper. What can I line the baking sheet with?", "cooking.basics.parchment_swap"),
    ("I don't have a loaf pan. What else can I bake banana bread in?", "cooking.basics.pan_swap"),
    ("Should I soak chickpeas before cooking them?", "cooking.basics.soak_beans"),
    ("What's a healthy way to make chicken breasts for dinner?", "cooking.basics.healthy_chicken"),
    ("How do I make the perfect burger at home?", "cooking.basics.burger_secret"),
    ("I live alone now. Any tips for cooking for one?", "cooking.basics.cooking_for_one"),
    ("Can I make vegetable broth from kitchen scraps?", "cooking.basics.vegetable_stock"),
    ("The recipe says a dash of cayenne. How much is that?", "cooking.basics.pinch_dash"),
]

# Other senses of the same words: none of these may reach a cooking.basics entry.
NEAR_MISSES = [
    "My car is burning oil. Is the engine too hot?",
    "Is this essential oil safe to use on my skin?",
    "How do I fold a fitted sheet?",
    "How do I spice up my relationship?",
    "Can I feed bread crumbs to the ducks at the park?",
    "Why does bread rise when it bakes?",
    "What is the difference between parchment paper and wax paper?",
    "Can I put salt on my driveway to melt the ice?",
    "Should I soak my feet in Epsom salt?",
    "Where can I get the best burger in town?",
    "What are common mistakes people make in job interviews?",
    "How do I clean the glass on my oven door?",
    "How do I raise healthy backyard chickens?",
    "Where does pasta come from?",
    "I pinched a nerve in my neck. How long will it hurt?",
    "Is a dash cam worth buying?",
]


class CookingBasicsTest(unittest.TestCase):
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
                self.assertFalse(note.startswith("cooking.basics."), note)

    def test_salt_swap_answer(self):
        text = self.ask("My recipe wants kosher salt but I only have table salt. Is that okay?").text
        self.assertIn("half", text)

    def test_wax_paper_is_not_for_the_oven(self):
        text = self.ask("I'm out of parchment. Can I use wax paper in the oven?").text
        self.assertTrue(text.startswith("Not in the oven"), text)


if __name__ == "__main__":
    unittest.main()
