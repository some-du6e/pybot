"""Body, health, nutrition and plant aspects, batch 2 (task #797): pybot/knowledge/school/body_plant_more.py.

Every message here is invented for the test. The test indexes only that file, the two batch-1 files and
the files whose entries answered these asks before (dental fallback rows, fitness equipment, seed needs,
fruit verdicts), so it loads in about a second instead of walking every knowledge file."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.fitness import moves
from pybot.knowledge.school import body_health_aspects, body_plant_more, health_basics, plant_diet_aspects
from pybot.knowledge.school import plants_basics
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

_FILES = (body_plant_more, body_health_aspects, plant_diet_aspects, health_basics, plants_basics, moves)


def _index():
    """A knowledge module over _FILES only."""
    entries = [dict(e, source=m.__name__) for m in _FILES for e in m.ENTRIES]
    k = Knowledge()
    saved = registry.knowledge_entries
    registry.knowledge_entries = lambda: entries
    try:
        k.warm()
    finally:
        registry.knowledge_entries = saved
    return k


_K = _index()
MINE = {e["id"] for e in body_plant_more.ENTRIES}


def pick(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0] if found else None


LANDS = [
    ("Which foods help support the immune system in winter?", "school.health.immune_foods"),
    ("Do teeth whitening kits damage enamel?", "school.health.whitening_strips"),
    ("Is a medium or soft toothbrush better?", "school.health.toothbrush_soft_hard"),
    ("My teeth look stained from coffee. Why does that happen?", "school.health.yellow_teeth"),
    ("How many times a day do we breathe?", "school.body.breaths_per_day"),
    ("Why does my chest hurt when I breathe in cold air?", "school.body.cold_air_breathing"),
    ("How can I improve my lung health?", "school.body.stronger_lungs"),
    ("What makes muscles grow after a workout?", "school.body.muscle_growth"),
    ("What is hydrochloric acid in the stomach for?", "school.body.stomach_acid"),
    ("What is the appendix for?", "school.body.appendix"),
    ("What are the signs of appendicitis?", "school.body.appendix"),
    ("Why does hot sauce make my nose run?", "school.body.spicy_burn"),
    ("How can I stop beans from giving me gas?", "school.body.beans_gas"),
    ("Why do we make saliva?", "school.body.saliva"),
    ("Is a sedentary lifestyle bad for your health?", "school.body.sitting_all_day"),
    ("Can eating too much protein hurt your kidneys?", "school.nutrition.too_much_protein"),
    ("What are amino acids?", "school.nutrition.complete_protein"),
    ("Is protein powder really necessary to build muscle?", "school.nutrition.protein_powder"),
    ("What do Japanese people put in a bento?", "school.nutrition.bento"),
    ("What ingredients are in miso soup?", "school.nutrition.miso_soup"),
    ("Is the wasabi at sushi restaurants real?", "school.nutrition.wasabi"),
    ("Is a traditional Japanese diet healthy?", "school.nutrition.japanese_healthy"),
    ("Is it bad to eat fruit before bed?", "school.nutrition.fruit_at_night"),
    ("Are raisins as healthy as grapes?", "school.nutrition.dried_fruit"),
    ("Where do potatoes store their food?", "school.plants.food_storage"),
    ("Is misting good for my fern?", "school.plants.misting"),
    ("Why do my spider plant's tips keep going brown?", "school.plants.brown_tips"),
    ("How often should I feed my houseplants with fertilizer?", "school.plants.fertilizer"),
    ("Do plants like music?", "school.plants.talking_music"),
    ("My pothos is overwatered. Can I save it?", "school.plants.overwatering"),
    ("Can you grow vegetables in sandy soil?", "school.plants.sand"),
    ("How do squirrels help plant trees?", "school.plants.animals_spread_seeds"),
    ("Why do pine cones need a wildfire to open?", "school.plants.fire_seeds"),
]

# Same words, other subjects: none of these may land on an entry from body_plant_more.py.
NEAR_MISSES = [
    "My dog has yellow teeth. Is that bad?",
    "Is a soft or hard bristle hairbrush better for curly hair?",
    "How many breaths per minute should my dog take?",
    "Why can I see my breath in cold weather?",
    "How do I build bigger arms at the gym?",
    "I have heartburn from too much stomach acid. What helps?",
    "Can you help me format the appendix of my report?",
    "How do I format an appendix in APA style?",
    "Where does the appendix go in a business proposal?",
    "My chili is too spicy. How do I fix it?",
    "How do I cook dried beans in a slow cooker?",
    "My baby spits up after every feeding. Is that normal?",
    "My lower back hurts from sitting all day. Any stretches?",
    "What's the best protein powder brand?",
    "Where can I buy a good bento box for my son?",
    "How do I make miso soup at home?",
    "Are wasabi peas a healthy snack?",
    "Should I mist my face with rose water?",
    "Why are the tips of my fingernails turning brown?",
    "How often should I fertilize my lawn?",
    "Is it okay to play music for my baby at night?",
    "Is drinking too much water bad for you?",
    "What's the best sand for a kids' sandbox?",
    "How do I keep birds from eating my grass seed?",
    "Can I burn old seed packets in the fire pit?",
    "How do I store food in my pantry so it lasts?",
    "What foods are bad for an autoimmune disease?",
    "My cat's teeth look stained. What should I do?",
]


class TestBodyPlantMore(unittest.TestCase):
    def test_lands(self):
        for msg, want in LANDS:
            got = pick(msg)
            self.assertIsNotNone(got, msg)
            self.assertEqual(got.note, want, msg)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            got = pick(msg)
            self.assertFalse(got is not None and got.note in MINE, "%s -> %s" % (msg, got and got.note))

    def test_short_answers(self):
        for msg, want in LANDS:
            self.assertLess(len(pick(msg).text), 560, msg)


if __name__ == "__main__":
    unittest.main()
