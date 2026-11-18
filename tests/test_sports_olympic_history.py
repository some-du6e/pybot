"""Olympic history facts (knowledge/sports/facts_olympic_history.py), Pilates cells
(knowledge/sports/pilates_more.py), asks that only point back at the context ("Is that true?"), and
live-looking words used in another sense ("How do the judges score it?")."""

import unittest

from pybot import Bot

# (message, note, a phrase the reply must hold)
CASES = [
    ("My nephew wants to know if the Olympic flame ever went out. Has it?", "olympics.fact", "Montreal 1976"),
    ("Has the Olympic torch ever been blown out by the wind?", "olympics.fact", "Montreal 1976"),
    ("We watched the torch relay go through our town. How long does the torch relay last?", "olympics.fact",
     "two to four months"),
    ("How does the Olympic flame travel overnight?", "olympics.fact", "miner's safety lanterns"),
    ("Who gets to light the cauldron at the Olympics?", "olympics.fact", "final torchbearer"),
    ("My uncle says Hitler started the Olympic torch relay. Is that true?", "olympics.fact", "Berlin 1936"),
    ("Who came up with the Olympic torch relay?", "olympics.fact", "Carl Diem"),
    ("Why are Russian athletes competing without their flag at the Olympics?", "olympics.fact", "doping program"),
    ("Why did so many countries boycott the Olympics in 1984?", "olympics.fact", "Afghanistan"),
    ("What happened at the Munich Olympics in 1972?", "olympics.fact", "Black September"),
    ("How do Olympic officials catch athletes who use steroids?", "olympics.fact", "biological passport"),
    ("How does the Paralympics classification system work?", "paralympics.fact", "T11"),
    ("What is murderball?", "rugby.fact", "four a side"),
    ("How are figure skaters judged at the Olympics?", "figure_skating.fact", "nine judges"),
    ("Why do some tennis players shriek when they hit the ball?", "tennis.fact", "breathing"),
    ("I've been doing Pilates for three weeks. How long before I see results?", "pilates.fact", "10 sessions"),
    ("How many times a week should I do Pilates to get stronger?", "pilates.frequency_train", "two or three"),
    ("Does Pilates help with lower back pain?", "pilates.benefits", "back"),
]

# Near misses: these keep their own answers.
NOT_NOTES = [
    ("Who failed a drug test at the Olympics?", "biological passport"),
    ("Who won the most medals at the 1972 Olympics in Munich?", "Black September"),
    ("Why is Russia so good at gymnastics?", "doping program"),
    ("How do they choose host cities for the Olympics?", "miner's"),
    ("Can you help with my backhand in tennis?", "Pilates"),
]


class OlympicHistoryTest(unittest.TestCase):
    def test_cases(self):
        for msg, note, phrase in CASES:
            c = Bot(seed=0).respond(msg)
            self.assertEqual((msg, c.module, c.note), (msg, "sports", note))
            self.assertIn(phrase.lower(), c.text.lower(), msg)

    def test_near_misses(self):
        for msg, phrase in NOT_NOTES:
            c = Bot(seed=0).respond(msg)
            self.assertNotIn(phrase.lower(), c.text.lower(), msg)

    def test_judges_and_results_are_not_live(self):
        for msg in ["How do the judges score a gymnastics routine at the Olympics?",
                    "I started Pilates last week. How long until I see results?"]:
            self.assertNotEqual(Bot(seed=0).respond(msg).note, "generic.live", msg)


if __name__ == "__main__":
    unittest.main()
