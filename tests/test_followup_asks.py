"""Follow-up aspects that used to get the bare fallback (task #751): school facts, sports facts,
home and garden care and wind, asked as a second question or a first one. Messages are written
fresh, not taken from the eval sets."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class FollowupAsksTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note or "", want)

    def check_not(self, cases, note):
        for msg in cases:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note or "", note)

    def test_school(self):
        self.check([
            ("Cool. Which eon came first?", "school.geology.eons"),
            ("Which eon are we living in right now?", "school.geology.eons"),
            ("Where does the oxygen go once I breathe in?", "school.body.oxygen_journey"),
            ("What exactly is colour?", "school.light.what_color_is"),
            ("What are ceramics made of?", "school.matter.ceramic"),
            ("Is it true it takes more muscles to frown than to smile?", "school.body.smile_muscles"),
            ("Which countries does the Nile run through?", "school.geography.nile_countries"),
            ("What happens in Earth's orbit that gives us seasons?", "school.space.orbit_seasons"),
            ("Oops, what do I do if I spill something in the lab?", "school.chem.lab_spill"),
            ("Can you name some elements?", "school.chemistry.element_examples"),
        ])
        self.assertTrue(reply("Does the Nile flow through Sudan too?").text.startswith("Yes."))
        self.assertFalse(reply("Which countries does the Nile pass through?").text.startswith("Yes."))
        self.assertIn("shortest", reply("Which eon lasted the shortest time?").text)

    def test_sports(self):
        self.check([
            ("How many grand slam tournaments are there?", "sports.tennis.grand_slams"),
            ("Which grand slam is the oldest one?", "sports.tennis.grand_slams"),
            ("What sports do they have at the Paralympics?", "sports.paralympics.which_sports"),
            ("How popular are the Paralympic Games?", "sports.paralympics.popularity"),
            ("How are torchbearers chosen?", "sports.olympics.torch_carriers"),
            ("Is high-sticking a penalty in hockey?", "sports.hockey.high_sticking"),
        ])
        self.assertIn("Wimbledon is the oldest", reply("When did the first grand slam start?").text)
        self.check_not(["What is a grand slam in baseball?", "Has any golfer won the grand slam?"],
                       "sports.tennis.grand_slams")

    def test_home(self):
        self.check([
            ("Should I water my tomatoes in the morning or evening?", "home.garden.watering_time_of_day"),
            ("My phone charger cable is frayed near the plug. Is it still safe?", "home.hazard.frayed_cord"),
            ("How often do I need to replace the air filter?", "home.climate.air_filter_schedule"),
            ("Is it better to hang my bike on a wall hook?", "home.storage.wall_bike_rack"),
            ("How much light does a pothos need?", "home.plants.light_needs"),
        ])
        self.check_not(["How often should I change the air filter in my car?"], "home.climate.air_filter_schedule")
        self.check_not(["How much sun do tomato plants need?", "Why do plants need sunlight?"],
                       "home.plants.light_needs")
        self.check_not(["My jeans are frayed at the hem. How do I fix them?"], "home.hazard.frayed_cord")

    def test_wind(self):
        self.check([
            ("What's an average wind speed on a normal day?", "weather.wind.normal_speed"),
            ("Is there a really strong kind of wind?", "weather.wind.strongest_types"),
        ])
        self.check_not(["We're expecting strong winds tonight. Should I bring my patio chairs in?"],
                       "weather.wind.strongest_types")
        self.check_not(["Is it safe to fly a drone in normal wind speeds?"], "weather.wind.normal_speed")


if __name__ == "__main__":
    unittest.main()
