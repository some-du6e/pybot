"""Health: vitamins and minerals, everyday aches, check-up numbers and habits
(pybot/knowledge/health/nutrients.py, aches.py, heart.py, habits.py).

Every message is invented. ROUTES must reach the named entry; NEAR_MISSES share a trigger word
(iron, zinc, calcium, energy, mask, neck, dizzy, drink less, blood pressure) but are about clothes,
cooking, cleaning, a home, skincare or a workout, and must stay out of these entries.
"""

import unittest

from pybot import Bot

OURS = ("health.nutrient.", "health.vitamins.", "health.ache.", "health.heart.", "health.habits.")

ROUTES = [
    # nutrients by aspect
    ("What should I eat to get more vitamin D in winter?", "health.nutrient.vitamin_d.foods"),
    ("Which vegetables are high in iron?", "health.nutrient.iron.foods"),
    ("I don't drink milk. Where can I get calcium?", "health.nutrient.calcium.foods"),
    ("What are some foods rich in magnesium?", "health.nutrient.magnesium.foods"),
    ("Which foods contain zinc?", "health.nutrient.zinc.foods"),
    ("What are natural sources of folic acid?", "health.nutrient.folate.foods"),
    ("How can I get omega 3s without eating fish?", "health.nutrient.omega_3.foods"),
    ("How would I know if I'm not getting enough vitamin B12?", "health.nutrient.b12.low"),
    ("What are the symptoms of low potassium?", "health.nutrient.potassium.low"),
    ("Can a vitamin D deficiency make you tired?", "health.nutrient.vitamin_d.low"),
    # vitamins
    ("Should I take my multivitamin in the morning or at night?", "health.vitamins.best_time"),
    ("Is it better to take fish oil with food?", "health.vitamins.best_time"),
    ("How do I choose a good multivitamin?", "health.vitamins.choose_multivitamin"),
    ("Do gummy vitamins actually work?", "health.vitamins.gummies"),
    ("Is it possible to get all your nutrients from food alone?", "health.vitamins.from_food"),
    ("I just went vegan. How do I get enough B12?", "health.vitamins.vegan_b12"),
    # aches
    ("My neck is stiff from working on my laptop all day. What helps?", "health.ache.neck"),
    ("I slept wrong and now I have a crick in my neck.", "health.ache.neck"),
    ("My tooth is throbbing and I can't see a dentist until Monday.", "health.ache.toothache"),
    ("Why are my teeth so sensitive to cold drinks?", "health.ache.sensitive_teeth"),
    ("I get lightheaded when I stand up. What should I do?", "health.ache.dizzy"),
    ("Why do I keep getting headaches every morning?", "health.ache.headache_causes"),
    # numbers
    ("My doctor said my cholesterol is borderline. How do I bring it down?", "health.heart.cholesterol"),
    ("What do my HDL and LDL numbers mean?", "health.heart.cholesterol"),
    ("Is 135 over 85 a normal blood pressure?", "health.heart.blood_pressure"),
    ("What's the right way to take my blood pressure at home?", "health.heart.blood_pressure"),
    ("How do I calculate my BMI?", "health.heart.bmi"),
    # habits
    ("I've felt so sluggish lately. How can I get my energy back?", "health.habits.energy"),
    ("I want to cut back on drinking. Where do I start?", "health.habits.drink_less"),
    ("Should I wear a face mask on a plane during cold season?", "health.habits.mask"),
]

NEAR_MISSES = [
    "How do I iron a silk blouse?",
    "How do I season a cast iron skillet?",
    "Is zinc oxide sunscreen safe for kids?",
    "How do I get calcium deposits off my shower head?",
    "What vitamins do dogs need?",
    "How can I make my house more energy efficient?",
    "What should I eat before a workout for more energy?",
    "My kids have so much energy. How do I tire them out?",
    "What's a good face mask for dry skin?",
    "Where can I buy a Halloween mask?",
    "My guitar neck feels warped. Can I fix it?",
    "That job is a real pain in the neck.",
    "I feel dizzy on roller coasters. Is that normal?",
    "I get dizzy when I run. Should I stop?",
    "I'm trying to drink less coffee. Any tips?",
    "How do I drink more water?",
    "How can I lower my blood pressure naturally?",
    "Are eggs bad for your cholesterol?",
    "What does vitamin C do for your body?",
    "Is it safe to take vitamin D every day?",
    "What is the body mass index?",
    "What time of day should I water my plants?",
    "What's the best time to study for an exam?",
]


class HealthBodyTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(OURS), note)

    def test_every_nutrient_has_both_cells(self):
        from pybot.knowledge.health import nutrients
        ids = set(e["id"] for e in nutrients.ENTRIES)
        for key in nutrients.NUTRIENTS:
            self.assertIn("health.nutrient.%s.foods" % key, ids)
            self.assertIn("health.nutrient.%s.low" % key, ids)

    def test_cells_stay_short(self):
        from pybot.knowledge.health import nutrients
        for key, (_, foods, low) in nutrients.NUTRIENTS.items():
            with self.subTest(nutrient=key):
                self.assertLessEqual(len(foods), 420)
                self.assertLessEqual(len(low), 420)


if __name__ == "__main__":
    unittest.main()
