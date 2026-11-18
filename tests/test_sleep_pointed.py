"""Sleep asks that point back at the context, bedroom temperatures, night-shift health and "does everyone
dream" (task #826). Invented messages, never dev prompts; modules are called directly."""

import unittest

from pybot.core.types import Context
from pybot.modules import sleep_aspects, sleep_dreams
from pybot.understanding.normalize import make_turn


def best(module, msg):
    cands = module.MODULE.propose(make_turn(msg), Context(1, {}, []))
    return max(cands, key=lambda c: c.score) if cands else None


class PointedAsks(unittest.TestCase):
    def test_pronoun_ask_takes_the_context_row_above_general_facts(self):
        for msg, row in [
            ("I've been taking magnesium at bedtime since my sister recommended it. Does it actually help?",
             "sleep.natural_remedies"),
            ("We got a white noise machine for the bedroom. Will it really help us sleep?",
             "sleep.sound_aids"),
        ]:
            c = best(sleep_aspects, msg)
            self.assertIsNotNone(c, msg)
            self.assertTrue(c.note.startswith(row), "%r -> %s" % (msg, c.note))
            self.assertEqual(c.score, sleep_aspects.SCORE_POINTED, msg)

    def test_vague_ask_keeps_the_context_score(self):
        c = best(sleep_aspects, "My neighbours play loud music until 1am and I can't sleep. Any advice?")
        self.assertIsNotNone(c)
        self.assertEqual(c.score, sleep_aspects.SCORE_CONTEXT)


class BedroomTemperature(unittest.TestCase):
    def test_degrees_and_temperature_asks_reach_the_row(self):
        for msg, cell in [
            ("Is 72 degrees too hot for a bedroom at night?", "sleep.temperature:"),
            ("What temperature should we keep our bedroom at night?", "sleep.temperature:amount"),
            ("What temperature should a bedroom be for good sleep?", "sleep.temperature:amount"),
        ]:
            c = best(sleep_aspects, msg)
            self.assertIsNotNone(c, msg)
            self.assertTrue(c.note.startswith(cell), "%r -> %s" % (msg, c.note))

    def test_oven_temperature_is_not_sleep(self):
        self.assertIsNone(best(sleep_aspects, "What temperature should I set the oven to for a roast?"))


class NightShiftHealth(unittest.TestCase):
    def test_long_term_health_asks(self):
        for msg in ["I've worked overnight shifts at a factory for six years. Is that bad for my health in the long run?",
                    "Can working night shifts raise your risk of diabetes?"]:
            c = best(sleep_aspects, msg)
            self.assertIsNotNone(c, msg)
            self.assertIn("toll", c.text, msg)

    def test_adjusting_is_not_a_health_ask(self):
        c = best(sleep_aspects, "Will my body ever get used to night shifts?")
        self.assertTrue(c is None or "toll" not in c.text)

    def test_running_still_reaches_exercise(self):
        c = best(sleep_aspects, "Does going for a run in the evening affect sleep?")
        self.assertIsNotNone(c)
        self.assertTrue(c.note.startswith("sleep.exercise"), c.note)


class EveryoneDreams(unittest.TestCase):
    def test_everyone_dreams(self):
        for msg in ["My husband swears he never dreams. Does everybody dream?",
                    "I can't remember a single dream from this year. Do some people just not dream?",
                    "Is it normal to dream every single night?"]:
            c = best(sleep_dreams, msg)
            self.assertIsNotNone(c, msg)
            self.assertEqual(c.note.split(":")[0], "dreams.everyone", msg)

    def test_same_dream_every_night_is_recurring(self):
        c = best(sleep_dreams, "I have the same dream about my old house every night. What does it mean?")
        self.assertIsNotNone(c)
        self.assertNotEqual(c.note.split(":")[0], "dreams.everyone")


class MisreadGeneralAsks(unittest.TestCase):
    def test_benefits_of_sleep(self):
        c = best(sleep_aspects, "Honestly, what are the real benefits of a good night's sleep?")
        self.assertIsNotNone(c)
        self.assertTrue(c.note.startswith("sleep.importance"), c.note)

    def test_insomnia_signs(self):
        for msg in ["How can I tell if I've got insomnia?", "What are the main symptoms of insomnia?"]:
            c = best(sleep_aspects, msg)
            self.assertIsNotNone(c, msg)
            self.assertTrue(c.note.startswith("sleep.insomnia_signs"), "%r -> %s" % (msg, c.note))

    def test_insomnia_or_a_bad_patch(self):
        for msg in ["I've slept terribly for five nights. Is this insomnia or just a bad week?",
                    "What's the difference between insomnia and a rough night?"]:
            c = best(sleep_aspects, msg)
            self.assertIsNotNone(c, msg)
            self.assertIn("one-off", c.text, msg)

    def test_insomnia_against_apnea_is_not_a_bad_patch(self):
        c = best(sleep_aspects, "What's the difference between insomnia and sleep apnea?")
        self.assertTrue(c is None or "one-off" not in c.text)

    def test_nightmare_causes_go_to_the_dream_module(self):
        msg = "My dreams have been really dark this month. What causes nightmares?"
        c = best(sleep_aspects, msg)
        self.assertTrue(c is None or not c.note.startswith(("sleep.causes", "sleep.sleep_better")), c and c.note)
        d = best(sleep_dreams, msg)
        self.assertIsNotNone(d)
        self.assertEqual(d.note.split(":")[0], "dreams.nightmares")

    def test_causes_of_poor_sleep_still_answer(self):
        c = best(sleep_aspects, "I keep tossing and turning. What could be causing it?")
        self.assertIsNotNone(c)


if __name__ == "__main__":
    unittest.main()
