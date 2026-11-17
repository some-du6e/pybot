"""The trigger indexes in knowledge.py and fallback.py only skip what cannot match: with them,
every message must get exactly what testing every entry and topic would give."""

import unittest

from pybot.core.bot import warm
from pybot.core.types import Context
from pybot.modules import examples, fallback, glossary, knowledge
from pybot.understanding.common_words import COMMON
from pybot.understanding.normalize import make_turn

MESSAGES = [
    "My cat keeps scratching the sofa, what can I do?",
    "my dog's paws smell like corn chips, is that normal?",
    "We just adopted two kittens!",
    "Any tips for driving in the snow?",
    "how do I keep my sourdough starter alive",
    "What's a good stretch for tight hamstrings after running?",
    "Is it ok to wear brown shoes with a navy suit?",
    "why is the sky blue",
    "I can't sleep at night, my mind keeps racing.",
    "Should I take the train or fly from Rome to Milan?",
    "my laptop battery dies so fast lately",
    "What's the difference between baking soda and baking powder?",
    "Can you recommend some podcasts about history?",
    "how many players are on a soccer team?",
    "I start a new job on Monday and I'm nervous",
    "what plants are easy to keep alive indoors?",
    "Is coffee bad for you?",
    "What is the past tense of swim?",
    "I'm interested in learning more about volcanoes.",
    "how do i get my toddler to eat vegetables",
    "What should I pack for a week in Iceland in winter?",
    "our fridge is leaking water on the floor",
    "best way to learn guitar chords as an adult beginner?",
    "Is it going to rain tomorrow?",
    "what are some fun things to do on a rainy day with kids",
    "How do I ask my boss for a raise?",
    "what's the capital of australia",
    "my puppies keep chewing the furniture??",
    "Gardening tips for a small balcony?",
    "how long should i boil an egg",
    "",
    "?",
    "ok",
]


def _built(n=15):
    """About n messages each from knowledge entries and fallback topics spread over the tables,
    made from their own triggers, so the check reaches entries nobody wrote a message for."""
    out = []
    entries = knowledge.MODULE._entries
    for e in entries[::max(1, len(entries) // n)]:
        words = e.any[0].text.split()
        if e.also and e.also[0]:
            words += e.also[0][0].text.split()
        out.append("any tips on " + " ".join(words) + ("ing" if e.any[0].star else "") + "?")
    topics = [t for t in fallback.MODULE._topics if t.needs]
    for t in topics[::max(1, len(topics) // n)]:
        head, forms, star = t.needs[0]
        out.append("how do i deal with the " + " ".join(head + [(star + "s") if star else forms[-1]]))
    return out


class _ScanTopics(fallback.Fallback):
    def _candidates(self, text):
        return range(len(self._topics))


class _ScanEntries(knowledge.Knowledge):
    def _candidates(self, turn, words=None):
        return {i: list(range(len(e.any))) for i, e in enumerate(self._entries)}


class SpeedIndexTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        warm()
        cls.messages = MESSAGES + _built()

    def test_fallback_rank_matches_full_scan(self):
        scan = _ScanTopics()
        scan._topics = fallback.MODULE._topics
        for msg in self.messages:
            turn = make_turn(msg)
            fast = [(k, t.id) for k, t in fallback.MODULE.rank(turn)]
            full = [(k, t.id) for k, t in scan.rank(turn)]
            self.assertEqual(fast, full, msg)

    def test_knowledge_matches_full_scan(self):
        scan = _ScanEntries()
        scan._entries = knowledge.MODULE._entries
        for msg in self.messages:
            turn = make_turn(msg)
            fast = [(c.text, c.score, c.note) for c in knowledge.MODULE.propose(turn, Context(5, {}, []))]
            full = [(c.text, c.score, c.note) for c in scan.propose(turn, Context(5, {}, []))]
            self.assertEqual(fast, full, msg)

    def test_every_phrase_reaches_its_entry(self):
        """Each `any` phrase, said on its own, makes its entry a candidate and gets tested."""
        k = knowledge.MODULE
        for i, e in enumerate(k._entries):
            for pos, p in enumerate(e.any):
                if p.text:
                    words = p.text.split(" ")
                    words[-1] += "ing" if p.star else ""
                    self.assertIn(pos, k._candidates(None, frozenset(words)).get(i, ()), e.id + ": " + p.text)

    def test_every_trigger_reaches_its_topic(self):
        f = fallback.MODULE
        for i, t in enumerate(f._topics):
            for head, forms, star in t.needs:
                for last in ([star + "ing"] if star else forms):
                    self.assertIn(i, f._candidates(" ".join(head + [last])), t.id)

    def test_common_words_are_last_resort_keys(self):
        """A phrase is filed under a COMMON word ("what") only when all its exact words are."""
        k = knowledge.MODULE
        for key, pairs in k._exact.items():
            if key in COMMON:
                for i, pos in pairs:
                    self.assertTrue(set(k._entries[i].any[pos].fixed_words()) <= COMMON, k._entries[i].id)

    def test_index_skips_most_entries(self):
        turn = make_turn("how do i keep my sourdough starter alive")
        self.assertLess(len(knowledge.MODULE._candidates(turn)), len(knowledge.MODULE._entries) // 4)
        self.assertLess(len(fallback.MODULE._candidates(turn.text)), len(fallback.MODULE._topics) // 4)

    def test_glossary_finders_match_search(self):
        """match() on a ".*" pattern finds exactly what search() finds, groups included."""
        sentences = ["i was wondering what is a lever", "what does it mean", "what is it used for",
                     "have you ever heard of a sundial", "so what is the point of a fuse in a plug",
                     "can you tell me what a carburetor is", "how does a dishwasher work", "hello there",
                     "what is what is a kayak", "define photosynthesis", ""]
        for (mode, rx), (_, find) in zip(glossary._ASKS, glossary._FINDERS):
            for s in sentences:
                a, b = rx.search(s), find(s)
                self.assertEqual(a and (a.span(), a.groupdict()), b and (b.span(), b.groupdict()), (rx.pattern, s))

    def test_routing_words_same_as_scan(self):
        class Row(object):
            vocab = frozenset("garden gardens gardening guard tent tenth tents pie piece".split())
        stems = ["garden", "tent", "pie", "zz"]
        vocab = Row.vocab
        scan = set()
        for stem in stems:
            scan.update(stem + e for e in examples._ENDINGS)
            if stem.endswith(("e", "y")):
                scan.update(stem[:-1] + e for e in ("ing", "ies", "ied", "ier", "iest", "ion", "ions"))
            scan.update(w for w in vocab if w.startswith(stem))
        self.assertEqual(examples._routing_words(stems, [Row()]), scan)

    def test_tokens_split_question_marks(self):
        self.assertIn("dogs", fallback._tokens("my dogs?"))
        self.assertEqual(fallback._needs("driving in snow"), (["driving", "in"], ("snow", "snows"), None))
        self.assertEqual(fallback._needs("dog's bed*"), (["dog"], (), "bed"))
        self.assertIsNone(fallback._needs("   "))


if __name__ == "__main__":
    unittest.main()
