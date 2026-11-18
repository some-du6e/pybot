"""fallback_triggers.Group must match exactly what the regex fallback._group used to compile."""

import re
import unittest

from pybot.core import registry
from pybot.modules import fallback
from pybot.understanding.normalize import make_turn


def _regex(trigger_list):
    frags = sorted((fallback._fragment(t)[0] for t in trigger_list), key=lambda f: (-len(f), f))
    return re.compile(r"(?:^| )(?:" + "|".join(frags) + r")(?= |$|\?)")


GROUPS = [
    ["house", "house training", "house train*"],
    ["driving in snow", "kind of pet", "out of the box", "in the"],
    ["tent*", "trail*", "walk*", "tire*"],
    ["party", "box", "church", "wish", "buzz", "dog's bed", "baby"],
    ["dog", "dogs", "dog food", "food for my dog", "puppy*"],
    ["what?", "is it", "how much", "cost* of living"],
]

MESSAGES = [
    "house training my puppy is hard", "we are house trained now", "my house is a mess",
    "tips for driving in the snow", "driving in an ice storm", "what kind of a pet should i get",
    "a gift that is out of the box", "out of this box", "in the the end", "in the",
    "we went camping in a tent", "it is the tenth time", "a tentative plan", "trailers and trails",
    "i am so tired of walking", "a walkway walk", "tires", "tiresome trip",
    "parties and boxes", "churches", "wishes", "buzzes", "the dog bed", "babies everywhere",
    "dogs dog food", "food for my dog?", "food for my dog ?", "puppies", "dog?", "~dog food",
    "what ? is it worth it", "how much does it cost", "the costs of living here", "cost of living?",
    "is it", "", "?", " dog", "dog ", "dog  food", "house\n", "a\nhouse",
]


class GroupTest(unittest.TestCase):
    def check(self, trigger_list, texts):
        rx, group = _regex(trigger_list), fallback._group(trigger_list)
        for text in texts:
            self.assertEqual(rx.findall(text), group.findall(text), (trigger_list, text))
            a, b = rx.search(text), group.search(text)
            self.assertEqual(a.group() if a else None, b.group() if b else None, (trigger_list, text))

    def test_hand_written_groups(self):
        for g in GROUPS:
            self.check(g, MESSAGES + [make_turn(m).text for m in MESSAGES])

    def test_empty_list_is_none(self):
        self.assertIsNone(fallback._group([]))

    def test_topic_groups_on_their_own_triggers(self):
        texts = [make_turn(m).text for m in MESSAGES]
        for mod in registry.data_modules("pybot.topics")[:40]:
            for raw in getattr(mod, "TOPICS", ()):
                for g in [raw.get("any", ()), raw.get("not", ())] + list(raw.get("also", ())):
                    if g:
                        own = [t.rstrip("*").lower() for t in g]
                        self.check(list(g), texts[:8] + own + [own[0] + "s and " + own[-1] + "?"])


if __name__ == "__main__":
    unittest.main()
