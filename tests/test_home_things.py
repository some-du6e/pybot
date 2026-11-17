"""Household things by aspect (pybot/modules/home_things.py, tables in pybot/knowledge/home/things_*.py;
task #80). Invented messages: how to maintain a thing, its common problems, how long it lasts, how to clean
it and what a leak means, plus near misses that must stay with other modules."""

import unittest

from pybot import Bot

MOD = "home_things"


def ask(msg):
    return Bot(seed=3).respond(msg)


class HomeThingsTest(unittest.TestCase):
    def says(self, msg, note, *needles):
        c = ask(msg)
        self.assertEqual((c.module, c.note), (MOD, note), "%r -> %s %s: %s" % (msg, c.module, c.note, c.text[:80]))
        for n in needles:
            self.assertIn(n, c.text, msg)

    def not_ours(self, *msgs):
        for msg in msgs:
            c = ask(msg)
            self.assertNotEqual(c.module, MOD, "%r -> %s: %s" % (msg, c.note, c.text[:80]))

    def test_lifespan(self):
        self.says("How many years will a typical dishwasher last?", "dishwasher.lifespan", "9 to 12")
        self.says("Our fridge is getting old. How long do refrigerators usually last?", "fridge.lifespan", "10 to 15")
        self.says("What's the life expectancy of a tankless water heater?", "water_heater.lifespan", "20 years")
        self.says("When should we replace our carpeting?", "carpet.lifespan", "5 to 15")
        self.says("How long are vinyl windows supposed to last?", "windows.lifespan", "20 to 40")
        self.says("I'm buying a riding mower. How long do they last?", "mower.lifespan", "10 to 15")
        self.says("What is the average lifespan of a dryer?", "dryer.lifespan", "10 to 13")
        self.says("How long should a decent couch last?", "sofa.lifespan", "7 to 15")

    def test_care(self):
        self.says("We just got a chest freezer for the garage. How should we take care of it?", "freezer.care", "0 F")
        self.says("Any maintenance tips for a dehumidifier in the basement?", "dehumidifier.care", "bucket")
        self.says("How do I maintain my above ground pool?", "pool.care", "chlorine")
        self.says("What can I do to make my tumble dryer last longer?", "dryer.care", "lint")
        self.says("I just bought a new water heater. What are some basic things I can do to maintain it?",
                  "water_heater.care", "anode")
        self.says("How should I look after our new sectional?", "sofa.care", "cushions")

    def test_problems(self):
        self.says("Our gas grill won't light. What should I check?", "grill.problems", "propane")
        self.says("What are the most common problems with robot vacuums?", "robot_vacuum.problems", "sensors")
        self.says("The microwave runs but stopped heating. Is it fixable?", "microwave.problems", "magnetron")
        self.says("My garage door won't close all the way.", "garage_door.problems", "sensors")
        self.says("I'm having trouble with my fireplace. Smoke keeps coming into the room.", "fireplace.problems",
                  "damper")
        self.says("Why won't my generator start?", "generator.problems", "old gas")
        self.says("Our heat pump is not heating. What could be wrong?", "heat_pump.problems", "defrost")
        self.says("My Roomba keeps getting stuck under the couch.", "robot_vacuum.problems", "no-go zones")

    def test_clean_and_leaks(self):
        self.says("What's the best way to clean a dehumidifier?", "dehumidifier.clean", "bucket")
        self.says("How should I clean my hot tub?", "hot_tub.clean", "jets")
        self.says("How do I clean an oil stain off my concrete driveway?", "driveway.clean", "cat litter")
        self.says("There's water pooling under my water heater.", "water_heater.leak", "rusted")
        self.says("Our washing machine is leaking. Where do I start?", "washer.leak", "fill hoses")
        self.says("I think my dishwasher has a leak. Help!", "dishwasher.leak", "gasket")

    def test_buying(self):
        self.says("We're replacing our old fridge soon. What should we look for?", "fridge.buy", "cubic feet")
        self.says("What features matter most when choosing a clothes dryer?", "dryer.buy", "moisture sensor")
        self.says("How do I pick the right size dehumidifier?", "dehumidifier.buy", "50 pints")
        self.says("I need a new water heater. What should I consider?", "water_heater.buy", "first-hour")
        self.says("Any advice on buying a ceiling fan for the bedroom?", "ceiling_fan.buy", "inches")
        self.not_ours("What should I look for when buying a house?",
                      "I just got a new fridge. What should I consider?",
                      "What are the best refrigerators?",
                      "I'm looking for a new microwave. What types are available?",
                      "What should I consider when choosing a contractor for my roof?",
                      "My dryer is making a rattling noise. What should I look for?")

    def test_electrical_and_new_home(self):
        self.says("We just bought our first house. How should we maintain the electrical panel?", "electrical.care",
                  "Congratulations", "GFCI")
        self.says("How long does the wiring in a house last?", "electrical.lifespan", "50 to 70")
        c = ask("How do I take care of my new sofa?")
        self.assertNotIn("Congratulations", c.text)

    def test_fire_safety_essential(self):
        for msg in ("What's the one thing every home needs for fire safety?",
                    "What is the most essential fire safety item for an apartment?",
                    "For fire safety, what's the most important thing I should buy for my house?"):
            c = ask(msg)
            self.assertEqual(c.note, "home.safety.fire_most_important", "%r -> %s" % (msg, c.note))
            self.assertTrue(c.text.startswith("Working smoke alarms"), msg)
        for msg in ("What's the most important thing to know about campfire safety?",
                    "What is the most important fire safety rule at work?",
                    "How can I prevent a house fire?"):
            self.assertNotEqual(ask(msg).note, "home.safety.fire_most_important", msg)

    def test_near_misses(self):
        self.not_ours(
            "I'm a huge fan of the band. Any tips for meeting them?",
            "I burned the roof of my mouth. How long will it last?",
            "My Windows laptop won't start. What should I do?",
            "Windows updates keep failing on my PC. Any tips?",
            "I got a dishwasher job at a restaurant. Any tips?",
            "How do celebrities prepare for the red carpet?",
            "How long does chicken last in the fridge?",
            "How long does a dishwasher cycle last?",
            "How do I maintain the temperature in my fridge?",
            "My hair dryer stopped working. What should I do?",
            "How long does a robot vacuum battery last?",
            "How often should I replace my furnace filter?",
            "How long will my fridge last during a power outage?",
            "How long does a deck of cards last?",
            "How do I keep my pool table in good shape?",
            "My kid has a problem with toilet training. Any tips?",
            "My car won't start. What should I check?",
            "My car's window is not working.",
            "My truck's door lock is sticking.",
            "Our RV fridge is not cooling. What could be wrong?",
        )

    def test_existing_entries_keep_their_asks(self):
        # Knowledge entries answer these cells already; the module scores under them.
        for msg in ("My toilet keeps running after I flush. How do I fix it?",
                    "My dishwasher isn't draining properly. What should I do?",
                    "How do I clean my dryer vent?",
                    "How often should I service my furnace?"):
            self.assertNotEqual(ask(msg).module, MOD, msg)


if __name__ == "__main__":
    unittest.main()
