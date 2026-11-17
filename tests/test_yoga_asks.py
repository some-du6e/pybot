import unittest

from pybot import Bot

# Invented messages (none taken from eval data): the yoga entry each should reach and a phrase its
# reply should contain, for goal-specific poses and the practical asks (how often, what you need,
# apps, hot yoga, weight loss, kids, seniors, flexibility, food, mornings, class or home, runners).
ROUTES = [
    ("Which yoga pose helps with balance?", "fitness.yoga.poses", "Tree Pose"),
    ("My hip flexors are tight from cycling. Any yoga poses for that?", "fitness.yoga.poses", "Pigeon Pose"),
    ("What yoga poses would strengthen my core?", "fitness.yoga.poses", "Boat Pose"),
    ("I slouch at my desk. Which yoga poses fix posture?", "fitness.yoga.poses", "Mountain Pose"),
    ("Is there a yoga pose that eases bloating?", "fitness.yoga.poses", "twists"),
    ("I'm stressed out and want to start yoga. Which pose should I begin with?", "fitness.yoga.poses",
     "Child's Pose"),
    ("Work has me tense and tired. Which yoga pose helps me unwind?", "fitness.yoga.poses", "Child's Pose"),
    ("Is it okay to practice yoga daily?", "fitness.yoga.how_often", "daily yoga"),
    ("How many times a week should a beginner do yoga?", "fitness.yoga.how_often", "Two or three times"),
    ("How long does it take to notice a difference from yoga?", "fitness.yoga.how_often", "4 to 8 weeks"),
    ("I'm taking up yoga. Do I need any equipment?", "fitness.yoga.need", "mat"),
    ("Which app is best for learning yoga at home?", "fitness.yoga.apps", "Down Dog"),
    ("What should I know about Bikram yoga?", "fitness.yoga.hot", "heated"),
    ("Will doing yoga help me burn calories?", "fitness.yoga.weight_loss", "calories an hour"),
    ("How can I make yoga fun for my children?", "fitness.yoga.kids", "Cosmic Kids"),
    ("My dad is retired. What kind of yoga suits seniors?", "fitness.yoga.seniors", "Chair yoga"),
    ("I can't touch my toes. Is yoga for me?", "fitness.yoga.not_flexible", "how you get flexible"),
    ("Should I avoid eating before a yoga class?", "fitness.yoga.eat", "empty stomach"),
    ("Can you suggest a quick yoga flow to start my day?", "fitness.yoga.morning", "Sun Salutations"),
    ("Is it better to learn yoga in a studio or at home?", "fitness.yoga.class_or_home", "classes"),
    ("Does yoga help runners recover?", "fitness.yoga.runners", "runners"),
    # Asks the older entries keep.
    ("What should I wear to yoga?", "fitness.yoga.wear", "stretchy"),
    ("How thick should a yoga mat be?", "fitness.yoga.mat", "mm"),
    ("Which yoga style is best for a total beginner?", "fitness.yoga.beginner", "Hatha"),
]


class YogaAsksTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=1).respond(msg)

    def test_routes(self):
        for msg, entry, phrase in ROUTES:
            with self.subTest(msg=msg):
                reply = self.ask(msg)
                self.assertEqual(reply.note, entry)
                self.assertIn(phrase, reply.text)

    def test_posture_as_a_pose_is_not_a_posture_goal(self):
        # "posture" alone means a yoga pose here, so the flexibility goal answers.
        self.assertIn("Downward-Facing Dog", self.ask("What's a good yoga posture for flexibility?").text)

    def test_yes_no_asks_open_with_yes(self):
        self.assertTrue(self.ask("Is chair yoga good for older people?").text.startswith("Yes"))
        self.assertFalse(self.ask("Which yoga is good for older people?").text.startswith("Yes"))


if __name__ == "__main__":
    unittest.main()
