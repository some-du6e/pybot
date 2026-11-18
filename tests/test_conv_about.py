"""Bare "What about X?" follow-ups (task #813): pybot/understanding/about.py rewrites them as the
previous ask about X, and pybot/modules/conv_about.py lets the other modules answer that. The
module is tested on a stub router, so this file never loads the whole bot."""

import unittest

from pybot.core import router
from pybot.core.types import Candidate, Context
from pybot.modules.conv_about import MODULE
from pybot.understanding import about
from pybot.understanding.normalize import make_turn


def hist(*msgs):
    return [(m, "Here is an answer.") for m in msgs]


class ResolveTest(unittest.TestCase):
    def check(self, history, msg, want, absent=""):
        out = about.resolve(msg, hist(*history))
        self.assertIn(want, out, (msg, out))
        for w in absent.split():
            self.assertNotIn(w, out.split(), (msg, out))

    def test_x_takes_the_place_of_the_subject(self):
        self.check(["What does a red rose symbolize?"], "What about a yellow rose?",
                   "what does a yellow rose symbolize", "red")
        self.check(["What is an offside penalty in soccer?"], "Okay. What about a handball?",
                   "what is a handball", "offside")
        self.check(["Which camera should I buy for bird photography?"], "What about lenses?",
                   "which lenses should i buy for bird photography")

    def test_head_noun_before_its_preposition(self):
        self.check(["What kind of plant is good for a dark bathroom?"], "Nice. What about ferns?",
                   "what kind of ferns is good for a dark bathroom")

    def test_object_of_a_predicate(self):
        self.check(["Do toddlers often get scared of thunder?"], "What about fireworks?",
                   "do toddlers often get scared of fireworks")
        self.check(["What's the most important thing to check for when renting a flat?"],
                   "What about the deposit?", "check for the deposit")

    def test_qualifier_replaces_its_own_phrase(self):
        self.check(["What are good running shoes for men?"], "What about for women?",
                   "running shoes for women", "men")
        self.check(["How long should I boil an egg?"], "How about for a soft yolk?",
                   "boil an egg for a soft yolk")

    def test_quality_keeps_the_subject(self):
        self.check(["Can you recommend some vegan cookbooks?"], "What about cheaper options?",
                   "cheaper vegan cookbooks")
        self.check(["What are some easy weeknight dinners?"], "Thanks! How about something a bit lighter?",
                   "lighter easy weeknight dinners")

    def test_relation_noun_takes_x_as_its_object(self):
        self.check(["What are some healthy swaps for my favorite snacks?"], "What about soda?",
                   "healthy swaps for my soda", "snacks")
        self.check(["Can you suggest some low-carb substitutes?"], "What about rice?",
                   "low carb substitutes for rice")

    def test_bare_tips_ask_takes_x(self):
        self.check(["I'm decluttering my garage. Do you have any tips?"],
                   "What about old paint cans? I have dozens.",
                   "I'm decluttering my garage. I have dozens. do you have any tips for old paint cans ?")

    def test_ask_that_names_nothing_keeps_the_context(self):
        self.check(["I just adopted a rabbit and I don't know where to begin."], "What about toys?",
                   "I just adopted a rabbit and I don't know where to begin. what about toys ?")

    def test_chains_through_an_earlier_what_about(self):
        out = about.resolve("And what about the belt?", hist(
            "I need to know what shoes to wear with navy chinos.", "What about socks?"))
        self.assertIn("what belt to wear with navy chinos", out)

    def test_left_alone(self):
        h = hist("What are some good board games for two players?")
        for msg in ("What about you?", "How about we play one tonight?", "What about it?",
                    "What about now?", "What about chess? Is it hard to learn?",
                    "What about strategy games - which ones are quick?",
                    "I read a book about chess.", "What are they about?"):
            self.assertEqual(about.resolve(msg, h), "", msg)

    def test_that_in_a_second_question_is_x(self):
        self.assertEqual(about.resolve("Okay. What about walnuts? Should I add those?",
                                       hist("Which flour works best for banana bread?")), "")
        self.assertEqual(about.resolve("What about walnuts? Should I toast them first?",
                                       hist("Which flour works best for banana bread?")), "")
        self.check(["I'm baking banana bread tonight. Which flour works best?"],
                   "Okay. What about cinnamon? Should I add that too?",
                   "I'm baking banana bread tonight. should i add cinnamon too ?")
        self.check(["What does a cell membrane do?"], "What about the nucleus? How does that work?",
                   "how does the nucleus work ?")
        self.check(["I want to cut my energy bill."], "What about insulation? Is that worth it?",
                   "I want to cut my energy bill. is insulation worth it ?")

    def test_that_of_a_relative_clause_is_left_alone(self):
        h = hist("What should I serve with roast lamb?")
        self.assertEqual(about.resolve("What about herbs? Are there any herbs that go well with it?", h), "")
        self.assertEqual(about.resolve("What about wine? Is there a wine that suits lamb?", h), "")

    def test_first_turn_never_changes(self):
        self.assertEqual(about.resolve("What about the color green?", []), "")


class _Echo(object):
    name = "echo"

    def propose(self, turn, ctx):
        return [Candidate(turn.text, 0.5), Candidate("Here is an answer.", 0.6),
                Candidate("Pack light and book early.", 0.7)]


class ModuleTest(unittest.TestCase):
    def setUp(self):
        self.real = router.modules_for
        router.modules_for = lambda turn: [_Echo(), MODULE]

    def tearDown(self):
        router.modules_for = self.real

    def test_answers_the_rewritten_turn_and_drops_repeats(self):
        ctx = Context(1, {}, hist("What does a red rose symbolize?"))
        found = MODULE.propose(make_turn("What about a white rose?"), ctx)
        self.assertEqual(len(found), 1)
        self.assertIn("white rose symbolize", found[0].text)
        self.assertAlmostEqual(found[0].score, 0.55)
        self.assertEqual(found[0].module, "echo")

    def test_plain_reply_that_names_x_and_the_topic_stays(self):
        class Plain(object):
            name = "plain"

            def propose(self, turn, ctx):
                return [Candidate("Terriers dig for fun, so give them a sandbox to dig in.", 0.7)]

        router.modules_for = lambda turn: [Plain(), MODULE]
        ctx = Context(1, {}, hist("Why does my dog dig holes in the garden?"))
        self.assertEqual(MODULE.propose(make_turn("What about terriers?"), ctx), [])

    def test_first_turn_and_untouched_turns_give_nothing(self):
        self.assertEqual(MODULE.propose(make_turn("What about a white rose?"), Context(1, {}, [])), [])
        ctx = Context(1, {}, hist("What does a red rose symbolize?"))
        self.assertEqual(MODULE.propose(make_turn("How about you?"), ctx), [])


if __name__ == "__main__":
    unittest.main()
