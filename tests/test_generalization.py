"""Behavior found by the generalization audit (docs/generalization.md), on invented messages.

1. A list that matched only the category noun in the ask is a topical answer: a knowledge
   entry that matched on two signals, or on one long phrase, answers more specifically and wins.
2. A bare ask after a problem with the user's own thing ("My shoes smell bad. Any ideas?") wants
   a fix, not kinds of the thing; a cue that it needs replacing still gets the list.
3. A list ends with the topic's follow-up question, unless it already invites a reply or the
   question offers a choice the user already made.
"""

import unittest

from pybot import Bot
from pybot.core import bot as core_bot
from pybot.core.types import Context
from pybot.modules import examples
from pybot.modules.examples import MODULE, SCORE_CONTEXT, SCORE_FOCUS
from pybot.understanding.normalize import make_turn

# Knowledge scores: 0.45 base, +0.1 per extra trigger or `also` group, +0.02 per phrase word.
TWO_SIGNALS = 0.57
ONE_SHORT_PHRASE = 0.51

OWN_PROBLEMS = [
    "My shoes smell really bad. Any ideas?",
    "My coffee always tastes bitter. Any suggestions?",
    "My sneakers are dirty. Any suggestions?",
    "My bread always comes out dense. Any ideas?",
    "My sweaters keep getting pills. Any ideas?",
    "My jeans are too tight after washing. Any ideas?",
    "Our sofa has a weird smell. Any suggestions?",
]

STILL_LISTS = [
    ("My old rain jacket finally died. What are some good options?", "fashion.jackets"),
    ("My running shoes are worn out. What are some good options?", "fashion.athletic_shoes"),
    ("My jeans don't fit anymore. Any ideas?", "fashion.jeans"),
    ("My family loves board games. Any suggestions?", "ent.board_games"),
    ("My favorite cookies are chocolate chip. Any other suggestions?", "food.cookies"),
    ("I'm looking for a new herbal tea to try. What are some popular options?", "food.herbal_teas"),
]


class FocusListScoreTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        core_bot.warm()

    def test_focus_list_sits_between_one_and_two_signal_entries(self):
        self.assertGreater(SCORE_FOCUS, ONE_SHORT_PHRASE)
        self.assertLess(SCORE_FOCUS + 0.04, TWO_SIGNALS)  # even with two `also` groups

    def test_bare_ask_list_keeps_its_higher_score(self):
        self.assertGreater(SCORE_CONTEXT, SCORE_FOCUS)

    def test_specific_entry_beats_category_list(self):
        for msg in ("What are some popular cakes for a birthday?",
                    "What are some popular Spanish dishes I should try?"):
            with self.subTest(msg=msg):
                self.assertIsNotNone(MODULE.match(make_turn(msg)))
                self.assertNotEqual(Bot(seed=3).respond(msg).module, "examples")

    def test_list_still_answers_when_nothing_specific_matches(self):
        for msg in ("What are the main types of motorcycles?",
                    "What are some easy houseplants for beginners?"):
            with self.subTest(msg=msg):
                self.assertEqual(Bot(seed=3).respond(msg).module, "examples")


class FollowUpTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        core_bot.warm()

    def respond(self, msg):
        return Bot(seed=3).respond(msg)

    def test_list_ends_with_one_topic_question(self):
        for msg in ("What are some fun board games for a group of friends?",
                    "What are some popular dog breeds?",
                    "What are the main types of motorcycles?"):
            with self.subTest(msg=msg):
                c = self.respond(msg)
                self.assertEqual(c.module, "examples")
                self.assertTrue(c.text.endswith("?"))
                self.assertEqual(c.text.count("?"), 1)

    def test_no_question_after_an_invitation(self):
        c = self.respond("Can you recommend some good books?")
        self.assertEqual(c.module, "examples")
        self.assertIn("Tell me", c.text)
        self.assertNotIn("?", c.text)

    def test_no_question_offering_what_the_user_said(self):
        c = self.respond("I want a creative hobby. What are some popular ones?")
        self.assertEqual(c.module, "examples")
        self.assertNotIn("?", c.text)

    def test_choice_options(self):
        found = lambda ask: {a or b for a, b in examples._OPTION.findall(ask.lower())} - examples.GENERIC
        self.assertEqual(found("Do you want something creative, active or relaxing?"),
                         {"creative", "active", "relaxing"})
        self.assertNotIn("pet", found("How old is your pet, and any tummy trouble or allergies?"))

    def test_follow_up_respects_length_limit(self):
        turn = make_turn("What are some popular dog breeds?")
        long_answer = "x" * (examples.FOLLOW_UP_LIMIT - 10)
        self.assertEqual(examples._follow_up(turn, Context(1, {}, []), MODULE.match(turn)[0], long_answer),
                         long_answer)


class OwnProblemTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        core_bot.warm()

    def test_problem_with_own_thing_gets_no_list(self):
        for msg in OWN_PROBLEMS:
            with self.subTest(msg=msg):
                self.assertIsNone(MODULE.match(make_turn(msg)))

    def test_replacement_or_preference_still_gets_list(self):
        for msg, row_id in STILL_LISTS:
            with self.subTest(msg=msg):
                found = MODULE.match(make_turn(msg))
                self.assertIsNotNone(found)
                self.assertEqual(found[0].id, row_id)


if __name__ == "__main__":
    unittest.main()
