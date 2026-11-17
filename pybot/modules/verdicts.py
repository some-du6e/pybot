"""Verdict first for yes/no asks: "Is coffee bad for you?", "Is knitting hard to learn?",
"I'm thinking of getting solar panels. Are they worth it?"

The fallback already answers a yes/no ask with its topic's yes/no cell for the asked
predicate (understanding/predicate.py, cells in pybot/topics/verdicts/). This module offers the
same reply at a real score when the match is clearly about the thing asked: the topic's
trigger is in the ask clause itself, or the ask points back at it ("is it", "are they") and
the topic comes from the context. That beats a topical knowledge entry matched on one word
(0.45 to 0.49), which tends to answer a different facet ("Is it okay to take a nap?" getting
nap lengths), but loses to any specific answer (0.55 and up) and to the area modules (0.7+).

A cell keyed to the sub-question asked ("Can I freeze cooked rice?" -> "can:freez*") scores
0.6, over two-signal knowledge matches that answer another facet (rice boiling at 0.57).

When the best topic has no cell, a keyed cell on the next one or two, if that topic is also
named in the ask clause, answers ("Should I stretch before running?": running, then stretching).

No cell, no answer: a predicate the topic has no cell for, area defaults and live asks are
left to the other modules.
"""

from ..core.types import Candidate
from ..understanding import predicate
from ..understanding.live import is_live
from . import fallback

SCORE = 0.5
SCORE_KEYED = 0.6   # a cell keyed to this sub-question ("can:freez*" on rice): a specific answer


class Verdicts(object):
    name = "verdicts"
    keywords = frozenset(("is", "are", "was", "were", "am", "do", "does", "did", "can", "could", "will", "would",
                          "should", "shall", "may", "might", "must", "if", "whether"))
    priority = 0

    def propose(self, turn, ctx):
        if turn.qtype not in ("yesno", "opinion") or is_live(turn):
            return []
        pred = predicate.parse(turn)
        if pred is None:
            return []
        focus = " " + (turn.focus or "") + " "
        for i, (_, topic) in enumerate(fallback.MODULE.rank(turn)[:3]):
            cells = topic.slots.get("yesno")
            found = cells.find(pred, turn.text) if cells is not None and cells.plain is None else None
            in_focus = topic.any.search(focus) is not None
            if i == 0 and found is not None and not topic.general:
                if not in_focus and not pred.pronoun:
                    return []   # the ask names its own subject, and the topic only matched the context
                return [self._reply(turn, ctx, topic, found)]
            if i and found is not None and found[2] and in_focus and not topic.general:
                # "Should I stretch before running?": running ranks first but has no cell; the
                # stretching topic, also named in the ask, has one keyed to exactly this.
                return [self._reply(turn, ctx, topic, found)]
        return []

    def _reply(self, turn, ctx, topic, found):
        score = SCORE_KEYED if found[2] else SCORE
        return Candidate(fallback.MODULE.compose(turn, topic, ctx), score, note=topic.id)


MODULE = Verdicts()
