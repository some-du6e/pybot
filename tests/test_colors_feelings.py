"""Which color goes with a feeling or idea (pybot/knowledge/school/colors_feelings.py). Messages are
invented; decorating, dressing and color-meaning asks must keep their own answers."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class ColorsFeelingsTest(unittest.TestCase):
    def lands(self, note, messages, start):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, note, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))
            self.assertTrue(c.text.startswith(start), "%r -> %s" % (m, c.text[:80]))

    def test_feelings(self):
        self.lands("school.colors.feeling_happiness", ["Which color do people link with joy?",
                                                       "My art teacher asked what colour represents happiness."],
                   "Yellow")
        self.lands("school.colors.feeling_love", ["Which color symbolizes romance?"], "Red")
        self.lands("school.colors.feeling_sadness", ["what colour is associated with being sad"], "Blue")
        self.lands("school.colors.feeling_envy", ["Which color stands for jealousy?"], "Green")
        self.lands("school.colors.feeling_royalty", ["What color is connected to royalty?"], "Purple")
        self.lands("school.colors.feeling_danger", ["What color usually means warning?"], "Red")
        self.lands("school.colors.feeling_peace", ["What color represents peace?"], "White")

    def test_near_misses(self):
        for m in ["What color should I paint my bedroom to feel calm?", "What does the color red mean?",
                  "What color dress should I wear to a funeral?", "I'm so happy, my favorite color is green!",
                  "What color should I wear to a job interview to look trustworthy?"]:
            c = ask(m)
            self.assertFalse((c.note or "").startswith("school.colors.feeling_"), "%r -> %s" % (m, c.note))


if __name__ == "__main__":
    unittest.main()
