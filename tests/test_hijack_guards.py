"""Near misses that used to take a narrow entry on one shared word, next to asks the entry should keep.
Invented messages (none taken from eval data)."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.modules import knowledge
from pybot.understanding.normalize import make_turn

KEEP = [
    ("Why can you hear someone talking around a corner?", "school.sound.around_corners"),
    ("I've been asked to direct our school musical. Where do I start?",
     "ent.outing_aspects.directing_community_theater"),
    ("First time directing a community theater play, how should I run the first rehearsal?",
     "ent.outing_aspects.directing_community_theater"),
    ("Money's tight right now, are there cheap ways to get therapy?", "health.help.therapy_affordable"),
    ("Is there free counseling for college students?", "health.help.therapy_affordable"),
    ("How do pawns move in chess?", "hobbies.chess.piece_moves"),
]

# (message, entry it must not answer)
NEAR_MISSES = [
    ("Everyone at work keeps talking about flying cars like they're right around the corner. How far off are they?",
     "school.sound.around_corners"),
    ("I got cast as the lead and I'm nervous. What does it mean when the director tells me to cheat out?",
     "ent.outing_aspects.directing_community_theater"),
    ("I got a part in a community theater show and the director is strict. Any tips for rehearsals?",
     "ent.outing_aspects.directing_community_theater"),
    ("Is it normal to feel drained and tight in my chest after a therapy session?", "health.help.therapy_affordable"),
    ("Should I feel free to tell my therapist everything?", "health.help.therapy_affordable"),
    ("How many moves does it take to checkmate someone in chess?", "hobbies.chess.piece_moves"),
    ("What's the fastest checkmate in chess?", "hobbies.chess.piece_moves"),
]


def winner(msg):
    cands = knowledge.MODULE.propose(make_turn(msg), Context(1, {}, []))
    return cands[0].note if cands else None


class HijackGuardsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        registry.knowledge_entries()

    def test_keeps_its_asks(self):
        for msg, eid in KEEP:
            with self.subTest(msg=msg):
                self.assertEqual(winner(msg), eid)

    def test_near_misses(self):
        for msg, eid in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(winner(msg), eid)


if __name__ == "__main__":
    unittest.main()
