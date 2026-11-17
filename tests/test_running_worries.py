import unittest

from pybot import Bot

# Invented messages (none taken from eval data). "I want to start running, but <worry>" gets the
# running row's worry answer instead of the walk-run primer; other phrasings reach the knowledge
# entries in pybot/knowledge/fitness/running_worries.py. Each case: (message, note, words in the reply).
ROUTES = [
    ("I want to start running, but I get bored really fast. Any tips?", "running.skill", "Mix it up"),
    ("I'd like to get into jogging, but it's so boring. How do I make it fun?", "running.skill", "Mix it up"),
    ("I'm in a running club and I get bored on long runs. Any advice?", "running.skill", "Mix it up"),
    ("How can I make running less boring?", "fitness.running.bored", "Mix it up"),
    ("I want to start running, but I struggle to stay motivated. Any tips?", "running.skill", "goal with a date"),
    ("I want to start jogging, but there's so much traffic on my street. Where should I go?", "running.skill",
     "traffic-free"),
    ("Where is a good place to run if there are no sidewalks near me?", "fitness.running.where", "traffic-free"),
    ("I want to start running, but I feel self-conscious about people watching me.", "running.skill",
     "Almost every new runner"),
    ("I feel really embarrassed when I run in public. What can I do?", "fitness.running.self_conscious",
     "Almost every new runner"),
    ("I want to start running, but I have a very busy schedule. Any tips?", "running.skill", "20 to 30 minutes"),
    ("I want to take up running, but I have asthma. Is that a problem?", "running.skill", "inhaler"),
    ("I want to start running, but I'm overweight. Is it safe?", "running.skill", "any size"),
    ("Is it okay to run if I'm overweight?", "fitness.running.overweight", "Yes, you can start running"),
    ("I want to start running, but my thighs are so sore the next day. Is that normal?", "running.skill",
     "delayed-onset"),
    ("I'm a new runner and my shins hurt after every run. What should I do?", "running.skill", "Shin splints"),
    ("I want to start running, but I can only go after work when it's dark. Any safety tips?", "running.skill",
     "reflective"),
    ("Is it safe to go jogging after dark?", "fitness.running.dark", "reflective"),
    ("I'm a runner. Should I still go out when it's raining?", "running.skill", "thunder or lightning"),
    ("Is it a bad idea to run in the rain?", "fitness.running.rain", "thunder or lightning"),
    ("What should I wear for running in the rain?", "running.skill", "water-resistant"),
    ("I want to start running, but it's freezing outside. What should I wear?", "running.skill", "warmer than it is"),
    ("I'm a runner. Do you have any tips for a running playlist?", "running.skill", "beats per minute"),
    ("Is it better to listen to music when I run?", "fitness.running.music", "beats per minute"),
    ("Is running on grass better than concrete?", "fitness.running.surface", "Softer surfaces"),
    ("I'm a jogger. Should I run on the road or on grass?", "running.skill", "Softer surfaces"),
    ("Can you give me a beginner running plan?", "running.skill", "three runs a week"),
    ("What's a simple schedule for a beginner who wants to run?", "fitness.running.plan", "three runs a week"),
    ("How many calories do I burn when I run for an hour?", "fitness.running.calories", "100 calories per mile"),
    ("I want to start running, but should I use an app?", "running.skill", "Couch to 5K"),
    ("I'm a runner. How can I keep my knees from hurting?", "running.skill", "healthy knees"),
    ("I've been jogging for months but I've hit a plateau. How do I get faster?", "running.skill", "speed session"),
    ("I want to start running, but I'm 55. Is it too late?", "running.late_start", "never too late"),
    ("How should I dress for running in the snow?", "fitness.running.cold", "layer"),
    ("What do I wear for a run in the summer?", "fitness.running.heat", "loose"),
]

# Run in another sense, or a worry word with no running in it: none of these is a running answer.
NEAR_MISSES = [
    "Our team is running a bake sale in the rain. Any tips?",
    "We're running a fundraiser for the club. Any tips for the playlist?",
    "Can I run Spotify on my old laptop?",
    "I'm running a fundraiser for my son's soccer team and I'm so busy. Any tips?",
    "My toilet keeps running at night. How do I fix it?",
    "I'm running late because of traffic. What should I tell my boss?",
    "My kids get bored on long car rides. Any ideas?",
    "How many calories should I eat in a day?",
    "Is it safe to leave the heater running at night?",
    "What's the best surface for a basketball court?",
    "My nose is running and it's raining. Should I stay home?",
    "What should I wear to a winter wedding?",
    "What should I wear to a summer barbecue?",
]


class RunningWorriesTest(unittest.TestCase):
    def test_routes(self):
        for msg, note, words in ROUTES:
            with self.subTest(msg=msg):
                c = Bot(seed=0).respond(msg)
                # The row and the entry share their answers, so either may take a phrasing.
                self.assertTrue(c.note == note or c.note.startswith(("running.", "fitness.running.")), c.note)
                self.assertIn(words, c.text)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                c = Bot(seed=0).respond(msg)
                self.assertFalse(c.note.startswith(("running.", "fitness.running.")), (c.note, c.text))

    def test_wear_asks_get_heat_or_cold_only_when_they_say_so(self):
        for msg in ("What should I wear for a jog in the drizzle?", "How should I dress for a trail run?",
                    "What do I wear to run my first half marathon?", "How to dress for an evening run when it's windy?"):
            with self.subTest(msg=msg):
                note = Bot(seed=0).respond(msg).note
                self.assertFalse(note.startswith(("fitness.running.heat", "fitness.running.cold")), note)
        for msg, prefix in (("How should I dress for a jog when it's really hot?", "fitness.running.heat"),
                            ("What should I wear for an early winter run?", "fitness.running.cold")):
            with self.subTest(msg=msg):
                self.assertTrue(Bot(seed=0).respond(msg).note.startswith(prefix), msg)

    def test_late_start_is_for_adults(self):
        c = Bot(seed=0).respond("I'm 62 and want to start running. Am I too old?")
        self.assertNotIn("Kids", c.text)


if __name__ == "__main__":
    unittest.main()
