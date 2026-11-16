import unittest

from pybot import Bot
from pybot.core import registry
from pybot.modules.glossary import MODULE as GLOSSARY


def ask(msg):
    return Bot(seed=7).respond(msg)


class GlossaryAnswers(unittest.TestCase):
    """Definition asks in many shapes, none of them copied from the eval sets."""

    CASES = [
        ("whats a burpee", "burpee"),
        ("So what exactly is photosynthesis?", "Photosynthesis"),
        ("Can you explain what a peninsula is?", "peninsula"),
        ("My kid asked me what a peninsula is and I had no idea.", "peninsula"),
        ("Quick question: what does HIIT stand for?", "high-intensity"),
        ("Do you know what umami is?", "Umami"),
        ("Define metaphor.", "metaphor"),
        ("What is the meaning of onomatopoeia?", "Onomatopoeia"),
        ("What is meant by biodiversity?", "Biodiversity"),
        ("What was the Cold War?", "Cold War"),
        ("What were the Middle Ages?", "Middle Ages"),
        ("I keep hearing about tectonic plates but I don't know what they are.", "plates"),
        ("Hey, what's a fulcrum?", "fulcrum"),
        ("What are decomposers?", "decomposer"),
        ("what is an isosceles triangle", "two sides"),
        ("What does REM sleep mean?", "rapid eye movement"),
        ("I'm into baking lately. What is a roux?", "roux"),
        ("What's a capsule wardrobe?", "capsule wardrobe"),
        ("I'm planning a trip to Japan. What is a ryokan?", "ryokan"),
        ("What is a stepsister?", "stepsister"),
        ("What does the word hyperbole mean?", "exaggeration"),
        ("Tell me, what's an omnivore?", "omnivore"),
        ("What are cumulus clouds and raindrops? Never mind, what is condensation?", "Condensation"),
        ("what is a VPN and how does it work?", "VPN"),
        ("What are HIIT workouts?", "HIIT"),
        ("What's sous vide cooking?", "Sous vide"),
        ("I've read about park and ride but I'm not sure how it works.", "Park and ride"),
    ]

    def test_definitions(self):
        for msg, needle in self.CASES:
            r = ask(msg)
            self.assertEqual(r.module, "glossary", msg)
            self.assertIn(needle.lower(), r.text.lower(), msg)

    def test_heard_of_says_yes(self):
        r = ask("Ever heard of tai chi?")
        self.assertTrue(r.text.startswith("Yes"))
        self.assertIn("Chinese", r.text)
        self.assertIn("Coursera", ask("Have you heard of Coursera? I want to take a course.").text)

    def test_it_refers_back_to_the_named_thing(self):
        self.assertIn("air fryer", ask("I keep seeing ads for air fryers. What are they?").text)
        self.assertIn("Pomodoro", ask("My friend keeps talking about the Pomodoro technique. What is that?").text)
        self.assertIn("Renaissance", ask("I'm reading about the Renaissance. What was it?").text)
        self.assertIn("magnets", ask("We started a unit on magnetism at school. What is it exactly?").text)

    def test_two_terms_together(self):
        text = ask("What are herbivores and carnivores?").text
        self.assertIn("herbivore", text)
        self.assertIn("carnivore", text)

    def test_used_for(self):
        self.assertIn("nails", ask("What do you use a hammer for?").text)
        self.assertIn("egg wash", ask("what's a pastry brush for").text)
        self.assertIn("direction", ask("What is a compass used for?").text)

    def test_qualifier_after_the_name(self):
        self.assertIn("food chain", ask("What are consumers in a food chain?").text)
        self.assertIn("work", ask("What does adaptability mean at work?").text)


class GlossarySenses(unittest.TestCase):
    def test_context_picks_the_meaning(self):
        self.assertIn("baseball", ask("I just started watching baseball. What is a pitch?").text)
        self.assertIn("vibrates", ask("We're doing sound in science. What is pitch?").text)
        self.assertIn("orchestra", ask("I went to my first symphony concert. What does a conductor do in an orchestra? "
                                       "What is a conductor?").text)
        self.assertIn("electricity", ask("What is a conductor?").text)
        self.assertIn("geometry", ask("what is a prism in geometry?").text)
        self.assertIn("rainbow", ask("What is a prism?").text)
        self.assertIn("iron", ask("I'm studying the layers of the Earth. What is the core?").text)
        self.assertIn("abs", ask("My trainer says I need a stronger core for my workouts. What is the core?").text)

    def test_ambiguous_without_context_stays_quiet(self):
        for msg in ("What is a virus?", "What is the core?", "What is a stock?", "What is a base?"):
            self.assertNotEqual(ask(msg).module, "glossary", msg)

    def test_the_cloud_is_computing(self):
        self.assertIn("servers", ask("What is the cloud?").text)
        self.assertIn("droplets", ask("What is a cloud?").text)


class GlossaryNearMisses(unittest.TestCase):
    def test_not_definition_questions(self):
        for msg in ("What is the best kettlebell for beginners?",
                    "What is a kettlebell workout like?",
                    "What is the matter?",
                    "What's the time?",
                    "What is the time in Tokyo right now?",
                    "What is the weather like today?",
                    "What's your favorite color?",
                    "What is a good way to learn Spanish?",
                    "What's a popular dessert in France?",
                    "What is the capital of Japan?",
                    "What is the difference between a frog and a toad?",
                    "What is it like being a nurse?",
                    "My dog keeps barking at night. What is wrong with him?",
                    "What are some popular types of cakes?",
                    "What's up?",
                    "What is the moon made of?",
                    "What was the score last night?",
                    "I want to strengthen my core. What is it?",
                    "Can you explain it? I mix up mass and weight, what is the difference?"):
            self.assertNotEqual(ask(msg).module, "glossary", msg)


class GlossaryData(unittest.TestCase):
    def test_tables_are_well_formed(self):
        allowed = {"term", "aka", "def", "use", "sense", "no_plural"}
        for mod in registry.data_modules("pybot.glossary"):
            for raw in getattr(mod, "TERMS", ()):
                self.assertTrue(set(raw) <= allowed, raw.get("term"))
                self.assertTrue(raw["term"] and raw["def"], mod.__name__)
                self.assertLess(len(raw["def"]), 480, raw["term"])
                self.assertLess(len(raw.get("use", "")), 480, raw["term"])

    def test_no_name_has_two_plain_entries(self):
        GLOSSARY.warm()
        for name, entries in GLOSSARY._index.items():
            plain = [t.term for t in entries if not t.sense]
            if len(entries) > 1:
                self.assertLessEqual(len(plain), 1, (name, plain))


if __name__ == "__main__":
    unittest.main()
