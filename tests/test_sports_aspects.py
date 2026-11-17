"""Everyday sports asks the sport x aspect cells miss (pybot/knowledge/sports/aspects_play.py and
aspects_fan.py): gear that won't fit, a technique that keeps failing, what a position does, why
tennis says love, a city's rivalry, the famous doping cases, splitting a pay-per-view.

Every message is invented. ROUTES must reach the named entry (or sports-module fact) and say the
given words; NEAR_MISSES share a trigger word but ask something else and must stay out.
"""

import unittest

from pybot import Bot

ROUTES = [
    ("My daughter's mouth guard keeps slipping during lacrosse, how do we make it fit better?",
     "sports.gear.mouthguard_fit", "boil-and-bite"),
    ("Do kids need to drink anything during a soccer tournament?", "sports.hydration.during_games", "sports drink"),
    ("Why does a triple axel have three and a half turns?", "sports.skating.axel_half_turn", "forward"),
    ("What's the big rivalry in Boston?", "sports.rivalry.city_boston", "Yankees"),
    ("I moved to Manchester, what's the derby everyone talks about?", "sports.rivalry.city_manchester", "City"),
    ("We're visiting our son at college this fall, which games should we try to see on campus?",
     "sports.college.campus_game_visit", "football"),
    ("How do I stop water going up my nose when I do flip turns?", "sports.swimming.water_up_nose", "nose"),
    ("My swim goggles keep fogging up. How do I fix that?", "sports.swimming.goggles_fog_leak", "anti-fog"),
    ("Why do hockey players get sent to the penalty box?", "sports.hockey.penalties", "two-minute"),
    ("Everyone yells when we get a power play. What is that in hockey?", "sports.hockey.power_play", "penalty box"),
    ("How can I tell how old my dad's wooden tennis racquet is?", "sports.collecting.vintage_racket_date", "stamp"),
    ("Why is zero called love in tennis?", "sports.tennis.love_zero", "zero"),
    ("Why does tennis scoring go 15, 30, 40 instead of 45?", "sports.tennis.scoring_15_30_40", "clock"),
    ("Our U12 team keeps conceding on the counter attack. How do we defend better?",
     "sports.soccer.defend_counter", "back line"),
    ("My son is playing catcher this season. What does a catcher do?", "sports.baseball.catcher_role",
     "home plate"),
    ("I'm new to golf. Which clubs do I need to start?", "sports.golf.beginner_clubs", "putter"),
    ("Can I host a pay-per-view boxing party and have friends pay me back?", "sports.watch.ppv_home_split",
     "commercial license"),
    ("How much money does Michael Jordan make from Nike?", "sports.basketball.jordan_nike_money", "Jordan Brand"),
    ("What was so special about Phelps at the 2008 Games?", "sports.olympics.phelps_2008", "Spitz"),
    ("What's the Olympic record in the 100 meter dash?", "track.fact", "9.63"),
    ("Which Olympic doping case was the worst?", "olympics.fact", "Sochi"),
    ("My butt hurts after spin class. Is that normal?", "sports.cycling.saddle_sore", "saddle"),
    ("My serve keeps hitting the net. What am I doing wrong?", "sports.tennis.serve_into_net", "toss"),
    ("My son throws a fit whenever his basketball team loses. How do I teach him to be a good sport?",
     "sports.sportsmanship.teach_kid", "handshake"),
]

NEAR_MISSES = [
    "My dentist says I need a mouth guard for grinding my teeth at night. Is it worth it?",
    "What are some fun drinking games for a party?",
    "How much water should my dog drink after a game of fetch?",
    "I hate the cold in Chicago, any tips for winter?",
    "What are some good games to play with college friends at a party?",
    "My ski goggles keep fogging, what can I do?",
    "These new video games are dope, which one should I buy?",
    "I keep tripping on ice when I walk to work. Any tips?",
    "I love tennis, why is it so popular?",
    "Can I keep bread on the counter overnight?",
    "Which golf club should I use for a 150 yard shot?",
    "How much do Air Jordans cost?",
    "Can I reserve a table at the bar for my birthday?",
    "My butt hurts after a long car ride. Why?",
    "I serve tables at a restaurant and my feet hurt. Tips?",
    "My son throws tantrums when I take away his video games. Help?",
    "I yelled at the umpire after we lost again. How do I handle losing better?",
    "What does a slashing penalty mean in hockey?",
]

OURS = ("sports.gear.mouthguard", "sports.hydration.during", "sports.skating.axel", "sports.rivalry.city",
        "sports.college.campus", "sports.swimming.water_up", "sports.swimming.goggles", "sports.hockey.p",
        "sports.collecting.vintage", "sports.tennis.", "sports.soccer.defend_counter", "sports.baseball.",
        "sports.golf.beginner_clubs", "sports.watch.", "sports.basketball.jordan_nike", "sports.olympics.",
        "sports.cycling.saddle", "sports.sportsmanship.teach")


class SportsAspectsTest(unittest.TestCase):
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
