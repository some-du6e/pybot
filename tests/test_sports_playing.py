"""Game-day food and drink, formations, positions that name a sport, events named before "How does
it work?", injuries in the context and training plans (pybot/modules/sports.py, playing.py)."""

import unittest

from pybot import Bot


class SportsPlayingTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=7).respond(msg)

    def says(self, msg, note, *needles):
        c = self.ask(msg)
        self.assertEqual((c.module, c.note), ("sports", note), "%s -> %s" % (msg, c.text[:80]))
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def not_note(self, msg, prefix):
        c = self.ask(msg)
        self.assertFalse(c.module == "sports" and c.note.startswith(prefix), "%s -> %s" % (msg, c.note))

    def test_food_by_when(self):
        self.says("I've got a lacrosse game this afternoon. What should I eat before it?", "generic.nutrition",
                  "two to four hours")
        self.says("Our softball game is early tomorrow morning. What's a good breakfast?", "generic.nutrition_breakfast",
                  "oatmeal")
        self.says("What should my son eat the night before his hockey tournament?", "generic.nutrition_night",
                  "carb-rich dinner")
        self.says("We have three volleyball games in one day. What should we eat between games?",
                  "generic.nutrition_during", "every couple of hours")
        self.says("What's the best thing to eat after a rugby match?", "generic.nutrition_after", "chocolate milk")
        self.says("It's my turn to bring snacks for my son's baseball team. What should I bring?",
                  "generic.nutrition_snacks", "Orange slices")
        self.says("I play field hockey. What should I eat during the season?", "generic.nutrition_daily", "palm-sized")

    def test_food_a_sport_holds_wins(self):
        self.says("I'm running a 10K on Sunday. What should I eat the night before?", "10k.nutrition_night")

    def test_drinks(self):
        self.says("How much water should I drink during a basketball game?", "generic.hydration", "sports drink")
        self.says("Is Gatorade better than water for my kid's soccer practice?", "generic.hydration", "Pale yellow")

    def test_food_near_misses(self):
        self.not_note("I play rugby and want to bulk up. What should I eat?", "generic.nutrition")
        self.not_note("I'm hosting a Super Bowl party. What should I serve to eat?", "generic.nutrition")
        self.not_note("I'm going to my first baseball game. What should I eat there?", "generic.nutrition")
        self.not_note("I have a big exam tomorrow. What should I eat before it?", "generic.nutrition")

    def test_formations(self):
        self.says("I'm a soccer coach. Can you explain the 4-2-3-1 formation?", "soccer.formation", "holding midfielders")
        self.says("Is a 3-5-2 a good formation for my team?", "soccer.formation", "wingbacks")
        self.says("What formation should my U12 soccer team play?", "soccer.formations", "4-3-3")
        self.says("I coach youth basketball. What formation should we use on defense?", "basketball.formations",
                  "man-to-man")
        self.says("I'm new to volleyball. What rotation should our team run?", "volleyball.skill", "5-1")

    def test_formation_near_misses(self):
        for msg in ("What is 4 + 4 / 2?", "Is 5 4 1 a prime number?", "My zip code starts with 4 3 3. Is that the east?"):
            c = self.ask(msg)
            self.assertNotEqual(c.module, "sports", msg)

    def test_positions_name_the_sport(self):
        self.says("I'm a shooting guard. How can I get better at shooting?", "basketball.skill")
        self.says("I'm the libero on my team. How do I pass better?", "volleyball.skill")
        self.says("I'm a goaltender. Any tips for tracking the puck?", "hockey.skill")

    def test_event_in_the_context(self):
        self.says("My friends are obsessed with the Stanley Cup playoffs. How does it work?", "hockey.event:stanley cup")
        self.says("I keep hearing about March Madness. How does it work?", "basketball.event:march madness")

    def test_injury_in_the_context(self):
        self.says("I banged my knee at football practice. How should I treat it?", "generic.injury_care", "RICE")

    def test_training_plans(self):
        self.says("I'm getting ready for my first triathlon. How should I plan my training?", "triathlon.training")
        self.says("I'm doing my first marathon in May. How do I keep from hitting the wall?", "marathon.skill",
                  "30 to 60 grams")


if __name__ == "__main__":
    unittest.main()
