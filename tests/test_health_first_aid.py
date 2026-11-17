"""Health: hydration asks, the practical side of doctor visits, and first aid
(pybot/knowledge/health/hydration.py, doctor_visits.py, first_aid.py).

Every message is invented. ROUTES must reach the named entry; NEAR_MISSES share a trigger word
(burn, cut, stitch, sting, bring, nervous, fast, thirsty, choke, stroke) but are about something
else, and must stay out of these entries.
"""

import unittest

from pybot import Bot

OURS = ("health.hydration.", "health.doctor.", "health.first_aid.")

ROUTES = [
    # hydration
    ("I'm trying to drink more fluids. Does coffee count toward my water intake?", "health.hydration.drinks_count"),
    ("Does drinking tea dehydrate you?", "health.hydration.drinks_count"),
    ("Does milk count as hydration?", "health.hydration.drinks_count"),
    ("I always forget to drink water at work. How can I remember?", "health.hydration.reminders"),
    ("Any tips for drinking more water during the day?", "health.hydration.reminders"),
    ("How can I tell if I'm properly hydrated?", "health.hydration.enough"),
    ("How do I know if I'm drinking enough water?", "health.hydration.enough"),
    ("Can you actually drink too much water?", "health.hydration.too_much"),
    ("Which foods help keep you hydrated?", "health.hydration.water_foods"),
    ("It's so hot out and I can't stop feeling thirsty. Is that the heat?", "health.hydration.thirst"),
    ("Why am I so thirsty all the time?", "health.hydration.thirst"),
    ("What's the quickest way to rehydrate after a stomach bug?", "health.hydration.rehydrate"),
    ("Is seltzer as good as plain water for hydration?", "health.hydration.sparkling"),
    ("Is sparkling water bad for your teeth?", "health.hydration.sparkling"),
    ("Is Gatorade better than water for staying hydrated?", "health.hydration.sports_drinks"),
    ("When is the best time of day to drink water?", "health.hydration.best_time"),
    ("Is drinking water during meals bad for digestion?", "health.hydration.with_meals"),
    ("Is room temperature water healthier to drink than ice water?", "health.hydration.water_temperature"),
    ("Will drinking more water clear up my skin?", "health.hydration.skin"),
    # doctor visits
    ("I'm seeing a new doctor on Friday. What do I need to bring?", "health.doctor.what_to_bring"),
    ("Is it okay to bring a friend to my doctor's appointment?", "health.doctor.bring_someone"),
    ("How early should I get to a doctor's appointment?", "health.doctor.arrive_early"),
    ("I get really nervous before going to the doctor. How can I calm down?", "health.doctor.nervous"),
    ("What questions should I ask my doctor at my annual physical?", "health.doctor.questions"),
    ("What should I expect at my first physical exam?", "health.doctor.checkup_expect"),
    ("How often do adults need a checkup?", "health.doctor.how_often"),
    ("Do I need to fast before blood work?", "health.doctor.fasting"),
    ("Can I drink coffee before a cholesterol test?", "health.doctor.fasting"),
    ("When do blood work results usually come back?", "health.doctor.test_results"),
    ("How do I check whether my insurance covers a medication?", "health.doctor.prescription_coverage"),
    ("Is a telemedicine visit as good as going in person?", "health.doctor.telehealth"),
    ("How long does a typical doctor visit take?", "health.doctor.how_long"),
    ("I need to reschedule my doctor's appointment. What's the best way?", "health.doctor.cancel"),
    ("My cough cleared up. Should I cancel my doctor's appointment?", "health.doctor.feeling_better"),
    ("What should I expect at my first visit with a new doctor?", "health.doctor.checkup_expect"),
    # first aid
    ("I just scalded my hand with boiling water. What should I do?", "health.first_aid.burn"),
    ("My daughter touched the iron and burned her finger. Help!", "health.first_aid.burn"),
    ("I sliced my thumb with a kitchen knife. How do I take care of it?", "health.first_aid.kitchen_cut"),
    ("I cut my hand on a broken glass and it won't stop bleeding.", "health.first_aid.serious_cut"),
    ("Does a deep cut on my knee need stitches?", "health.first_aid.serious_cut"),
    ("My kid gets a bloody nose almost every week. Why?", "health.first_aid.nosebleed"),
    ("My nose started bleeding out of nowhere. How do I stop it?", "health.first_aid.nosebleed"),
    ("A wasp stung my arm. How do I make it stop hurting?", "health.first_aid.sting"),
    ("These bug bites are driving me crazy. What helps the itch?", "health.first_aid.bug_bites"),
    ("What's the right way to remove a tick?", "health.first_aid.tick"),
    ("I fell asleep by the pool and now I have a bad sunburn. What helps?", "health.first_aid.sunburn"),
    ("I rolled my wrist at the gym. Should I use a heating pad or an ice pack?", "health.first_aid.ice_or_heat"),
    ("What do you do if a baby is choking?", "health.first_aid.choking"),
    ("How many chest compressions per minute in CPR?", "health.first_aid.cpr"),
    ("What does a heart attack feel like?", "health.first_aid.heart_attack"),
    ("What are the signs of a stroke?", "health.first_aid.stroke"),
    ("My nephew swallowed a magnet. Is that dangerous?", "health.first_aid.swallowed_battery"),
    ("My toddler got into the dishwasher pods and might have swallowed one. What now?",
     "health.first_aid.swallowed_product"),
    ("How do I get a splinter out of my kid's foot?", "health.first_aid.splinter"),
    ("My grandpa fainted in the kitchen. What should I do?", "health.first_aid.fainting"),
    ("I feel faint when I stand up too fast. What should I do?", "health.first_aid.fainting"),
    ("I want to learn the basics of first aid. Where should I start?", "health.first_aid.basics"),
    ("How long does a CPR certification last?", "health.first_aid.course"),
]

NEAR_MISSES = [
    "How many calories does a spin class burn?",
    "I burned the toast again. How do I clean the toaster?",
    "I'm totally burned out from studying. Any advice?",
    "How do I burn a playlist onto a CD?",
    "Is it safe to burn incense indoors?",
    "I cut my bangs too short. How can I fix them?",
    "How do I cut back on caffeine?",
    "How do I do a blanket stitch when sewing?",
    "How do I get blood from a nosebleed out of my pillowcase?",
    "How do I get rid of a wasp nest under my deck?",
    "Why do bees die after they sting?",
    "My cat got stung by a bee. Should I take her to the vet?",
    "How do I keep mosquitoes away from my backyard?",
    "What ice packs keep a cooler cold the longest?",
    "I always choke under pressure in tennis matches. Any tips?",
    "How can I improve my backstroke?",
    "Should I try intermittent fasting to lose weight?",
    "What should I bring to a job interview?",
    "What should I bring to my dog's vet appointment?",
    "I'm nervous about my driving test. Any tips?",
    "How early should I arrive for an international flight?",
    "What questions should I ask a wedding photographer?",
    "Does my car insurance cover hail damage?",
    "Is coffee bad for your heart?",
    "My plants look thirsty. How often should I water them?",
    "Is club soda good for getting wine out of carpet?",
    "I need to hand out flyers for my bake sale. Any tips?",
    "Do I need a physical therapist for my back?",
    "How often should I get my furnace checked?",
    "I'm anxious about my health lately. Should I see a doctor?",
    "My dog swallowed a sock. What should I do?",
    "That movie almost gave me a heart attack!",
    "Is it okay to give my baby water?",
    "What's the best time to water tomato plants?",
    "How do I make a homemade sports drink?",
    "Should I rinse pasta with cold water?",
    "I need to cancel my hair appointment. How much notice should I give?",
    "How long does it take to get a doctor's appointment?",
]


class HealthFirstAidTest(unittest.TestCase):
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

    def test_dehydration_ask_gets_a_no(self):
        self.assertTrue(self.ask("Does coffee dehydrate you?").text.startswith("Not really"))
        self.assertTrue(self.ask("Does coffee count as water?").text.startswith("Yes"))

    def test_heat_thirst_says_yes(self):
        text = self.ask("I'm super thirsty this afternoon. Is it because of the heatwave?").text
        self.assertTrue(text.startswith("Most likely, yes"), text)

    def test_burns_on_children_get_checked(self):
        text = self.ask("My toddler burned his hand on the oven door. What do I do?").text
        self.assertIn("young child", text)

    def test_poison_line_is_named(self):
        self.assertIn("1-800-222-1222", self.ask("My son swallowed some laundry detergent!").text)

    def test_replies_stay_short(self):
        for msg, _ in ROUTES:
            with self.subTest(msg=msg):
                self.assertLessEqual(len(self.ask(msg).text), 460)


if __name__ == "__main__":
    unittest.main()
