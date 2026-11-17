"""Health: insurance terms, adult screenings, shaving skin, hand washing, supplement safety, therapy
costs, vaccine reactions, fumes and EpiPens, hotlines, caffeine, vitamin D, telehealth, cold-weather
hydration and exercise intensity (pybot/knowledge/health/*.py), plus cooked food left out overnight
(cooking/fixes.py).

Every message is invented. ROUTES must reach the named entry; NEAR_MISSES share a trigger word
(deductible, network, screening, blade, vegetarian, wash) but are about cars, taxes, wifi, films,
mowers, recipes or laundry, and must stay out of these entries.
"""

import unittest

from pybot import Bot

OURS = ("health.insurance.", "health.screening.", "health.shaving.", "health.hands.", "hygiene.hands.",
        "health.supplements.blood_thinners", "health.vitamins.vegetarian", "health.help.therapy_affordable",
        "health.vaccine.", "health.first_aid.fumes", "health.first_aid.epipen_use", "health.help.hotline",
        "health.help.free_apps", "health.caffeine.limit", "health.vitamins.vitamin_d", "health.doctor.telehealth_",
        "weather.cold.hydration", "health.hydration.enhancers", "health.heart.exercise_intensity",
        "health.relax.guided_imagery", "health.routine.", "health.nutrient.calcium.no_dairy",
        "health.help.therapist_fit")

ROUTES = [
    ("The hospital says I haven't hit my deductible yet. Does that mean I pay the whole thing?",
     "health.insurance.deductible"),
    ("What's the out of pocket maximum on a health plan?", "health.insurance.out_of_pocket"),
    ("I'm picking a health plan at work. Should I go for the lowest premium?", "health.insurance.premium"),
    ("My insurer sent an explanation of benefits. Do I have to pay it?", "health.insurance.eob"),
    ("Can I use my FSA for glasses?", "health.insurance.hsa_fsa"),
    ("My surgeon is out of network. How much more will I pay?", "health.insurance.network"),
    ("I got a huge hospital bill after my ER visit and I can't pay it. What do I do?",
     "health.insurance.medical_bill"),
    ("My dad is 50 and has never had a colonoscopy. Is it too late to get one?", "health.screening.colon"),
    ("What do I eat the day before my colonoscopy prep?", "health.screening.colonoscopy_prep"),
    ("I'm nervous about my first mammogram next week. Does it hurt?", "health.screening.mammogram"),
    ("How often do I need a pap smear?", "health.screening.cervical"),
    ("Should my husband get a PSA test at 58?", "health.screening.prostate"),
    ("How often should I get my cholesterol checked at 35?", "health.screening.cholesterol"),
    ("I'm 30. Which health screenings should I have at my age?", "health.screening.by_age"),
    ("My boyfriend gets razor bumps on his neck every time he shaves. How can he stop them?",
     "health.shaving.ingrown_prevent"),
    ("I have an infected ingrown hair on my bikini line. How do I treat it?", "health.shaving.ingrown_treat"),
    ("How do I soothe razor burn on my legs?", "health.shaving.razor_burn"),
    ("How many shaves before I should replace my razor?", "health.shaving.change_razor"),
    ("My son never scrubs his hands long enough before dinner. How many seconds is enough?",
     "health.hands.how_long"),
    ("How many times a day should my kids wash their hands at school?", "health.hands.when"),
    ("Do I need hot water to wash my hands properly?", "hygiene.hands.water_temperature"),
    ("I'm on warfarin. Is it safe to keep taking my turmeric supplement?", "health.supplements.blood_thinners"),
    ("Does the FDA test vitamins before they go on sale?", "health.supplements.regulated"),
    ("My son just went vegetarian. Does he need any vitamins?", "health.vitamins.vegetarian"),
    ("Therapy is too expensive for me. Are there cheaper options?", "health.help.therapy_affordable"),
    ("How much does a counselor usually charge per session?", "health.help.therapy_cost"),
    ("We left the soup on the stove overnight. Can we still eat it?", "cooking.safety.sit_out"),
    ("My claim for physical therapy got denied. Can I fight it?", "health.insurance.denied_claim"),
    ("Does my health insurance have to approve a CT scan first?", "health.insurance.approval"),
    ("I got a tetanus shot this morning and now my arm is sore. Is that normal?", "health.vaccine.sore_arm"),
    ("I feel achy and have chills after my shingles vaccine. Is that a normal reaction?",
     "health.vaccine.side_effects"),
    ("My 4 month old has been cranky since her shots yesterday. Should I worry?", "health.vaccine.baby_reaction"),
    ("I cleaned the shower with bleach and now my throat burns. What should I do?", "health.first_aid.fumes"),
    ("My nephew carries an epi pen. Where do I inject it if he has a reaction?", "health.first_aid.epipen_use"),
    ("My grandson chewed on a dishwasher pod. What now?", "health.first_aid.swallowed_product"),
    ("Is there a helpline I can text when my anxiety gets bad at night?", "health.help.hotline"),
    ("Is there a free app for stress that doesn't need a subscription?", "health.help.free_apps"),
    ("I have two energy drinks and three coffees a day. Is that too much?", "health.caffeine.limit"),
    ("How much vitamin D should I take every day?", "health.vitamins.vitamin_d_dose"),
    ("Is it dangerous to take 10000 IU of vitamin D?", "health.vitamins.vitamin_d_too_much"),
    ("My telehealth visit is tomorrow and I've never had one. What do I need?",
     "health.doctor.telehealth_prepare"),
    ("Can I get antibiotics from an online doctor?", "health.doctor.telehealth_prescriptions"),
    ("We're going snowboarding at high altitude. Do we need to drink more water?", "weather.cold.hydration"),
    ("Are those water enhancer squirts bad for you?", "health.hydration.enhancers"),
    ("How do I know if I'm pushing hard enough on my bike rides to help my heart?",
     "health.heart.exercise_intensity"),
    ("I wore these jeans three times already. Should I throw them in the wash?", "fashion.care.jeans"),
    ("My counselor told me to try visualization when I panic. How does that work?", "health.relax.guided_imagery"),
    ("My journaling habit never lasts more than a few days. How do I stay consistent?", "health.routine.stick"),
    ("I can't have dairy. What else gives me calcium?", "health.nutrient.calcium.no_dairy"),
    ("Every time we eat out at a buffet I stuff myself. How do I eat less?", "food.portions.eating_out"),
    ("My therapist and I just aren't clicking. Is it okay to find a different therapist?",
     "health.help.therapist_fit"),
    ("I jammed my finger playing volleyball and it's swelling up. Did I break it?", "health.first_aid.broken_bone"),
]

NEAR_MISSES = [
    "What deductible should I pick for my car insurance?",
    "Are my charity donations tax deductible?",
    "My wifi network keeps dropping at night.",
    "How do I build a professional network after college?",
    "Which films are screening at the festival this weekend?",
    "How often should I change the blade on my lawn mower?",
    "I'm vegetarian. What's an easy dinner recipe?",
    "How do I hand wash a wool sweater?",
    "Is premium gas worth it for my car?",
    "How long should I boil rice on the stove?",
    "My loan application was denied. What now?",
    "My dog had his vaccines today and seems tired.",
    "What's the customer service hotline for my bank?",
    "How hard should I push myself when lifting weights?",
    "How do I keep my pipes from freezing this winter?",
    "How much coffee should I use for a French press?",
    "How do I visualize data in Python?",
    "How do I stick to my workout routine?",
    "I'm vegan. Which foods have the most calcium?",
]


class HealthCoverageTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, want in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, want)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(OURS), note)

    def test_broken_bone_mentions_toes_only_for_toes(self):
        self.assertNotIn("toe", self.ask("I think my son broke his arm at soccer. How can I tell?").text)
        self.assertIn("toe", self.ask("I stubbed my toe on the stairs and it's purple. Did I break it?").text)

    def test_pointing_back_at_a_sleep_habit(self):
        note = self.ask("I play video games late every night. Is that actually wrecking my sleep?").note
        self.assertTrue(note.startswith("sleep.screens:"), note)

    def test_overnight_food_gets_the_verdict(self):
        reply = self.ask("I left the chili out overnight. Is it still safe?").text
        self.assertTrue(reply.startswith("Sadly, it"), reply)


if __name__ == "__main__":
    unittest.main()
