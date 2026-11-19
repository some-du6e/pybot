"""Asks for more ("Any other ideas?", "What else can I do?") get something not said yet
(pybot/memory/more.py, called from pybot/memory/followup.py).

The Bot runs with stub modules in place of the registry and a stub knowledge ranking, so these
tests check the choices without loading every module and knowledge file."""

import unittest
from unittest import mock

from pybot.core import router
from pybot.core.bot import Bot
from pybot.core.types import Candidate
from pybot.memory import more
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


class Entry(object):
    def __init__(self, id, words, text):
        self.id, self.words, self.text = id, words, text


class StubKB(object):
    """The knowledge ranking: every entry whose words are all in the message, in list order."""

    def __init__(self, entries):
        self.entries = entries

    def ranked(self, turn):
        return [((True, 0.5 - 0.01 * i, 1, -1, e.id), e)
                for i, e in enumerate(self.entries) if set(e.words) <= turn.wordset]

    def answer(self, e, score, turn, ctx):
        return Candidate(e.text, score, "knowledge", e.id)


ALARMS = "Test your smoke alarms every month and keep a fire extinguisher in the kitchen."
ESCAPE = "Plan two ways out of every room and agree on a meeting spot outside the house."
HOME = Stub("home", [
    (("fire",), ALARMS, 0.7, "home.safety.alarms"),
    (("fire", "safe"), ESCAPE, 0.6, "home.safety.escape"),
])
SNACKS = "Good snacks are apple slices with peanut butter, a handful of almonds and Greek yogurt with berries."
AGAIN = "Healthy snacks: apple slices with peanut butter, almonds, and Greek yogurt with fresh berries."
TRAIL = "For snacks on the go, pack trail mix, dried fruit or fruit leather and a cheese stick."
FOOD = Stub("food", [
    (("snack",), SNACKS, 0.7, "food.snacks.ideas"),
    (("snack", "other"), AGAIN, 0.5, "food.snacks.healthy"),
])
TEETH = "Brush your cat's teeth a few times a week with a pet toothpaste."
COAT = "Brush a long-haired cat every day so its coat does not mat."
PETS = Stub("pets", [
    (("cat", "teeth"), TEETH, 0.7, "pets.cat.teeth"),
    (("cat",), COAT, 0.5, "pets.cat.grooming"),
])
FALLBACK = Stub("fallback", [((), BARE, 0.01, "")])
KB = StubKB([Entry("food.snacks.portable", ("snack",), TRAIL)])
TOMATO = "Grow tomatoes in a pot of at least 20 liters in full sun, and water deeply whenever the top of the soil is dry."
TOMATO_MORE = "Pinch out the side shoots, tie the main stem to a stake as it grows, and feed with a potash fertilizer once flowers appear."
SHED = "Paint a wooden shed every few years with an exterior wood stain to keep out rot."
SHED_MORE = "Lift the shed off the ground on blocks and clear leaves from the roof so water drains away."
ROSES = "Feed roses in spring with a rose fertilizer and water them at the base, not on the leaves."
GARDEN = Stub("garden", [
    (("tomato",), TOMATO, 0.7, "garden.tomatoes"),
    (("shed",), SHED, 0.7, "wrapped|garden.shed"),
    (("rose",), ROSES, 0.7, "garden.roses"),
])
TABLE = {"": [], "garden.tomatoes": [TOMATO_MORE], "garden.shed": [SHED_MORE]}


def play(*messages):
    mods = [HOME, FOOD, PETS, GARDEN, FALLBACK, MODULE]
    with mock.patch.object(router, "modules_for", lambda turn: mods), mock.patch.object(more, "_KB", KB), \
            mock.patch.dict(more._TABLE, TABLE, clear=True):
        b = Bot(0)
        return [b.respond(m) for m in messages]


class WantsMore(unittest.TestCase):

    def test_asks_for_more(self):
        for m in ("Any other ideas?", "What else can I do to stay safe?", "Is there anything else I should consider?",
                  "Do you have any more tips?", "Are there other options besides those?",
                  "That sounds good. Do you have any other suggestions for a picky eater?",
                  "Okay, I'll try that. Are there any other ways to keep him busy?"):
            self.assertTrue(more.wants_more(make_turn(m)), m)

    def test_not_asks_for_more(self):
        for m in ("No, nothing else, thanks.", "That's all I needed.", "Can we talk about something else?",
                  "Do you have any other questions for me?", "What is the capital of France?",
                  "I don't need anything else.", "One more thing - how often should I rest between runs?",
                  "So, adaptations help animals live in different places?",
                  "Okay. Another thing, how do I clean the filter?"):
            self.assertFalse(more.wants_more(make_turn(m)), m)

    def test_words_of_the_ask(self):
        self.assertEqual(more.asked(make_turn("Great, thanks. Is there anything else I can do?")), frozenset())
        self.assertEqual(more.asked(make_turn("Got it. Any other tips you can share for appliance shopping in general?")),
                         frozenset(["appli", "shopp"]))

    def test_subject_of_the_ask(self):
        self.assertEqual(more.subject(make_turn("Any other ideas?")), frozenset())
        self.assertEqual(more.subject(make_turn("Is there anything else I should bring?")), frozenset())
        want = more.subject(make_turn("Are there any other ways to support her dental health?"))
        self.assertTrue(more.names(Candidate(TEETH, 0.5, "pets", "pets.cat.dental"), want))
        self.assertFalse(more.names(Candidate(COAT, 0.5, "pets", "pets.cat.grooming"), want))

    def test_repeats_in_other_words(self):
        self.assertTrue(more.repeats(AGAIN, [SNACKS]))
        self.assertFalse(more.repeats(TRAIL, [SNACKS]))


class FreshReplies(unittest.TestCase):

    def test_what_else_gets_the_unused_tip(self):
        r = play("How do I keep my home safe from a fire?", "What else can I do to stay safe?")
        self.assertEqual(r[0].text, ALARMS)
        self.assertEqual(r[1].text, ESCAPE)

    def test_a_near_repeat_gives_way_to_an_unused_entry(self):
        r = play("I need a healthy snack idea.", "Do you have any other snack options?")
        self.assertEqual(r[0].text, SNACKS)
        self.assertEqual(r[1].text, TRAIL)


class MoreTexts(unittest.TestCase):

    def test_the_only_entry_gives_its_more_text(self):
        r = play("How do I grow a tomato on my balcony?", "Thanks! Do you have any other tips?")
        self.assertEqual(r[1].text, TOMATO_MORE)

    def test_more_text_follows_a_wrapped_note(self):
        r = play("My garden shed is getting old.", "What else can I do to look after it?")
        self.assertEqual(r[1].text, SHED_MORE)

    def test_more_text_is_given_once(self):
        r = play("How do I grow a tomato on my balcony?", "Any other ideas?", "Anything else?")
        self.assertEqual(r[1].text, TOMATO_MORE)
        self.assertEqual(r[2].text, BARE)

    def test_a_more_text_from_the_same_area_that_shares_the_talk(self):
        r = play("My rose bush looks weak. Should I feed and stake my garden plants?", "Any other ideas?")
        self.assertEqual(r[0].text, ROSES)
        self.assertEqual(r[1].text, TOMATO_MORE)   # garden.*, shares "feed" and "stake"
        r = play("My rose bush looks weak.", "Any other ideas?")
        self.assertEqual(r[1].text, BARE)          # shares nothing with the user's words

    def test_no_more_text_for_an_ask_on_a_new_topic(self):
        r = play("How do I grow a tomato on my balcony?", "Are there any other tips for buying patio furniture?")
        self.assertNotEqual(r[1].text, TOMATO_MORE)
        r = play("How do I grow a tomato on my balcony?", "Okay. Do you have any other tomato tips?")
        self.assertEqual(r[1].text, TOMATO_MORE)

    def test_no_more_text_without_an_ask_for_more(self):
        r = play("How do I grow a tomato on my balcony?", "How long until they ripen?")
        self.assertNotEqual(r[1].text, TOMATO_MORE)

    def test_tables_are_short_texts(self):
        from pybot.core import registry
        for mod in registry.data_modules("pybot.knowledge.more"):
            for note, value in getattr(mod, "MORE", {}).items():
                for text in ([value] if isinstance(value, str) else value):
                    self.assertTrue(note and 100 <= len(text) <= 450, (mod.__name__, note, len(text)))


class LeftAlone(unittest.TestCase):

    def test_no_more_when_nothing_is_new(self):
        r = play("My cat needs grooming help.", "Any other tips?")
        self.assertEqual(r[1].text, BARE)

    def test_done_and_first_turns(self):
        self.assertEqual(play("I need a healthy snack idea.", "No, nothing else, thanks.")[1].text, BARE)
        self.assertEqual(play("Any other ideas?")[0].text, BARE)


if __name__ == "__main__":
    unittest.main()
