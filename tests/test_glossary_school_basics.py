import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=7).respond(msg)


class SchoolBasics(unittest.TestCase):
    """Language arts, time, season and sound terms (language_arts.py, time_seasons.py, sound_hearing.py)."""

    def assertTerm(self, msg, term):
        reply = ask(msg)
        self.assertEqual(reply.module, "glossary", msg)
        self.assertTrue(reply.note.endswith(":" + term), (msg, reply.note))
        return reply

    def test_language_arts(self):
        for msg, term in (("hey what is slang", "slang"),
                          ("We're doing grammar this week. What is a clause?", "clause"),
                          ("what does it mean to be bilingual? what does bilingual mean", "bilingual"),
                          ("Can you explain what etymology is?", "etymology"),
                          ("My teacher keeps saying to avoid the passive voice. What is passive voice?",
                           "passive voice"),
                          ("What is a run-on sentence?", "run on sentence"),
                          ("What's an exclamation point?", "exclamation mark"),
                          ("What is a mother tongue?", "native language"),
                          ("What is a lingua franca?", "lingua franca")):
            self.assertTerm(msg, term)

    def test_senses(self):
        self.assertIn("contract", self.assertTerm("What is a clause in a contract?", "clause").text)
        self.assertIn("subject", self.assertTerm("What is a clause in simple terms?", "clause").text)
        self.assertIn("louder", self.assertTerm("What is an accent in music?", "accent").text)
        self.assertIn("shape", self.assertTerm("What is a translation in geometry?", "translation").text)
        self.assertIn("writer", self.assertTerm("What is tone in writing?", "tone").text)
        self.assertIn("meeting", self.assertTerm("What are minutes in a board meeting?", "minutes").text)

    def test_time_and_seasons(self):
        for msg, term in (("What is a day?", "day"),
                          ("so what exactly is a year", "year"),
                          ("What do BC and AD mean?", "bc and ad"),
                          ("What does BC mean in history?", "bc"),
                          ("What's military time?", "military time"),
                          ("Have you heard of the International Date Line?", "international date line"),
                          ("What is winter?", "winter"),
                          ("What does fall mean?", "autumn")):
            self.assertTerm(msg, term)

    def test_sound(self):
        for msg, term in (("What is resonance?", "resonance"),
                          ("What is a hertz?", "hertz"),
                          ("What is the eardrum?", "eardrum"),
                          ("what is sonar", "sonar")):
            self.assertTerm(msg, term)

    def test_near_misses(self):
        # Exact entries never answer after a qualifier or a generic last word was dropped.
        for msg in ("What is spring training?", "What are summer programs?", "What is a day on Mars?",
                    "What is the year?", "What are minutes?", "what does bc mean",
                    "What is the season for strawberries?", "What is winter like in Canada?"):
            self.assertNotIn(ask(msg).note.split(":")[-1], ("spring", "summer", "day", "year", "minute",
                                                             "minutes", "bc", "winter"), msg)


if __name__ == "__main__":
    unittest.main()
