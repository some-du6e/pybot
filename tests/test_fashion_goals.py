"""How the user wants to look: "I'm going to X and I want to look Y" gets the outfit for X, and
"I want to dress better" with a constraint gets the answer for that constraint. Every message
here is invented for the test."""

import unittest

from pybot import Bot

# An occasion plus a goal for how to look, with no clothes word: the occasion's outfit answer.
OCCASIONS = [
    ("I have a funeral on Friday and I want to look respectful.", "fashion.occasion.funeral"),
    ("I'm meeting a client next week and want to look polished. Any tips?", "fashion.occasion.networking"),
    ("Going to my friend's birthday party and I want to look stylish. Ideas?", "fashion.occasion.party"),
    ("My cousin's wedding is next month and I want to look classy. Any tips?", "fashion.occasion.wedding_guest"),
]
# Goals about things, not the person, stay out of the outfit answers.
DECOR = [
    "I'm planning my wedding and I want the tables to look elegant.",
    "I'm throwing a party and I want the living room to look classy.",
]
# (message, a phrase the dress-better reply must contain)
DRESS_BETTER = [
    ("I want to look more stylish, but money is tight right now.", "Fit matters more than price"),
    ("I'd like to look more put together at the office. Any tips?", "at work"),
    ("I want to dress better. Which colors should I stick to?", "Neutrals look the most polished"),
    ("How can I look classy without designer clothes?", "tight palette of neutrals"),
    ("I want to dress better but I hate being uncomfortable.", "give up comfort"),
    ("I'm trying to dress better, but I'm not sure where to start.", "Start with fit"),
]

# Finding your own style gets the personal-style tip, not the dress-better basics.
OWN_STYLE = [
    "I want to look more stylish, but I have no idea what my style is.",
    "I'm trying to develop my own style and look more put together. Any tips?",
    "I want to elevate my look, but I honestly don't know what my style is.",
]


class FashionGoalsTest(unittest.TestCase):

    def test_own_style_gets_the_personal_style_tip(self):
        for msg in OWN_STYLE:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertNotEqual(c.note, "fashion.style.dress_better")
                self.assertIn("three words for your style", c.text)

    def test_occasion_with_a_look_goal(self):
        for msg, entry in OCCASIONS:
            with self.subTest(msg=msg):
                self.assertEqual(Bot(seed=1).respond(msg).note, entry)

    def test_decor_goals_stay_out(self):
        for msg in DECOR:
            with self.subTest(msg=msg):
                note = Bot(seed=1).respond(msg).note or ""
                self.assertFalse(note.startswith("fashion."), note)

    def test_dress_better_answers_the_constraint(self):
        for msg, phrase in DRESS_BETTER:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertEqual(c.note, "fashion.style.dress_better")
                self.assertIn(phrase, c.text)


if __name__ == "__main__":
    unittest.main()


class ComfortSettingTest(unittest.TestCase):
    """Comfortable clothes for a setting other entries don't cover (fashion/comfort.py)."""

    HITS = [
        ("What are comfortable clothes for a heatwave?", "linen"),
        ("I want comfortable clothes for a weekend of camping. What should I pack to wear?", "moisture-wicking"),
        ("Any comfortable outfit ideas for a long bus ride?", "stretchy layers"),
    ]
    # Settings that belong to other entries keep them.
    OTHERS = [
        "I'm looking for comfortable clothes to wear at home. What are some popular options?",
        "What are some comfortable clothes for working out at the gym?",
        "I need comfortable clothes for my flight to Tokyo. Any tips?",
    ]

    def test_settings(self):
        for msg, word in self.HITS:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertEqual(c.note, "fashion.comfort.setting")
                self.assertIn(word, c.text)

    def test_other_settings_keep_their_entries(self):
        for msg in self.OTHERS:
            with self.subTest(msg=msg):
                self.assertNotEqual(Bot(seed=1).respond(msg).note, "fashion.comfort.setting")


class InterviewDressCodeTest(unittest.TestCase):
    """A dress-code definition asked before an interview says whether it suits one."""

    def test_interview_tie_in(self):
        c = Bot(seed=1).respond("I have a job interview on Monday. What is business attire for women?")
        self.assertEqual(c.note, "fashion.occasion.business_gendered")
        self.assertIn("For an interview", c.text)
        c = Bot(seed=1).respond("What does business attire mean for men?")
        self.assertNotIn("interview", c.text)
