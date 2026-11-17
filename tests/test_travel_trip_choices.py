"""Trip choices and verdicts (task #606, knowledge/travel/trip_choices.py): guided tours, sightseeing
buses, the Chicago river cruise, the Navigo pass, hotel or Airbnb, gifts for hosts and coworkers, small
souvenirs, overnight hikes and toiletries. Also "see Paris" as a trip cue for an ambiguous name, and
the booking pointer leaving "a hotel or an Airbnb?" to the answer.

LANDS are messages written for these entries; NEAR_MISSES share a trigger word with them but ask
something else."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


LANDS = [
    ("Should we hire a guide for Pompeii or just walk around ourselves?", "travel.tour.guided_or_own"),
    ("Is a guided tour of the Alhambra worth the money?", "travel.tour.guided_or_own"),
    ("Are the hop-on hop-off buses in Lisbon worth it or a waste of money?", "travel.tour.hop_on_hop_off"),
    ("Is the river cruise in Chicago worth doing on a cold day?", "travel.chicago.architecture_cruise"),
    ("We land in Paris on a Thursday. Should we still get a Navigo pass?", "travel.paris.navigo"),
    ("For five nights in Lisbon, is an Airbnb better than a hotel?", "travel.stay.hotel_or_rental"),
    ("Should I book a hotel or a vacation rental for our week in Maui?", "travel.stay.hotel_or_rental"),
    ("I'm doing a homestay in Japan this summer. What gift should I bring my host mom?",
     "travel.gift.host_family"),
    ("Any ideas for treats to bring back from Hawaii for my coworkers?", "travel.gift.coworkers"),
    ("What can I bring home for the office after my trip to Korea?", "travel.gift.coworkers"),
    ("I'm traveling with just a backpack. What souvenirs from Peru are light enough to carry?",
     "travel.souvenir.small_light"),
    ("We're planning a two day hike in the Smokies with one night at a shelter. What gear should we carry?",
     "travel.pack.overnight_hike"),
    ("My toiletries take up half my suitcase on every trip. How do I pack less?", "travel.pack.toiletries_less"),
]

NEAR_MISSES = [
    "How do I become a tour guide?",
    "My coworker keeps taking credit for my work. How do I handle it?",
    "What's a good gift for a coworker who is retiring?",
    "Is it worth buying a hotel or an apartment as an investment?",
    "My shampoo leaves my hair greasy. Should I use less?",
    "What's a good light dinner after a long hike?",
    "Should I bring a small gift when visiting my friend's parents for dinner?",
    "What should I pack for a day hike?",
    "I'm backpacking through Europe this summer. What should I pack?",
    "How do I host a family reunion?",
]

PREFIXES = ("travel.tour.", "travel.chicago.", "travel.paris.navigo", "travel.stay.hotel_or_rental", "travel.gift.",
            "travel.souvenir.small_light", "travel.pack.")


class TripChoicesTest(unittest.TestCase):
    def test_lands(self):
        for msg, want in LANDS:
            with self.subTest(msg=msg):
                self.assertEqual(ask(msg).note, want)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = ask(msg).note or ""
                self.assertFalse(note.startswith(PREFIXES), note)

    def test_coworker_treat_names_the_place(self):
        self.assertIn("KitKat", ask("What should I bring back from Tokyo for my coworkers?").text)

    def test_see_paris_is_a_trip(self):
        self.assertEqual(ask("Is three days enough to see Paris?").note, "paris.duration")


if __name__ == "__main__":
    unittest.main()
