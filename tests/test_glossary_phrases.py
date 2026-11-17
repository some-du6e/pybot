import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=7).respond(msg)


class PhraseMeanings(unittest.TestCase):
    """Idioms, foreign phrases and abbreviations (idioms.py, foreign_phrases.py, abbreviations.py)."""

    def assertTerm(self, msg, term):
        reply = ask(msg)
        self.assertEqual(reply.module, "glossary", msg)
        self.assertTrue(reply.note.endswith(":" + term), (msg, reply.note))

    def test_idioms(self):
        for msg, term in (("what does piece of cake mean", "piece of cake"),
                          ("What does it mean when someone says it's raining cats and dogs?", "raining cats and dogs"),
                          ("My boss told me to bite the bullet. What does bite the bullet mean?", "bite the bullet"),
                          ("What is the meaning of the saying the early bird gets the worm?",
                           "early bird catches the worm"),
                          ("What does the idiom spill the beans mean?", "spill the beans"),
                          ("what does it mean to call it a day", "call it a day"),
                          ("My grandma always said a penny for your thoughts. What does it mean?",
                           "penny for your thoughts")):
            self.assertTerm(msg, term)

    def test_foreign_phrases(self):
        for msg, term in (("What does bonjour mean?", "bonjour"),
                          ("what does gracias mean in english", "gracias"),
                          ("What does the Japanese word arigato mean?", "arigato"),
                          ("What does déjà vu mean?", "deja vu"),
                          ("what does deja vu mean", "deja vu"),
                          ("What is the meaning of carpe diem?", "carpe diem"),
                          ("What does bon appétit mean?", "bon appetit")):
            self.assertTerm(msg, term)

    def test_abbreviations(self):
        for msg, term in (("What does RSVP stand for?", "rsvp"),
                          ("what does lol mean", "lol"),
                          ("What does TBH mean?", "tbh"),
                          ("What does e.g. mean?", "e.g."),
                          ("What does i.e. stand for?", "i.e."),
                          ("What does P.S. mean at the end of a letter?", "p.s."),
                          ("What does PS mean at the end of an email?", "ps"),
                          ("My friend keeps saying no cap. What does it mean?", "no cap")):
            self.assertTerm(msg, term)

    def test_near_misses(self):
        for msg in ("What's the ETA?", "What does it mean if you have cold feet all the time?",
                    "What does PS mean?"):
            self.assertNotEqual(ask(msg).module, "glossary", msg)


if __name__ == "__main__":
    unittest.main()
