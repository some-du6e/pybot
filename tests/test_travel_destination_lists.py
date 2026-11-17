"""Destination list asks ("What are some popular destinations in Italy?") get the place's
attractions cell; near misses stay with other modules."""

import unittest

from pybot import Bot

MOD = "travel_destinations"

PLACES = ["Italy", "Mexico", "Greece", "Spain", "Japan", "France", "Thailand", "Peru", "Paris", "London",
          "Tokyo", "New York", "Hawaii", "India", "Australia"]

PHRASINGS = [
    "We're taking a trip to {X} in May. What are some popular destinations there?",
    "Any good vacation spots in {X} you'd recommend?",
    "Heading to {X} soon, where are the tourist hotspots?",
    "Where to go in {X} on a first visit?",
    "Which regions of {X} are worth the trip?",
    "What are the best areas to visit in {X}?",
    "My partner and I are visiting {X}. Which cities should we see?",
    "Can you suggest some must-visit destinations in {X} for a week-long holiday?",
]

NEAR_MISSES = [
    "What are some popular honeymoon destinations?",
    "What are some family-friendly destinations in the US?",
    "I live in Spain. Where should I travel?",
    "Is Italy a good destination for a family vacation?",
    "We're planning a destination wedding in Mexico. Any advice?",
    "What are the biggest cities in Japan?",
    "Heading to Japan next week, what are some good spots for ramen?",
    "Are there any areas I should avoid in Mexico City?",
    "What are the best ski destinations in Switzerland?",
    "Can I use my phone as a wifi hotspot in Japan?",
    "What are some off-the-beaten-path destinations in Italy?",
    "I'm moving to Portugal next year. What are the best areas to live?",
]


class DestinationListTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=5).respond(msg)

    def test_matrix_gets_attractions(self):
        for place in PLACES:
            for p in PHRASINGS:
                msg = p.replace("{X}", place)
                c = self.ask(msg)
                self.assertEqual(c.module, MOD, msg)
                self.assertTrue(c.note.endswith(".attractions"), (msg, c.note))

    def test_country_answer_names_its_cities(self):
        c = self.ask("I'm going to Italy this fall. What are some popular destinations?")
        self.assertIn("Florence", c.text)
        c = self.ask("Planning a holiday in Mexico. Any popular vacation spots?")
        self.assertIn("Tulum", c.text)

    def test_specific_aspect_beats_destination_noun(self):
        self.assertEqual(self.ask("Going to Hawaii next month, any good spots for snorkeling?").note, "hawaii.beaches")
        self.assertEqual(self.ask("Visiting Rome soon. Where to go for the best food?").note, "rome.food")
        self.assertEqual(self.ask("Which destinations in Greece have the best beaches?").note, "greece.beaches")

    def test_ambiguous_place_after_sightseeing_verb(self):
        self.assertEqual(self.ask("What to do in Paris?").note, "paris.attractions")
        self.assertEqual(self.ask("Where should I stay in Paris?").note, "paris.stay")
        self.assertEqual(self.ask("What should I see in Florence?").note, "florence.attractions")
        self.assertNotEqual(self.ask("My friend Florence lives in Paris. What should I get her?").module, MOD)

    def test_near_misses_stay_off(self):
        for msg in NEAR_MISSES:
            self.assertNotEqual(self.ask(msg).module, MOD, msg)


if __name__ == "__main__":
    unittest.main()
