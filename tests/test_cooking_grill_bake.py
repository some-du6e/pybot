"""Grill preheating (cooking.grill.preheat), pie crust asks that say only "crust"
(cooking.bake.pie_crust_word), baking for a group (cooking.bake.to_share) and the vegetables for a
stew (stew.use in cook_items). Task #152. Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class GrillBakeTest(unittest.TestCase):
    def lands(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, note, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def test_grill_preheat(self):
        self.lands("cooking.grill.preheat", [
            "We're grilling steaks tonight. How long do I need to preheat the grill?",
            "How do I tell if the charcoal grill is hot enough to start cooking?",
            "How hot should my gas grill be before I put the food on?"])
        self.assertNotEqual(ask("How long does it take to preheat the oven?").note, "cooking.grill.preheat")
        self.assertNotEqual(ask("How hot is it going to be outside this weekend for our barbecue?").note,
                            "cooking.grill.preheat")

    def test_pie_crust_word(self):
        self.lands("cooking.bake.pie_crust_word", [
            "I'm baking a pie tomorrow but my crust always shrinks. Any tips?",
            "First time making a quiche. How do I make the crust?"])
        for m in ("What is the Earth's crust made of?", "How do I get a crispy pizza crust?"):
            self.assertNotEqual(ask(m).note, "cooking.bake.pie_crust_word", m)

    def test_bake_to_share(self):
        self.lands("cooking.bake.to_share", [
            "I want to bake something for my coworkers. Any ideas?",
            "What should I bake for our new neighbors?",
            "I'd like to bring homemade treats for my kid's teachers. What travels well?"])
        self.assertNotEqual(ask("Our school has a bake sale on Friday. What sells best?").note,
                            "cooking.bake.to_share")

    def test_stew_vegetables(self):
        c = ask("We're making lamb stew on Sunday. Which vegetables should I put in it?")
        self.assertEqual(c.note, "stew.use", c.text[:80])
        self.assertTrue(c.text.startswith("Classic stew vegetables"), c.text[:80])
        self.assertTrue(ask("I'm making beef stew with carrots. What cut of beef should I use?").text
                        .startswith("Use beef chuck"))


if __name__ == "__main__":
    unittest.main()
