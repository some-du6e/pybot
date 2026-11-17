"""Task #57: carpools and carpool lanes, transit as a commute, rules of the road, road-trip routes and
staying awake at the wheel.

LANDS are invented phrasings (none from the eval sets) that must reach the entry or cell written for
them; NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

MINE = ("carpool.cost", "carpool.downsides", "carpool.pros_cons", "carpool.worth", "carpool.rules", "transit.worth",
        "transit.downsides", "transport.car_buying.financing_options")
PREFIX = ("transport.rules.", "transport.road_trip.", "transport.commute.")

LANDS = [
    # carpool row
    ("I'm thinking about carpooling to save money. How much can I actually save?", "carpool.cost"),
    ("We're starting a carpool. How should we split the gas money?", "transport.carpool.split_gas"),
    ("I'm considering joining a carpool. What are the downsides?", "carpool.downsides"),
    ("Are there any drawbacks to carpooling with coworkers?", "carpool.downsides"),
    ("I'm thinking about carpooling. What are the pros and cons?", "carpool.pros_cons"),
    ("I'm considering carpooling with my neighbor. Is it a good idea?", "carpool.worth"),
    ("Is carpooling to work really worth it?", "carpool.worth"),
    ("Should I start carpooling to the office?", "carpool.worth"),
    ("I'm new to carpooling. What are the rules for the carpool lane?", "carpool.rules"),
    ("Is it legal to carpool with people I met online?", "carpool.rules"),
    # carpool lanes
    ("I'm wondering how many people you need to use the carpool lane.", "transport.rules.hov_occupancy"),
    ("Does a baby count as a passenger in the HOV lane?", "transport.rules.hov_occupancy"),
    ("What's the minimum number of riders for a diamond lane?", "transport.rules.hov_occupancy"),
    ("Can motorcycles use the carpool lane?", "transport.rules.hov_vehicles"),
    ("I just bought an electric car. Can I use the HOV lane by myself?", "transport.rules.hov_vehicles"),
    ("Can I drive alone in the carpool lane?", "transport.rules.hov_solo"),
    ("I got a ticket for driving solo in the carpool lane. How much is the fine?", "transport.rules.hov_fine"),
    ("What happens if you get caught in the HOV lane alone?", "transport.rules.hov_fine"),
    ("Are there apps that can match me with people to carpool with?", "transport.commute.carpool_apps"),
    # commuting
    ("I'm thinking about switching from driving to public transit for my commute. Is it worth it?", "transit.worth"),
    # No transit benefits cell: the examples list answers it (a cell lost a val reply to it).
    ("What are the benefits of using public transportation every day?", "transport.public_transit_benefits"),
    ("What are the disadvantages of public transport?", "transit.downsides"),
    ("I'm wondering how long the average commute is in the US.", "transport.commute.average_time"),
    ("My commute is 70 minutes each way. How long is too long?", "transport.commute.average_time"),
    # rules of the road
    ("When do I have to stop for a school bus?", "transport.rules.school_bus"),
    ("Is it illegal to pass a school bus with flashing red lights?", "transport.rules.school_bus"),
    ("I'm wondering if seat belts are required in the back seat.", "transport.rules.back_seat_belts"),
    ("Do passengers in the back have to wear a seatbelt?", "transport.rules.back_seat_belts"),
    ("I'm moving to a new state. Do I need to get a new driver's license?", "transport.rules.new_state_license"),
    ("How do I transfer my license after moving to another state?", "transport.rules.new_state_license"),
    ("I'm curious why some countries drive on the left.", "transport.rules.why_left"),
    ("Why does Japan drive on the left side of the road?", "transport.rules.why_left"),
    ("I'm wondering if it's illegal to use my phone while driving.", "transport.rules.phone_driving"),
    ("Is it legal to use my phone at a red light?", "transport.rules.phone_driving"),
    ("My daughter just got her license. What rules should I set for her?", "transport.rules.teen_first_solo"),
    ("I'm nervous about letting my 16 year old drive alone. Any advice?", "transport.rules.teen_first_solo"),
    # road trips
    ("I'm planning a road trip across the US. What's the best route?", "transport.road_trip.cross_country_route"),
    ("Which interstate should I take to drive coast to coast?", "transport.road_trip.cross_country_route"),
    ("How long does it take to drive across the country?", "transport.road_trip.cross_country_time"),
    ("How many days does a cross country road trip take?", "transport.road_trip.cross_country_time"),
    ("I'm planning a road trip along the West Coast. Which highway should I take?", "transport.road_trip.west_coast"),
    ("How long does it take to drive the Pacific Coast Highway?", "transport.road_trip.west_coast"),
    ("I'm planning an East Coast road trip. What's the best route?", "transport.road_trip.east_coast"),
    ("I'm planning a Route 66 road trip. How long is it?", "transport.road_trip.route_66"),
    ("I'm going on a long road trip. How can I stay awake while driving?", "transport.road_trip.stay_awake"),
    ("I always get sleepy on long drives. What helps?", "transport.road_trip.stay_awake"),
    # paying for a car
    ("I'm looking for a new car. What are the main types of car financing?", "transport.car_buying.financing_options"),
    ("I'm buying a car. What are my financing options?", "transport.car_buying.financing_options"),
]

NEAR_MISSES = [
    "I'm planning a trip to the West Coast. What cities should I visit?",
    "I'm moving across the country. How do I ship my car?",
    "I'm flying across the country next week. How long is the flight?",
    "My son rides the school bus. What are the rules?",
    "The school bus driver didn't stop for my kid this morning. What should I do?",
    "I'm buying a car seat for my toddler. Should it go in the back seat?",
    "Do airplanes have seat belts in every seat?",
    "I'm feeling tired after driving all day. How can I sleep better tonight?",
    "My baby falls asleep while driving. Is that ok?",
    "I'm driving in the UK next week. Any tips for driving on the left?",
    "I'm getting my teen car insurance. How much will it cost?",
    "I'm using a hands-free baby carrier. Is it allowed on planes?",
    "I'm moving to a new state. How do I find a good school?",
    "I'm a nurse moving to another state. How do I transfer my nursing license?",
    "What are some good apps for learning Spanish?",
    "I'm looking for a ride-sharing app like Uber. Which ones are good?",
    "I'm feeling tired all the time. What could be causing it?",
    "I'm thinking of starting a cross country running team. Any tips?",
    "I'm buying a house. What are my financing options?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


def mine(note):
    note = note or ""
    return note in MINE or note.startswith(PREFIX)


class TransportRulesTest(unittest.TestCase):
    def test_unseen_phrasings_land(self):
        bad = []
        for msg, want in LANDS:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = ask(msg)
            if mine(c.note):
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))


if __name__ == "__main__":
    unittest.main()
