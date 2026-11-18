"""no_repeat: a second question on the same topic gets a fresh reply, not the first answer again.

Stub modules stand in for the bot's, so the test never loads the whole registry."""

import unittest

from pybot.core.types import Candidate, Context
from pybot.modules import no_repeat
from pybot.understanding.normalize import make_turn

CURTAINS = "Linen and cotton curtains let soft light through, velvet blocks light and noise, and polyester is cheap."
FABRIC_TIP = "For curtain colors, match a shade in your sofa or rug, or pick white and cream to keep a small room bright."
GENERIC = "That's a good question. It depends on the details, so could you tell me a bit more about your situation?"
AREA_DEFAULT = "Most home projects go better with a plan and a budget."
BUSES = "Buses and trains are among the safest ways to travel."


class _Stub(object):
    def __init__(self, name, cands):
        self.name, self.priority, self._cands = name, 0, cands

    def propose(self, turn, ctx):
        return [Candidate(t, s, self.name, n) for t, s, n in self._cands]


class _Router(object):
    def __init__(self, mods):
        self.mods = mods

    def modules_for(self, turn):
        return self.mods


class FreshTest(unittest.TestCase):
    def setUp(self):
        self.real = no_repeat.router

    def tearDown(self):
        no_repeat.router = self.real

    def _ask(self, history, text, mods):
        no_repeat.router = _Router(mods)
        ctx = Context(7, {}, history)
        return no_repeat.MODULE.propose(make_turn(text), ctx)

    def test_first_turn_returns_nothing(self):
        mods = [_Stub("knowledge", [(CURTAINS, 0.7, "home.curtains.materials")])]
        self.assertEqual(self._ask([], "What are good materials for curtains?", mods), [])

    def test_repeat_gives_way_to_fresh_reply_on_topic(self):
        mods = [_Stub("knowledge", [(CURTAINS, 0.7, "home.curtains.materials")]),
                _Stub("fallback", [(FABRIC_TIP, 0.05, "home.curtains")])]
        hist = [("I'm redoing my living room. What fabric works best for curtains?", CURTAINS)]
        got = self._ask(hist, "Which curtain colors would you recommend?", mods)
        self.assertEqual(len(got), 1)
        self.assertEqual(got[0].text, FABRIC_TIP)
        self.assertGreater(got[0].score, 0.7)

    def test_new_reply_is_left_alone(self):
        mods = [_Stub("knowledge", [(FABRIC_TIP, 0.7, "home.curtains.colors")])]
        hist = [("What fabric works best for curtains?", CURTAINS)]
        self.assertEqual(self._ask(hist, "Which curtain colors would you recommend?", mods), [])

    def test_same_entry_in_other_words_counts_as_repeat(self):
        other = "Velvet curtains block light best; linen and cotton filter it."
        mods = [_Stub("knowledge", [(other, 0.7, "home.curtains.materials")]),
                _Stub("fallback", [(FABRIC_TIP, 0.05, "home.curtains")])]
        hist = [("What fabric works best for curtains?", CURTAINS)]
        no_repeat.router = _Router(mods)
        ctx = Context(7, {no_repeat._KEY: {0: {CURTAINS: ("knowledge", "home.curtains.materials")}}}, hist)
        got = no_repeat.MODULE.propose(make_turn("Any curtain colors that go with grey walls?"), ctx)
        self.assertEqual([c.text for c in got], [FABRIC_TIP])

    def test_bare_fallback_and_area_default_never_replace(self):
        mods = [_Stub("knowledge", [(CURTAINS, 0.7, "home.curtains.materials")]),
                _Stub("fallback", [(GENERIC, 0.01, "")]),
                _Stub("examples", [(AREA_DEFAULT, 0.3, "home.general")])]
        hist = [("What fabric works best for curtains?", CURTAINS)]
        self.assertEqual(self._ask(hist, "And for curtain colors?", mods), [])

    def test_off_topic_alternative_keeps_the_repeat(self):
        art = "Many subway stations have murals and mosaics; the art program lists them station by station."
        mods = [_Stub("knowledge", [(art, 0.7, "transport.metro.art_stations")]),
                _Stub("fallback", [(BUSES, 0.05, "transport.transit")])]
        hist = [("Which subway stations have the best art?", art)]
        self.assertEqual(self._ask(hist, "Can I find more information about it online?", mods), [])

    def test_statements_are_left_alone(self):
        mods = [_Stub("knowledge", [(CURTAINS, 0.7, "home.curtains.materials")]),
                _Stub("fallback", [(FABRIC_TIP, 0.05, "home.curtains")])]
        hist = [("What fabric works best for curtains?", CURTAINS)]
        self.assertEqual(self._ask(hist, "Thanks, I'll go with linen curtains.", mods), [])

    def test_layers_are_not_rerun(self):
        calls = []

        class Layer(_Stub):
            def propose(self, turn, ctx):
                calls.append(1)
                return []
        mods = [Layer("conversation", []), _Stub("knowledge", [(CURTAINS, 0.7, "home.curtains.materials")])]
        hist = [("What fabric works best for curtains?", CURTAINS)]
        self._ask(hist, "Which curtain colors would you recommend?", mods)
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
