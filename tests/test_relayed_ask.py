import unittest

from pybot.core import router
from pybot.core.types import Candidate, Context
from pybot.modules import relayed_ask
from pybot.modules.relayed_ask import question, rewrite
from pybot.understanding.normalize import make_turn


class Question(unittest.TestCase):
    """A framed clause in statement order becomes a direct question."""

    def test_do_support(self):
        for clause, q in (("why owls hunt at night", "why do owls hunt at night"),
                          ("why the sun rises in the east", "why does the sun rise in the east"),
                          ("how a submarine actually stays underwater", "how does a submarine actually stay underwater"),
                          ("which year the titanic sank", "which year did the titanic sink"),
                          ("how much water a camel drinks", "how much water does a camel drink"),
                          ("what owls eat", "what do owls eat")):
            self.assertEqual(question(clause), q)

    def test_auxiliary_moves_to_the_front(self):
        for clause, q in (("how deep the mariana trench is", "how deep is the mariana trench"),
                          ("why we can not tickle ourselves", "why can we not tickle ourselves"),
                          ("what a light year is", "what is a light year"),
                          ("if penguins can fly", "can penguins fly"),
                          ("whether a tomato counts as a fruit", "does a tomato count as a fruit"),
                          ("how far away the nearest star is", "how far away is the nearest star")):
            self.assertEqual(question(clause), q)

    def test_question_order_stays(self):
        for clause in ("which planet has the most moons", "who painted the mona lisa",
                       "what makes popcorn pop", "what animals live in the arctic", "why is the sea salty"):
            self.assertEqual(question(clause), clause)

    def test_asks_about_the_asker_stay_put(self):
        self.assertIsNone(question("why i always get hiccups"))
        self.assertIsNone(question("why he has to eat broccoli", relayed=True))
        self.assertIsNone(question("if we could get a puppy", relayed=True))
        self.assertIsNone(question("what to cook tonight"))


class Rewrite(unittest.TestCase):
    def rw(self, msg):
        return rewrite(make_turn(msg))

    def test_relayed_frames(self):
        self.assertEqual(self.rw("My niece asked me why owls hunt at night and I had no clue. Can you explain it?"),
                         "why do owls hunt at night ?")
        self.assertEqual(self.rw("Our teacher asked us today which planet has the most moons."),
                         "which planet has the most moons ?")
        self.assertEqual(self.rw("His science worksheet asks how deep the Mariana Trench is."),
                         "how deep is the mariana trench ?")

    def test_context_stays_and_the_question_goes_last(self):
        self.assertEqual(self.rw("We were at the zoo. My grandson asked how much water a camel drinks. Is it a lot?"),
                         "we were at the zoo . is it a lot ? how much water does a camel drink ?")

    def test_self_frames(self):
        self.assertEqual(self.rw("I've always wondered why the sun rises in the east."),
                         "why does the sun rise in the east ?")
        self.assertEqual(self.rw("Do you know if penguins can fly?"), "can penguins fly ?")

    def test_arguments(self):
        self.assertEqual(self.rw("My roommates were arguing about whether peanuts are nuts."), "are peanuts nuts ?")
        self.assertEqual(self.rw("We were debating whether a whale is a fish."), "is a whale a fish ?")

    def test_no_frame(self):
        for msg in ("My son asked me to drive him to practice.", "Why do owls hunt at night?",
                    "My boss asked me if I could work on Saturday.", "I don't know what to do about my neighbor."):
            self.assertIsNone(self.rw(msg), msg)


class Propose(unittest.TestCase):
    """The rewrite goes to the other modules, never back to this one (a stub router keeps it fast)."""

    def run_with(self, msg, score):
        class Owls(object):
            name = "owls"

            def propose(self, turn, ctx):
                if turn.has("why do owls hunt at night"):
                    return [Candidate("Owls hunt at night to catch mice and voles.", score, "", "owls.night")]
                return []

        saved = router.modules_for
        router.modules_for = lambda turn: [relayed_ask.MODULE, Owls()]
        try:
            return relayed_ask.MODULE.propose(make_turn(msg), Context(0, {}, []))
        finally:
            router.modules_for = saved

    def test_answer_offered_a_little_below_its_score(self):
        out = self.run_with("My niece asked me why owls hunt at night and I blanked.", 0.7)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0].module, "relayed_ask")
        self.assertEqual(out[0].note, "owls|owls.night")
        self.assertAlmostEqual(out[0].score, 0.68)

    def test_weak_answers_stay_out(self):
        self.assertEqual(self.run_with("Do you know why owls hunt at night?", 0.02), [])

    def test_topic_fallback_beats_one_picked_from_the_frame(self):
        out = self.run_with("My students asked me why owls hunt at night.", 0.05)
        self.assertAlmostEqual(out[0].score, 0.06)

    def test_unframed_message_is_left_alone(self):
        self.assertEqual(self.run_with("Why do owls hunt at night?", 0.7), [])


if __name__ == "__main__":
    unittest.main()
