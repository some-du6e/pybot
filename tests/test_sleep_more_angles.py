"""More angles on the everyday sleep topics (pybot/modules/sleep_aspects.py): asks that point back at the
context with a pronoun ("Is it safe to keep using it long term?"), help-or-hurt and on-or-off asks, "What's
going on?", and rows for teeth grinding, split sleep, sleep studies and being tired but wired. Invented
messages, never dev prompts."""

import unittest

from pybot import Bot

EXPECT = [
    # the ask points back at the context
    ("I've used melatonin most nights since spring. Is it safe to keep taking it long term?", "sleep.melatonin:keyed",
     "short term"),
    ("I pop a Benadryl most nights to fall asleep. Is that okay to keep doing?", "sleep.pills:", "regular"),
    ("I bought a wake-up light that mimics sunrise. Do they really help you wake up?", "sleep.morning:keyed",
     "sunrise"),
    ("My melatonin gummies arrived today. How fast does it start working?", "sleep.melatonin:keyed", "30 to 60"),
    ("I keep reading about polyphasic schedules with naps every few hours. Is that healthy?", "sleep.polyphasic:no",
     "Uberman"),
    # help or hurt, on or off, now or wait
    ("I shower right before bed. Does that help or hurt my sleep?", "sleep.bath:yes", "shower"),
    ("Should I wear socks to bed or leave them off?", "sleep.temperature:keyed", "feet"),
    ("Is it fine to have coffee the minute I wake up or should I wait?", "sleep.caffeine:keyed", "morning coffee"),
    # what's going on
    ("I'm wiped out by dinner time but wide awake once I'm in bed. What's going on?", "sleep.wired:why", "wired"),
    ("I'm exhausted all evening, but when I lie down I can't fall asleep. Is that normal?", "sleep.wired:normal",
     "wired"),
    # rows
    ("I grind my teeth in my sleep and my jaw is sore. What can I do?", "sleep.bruxism:tip", "night guard"),
    ("My dentist says I clench my jaw at night. Is a night guard worth it?", "sleep.bruxism:keyed", "night guard"),
    ("Is biphasic sleep a good idea for a student?", "sleep.polyphasic:no", "Biphasic"),
    ("What is polyphasic sleep?", "sleep.polyphasic:what", "several blocks"),
    ("I've been referred for a sleep study next month. What happens during one?", "sleep.sleep_study:", "sensors"),
    ("I think I have sleep apnea. How do I get tested?", "sleep.snoring:keyed", "sleep study"),
    ("Is a coffee nap actually a thing?", "sleep.caffeine:keyed", "20 minutes"),
    ("Does a cup of coffee before a nap make it better?", "sleep.caffeine:keyed", "coffee nap"),
    ("My mind starts racing as soon as I get into bed. How do I calm it down?", "sleep.stress:", ""),
    ("My wife is always freezing and I'm always hot at night. How can we sleep together comfortably?",
     "sleep.partner:keyed", "duvets"),
    ("My husband's snoring is so loud. Is there anything he can do to stop?", "sleep.snoring:", "side"),
    ("Some people say they only need five hours of sleep. Is that real?", "sleep.less_sleep:keyed", "short sleepers"),
    ("Are houseplants in the bedroom bad for sleep?", "sleep.bedroom:keyed", "Plants"),
    ("Do early risers really get more done? I'm thinking of joining the 5am club.", "sleep.morning:keyed",
     "body clock"),
    # someone else reports the user's own sleep: the user's symptom answers, not the partner row
    ("My fiance says I stop breathing for a few seconds at night. Should I be concerned?", "sleep.snoring:keyed",
     "sleep apnea"),
    ("My wife says I talk in my sleep a lot. Should I be worried?", "sleep.parasomnia:", "harmless"),
    ("My roommate told me I was sleepwalking last night. Is that dangerous?", "sleep.parasomnia:", "harmless"),
    ("My boyfriend says I kick my legs all night long. Is that normal?", "sleep.restless_legs:", "legs"),
    ("My wife goes to sleep at 9 and I go at 1. Is that a problem for us?", "sleep.partner:keyed", "night owl"),
]


class SleepMoreAnglesTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=1).respond(msg)

    def test_rows_and_cells(self):
        for msg, note, word in EXPECT:
            c = self.reply(msg)
            self.assertEqual(c.module, "sleep_aspects", "%s -> %s %s" % (msg, c.module, c.note))
            self.assertTrue(c.note.startswith(note), "%s -> %s" % (msg, c.note))
            self.assertIn(word, c.text, msg)
            self.assertLess(len(c.text), 450, msg)

    def test_near_misses(self):
        # a boxing mouth guard, a real choice and someone sleeping well stay with other modules or rows
        self.assertNotEqual(self.reply("My mouth guard for boxing keeps falling out. Any tips?").module,
                            "sleep_aspects")
        self.assertNotEqual(self.reply("Should I nap now or wait until tonight to sleep?").note.split(":")[0],
                            "sleep.caffeine")
        self.assertNotEqual(self.reply("I fall asleep the moment my head hits the pillow. Is that normal?")
                            .note.split(":")[0], "sleep.wired")
        self.assertNotEqual(self.reply("I keep waking up at 3am every night. What's going on?").note.split(":")[0],
                            "sleep.wired")
        # a partner who snores is still the partner's snoring
        self.assertIn("Earplugs", self.reply("My husband snores every night and keeps me awake. What can I do?").text)


if __name__ == "__main__":
    unittest.main()
