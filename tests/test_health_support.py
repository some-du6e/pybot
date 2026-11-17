"""Health: low mood, loneliness, getting help, what stress does to the body, and ways to de-stress
(pybot/knowledge/health/mood.py, support.py, stress_effects.py, methods.py, overwhelm.py).

Every message is invented, mostly in the pool's "I'm feeling stressed and ... ?" shape. ROUTES
must reach the named entry; NEAR_MISSES share a trigger word but are about grief, a pet, a child,
a physical symptom or another topic, and must stay out of these entries.
"""

import unittest

from pybot import Bot

OURS = ("health.mood.", "health.help.", "health.stress.", "health.method.", "health.overwhelm.")

ROUTES = [
    # low mood and loneliness
    ("I've been feeling really down lately. Do you have any advice?", "health.mood.down"),
    ("I'm feeling sad today. What can I do to cheer myself up?", "health.mood.down"),
    ("I've been feeling unmotivated and down. Any suggestions?", "health.mood.down"),
    ("I'm in a bit of a funk lately. How do I snap out of it?", "health.mood.down"),
    ("Every winter I get really down. What helps?", "health.mood.down"),
    ("Is it normal to feel sad sometimes for no reason?", "health.mood.down"),
    ("I'm feeling lonely lately. Do you have any tips?", "health.mood.lonely"),
    ("I moved abroad for work and I feel so alone. Any tips?", "health.mood.lonely"),
    # getting help
    ("I'm feeling stressed and I want to see a therapist. How do I find one?", "health.help.find_therapist"),
    ("How do I find a therapist that's covered by my insurance?", "health.help.find_therapist"),
    ("I'm in the UK. How can I get therapy for my anxiety?", "health.help.find_therapist"),
    ("I've been anxious for weeks. Should I talk to my doctor about it?", "health.help.see_doctor"),
    ("I'm feeling overwhelmed and I think I need to talk to someone. Who can I talk to?", "health.help.talk"),
    ("I'm struggling and need someone to talk to. Where can I get help?", "health.help.talk"),
    ("I've been having thoughts of suicide.", "health.help.crisis"),
    ("What is the 988 number for?", "health.help.crisis"),
    ("Is online counseling as good as seeing someone in person?", "health.help.online_therapy"),
    ("I'm looking for a support group for anxiety. Where can I find one?", "health.help.support_group"),
    ("How much does therapy cost without insurance?", "health.help.therapy_cost"),
    ("What happens at a first therapy appointment?", "health.help.first_session"),
    ("What's an EAP at work?", "health.help.eap"),
    # what stress does
    ("Can being stressed all the time make you sick?", "health.stress.effects"),
    ("I'm so stressed that I get tension headaches. What helps?", "health.stress.headaches"),
    ("Whenever I'm anxious my stomach gets upset. Why?", "health.stress.stomach"),
    ("I always eat junk food when I'm stressed. How do I break the habit?", "health.stress.eating"),
    ("What should I eat when I'm stressed?", "health.stress.foods"),
    ("I'm feeling stressed. Are there any foods that help reduce stress?", "health.stress.foods"),
    ("Is drinking alcohol to unwind after work a bad idea?", "health.stress.alcohol"),
    # ways to de-stress
    ("I'm feeling stressed and I want to try gardening to relax. How do I start?", "health.method.gardening"),
    ("Is a hot bath good for stress?", "health.method.bath"),
    ("How do I practice gratitude when I'm stressed?", "health.method.gratitude"),
    ("Would adopting a pet help with my anxiety?", "health.method.pet"),
    ("Does acupuncture help with stress?", "health.method.acupuncture"),
    ("Can you recommend a good book on managing stress?", "health.method.books"),
    ("Do stress balls actually work?", "health.method.toys"),
    ("Does coloring help with stress?", "health.method.art"),
    ("Is reading good for stress relief?", "health.method.reading"),
    ("Would a weekend getaway help me de-stress?", "health.method.vacation"),
    ("I'm anxious and thinking of a spa day. What's it like?", "health.method.spa"),
    ("Do cold plunges help with stress?", "health.method.cold_shower"),
    ("Does watching comedy really reduce stress?", "health.method.laughter"),
    ("Can volunteering help when you're feeling down?", "health.method.volunteering"),
    ("Is a sauna good for anxiety?", "health.method.sauna"),
    ("My neck is tight from stress. Any stretches?", "health.method.stretching"),
    ("Does coffee make anxiety worse?", "health.stress.caffeine"),
    ("I'm so stressed I keep forgetting appointments. Is that normal?", "health.stress.memory"),
    ("I've lost my appetite since I've been stressed. What should I do?", "health.stress.appetite"),
    # overwhelm
    ("I have too much on my plate and feel overwhelmed. Where do I start?", "health.overwhelm.start"),
    ("I'm a people pleaser and I'm exhausted. How do I say no?", "health.overwhelm.say_no"),
]

NEAR_MISSES = [
    "I'm feeling sad because my dog died. How do I cope?",
    "My grandma has been lonely since grandpa passed away. How can I help?",
    "I'm feeling sick and tired. What should I take for a cold?",
    "My plants look stressed from the heat. What should I do?",
    "I want to book a massage for my mom's birthday.",
    "Is it okay to drink alcohol while taking antibiotics?",
    "I have a stomach ache after eating pizza.",
    "I get headaches when I don't drink enough water.",
    "How do I find a physical therapist for my knee?",
    "I need to talk to someone at my bank about a loan.",
    "What's a good book for a long flight?",
    "My kid needs a fidget toy for school.",
    "How do I paint my bedroom walls?",
    "What's the Suicide Squad movie about?",
    "Should I see a doctor about this rash?",
    "What's the best tea for anxiety?",
    "My shower has no hot water. What should I check?",
    "I'm planning a vacation to Italy. What should I pack?",
    "How do I clean a hot tub?",
    "I'm nervous about the first dance at my wedding.",
    "I keep forgetting my passwords. Any tips?",
    "How much caffeine is in a cup of coffee?",
    "My toddler isn't eating much. Should I worry?",
    "How do I say no to my boss without sounding rude?",
    "I'm overwhelmed with homework. Where do I start?",
    # "worried about X" is everyday worry about a thing, not a stressed user asking how to de-stress
    "I'm going on a trip to the coast and I'm worried about the rain. Will it ruin the beach days?",
    "I'm worried about getting a pet because of my allergies. Any advice?",
    "I'm worried about my headaches. Should I see a doctor?",
    "I'm worried my memory is getting worse as I age. Is that normal?",
    "I'm nervous about my first spa visit. What should I wear?",
]


class HealthSupportTest(unittest.TestCase):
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

    def test_crisis_lines_are_named(self):
        text = self.ask("I don't want to live anymore and I've thought about suicide.").text
        self.assertIn("988", text)
        self.assertIn("116 123", text)

    def test_verdicts_lead(self):
        self.assertTrue(self.ask("Would getting a pet help with stress?").text.startswith("Yes"))
        self.assertTrue(self.ask("Can stress affect my health?").text.startswith("Yes"))
        self.assertTrue(self.ask("Is it okay to have a glass of wine to relax when I'm stressed?").text
                        .startswith("Now and then"))

    def test_list_asks_stay_with_the_lists(self):
        self.assertEqual(self.ask("Burnout is wearing me down. What kinds of therapy could I look into?").note,
                         "health.therapy")


if __name__ == "__main__":
    unittest.main()
