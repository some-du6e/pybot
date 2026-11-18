"""Task #882, second batch: pybot/knowledge/sports/aspects_more_fans.py."""

import unittest

from pybot import Bot

CASES = [
    ("Front row seats at the hockey game tonight. Is it dangerous if a puck flies over the glass?",
     "sports.hockey.puck_safety"),
    ("I do laps in freestyle. Should I breathe every 2 strokes or every 3 strokes?", "sports.swimming.breathing_pattern"),
    ("My daughter has water stuck in her ear after swimming lessons. How do we get it out?",
     "sports.swimming.water_in_ear"),
    ("Does chlorine ruin your hair if you swim every day?", "sports.swimming.chlorine_hair"),
    ("How many yards should a beginner hit a pitching wedge in golf?", "sports.golf.club_distances"),
    ("My daughter runs cross country. Should she eat pasta the night before a race?", "sports.nutrition.pasta_night_before"),
    ("My daughter wants to get recruited to play college volleyball. Where do we start?",
     "sports.recruiting.college"),
    ("Why do rugby forwards push against each other in a scrum?", "sports.rugby.scrum"),
    ("How do rugby players lift the jumper so high in a lineout?", "sports.rugby.lineout_lift"),
    ("I just started collecting cards. What is PSA grading?", "sports.collecting.psa_grading"),
    ("Can I get in trouble for watching the UFC fight on a free stream?", "sports.watch.free_streams"),
    ("Is it okay to take a toddler to a sports bar for an afternoon game?", "sports.bar.kids_allowed"),
    ("My coach yells at me every practice. How do I deal with it?", "sports.coaching.coach_yells"),
    ("Do Paralympians get prize money for winning medals?", "sports.paralympics.pay"),
    ("What is goalball?", "sports.paralympics.goalball"),
    ("Which events are in the Winter Paralympics?", "sports.paralympics.winter_sports"),
    ("Why did the umpire call a let on that serve in tennis?", "sports.tennis.let"),
    ("How do kids get autographs from players at a baseball game?", "sports.fans.autographs"),
    ("How do Tour de France riders go to the bathroom?", "sports.cycling.nature_breaks"),
    ("What does a false nine do in soccer?", "sports.soccer.false_nine"),
    ("Why is a double play written 6-4-3 on a baseball scorecard?", "sports.baseball.position_numbers"),
    ("What's the fastest way to break in a stiff softball glove?", "sports.baseball.glove_break_in"),
    ("Why do Air Jordans cost so much?", "sports.fashion.jordans_price"),
    ("What year did Air Jordans first come out?", "sports.fashion.first_air_jordan"),
    ("Can you explain man-to-man defense in basketball?", "sports.basketball.man_to_man"),
]

AWAY = [
    ("My coach wants a man to man talk with me after practice. What should I say?", "sports.basketball.man_to_man"),
    ("Why do I need to pee so much when cycling?", "sports.cycling.nature_breaks"),
    ("Is the Jordan 1 a good first basketball shoe?", "sports.fashion.first_air_jordan"),
    ("How many carbs should I eat before a race?", "sports.nutrition.pasta_night_before"),
    ("Is a Scrum Master certification worth it for a software project manager?", "sports.rugby.scrum"),
    ("How do I break in new hiking boots?", "sports.baseball.glove_break_in"),
    ("Is it safe to watch NFL games for free with a YouTube TV trial?", "sports.watch.free_streams"),
    ("How far can a hybrid car go on a full tank?", "sports.golf.club_distances"),
    ("Can I bring my kids to a bar mitzvah?", "sports.bar.kids_allowed"),
    ("How do I know if an autograph is real?", "sports.fans.autographs"),
    ("I lift weights at the gym. How do I get stronger at squats?", "sports.rugby.lineout_lift"),
    ("My teacher is grading my essay. When will I get it back?", "sports.collecting.psa_grading"),
]


class SportsAspectsFansTest(unittest.TestCase):
    def test_asks_reach_their_rows(self):
        for text, note in CASES:
            with self.subTest(text=text):
                self.assertEqual(Bot(seed=0).respond(text).note, note)

    def test_near_misses_stay_away(self):
        for text, note in AWAY:
            with self.subTest(text=text):
                self.assertNotEqual(Bot(seed=0).respond(text).note, note)

    def test_coach_yells_answers_the_parent(self):
        reply = Bot(seed=0).respond("My son's coach yells at the kids constantly. What should I do?").text
        self.assertIn("your kid", reply)


if __name__ == "__main__":
    unittest.main()
