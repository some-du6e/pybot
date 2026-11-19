"""Quantity follow-ups about a thing or place named earlier (pybot/modules/thing_figures.py, task #952).
Messages are written fresh, not taken from the eval sets. The module runs on its own with a stub
context, so the test does not load the whole bot."""

import unittest

from pybot.modules import thing_figures
from pybot.understanding.normalize import make_turn


class _Ctx(object):
    def __init__(self, history=()):
        self.history = list(history)
        self.memory = {}


def reply(msg, *history):
    out = thing_figures.MODULE.propose(make_turn(msg), _Ctx(history or [("Hi!", "Hello!")]))
    return out[0].text if out else ""


class PronounTest(unittest.TestCase):
    def test_thing_the_user_asked_about(self):
        turn = ("Is the Golden Gate Bridge worth walking across?", "Yes, the walk takes about an hour.")
        self.assertTrue(reply("How long is it?", turn).startswith("The Golden Gate Bridge is about 2.7 km"))
        self.assertIn("227 m", reply("And how tall is it?", turn))
        self.assertIn("1937", reply("When was it built?", turn))
        turn = ("We're hiking near Mount Fuji in August.", "August is in the climbing season.")
        self.assertIn("3,776 m", reply("Wow, how high is it?", turn))
        self.assertIn("5 to 7 hours", reply("How long does it take to climb?", turn))

    def test_answer_our_reply_named(self):
        turn = ("Which mountain is the highest in Africa?", "Mount Kilimanjaro in Tanzania is the highest in Africa.")
        self.assertIn("5,895 m", reply("How tall is it exactly?", turn))
        turn = ("What's the deepest lake on Earth?", "Lake Baikal in Siberia is the deepest lake in the world.")
        self.assertIn("1,642 m", reply("How deep does it go?", turn))
        self.assertIn("25 to 30 million", reply("how old is it", turn))

    def test_capital_then_city_or_country(self):
        turn = ("What is the capital of Australia?", "The capital of Australia is Canberra.")
        self.assertIn("1913", reply("How old is the city?", turn))
        self.assertTrue(reply("How big is the country?", turn).startswith("Australia covers about 7.7 million"))
        turn = ("What's Peru's capital?", "The capital of Peru is Lima.")
        self.assertTrue(reply("How big is the country?", turn).startswith("Peru covers"))

    def test_plural_and_counts(self):
        turn = ("Have you heard of Victoria Falls?", "Yes, it's on the Zambezi River.")
        self.assertIn("108 m", reply("How tall are they?", turn))
        turn = ("I'm going up the Empire State Building on Saturday!", "Fun! Go near sunset.")
        self.assertIn("102 floors", reply("How many floors does it have?", turn))
        self.assertIn("1,576 steps", reply("How many stairs are there?", turn))

    def test_space(self):
        turn = ("Why does the Moon change shape?", "We see different amounts of its sunlit half.")
        self.assertIn("384,400 km", reply("How far away is it?", turn))
        turn = ("What's the coldest planet?", "Uranus is the coldest planet.")
        self.assertIn("-224 C", reply("How cold does it get?", turn))

    def test_named_in_the_follow_up(self):
        self.assertIn("4,478 m", reply("How tall is the Matterhorn?"))
        self.assertIn("1776", reply("How old is the United States?"))
        self.assertIn("8,000 soldiers", reply("How many soldiers are in the Terracotta Army?"))


class NearMissTest(unittest.TestCase):
    def test_first_turn(self):
        out = thing_figures.MODULE.propose(make_turn("How tall is the Eiffel Tower?"), _Ctx())
        self.assertEqual(out, [])

    def test_own_things_and_people(self):
        self.assertEqual(reply("How old is it?", ("My dog loves the Grand Canyon trails.", "Dogs are allowed on the rim.")), "")
        self.assertEqual(reply("How old is she?", ("My daughter wants to see the Colosseum.", "Great choice!")), "")

    def test_common_words(self):
        self.assertEqual(reply("How old is it?", ("My cat sleeps in the sun all day.", "Cats love warm spots.")), "")
        self.assertEqual(reply("How hot is it?", ("Should I wear a hat when the sun is out?", "Yes, a wide brim.")), "")
        self.assertEqual(reply("How big is it?", ("We're moving to the Pacific Northwest.", "Exciting!")), "")

    def test_other_subjects_and_dims(self):
        turn = ("We're flying to Rome next month.", "Rome is lovely in spring.")
        self.assertEqual(reply("How long is the flight?", turn), "")
        self.assertEqual(reply("How far is it from Florence?", turn), "")
        self.assertEqual(reply("How tall is it?", turn), "")
        self.assertEqual(reply("How long does it take?", ("How do I make banana bread?", "Mash three bananas.")), "")

    def test_only_the_latest_turn_with_a_name(self):
        history = [("Where is the Eiffel Tower?", "It's in Paris."), ("What about good bakeries?", "Try the Marais.")]
        self.assertIn("330 m", reply("How tall is it?", *history))
        history.append(("I'm also curious about Lake Titicaca.", "It's on the Peru-Bolivia border."))
        self.assertEqual(reply("How many steps are there?", *history), "")


if __name__ == "__main__":
    unittest.main()
