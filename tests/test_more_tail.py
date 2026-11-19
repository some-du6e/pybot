"""More texts for the fallback topics asks for more land on (knowledge/more/topics_tail.py), an
entry's parent topic lending its more text, and a bare ask getting more of the last answer
(memory/more.py, #917 round 2). Wordings here are invented."""

import unittest

from pybot.core import registry
from pybot.core.bot import Bot
from pybot.knowledge.more import topics_tail
from pybot.memory import more


class TextsTest(unittest.TestCase):
    def test_keys_are_topic_ids_and_lengths_fit(self):
        ids = set()
        for mod in registry.data_modules("pybot.topics"):
            ids.update(t["id"] for t in getattr(mod, "TOPICS", ()))
        for note, text in topics_tail.MORE.items():
            self.assertIn(note, ids)
            self.assertTrue(150 <= len(text) <= 400, note)


class ParentTopicTest(unittest.TestCase):
    def test_entry_under_a_topic(self):
        self.assertEqual(more._parent_topic("home.pests.ants"), "home.pests")
        self.assertEqual(more._parent_topic("knowledge|home.pests.ants"), "home.pests")

    def test_no_parent(self):
        self.assertEqual(more._parent_topic("home.pests"), "")
        self.assertEqual(more._parent_topic("glossary.it:food chain"), "")
        self.assertEqual(more._parent_topic(""), "")


class ConversationTest(unittest.TestCase):
    def _more(self, first_ask, ask, note):
        bot = Bot(seed=5)
        first = bot.reply(first_ask)
        second = bot.reply(ask)
        self.assertIn(second, more.more_texts(note), second)
        self.assertFalse(more.repeats(second, [first]))

    def test_bare_ask_after_a_pest_answer_stays_on_pests(self):
        # "kitchen" in the first message must not turn "any other ideas?" into kitchen upgrades.
        self._more("There are ants all over my kitchen counter. What should I do?", "Any other ideas?",
                   "home.pests")

    def test_interview_and_heat(self):
        self._more("I've got a job interview at a bank next week. How do I get ready?",
                   "Anything else I should do?", "work.interview")
        self._more("Our apartment gets so hot in August. How can we cool it down without air conditioning?",
                   "What else can I do?", "home.keep_cool")

    def test_subject_named_by_the_more_text_not_the_tip(self):
        self._more("My daughter is learning about food chains at school. Can you explain them?",
                   "Are there any other terms she should know?", "school.food_chain")

    def test_not_an_ask_for_more(self):
        bot = Bot(seed=5)
        bot.reply("There are ants all over my kitchen counter. What should I do?")
        self.assertNotIn(bot.reply("No other questions, thanks!"), more.more_texts("home.pests"))


if __name__ == "__main__":
    unittest.main()
