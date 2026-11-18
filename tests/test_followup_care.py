"""How-long, how-often and which-first asks that came as second questions (task #751): walking
time, watering garden flowers daily, alarm or natural waking, meat or vegetables first, organic
prices. Messages are written fresh, not taken from the eval sets."""

import unittest

from pybot import Bot


def chat(*msgs):
    bot = Bot(seed=3)
    out = None
    for m in msgs:
        out = bot.respond(m)
    return out


class FollowupCareTest(unittest.TestCase):
    def check(self, cases):
        for msgs, note, want in cases:
            with self.subTest(msg=msgs[-1]):
                r = chat(*msgs)
                self.assertEqual(r.note, note)
                self.assertIn(want, r.text)

    def test_follow_ups(self):
        self.check([
            (("Is walking good exercise?", "Nice. How many minutes a day should I be walking?"),
             "fitness.walking.daily_minutes", "30 minutes"),
            (("I sit at my desk all day. Any ideas for my lunch break?", "How long should the walk be?"),
             "fitness.walking.daily_minutes", "5 to 10 minutes"),
            (("Which flowers grow well in a sunny bed?", "Great. Should I water the flowers daily?"),
             "home.garden.water_every_day", "Usually not"),
            (("Is it healthier to wake up naturally than with an alarm?",), "sleep.wake.alarm_or_natural", "naturally"),
            (("I'm making a beef curry tonight.", "Do I brown the beef first or add the onions first?"),
             "cooking.order.meat_or_vegetables_first", "meat first"),
            (("Is organic food worth the extra money?",), "shopping.organic.price", "20 to 50 percent"),
        ])

    def test_near_misses(self):
        for msg, note in (("How long should I walk my puppy?", "fitness.walking.daily_minutes"),
                          ("How long does it take to walk a mile?", "fitness.walking.daily_minutes"),
                          ("How often should I water my lawn?", "home.garden.water_every_day"),
                          ("My baby wakes up naturally at 5am, is that okay?", "sleep.wake.alarm_or_natural"),
                          ("Should I eat my vegetables first or the meat at dinner?",
                           "cooking.order.meat_or_vegetables_first"),
                          ("Is organic cotton more expensive?", "shopping.organic.price")):
            with self.subTest(msg=msg):
                self.assertNotEqual(chat(msg).note, note)


if __name__ == "__main__":
    unittest.main()
