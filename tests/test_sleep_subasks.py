"""Sleep sub-asks (task #641): melatonin timing, nightly use, vivid dreams and grogginess; fans by ask
direction; early waking with age; bedside bulbs; white noise against snoring; mid-cycle grogginess;
what cultures make of a dream theme; kids and melatonin. Invented messages, never dev prompts.
Modules are called directly: full-bot tests are too slow for the gate."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.modules import enough, sleep_aspects, sleep_dreams
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

IDS = {"sleep.melatonin.kids", "sleep.teens.need", "sleep.teens.need_amount", "health.stress.alcohol",
       "technology.social_aspects.autopilot", "school.light.reading_light"}


def _rows_only():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [e for e in real() if e.get("id") in IDS]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _rows_only()


def aspect(msg):
    found = sleep_aspects.MODULE.find(make_turn(msg))
    return "%s:%s" % (found[0].id, found[1]) if found else ""


def answer(msg):
    found = sleep_aspects.MODULE.find(make_turn(msg))
    if not found:
        return ""
    return found[2] if isinstance(found[2], str) else found[2][0]


def dream(msg):
    found = sleep_dreams.MODULE.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


def entry(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class MelatoninTest(unittest.TestCase):
    def test_sub_asks(self):
        for msg, start in [
                ("What time of night should I take my melatonin?", "Take it 30 to 60"),
                ("How early before lights out do I take melatonin?", "Take it 30 to 60"),
                ("My sister takes melatonin every night. Is that okay long term?", "For most adults, yes"),
                ("Could melatonin make me dependent on it, or will it stop working?", "For most adults, yes"),
                ("Since starting melatonin I have the strangest dreams. Is that from the pills?", "Yes, vivid"),
                ("Melatonin leaves me feeling foggy in the morning. Is that normal?", "It can be")]:
            self.assertTrue(answer(msg).startswith(start), (msg, answer(msg)))

    def test_flight_timing_from_the_context(self):
        self.assertEqual(aspect("I packed melatonin for my trip to Japan. How long before bed do I take it?"),
                         "sleep.melatonin:keyed")

    def test_kids(self):
        self.assertEqual(entry("Can I give my 7 year old some melatonin to help her settle?"), "sleep.melatonin.kids")
        self.assertEqual(entry("Is melatonin safe for teenagers?"), "sleep.melatonin.kids")
        self.assertEqual(entry("Is melatonin safe for my dog during fireworks?"), "")


class DirectionTest(unittest.TestCase):
    def test_fan(self):
        self.assertTrue(answer("Is it unhealthy to sleep with a fan running all night?").startswith("No,"))
        self.assertTrue(answer("Does sleeping with a fan on help in summer?").startswith("Yes,"))


class CellsTest(unittest.TestCase):
    def test_early_waking_with_age(self):
        self.assertEqual(aspect("My grandma is 85 and wakes at 4am every day. Is that normal for her age?"),
                         "sleep.age:keyed")
        self.assertTrue(answer("I'm in my 70s and wake up too early. How do I sleep later?").startswith("Get "))

    def test_bulbs(self):
        self.assertEqual(aspect("Which light bulb should I put in my bedside lamp so it won't keep me up?"),
                         "sleep.light:keyed")
        self.assertEqual(entry("Which light bulb should I put in my bedside lamp so it won't keep me up?"), "")

    def test_snoring_and_white_noise(self):
        self.assertEqual(aspect("My roommate snores loudly. Can a sound machine cover it up?"), "sleep.sound_aids:keyed")

    def test_mid_cycle(self):
        self.assertEqual(aspect("Why am I so foggy when the alarm wakes me? Is it the wrong point in my sleep cycle?"),
                         "sleep.stages:keyed")

    def test_phone_habit_in_bed(self):
        self.assertEqual(aspect("I keep watching videos on my phone in bed for hours. How do I quit doing it at night?"),
                         "sleep.screens:tip")
        self.assertEqual(entry("I keep watching videos on my phone in bed for hours. How do I quit doing it at night?"),
                         "")


class MoreCellsTest(unittest.TestCase):
    def test_restless_legs_in_families(self):
        self.assertEqual(aspect("Does restless legs run in families? My dad kicks all night."), "sleep.restless_legs:keyed")

    def test_all_nighter_reset(self):
        self.assertTrue(answer("Would staying up all night reset my messed up sleep schedule?").startswith("It rarely"))

    def test_earlier_wake_time(self):
        self.assertEqual(aspect("How many days until waking up two hours earlier feels normal?"), "sleep.morning:keyed")
        self.assertTrue(answer("Should I stop using an alarm and just wake up naturally?").startswith("If you can"))


class YoungSleepersTest(unittest.TestCase):
    def test_teens(self):
        self.assertEqual(entry("Does a high schooler really need more sleep than me?"), "sleep.teens.need")
        self.assertEqual(entry("How many hours of sleep should my 16 year old get?"), "sleep.teens.need_amount")
        self.assertEqual(entry("My toddler needs how much sleep?"), "")


class MoreMelatoninTest(unittest.TestCase):
    def test_food_and_prescriptions(self):
        self.assertTrue(answer("Which foods have melatonin in them?").startswith("A few foods"))
        self.assertTrue(answer("Can I buy melatonin over the counter?").startswith("It depends on the country"))

    def test_get_up_or_stay(self):
        self.assertTrue(answer("Awake at 2am again. Should I get out of bed or stay in bed and rest?").startswith("Get up"))


class ShortNightsTest(unittest.TestCase):
    def verdict(self, msg):
        found = enough.MODULE.propose(make_turn(msg), Context(1, {}, []))
        return found[0].text if found else ""

    def test_long_run_harm(self):
        text = self.verdict("I only get 5 hours of sleep most weeknights. Could that damage my health over the years?")
        self.assertTrue(text.startswith("Yes") and "heart disease" in text, text)
        self.assertTrue(self.verdict("Will 7 hours of sleep hurt me?").startswith("No"))
        self.assertEqual(self.verdict("Will running 5 miles a day hurt my knees?"), "")


class RoutingTest(unittest.TestCase):
    def test_wine_before_bed_is_sleep(self):
        self.assertEqual(entry("A glass of red wine at bedtime helps me unwind. Is it hurting my sleep?"), "")
        self.assertEqual(entry("I have a beer every evening to unwind after a stressful shift. Is that bad?"),
                         "health.stress.alcohol")


class DreamCulturesTest(unittest.TestCase):
    def test_theme_cultures(self):
        self.assertEqual(dream("My aunt insists a dream about losing teeth means bad news. Do other cultures say so?"),
                         "dreams.teeth:cultures")
        self.assertEqual(dream("I dreamed of a snake last night. What do different cultures believe it means?"),
                         "dreams.snakes:cultures")
        self.assertEqual(dream("I dreamed my dead grandmother came to see me. Do some cultures treat that as a real visit?"),
                         "dreams.death:cultures")

    def test_theme_without_culture_text(self):
        self.assertEqual(dream("I dream about spiders a lot. Do other cultures believe that means anything?"),
                         "dreams.cultures")


if __name__ == "__main__":
    unittest.main()
