"""Asks where to find more about something, mid-conversation (pybot/modules/learn_more.py, task
#709): the reply names the sources of the subject's field, with the subject in front. Asks about
the subject itself, shop or service searches, and first turns are left alone."""

import unittest

from pybot.core.types import Context
from pybot.modules.learn_more import MODULE, asks, field, subject
from pybot.understanding.normalize import make_turn, normalize


def reply(history, msg):
    got = MODULE.propose(make_turn(msg), Context(3, {}, list(history)))
    return (got[0].text, got[0].note) if got else ("", "")


EARLIER = [("Tell me something interesting.", "Sure.")]


class AskTest(unittest.TestCase):
    def test_asks_where_to_look(self):
        for msg in ("Where could I read more about the Silk Road?",
                    "Is there a good place to find more information about it online?",
                    "How would I go about finding more info on lighthouses?",
                    "Do you know any websites that can help me learn more about sign language?",
                    "Any good documentaries where I could learn about the deep sea?",
                    "Do you know where I can find out more about that?",
                    "Can I get more information about the festival somewhere?",
                    "Are there any courses or books for learning more about pottery?"):
            self.assertTrue(asks(normalize(msg)), msg)

    def test_other_asks_are_not_where_to_look(self):
        for msg in ("I'd like to learn more about Saturn. How many rings does it have?",
                    "Can you tell me more about the gameplay?",
                    "Are there any websites for comparing hotel prices?",
                    "Where can I learn to ice skate?",
                    "Where can I find a good recipe for banana bread?",
                    "Any books you would recommend for a long flight?"):
            self.assertFalse(any(asks(normalize(s)) for s in msg.split(". ")), msg)


class SubjectTest(unittest.TestCase):
    def test_subject_as_written(self):
        self.assertEqual(subject("Where could I read more about the Silk Road?"), "the Silk Road")
        self.assertEqual(subject("Can I find more information about bridge design online?"), "bridge design")
        self.assertEqual(subject("Any websites with info on my cat's breed?"), "your cat's breed")
        self.assertEqual(subject("I'm worried about his grades. Where can I find information on tutoring?"),
                         "tutoring")

    def test_pronouns_name_nothing(self):
        for msg in ("Where can I find more about them?", "How can I learn more about this topic?",
                    "Where can I find more information?"):
            self.assertEqual(subject(msg), "", msg)

    def test_field_of_the_subject(self):
        def row(text):
            got = field(normalize(text))
            return got["id"] if got else None
        self.assertEqual(row("the history of jazz"), "education.sources.history")
        self.assertEqual(row("jazz"), "music.sources")
        self.assertEqual(row("my family history"), "family.sources.genealogy")
        self.assertEqual(row("subway murals"), "travel.sources.transit")
        self.assertEqual(row("humpback whales"), "education.sources.nature")
        self.assertEqual(row("natural language processing"), "technology.sources.ai")
        self.assertEqual(row("salsa dancing"), "music.sources.dance")
        self.assertIsNone(row("the warranty"))


class ReplyTest(unittest.TestCase):
    def test_names_the_subject_and_its_sources(self):
        text, note = reply(EARLIER, "Where could I read more about the Byzantine Empire?")
        self.assertEqual(note, "education.sources.history")
        self.assertTrue(text.startswith("For more on the Byzantine Empire, good places"), text)
        text, note = reply(EARLIER, "Where could I read more about the Silk Road?")
        self.assertEqual(note, "education.sources.any")
        self.assertIn("Wikipedia", text)
        text, note = reply(EARLIER, "Wow. Where can I learn more about black holes?")
        self.assertEqual(note, "education.sources.space")
        self.assertIn("NASA", text)
        text, note = reply(EARLIER, "Are there websites where I can learn more about vitamin D?")
        self.assertEqual(note, "food.sources.nutrition")

    def test_field_from_the_conversation(self):
        history = [("What did the ancient Egyptians use papyrus for?", "Writing, mostly.")]
        text, note = reply(history, "That's neat. Where can I find more information?")
        self.assertEqual(note, "education.sources.history")
        self.assertTrue(text.startswith("Good places to start"), text)
        history = [("I saw a band open for my favorite singer last night and they were great.", "Nice!")]
        text, note = reply(history, "How can I find out more about the opening act?")
        self.assertEqual(note, "music.sources.opener")
        self.assertIn("setlist.fm", text)

    def test_pronoun_subject_from_the_last_message(self):
        history = [("Who were the Vikings?", "Seafaring Norse people.")]
        text, note = reply(history, "Where could I read more about them?")
        self.assertEqual(note, "education.sources.history")
        self.assertNotIn("about them", text)

    def test_left_alone(self):
        self.assertEqual(reply([], "Where can I find more information about volcanoes?"), ("", ""))
        self.assertEqual(reply(EARLIER, "Where can I find more information about the warranty?"), ("", ""))
        self.assertEqual(reply(EARLIER, "I'd like to learn more about Mars. Does it have moons?"), ("", ""))
        self.assertEqual(reply(EARLIER, "Are there any websites for comparing laptop prices?"), ("", ""))


if __name__ == "__main__":
    unittest.main()
