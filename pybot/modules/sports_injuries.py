"""Sports injuries by name: "I think I have tennis elbow. How do I treat it?", "I jammed my finger
playing basketball. What should I do?", "How long does a pulled hamstring take to heal?", "Can I
play with a sprained ankle?", "How do I avoid tearing my ACL?".

The injury is named in the message (INJURIES in pybot/knowledge/sports/injuries.py) or inferred
from a body part, a sport and a pain word ("my elbow hurts after tennis"). The ask picks the cell:
what it is, how to treat it, how to prevent it, how long it takes, whether you can play on it.
An injury named only before an ask about something else ("I have tennis elbow. Which racket
should I buy?") is left to other modules, and so are pets ("my dog tore his ACL").
"""

import re

from ..core import registry
from ..core.types import Candidate

SCORE_NAMED = 0.84     # above the sports module's sport-independent injury advice (0.76) and cells (0.80)
SCORE_INFERRED = 0.8   # "my elbow hurts when I serve": named by body part and sport

# Words one of the rows needs, for the router. tests/test_sports_injuries.py checks every row fires.
KEYWORDS = frozenset("""elbow elbows epicondylitis finger fingers thumb thumbs ankle ankles shoulder shoulders acl acls
    mcl mcls ucl cruciate collateral ulnar tommy meniscus menisci cartilage hamstring hamstrings groin adductor calf
    muscle muscles leg concussion concussions concussed concussing head turf stress jumper's jumpers patellar kneecap
    kneecaps knee patella osgood sever's severs calcaneal wrist wrists scaphoid charley dead thigh quad corked cork hip
    flexor flexors golfer's golfers swimmer's swimmers pitcher's pitchers thrower's throwers impingement rotator
    little""".split())

# The ask, earliest match first (ties: the longer match, then this order).
ASKS = [
    ("treat", [r"how (long|often) (should|do|can|would) (i|you|we|he|she) (ice|heat|rest|wrap|tape|brace|splint|elevate)",
               r"treat\w*", r"what (should|can|could|do|would|must) (i|we|you|he|she|they|my \w+) do",
               r"what (to|do i) do", r"(help|fix|heal|cure|ease|soothe|relieve|get rid of|deal with|take care of|manage"
               r"|rehab\w*|look after|recover from)", r"(\bice\b|\bheat\b)", r"(exercises|stretches|remed\w*)",
               r"(see|go to|visit|call|get checked by) (a|the|my) (doctor|physio|physical therapist|er|emergency"
               r"|urgent care|specialist|gp|trainer)", r"(need|needs|require) (surgery|an x ray|x rays|a doctor|a cast"
               r"|a brace|a splint|physio|an mri)", r"is (it|this|that) (serious|broken|bad|fractured)",
               r"what (now|next|happens now|happens next)", r"(any|some) (advice|tips|suggestions|ideas|help)",
               r"(advice|tips) (for|on)"]),
    ("prevent", [r"prevent\w*", r"avoid\w*", r"stop (getting|having|developing|spraining|pulling|tearing|rolling)",
                 r"(not|never) (get|have) (it|this|them|\w+ \w+) again", r"(stop|keep) (myself |yourself |him |her |them |my \w+ )?from \w+ing",
                 r"less likely", r"(does not|do not|will not|never) happen",
                 r"stop (it|this|them) (from )?(happening|coming back|recurring)", r"(happen|happening|it) again",
                 r"(keep|stop) (it|this|them) from", r"(reduce|lower|cut|minimi[sz]e) (the |my |your |his |her )?(risk|chances?)",
                 r"protect (my|your|his|her|their|the) "]),
    ("time", [r"how long", r"how soon", r"how many (days|weeks|months)", r"recovery (time|period|timeline)",
              r"heal(ing)? (time|timeline)", r"(when|how soon) (can|could|will|should|would|might) (i|he|she|we|you|they|my \w+) "
              r"(\w+ ){0,2}(play|run|train|go back|get back|return|start|compete|practice|swim|ride|skate|lift|exercise"
              r"|work out|be back|be able|throw|pitch)", r"(return|back) to (play|playing|sports?|training|running|action)"]),
    ("play", [r"(can|could|should|may) (i|you|he|she|we|they|my \w+) (still |keep |continue (to )?)?(play|run|train"
              r"|practice|compete|exercise|work out|swim|lift|skate|ride|throw|pitch|finish)\w*( \w+){0,3} (on|with|through)"
              r" (it|this|that|them|a|an|my|his|her|the)", r"(is it|it is) (ok|okay|safe|fine|bad|alright|all right)"
              r" (to|if i) (keep |still )?(play|run|train|practice|compete|exercise)\w*",
              r"play(ing)? (on|through) (it|the pain|this|that)", r"(keep|continue) (playing|running|training|practicing)",
              r"sit (it )?out", r"(miss|skip) (the|my|our|a|this|next) (game|match|season|practice|tournament|race)",
              r"(can|could|should|may) (i|you|he|she|we|they|my \w+) (still |keep |continue (to )?)?(play|run|train|practice"
              r"|compete|exercise|work out|swim|skate|ride|throw|pitch)\w*( \w+){0,2}( \?|$)"]),
    ("what", [r"caus(e|es|ed|ing)", r"(why|how) (do|does|did|would) (i|you|people|it|this|that|players|athletes) "
              r"(get|happen|develop|keep getting|cause)", r"why (does|do|is) (it|my|this|that) (\w+ )?(hurt|happen|ache|sore)",
              r"symptoms?", r"(the )?signs (of|that)", r"how (do|can|would|will) (i|you|we) (know|tell) (if|whether|that)",
              r"(could|might|would) (it|this|that) be", r"what (could|might) (it|this|that) be",
              r"what (is|are) (it|this|that)( \?|$)", r"^what (is|are) (a |an |the )?(\w+ ){1,4}\?$"]),
]
_ASKS = [(name, re.compile(r"(?:^| )(?:" + "|".join(rxs) + r")(?= |$|\?)")) for name, rxs in ASKS]
FALLBACK = {"play": "time"}

_PAIN = re.compile(r"(?:^| )(?:hurt\w*|pain\w*|sore\w*|ach(e|es|ing|ey|y)|injur\w*|tender|sting\w*|throb\w*|bother\w*"
                   r"|swollen|swelling|twinge\w*|problems?|issues?|strain\w*|tendinitis|tendonitis|inflamed|flar(e|es|ed|ing)"
                   r"|killing (me|him|her)|tight|clicks?|clicking|pops?|popping|weak)(?= |$|\?)")
_PET = re.compile(r"(?:^| )(?:dog|dogs|puppy|puppies|cat|cats|kitten|kittens|pet|pets|horse|horses|pony|vet)(?= |$|\?)")


def _rx(patterns):
    return re.compile(r"(?:^| )(?:" + "|".join(patterns) + r")(?= |$|\?)") if patterns else None


_rows = None


def _load():
    global _rows
    if _rows is not None:
        return _rows
    rows = []
    for mod in registry.data_modules("pybot.knowledge.sports"):
        for raw in getattr(mod, "INJURIES", ()):
            r = dict(raw)
            r["_names"] = _rx(r.get("names", ()))
            r["_weak"] = _rx(r.get("weak", ()))
            r["_need"] = _rx(r.get("need", ()))
            r["_infer"] = [_rx(group) for group in r.get("infer", ())]
            rows.append(r)
    _rows = rows
    return rows


def find_ask(focus):
    """The cell an ask wants: "treat", "prevent", "time", "play", "what", or None."""
    best = None
    for order, (name, rx) in enumerate(_ASKS):
        m = rx.search(focus)
        if m:
            key = (m.start(), -(m.end() - m.start()), order)
            if best is None or key < best[0]:
                best = (key, name)
    return best[1] if best else None


def find_injury(text):
    """(row, start, inferred) for the injury named first in `text`, else one a body part, sport and
    pain word point to (first row in table order), else None."""
    first = None
    for r in _load():
        hits = [r["_names"].search(text)] if r["_names"] else []
        if r["_weak"] and r["_need"] and r["_need"].search(text):
            m = r["_weak"].search(text)
            if m:
                hits.append(m)
        for m in hits:
            if m and (first is None or m.start() < first[1]):
                first = (r, m.start(), False)
    if first:
        return first
    if not _PAIN.search(text):
        return None
    for r in _load():
        if r["_infer"] and all(g.search(text) for g in r["_infer"]):
            return (r, -1, True)
    return None


class SportsInjuries(object):
    name = "sports_injuries"
    priority = 2
    keywords = KEYWORDS

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        text = turn.text
        if _PET.search(text.replace("charley horse", "")):
            return []
        focus = turn.focus or text
        found = find_injury(focus) or find_injury(text)
        if not found:
            return []
        row, _, inferred = found
        in_focus = not inferred and find_injury(focus) is not None
        ask = find_ask(focus)
        if ask is None:
            if not in_focus:
                return []   # "I have tennis elbow. Which racket should I get?" asks about something else
            ask = "what" if turn.qtype in ("definition", "explain") else "treat"
        cell = row.get(ask) or row.get(FALLBACK.get(ask, "treat")) or row["treat"]
        score = SCORE_INFERRED if inferred else SCORE_NAMED
        return [Candidate(cell, score, self.name, "%s.%s" % (row["id"], ask))]


MODULE = SportsInjuries()
