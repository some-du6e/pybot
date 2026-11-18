"""Pronoun follow-ups (task #707): pybot/understanding/coref.py rewrites "Is it free?" with what
the conversation is about, and pybot/modules/conv_coref.py lets the other modules answer that.
The module is tested on a stub router, so this file never loads the whole bot."""

import unittest

from pybot.core import router
from pybot.core.types import Candidate, Context
from pybot.modules.conv_coref import MODULE
from pybot.understanding import coref
from pybot.understanding.normalize import make_turn


def hist(*msgs):
    return [(m, "Here is an answer.") for m in msgs]


class ResolveTest(unittest.TestCase):
    def check(self, history, msg, words):
        out = coref.resolve(msg, history)
        for w in words.split():
            self.assertIn(w, out.split(), (msg, out))

    def test_it_takes_the_last_subject(self):
        self.check(hist("What's a good budgeting app for beginners?"), "Is it free?", "budgeting app")
        self.check(hist("What exactly is a heat pump?"), "How does it work in winter?", "heat pump")
        self.check(hist("Which sunscreen should I take hiking?"),
                   "That sounds great. How long does it last on the skin?", "sunscreen")

    def test_they_takes_a_plural(self):
        self.check(hist("How often should I water my tomato plants?"), "Do they need full sun?",
                   "tomato plants")
        self.check(hist("Can you suggest some easy board games for a family night?"),
                   "Okay, thanks. Are they good for young kids?", "board games")

    def test_they_prefers_people(self):
        self.check(hist("My grandparents are visiting next week. What can we do together?"),
                   "Do they like museums?", "grandparents")

    def test_chains_through_earlier_turns(self):
        self.check(hist("What exactly is a heat pump?", "Is it expensive to run?"),
                   "Does it work in cold climates?", "heat pump")

    def test_object_pronoun(self):
        self.check(hist("What's the best way to store fresh herbs?"),
                   "How long can I keep them in the fridge?", "herbs")

    def test_pair_and_question_in_same_message(self):
        self.check(hist("Should I pack wool or fleece for a ski trip?"),
                   "That makes sense. What's the difference between merino and cashmere? Are they both warm?",
                   "merino and cashmere")
        self.check(hist("What should my dog eat?"), "What about raw carrots? Are they healthy?", "carrots")

    def test_two_referents_are_left_alone(self):
        self.assertEqual(coref.resolve("Do they need them?", hist("What vitamins do parrots need?")), "")

    def test_first_turn_never_changes(self):
        self.assertEqual(coref.resolve("Is it free?", []), "")
        self.assertEqual(coref.resolve("Are they hard to grow?", []), "")

    def test_dummy_it_is_left_alone(self):
        h = hist("I'm visiting Seattle in March. What should I pack?")
        self.assertEqual(coref.resolve("Is it going to rain a lot?", h), "")
        self.assertEqual(coref.resolve("Is it safe to swim right after eating lunch?", h), "")
        self.assertEqual(coref.resolve("Is it okay if I bring only one jacket?", h), "")

    def test_question_with_its_own_referent(self):
        h = hist("How do I train a new puppy?")
        self.assertEqual(coref.resolve("My puppy chews my shoes, how do I stop it?", h), "")
        self.assertEqual(coref.resolve("My budget is tight. Is it under 500 dollars?",
                                       hist("What's a good laptop for college?")), "")

    def test_determiners_are_not_pronouns(self):
        h = hist("What are some good podcasts about history?")
        self.assertEqual(coref.resolve("Are those podcasts free?", h), "")

    def test_referent_already_named(self):
        h = hist("What are some fun movies out right now?")
        self.assertEqual(coref.resolve("Which of those is best for fans of action movies?", h), "")


class _Echo(object):
    name = "echo"

    def propose(self, turn, ctx):
        return [Candidate(turn.text, 0.5)]


class ModuleTest(unittest.TestCase):
    def setUp(self):
        self.real = router.modules_for
        router.modules_for = lambda turn: [_Echo(), MODULE]

    def tearDown(self):
        router.modules_for = self.real

    def test_answers_the_rewritten_turn_a_bit_higher(self):
        ctx = Context(1, {}, hist("What exactly is a heat pump?"))
        found = MODULE.propose(make_turn("Is it noisy?"), ctx)
        self.assertEqual(len(found), 1)
        self.assertIn("heat pump", found[0].text)
        self.assertAlmostEqual(found[0].score, 0.55)
        self.assertEqual(found[0].module, "echo")

    def test_first_turn_and_untouched_turns_give_nothing(self):
        self.assertEqual(MODULE.propose(make_turn("Is it noisy?"), Context(1, {}, [])), [])
        ctx = Context(1, {}, hist("What exactly is a heat pump?"))
        self.assertEqual(MODULE.propose(make_turn("Is it going to snow tonight?"), ctx), [])


if __name__ == "__main__":
    unittest.main()
