"""Near misses that used to take a narrow entry on one shared word, next to asks the entry should keep.
Invented messages (none taken from eval data).

The knowledge module here holds only the files these entries live in (plus cooking/techniques.py for
onion tears), so the test stays light: loading every knowledge file pushed the gate's test step past
120 s under load. An entry that must not answer a near miss must not match it at all."""

import importlib
import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.modules import knowledge
from pybot.understanding.normalize import make_turn

FILES = ["school.sound_facets", "entertainment.outing_aspects", "health.support", "hobbies.pastime_facts",
         "home.narrow_asks_more", "fashion.aspects", "travel.trip_choices", "shopping.discount_maths",
         "cooking.specifics", "cooking.techniques", "technology.security_checks", "weather.outdoor_gear"]


def _small_knowledge():
    entries = []
    for name in FILES:
        mod = importlib.import_module("pybot.knowledge." + name)
        for e in getattr(mod, "ENTRIES", ()):
            e = dict(e)
            e.setdefault("source", mod.__name__)
            entries.append(e)
    real = registry.knowledge_entries
    registry.knowledge_entries = lambda: entries
    try:
        k = knowledge.Knowledge()
        k.warm()
    finally:
        registry.knowledge_entries = real
    return k


KEEP = [
    ("Why can you hear someone talking around a corner?", "school.sound.around_corners"),
    ("I've been asked to direct our school musical. Where do I start?",
     "ent.outing_aspects.directing_community_theater"),
    ("First time directing a community theater play, how should I run the first rehearsal?",
     "ent.outing_aspects.directing_community_theater"),
    ("Money's tight right now, are there cheap ways to get therapy?", "health.help.therapy_affordable"),
    ("Is there free counseling for college students?", "health.help.therapy_affordable"),
    ("How do pawns move in chess?", "hobbies.chess.piece_moves"),
    ("My roommate never does the dishes, how do I bring it up without a fight?", "home.clean.roommate_chores"),
    ("How do I clean my tarnished silver earrings?", "fashion.aspect.clean_jewelry"),
    ("Is a guided tour of the Vatican worth it or should we go on our own?", "travel.tour.guided_or_own"),
    ("What is a price tracker and how does it work?", "shopping.deal.price_tracker_how"),
    ("How can I chop vegetables faster?", "cooking.specific.chop_faster"),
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
    ("My roommate mixed two cleaning products and now the bathroom smells like chlorine. Is it dangerous?",
     "home.clean.roommate_chores"),
    ("My roommate has the flu, how do I keep the bathroom clean so I don't catch it?", "home.clean.roommate_chores"),
    ("There's a dark ring stain on my wooden table from a mug, how do I get it out?", "fashion.aspect.clean_jewelry"),
    ("Why is there a green ring around my hard-boiled egg yolks?", "fashion.aspect.clean_jewelry"),
    ("Is it worth hiring a guide for a fishing trip?", "travel.tour.guided_or_own"),
    ("Do I need a guide dog if my eyesight keeps getting worse?", "travel.tour.guided_or_own"),
    ("How do I set a price alert for cheap flights?", "shopping.deal.price_tracker_how"),
    ("How can I chop onions faster without crying?", "cooking.specific.chop_faster"),
]

# "What does UPF mean?" gets the definition; "is it really better than cotton?" gets the verdict, parsed as
# yes/no or not.
UPF_HEADS = [
    ("What does UPF mean on my son's swim shirt?", "UPF (ultraviolet protection factor)"),
    ("Do UPF shirts really work better than a regular tee?", "Yes, noticeably"),
    ("My hiking shirt says UPF 50+. Is that really better than a plain cotton tee?", "Yes, noticeably"),
]

# Yes/no password-reuse asks: "Yes" only answers "is it bad?".
PASSWORD_HEADS = [
    ("Is it bad to use the same password for every account?", "Yes, it really is"),
    ("Is it okay to reuse a strong password?", "No, it isn't safe"),
    ("Should I use the same password for everything if it's really strong?", "Better not"),
]


_K = []


def _propose(msg):
    if not _K:
        _K.append(_small_knowledge())
    return _K[0].propose(make_turn(msg), Context(1, {}, []))


def winner(msg):
    cands = _propose(msg)
    return cands[0].note if cands else None


class HijackGuardsTest(unittest.TestCase):
    def test_keeps_its_asks(self):
        for msg, eid in KEEP:
            with self.subTest(msg=msg):
                self.assertEqual(winner(msg), eid)

    def test_upf_heads(self):
        for msg, head in UPF_HEADS:
            with self.subTest(msg=msg):
                cands = _propose(msg)
                self.assertEqual(cands[0].note, "weather.gear.upf_clothing")
                self.assertTrue(cands[0].text.startswith(head), cands[0].text)

    def test_password_reuse_heads(self):
        for msg, head in PASSWORD_HEADS:
            with self.subTest(msg=msg):
                cands = _propose(msg)
                self.assertEqual(cands[0].note, "technology.security_checks.password_reuse")
                self.assertTrue(cands[0].text.startswith(head), cands[0].text)

    def test_near_misses(self):
        for msg, eid in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(winner(msg), eid)


if __name__ == "__main__":
    unittest.main()
