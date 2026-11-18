"""Cooking asks in knowledge/cooking/specifics.py and the entries fixed with it. Uses the knowledge module
directly (a full Bot takes over 120 s under load). Invented messages, never dev prompts."""

import unittest

from pybot.core.types import Context
from pybot.modules.knowledge import MODULE
from pybot.understanding.normalize import make_turn


class _Reply(object):
    def __init__(self, found):
        self.note = found[0].note if found else ""
        self.text = found[0].text if found else ""


# Invented messages (none taken from eval data) and the entry each should reach.
ROUTES = [
    ("Why do my hamburgers shrink and turn dry every time I grill them?", "cooking.specific.dry_burgers"),
    ("My turkey burgers come out tough and dry. What can I change?", "cooking.specific.dry_burgers"),
    ("Every gluten-free loaf I bake is gummy and heavy. How do I fix it?", "cooking.specific.gluten_free_bread"),
    ("Is a Silpat worth it for baking cookies?", "cooking.specific.silicone_mat"),
    ("My bamboo cutting board looks dried out. Should I oil it?", "cooking.specific.wood_board_care"),
    ("How can I hide veggies in my picky son's dinner?", "cooking.specific.sneak_vegetables"),
    ("How much can I reduce the sugar in a pumpkin bread recipe before it goes wrong?",
     "cooking.specific.less_sugar_amount"),
    ("Is there a TV show that teaches cooking basics for beginners?", "cooking.specific.learn_show"),
    ("We're throwing a cookie contest at the office. How do we pick a winner fairly?",
     "cooking.specific.bake_off_at_home"),
    ("My vegetarian brother is coming for Christmas. What main dish could I cook for him?",
     "cooking.specific.vegan_holiday_main"),
    ("I batch cook on Sundays but I'm sick of the same meals by Wednesday. How do I mix it up?",
     "cooking.specific.meal_prep_variety"),
    ("I'm broke until payday. What cheap groceries should I stock up on?", "cooking.specific.budget_staples"),
    ("My poached chicken always turns out stringy. What am I doing wrong?", "cooking.specific.poached_chicken"),
    ("Is five-year-old turmeric still safe to use?", "cooking.spices.storage"),
    ("I forgot to buy baking powder. What can I use for pancakes?", "cooking.swap.baking_powder"),
    ("We're expecting a baby soon. What meals can I make ahead and freeze before then?",
     "cooking.plan.freezer_meals"),
    ("My dad makes his chili by feel and never writes it down. How can I get the real amounts?",
     "cooking.specific.by_feel"),
    ("I'd love to put our family recipes into a cookbook for my cousins. How do I make one?",
     "cooking.specific.family_cookbook"),
    ("Which baking shows are fun to watch with young kids?", "cooking.specific.family_shows"),
    ("All I have is chicken breasts and a bag of rice. What should I make?", "cooking.specific.chicken_and_rice"),
    ("Is there a good way to hold a santoku knife so I don't slip?", "cooking.specific.knife_grip"),
    ("I never learned to use a rolling pin and I don't own one. What else works for cookie dough?",
     "cooking.tools.swap"),
    ("Is there anything I can use in place of a garlic press?", "cooking.tools.swap"),
    ("No cookie cutters here. How do I cut out sugar cookies?", "cooking.tools.swap"),
    ("Which veggies are best for the barbecue grill?", "cooking.specific.grill_veg_picks"),
]

# Other senses of the same words: none of these may reach a cooking.specific entry.
NEAR_MISSES = [
    "Can you show me how to tie a tie?",
    "What dry rub is best for ribs?",
    "Is a vegan diet healthy for kids?",
    "Where can I watch the new season of Bake Off?",
    "How do I hide my phone from my kids?",
    "What should I buy for my dorm room on a budget?",
    "How do I stretch my hamstrings after a run?",
    "How do I refinish a wooden table?",
    "Can I use baking soda to clean my oven?",
    "How long should I boil eggs?",
    "I learned the piano by ear and never measure my practice. Is that bad?",
    "What sides go with chicken and rice?",
    "Can you suggest a good cookbook for beginners?",
    "How long can soup hold on the stove before it goes bad?",
]

# Words that name a tool elsewhere: none of these may reach the kitchen-tool swaps.
TOOL_NEAR_MISSES = [
    "How do I get wrinkles out of a shirt without a steamer?",
    "What can I use instead of a mallet for tent stakes?",
    "How do I roll out dough without it sticking to the counter?",
    "What's the best rolling pin to buy?",
]


class CookingSpecificsTest(unittest.TestCase):
    def ask(self, msg):
        return _Reply(MODULE.propose(make_turn(msg), Context(3, {}, [])))

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith("cooking.specific."), note)

    def test_tool_near_misses(self):
        for msg in TOOL_NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.ask(msg).note, "cooking.tools.swap")

    def test_missing_tool_is_the_one_after_instead_of(self):
        text = self.ask("Can I use a rolling pin instead of a meat mallet to flatten chicken?").text
        self.assertIn("plastic wrap", text)

    def test_money_stretch_is_not_a_workout(self):
        note = self.ask("What groceries help me stretch my money until the end of the month?").note or ""
        self.assertFalse(note.startswith("fitness."), note)

    def test_butter_swap_for_sauteing_gives_the_ratio(self):
        text = self.ask("My recipe says butter but I only have olive oil for frying the onions. Will that work?").text
        self.assertIn("three-quarters", text)

    def test_roast_presentation(self):
        reply = self.ask("How do I make a roast turkey look impressive on the table?")
        self.assertEqual(reply.note, "hobbies.cooking.presentation")
        self.assertIn("platter", reply.text)


if __name__ == "__main__":
    unittest.main()
