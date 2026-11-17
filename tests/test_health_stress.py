"""Health: anxiety, breathing, meditation, relaxation methods and journaling (pybot/knowledge/health/).

Every message is invented, in the shapes people use ("I'm feeling X. <ask>?", "How do I...",
"Does X really help?"). ROUTES must reach the named entry; NEAR_MISSES use the same words in
another sense or about a pet, a child, a sport or an exam, and must stay out of these entries.
"""

import unittest

from pybot import Bot

OURS = ("health.anxiety.", "health.breathing.", "health.meditation.", "health.mindfulness.", "health.relax.",
        "health.journaling")

ROUTES = [
    # anxiety and worry
    ("My brain won't stop overthinking every little thing. Help?", "health.anxiety.overthinking"),
    ("How do I quit ruminating over past mistakes?", "health.anxiety.overthinking"),
    ("I can't stop worrying about the future. Any advice?", "health.anxiety.overthinking"),
    ("I worry constantly about my health. How can I stop?", "health.anxiety.overthinking"),
    ("What should I do if I have a panic attack in public?", "health.anxiety.panic_attack"),
    ("I started panicking on the train yesterday. How do I handle it next time?", "health.anxiety.panic_attack"),
    ("Can you teach me a grounding exercise for when I feel anxious?", "health.anxiety.grounding"),
    ("What's the fastest way to calm down when I'm anxious?", "health.anxiety.calm_down"),
    ("I'm so stressed I can't think straight. How do I calm down?", "health.anxiety.calm_down"),
    ("I've been anxious a lot lately. How do I manage it?", "health.anxiety.manage"),
    ("I'm feeling anxious all the time. What can I do to calm down?", "health.anxiety.manage"),
    ("Are there natural ways to reduce anxiety?", "health.anxiety.manage"),
    ("I get really nervous at parties. How can I feel more comfortable?", "health.anxiety.social"),
    ("I get anxious before big events. Is that normal?", "health.anxiety.normal"),
    ("My heart pounds when I'm stressed. Is that dangerous?", "health.anxiety.heart_racing"),
    # breathing
    ("Could you walk me through a simple breathing exercise?", "health.breathing.exercise"),
    ("I'm feeling anxious and want to try breathing exercises. Can you guide me through one?",
     "health.breathing.exercise"),
    ("Can breathing exercises help with stress?", "health.breathing.exercise"),
    ("How do you do the 4-7-8 breath?", "health.breathing.478"),
    ("How do I do box breathing properly?", "health.breathing.box"),
    ("How do I practice belly breathing?", "health.breathing.belly"),
    # meditation and mindfulness
    ("How many minutes a day should a beginner meditate?", "health.meditation.how_long"),
    ("When's the best time to meditate, morning or night?", "health.meditation.best_time"),
    ("I keep getting distracted when I try to meditate. What am I doing wrong?", "health.meditation.wandering"),
    ("I always doze off when I meditate. Is that bad?", "health.meditation.sleepy"),
    ("I'm trying to meditate but I can't sit still. Any tips?", "health.meditation.sit_still"),
    ("Is it okay to meditate lying down?", "health.meditation.posture"),
    ("Does mindfulness actually help with anxiety?", "health.meditation.works"),
    ("How long before I notice results from meditating?", "health.meditation.results"),
    ("How long does it take for meditation to work?", "health.meditation.results"),
    ("I'm curious about mindfulness. What are its benefits?", "health.meditation.benefits"),
    ("Where can I find good guided meditations?", "health.meditation.guided"),
    ("How do I do a body scan?", "health.meditation.body_scan"),
    ("Can you explain loving-kindness meditation?", "health.meditation.loving_kindness"),
    ("How do I practice walking meditation?", "health.meditation.walking"),
    ("What are some simple ways to be more mindful every day?", "health.mindfulness.practice"),
    # relaxation methods
    ("How do you do progressive muscle relaxation?", "health.relax.pmr"),
    ("What's a quick relaxation technique I can do anywhere?", "health.relax.one_technique"),
    ("Which essential oils help with anxiety?", "health.relax.aromatherapy"),
    ("What kind of massage is best for relaxation?", "health.relax.massage"),
    ("Do weighted blankets really help with anxiety?", "health.relax.weighted_blanket"),
    ("Does spending time in nature reduce stress?", "health.relax.nature"),
    # journaling
    ("How do I start a journal to help with my anxiety?", "health.journaling"),
    ("I'm feeling stressed and I want to try journaling. What should I write about?", "health.journaling"),
]

NEAR_MISSES = [
    "Which syllable is stressed in the word banana?",
    "What causes a stress fracture in runners?",
    "What's the stress on a steel beam in a bridge?",
    "My dog gets anxious during thunderstorms. What can I do?",
    "How do I calm down my crying baby?",
    "My son is anxious about starting school. How can I help?",
    "My daughter worries too much. How can I help her?",
    "How do I ground an electrical outlet?",
    "What's the best breathing technique for swimming freestyle?",
    "How should I breathe when running?",
    "I'm short of breath when I climb stairs. Should I worry?",
    "I need a journal article on climate change for school.",
    "How do I start a bullet journal for planning?",
    "I keep a food diary. Does it help with weight loss?",
    "What is the nature of light?",
    "What's the best essential oil for cleaning?",
    "I'm looking for a massage chair. Any recommendations?",
    "Is it normal for my cat to be nervous around strangers?",
    "I have test anxiety. How can I calm down before exams?",
    "How can I calm down an angry customer?",
    "What's the best time to go to the gym?",
    "What is guided reading in school?",
    "What's a good posture for working at a desk?",
    "How long should I rest between sets?",
]


class HealthStressTest(unittest.TestCase):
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

    def test_verdict_asks_open_with_the_verdict(self):
        self.assertTrue(self.ask("Can breathing exercises help with stress?").text.startswith("Yes"))
        self.assertTrue(self.ask("Does meditation really reduce stress?").text.startswith("Yes"))
        self.assertTrue(self.ask("Is it normal to feel nervous before a big day?").text.startswith("Yes"))

    def test_answers_name_the_technique(self):
        self.assertIn("hold your breath for 7", self.ask("How does the 4-7-8 breathing technique work?").text)
        self.assertIn("5 things you can see", self.ask("What's a grounding technique for anxiety?").text)
        self.assertIn("Swedish", self.ask("I'm feeling stressed. Would a massage help?").text)
        self.assertIn("10% of your body weight", self.ask("How heavy should a weighted blanket be?").text)

    def test_list_asks_stay_with_the_lists(self):
        self.assertEqual(self.ask("What are some good breathing exercises?").note, "health.breathing")
        self.assertEqual(self.ask("What are the benefits of meditation?").note, "health.benefits_meditation")
        self.assertEqual(self.ask("What types of meditation are there?").note, "health.meditation_types")


if __name__ == "__main__":
    unittest.main()
