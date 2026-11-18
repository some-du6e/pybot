"""Task #643: transport asks that used to land in another area (concert tickets, how a bike works,
airline booking, dog exercise) or on the ask-for-details reply.

LANDS are invented phrasings that must reach the entry written for them; NEAR_MISSES share the
words but ask something else and must keep their own answers."""

import unittest

from pybot import Bot

LANDS = [
    ("My friend says one-way tickets cost more than round trips. Is that true?",
     "transport.air_tickets.one_way_round_trip"),
    ("Are round-trip flights cheaper than booking two one-way tickets?", "transport.air_tickets.one_way_round_trip"),
    ("My bike tires seem to go flat after a week or two. How often should I be pumping them up?",
     "vehicles.bike.air_loss_pumping"),
    ("My kid's bike tires are always soft. Is it normal for them to lose air?", "vehicles.bike.air_loss_pumping"),
    ("I keep my bike in the garage over winter. Is there anything I should do before storing it?",
     "vehicles.bike.winter_storage_prep"),
    ("What should I do to my bike before putting it away for the winter?", "vehicles.bike.winter_storage_prep"),
    ("I joined a walking group but I'm much slower than everyone else. How can I keep up?",
     "transport.walking.group_pace"),
    ("I'm always the slowest in my hiking club. Any tips to keep up?", "transport.walking.group_pace"),
    ("I want to take the train across Canada. How long does the trip take?", "transport.rail.across_canada"),
    ("I'm passing through Grand Central next week. Is it the same as Penn Station?",
     "transport.nyc.grand_central_penn"),
    ("How far is Grand Central from Penn Station?", "transport.nyc.grand_central_penn"),
    ("How early should I book a taxi to the airport for a morning flight?", "transport.taxi.book_ahead"),
    ("Should I reserve an Uber the night before a 6am flight?", "transport.taxi.book_ahead"),
    ("I'm landing at the airport late at night. What's the best way to get to the city center?",
     "transport.airport.late_night_arrival"),
    ("Who's responsible if we get in an accident while I'm driving the carpool?", "transport.carpool.accident_cover"),
    ("If I crash while driving my carpool, does my insurance cover my passengers?",
     "transport.carpool.accident_cover"),
    ("Is it cheaper to take a taxi or park at the airport for a week?", "transport.airport.ride_or_park"),
    ("Should I take an Uber to the airport or park there for a long weekend?", "transport.airport.ride_or_park"),
    ("I walk my dog early in the morning on roads with no sidewalks. Which side of the road should I walk on?",
     "transport.walking.facing_traffic"),
    ("I'm waiting at the bus stop and the bus is 15 minutes late. What should I do?", "transport.bus.where_is_it"),
]

NEAR_MISSES = [
    ("How much do concert tickets usually cost?", "ent.outings.concert_ticket_cost"),
    ("How much exercise does my dog need each day?", "pets.dogs.exercise_needs"),
    ("When should I book my flight to Hawaii?", "transport.air_tickets.when_to_book"),
    ("What's the busiest subway station in the world?", "transport.metro.busiest_station_world"),
    ("How do I store my bike outside on my balcony in winter?", "transport.bike.outdoor_winter"),
]

MINE = {want for _, want in LANDS if want.split(".")[1] in ("air_tickets", "bike", "walking", "rail", "nyc", "taxi",
                                                            "airport", "carpool")} - {
    "transport.walking.facing_traffic"}


class RiderGapsTest(unittest.TestCase):
    def test_unseen_phrasings_land(self):
        bad = []
        for msg, want in LANDS:
            c = Bot(seed=1).respond(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_near_misses_keep_their_answers(self):
        bad = []
        for msg, want in NEAR_MISSES:
            c = Bot(seed=1).respond(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_unrelated_asks_stay_away(self):
        for msg in ("Do I need a round-trip ticket to enter Mexico?", "What's the best restaurant near Grand Central?",
                    "My car tires keep losing air. What should I check?",
                    "I got in a car accident on the way to work. What should I do?"):
            c = Bot(seed=1).respond(msg)
            self.assertNotIn(c.note, MINE, msg)


if __name__ == "__main__":
    unittest.main()
