"""Task #882: sports aspects the sport tables lack (pybot/knowledge/sports/aspects_more.py)."""

import unittest

from pybot import Bot

CASES = [
    ("My daughter plays basketball. Does she really need a mouthguard for that?", "sports.gear.mouthguard_need"),
    ("Should kids wear a mouth guard for soccer?", "sports.gear.mouthguard_need"),
    ("Is a MIPS helmet worth the extra money?", "sports.helmets.mips"),
    ("I was watching soccer and the ref pulled out a yellow card. What does that mean?", "sports.soccer.cards"),
    ("What happens when a player gets a red card?", "sports.soccer.cards"),
    ("My buddy said a player got a hat trick in hockey. What does that mean?", "sports.hockey.hat_trick_hats"),
    ("My friend says fans throw hats on the ice sometimes. Why do they do that?", "sports.hockey.hat_trick_hats"),
    ("I play rec volleyball. Are you allowed to kick the ball?", "sports.volleyball.kick"),
    ("What does the green jersey mean in the Tour de France?", "sports.cycling.tour_jerseys"),
    ("I coach a youth soccer team. How long should our practices be?", "sports.coaching.practice_length"),
    ("How often should a U10 basketball team practice?", "sports.coaching.practice_length"),
    ("One kid on my U9 team is a ball hog. How do I get him to share the ball?", "sports.coaching.ball_hog"),
    ("I coach a youth soccer team. What formation works best for 9-year-olds?", "sports.coaching.youth_formation"),
    ("My son got cut from his high school basketball team. How can I help him handle it?",
     "sports.kids.cut_from_team"),
    ("My daughter is trying out for volleyball. Does she need a sports physical first?",
     "sports.kids.sports_physical"),
    ("I get too loud on the sidelines at my kid's games. How can I be a better sports parent?",
     "sports.kids.sideline_parent"),
    ("I keep double faulting in tennis. How do I stop?", "sports.tennis.double_faults"),
    ("My forehand is okay but my backhand is weak. How do I hit a better backhand?", "sports.tennis.backhand"),
    ("We keep conceding goals from corner kicks. How should we defend corners?", "sports.soccer.defend_corners"),
    ("My son plays baseball. What is the hardest position to play?", "sports.baseball.hardest_position"),
    ("My son is starting soccer. Does he need cleats or can he wear sneakers?",
     "sports.soccer.cleats_vs_sneakers"),
    ("I'm going to a sports bar for the game. Is it rude to ask them to put my game on a TV?",
     "sports.bar.ask_for_game"),
    ("My uncle keeps mentioning the 1992 Dream Team. What was so special about it?",
     "sports.olympics.dream_team_1992"),
    ("My friend plays rugby. Is it more dangerous than American football?", "sports.rugby.vs_football_risk"),
]

# Near misses: these must not take the new rows.
AWAY = [
    ("What mouthguard should I buy for hockey?", "sports.gear.mouthguard_need"),
    ("How many feet high is a volleyball net under the rules?", "sports.volleyball.kick"),
    ("How long should my son practice piano each day?", "sports.coaching.practice_length"),
    ("My son wants to pass the ball better in soccer. Any tips?", "sports.coaching.ball_hog"),
    ("How can kids get in shape for soccer season?", "sports.coaching.youth_formation"),
    ("What's the best formation in soccer?", "sports.coaching.youth_formation"),
    ("Does my 2-year-old need a physical exam this year?", "sports.kids.sports_physical"),
    ("What does double fault mean in tennis?", "sports.tennis.double_faults"),
    ("My U14 team keeps getting caught on the counterattack after corners. How do we stop it?",
     "sports.soccer.defend_corners"),
    ("Should I wear studs or hoops to my interview?", "sports.soccer.cleats_vs_sneakers"),
    ("Which sports bar near me has the most TVs?", "sports.bar.ask_for_game"),
    ("My boss called our project group the dream team. How do I live up to that?",
     "sports.olympics.dream_team_1992"),
    ("My dad is a graduate. Why do graduates throw their caps in the air?", "sports.hockey.hat_trick_hats"),
]


class SportsAspectsMoreTest(unittest.TestCase):
    def test_asks_reach_their_rows(self):
        for text, note in CASES:
            with self.subTest(text=text):
                self.assertEqual(Bot(seed=0).respond(text).note, note)

    def test_near_misses_stay_away(self):
        for text, note in AWAY:
            with self.subTest(text=text):
                self.assertNotEqual(Bot(seed=0).respond(text).note, note)

    def test_hat_trick_outside_hockey_skips_the_hats(self):
        reply = Bot(seed=0).respond("My friend said a striker got a hat trick in soccer. What does that mean?").text
        self.assertIn("three goals", reply)
        self.assertNotIn("ice", reply)


if __name__ == "__main__":
    unittest.main()
