import unittest

from pybot import Bot
from pybot.core import registry
from pybot.modules.knowledge import _Entry
from pybot.understanding import ask_kinds
from pybot.understanding.normalize import make_turn

# Invented messages, none taken from eval data.
IDEAS = [
    "Got any dinner ideas for a rainy evening?",
    "What should I serve alongside grilled lamb?",
    "What goes well with a grey wool coat?",
    "Which cheese pairs well with pears?",
    "What kinds of beans work in a vegetarian chili?",
    "What types of houseplants are hard to kill?",
    "What are the most popular board games for families?",
    "I need a side for my roast beef, anything easy?",
    "We're having a cookout and I still need side dish ideas. Can you help?",
    "Can you suggest a few flavors for homemade ice cream?",
    "Any suggestions for a weekend trip near the coast?",
    "What sort of hobby could I pick up this winter?",
]

NOT_IDEAS = [
    # Method, number and reason asks, whatever words they carry.
    "Do you have any ideas on how to stop my bread from going stale?",
    "Any suggestions on how I can keep my sauce from splitting?",
    "Can you suggest a way to get my toddler to sleep later?",
    "I'm frying potatoes as a side for burgers. How long do they take?",
    "I'm baking two kinds of bread this weekend, what temperature should the oven be?",
    "Why are some breeds of dogs more popular than others?",
    "How many types of triangles are there?",
    # A bare ask is about its context, and this context wants a method.
    "My scones always come out dense. Any suggestions?",
    "I'm roasting a chicken tonight for the first time. What do you suggest?",
    # Other senses of the words.
    "Is it a good idea to soak oats overnight?",
    "Are there any side effects of drinking a lot of green tea?",
    "Which side of the parchment paper goes up?",
    "How do I grow my side hustle into a business?",
    "I sleep on my side. What mattress should I get?",
]


def turn(msg):
    return make_turn(msg)


class AskKindsTest(unittest.TestCase):
    def test_ideas_asks(self):
        for msg in IDEAS:
            with self.subTest(msg=msg):
                self.assertIn("ideas", ask_kinds.kinds(turn(msg)))

    def test_not_ideas_asks(self):
        for msg in NOT_IDEAS:
            with self.subTest(msg=msg):
                self.assertNotIn("ideas", ask_kinds.kinds(turn(msg)))

    def test_kinds_include_the_qtype(self):
        t = turn("How long should I boil an egg?")
        self.assertEqual(ask_kinds.kinds(t), frozenset((t.qtype,)))
        self.assertIn(t.qtype, ask_kinds.KINDS)


class EntryKindsTest(unittest.TestCase):
    def test_entries_without_keys_answer_every_kind(self):
        e = _Entry({"any": ["x"], "answers": ["y"]})
        self.assertTrue(e.fits(frozenset(("howto",))))
        self.assertTrue(e.fits(frozenset(("advice", "ideas"))))

    def test_not_qtypes_skips_those_kinds(self):
        e = _Entry({"any": ["x"], "answers": ["y"], "not_qtypes": ["ideas"]})
        self.assertFalse(e.fits(frozenset(("advice", "ideas"))))
        self.assertTrue(e.fits(frozenset(("advice",))))

    def test_qtypes_answers_only_those_kinds(self):
        e = _Entry({"any": ["x"], "answers": ["y"], "qtypes": ["howto", "quantity"]})
        self.assertTrue(e.fits(frozenset(("quantity",))))
        self.assertFalse(e.fits(frozenset(("list",))))

    def test_every_declared_kind_exists(self):
        for raw in registry.knowledge_entries():
            for key in ("qtypes", "not_qtypes"):
                for kind in raw.get(key, ()):
                    with self.subTest(entry=raw.get("id"), kind=kind):
                        self.assertIn(kind, ask_kinds.KINDS)


class CookingKindsTest(unittest.TestCase):
    """Technique entries skip ideas asks but answer method asks that mention ideas or sides."""

    ROUTES = [
        ("I'm making chili this weekend. Any suggestions?", "cooking.tech.chili"),
        ("Got any ideas on how to make meatballs that stay tender?", "cooking.oven.meatballs"),
        # cook_items answers a named aspect of a named food (0.8), above the technique entry: still a method ask.
        ("Do you have suggestions on how to get stew meat more tender?", "stew.texture"),
        ("I'm baking meatballs as a side for a buffet. How long do they need?", "meatballs.time"),
        ("My blueberry muffins never rise. Any suggestions?", "cooking.bake.muffins"),
        ("I'm making mashed potatoes as a side for ham, how much milk should I add?",
         "cooking.boil.mashed_potatoes"),
    ]

    OFF = [
        ("Any ideas for meals with lots of zucchini?", "cooking.tech.cook_vegetable"),
        ("What kinds of chili can I make for a cook-out?", "cooking.tech.chili"),
        ("What goes well with meatloaf on a weeknight?", "cooking.oven.meatloaf"),
        ("What muffin flavors sell best?", "cooking.bake.muffins"),
    ]

    def test_method_asks_reach_technique_entries(self):
        for msg, entry in self.ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(Bot(seed=1).respond(msg).note, entry)

    def test_ideas_asks_skip_technique_entries(self):
        for msg, entry in self.OFF:
            with self.subTest(msg=msg):
                self.assertNotEqual(Bot(seed=1).respond(msg).note, entry)


if __name__ == "__main__":
    unittest.main()
