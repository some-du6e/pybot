"""Glossary cause asks: "what causes X", "why do we get X", "how do X form", "how is X made" are
answered from an entry's `cause` text, and only when the name matches exactly."""

import unittest

from pybot import Bot
from pybot.core import registry
from pybot.core.types import Context
from pybot.modules.glossary import MODULE as GLOSSARY
from pybot.understanding.normalize import make_turn


def note(msg):
    """The glossary's own answer, as "glossary:<note>", or "" when it stays quiet."""
    found = GLOSSARY.propose(make_turn(msg), Context(1, {}, []))
    return "glossary:" + found[0].note if found else ""


class GlossaryCauses(unittest.TestCase):
    def test_direct_cause_asks(self):
        for msg, term in [
            ("what causes a sinkhole to form", "sinkhole"),
            ("So what exactly causes earthquakes?", "earthquake"),
            ("What's the main cause of deforestation in the Amazon?", "deforestation"),
            ("what are the causes of a recession", "recession"),
            ("What is acne caused by?", "acne"),
            ("What triggers asthma?", "asthma"),
            ("why do avalanches happen", "avalanche"),
            ("Why do we get brain freeze when we eat ice cream?", "brain freeze"),
            ("why do kids catch so many colds", "common cold"),
            ("Why do people get dandruff?", "dandruff"),
            ("What makes us blush?", "blushing"),
            ("why do humans have eyebrows", "eyebrows"),
            ("Why do we yawn when we are tired?", "yawning"),
            ("I've always wondered why we get goose bumps.", "goosebumps"),
            ("can you explain how hail forms", "hail"),
            ("I want to know why landslides happen.", "landslide"),
            ("How do sand dunes form in the desert?", "sand dune"),
            ("How are stalagmites formed?", "stalagmite"),
            ("how was the solar system formed", "solar system"),
            ("How do black holes come about?", "black hole"),
            ("How is glass made from sand?", "glass"),
            ("How do they make paper?", "paper"),
            ("How do bees make honey?", "honey"),
            ("how is crude oil formed", "crude oil"),
            ("What caused the bubonic plague?", "black death"),
            ("What were the main causes of the Dust Bowl?", "dust bowl"),
            ("What causes riptides at the beach?", "rip current"),
            ("What leads to inflation?", "inflation"),
            ("What causes mould in a bathroom?", "mold"),
            ("Why does a sonic boom happen?", "sonic boom"),
        ]:
            with self.subTest(msg=msg):
                self.assertIn(note(msg), ("glossary:glossary.cause:" + term,))

    def test_it_after_a_sentence_naming_the_thing(self):
        for msg, term in [
            ("My nephew gets hiccups all the time. What causes them?", "hiccups"),
            ("We're studying the Black Death in history class. What caused it?", "black death"),
            ("I keep seeing a mirage on hot roads. Why does that happen?", "mirage"),
            ("There was a big avalanche on the news. How does it happen?", "avalanche"),
            ("My grandpa makes maple syrup every spring. How is it made?", "maple syrup"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "glossary:glossary.cause_it:" + term)

    def test_whole_why_phrases(self):
        for msg, term in [
            ("why does a zebra have stripes", "zebra stripes"),
            ("How come giraffes have such long necks? Why do giraffes have long necks?", "giraffe necks"),
            ("Why don't penguins fly?", "penguins fly"),
            ("why do trees lose their leaves", "falling leaves"),
            ("What makes popcorn pop?", "popcorn popping"),
            ("Why do kittens purr when you pet them?", "purring"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "glossary:glossary.cause:" + term)

    def test_near_misses_stay_quiet(self):
        for msg in [
            "What causes my dog to bark at night?",
            "Why do you think so?",
            "Why is it so expensive?",
            "Why do I always feel cold?",
            "Why do we get cold at night?",
            "How do you make pancakes?",
            "How do I get rid of acne?",
            "What caused the delay?",
            "What makes a good leader?",
            "How did the Cold War end?",
            "How do they make the holes in cheese?",
            "The weather has been weird lately. What causes it?",
            "I like glaciers and geysers. How do they form?",
            "Why is my cat so lazy?",
            "What makes you happy?",
            "Why do people celebrate Halloween?",
            "What causes glass to break?",
            "What causes salt to melt ice?",
        ]:
            with self.subTest(msg=msg):
                self.assertNotIn("glossary.cause", note(msg))

    def test_cause_only_names_give_no_definition(self):
        for msg in ["What are goosebumps?", "Have you heard of brain freeze?", "What is glass?"]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "")

    def test_the_cause_answer_wins(self):
        c = Bot(seed=3).respond("What could cause a sinkhole?")
        self.assertEqual((c.module, c.note), ("glossary", "glossary.cause:sinkhole"))

    def test_definitions_are_unchanged(self):
        self.assertEqual(note("What was the Cold War?"), "glossary:glossary.def:cold war")
        self.assertEqual(note("What is a glacier?"), "glossary:glossary.def:glacier")


class GlossaryCauseData(unittest.TestCase):
    def test_cause_tables_are_well_formed(self):
        allowed = {"term", "aka", "cause", "sense", "no_plural"}
        seen = set()
        for mod in registry.data_modules("pybot.glossary"):
            for raw in getattr(mod, "CAUSES", ()):
                self.assertTrue(set(raw) <= allowed, raw.get("term"))
                self.assertTrue(raw["term"] and raw["cause"], mod.__name__)
                self.assertLess(len(raw["cause"]), 480, raw["term"])
                self.assertNotIn(raw["term"], seen, "two cause rows for one term")
                seen.add(raw["term"])

    def test_every_cause_row_is_reachable(self):
        GLOSSARY.warm()
        for mod in registry.data_modules("pybot.glossary"):
            for raw in getattr(mod, "CAUSES", ()):
                t = GLOSSARY._pick(raw["term"], frozenset(), cause=True)
                self.assertIsNotNone(t, raw["term"])
                self.assertEqual(t.cause, raw["cause"], raw["term"])


if __name__ == "__main__":
    unittest.main()
