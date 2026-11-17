"""Verdict first for yes/no asks: "Is coffee bad for you?", "Is knitting hard to learn?",
"I'm thinking of getting solar panels. Are they worth it?"

The fallback already answers a yes/no ask with its topic's yes/no cell for the asked
predicate (understanding/predicate.py, cells in pybot/topics/verdicts/). This module offers the
same reply at a real score when the match is clearly about the thing asked: the topic's
trigger is in the ask clause itself, or the ask points back at it ("is it", "are they") and
the topic comes from the context. That beats a topical knowledge entry matched on one word
(0.45 to 0.49), which tends to answer a different facet ("Is it okay to take a nap?" getting
nap lengths), but loses to any specific answer (0.55 and up) and to the area modules (0.7+).

No cell, no answer: a predicate the topic has no cell for, area defaults and live asks are
left to the other modules.
"""

from ..core.types import Candidate
from ..understanding import predicate
from ..understanding.live import is_live
from . import fallback

SCORE = 0.5


class Verdicts(object):
    name = "verdicts"
    keywords = frozenset(("is", "are", "was", "were", "am", "do", "does", "did", "can", "could", "will", "would",
                          "should", "shall", "may", "might", "must", "if", "whether"))
    priority = 0

    def propose(self, turn, ctx):
        if turn.qtype != "yesno" or is_live(turn):
            return []
        pred = predicate.parse(turn)
        if pred is None:
            return []
        topic = fallback.MODULE.topic(turn)
        if topic is None or topic.general:
            return []
        cells = topic.slots.get("yesno")
        if cells is None or cells.plain is not None or cells.find(pred, turn.text) is None:
            return []
        focus = " " + (turn.focus or "") + " "
        if topic.any.search(focus) is None and not pred.pronoun:
            return []   # the ask names its own subject, and the topic only matched the context
        return [Candidate(fallback.MODULE.compose(turn, topic, ctx), SCORE, note=topic.id)]


MODULE = Verdicts()
