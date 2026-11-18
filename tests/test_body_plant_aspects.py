"""Body, health, plant and diet aspects (task #797): pybot/knowledge/school/body_health_aspects.py and
plant_diet_aspects.py, plus the 'still sore' wordings of health.vaccine.sore_arm.

Every message here is invented for the test. The test indexes only these files and the files whose
entries used to take these asks (a paint brush tip took bleeding gums, first aid took tetanus, seed
starting took why fruit has seeds, cold prevention took daycare colds, sleep hours took sleep and
colds), so it loads in about a second instead of walking every knowledge file."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.fitness import moves
from pybot.knowledge.food import drinks
from pybot.knowledge.health import colds_flu, first_aid, vaccine_reactions
from pybot.knowledge.home import garden, narrow_asks_more
from pybot.knowledge.school import body_health_aspects, health_basics, plant_diet_aspects
from pybot.knowledge.sleep import basics as sleep_basics
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

_MINE = (body_health_aspects, plant_diet_aspects)
_FILES = _MINE + (vaccine_reactions, first_aid, colds_flu, health_basics, garden, narrow_asks_more, sleep_basics,
                  drinks, moves)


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
MINE = {e["id"] for m in _MINE for e in m.ENTRIES}


def pick(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0] if found else None


LANDS = [
    ("Why does my belly grumble so loudly in the middle of a meeting?", "school.body.stomach_growl"),
    ("My tummy gurgles a lot after dinner, is that normal?", "school.body.stomach_growl"),
    ("How long does it take my body to digest a burger?", "school.body.digestion_time"),
    ("How long is the small intestine?", "school.body.intestine_length"),
    ("Why do I get so drowsy after a heavy meal?", "school.body.sleepy_after_meal"),
    ("What is the lung capacity of an adult?", "school.body.lung_capacity"),
    ("My grandpa smoked for 40 years. What does that do to the lungs?", "school.body.smoking_lungs"),
    ("How many muscles do we have in our body?", "school.body.muscle_count"),
    ("Why do my legs start shaking during squats, is that bad?", "school.body.muscle_shake"),
    ("Can fat turn into muscle if I lift weights?", "school.body.muscle_to_fat"),
    ("My gums started bleeding when I brush. What should I do?", "school.health.gums_bleed"),
    ("Is mouthwash really necessary if I brush twice a day?", "school.health.mouthwash"),
    ("Is it better to brush before breakfast or after?", "school.health.brush_breakfast"),
    ("How long should kids brush their teeth?", "school.health.brush_duration"),
    ("I cut my hand on some rusty metal. Do I need a tetanus booster?", "school.health.tetanus"),
    ("Can I get the flu vaccine and the covid vaccine at the same time?", "school.health.flu_covid_same_visit"),
    ("Does lack of sleep weaken your immune system?", "health.colds.sleep_immunity"),
    ("Is it true you can catch a cold from going out with wet hair?", "health.colds.wet_hair_myth"),
    ("My son keeps getting colds at daycare. Is that normal?", "health.colds.kids_daycare"),
    ("Why do trees have roots, what are they for?", "school.plants.roots_job"),
    ("How do dandelion seeds fly so far in the wind?", "school.plants.dandelion_seeds"),
    ("Why do maple seeds spin when they fall?", "school.plants.maple_seeds"),
    ("How do coconuts travel across the ocean to islands?", "school.plants.coconut_islands"),
    ("My cat came in with burrs stuck in her fur. Are those seeds?", "school.plants.burrs"),
    ("Why do apples have seeds?", "school.plants.why_fruit_seeds"),
    ("How long do vegetable seeds last in storage?", "school.plants.seed_lifespan"),
    ("Do houseplants need darkness or can I keep the grow light on all night?", "school.plants.need_darkness"),
    ("How often should I water my pothos?", "school.plants.houseplant_watering"),
    ("Why are my peace lily's leaves turning yellow?", "school.plants.yellow_leaves"),
    ("What can you eat on the Mediterranean diet?", "school.nutrition.mediterranean_diet"),
    ("Can you explain the DASH diet?", "school.nutrition.dash_diet"),
    ("Why do people in Okinawa live so long?", "school.nutrition.long_life"),
    ("Is drinking apple juice as good as eating an apple?", "school.nutrition.fruit_vs_juice"),
    ("My arm is still sore three days after the flu shot. Is that normal?", "health.vaccine.sore_arm"),
]

# Same words, other subjects: none of these may land on an entry from the two new files.
NEAR_MISSES = [
    "My dog's stomach keeps gurgling at night. Should I call the vet?",
    "How long does it take to digest a long novel like this?",
    "How long is the recovery after colon surgery?",
    "Is wildfire smoke bad for my lungs?",
    "How many muscles does it take to smile?",
    "Why do my hands shake when I'm nervous?",
    "Should I drink a protein shake after my workout?",
    "What's the best mouthwash brand to buy?",
    "What are some good root vegetables for soup?",
    "How do I get rid of dandelions in my lawn?",
    "How long can cooked rice stay in the fridge?",
    "Can I leave the lights on all night for my puppy?",
    "How often should I water my lawn in summer?",
    "Why are my tomato plant leaves turning yellow?",
    "We're going on a Mediterranean cruise. What should I pack?",
    "How long does it take to get to the airport?",
    "How deep do I need to dig to remove tree roots near my patio?",
    "My coffee grinder has burrs. How do I clean them?",
    "My son's school keeps sending him home sick. What are the rules?",
    "Why do my kids love spinning on the playground?",
    "How long do roasted pumpkin seeds keep?",
]


class TestBodyPlantAspects(unittest.TestCase):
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
            got = pick(msg)
            self.assertLess(len(got.text), 560, msg)


if __name__ == "__main__":
    unittest.main()
