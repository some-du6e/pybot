"""Task #84: owning and driving a car (knowledge/transport/car_owner.py), plus car seats and staying
awake at the wheel, which other modules used to take.

LANDS are invented phrasings (none from the eval sets) that must reach the entry written for them;
NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

PREFIX = "transport.car_owner."

LANDS = [
    ("We have a baby due in March. Which car seat should we buy?", "transport.car_owner.choose_car_seat"),
    ("Is it safe to use a secondhand car seat from my cousin?", "transport.car_owner.choose_car_seat"),
    ("How do I know if my son's car seat is installed tight enough?", "transport.car_owner.install_car_seat"),
    ("My toddler is 3. What type of car seat does she need now?", "transport.driving.car_seats"),
    ("The TPMS warning came on this morning. Can I still drive to work?", "transport.car_owner.tire_pressure_light"),
    ("What pressure should my car tires be at?", "transport.car_owner.check_tire_pressure"),
    ("The battery light on my dashboard just lit up. Is that serious?", "transport.car_owner.battery_light"),
    ("How many miles can I go once the gas light comes on?", "transport.car_owner.low_fuel_light"),
    ("My truck keeps stalling at red lights. Any idea why?", "transport.car_owner.stalling"),
    ("My car just ran out of gas on a country road. Who do I call?", "transport.car_owner.out_of_gas"),
    ("The air conditioning in my car is blowing hot air. How do I fix it?", "transport.car_owner.ac_warm"),
    ("Why does the inside of my windshield keep steaming up when it rains?", "transport.car_owner.windshield_fog"),
    ("My car's interior smells musty. How do I get rid of it?", "transport.car_owner.car_odor"),
    ("How often do you need to wash your car?", "transport.car_owner.washing"),
    ("I'm going abroad for two months. What should I do with my car while it's in storage?",
     "transport.car_owner.sitting_unused"),
    ("Do I really need to warm up the engine before driving when it's freezing?", "transport.car_owner.warm_up"),
    # "worth it for a road trip" still goes to transport_modes' car row (a road trip names the car mode).
    ("How much weight can a roof rack on a small car hold?", "transport.car_owner.roof_rack"),
    ("What's the best way to carry bikes on a car without a hitch?", "transport.car_owner.bike_on_car"),
    ("Should I put a dashcam in my car?", "transport.car_owner.dash_cam"),
    ("My new job has a manual car for deliveries. How do I learn to drive stick?", "transport.car_owner.stick_shift"),
    ("Any advice for teaching my daughter to drive?", "transport.car_owner.teach_to_drive"),
    ("What's the easiest way to memorize road signs for my permit test?", "transport.car_owner.road_signs"),
    ("We're driving over a mountain pass next week. How do I keep my brakes from overheating?",
     "transport.car_owner.mountain_driving"),
    ("Semi trucks on the interstate make me nervous. How do I drive near them?", "transport.car_owner.around_trucks"),
    ("Being stuck in traffic every morning stresses me out. How do I stay calm?", "transport.car_owner.heavy_traffic"),
    ("Is hitchhiking still a thing? Is it dangerous?", "transport.car_owner.hitchhiking"),
    ("I was caught speeding last week. Should I pay the ticket or fight it?", "transport.car_owner.speeding_ticket"),
    ("Is gap insurance worth it on a lease?", "transport.car_owner.gap_insurance"),
    ("I found a used car on Facebook Marketplace. How do I make sure it's not a scam?",
     "transport.car_owner.car_sale_scams"),
    ("How do I keep from getting ripped off by cab drivers in Bangkok?", "transport.car_owner.taxi_scams"),
    ("Which cars have the best fuel economy right now?", "transport.car_owner.fuel_efficient_cars"),
    ("What safety features matter most on a new car?", "transport.car_owner.safety_features"),
    ("How do I become a truck driver?", "transport.car_owner.truck_driver_career"),
    ("I keep getting drowsy on long drives at night. What helps?", "transport.road_trip.stay_awake"),
    ("What's the best stuff for cleaning the inside of my car?", "transport.car_owner.clean_interior"),
    ("A rock put a chip in my windshield on the highway. Can that be fixed?", "transport.car_owner.windshield_crack"),
    ("Is gas cheaper on certain days of the week? When's the best time to fill up?",
     "transport.car_owner.when_to_buy_gas"),
    ("We booked a helicopter ride over the Grand Canyon. How safe are they?",
     "transport.car_owner.helicopter_tour_safety"),
]

NEAR_MISSES = [
    "My laptop's hard drive is making a clicking noise. What should I do?",
    "How do I find the drive to succeed at work?",
    "Is olive oil healthier than butter?",
    "My plans for the weekend fell flat. Any ideas for something fun?",
    "Can I park this idea and come back to it later in the meeting?",
    "What color clutch bag goes with a navy dress?",
    "How long should I warm up before a run?",
    "I want to open a stall at the farmers market. What should I sell?",
    "How do I teach my kids to cook simple meals?",
    "My home air conditioner is blowing warm air. What's wrong with it?",
    "How do I stop the bathroom mirror from fogging up after a shower?",
    "My dog smells bad even after a bath. What can I do?",
    "Are there bike racks downtown where I can lock my bike?",
    "What's a good song for a road trip playlist?",
    "Which mountain bike is best for beginners?",
    "How do I wash a wool sweater?",
    "Is it worth buying a food truck business?",
    "How do I avoid phishing scams in my email?",
    "Who wrote The Hitchhiker's Guide to the Galaxy?",
    "What does a traffic light camera do?",
    "How often should I replace my windshield wipers?",
    "I always run out of energy by 3 pm at work. Any tips?",
    "How do helicopters fly?",
    "What time does the farmers market fill up on Saturdays?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class TransportCarOwnerTest(unittest.TestCase):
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
            if (c.note or "").startswith(PREFIX):
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))


if __name__ == "__main__":
    unittest.main()
