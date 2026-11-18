"""Follow-ups read with the earlier message as context (pybot/memory/followup.py).

The Bot runs with a few stub modules in place of the registry, so these tests check the
layer's choices without loading every module and knowledge file."""

import unittest
from unittest import mock

from pybot.core import router
from pybot.core.bot import Bot
from pybot.core.types import Candidate, Context
from pybot.memory import followup
from pybot.modules.conversation import MODULE
from pybot.understanding.normalize import make_turn

BARE = "Could you tell me a bit more about what you're looking for?"


class Stub(object):
    """Proposes each (words, text, score, note) whose words are all in the message."""
    priority = 0

    def __init__(self, name, rules):
        self.name = name
        self.rules = rules

    def propose(self, turn, ctx):
        return [Candidate(text, score, self.name, note)
                for words, text, score, note in self.rules if set(words) <= turn.wordset]


PETS = Stub("pets", [
    (("rabbit", "feed"), "Rabbits eat mostly grass hay, plus a handful of leafy greens.", 0.7, "pets.rabbit.food"),
    (("rabbit", "anxiety"), "A rabbit that hides may be stressed: give it a quiet hideout.", 0.65, "pets.rabbit.stress"),
    (("rabbit",), "Rabbits are social and need room to hop every day.", 0.6, "pets.rabbit.care"),
])
LAPTOPS = Stub("laptops", [
    (("laptop", "reliable"), "Lenovo ThinkPad and Apple laptops lead owner reliability surveys.", 0.7, "tech.laptop.reliable"),
    (("laptop",), "For college, a light laptop with all-day battery matters most.", 0.8, "tech.laptop.student"),
])
CARS = Stub("cars", [
    (("reliable",), "Toyota and Honda top car reliability rankings.", 0.69, "transport.car.reliable"),
])
TALL = Stub("tall", [
    (("pattern", "number"), "Look for tall ranges at Gap and ASOS.", 0.5, "fashion.fit.tall"),
])
HOBBY = Stub("hobbies", [
    (("painting",), "Start with a small set of acrylics, two brushes and cheap canvas boards.", 0.68, "hobby.painting.start"),
])
WORK = Stub("work", [
    (("lunch", "break"), "Take a short walk, stretch, or read a few pages of a book.", 0.8, "work.break.ideas"),
    (("lunch",), "Pack leftovers or a big salad so lunch is quick to grab.", 0.75, "work.lunch.food"),
])
RUNNING = Stub("sports", [
    (("running", "shoes"), "Get fitted for running shoes at a specialist store.", 0.82, "fitness.running.shoes"),
    (("running",), "Run three times a week and add a minute each week.", 0.8, "fitness.running.start"),
])
SHOES = Stub("fashion", [
    (("shoes",), "White sneakers and loafers go with most outfits.", 0.6, "fashion.shoes"),
])
STRESS = Stub("fallback", [
    (("anxiety",), "Try slow breathing and a short walk outside.", 0.05, "health.stress"),
    ((), BARE, 0.01, ""),
])


def play(*messages):
    mods = [PETS, LAPTOPS, CARS, TALL, HOBBY, WORK, RUNNING, SHOES, STRESS, MODULE]
    with mock.patch.object(router, "modules_for", lambda turn: mods):
        b = Bot(0)
        return [b.respond(m) for m in messages]


class ContextualReplies(unittest.TestCase):

    def test_vague_follow_up_takes_the_earlier_topic(self):
        r = play("I just adopted a rabbit!", "What should I feed it?")
        self.assertEqual(r[1].module, "conversation")
        self.assertIn("hay", r[1].text)

    def test_confident_answer_from_a_new_area_gives_way(self):
        r = play("I'm shopping for a new laptop for college.", "Which brands are the most reliable?")
        self.assertIn("ThinkPad", r[1].text)

    def test_fallback_from_a_new_area_gives_way(self):
        r = play("My rabbit hides all day.", "Could it be anxiety?")
        self.assertIn("rabbit", r[1].text.lower())

    def test_no_repeat_of_an_earlier_reply(self):
        r = play("What should I feed my rabbit?", "What should I feed it?")
        self.assertNotEqual(r[0].text, r[1].text)
        self.assertNotEqual(r[1].text, BARE)


class LeftAlone(unittest.TestCase):

    def test_first_turn_gets_nothing(self):
        for m in ("Which one is the biggest?", "What should I feed it?", "Is it safe?"):
            self.assertEqual(MODULE.propose(make_turn(m), Context(0, {}, [])), [])

    def test_answer_in_the_conversation_area_stays(self):
        r = play("I just adopted a rabbit!", "What should a rabbit eat? What do I feed it?")
        self.assertEqual(r[1].module, "pets")

    def test_no_reply_that_shares_nothing_with_the_talk(self):
        r = play("What number comes after 2, 4, 6, 8 in that order?", "And in the pattern 1, 2, 4? What is next?")
        self.assertEqual(r[1].text, BARE)

    def test_thanks_and_statements_left_alone(self):
        for m in ("Thanks, that helps!", "Okay, I'll give that a try."):
            self.assertEqual(play("I just adopted a rabbit!", m)[1].text, BARE)

    def test_context_keeps_the_first_message(self):
        history = [("Any tips for camping in the mountains?", "a"), ("Which tent should I buy?", "b")]
        self.assertIn("camping", followup.context_text(history))
        self.assertIn("tent", followup.context_text(history))
        self.assertEqual(followup.context_text(history[:1]), history[0][0])

    def test_answer_on_the_new_subject_stays(self):
        # The contextual reading answers the lunch break again; the plain one names painting.
        for ask in ("I'd love to try painting. Any tips for a beginner?",
                    "That sounds fun, I might take up painting. Where do I start?"):
            r = play("What can I do on my lunch break?", ask)
            self.assertIn("acrylics", r[1].text, ask)

    def test_same_subject_in_both_takes_the_context(self):
        r = play("I want to start running.", "What shoes should I get?")
        self.assertIn("running shoes", r[1].text)

    def test_reactions_are_not_new_words(self):
        history = [("What can I do on my lunch break?", "Take a short walk.")]
        plain = Candidate("Sounds like fun: start with acrylics.", 0.6, "hobbies", "hobby.painting.start")
        other = Candidate("Pack leftovers for lunch.", 0.75, "work", "work.lunch.food")
        self.assertFalse(followup._drops_new(plain, other, "That sounds fun, thanks!", history))
        self.assertTrue(followup._drops_new(plain, other, "That sounds fun. What about painting?", history))

    def test_third_turn_reads_with_the_first(self):
        r = play("I just adopted a rabbit!", "Is it okay to keep one indoors?", "What should I feed it?")
        self.assertIn("hay", r[2].text)


class Relay(object):
    """Runs every other module on the message again, the way relayed_ask runs them on its
    rewrite, and offers their answers a little lower."""
    name = "relay"
    priority = 0

    def propose(self, turn, ctx):
        sub = Context(ctx.seed, ctx.memory, ctx.history)
        return [Candidate(c.text, c.score - 0.01, self.name, c.note)
                for m in router.modules_for(turn) if m.name != self.name
                for c in m.propose(turn, sub) or ()]


class Nesting(unittest.TestCase):

    def test_a_module_that_runs_every_module_does_not_loop(self):
        # conversation -> relay -> conversation -> relay ... recursed until the stack ran out.
        mods = [PETS, LAPTOPS, CARS, TALL, STRESS, Relay(), MODULE]
        with mock.patch.object(router, "modules_for", lambda turn: mods):
            b = Bot(0)
            b.respond("I just got a rabbit and I'm wondering how to care for it.")
            r = b.respond("I was wondering, what should I feed it?")
        self.assertIn("hay", r.text)
        self.assertEqual(followup._busy, [])


if __name__ == "__main__":
    unittest.main()
