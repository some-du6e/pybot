"""Asks for more that land on a fallback topic get the topic's more text when its tip repeats
some of what was said (more._second, #917), and the more texts for advice topics are well formed
(pybot/knowledge/more/topics_advice.py)."""

import unittest

from pybot.core import registry
from pybot.core.bot import Bot
from pybot.core.types import Candidate
from pybot.knowledge.more import topics_advice, topics_advice2
from pybot.memory import more

TIP = ("Sibling fights are very normal between kids close in age. Stay calm, don't take sides, and "
       "help them name their feelings and solve the problem together.")
SAID = ("When siblings fight, give them time to cool off, then sit them down together and help "
        "each kid say what they feel before they agree on a fix.")


class SecondTest(unittest.TestCase):
    def test_tip_that_repeats_the_basics_gives_its_more_text(self):
        c = Candidate(TIP, 0.05, "fallback", "family.siblings")
        m = more._second(c, [SAID], frozenset())
        self.assertIsNotNone(m)
        self.assertIn(m.text, more.more_texts("family.siblings"))
        self.assertEqual(m.note, "family.siblings")

    def test_wrapped_topic_counts_by_its_id(self):
        c = Candidate(TIP, 1.0, "conversation", "family.siblings")
        self.assertIsNotNone(more._second(c, [SAID], frozenset()))

    def test_tip_on_a_side_not_said_is_kept(self):
        c = Candidate(TIP, 0.05, "fallback", "family.siblings")
        said = ["Pack a rain jacket, sunscreen and a refillable water bottle for the trip."]
        self.assertIsNone(more._second(c, said, frozenset()))

    def test_other_modules_keep_their_answer(self):
        c = Candidate(TIP, 0.8, "knowledge", "family.siblings.fighting")
        self.assertIsNone(more._second(c, [SAID], frozenset()))

    def test_topic_without_more_text(self):
        c = Candidate(TIP, 0.05, "fallback", "family.no_such_topic")
        self.assertIsNone(more._second(c, [SAID], frozenset()))


class TextsTest(unittest.TestCase):
    def test_keys_are_topic_ids_and_lengths_fit(self):
        ids = set()
        for mod in registry.data_modules("pybot.topics"):
            ids.update(t["id"] for t in getattr(mod, "TOPICS", ()))
        for note, text in list(topics_advice.MORE.items()) + list(topics_advice2.MORE.items()):
            self.assertIn(note, ids)
            self.assertTrue(150 <= len(text) <= 400, note)


class ConversationTest(unittest.TestCase):
    def test_grooming_ask_after_bath_answer_names_new_items(self):
        bot = Bot(seed=3)
        first = bot.reply("How often should I bathe my dog?")
        second = bot.reply("Any other grooming tips?")
        self.assertNotEqual(first, second)
        self.assertFalse(more.repeats(second, [first]))


if __name__ == "__main__":
    unittest.main()
