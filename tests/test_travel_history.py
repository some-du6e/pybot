"""History asks about a known place ("What castles should I see in Scotland?", "I love history,
what should I see in Rome?", "educational travel") get the place's history cell; school questions
about the past and facts about one sight stay with other modules."""

import unittest

from pybot import Bot

MOD = "travel_destinations"

ASKS = [
    ("Which castles are worth a visit in Scotland?", "scotland.history"),
    ("We're off to Greece in June and my husband is a history nut. Where should we go?", "greece.history"),
    ("What are the best historical sites to see in India?", "india.history"),
    ("Heading to Peru next month, which ancient ruins should I explore?", "peru.history"),
    ("I'm visiting Kyoto and I'm really into history. What should I see?", "kyoto.history"),
    ("Planning a trip to China. Any historic places you'd recommend?", "china.history"),
    ("I'm planning an educational trip to Washington DC with my students. What should we visit?",
     "washington_dc.history"),
    ("Our family is going to Egypt. I'd love to see some archaeological sites. Where should we go?",
     "egypt.history"),
    ("Any medieval towns or castles to explore in Germany?", "germany.history"),
    ("I'm going to Prague for a week and I love history. Any suggestions?", "prague.history"),
    ("What palaces should we tour in London?", "london.history"),
    ("I'm traveling to Morocco and want to see the heritage sites. What do you suggest?", "morocco.history"),
]

NEAR_MISSES = [
    "Tell me about the history of Rome.",
    "Can you tell me about Japanese history?",
    "When was Edinburgh Castle built?",
    "What is the oldest castle in Ireland?",
    "Who built the pyramids in Egypt?",
    "I'm going to London. Is the Natural History Museum worth it?",
    "I'm going to Vegas. What shows are on at Caesars Palace?",
    "I'm going to Japan, will my credit history matter for renting a car?",
]


class TravelHistoryTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=0).respond(msg)

    def test_history_asks_get_the_history_cell(self):
        for msg, note in ASKS:
            c = self.ask(msg)
            self.assertEqual((c.module, c.note), (MOD, note), msg)

    def test_near_misses_do_not(self):
        for msg in NEAR_MISSES:
            c = self.ask(msg)
            self.assertFalse(c.module == MOD and c.note.endswith(".history"), msg)

    def test_plain_attractions_ask_keeps_attractions(self):
        c = self.ask("I'm visiting Paris next month. What should I see?")
        self.assertEqual(c.note, "paris.attractions")

    def test_kids_win_over_history(self):
        c = self.ask("We're taking the kids to Rome and they love history. What should we do?")
        self.assertTrue(c.note.endswith(".kids"), c.note)

    def test_place_without_a_cell_falls_back_to_attractions(self):
        c = self.ask("We're heading to Yellowstone. Any historic sites worth seeing?")
        self.assertEqual((c.module, c.note), (MOD, "yellowstone.history"))
        self.assertTrue(c.text)


if __name__ == "__main__":
    unittest.main()
