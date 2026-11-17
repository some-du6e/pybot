"""Getting ready for a trip with no place named (knowledge/travel/trip_prep.py, task #296).
All messages are invented."""

import unittest

from pybot import Bot

# (message, entry id the reply must come from)
HITS = [
    ("Next month will be my first time traveling abroad. What should I know?", "travel.prep.first_trip_abroad"),
    ("We have never been out of the country before. Any advice for our trip?", "travel.prep.first_trip_abroad"),
    ("I'm going overseas for the first time and feel nervous. How do I prepare?",
     "travel.prep.first_trip_abroad"),
    ("I want to learn a few phrases before my vacation. Where do I start?", "travel.prep.learn_phrases"),
    ("Which basic phrases should a tourist know before a trip?", "travel.prep.learn_phrases"),
    ("We're going on holiday abroad this summer. Do we need to learn the language?", "travel.prep.need_the_language"),
    ("Can I get by with English on a trip to Brazil?", "travel.prep.need_the_language"),
    ("How do you spot a tourist trap when you travel?", "travel.prep.tourist_traps"),
    ("How can I avoid paying tourist prices at markets on vacation?", "travel.prep.tourist_traps"),
    ("What's the safest way to carry my passport while sightseeing?", "travel.prep.valuables"),
    ("Is a money belt worth it for a backpacking trip?", "travel.prep.valuables"),
    ("Any tips for building an itinerary for a ten day vacation?", "travel.prep.itinerary"),
    ("Any tips for planning a trip with lots of stops?", "travel.prep.itinerary"),
    ("Which guidebook should I buy for my trip?", "travel.prep.guidebooks_apps"),
    ("We're renting a cabin in the mountains. What clothes should we bring?", "travel.prep.mountain_packing"),
    ("What should I wear on a trip to the Rockies in June?", "travel.prep.mountain_packing"),
    ("We're spending a week at the beach. What activities are there besides swimming?",
     "travel.prep.beach_activities"),
    ("What can we do at the beach with two young kids?", "travel.prep.beach_activities"),
    ("Can you suggest a good day trip for this Saturday?", "travel.prep.day_trip_ideas"),
    ("We're renting a cottage by the seaside. What local food should we try?", "travel.prep.beach_food"),
    ("How many toiletries should I bring for a two week trip?", "travel.prep.toiletries"),
    ("I always forget toiletries when I travel. What do I need?", "travel.prep.toiletries"),
]

# Souvenir asks that point back with "things I can get" take the place's souvenirs cell.
SOUVENIR_CELLS = [
    ("We're off to Thailand next month and want souvenirs. What are some practical things we could buy?",
     "thailand.souvenirs"),
    ("I want to bring gifts home from Greece. What are some useful items I can get?", "greece.souvenirs"),
]

# Near misses: these must not get any trip_prep entry.
MISSES = [
    "My coworker barely speaks English. How can we communicate better?",
    "My mechanic overcharged me for brakes. What should I do?",
    "Where should I keep valuables at home in case of a fire?",
    "What is the tallest mountain in North America?",
    "What gear do I need for a mountain biking trip?",
    "What should I pack for a beach vacation?",
    "Which beach destinations are best in winter?",
    "My first trip abroad is coming up. Which country should I visit?",
    "I'm planning a road trip. How much will gas cost?",
    "Should I learn Python or JavaScript first?",
    "What games can we play at a beach party?",
    "What food should I pack in the cooler for a beach day?",
    "Where can I donate toiletries to a shelter?",
]


class TripPrepTest(unittest.TestCase):
    def test_hits(self):
        for msg, note in HITS:
            c = Bot(seed=0).respond(msg)
            self.assertEqual(c.note, note, "%s -> %s %s" % (msg, c.module, c.note))

    def test_souvenir_cells(self):
        for msg, note in SOUVENIR_CELLS:
            c = Bot(seed=0).respond(msg)
            self.assertEqual(c.note, note, "%s -> %s %s" % (msg, c.module, c.note))

    def test_misses(self):
        for msg in MISSES:
            c = Bot(seed=0).respond(msg)
            self.assertFalse((c.note or "").startswith("travel.prep."), "%s -> %s" % (msg, c.note))


if __name__ == "__main__":
    unittest.main()
