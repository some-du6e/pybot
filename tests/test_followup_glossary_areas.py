"""Definitions carry the area of their glossary table (pybot/memory/followup.py areas() reads it
through pybot/modules/glossary.py tables()), so a follow-up to "What is a theremin?" is read as
part of a music chat: a fallback tip there gives way to a sharper answer the conversation points
to. Before, a chat whose earlier replies were all definitions had no area at all, and the plain
reply was kept without trying the contextual one."""

import unittest
from unittest import mock

from pybot.core import router
from pybot.core.bot import Bot
from pybot.core.types import Candidate
from pybot.memory import followup
from pybot.modules import glossary
from pybot.modules.conversation import MODULE

BARE = "Could you tell me a bit more about what you're looking for?"


def areas(module, note):
    return followup.areas(Candidate("x", 0.7, module, note))


class Stub(object):
    """Proposes each (words, text, score, note) whose words are all in the message."""
    priority = 0

    def __init__(self, name, rules):
        self.name = name
        self.rules = rules

    def propose(self, turn, ctx):
        return [Candidate(text, score, self.name, note)
                for words, text, score, note in self.rules if set(words) <= turn.wordset]


GLOSS = Stub("glossary", [
    (("theremin",), "A theremin is an electronic instrument you play by moving your hands near two "
     "antennas, without touching it.", 0.78, "glossary.def:theremin"),
])
MUSIC = Stub("knowledge", [
    (("theremin", "learn"), "It is a long road: most people need months of daily practice to learn the "
     "theremin, since with no frets or keys every note is found by ear.", 0.72, "music.theremin.learning"),
])
TIPS = Stub("fallback", [
    (("learn",), "Practice a little every day and you will learn faster.", 0.05, "music.general"),
    ((), BARE, 0.01, ""),
])
TRIPS = Stub("knowledge", [
    (("paris",), "Paris is lovely in spring: book the Louvre ahead and ride the metro.", 0.8, "travel.paris.tips"),
])


def play(mods, *messages):
    with mock.patch.object(router, "modules_for", lambda turn: mods + [MODULE]):
        b = Bot(0)
        return [b.respond(m) for m in messages]


class Areas(unittest.TestCase):

    def test_definitions_take_the_area_of_their_table(self):
        self.assertIn("music", areas("glossary", "glossary.def:theremin"))
        self.assertIn("pets", areas("glossary", "glossary.def:labradoodle"))
        self.assertIn("fitness", areas("glossary", "glossary.def:slap shot"))
        self.assertIn("family", areas("glossary", "glossary.def:half sibling"))
        self.assertIn("tech", areas("glossary", "glossary.use:router"))
        self.assertIn("edu", areas("glossary", "glossary.def:mimicry"))
        self.assertIn("health", areas("glossary", "glossary.cause:hiccups"))

    def test_wrapped_and_paired_definitions(self):
        self.assertIn("music", areas("relayed_ask", "glossary|glossary.def:theremin"))
        self.assertIn("music", areas("no_repeat", "glossary.it:theremin"))
        self.assertEqual(areas("compare", "glossary:labradoodle|sourdough"), frozenset(["pets", "food"]))

    def test_unknown_terms_have_no_area(self):
        self.assertEqual(areas("glossary", "glossary.def:no such term here"), frozenset())
        self.assertEqual(areas("glossary", "glossary.pair"), frozenset())

    def test_tables_are_file_names(self):
        self.assertEqual(glossary.MODULE.tables("theremin"), ("music_electronic",))
        self.assertEqual(glossary.MODULE.tables("no such term here"), ())


class Replies(unittest.TestCase):

    def test_tip_after_a_definition_gives_way_to_a_sharper_answer(self):
        r = play([GLOSS, MUSIC, TIPS], "What is a theremin?", "How long does it take to learn?")
        self.assertEqual(r[0].module, "glossary")
        self.assertEqual(r[1].module, "conversation")
        self.assertIn("found by ear", r[1].text)

    def test_answer_from_a_new_subject_stays(self):
        r = play([GLOSS, MUSIC, TIPS, TRIPS], "What is a theremin?", "Any tips for a week in Paris?")
        self.assertEqual(r[1].module, "knowledge")
        self.assertIn("Louvre", r[1].text)


if __name__ == "__main__":
    unittest.main()
