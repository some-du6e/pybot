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

    def test_other_senses_stay_quiet(self):
        for msg in ("What is a crossover?", "What is a convertible car seat?", "What is a black box in software testing?",
                    "What is disease transmission?", "What is a glider?"):
            c = ask(msg)
            self.assertNotEqual(c.module, "glossary", "%s -> %s" % (msg, c.note))


if __name__ == "__main__":
    unittest.main()
