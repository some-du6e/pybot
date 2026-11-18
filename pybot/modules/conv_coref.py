"""Follow-ups whose question leans on a pronoun ("Is it free?", "Are they hard to do?"): the
message is rewritten with its referent by pybot/understanding/coref.py and the other modules
answer the rewritten turn, slightly above what they offer for the bare pronoun (task #707).
First turns and messages that coref leaves alone return nothing, so single replies never change."""

from ..core import router
from ..core.types import Candidate, Context
from ..understanding import coref
from ..understanding.normalize import make_turn

BONUS = 0.05
CAP = 0.94
# Modules that replay the conversation themselves: running them again here only costs time.
SKIP = frozenset(("conv_coref", "conversation"))


class ConvCoref(object):
    name = "conv_coref"
    keywords = tuple(sorted(coref.PRONOUNS))
    priority = 0

    def __init__(self):
        self._busy = False

    def propose(self, turn, ctx):
        if not ctx.history or self._busy:
            return []
        fixed = coref.resolve(turn.raw, ctx.history)
        if not fixed:
            return []
        new = make_turn(fixed)
        # Same draws as a fresh pass over the rewritten turn; the Bot's own rng is left alone.
        sub = Context(ctx.seed, ctx.memory, ctx.history)
        out = []
        self._busy = True
        try:
            for m in router.modules_for(new):
                if m.name in SKIP:
                    continue
                for c in m.propose(new, sub) or ():
                    out.append(Candidate(c.text, min(CAP, c.score + BONUS), c.module or m.name, c.note))
        finally:
            self._busy = False
        return out


MODULE = ConvCoref()
