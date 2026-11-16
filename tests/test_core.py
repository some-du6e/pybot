import collections
import unittest

from pybot import Bot
from pybot.core import registry
from pybot.understanding.normalize import make_turn, normalize


class CoreTest(unittest.TestCase):
    def test_reply_is_text(self):
        self.assertTrue(Bot(seed=1).reply("hello").strip())

    def test_same_seed_same_reply(self):
        for msg in ("hi", "how do i boil an egg?", "my cat keeps scratching the sofa"):
            self.assertEqual(Bot(seed=7).reply(msg), Bot(seed=7).reply(msg))

    def test_empty_message(self):
        self.assertTrue(Bot().reply("").strip())

    def test_normalize(self):
        self.assertEqual(normalize("I'm SO tired, what's up?"), "i am so tired what is up ?")
        self.assertTrue(make_turn("can u help me").question)

    def test_modules_have_names(self):
        names = [m.name for m in registry.modules()]
        self.assertEqual(len(names), len(set(names)), "module names must be unique")

    def test_knowledge_ids_unique(self):
        counts = collections.Counter(e["id"] for e in registry.knowledge_entries() if "id" in e)
        dupes = sorted(i for i, n in counts.items() if n > 1)
        self.assertEqual(dupes, [], "duplicate knowledge ids")


if __name__ == "__main__":
    unittest.main()
