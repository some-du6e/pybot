"""Coaching and game-head asks (pybot/knowledge/sports/aspects_coach.py) and how famous athletes got
started (pybot/knowledge/sports/athlete_starts.py).

Every message is invented. ROUTES must reach the named entry and say the given words; NEAR_MISSES
share a trigger word but ask something else and must stay out.
"""

import unittest

from pybot import Bot

ROUTES = [
    ("I fumbled twice in the playoff game and can't stop thinking about it. How do I move on?",
     "sports.mental.dwell_on_mistake", "next"),
    ("My volleyball girls never talk on defense. How do I get them to communicate?",
     "sports.coaching.defense_communication", "ball, help"),
    ("Our U7 soccer kids all bunch up around the ball. How do I get them to spread out?",
     "sports.coaching.kids_bunch_up", "small-sided"),
    ("How do visually impaired swimmers know when the wall is coming in a race?",
     "sports.paralympics.blind_athletes", "tapper"),
    ("How are Paralympic athletes classified?", "sports.paralympics.classification", "T for track"),
    ("How did Tiger Woods get started in golf?", "sports.athlete_start.tiger_woods", "Mike Douglas"),
    ("My nephew idolizes Messi. How did Messi get his start as a kid?", "sports.athlete_start.lionel_messi",
     "Rosario"),
    ("Was Michael Jordan really cut from his high school team?", "sports.athlete_start.michael_jordan",
     "junior varsity"),
    ("What was Simone Biles's childhood like, and how did she begin gymnastics?",
     "sports.athlete_start.simone_biles", "field trip"),
]

NEAR_MISSES = [
    "I missed the bus this morning and I'm late for work. What should I do?",
    "I keep making mistakes at my job and my boss noticed. How do I get my confidence back?",
    "How do I talk to my lawyer about my defense?",
    "My bees are swarming near the house. Is that dangerous?",
    "What are the best window blinds for a bedroom?",
    "What yoga class should I take as a beginner?",
    "Tell me about Serena Williams.",
    "My daughter wants to start tennis like Serena. Any tips?",
    "My son began playing soccer because of Messi. What position should he play?",
    "How did MJ get started in music?",
]

OURS = ("sports.mental.dwell", "sports.coaching.defense_comm", "sports.coaching.kids_bunch",
        "sports.paralympics.", "sports.athlete_start.")


class SportsCoachStartsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry, part in ROUTES:
            with self.subTest(msg=msg):
                c = self.ask(msg)
                self.assertEqual(c.note, entry)
                self.assertIn(part, c.text)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(OURS), note)


if __name__ == "__main__":
    unittest.main()
