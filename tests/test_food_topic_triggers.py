"""Food and cooking fallback topics (pybot/topics/food_health.py) must not pick up everyday
words used outside food ("take out the trash", "the best oil for my skin", "my dog shakes"),
and must still reach their topic for real food asks. All messages are invented."""

import unittest

from pybot.core import registry
from pybot.core.bot import warm
from pybot.understanding.normalize import make_turn


def _module():
    warm()
    return [m for m in registry.modules() if m.name == "fallback"][0]


def topic_id(msg):
    t = _module().topic(make_turn(msg))
    return t.id if t else None


class NearMissTest(unittest.TestCase):
    # (message, the food or cooking topic it must not get)
    CASES = [
        ("How long does a whole chicken take to cook in the oven?", "food.storage"),
        ("How long does it take to bake a loaf of bread?", "food.storage"),
        ("How long does it take for duck eggs to hatch?", "food.storage"),
        ("How do I get my teenager to take out the garbage?", "food.restaurants"),
        ("I need to make a list of things to pack for camping.", "food.shopping_list"),
        ("What are the essentials to buy before the baby arrives?", "food.shopping_list"),
        ("How can I impress my friends at a party?", "cooking.presentation"),
        ("We need some fresh date night ideas.", "cooking.special_occasion"),
        ("What should I wear to a fancy dinner?", "cooking.special_occasion"),
        ("What should I bring to a dinner party as a guest?", "cooking.special_occasion"),
        ("I'm going out for dinner tonight with my boss. What should I wear?", "cooking.family_dinner"),
        ("I want to cut down on sugar in my diet. Any tips?", "cooking.less_sugar"),
        ("Where can I find a nice coffee table for my living room?", "food.coffee"),
        ("How do I get coffee stains out of a white shirt?", "food.coffee"),
        ("Why do my hands shake when I'm nervous?", "food.smoothies"),
        ("My puppy shakes during thunderstorms. Is that normal?", "food.smoothies"),
        ("I'm always in a hurry in the mornings. How can I be faster?", "food.quick_meals"),
        ("What's the best oil for dry skin?", "cooking.frying"),
        ("Which essential oils are good for headaches?", "cooking.frying"),
        ("Plan a fun Easter egg hunt for the neighborhood kids?", "cooking.eggs"),
        ("How often do hens lay eggs in winter?", "cooking.eggs"),
        ("Which herbs are easiest to grow on a windowsill?", "cooking.spices"),
        ("When is the best time to plant fruit trees?", "food.fruit"),
        ("How do I get rid of fruit flies?", "food.fruit"),
        ("How do I clean old terracotta plant pots?", "cooking.pan_care"),
        ("What does 'a piece of cake' mean?", "food.cakes"),
        ("Should I take the train instead of flying to Chicago?", "food.swaps"),
        ("Is it hard to swap shifts with a coworker?", "food.swaps"),
    ]

    def test_near_misses(self):
        for msg, bad in self.CASES:
            self.assertNotEqual(topic_id(msg), bad, msg)


class UsualSenseTest(unittest.TestCase):
    CASES = [
        ("How long does cooked rice keep in the fridge?", "food.storage"),
        ("Should we get take out or cook tonight?", "food.restaurants"),
        ("I need help writing a grocery list for the week.", "food.shopping_list"),
        ("I'm cooking for friends and want to impress them with the plating.", "cooking.presentation"),
        ("Any ideas for a romantic dinner at home?", "cooking.special_occasion"),
        ("How can I bake muffins with less sugar?", "cooking.less_sugar"),
        ("How do I stop drinking so many sugary drinks?", "food.less_sugar"),
        ("What's the best oil for frying fish?", "cooking.frying"),
        ("What's a good protein shake after the gym?", "food.smoothies"),
        ("How do I make fluffy scrambled eggs?", "cooking.eggs"),
        ("Which spices go well with roast lamb?", "cooking.spices"),
        ("Which fruits should I eat more of?", "food.fruit"),
        ("What can I eat instead of chips when I want a snack?", "food.swaps"),
        ("What's something quick to make for lunch?", "food.quick_meals"),
    ]

    def test_usual_senses(self):
        for msg, want in self.CASES:
            self.assertEqual(topic_id(msg), want, msg)


if __name__ == "__main__":
    unittest.main()
