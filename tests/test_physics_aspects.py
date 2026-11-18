"""Physics aspects (task #13): the other sides of the light, sound, energy, heat and color topics.

Each message lands on the entry that answers it. Messages are invented for these tests; none are dev
prompts. Near misses reuse the same words for geometry, shopping, pets, cooking, clothes, cars and
health, and must not land on an entry from pybot/knowledge/school/physics_aspects.py."""

import unittest

from pybot import Bot
from pybot.knowledge.school import physics_aspects


def ask(msg):
    return Bot(seed=1).respond(msg)


MINE = {e["id"] for e in physics_aspects.ENTRIES}

LANDS = [
    ("My son noticed his shadow on the wall gets huge when he stands right next to the lamp. Why?",
     "school.light.shadow_near_light"),
    ("Why does my shadow get smaller when I move away from the flashlight?", "school.light.shadow_near_light"),
    ("Why do I see two shadows when I walk between two street lamps at night?", "school.light.several_shadows"),
    ("How does a sundial use shadows to tell time?", "school.light.sundial"),
    ("We want to build a sundial for a school project. How do we make one?", "school.light.sundial"),
    ("Why can you see through glass but not through a brick wall?", "school.light.see_through_why"),
    ("What does a prism do to sunlight?", "school.light.prism"),
    ("Why does my basil keep leaning toward the window?", "school.plants.lean_toward_light"),
    ("Do sunflowers really follow the sun?", "school.plants.lean_toward_light"),
    ("Can my herbs grow under grow lights in a basement?", "school.plants.artificial_light"),
    ("Is a regular ceiling light enough for a snake plant?", "school.plants.artificial_light"),
    ("What happens to a plant if you leave it in a dark closet?", "school.plants.kept_in_dark"),
    ("Which window direction is best for succulents?", "school.plants.window_direction"),
    ("How many hours of light do houseplants need each day?", "school.plants.how_much_light"),
    ("Why do boys' voices get deeper during puberty?", "school.sound.voice_pitch"),
    ("Why is my voice so much deeper in the morning?", "school.sound.voice_pitch"),
    ("Why do people sound so good singing in the shower?", "school.sound.shower_singing"),
    ("What's the range of human hearing in hertz?", "school.sound.hearing_range"),
    ("Why does a train horn sound different as it passes by?", "school.sound.doppler"),
    ("Why does breathing helium make your voice so squeaky?", "school.sound.helium_voice"),
    ("Is it dangerous to inhale helium from balloons?", "school.sound.helium_voice"),
    ("Why do we see fireworks before we hear the bang?", "school.sound.see_before_hear"),
    ("What happens to wind farms on days with no wind?", "school.energy.wind_calm_days"),
    ("Why are there fewer wolves than deer in a forest?", "school.food_chain.fewer_predators"),
    ("Does a blanket actually make heat or just keep you warm?", "school.heat.blanket_warmth"),
    ("Why do black cars get so hot in the summer sun?", "school.heat.dark_colors_hot"),
    ("Why does a metal slide burn your legs in summer but a plastic one doesn't?", "school.heat.metal_hot_in_sun"),
    ("Why does a marble roll farther on a wood floor than on a rug?", "school.forces.roll_farther"),
    ("What are analogous colors?", "school.colors.analogous"),
    ("What is a triadic color scheme?", "school.colors.triadic"),
    ("What does split complementary mean in painting?", "school.colors.split_complementary"),
    ("Can the color of your bedroom walls affect your mood?", "school.colors.room_mood"),
    ("Which colors are best for helping kids focus on homework?", "school.colors.focus_study"),
    ("Where does the saying feeling blue come from?", "school.colors.feeling_blue_idiom"),
    ("Why can't I see my shadow when it's overcast?", "school.light.cloudy_shadows"),
    ("Is the speed of sound different in winter than in summer?", "school.sound.speed_temperature"),
    ("Is it true an opera singer can shatter a glass with a high note?", "school.sound.break_glass"),
    ("My daughter is 8 and starting lessons. What violin size should we rent?", "school.sound.violin_size"),
    ("How do decomposers fit into the flow of energy in an ecosystem?", "school.food_chain.decomposers_energy"),
    ("I'm learning about food chains. Why are plants called producers?", "school.food_chain.why_producers"),
    ("Will I save money on my electric bill by doing laundry in cold water?", "school.energy.cold_water_wash"),
    ("Why does my laptop charger get so hot?", "school.electricity.charger_warm"),
    ("My kids asked why the sand burns their feet but the ocean is cold. Why?", "school.heat.sand_vs_water"),
]

NEAR_MISSES = [
    "What's the volume of a triangular prism with a base area of 6 and a height of 10?",
    "My plant pot leans to one side. How do I repot it?",
    "What plants can survive in a dark room?",
    "Is it safe to leave a lamp on all night?",
    "What's the best way to get a deeper voice for singing?",
    "How do I stop my voice from cracking when I'm nervous?",
    "Can you recommend a good speaker for the shower?",
    "What should I do when an ambulance siren comes up behind me?",
    "Is a helium balloon arch hard to make?",
    "Is wind power cheaper than solar?",
    "Why are there fewer tigers than there used to be?",
    "Which winter jacket keeps you warm at minus 30?",
    "Should I wear black or white to a summer wedding?",
    "My metal water bottle gets hot in the car. Is it safe to drink from?",
    "Why does my car go farther on the highway?",
    "Is green tea linked to weight loss?",
    "Is red meat associated with heart disease?",
    "What eyeshadow goes with a black dress?",
    "Can I see through his excuses?",
    "How should I dress my kids in layers to keep warm on a ski trip?",
    "Why do motorcycles pass so close to cars on the highway?",
    "Why does my voice crack when I try to hit high notes?",
    "How can I practice singing in the shower without bothering my roommate?",
    "I've been feeling blue lately. Any tips to cheer up?",
    "What's the best way to get sand out of my car?",
    "Which phone charger should I buy for fast charging?",
    "How do I clean a shower door with hard water stains?",
    "I'm studying for a color theory exam. What is a tint?",
]


class PhysicsAspectsTest(unittest.TestCase):
    def test_lands(self):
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
            if (c.note or "") in MINE:
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_answers_are_short(self):
        for e in physics_aspects.ENTRIES:
            for a in e["answers"]:
                if not callable(a):
                    self.assertLess(len(a), 420, e["id"])


if __name__ == "__main__":
    unittest.main()
