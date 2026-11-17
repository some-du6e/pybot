"""Fan culture and sports trivia (pybot/knowledge/sports/fan_culture.py) and athlete pay."""

import unittest

from pybot import Bot


class SportsFanCultureTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=17).respond(msg)

    def says(self, msg, note, *needles):
        c = self.ask(msg)
        self.assertEqual(c.note, note, "%s -> %s %s" % (msg, c.module, c.text[:80]))
        for n in needles:
            self.assertIn(n, c.text, msg)

    def not_note(self, msg, note):
        c = self.ask(msg)
        self.assertNotEqual(c.note, note, "%s -> %s" % (msg, c.text[:80]))

    def test_trivia(self):
        self.says("What are the fiercest rivalries in sports history?", "sports.rivalries", "El Clasico")
        self.says("What's the biggest underdog story in sports?", "sports.upsets", "Miracle on Ice")
        self.says("Do pro athletes have weird superstitions?", "sports.superstitions", "playoff beards")
        self.says("Which sports trophy is the most iconic?", "sports.trophies", "Stanley Cup")
        self.says("What's the most famous mascot in baseball?", "sports.mascots", "Phanatic")
        self.says("Can you give me an inspirational sports quote?", "sports.quotes", "Gretzky")
        self.says("Where is the Pro Football Hall of Fame?", "sports.hall_of_fame", "Canton")
        self.says("Who's the best coach of all time in basketball?", "sports.greatest_coach", "Wooden")

    def test_fan_life(self):
        self.says("Where can I buy an official jersey for my son?", "sports.authentic_jersey", "Fanatics")
        self.says("I want to start collecting baseball cards with my kids. Where do we begin?",
                  "sports.card_collecting_start", "penny sleeves")
        self.says("What's a signed LeBron James jersey worth?", "sports.memorabilia_value", "authentication")
        self.says("We're tailgating before the game on Saturday. What should we bring?", "sports.tailgating", "canopy")
        self.says("Is betting on sports legal in the US?", "sports.betting", "2018")
        self.says("Why do some people say soccer and others say football?", "sports.soccer_name", "association football")
        self.says("How much do professional athletes make?", "generic.paid", "endorsements")

    def test_near_misses(self):
        self.not_note("My kids have a terrible sibling rivalry. What can I do?", "sports.rivalries")
        self.not_note("What's the value of playing team sports for kids?", "sports.memorabilia_value")
        self.not_note("Is a car worth fixing at 200,000 miles?", "sports.memorabilia_value")
        self.not_note("How do I become a better coach for my daughter's team?", "sports.greatest_coach")
        self.not_note("My stomach is upset after the game. What should I eat?", "sports.upsets")
        c = self.ask("Tell me about Michael Jordan.")
        self.assertEqual(c.note, "michael_jordan.bio")


if __name__ == "__main__":
    unittest.main()
