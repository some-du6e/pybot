"""Where, when and what named festivals are (task #751), and used-for asks that end with a place
("used for in the kitchen"). Messages are written fresh, not taken from the eval sets."""

import unittest

from pybot import Bot
from pybot.modules import event_facts


def reply(msg):
    return Bot(seed=3).respond(msg)


class EventFactsTest(unittest.TestCase):
    def test_aspects(self):
        for msg, want in (
                ("Where does Lollapalooza take place?", "Grant Park"),
                ("Cool! What month is Bonnaroo usually?", "mid-June"),
                ("Which city hosts the Venice Film Festival?", "Lido"),
                ("How many people go to Tomorrowland?", "400,000"),
                ("When is Sundance this year?", "check the official site"),
                ("What kind of music do they play at Stagecoach?", "country"),
                ("Tell me about La Tomatina.", "tomato fight"),
                ("Where is the Running of the Bulls?", "Pamplona"),
                ("What's Oktoberfest?", "beer festival"),
                ("When did Woodstock happen?", "1969"),
        ):
            with self.subTest(msg=msg):
                text, score = event_facts.reply(msg)
                self.assertIn(want, text)
                self.assertGreater(score, 0.5)

    def test_leaves_other_asks(self):
        for msg in ("Where can I buy Glastonbury tickets?",
                    "How much does Coachella cost?",
                    "Where should we camp at Bonnaroo?",
                    "What should I pack for Burning Man?",
                    "Who is headlining Lollapalooza?",
                    "Is Coachella better than Lollapalooza?",
                    "How do I open a TIFF file?",
                    "I loved Glastonbury last year!",
                    "Is Coachella good for kids?"):
            with self.subTest(msg=msg):
                self.assertEqual(event_facts.reply(msg)[0], "")

    def test_everyday_senses_and_local_events(self):
        for msg in ("When did people travel by stagecoach?",
                    "What is a stagecoach?",
                    "What is a tiff?",
                    "When is the jazz fest in my town?",
                    "Where is the nearest Oktoberfest?",
                    "When is a comic con coming to Ohio?"):
            with self.subTest(msg=msg):
                self.assertEqual(event_facts.reply(msg)[0], "")
        self.assertIn("Indio", event_facts.reply("Where is Stagecoach held?")[0])
        self.assertIn("late April", event_facts.reply("When is Stagecoach?", "Any good country music festivals?")[0])

    def test_in_bot(self):
        r = Bot(seed=3)
        r.respond("Do you know any big music festivals this summer?")
        out = r.respond("Nice. Where is Summerfest held?")
        self.assertEqual(out.note, "event_facts.summerfest")
        self.assertIn("Milwaukee", out.text)


class UsedForPlaceTest(unittest.TestCase):
    def test_place_after_used_for(self):
        for msg, note in (("What is a whisk used for in baking?", "glossary.use:whisk"),
                          ("What's a ladle used for in the kitchen?", "glossary.use:ladle"),
                          ("What is a ruler used for at school?", "glossary.use:ruler")):
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note, note)


if __name__ == "__main__":
    unittest.main()
