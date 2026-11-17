"""Cooking problems told before a vague ask (modules/cook_items.py VAGUE_ASK; task #152): the statement
names the food and what went wrong, the ask only points back at it (what went wrong, why, any tips, how
do I fix it). Also "keep it from sticking or burning" asks, which want a texture fix, not storage.
Invented messages."""

import unittest

from pybot import Bot
from pybot.modules import cook_items


def ask(msg):
    return Bot(seed=1).respond(msg)


class ProblemStatementTest(unittest.TestCase):
    def lands(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual((c.module, c.note), ("cook_items", note), "%r -> %s %s: %s" % (m, c.module, c.note,
                                                                                            c.text[:80]))

    def test_vague_asks(self):
        for m in ("what went wrong ?", "what am i doing wrong ?", "what could i be doing wrong ?", "why ?",
                  "why does this keep happening ?", "how can i fix it ?", "can i save it ?", "is it salvageable ?",
                  "any tips ?", "any advice for fixing it ?", "what should i do ?", "what did i mess up ?",
                  "how do i stop that from happening ?", "is there a way to fix this ?", "help"):
            self.assertTrue(cook_items.VAGUE_ASK.match(m), m)
        for m in ("why is the sky blue ?", "how do i make rice ?", "what should i serve with it ?",
                  "any tips for a first date ?", "how long does it take ?"):
            self.assertFalse(cook_items.VAGUE_ASK.match(m), m)

    def test_problem_told_first(self):
        self.lands("rice.texture", ["My rice turned out soggy again. What am I doing wrong?",
                                    "I keep burning the rice on the stove. How do I stop that from happening?",
                                    "Our rice is always hard in the middle. Why?"])
        self.lands("potatoes.texture", ["The mashed potatoes I made were gluey. What went wrong?"])
        self.lands("brownies.texture", ["My brownies always come out dry and hard. Any tips?"])
        self.lands("cookies.texture", ["My cookies spread way too much in the oven. What happened?"])
        self.lands("pie.texture", ["The bottom of my apple pie was soggy. How can I fix it next time?"])
        self.lands("fried_chicken.texture", ["My fried chicken is never crispy. What could I be doing wrong?"])
        self.lands("chili.thicken", ["I made a big pot of chili and it's really watery. What should I do?"])
        self.lands("steak.done", ["I can never tell when my steak is done. Any advice?"])

    def test_rice_problem_texts(self):
        self.assertIn("heat", ask("My rice keeps burning on the bottom. What am I doing wrong?").text)
        self.assertIn("too much water", ask("Why does my rice come out mushy?").text)
        self.assertIn("more water", ask("My rice is still crunchy. What should I do?").text)

    def test_keep_from_is_a_texture_ask(self):
        self.lands("pasta.texture", ["How do I keep spaghetti from sticking together?"])
        self.lands("garlic.texture", ["How can I keep garlic from burning in the pan?"])
        self.lands("pancakes.texture", ["How do you keep pancakes from sticking?"])
        self.lands("rice.texture", ["How do I keep rice from sticking to the bottom of the pot?"])
        self.lands("avocado.store", ["How do I keep a cut avocado from turning brown?"])

    def test_near_misses(self):
        for m in ("I love making rice for my family. Any tips?",
                  "My dog ate some rice off the floor. What should I do?",
                  "Is it hard to cook brown rice?",
                  "My sunburn is really bad. What should I do?",
                  "My car keeps burning oil. What's wrong with it?"):
            c = ask(m)
            self.assertFalse(c.module == "cook_items" and c.note.endswith(".texture"), "%r -> %s" % (m, c.note))


if __name__ == "__main__":
    unittest.main()
