"""School facets the primers only implied (task #176), one warm-up for all three:

- stages (pybot/modules/stages.py over pybot/knowledge/stages/): one position in a life cycle or
  process, the stage after or before a named one, the count, and what a young stage turns into;
- feeling-to-color asks (pybot/knowledge/school/colors_feelings.py);
- big-number names (pybot/glossary/number_names.py, pybot/knowledge/school/number_names.py);
- planet facts (pybot/modules/planet_facts.py): day and year length, travel time, gravity, moons, distance.

Messages are invented; near misses from other areas must keep their own answers."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class StagesTest(unittest.TestCase):
    def lands(self, note, messages, start=None):
        for m in messages:
            c = ask(m)
            self.assertEqual((c.module, c.note), ("stages", note), "%r -> %s %s: %s" % (m, c.module, c.note,
                                                                                     c.text[:80]))
            if start:
                self.assertTrue(c.text.startswith(start), "%r -> %s" % (m, c.text[:80]))

    def avoids(self, messages):
        for m in messages:
            c = ask(m)
            self.assertNotEqual(c.module, "stages", "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_positions(self):
        self.lands("frog.pos1", [
            "We're studying frogs in science. What is the first stage of their life cycle?",
            "What's the 1st stage in a toad's life cycle?", "How does a frog's life begin?"],
            start="The first stage of a frog's life cycle is the egg.")
        self.lands("butterfly.pos2", ["My class is learning about the life cycle of monarch butterflies. "
                                      "What's the second stage?"],
                   start="The second stage of a butterfly's life cycle is the larva, or caterpillar.")
        self.lands("butterfly.pos-1", ["What is the final stage in the life cycle of a butterfly?"])
        self.lands("ladybug.pos1", ["What's the first stage of a ladybird's life cycle?"])
        self.lands("sea turtle.pos1", ["I'm reading about the life cycle of a sea turtle. What comes first?"])
        self.lands("star.pos1", ["I'm learning about stars. What is the first stage in the life of a star?"],
                   start="The first stage of a star's life cycle is a nebula.")
        self.lands("plant.pos1", ["What is the first stage in the life cycle of a sunflower?"])
        self.lands("human.pos1", ["What's the first stage of the human life cycle?"])
        self.lands("water cycle.pos1", ["Which stage of the water cycle comes first?",
                                        "What is the first step in the water cycle?"])
        self.lands("scientific method.pos1", ["What's the first step of the scientific method?"])
        self.lands("grief.pos2", ["What is the second stage of grief?"])
        self.lands("labor.pos1", ["My sister is pregnant. What happens in the first stage of labor?"])

    def test_count_next_before(self):
        self.lands("grasshopper.count", ["How many stages does a grasshopper's life cycle have?"],
                   start="A grasshopper's life cycle has three stages")
        self.lands("mosquito.count", ["How many stages are there in the life cycle of a mosquito?"])
        self.lands("butterfly.next", ["What comes after the caterpillar stage?"],
                   start="After the caterpillar stage comes the pupa")
        self.lands("butterfly.next", ["In a butterfly's life cycle, what happens after the larva stage?"],
                   start="After the larva stage comes the pupa, or chrysalis")
        self.lands("frog.next", ["What stage comes after the tadpole?"], start="After the tadpole stage comes")
        self.lands("water cycle.next", ["What happens after evaporation?", "What comes after precipitation?"])
        self.lands("butterfly.prev", ["What stage comes before the adult butterfly?"],
                   start="The stage before the adult butterfly is the pupa")
        self.lands("scientific method.next", ["In the scientific method, what step comes after the hypothesis?"])
        self.lands("hurricane.next", ["What comes after a tropical depression?"])

    def test_become_and_which(self):
        self.lands("frog.become", ["What do tadpoles turn into?", "What does a tadpole become?"],
                   start="A tadpole turns into an adult frog")
        self.lands("butterfly.become", ["What does a caterpillar turn into?"],
                   start="A caterpillar turns into an adult butterfly")
        self.lands("fly.become", ["What do maggots turn into?"])
        self.lands("star.become", ["What does a red giant turn into?"], start="A red giant turns into a white dwarf")
        self.lands("tree.become", ["What does a sapling grow into?"], start="A sapling grows into a mature tree")
        self.lands("butterfly.which", ["What stage is a chrysalis?"])
        self.lands("star.now", ["What stage of life is the sun in?"], start="The Sun is a main sequence star")

    def test_generic_first_stage(self):
        self.lands("generic.first", ["I'm learning about life cycles in science class. What is the first stage?"])

    def test_near_misses(self):
        self.avoids([
            "What's the first step to starting a business?", "What are the next steps after my interview?",
            "It's my first time skiing, any tips?", "What's the first stage of cooking chicken?",
            "My tomato plants are flowering, what's the next stage?", "My seedlings are leggy, what should I do next?",
            "What should I do with my seedlings after they sprout?", "What comes after the chorus in a song?",
            "What's the final stage of the Tour de France?", "How many stages are there in the Tour de France?",
            "What phase is the moon in tonight?", "What stage of pregnancy does the baby start kicking?",
            "I'm learning about the product life cycle in business. What is the first stage?",
            "What's the first stage of the software development life cycle?",
            "How do caterpillars turn into butterflies?", "Why do caterpillars turn into butterflies?",
            "How long does it take a tadpole to become a frog?", "What does a caterpillar eat?",
            "How do I stop condensation on my windows after a shower?", "What happens after I eat chicken eggs?",
            "What's the first step to helping a grieving friend?", "I'm in the final stage of my job search, any advice?",
            "What is the first stage of a star's career?", "What happens during the pupa stage?",
            "I'm at the last stage of a video game and stuck. Any tips?", "What phase is the flower in?"])

    def test_primer_keeps_business_life_cycles_out(self):
        c = ask("I'm learning about the product life cycle in business. What is the first stage?")
        self.assertNotIn("egg", c.text)


class ColorsFeelingsTest(unittest.TestCase):
    def lands(self, note, messages, start):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, note, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))
            self.assertTrue(c.text.startswith(start), "%r -> %s" % (m, c.text[:80]))

    def test_feelings(self):
        self.lands("school.colors.feeling_happiness", ["Which color do people link with joy?",
                                                       "My art teacher asked what colour represents happiness."],
                   "Yellow")
        self.lands("school.colors.feeling_love", ["Which color symbolizes romance?"], "Red")
        self.lands("school.colors.feeling_sadness", ["what colour is associated with being sad"], "Blue")
        self.lands("school.colors.feeling_envy", ["Which color stands for jealousy?"], "Green")
        self.lands("school.colors.feeling_royalty", ["What color is connected to royalty?"], "Purple")
        self.lands("school.colors.feeling_danger", ["What color usually means warning?"], "Red")
        self.lands("school.colors.feeling_peace", ["What color represents peace?"], "White")

    def test_near_misses(self):
        for m in ["What color should I paint my bedroom to feel calm?", "What does the color red mean?",
                  "What color dress should I wear to a funeral?", "I'm so happy, my favorite color is green!",
                  "What color should I wear to a job interview to look trustworthy?"]:
            c = ask(m)
            self.assertFalse((c.note or "").startswith("school.colors.feeling_"), "%r -> %s" % (m, c.note))


class NumberNamesTest(unittest.TestCase):
    def starts(self, messages, start):
        for m in messages:
            c = ask(m)
            self.assertTrue(c.text.startswith(start), "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def test_names(self):
        self.starts(["My son asked me what a billion is.", "what's a billion"], "A billion is 1,000,000,000")
        self.starts(["Can you tell me what a trillion is?"], "A trillion is 1,000,000,000,000")
        self.starts(["What is a googol?"], "A googol is 1 followed by 100 zeros")
        self.starts(["What does four score mean?"], "As a number, a score is 20")

    def test_relations(self):
        self.starts(["How many millions are in a billion?", "how many billions make a trillion"],
                    "Each name is 1,000 times the one before")
        self.starts(["Which is larger, a trillion or a billion?"], "A trillion is the biggest")

    def test_near_misses(self):
        for m in ["What is a score in basketball?", "What's a good credit score?", "How many zeros are in a billion?"]:
            c = ask(m)
            self.assertFalse(c.text.startswith(("As a number, a score", "Each name is 1,000")), "%r -> %s" % (m, c.note))


class PlanetFactsTest(unittest.TestCase):
    """pybot/modules/planet_facts.py: one number about a named planet, the Moon or Pluto."""

    def note(self, msg):
        from pybot.modules.planet_facts import answer
        from pybot.understanding.normalize import make_turn
        found = answer(make_turn(msg).text)
        return found[0] if found else None

    def test_cells(self):
        cases = {
            "how many hours are in a day on saturn": "saturn.day",
            "How long does it take Neptune to orbit the sun?": "neptune.year",
            "what's the length of a year on pluto": "pluto.year",
            "how long would a trip to Jupiter take?": "jupiter.travel",
            "How long would it take a rocket to reach Saturn?": "saturn.travel",
            "If I weigh 100 pounds, how much would I weigh on Mars?": "mars.gravity",
            "what are Jupiter's moons called": "jupiter.moons",
            "Why does Venus have no moons?": "venus.moons",
            "how far is pluto from the sun": "pluto.distance",
            "How long does the moon take to spin once?": "moon.day",
        }
        for msg, want in cases.items():
            self.assertEqual(self.note(msg), want, msg)

    def test_other_senses_and_known_facts_stay_out(self):
        for msg in ("How long does it take Earth to go around the sun?", "how far away is the moon",
                    "Is it safe to eat fish with mercury?", "What's my horoscope if Venus is in Leo?",
                    "How long would it take to walk to the moon?", "how long does sunlight take to get to mars",
                    "What is the Mars bar made of?", "Does the moon's gravity affect the ocean tides?"):
            self.assertIsNone(self.note(msg), msg)


if __name__ == "__main__":
    unittest.main()
