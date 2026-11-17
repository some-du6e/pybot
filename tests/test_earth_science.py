"""Earth science (task #15): layers, plates, earthquakes, volcanoes, rocks, fossils, landforms, soil,
the water cycle, air, Earth's size and climate change's effect on particular animals.

Each invented message lands on the entry that answers it; the near misses come from other areas
(pizza crust, core workouts, packing plates, a coral dress, the film Dune, the Obsidian app, a legal
deposition) and must not land on anything this task added."""

import unittest

from pybot import Bot
from pybot.glossary import earth_science as glossary_terms
from pybot.knowledge.school import earth_science as entries


def ask(msg):
    return Bot(seed=1).respond(msg)


LANDS = [
    ("My teacher said the mantle is really hot. What's it actually made of?", "school.earth.mantle"),
    ("How deep does the Earth's crust go?", "school.earth.crust_thickness"),
    ("How hot is it at the center of the Earth?", "school.earth.core_temperature"),
    ("Is the Earth's core made of lava?", "school.earth.core_state"),
    ("Why do the continents move around?", "school.earth.plates_move"),
    ("What happens where two plates pull apart?", "school.earth.plate_boundaries"),
    ("What are the major tectonic plates?", "school.earth.plate_count"),
    ("How do they measure how strong an earthquake is?", "school.earth.quake_measure"),
    ("Which parts of the world get the most earthquakes?", "school.earth.quakes_where"),
    ("Is there any way to know when an earthquake is coming?", "school.earth.quake_predict"),
    ("How do scientists know when a volcano is about to erupt?", "school.earth.volcano_predict"),
    ("What does it mean when a volcano is dormant?", "school.earth.volcano_status"),
    ("How do igneous rocks get made?", "school.earth.igneous_form"),
    ("Can you give me some examples of metamorphic rocks?", "school.earth.metamorphic_examples"),
    ("How does sedimentary rock form?", "school.earth.sedimentary_form"),
    ("Why is pumice so light?", "school.earth.pumice"),
    ("How can scientists tell the age of a fossil?", "school.earth.fossil_age"),
    ("What kinds of fossils are there?", "school.earth.fossil_types"),
    ("Where is the best place to find fossils?", "school.earth.fossils_found"),
    ("Which geological period did dinosaurs live in?", "school.earth.dinosaur_era"),
    ("How did glaciers shape the land during the ice age?", "school.earth.glaciers_shape"),
    ("How does a delta form at the mouth of a river?", "school.earth.delta_form"),
    ("How were valleys carved?", "school.earth.valley_form"),
    ("What are the different layers of soil called?", "school.soil.layers"),
    ("What kind of soil holds the most water?", "school.soil.types"),
    ("What powers the water cycle?", "school.water.cycle_driver"),
    ("What percentage of the Earth is covered by ocean?", "school.earth.water_coverage"),
    ("Which gases make up the air we breathe?", "school.earth.air_made_of"),
    ("What's the circumference of the Earth?", "school.earth.size"),
    ("Why should we conserve our natural resources?", "school.earth.conserve_why"),
    ("How is global warming affecting polar bears?", "school.climate.polar_bears"),
    ("Are sea turtles affected by climate change?", "school.climate.sea_turtles"),
    ("What is the weather like in the tundra?", "school.climate.tundra"),
    ("What is the asthenosphere?", "glossary.def:asthenosphere"),
    ("What is a hot spot volcano?", "glossary.def:hot spot"),
    ("I'm learning about plates in school. What is a subduction zone?", "glossary.def:subduction"),
    ("What is the stratosphere?", "glossary.def:stratosphere"),
    ("What is an oxbow lake?", "glossary.def:oxbow lake"),
    ("What is loam?", "glossary.def:loam"),
    ("What is the Mohs scale?", "glossary.def:mohs scale"),
    ("What is the Gulf Stream?", "glossary.def:gulf stream"),
    # everyday framings of the same science
    ("We found a glassy black stone on the beach in Hawaii with really sharp edges. What could it be?",
     "school.earth.rock_id_obsidian"),
    ("My son picked up a rock that floats in water and is full of holes. What kind of rock is it?",
     "school.earth.rock_id_pumice"),
    ("I found a rock in the creek with gold flecks in it. Could it be real gold?", "school.earth.rock_id_pyrite"),
    ("I dug up a milky white rock in my backyard. What kind of rock is it?", "school.earth.rock_id_quartz"),
    ("There's a sparkly rock with flakes that peel off in thin sheets. What is it?", "school.earth.rock_id_mica"),
    ("Where does quartz come from? I keep seeing it in granite.", "school.earth.quartz_origin"),
    ("Our new house has terrible clay soil but the next town over is sandy. Does the rock underneath change the "
     "soil?", "school.soil.parent_rock"),
    ("The statues in our town square look really worn down. Why does stone wear away like that?",
     "school.earth.stone_weathering"),
    ("My niece thinks it's hot in summer because we're closer to the Sun. Is that right?",
     "school.weather.seasons_distance_myth"),
    ("Is it true Earth's magnetic poles can flip?", "school.earth.magnetic_reversal"),
    ("Why do some cities on opposite sides of the world have the same climate?", "school.climate.similar_far_apart"),
    ("Why do city streets flood so easily when it rains?", "school.water.pavement_runoff"),
    ("Do plants transpire more when it's windy?", "school.water.transpiration_factors"),
    ("Why do leaves really change color in autumn?", "school.plants.leaves_change_color"),
]

NEAR = [
    "How thick should a pizza crust be?",
    "What's a good core workout for beginners?",
    "How do I pack plates when moving house?",
    "Is a coral dress good for a wedding?",
    "Is Dune worth watching?",
    "How do I use Obsidian for note taking?",
    "What is a deposition in a lawsuit?",
    "Who sang Ring of Fire?",
    "What's the best soil for tomatoes?",
    "How do I decorate my mantle for Christmas?",
    "How much water should I drink a day?",
    "What temperature should chicken be cooked to?",
    "What should I pack for a trip to see the glaciers in Alaska?",
    "Can I use a pumice stone on my feet?",
    "What's the best way to clean granite countertops?",
    "What's the best movie about dinosaurs?",
    "Is Silicon Valley a good place to start a career?",
    "Can my pet turtle live in tap water?",
    "Why do chameleons change color?",
    "What's the best way to clean a marble statue?",
    "My driveway concrete is cracking. How do I fix it?",
    "What should I pack for a trip with similar weather to London?",
    "Is it safe to drive on a flooded street?",
    "Which planet is closest to the Sun?",
    "How do I identify a good diamond ring?",
    "Is a white quartz countertop better than granite?",
]


def _ours(note):
    ids = {e["id"] for e in entries.ENTRIES}
    terms = {t["term"] for t in glossary_terms.TERMS}
    return note in ids or (note.startswith("glossary.") and note.split(":", 1)[-1] in terms)


class EarthScienceTest(unittest.TestCase):
    def test_lands(self):
        for msg, want in LANDS:
            with self.subTest(msg=msg):
                self.assertEqual(ask(msg).note, want)

    def test_spin_once(self):
        # Either the day-length answer or the spin entry may own it; the fact must be there.
        for msg in ("How long does it take for the Earth to spin around once?",
                    "How many hours does it take for the Earth to make one full rotation?"):
            with self.subTest(msg=msg):
                self.assertIn("24 hours", ask(msg).text)

    def test_near_misses(self):
        for msg in NEAR:
            with self.subTest(msg=msg):
                self.assertFalse(_ours(ask(msg).note), ask(msg).note)


if __name__ == "__main__":
    unittest.main()
