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
            mine = c.module == "knowledge" and (c.note or "").startswith(prefix)
            self.assertFalse(mine, "%r -> %s: %s" % (m, c.note, c.text[:80]))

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
        self.lands("school.space.year_orbit", ["How long does it take the Earth to go around the Sun?"])
        self.lands("school.time.leap_year", ["Why do we have leap years?"])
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

    # ---- history, civics, health ----
    def test_history(self):
        self.lands("school.history.titanic", ["Why did the Titanic sink?", "When did the Titanic sink?"])
        self.lands("school.history.ww2_when", ["When did World War II end?", "how long did ww2 last"])
        self.lands("school.history.ww2_who_won", ["Who won the Second World War?"])
        self.lands("school.history.ww1_why", ["What caused World War I?"])
        self.lands("school.history.rome_fall", ["Why did the Roman Empire fall?", "when did rome fall"])
        self.lands("school.history.pyramids", ["Why were the pyramids built?", "How were the pyramids built?"])
        self.lands("school.history.berlin_wall", ["When did the Berlin Wall come down?"])
        self.lands("school.history.columbus", ["When did Columbus sail to America?", "Who discovered America?"])
        self.lands("school.history.boston_tea_party", ["What happened at the Boston Tea Party?"])
        self.lands("school.history.first_president", ["Who was the first president of the United States?"])
        self.lands("school.history.great_depression", ["What caused the Great Depression?"])
        self.lands("school.history.civil_war", ["Who won the American Civil War?"])

    def test_civics(self):
        self.lands("school.civics.why_taxes", ["Why do people pay taxes?", "What do our taxes pay for?"])
        self.lands("school.civics.why_laws", ["Why do we have laws?"])
        self.lands("school.civics.how_laws_made", ["How are laws made in the US?", "How does a bill become a law?"])
        self.lands("school.civics.voting", ["How does voting work?", "How old do you have to be to vote?"])
        self.lands("school.civics.president_elected", ["How is the president of the United States elected?"])
        self.lands("school.civics.electoral_college", ["What is the electoral college?"])
        self.lands("school.civics.congress", ["What does Congress do?", "How many senators are there?"])
        self.lands("school.civics.supreme_court", ["What does the Supreme Court do?"])
        self.lands("school.civics.good_citizen", ["What does it mean to be a good citizen?"])

    def test_health(self):
        self.lands("school.health.why_wash_hands", ["Why should we wash our hands?", "Why is handwashing important?"])
        self.lands("school.health.how_wash_hands", ["How long should you wash your hands for?"])
        self.lands("school.health.why_brush_teeth", ["Why do we need to brush our teeth?"])
        self.lands("school.health.why_sneeze", ["Why do we sneeze?"])
        self.lands("school.health.why_fever", ["Why do we get a fever when we are sick?"])
        self.lands("school.health.why_drink_water", ["Why is it important to drink water?"])
        self.lands("school.health.cover_cough", ["Why should you cover your mouth when you cough?"])
        self.lands("school.health.how_germs_spread", ["How do germs spread?"])

    def test_objects(self):
        self.lands("school.objects.fridge", ["How does a refrigerator keep food cold?", "how does a fridge work"])
        self.lands("school.objects.microwave", ["How does a microwave heat food?"])
        self.lands("school.objects.zipper", ["How does a zipper work?"])
        self.lands("school.objects.soap_cleans", ["How does soap kill germs?"])
        for msg, term in [("What is a stapler used for?", "stapler"), ("What are scissors used for?", "scissors"),
                          ("What is a ladle used for?", "ladle"), ("What is a ruler used for?", "ruler"),
                          ("What is a prism used for?", "prism"), ("What does a firefighter do?", "firefighter"),
                          ("What is the job of a mail carrier?", "mail carrier"),
                          ("What does a crossing guard do?", "crossing guard")]:
            c = ask(msg)
            self.assertTrue((c.note or "").endswith(":" + term), "%r -> %s" % (msg, c.note))

    # ---- set-shaped asks: time, measurement, objects, body, community ----
    def test_time_and_measurement(self):
        self.lands("school.time.daylight_saving", ["Why do we have daylight saving time?"])
        self.lands("school.time.read_clock", ["How do I read an analog clock?", "Can you teach me how to tell time?"])
        self.lands("school.time.february_short", ["Why does February only have 28 days?"])
        self.lands("school.measure.temperature", ["What unit is used to measure temperature?"])
        self.lands("school.measure.weight", ["How do you measure weight?"])
        self.lands("school.measure.volume", ["How is the volume of a liquid measured?"])

    def test_more_science(self):
        self.lands("school.space.rockets", ["How do rockets work?", "How does a rocket get to space?"])
        self.lands("school.space.moon_craters", ["Why does the Moon have craters?"])
        self.lands("school.space.astronaut_training", ["I'm interested in astronauts. How do they train?"])
        self.lands("school.chemistry.rust", ["Why does iron rust?"])
        self.lands("school.colors.mixing", ["What happens when you mix blue and yellow?"])
        self.lands("school.colors.make_purple", ["How do you make purple paint?"])
        self.lands("school.health.largest_organ", ["What is the largest organ in the body?"])
        self.lands("school.health.why_protein", ["Why is protein important?"])
        # The Food area's fiber table answers this one with amounts per serving.
        self.lands("food.nutrition.fiber", ["What foods are high in fiber?"])
        self.lands("school.health.why_exercise", ["Why is exercise good for you?"])
        self.lands("school.community.why_volunteer", ["Why is volunteering important?"])

    def test_more_terms(self):
        for msg, term in [("What is a hole punch used for?", "hole punch"), ("What is a lamp used for?", "lamp"),
                          ("What is a key used for?", "key"), ("What is a hanger used for?", "hanger"),
                          ("What is a teapot used for?", "teapot"), ("What is a cooler used for?", "cooler"),
                          ("What is a comb used for?", "comb"), ("What is a pot used for?", "pot"),
                          ("What is a wallet used for?", "wallet"), ("What does a city council do?", "city council"),
                          ("What is ultraviolet light?", "ultraviolet light"), ("What is a meteor shower?", "meteor shower"),
                          ("What is a rural community?", "rural area"), ("What are minerals?", "mineral")]:
            c = ask(msg)
            self.assertTrue((c.note or "").endswith(":" + term), "%r -> %s" % (msg, c.note))
        for msg in ["What is a match in tennis?", "What is the key to happiness?", "What is a fan?",
                    "What is the clipboard on my computer?", "What makes the sky blue?"]:
            c = ask(msg)
            self.assertFalse((c.note or "").startswith(("glossary.use:", "school.colors")), "%r -> %s" % (msg, c.note))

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
            "I'm trying to stay healthy during cold season. How often should I wash my hands?",
            "Is the Titanic movie worth watching?",
            "How do I file my taxes as a freelancer?",
            "What should I eat when I get sick?",
            "My baby has a fever, what should I do?",
            "How long can leftovers stay in the fridge?",
            "Can I put metal in the microwave?",
            "My zipper is stuck, how do I fix it?",
            "Who should I vote for in the election?",
            "What is plaster used for?",
        ])


if __name__ == "__main__":
    unittest.main()
