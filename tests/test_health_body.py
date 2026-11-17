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
    ("Which vegetables are high in iron?", "health.nutrient.iron.foods"),
    ("I don't drink milk. Where can I get calcium?", "health.nutrient.calcium.foods"),
    ("What foods are good sources of vitamin B12?", "health.nutrient.b12.foods"),
    ("Can you get folic acid deficiency from a bad diet?", "health.nutrient.folate.low"),
    ("What are the signs that I'm lacking magnesium?", "health.nutrient.magnesium.low"),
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
    ("I'm exhausted today. Is it okay to have another coffee?", "health.habits.tired_coffee"),
    ("I'm pretty tired. Should I still go to the gym tonight?", "health.habits.tired_workout"),
    ("Could my headaches be because of my computer screen?", "health.ache.headache_causes"),
    # getting older
    ("I'm turning 60 this year. What health screenings do I need?", "health.aging.screenings"),
    ("I'm in my sixties. How do I keep my brain healthy?", "health.aging.mind_sharp"),
    ("I'm getting older and want to stay active. What should I try?", "health.aging.exercise"),
    # ears, eyes, hands, accidents
    ("I have a terrible earache. What can I do?", "health.ear.ache"),
    ("My daughter woke up with crusty eyes. Could it be pink eye?", "health.eye.pink_eye"),
    ("Is it okay to use hand sanitizer instead of washing my hands?", "health.hands.sanitizer"),
    ("I stubbed my toe hard and I think it's broken.", "health.first_aid.broken_bone"),
    ("My toddler swallowed a marble. What should I do?", "health.first_aid.swallowed_object"),
    ("Is it bad if my son swallowed a watermelon seed?", "health.first_aid.swallowed_gum"),
    # cold season, supplements, getting older
    ("I'm trying to stay healthy this winter. Do zinc lozenges help with colds?", "health.cold.supplements"),
    ("Does taking vitamin C actually prevent colds?", "health.cold.supplements"),
    ("What are the best ways to strengthen my immune system?", "health.immune.boost"),
    ("Are vitamin supplements FDA approved?", "health.supplements.regulated"),
    ("Is it safe to take fish oil with blood thinners?", "health.supplements.interactions"),
    ("Do probiotics really help digestion?", "health.supplements.probiotics"),
    ("I just turned 50. Do I need a shingles shot?", "health.aging.shingles"),
    ("I'm in my 60s. Which vaccinations should I keep up with?", "health.aging.vaccines"),
    ("My joints feel stiff every morning now that I'm older. What helps?", "health.aging.joints"),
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
    "I broke my phone screen. Can it be fixed?",
    "My older sister is in her senior year of high school. Any gift ideas?",
    "How do I make homemade hand sanitizer?",
    "My dog swallowed a sock. What should I do?",
    "I'm tired of my workout routine. Any new ideas?",
    "What's the best coffee maker for a small kitchen?",
    "My ears pop on every flight. How can I stop it?",
    "Should I get my ears pierced at a salon?",
    "What foods are rich in vitamin C?",
    "Is vitamin C serum good for my skin?",
    "How does the immune system fight germs?",
    "My older brother needs his vaccines for a trip to Kenya. Which ones?",
    "My knees hurt after running. What should I do?",
    "How do I fix my roof shingles?",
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

    def test_every_nutrient_has_its_cells(self):
        from pybot.knowledge.health import nutrients
        ids = set(e["id"] for e in nutrients.ENTRIES)
        for key, (_, foods, _) in nutrients.NUTRIENTS.items():
            self.assertIn("health.nutrient.%s.low" % key, ids)
            self.assertEqual("health.nutrient.%s.foods" % key in ids, bool(foods))

    def test_other_food_sources_go_to_the_school_table(self):
        self.assertEqual(self.ask("Which foods are high in vitamin D?").note, "school.nutrition.nutrient_foods")

    def test_cells_stay_short(self):
        from pybot.knowledge.health import nutrients
        for key, (_, foods, low) in nutrients.NUTRIENTS.items():
            with self.subTest(nutrient=key):
                self.assertLessEqual(len(foods or ""), 420)
                self.assertLessEqual(len(low), 420)


if __name__ == "__main__":
    unittest.main()
