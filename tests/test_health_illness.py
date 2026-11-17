"""Health: colds, flu, being sick and stomach trouble (pybot/knowledge/health/colds_flu.py,
stomach.py).

Every message is invented. ROUTES must reach the named entry; NEAR_MISSES share a trigger word
(cold, cough, flu, fever, stay home, reflux, bloat, throw up, backed up) but are about the
weather, a pet, software, a car or another topic, and must stay out of these entries.
"""

import unittest

from pybot import Bot

OURS = ("health.cold.", "health.flu.", "health.sick.", "health.fever.", "health.stomach.")

ROUTES = [
    # colds
    ("I caught a cold from my coworker. How do I get over it quickly?", "health.cold.treat"),
    ("What's the best thing to take for a head cold?", "health.cold.treat"),
    ("My toddler has a runny nose and a cold. What can I give her?", "health.cold.treat"),
    ("How long do colds usually last?", "health.cold.treat"),
    ("What can I do to avoid catching colds at the office?", "health.cold.prevent"),
    ("I seem to get sick every time the seasons change. How do I stop that?", "health.cold.prevent"),
    ("My throat is killing me today. What helps?", "health.cold.sore_throat"),
    ("My son says it hurts to swallow. What should I do?", "health.cold.sore_throat"),
    ("I've been coughing for two weeks after a cold. Is that normal?", "health.cold.cough"),
    ("What helps a tickly cough at night?", "health.cold.cough"),
    ("Do antibiotics help with a sinus infection from a cold?", "health.cold.antibiotics"),
    # flu
    ("I think I caught the flu. How can I feel better faster?", "health.flu.treat"),
    ("Is it worth getting the flu vaccine if I'm healthy?", "health.flu.shot"),
    ("Is it too late in December to get a flu shot?", "health.flu.shot"),
    ("Does the flu jab have side effects?", "health.flu.shot"),
    # being sick
    ("I woke up with a fever and a cough. Should I go to work?", "health.sick.stay_home"),
    ("Should I keep my daughter home from school with a cough?", "health.sick.stay_home"),
    ("I'm not feeling well today. Any tips to recover?", "health.sick.feel_better"),
    ("How long are you contagious with the flu?", "health.sick.contagious"),
    ("Is 99.5 considered a fever?", "health.fever.care"),
    ("My baby has a fever. When should I call the pediatrician?", "health.fever.care"),
    # stomach
    ("I've felt nauseated all afternoon. What can I do?", "health.stomach.nausea"),
    ("I think the sushi I had was bad. I might have food poisoning.", "health.stomach.food_poisoning"),
    ("How long does food poisoning last?", "health.stomach.food_poisoning"),
    ("I keep getting indigestion after big meals. Any advice?", "health.stomach.heartburn"),
    ("What can I do about a stomach ache?", "health.stomach.ache"),
    ("My kid has a bellyache. Should I worry?", "health.stomach.ache"),
    ("I caught a stomach virus. How do I get through it?", "health.stomach.bug"),
    ("What should I eat when I have diarrhea?", "health.stomach.diarrhea"),
    ("What foods help with constipation?", "health.stomach.constipation"),
    ("Why am I so gassy lately?", "health.stomach.bloating"),
]

NEAR_MISSES = [
    "It's a cold day. What should I wear for a walk?",
    "What should I pack for a trip somewhere cold?",
    "Is it bad to sleep in a cold room?",
    "What's a good cold drink for a hot day?",
    "How do I treat a cold sore?",
    "How do I cover my cough properly?",
    "My dog has kennel cough. What should I do?",
    "What was the Spanish flu?",
    "What's a good movie about the 1918 flu pandemic?",
    "Do I have hay fever or a cold?",
    "Should I stay home or go out this weekend?",
    "Is it too cold to go to work by bike?",
    "How do I get rid of bloatware on my new laptop?",
    "My budget feels bloated. How do I trim it?",
    "I backed up my phone to the cloud. Is that enough?",
    "My kitchen sink is backed up. How do I fix it?",
    "The rollercoaster made me throw up. Is that normal?",
    "How do I avoid food poisoning at a picnic?",
    "How long can cooked rice stay in the fridge?",
    "My cat keeps throwing up hairballs. What can I do?",
    "I get butterflies in my stomach before a big game.",
    "How do I make my sourdough starter less acidic?",
    "How do I improve my gas mileage?",
    "Is spicy food bad for your stomach?",
]


class HealthIllnessTest(unittest.TestCase):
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

    def test_children_get_child_advice(self):
        self.assertIn("over age 1", self.ask("My son has a cough and can't sleep. What helps?").text)
        self.assertIn("under 3 months", self.ask("My daughter is running a fever. What should I do?").text)

    def test_flu_shot_cells(self):
        self.assertTrue(self.ask("Can a flu shot give you the flu?").text.startswith("The flu shot can't"))
        self.assertTrue(self.ask("Should I get a flu shot?").text.startswith("Yes"))

    def test_stepping_aside_for_another_ask(self):
        note = self.ask("I'm trying to stay healthy this winter. What vegetables are in season?").note or ""
        self.assertNotEqual(note, "health.cold.prevent")


if __name__ == "__main__":
    unittest.main()
