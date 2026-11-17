"""Everyday words that matched an entry about something else: "house right" and "upstage me" got stage
directions, "change the settings" got set changes, backyard swings got understudies, an exercise
programme got Playbill, tattoo and bank appointments got the doctor's-visit answers, a cocktail dress
got cocktail trends, a beach body got boardwalk snacks, a mountain weekend got downhill braking, and "can barely walk" kept an old dog
from the end-of-life answer. Each near miss sits next to an ask the entry must still answer."""

import unittest

from pybot import Bot

# (message, an entry id the reply must not come from)
MISSES = [
    ("Should we buy a house right before the holidays or wait until spring?", "ent.stage_facts.stage_directions"),
    ("The house left to me by my aunt needs a new roof. Where do I start?", "ent.stage_facts.stage_directions"),
    ("My cousin always tries to upstage me at family dinners. What should I do?", "ent.stage_facts.stage_directions"),
    ("How do I change the settings so my laptop shows the date in the taskbar?", "ent.stage_facts.set_changes"),
    ("What's the scenery like on a drive through Utah? What should we play on the way?",
     "ent.stage_facts.set_changes"),
    ("Which swings are safest for a toddler's play area in the garden?", "ent.stage_facts.understudy"),
    ("Is there a free programme that can show me how to budget?", "ent.stage_facts.playbill"),
    ("I'm nervous about my tattoo appointment on Friday. Any advice?", "health.doctor.nervous"),
    ("How long does a hairdresser appointment for highlights take?", "health.doctor.how_long"),
    ("Can I bring my mom to my appointment with the mortgage advisor?", "health.doctor.bring_someone"),
    ("I need a cocktail dress for a gala. Which styles are in right now?", "food.cocktails"),
    ("We're driving to the mountains for a long weekend. What activities do you suggest?",
     "transport.car_owner.mountain_driving"),
    ("Is it time to put my dog down? She's 15 and can hardly walk anymore.", "pets.dogs.exercise_needs"),
    ("I'm working on my beach body before July. Which foods help?", "travel.prep.beach_food"),
]

# (message, the entry id that must still answer)
HITS = [
    ("Which side is stage left if I'm watching from the audience?", "ent.stage_facts.stage_directions"),
    ("Are house right seats any good in this theater?", "ent.stage_facts.stage_directions"),
    ("How does the stage crew change the sets so fast in a Broadway show?", "ent.stage_facts.set_changes"),
    ("What does a swing do in a Broadway musical?", "ent.stage_facts.understudy"),
    ("What is a Playbill, and is it free?", "ent.stage_facts.playbill"),
    ("I'm really nervous about my appointment with the doctor next week. How can I calm down?",
     "health.doctor.nervous"),
    ("Can my husband come with me to my appointment with the specialist?", "health.doctor.bring_someone"),
    ("What are the popular cocktails people order lately?", "food.cocktails"),
    ("Any tips for driving on steep mountain roads in the snow?", "transport.car_owner.mountain_driving"),
    ("My old dog can barely walk. How do I know when it's time to put him down?", "pets.dogs.end_of_life"),
    ("Heading to the coast this weekend. What foods should we try by the water?", "travel.prep.beach_food"),
]


class TriggerNearMissTest(unittest.TestCase):
    def test_misses(self):
        for msg, eid in MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(eid, Bot(seed=0).respond(msg).note)

    def test_hits(self):
        for msg, eid in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(eid, Bot(seed=0).respond(msg).note)


if __name__ == "__main__":
    unittest.main()
