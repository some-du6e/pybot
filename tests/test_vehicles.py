"""Vehicles (task #51): bike upkeep, sizing and choice (pybot/knowledge/vehicles/bikes.py), vehicle
type definitions (pybot/glossary/vehicles.py), and the transport_modes asks they changed."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=3).respond(msg)


class BikeUpkeepTest(unittest.TestCase):
    def says(self, msg, note, *needles):
        c = ask(msg)
        self.assertEqual(c.note, note, "%s -> %s %s" % (msg, c.module, c.note))
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def test_flats(self):
        self.says("Got a flat on my bike this morning, how do I fix it?", "vehicles.bike.flat_tire", "tire levers")
        self.says("How do you change an inner tube on a bicycle?", "vehicles.bike.flat_tire", "sidewall")
        self.says("My bike tire keeps going flat. Why?", "vehicles.bike.keeps_going_flat", "rim tape")
        self.says("Why does my bicycle tyre keep losing air?", "vehicles.bike.keeps_going_flat", "thorn")

    def test_pressure_chain_and_shifting(self):
        self.says("How much air should I put in my bike tires?", "vehicles.bike.tire_pressure", "psi")
        self.says("What psi should a mountain bike run?", "vehicles.bike.tire_pressure", "25 to 35")
        self.says("How often do I need to lube my bicycle chain?", "vehicles.bike.chain_care", "100 to 200 miles")
        self.says("My bike chain looks rusty, how should I clean it?", "vehicles.bike.chain_care", "rag")
        self.says("When should I replace the chain on my road bike?", "vehicles.bike.chain_replace", "chain checker")
        self.says("The chain on my bike keeps coming off. What's wrong?", "vehicles.bike.chain_off", "barrel adjuster")
        self.says("My bicycle gears keep slipping when I pedal hard", "vehicles.bike.shifting", "derailleur")
        c = ask("I fell off my bike yesterday and now I'm nervous to ride. Any advice?")
        self.assertFalse(c.note.startswith("vehicles.bike.chain"), c.note)

    def test_brakes(self):
        self.says("How do I tighten the brakes on my bike?", "vehicles.bike.brakes", "barrel adjuster")
        self.says("Why do my bicycle brakes squeal so loudly?", "vehicles.bike.brakes_noise", "rubbing alcohol")
        self.says("Are disc brakes better than rim brakes for a commuter bike?", "vehicles.bike.disc_vs_rim", "rain")

    def test_sizing_and_choice(self):
        self.says("I'm 6 feet tall. What size bike do I need?", "vehicles.bike.size", "inseam")
        # Asks that name a frame or cycling get the sports table's fuller chart.
        self.says("I'm 6 feet tall, what size bicycle frame should I get?", "cycling.size", "stand over")
        self.says("How do I choose the right bike size?", "vehicles.bike.size", "clearance")
        self.says("What size bike does my 7 year old need?", "vehicles.bike.kids_size", "20-inch")
        self.says("I'm buying my daughter her first bike. What size should it be?", "vehicles.bike.kids_size", "wheel")
        self.says("I want to ride to the office every day. Which kind of bike should I buy?",
                  "vehicles.bike.commute_choice", "hybrid")
        self.says("What's a good bike for a total beginner?", "vehicles.bike.choose", "hybrid")
        self.says("What should I look for when buying an e-bike?", "vehicles.bike.choose_ebike", "Wh")

    def test_storage_cells(self):
        self.says("Where should we keep our bikes in a tiny apartment?", "bicycle.storage", "wall hook")
        self.says("Best way to store a bicycle over the winter?", "bicycle.storage", "lube the chain")
        self.says("How should I store my e-bike when I'm not riding it for months?", "e_bike.storage", "charged")

    def test_near_misses(self):
        for msg in ("My car tire keeps going flat. Why?",
                    "How do I adjust the seat on my exercise bike?",
                    "My motorbike brakes are squeaking. What could it be?",
                    "I live in a flat and the stairs are steep. Any tips for carrying shopping?",
                    "Does cycling help with high blood pressure?",
                    "What is the food chain in the ocean?",
                    "Which chain restaurants have healthy kids meals?",
                    "My car gears slip when I accelerate. What's wrong?",
                    "I work the night shift. How do I sleep during the day?"):
            c = ask(msg)
            self.assertFalse(c.note.startswith("vehicles.bike"), "%s -> %s" % (msg, c.note))

    def test_cycle_verb_finds_the_bike(self):
        self.says("I'm going to cycle in the rain tomorrow. Any tips?", "bicycle.weather", "fenders")
        c = ask("What happens during the water cycle in winter?")
        self.assertNotEqual(c.module, "transport_modes", c.note)


class InsuranceAircraftCarsTest(unittest.TestCase):
    def says(self, msg, note, *needles):
        c = ask(msg)
        self.assertEqual(c.note, note, "%s -> %s %s" % (msg, c.module, c.note))
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def test_insurance(self):
        self.says("Does comprehensive coverage pay if my car gets stolen?", "vehicles.insurance.comprehensive", "theft")
        self.says("What exactly does collision coverage pay for?", "vehicles.insurance.collision", "guardrail")
        self.says("My 17 year old just got her license. Why is adding her to our insurance so pricey?",
                  "vehicles.insurance.new_driver", "good-student")
        self.says("My car is 15 years old. Is it worth keeping full coverage?",
                  "vehicles.insurance.old_car_full_coverage", "10%")
        self.says("Will a speeding ticket make my car insurance go up?", "vehicles.insurance.after_accident", "20 to 25%")
        self.says("What factors decide how much I pay for auto insurance?", "vehicles.insurance.price_factors", "credit")
        self.says("How much car insurance am I legally required to have?", "vehicles.insurance.legal_minimum", "25/50/25")
        self.says("How do I make a claim with my insurer after someone hit my car?", "vehicles.insurance.claim", "adjuster")

    def test_insurance_near_misses(self):
        for msg in ("What does my health insurance cover?", "Is travel insurance worth it for a short trip?",
                    "Should I get pet insurance for my puppy?", "Do I need extra insurance on a rental car?"):
            c = ask(msg)
            self.assertFalse(c.note.startswith("vehicles.insurance"), "%s -> %s" % (msg, c.note))

    def test_aircraft(self):
        self.says("How does a helicopter stay in the air?", "vehicles.aircraft.helicopter_flight", "tail rotor")
        self.says("I'm interested in helicopters. What are they used for?", "vehicles.aircraft.helicopter_uses", "rescue")
        self.says("What are helicopters used for?", "glossary.use:helicopter", "rescue")
        self.says("Which is better, Boeing or Airbus?", "vehicles.aircraft.boeing_airbus", "A320")
        self.says("How many people fit on a 737?", "vehicles.aircraft.boeing_737", "one aisle")
        self.says("How many passengers can a jumbo jet hold?", "vehicles.aircraft.boeing_747", "upper deck")
        self.says("How high do airplanes fly?", "vehicles.aircraft.cruising_altitude", "35,000")
        self.says("Is the plane flying on autopilot most of the time?", "vehicles.aircraft.autopilot", "takeoff")
        self.says("What are those long white lines jets leave behind?", "vehicles.aircraft.contrails", "ice crystals")
        self.says("Which airport is the busiest in the world?", "vehicles.aircraft.busiest_airport", "Atlanta")

    def test_cars_and_trains(self):
        self.says("I'm shopping for a pickup truck. What should I look for?", "vehicles.cars.pickup_buying", "tow")
        self.says("What kinds of trucks are there?", "vehicles.cars.truck_types", "semi")
        self.says("Is a minivan worth it for a family of five?", "vehicles.cars.minivan", "sliding doors")
        self.says("Which cars have the best crash test ratings?", "vehicles.cars.safest", "IIHS")
        self.says("Is a used Tesla a good idea? What should I check?", "vehicles.cars.used_ev", "battery")
        self.says("What are the different kinds of trains?", "vehicles.trains.types", "Shinkansen")
        self.says("Where do electric trains get their electricity from?", "vehicles.trains.electric_power", "pantograph")

    def test_kinds_of_car_and_other_rides(self):
        self.says("Are convertibles any good as an everyday car?", "vehicles.cars.convertible", "trunk")
        self.says("Is a sports car a sensible first car?", "vehicles.cars.sports_car", "insurance")
        self.says("Can you recommend a compact car that's easy to park?", "vehicles.cars.small_city_car", "hatchback")
        self.says("How old does a car have to be to count as a classic?", "vehicles.cars.classic", "25 years")
        self.says("Are driverless taxis like Waymo actually safe?", "vehicles.cars.self_driving_safety", "per mile")
        self.says("What should I look for in an electric scooter for commuting?", "vehicles.scooter.choose", "range")
        self.says("How much does it cost to charter a private jet?", "vehicles.aircraft.private_jet_cost", "flight hour")
        self.says("My grandpa stopped driving. How can he get to his appointments?",
                  "vehicles.rides.older_or_disabled", "paratransit")
        self.says("What do I need to get started with Nordic walking?", "vehicles.walking.nordic_gear", "poles")
        self.says("Does Nordic walking burn more calories than normal walking?", "vehicles.walking.nordic_benefits", "20%")
        # A kind of car is not cars in general, but cars in general still are.
        c = ask("I'm thinking of buying a sports car. Is it a good idea?")
        self.assertNotEqual(c.module, "transport_modes", c.note)
        self.says("Is owning a car worth it in a big city?", "car.worth", "car-free")

    def test_cars_and_trains_near_misses(self):
        for msg in ("I'm starting a food truck. What should I consider?",
                    "What are the different types of exercises to train my legs?",
                    "How do I train my puppy to walk on a leash?",
                    "I'm going hiking at high altitude. How do I avoid altitude sickness?",
                    "I feel like I'm living my life on autopilot. How do I change that?",
                    "We're hiking a trail this weekend. What should we bring?",
                    "I'm buying a convertible car seat for my toddler. Which one is best?",
                    "My kid wants a scooter for his birthday. Which one should I get?",
                    "Do seniors get discounts on the bus?"):
            c = ask(msg)
            self.assertFalse(c.note.startswith("vehicles."), "%s -> %s" % (msg, c.note))


class VehicleGlossaryTest(unittest.TestCase):
    def defines(self, msg, term):
        c = ask(msg)
        self.assertEqual(c.module, "glossary", "%s -> %s %s" % (msg, c.module, c.note))
        self.assertTrue(c.note.endswith(":" + term), "%s -> %s" % (msg, c.note))

    def test_bike_types(self):
        self.defines("What is a gravel bike?", "gravel bike")
        self.defines("I keep hearing about cargo bikes. What are they?", "cargo bike")
        self.defines("What's a fixie?", "fixed gear bike")
        self.defines("What is a balance bike?", "balance bike")

    def test_cars_aircraft_and_insurance(self):
        self.defines("My neighbor bought a station wagon. What is that exactly?", "station wagon")
        self.defines("We're shopping for cars. What is a crossover?", "crossover")
        self.defines("What is a hydrogen car?", "hydrogen car")
        self.defines("What is a turboprop?", "turboprop")
        self.defines("Have you heard of a tuk tuk?", "tuk tuk")
        self.defines("What is gap insurance?", "gap insurance")
        self.defines("What exactly is uninsured motorist coverage?", "uninsured motorist coverage")
        self.defines("How does a car engine work?", "internal combustion engine")

    def test_other_senses_stay_quiet(self):
        for msg in ("What is a crossover?", "What is a convertible car seat?", "What is a black box in software testing?",
                    "What is disease transmission?", "What is a glider?"):
            c = ask(msg)
            self.assertNotEqual(c.module, "glossary", "%s -> %s" % (msg, c.note))


if __name__ == "__main__":
    unittest.main()
