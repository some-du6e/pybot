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


class SecondAskTest(unittest.TestCase):
    """"What about X? <a question of its own>" (task #849): about.second puts X in the question
    and the earlier context sentences in front."""

    def check(self, history, msg, want):
        found = about.second(msg, hist(*history))
        self.assertTrue(found, msg)
        self.assertIn(want, found[0], (msg, found[0]))

    def test_x_joins_the_question_after_the_context(self):
        self.check(["I'm shopping for a new oven. Which brands are reliable?"],
                   "Thanks. What about microwaves? Are there any features I should look for?",
                   "I'm shopping for a new oven. are there any features i should look for microwaves ?")
        self.check(["My grandmother is moving into a smaller flat."],
                   "What about the piano? Is there a safe way to move a heavy instrument?",
                   "moving into a smaller flat. is there a safe way to move a heavy instrument for the piano ?")

    def test_question_that_names_x_stays_as_asked(self):
        self.check(["I'm going camping in the desert next week. What should I pack?"],
                   "Okay. What about blankets? What kind of blanket stays warmest at night?",
                   "I'm going camping in the desert next week. what kind of blanket stays warmest at night ?")

    def test_x_takes_the_place_of_ones_then_there_and_he(self):
        self.check(["I need new hiking boots."], "What about sneakers? Which ones last the longest?",
                   "which sneakers last the longest ?")
        self.assertIsNone(about.second("What about when I'm traveling? How can I keep them watered then?",
                                       hist("I keep killing my houseplants.")))
        self.check(["I keep killing my houseplants."],
                   "What about when I'm traveling? How do I keep the soil moist then?",
                   "how do i keep the soil moist when i")
        self.check(["We're spending a week in Portugal."],
                   "What about the beach towns? Are there good seafood restaurants there?",
                   "are there good seafood restaurants in the beach towns ?")
        self.check(["I'm reading about famous painters."], "What about Frida Kahlo? Where was she born?",
                   "where was frida kahlo born ?")

    def test_left_alone(self):
        h = hist("What are some good board games for two players?")
        for msg in ("What about chess? Is it hard to learn?", "What about chess? Should I try that?",
                    "What about you? How was your day?", "What about chess? Why?",
                    "What about chess? Is it fun? Is it long?", "Chess is fun. Any tips?"):
            self.assertIsNone(about.second(msg, h), msg)
        self.assertIsNone(about.second("What about chess? Is it hard to learn?", []))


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

    def test_second_question_is_answered_with_x_and_the_context(self):
        class Shop(object):
            name = "shop"

            def propose(self, turn, ctx):
                if "dryers" in turn.text and "washing machine" in turn.text:
                    return [Candidate("Heat pump dryers cost the least to run.", 0.6),
                            Candidate("Front loaders save water.", 0.7)]
                return [Candidate("Front loaders save water.", 0.5)]

        router.modules_for = lambda turn: [Shop(), MODULE]
        ctx = Context(1, {}, hist("I'm looking for a new washing machine."))
        found = MODULE.propose(make_turn("Thanks! What about dryers? Which kinds should I consider?"), ctx)
        self.assertEqual([c.text for c in found], ["Heat pump dryers cost the least to run."])
        self.assertAlmostEqual(found[0].score, 0.65)

    def test_second_question_keeps_a_plain_reply_that_answers_it(self):
        class Plain(object):
            name = "plain"

            def propose(self, turn, ctx):
                return [Candidate("Heat pump dryers cost more upfront but less to run.", 0.7)]

        router.modules_for = lambda turn: [Plain(), MODULE]
        ctx = Context(1, {}, hist("I'm looking for a new washing machine."))
        msg = "What about dryers? Are heat pump models expensive to run?"
        self.assertEqual(MODULE.propose(make_turn(msg), ctx), [])


if __name__ == "__main__":
    unittest.main()
