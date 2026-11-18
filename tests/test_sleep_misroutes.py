"""Sleep asks other rows or modules used to take (task #826, #903): CPAP, a partner's grinding, days to adjust
to a new time zone, a hot bedroom in degrees, iron for restless legs, teens' late body clock, coffee naps and
marathon sleep. Invented messages, not dev prompts. Module calls, not a full Bot, to stay fast."""

import unittest

from pybot.core.types import Context
from pybot.modules import knowledge, sleep_aspects, sleep_dreams, sports
from pybot.understanding.normalize import make_turn


def found(msg):
    """(row id, cell name, score) sleep_aspects picks for msg, or None."""
    got = sleep_aspects.MODULE.find(make_turn(msg))
    return (got[0].id, got[1], got[3]) if got else None


def notes(module, msg):
    return [c.note for c in module.MODULE.propose(make_turn(msg), Context(1, {}, [])) or ()]


def text(msg):
    cands = sleep_aspects.MODULE.propose(make_turn(msg), Context(1, {}, []))
    return cands[0].text if cands else ""


class CpapTest(unittest.TestCase):
    def test_getting_used_to_it(self):
        for msg in ("My doctor says I need a CPAP machine. Will I get used to it?",
                    "I started using a CPAP last week and the mask feels claustrophobic. Any tips?",
                    "My CPAP mask keeps leaking at night. What can I do?"):
            self.assertEqual(found(msg)[:2], ("sleep.snoring", "keyed"), msg)
            self.assertIn("used to it", text(msg), msg)

    def test_does_it_work(self):
        msg = "Does a CPAP machine actually work for sleep apnea?"
        self.assertEqual(found(msg)[:2], ("sleep.snoring", "keyed"))
        self.assertIn("most effective treatment", text(msg))


class RowChoiceTest(unittest.TestCase):
    def test_partner_grinding_is_bruxism(self):
        for msg in ("My husband grinds his teeth in his sleep. What causes it?",
                    "My wife clenches her jaw all night. Why does that happen?"):
            self.assertEqual(found(msg)[0], "sleep.bruxism", msg)

    def test_partner_rows_stay(self):
        self.assertEqual(found("My partner snores all night. How can I sleep through it?")[0], "sleep.snoring")
        self.assertEqual(found("My boyfriend likes the room hot and I like it cold. How do we share a bed?")[0],
                         "sleep.partner")

    def test_days_to_adjust_to_a_time_zone(self):
        for msg in ("We just moved to a new time zone. How many days until my sleep adjusts?",
                    "I'm flying across six time zones. How quickly will my sleep get back to normal?"):
            row, _, _ = found(msg)
            self.assertEqual(row, "sleep.travel", msg)
            self.assertIn("a day per time zone", text(msg), msg)

    def test_hot_bedroom_in_degrees(self):
        self.assertEqual(found("Our bedroom hits 85 degrees in July. How do we cool it down?")[0], "sleep.temperature")
        self.assertIsNone(found("It's 85 degrees outside today. What should I wear?"))

    def test_iron_is_restless_legs(self):
        msg = "My doctor thinks low iron is behind my restless legs. Should I take iron pills?"
        self.assertEqual(found(msg)[0], "sleep.restless_legs")
        self.assertEqual(found("Do natural supplements like valerian help you sleep?")[0], "sleep.natural_remedies")

    def test_named_row_without_a_cell(self):
        # sleep.noise has no pos cell: its advice answers below every topical answer
        row, _, score = found("We got a white noise machine. Will it help us sleep through traffic?")
        self.assertEqual((row, score), ("sleep.noise", sleep_aspects.SCORE_LAST))


class DreamJoltTest(unittest.TestCase):
    def test_jolt_told_before_the_ask(self):
        for msg in ("Every time I dream I'm falling I jerk awake right before I hit the ground. What causes that?",
                    "I keep having falling dreams. I always wake up just before I land. Why does that happen?"):
            self.assertEqual(notes(sleep_dreams, msg), ["dreams.landing"], msg)

    def test_meaning_ask_keeps_the_theme(self):
        msg = "I dream about falling and wake up right before I hit the ground. What does it mean?"
        self.assertEqual(notes(sleep_dreams, msg), ["dreams.falling"])


class PetsInBedTest(unittest.TestCase):
    def test_pet_waking_the_user(self):
        for msg in ("My cat sleeps on my bed every night. Could that be why I keep waking up?",
                    "Is my dog sleeping in our bed ruining my sleep?"):
            self.assertIn("sleep.pets_in_bed.disturb", notes(knowledge, msg), msg)

    def test_is_it_okay(self):
        self.assertIn("sleep.pets_in_bed.okay", notes(knowledge, "Is it okay to let my pet sleep in my bed?"))
        self.assertFalse([n for n in notes(knowledge, "My puppy pees in my bed at night. How do I stop it?")
                          if n.startswith("sleep.pets_in_bed")])


class OtherModulesTest(unittest.TestCase):
    def test_teens_late_body_clock(self):
        self.assertIn("sleep.teens.late_clock",
                      notes(knowledge, "My 15 year old can't fall asleep before 1am. Is that normal?"))
        self.assertIn("sleep.teens.late_clock_why", notes(knowledge, "Why do teenagers stay up so late?"))
        self.assertNotIn("sleep.teens.late_clock_why",
                         notes(knowledge, "My teenager wants to stay up late at a party. What curfew is fair?"))

    def test_coffee_nap_is_not_coffee_history(self):
        msg = "I keep hearing about coffee naps, where you drink coffee right before napping. Do they work?"
        self.assertFalse([n for n in notes(knowledge, msg) if "coffee" in n and "origin" in n], notes(knowledge, msg))
        self.assertTrue([n for n in notes(knowledge, "Where does coffee come from?") if "coffee" in n])

    def test_marathon_sleep_is_not_race_times(self):
        msg = "I'm training for a marathon. How many hours of sleep do I need?"
        self.assertFalse([n for n in notes(sports, msg) if "marathon" in n], notes(sports, msg))
        self.assertTrue([n for n in notes(sports, "How long does it take to run a marathon?") if "marathon" in n])


if __name__ == "__main__":
    unittest.main()
