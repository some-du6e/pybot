"""Pollution and recycling aspects (task #12).

Each message lands on the entry that answers it. Messages are invented (tests/probes_env.py and
phrasings written after the entries); none are dev prompts. Near misses share a word with an
entry (get rid of, throw away, recycled, air quality, noise) and must not land on one from
pybot/knowledge/school/env_aspects.py."""

import unittest

from pybot import Bot
from pybot.knowledge.school import env_aspects


def ask(msg):
    return Bot(seed=1).respond(msg)


MINE = {e["id"] for e in env_aspects.ENTRIES}

LANDS = [
    # pollution
    ("What causes pollution?", "school.pollution.general_causes"),
    ("I'm concerned about pollution. How does pollution affect our health?", "school.pollution.general_health"),
    ("How does pollution affect animals and plants?", "school.pollution.general_effects"),
    ("I'm worried about pollution. What can I do to help?", "school.pollution.general_prevent"),
    ("I'm worried about pollution in our planet. Is it getting worse?", "school.pollution.general_trend"),
    ("What are the effects of air pollution?", "school.pollution.air_effects"),
    ("How can we reduce air pollution in cities?", "school.pollution.air_prevent"),
    ("Is air pollution getting better?", "school.pollution.air_trend"),
    ("I'm worried about air pollution. Is it safe to go running outside?", "school.pollution.air_exercise"),
    ("Should I still exercise outdoors when there's smog?", "school.pollution.air_exercise"),
    ("How does water pollution affect wildlife?", "school.pollution.water_effects"),
    ("I'm worried about water pollution. How can we prevent it?", "school.pollution.water_prevent"),
    ("I'm worried about pollution in our rivers. What can be done?", "school.pollution.water_prevent"),
    ("Are rivers less polluted than they used to be? Is water pollution improving?", "school.pollution.water_trend"),
    ("I'm worried about ocean pollution. Where does it come from?", "school.pollution.ocean_causes"),
    ("How does plastic affect sea animals?", "school.pollution.ocean_effects"),
    ("How can I help stop ocean pollution?", "school.pollution.ocean_prevent"),
    ("What causes plastic pollution?", "school.pollution.plastic_causes"),
    ("Why is plastic waste so harmful?", "school.pollution.plastic_effects"),
    ("How can we stop plastic pollution?", "school.pollution.plastic_prevent"),
    ("Is plastic pollution getting worse?", "school.pollution.plastic_trend"),
    ("I'm worried about microplastics. Are they harmful?", "school.pollution.microplastics"),
    ("How does soil pollution affect us?", "school.pollution.soil_effects"),
    ("I'm worried about soil pollution. How can we prevent it?", "school.pollution.soil_prevent"),
    ("I'm worried about noise pollution in my neighborhood. What causes it?", "school.pollution.noise_causes"),
    ("Is noise pollution bad for your health?", "school.pollution.noise_effects"),
    ("How can I reduce traffic noise in my bedroom?", "school.pollution.noise_prevent"),
    ("I'm worried about light pollution. How can I reduce it?", "school.pollution.light_prevent"),
    ("Which country is the most polluted?", "school.pollution.most_polluted"),
    # recycling items
    ("I'm trying to reduce my waste at home. Can I recycle pizza boxes?", "school.recycle.pizza_boxes"),
    ("Can plastic bags go in the recycling bin?", "school.recycle.plastic_bags"),
    ("Are coffee cups recyclable?", "school.recycle.coffee_cups"),
    ("Can you recycle glass jars?", "school.recycle.glass"),
    ("Is aluminum foil recyclable?", "school.recycle.foil"),
    ("Can styrofoam be recycled?", "school.recycle.styrofoam"),
    ("Can I recycle paper towels?", "school.recycle.paper_towels"),
    ("Can toilet paper rolls be recycled?", "school.recycle.tubes"),
    ("Can receipts be recycled?", "school.recycle.receipts"),
    ("Can I recycle my old clothes?", "school.recycle.clothes"),
    ("How do I dispose of old light bulbs?", "school.recycle.light_bulbs"),
    ("Are milk cartons recyclable?", "school.recycle.cartons"),
    ("Can egg cartons be recycled?", "school.recycle.egg_cartons"),
    ("Is wrapping paper recyclable?", "school.recycle.wrapping_paper"),
    ("Can I recycle shredded paper?", "school.recycle.shredded_paper"),
    ("How do I get rid of used cooking oil?", "school.recycle.cooking_oil"),
    ("Can cling film be recycled?", "school.recycle.plastic_wrap"),
    ("Can takeout containers go in recycling?", "school.recycle.takeout"),
    ("Why can't black plastic be recycled?", "school.recycle.black_plastic"),
    ("Can I recycle soda cans?", "school.recycle.cans"),
    ("Can cardboard boxes be recycled?", "school.recycle.paper"),
    ("Can I recycle chip bags?", "school.recycle.wrappers"),
    ("How do I get rid of an old mattress?", "school.recycle.mattress"),
    ("How do I dispose of old paint?", "school.recycle.paint"),
    ("Where can I recycle used motor oil?", "school.recycle.motor_oil"),
    ("How should I dispose of expired medicine?", "school.recycle.medicine"),
    ("Can ink cartridges be recycled?", "school.recycle.ink"),
    ("Are mugs and plates recyclable?", "school.recycle.ceramics"),
    ("What should I do with my old Christmas tree?", "school.recycle.christmas_tree"),
    ("Can I recycle plastic straws?", "school.recycle.straws"),
    ("Can I recycle plastic cups?", "school.recycle.plastic_cups"),
    ("Can wine corks be recycled?", "school.recycle.corks"),
    ("What should I do with my old eyeglasses?", "school.recycle.old_glasses"),
    # recycling asks
    ("What can't be recycled?", "school.recycle.cant"),
    ("Why is recycling important?", "school.recycle.why"),
    ("What happens to plastic after you recycle it?", "school.recycle.what_happens"),
    ("How is glass recycled?", "school.recycle.what_happens"),
    ("Is recycling actually worth it?", "school.recycle.worth_it"),
    ("What do the numbers on plastic mean?", "school.recycle.numbers"),
    ("Do I need to rinse containers before recycling them?", "school.recycle.rinse"),
    ("How long does a plastic bottle take to decompose?", "school.recycle.decompose"),
    ("Do biodegradable plastics really break down?", "school.recycle.biodegradable"),
    ("I want to go zero waste. Where do I start?", "school.recycle.less_waste"),
    ("What are some easy ways to help the environment?", "school.env.help_environment"),
]

NEAR_MISSES = [
    "How do I get rid of smelly shoes?",
    "Do shoes go in the washing machine?",
    "How can I get rid of a cold without medicine?",
    "How often should I throw away my toothbrush?",
    "How do I get rid of diaper rash?",
    "How do I get rid of paint on my carpet?",
    "How do I get rid of messy cables behind my TV?",
    "Where can I donate old clothes?",
    "Are clothes made from recycled plastic good for the environment?",
    "How do I clean my recycling bin?",
    "Should I throw away moldy bread?",
    "How do I get rid of bed bugs in my mattress?",
    "I'm tired of my job. What should I do?",
    "What's the air quality today?",
    "How can I improve the air quality in my home?",
    "The air quality is bad today. Should my kids play outside?",
    "My baby sleeps better with white noise. Is that okay?",
    "Why does my fridge make so much noise?",
    "Are electric cars better than gas cars for air pollution?",
    "How do I get rid of glass stains in the dishwasher?",
    "What are some good books about recycling for kids?",
    "Can I put shoes in the dryer?",
]


class EnvAspectsTest(unittest.TestCase):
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
        for e in env_aspects.ENTRIES:
            for a in e["answers"]:
                self.assertLess(len(a), 460, e["id"])


if __name__ == "__main__":
    unittest.main()
