"""Task #950: other aspects of the dev Sports topics (pybot/knowledge/sports/aspects_twins_*.py,
written by L6z-w9). Invented asks, never dev prompts."""

import unittest

from pybot import Bot

CASES = [
    ("Why don't major league players use aluminum bats?", "sports.baseball.pros_use_wood"),
    ("My 9 year old is starting Little League. What length bat should he use?", "sports.baseball.bat_size_kids"),
    ("Is a maple bat better than an ash bat?", "sports.baseball.maple_ash_birch"),
    ("My son keeps getting put in right field. Does that mean the coach thinks he's bad?",
     "sports.baseball.right_field"),
    ("My daughter got called for a double dribble. What does that mean?", "sports.basketball.double_dribble"),
    ("What's the difference between a foul and a violation in basketball?", "sports.basketball.foul_vs_violation"),
    ("Why don't rugby players wear helmets?", "sports.rugby.no_helmets"),
    ("How high should I toss the ball on my tennis serve?", "sports.tennis.serve_toss"),
    ("I'm new to lap swimming. How many laps should I start with?", "sports.swimming.beginner_laps"),
    ("Is swimming better exercise than running?", "sports.swimming.vs_running"),
    ("What should I wear for a 50 mile bike ride?", "sports.cycling.long_ride_clothes"),
    ("What warm up drills should my soccer team do before games?", "sports.soccer.warmup_drills"),
    ("What happened at the Munich Olympics in 1972?", "sports.olympics.munich_1972"),
    ("Who is better, LeBron or Jordan?", "sports.basketball.lebron_vs_jordan"),
    ("Why did Michael Jordan play baseball?", "sports.basketball.jordan_baseball"),
    ("Why did Jordan wear number 45?", "sports.basketball.jordan_number"),
    ("How do I get to Fenway Park on game day?", "sports.boston.fenway_getting_there"),
]

# Near misses: other senses of bat, flat, maple and right field stay away from the new rows.
AWAY = [
    ("There's a bat flying around in my attic. How do I get it out?", "sports.baseball.bat_size_kids"),
    ("How do I fix a flat tire on my car?", "sports.cycling.fix_flat"),
    ("Is maple syrup healthier than honey?", "sports.baseball.maple_ash_birch"),
    ("What does a right fielder do?", "sports.baseball.right_field"),
]


class SportsAspectsTwinsTest(unittest.TestCase):
    def test_asks_reach_their_rows(self):
        for text, note in CASES:
            with self.subTest(text=text):
                self.assertEqual(Bot(seed=0).respond(text).note, note)

    def test_near_misses_stay_away(self):
        for text, note in AWAY:
            with self.subTest(text=text):
                self.assertNotEqual(Bot(seed=0).respond(text).note, note)


if __name__ == "__main__":
    unittest.main()
