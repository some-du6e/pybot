"""How is a technology used, in general or in one field? AI, virtual reality, wearables, drones, 3D printing,
robots, blockchain, the Internet of Things, GPS, the cloud, and "technology" itself:

    "How do hospitals use artificial intelligence?"      "Which industries rely on drones?"
    "What are the real-world uses of blockchain?"        "How are robots changing farming?"
    "Give me examples of wearables in different industries."

A field named in the message (healthcare, schools, farms, factories, banks, business, transport,
construction, sports) gets that cell of the table at 0.72; an ask about industries in general, or a
field the table has no cell for, gets the technology's overview of uses (0.72 for an industries ask,
0.68 for "what are the uses of X?", 0.6 for a field without a cell). Plain "what is X used for?" about
a consumer gadget stays with the devices module.
"""

import re

from ..core.types import Candidate
from ..knowledge.technology import tech_uses_data as data

SCORE_FIELD = 0.72       # the technology and the field both named: beats a device's generic answer (0.66)
SCORE_INDUSTRIES = 0.72  # "examples for specific industries", "which industries use X"
SCORE_GENERAL = 0.68     # "what are the uses of X?": beats a device list from the qtype alone (0.66), while a
                         # device's own "about" answer (0.74) still wins
SCORE_OTHER_FIELD = 0.6  # a field the table has no cell for: the overview still names several fields

_TECHS = [(tid, re.compile(r"\b(?:" + "|".join(names) + r")\b")) for tid, names in data.NAMES]
_FIELDS = [(fid, re.compile(r"\b(?:" + "|".join(words) + r")\b")) for fid, words in data.FIELDS]

_USE = re.compile(r"\b(?:used|use|uses|using|usage|applications?|applied|role|help|helps|helping|changing|changed"
                  r"|change|transform\w*|impact\w*|affect\w*|benefits?|examples?|rely|relies|work|works|employ\w*"
                  r"|utiliz\w*|adopt\w*|implement\w*)\b")
_INDUSTRIES = re.compile(r"\b(?:industr(?:y|ies)|fields|sectors?|professions?|areas of work|lines of work)\b")
_GENERAL = re.compile(r"\bused for\b|\buses (?:of|for)\b|\bapplications? (?:of|for)\b|\bhow (?:is|are) (?:\w+ ){1,3}"
                      r"used\b|\breal world\b|\bpractical (?:uses|applications|examples)\b|\bwhat can (?:\w+ ){1,3}"
                      r"(?:do|be used)\b|\bwhere (?:is|are) (?:\w+ ){1,3}used\b|\bwho uses\b")
# Personal how-tos ("how can I use AI to plan meals?") and opinions are other modules' asks.
_PERSONAL = re.compile(r"\b(?:how (?:do|can|should|could|would) (?:i|we) (?:use|start|get|make|build)|should i"
                       r"|can i use|my (?:job|career|homework|essay)|safe to use|is it safe|dangers?|risks?|bad for)\b")


def find_tech(text):
    """(tech id, text with the tech's own words removed) or ("", text)."""
    for tid, rx in _TECHS:
        m = rx.search(text)
        if m:
            return tid, text[:m.start()] + " " + text[m.end():]
    return "", text


def find_field(text):
    for fid, rx in _FIELDS:
        if rx.search(text):
            return fid
    return ""


def answer(text):
    """(reply, score, note) for a uses ask, or None."""
    if _PERSONAL.search(text):
        return None
    tid, rest = find_tech(text)
    if not tid:
        return None
    cells = data.USES[tid]
    field = find_field(rest)
    if field and _USE.search(rest):
        if field in cells:
            return cells[field], SCORE_FIELD, "tech_uses.%s.%s" % (tid, field)
        if "general" in cells:
            return cells["general"], SCORE_OTHER_FIELD, "tech_uses.%s.general" % tid
        return None
    if "general" not in cells:
        return None
    if _INDUSTRIES.search(rest) and _USE.search(rest):
        return cells["general"], SCORE_INDUSTRIES, "tech_uses.%s.industries" % tid
    if _GENERAL.search(text) and tid not in data.GADGETS:
        return cells["general"], SCORE_GENERAL, "tech_uses.%s.general" % tid
    return None


class TechUses(object):
    name = "tech_uses"
    keywords = frozenset(data.KEYWORDS)
    priority = 0

    def propose(self, turn, ctx):
        found = answer(turn.text)
        if not found:
            return []
        text, score, note = found
        return [Candidate(text, score, note=note)]


MODULE = TechUses()
