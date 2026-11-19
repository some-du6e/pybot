"""Task #928: transport asks after a personal sentence from another area
(knowledge/transport/context_asks.py). LANDS are invented messages, none from the eval sets, whose
context points at another area (a job, a parent, a pet, a diet) and whose ask is about transport;
NEAR_MISSES share the words but ask something else."""

import unittest

from pybot import Bot

PREFIX = ("transport.license.", "transport.driving.seat_posture", "transport.air.special_meal",
          "transport.transit.pets_carrier", "transport.commute.transit_vs_parking_cost",
          "transport.parking.blocked_driveway", "transport.car.three_car_seats")

LANDS = [
    ("I'm starting a new job at the clinic next month. How long does it take to get a driver's license?",
     "transport.license.how_long"),
    ("My son turns 16 in the spring. How long does it usually take to get a license?", "transport.license.how_long"),
    ("My aunt is flying in from Mexico. Can she drive here with her Mexican license?",
     "transport.license.foreign_visitor"),
    ("Is my UK licence valid in America?", "transport.license.foreign_visitor"),
    ("My cousins are visiting from Germany. Do they need an international driving permit to rent a car?",
     "transport.license.foreign_visitor"),
    ("We just moved from Ohio to Arizona. How long do I have to get an Arizona driver's license?",
     "transport.license.convert_after_move"),
    ("I'm relocating to Virginia for work. Can I exchange my German license there?",
     "transport.license.convert_after_move"),
    ("I sit at a desk all day and then drive an hour home. What's the right seat position for my lower back?",
     "transport.driving.seat_posture"),
    ("My chiropractor says my posture is bad. How should I adjust the driver's seat?",
     "transport.driving.seat_posture"),
    ("I went vegetarian this year. Can I get a vegetarian meal on a long haul flight?", "transport.air.special_meal"),
    ("My son has a nut allergy. Do airlines offer a special meal if we ask?", "transport.air.special_meal"),
    ("Our vet is across town and I don't drive. Can I take my cat on the bus in her carrier?",
     "transport.transit.pets_carrier"),
    ("Are small dogs allowed on city buses?", "transport.transit.pets_carrier"),
    ("My office is downtown. Is the train cheaper than paying for a parking garage every day?",
     "transport.commute.transit_vs_parking_cost"),
    ("My neighbor's guests keep blocking my driveway. Is that illegal?", "transport.parking.blocked_driveway"),
    ("We're having our third baby in May. Which SUVs fit three car seats?", "transport.car.three_car_seats"),
]

NEAR_MISSES = [
    "How long is my driver's license valid for?",
    "How long does the driving test take?",
    "My daughter got married. How does she change the name on her license?",
    "How do I install my toddler's car seat?",
    "My back hurts after gardening. What stretches help?",
    "Can I bring my own food through airport security?",
    "What are good vegan restaurants near the airport?",
    "Can I bring my dog on the subway?",
    "Is it cheaper to fly or drive to Florida?",
    "How do I fix the cracks in my driveway?",
    "What's the best way to shovel a long driveway?",
    "Which car seat is safest for a newborn?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class TransportContextAsksTest(unittest.TestCase):
    def test_unseen_phrasings_land(self):
        bad = []
        for msg, want in LANDS:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertEqual(bad, [])

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = ask(msg)
            if (c.note or "").startswith(PREFIX):
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
