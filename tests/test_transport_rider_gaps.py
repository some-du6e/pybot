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
    ("Should I reserve a cab the night before my early flight?", "transport.taxi.book_ahead"),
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
    # asks with a twist the mode grid lacks
    ("I'm thinking of leasing a car instead of buying. What are the pros and cons?",
     "transport.car_buying.lease_or_buy"),
    ("I'm looking for a reliable car for my teenager. What would you recommend?", "transport.car_buying.teen_car"),
    ("What's the safest first car for a 16 year old?", "transport.car_buying.teen_car"),
    ("My flight was overbooked and they're asking for volunteers. Should I give up my seat?",
     "transport.air.overbooked"),
    ("The airline bumped me from my flight. What am I owed?", "transport.air.overbooked"),
    ("We're taking the Amtrak overnight with kids. Should we get a roomette?", "transport.rail.roomette_kids"),
    ("How many people fit in an Amtrak roomette?", "transport.rail.roomette_kids"),
    ("I'm thinking of using a bike share program. How does it work?", "transport.bike.share_how"),
    ("My son wants to ride his bike to school. At what age is it safe?", "transport.bike.kids_ride_alone_age"),
    ("Can my 9 year old bike to the park alone?", "transport.bike.kids_ride_alone_age"),
    ("I just moved to a city with great public transit. Should I sell my car?", "transport.car.sell_for_transit"),
    ("Do I really need a car if I live downtown with good transit?", "transport.car.sell_for_transit"),
    ("I'm planning to travel across the country by bus. Which bus companies are there?",
     "transport.coach.bus_companies"),
    ("My husband wants us to drive to Canada. Do we need passports?", "transport.border.drive_to_canada"),
    ("What documents do I need to drive into Mexico?", "transport.border.drive_to_canada"),
    ("I'm going to take a long road trip with my dog. How can I keep him comfortable in the car?",
     "transport.road_trip.dog_in_car"),
    ("How can I keep my dog calm on a long drive?", "transport.road_trip.dog_in_car"),
    ("I just bought my first car. How often do I need to change the oil?", "transport.car_care.oil_change"),
]

NEAR_MISSES = [
    ("How much do concert tickets usually cost?", "ent.outings.concert_ticket_cost"),
    ("How much exercise does my dog need each day?", "pets.dogs.exercise_needs"),
    ("When should I book my flight to Hawaii?", "transport.air_tickets.when_to_book"),
    ("What's the busiest subway station in the world?", "transport.metro.busiest_station_world"),
    ("How do I store my bike outside on my balcony in winter?", "transport.bike.outdoor_winter"),
    ("How often should I change my password?", "technology.security_aspects.change_passwords"),
    ("How much does a Citi Bike cost?", "transport.cycling.bike_share_cost"),
    ("My dog gets carsick on every car ride. What can I do?", "pets.dogs.car_sickness"),
    ("How do I sell my car privately?", "transport.car_buying.sell"),
    ("Is it better to lease or finance a new SUV?", "car.lease_buy"),
]

MINE = {want for _, want in LANDS} - {"transport.walking.facing_traffic", "transport.bus.where_is_it",
                                     "transport.car_care.oil_change"}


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
