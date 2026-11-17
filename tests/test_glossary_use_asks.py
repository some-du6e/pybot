import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=7).respond(msg)


class UseAsks(unittest.TestCase):
    """"What is X used for?" gets the use text, a definition that says what X is for, or, below any
    other module's answer, the plain definition (it still says what X does)."""

    def test_plain_definition_answers_below_other_modules(self):
        for msg, term in (("What is a vacuum cleaner used for?", "vacuum cleaner"),
                          ("what's a dictionary used for", "dictionary"),
                          ("I just bought an atlas. What is it used for?", "atlas")):
            reply = ask(msg)
            self.assertEqual(reply.module, "glossary", msg)
            self.assertTrue(reply.note.endswith("use_def:" + term), (msg, reply.note))
            self.assertLess(reply.score, 0.5, msg)

    def test_everyday_tools(self):
        for msg, term in (("What is a light bulb used for?", "light bulb"),
                          ("what is a stopwatch used for", "stopwatch"),
                          ("What do you use a chisel for?", "chisel"),
                          ("What's a tripod for?", "tripod"),
                          ("What is an ice pack used for?", "ice pack"),
                          ("What is iron used for?", "iron"),
                          ("What is a drill?", "drill"),
                          ("What is a scale?", "scale")):
            reply = ask(msg)
            self.assertEqual(reply.module, "glossary", msg)
            self.assertTrue(reply.note.endswith(":" + term), (msg, reply.note))

    def test_senses_still_win(self):
        self.assertIn("hoop", ask("What is a basket in basketball?").text)
        self.assertIn("hemoglobin", ask("Why does my body need iron? What is iron?").text)
        self.assertIn("map", ask("What is a scale on a map?").text)


if __name__ == "__main__":
    unittest.main()
