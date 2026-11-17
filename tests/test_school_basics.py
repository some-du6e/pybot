"""School basics (pybot/knowledge/school/): one fact per entry, caught in the many ways it is asked,
and near misses from other areas that must not land on it. Messages are invented; the probe file
tests/probes_school.py holds more."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class SchoolBasicsTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefix, messages):
        for m in messages:
            c = ask(m)
            self.assertFalse((c.note or "").startswith(prefix), "%r -> %s: %s" % (m, c.note, c.text[:80]))

    # ---- sound and light ----
    def test_hearing(self):
        self.lands("school.sound.how_we_hear", [
            "How do our ears hear sounds?", "I'm learning about the senses. How do we hear things?",
            "how does hearing work", "Can you explain how the ear works?"])

    def test_sound_speed_and_media(self):
        self.lands("school.sound.speed", ["How fast does sound travel?", "what's the speed of sound in mph"])
        self.lands("school.sound.faster_in_water", [
            "Why does sound travel faster in water than in air?", "Does sound travel faster through solids?"])
        self.lands("school.sound.no_sound_in_space", [
            "Why can't sound travel through space?", "Is there any sound in outer space?",
            "Why is space silent?"])

    def test_loudness(self):
        self.lands("school.sound.loudness", [
            "What makes a sound loud or quiet?", "What unit do we use to measure how loud a sound is?",
            "why are some sounds louder than others"])

    def test_thunder(self):
        self.lands("school.sound.thunder_after_lightning", [
            "Why do we hear thunder after we see lightning?", "why does lightning come before thunder"])
        self.lands("school.sound.thunder_cause", ["What causes thunder?", "Why is thunder so loud?"])

    def test_instruments(self):
        self.lands("school.sound.instruments", [
            "How do musical instruments make sound?", "How does a guitar make different notes?"])

    def test_light(self):
        self.lands("school.light.shadows", ["How are shadows made?", "Why do shadows get longer in the evening?"])
        self.lands("school.light.bent_straw", [
            "Why does a straw look bent in a glass of water?", "why does a pencil look broken in water"])
        self.lands("school.light.sunset_colors", ["Why are sunsets red and orange?", "Why is the sky pink at sunrise?"])
        self.lands("school.light.seeing_color", ["Why do we see colors?", "How do we see different colours?"])
        self.lands("school.light.green_plants", ["Why are plants green?", "why are leaves green"])
        self.lands("school.light.speed", ["How fast does light travel?", "how quickly does light move?"])

    # ---- heat, electricity, magnets ----
    def test_heat(self):
        self.lands("school.heat.metal_feels_cold", ["Why does metal feel colder than wood?"])
        self.lands("school.heat.transfer", ["How does heat move from one thing to another?",
                                            "What are the ways heat travels?"])
        self.lands("school.heat.water_boils", ["At what temperature does water boil?",
                                               "How hot does water have to be to boil in degrees?"])
        self.lands("school.heat.water_freezes", ["What temperature does water freeze at?",
                                                 "At what temperature does water turn into ice?"])
        self.lands("school.heat.ice_floats", ["Why does ice float on water?", "why do icebergs float"])
        self.lands("school.heat.expansion", ["Why do things expand when they get hot?",
                                             "Why do bridges have gaps in them for hot weather?"])
        self.lands("school.heat.thermos", ["How does a thermos keep drinks hot?"])

    def test_electricity(self):
        self.lands("school.electricity.to_homes", ["How does electricity get to our houses?",
                                                   "Where does electricity come from?",
                                                   "How do power plants make electricity?"])
        self.lands("school.electricity.birds_on_wires", ["Why don't birds get shocked sitting on power lines?"])
        self.lands("school.electricity.conductors", ["Which materials conduct electricity?",
                                                     "Does wood conduct electricity?"])
        self.lands("school.electricity.light_bulb", ["How does a light bulb work?", "why does a lightbulb glow"])
        self.lands("school.electricity.static_shocks", ["Why does rubbing a balloon on your hair make it stick?",
                                                        "Why do I get shocked when I touch a door handle?"])

    def test_magnets(self):
        self.lands("school.magnets.compass_north", ["Why does a compass always point north?"])
        self.lands("school.magnets.what_sticks", ["What materials are attracted to magnets?",
                                                  "Why do magnets stick to the fridge?",
                                                  "Do magnets stick to aluminum?"])
        self.lands("school.magnets.poles_repel", ["Why do two magnets push each other away?",
                                                  "why do magnets repel"])

    # ---- forces ----
    def test_forces(self):
        self.lands("school.forces.things_fall", ["Why do things fall down instead of up?",
                                                 "Do heavier objects fall faster?"])
        self.lands("school.forces.float_sink", ["Why do some objects float and others sink?",
                                                "How do heavy steel ships float?"])
        self.lands("school.forces.newton_first_law", ["What is Newton's first law of motion?"])
        self.lands("school.forces.newton_third_law", ["Can you explain Newton's third law?"])
        self.lands("school.forces.astronauts_float", ["Why do astronauts float in space?",
                                                      "Is there gravity in space?"])
        self.lands("school.forces.air_resistance", ["What is air resistance?"])

    # ---- space ----
    def test_planets(self):
        self.lands("school.space.closest_to_sun", ["Which planet is closest to the Sun?",
                                                   "what is the first planet from the sun"])
        self.lands("school.space.closest_to_earth", ["Which planet is closest to Earth?"])
        self.lands("school.space.farthest_planet", ["Which planet is farthest from the sun?"])
        self.lands("school.space.biggest_planet", ["What is the largest planet?"])
        self.lands("school.space.smallest_planet", ["What's the smallest planet?"])
        self.lands("school.space.hottest_planet", ["What is the hottest planet in the solar system?"])
        self.lands("school.space.most_moons", ["Which planet has the most moons?", "How many moons does Jupiter have?"])
        self.lands("school.space.saturn_rings", ["Why does Saturn have rings?"])
        self.lands("school.space.how_many_planets", ["How many planets are in our solar system?"])
        self.lands("school.space.pluto", ["Is Pluto still a planet?", "Why isn't Pluto a planet anymore?"])

    def test_moon_sun_earth(self):
        self.lands("school.space.moon_phases", ["Why does the Moon change shape?",
                                                "Why does the moon look different every night?"])
        self.lands("school.space.moon_landing", ["When did people first land on the Moon?",
                                                 "Who was the first person to walk on the Moon?"])
        self.lands("school.space.moon_distance", ["How far away is the Moon from Earth?"])
        self.lands("school.space.day_and_night", ["What causes day and night?", "Why does the sun rise in the east?"])
        self.lands("school.space.year_orbit", ["How long does it take the Earth to go around the Sun?",
                                               "Why do we have leap years?"])
        self.lands("school.space.stars_made_of", ["What are stars made of?", "Why is the sun so hot?"])
        self.lands("school.space.sun_distance", ["How far is the sun from earth?"])

    # ---- earth and weather ----
    def test_earth(self):
        self.lands("school.earth.ocean_salty", ["Why is the ocean salty?", "where does the salt in the sea come from"])
        self.lands("school.earth.volcanoes_form", ["How do volcanoes form?", "Why do volcanoes erupt?"])
        self.lands("school.earth.tides", ["What causes the tides?", "How does the moon affect the tides?"])
        self.lands("school.earth.age", ["How old is the Earth?", "How did the earth form?"])

    def test_weather(self):
        self.lands("school.weather.wind", ["What makes the wind blow?", "What causes wind?"])
        self.lands("school.weather.clouds_form", ["How do clouds form?", "What are clouds made of?"])
        self.lands("school.weather.snow", ["Why does it snow in winter?", "How do snowflakes form?"])
        self.lands("school.weather.tornado", ["How does a tornado form?"])
        self.lands("school.weather.fog", ["Why do we get fog in the morning?"])
        self.lands("school.weather.hot_equator", ["Why is it so hot near the equator?",
                                                  "Why is it so cold at the north pole?"])
        self.lands("school.weather.rain", ["Why does it rain?", "How does rain form?"])

    # ---- near misses: other areas keep their replies ----
    def test_near_misses(self):
        self.avoids("school.", [
            "What time does the sun set today?",
            "Is it going to be windy tomorrow?",
            "My neighbor plays loud music at night, what can I do?",
            "How do I unclog my kitchen sink?",
            "What should I wear for a rainy weekend trip?",
            "Is it safe to drive in the snow?",
            "How do I set up cloud storage for my photos?",
            "My dog is scared of thunder. How can I calm him?",
            "What's the best travel mug to buy?",
            "Can you recommend a good tornado safety kit?",
            "How long should I boil pasta?",
            "I want balloons for my daughter's birthday party, any ideas?",
            "How do I hang a heavy mirror on drywall?",
            "Why does my phone battery die so fast?",
            "How do I get rid of brain fog?",
            "When is high tide today?",
        ])


if __name__ == "__main__":
    unittest.main()
