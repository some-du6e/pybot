"""Follow-ups whose question leans on a pronoun ("Is it free?", "Are they hard to do?", "What
about salt? Should I add that too?"): the message is rewritten with its referent by
pybot/understanding/coref.py (it, they: task #707) or, failing that, by
pybot/understanding/demonstrative.py (that, this, those: task #814), or with the job the user
just asked how to do (understanding/action_ref.py: "how long does that take?", task #942), and
the other modules answer the rewritten turn, slightly above what they offer for the bare pronoun.
First turns and messages that both leave alone return nothing, so single replies never change."""

from ..core import router
from ..core.types import Candidate, Context
from ..understanding import action_ref, coref, demonstrative
from ..understanding.normalize import make_turn

BONUS = 0.05
CAP = 0.94
# Modules that replay the conversation themselves: running them again here only costs time.
SKIP = frozenset(("conv_coref", "conversation"))


class ConvCoref(object):
    name = "conv_coref"
    keywords = tuple(sorted(coref.PRONOUNS | demonstrative.WORDS))
    priority = 0

    def __init__(self):
        self._busy = False

    def propose(self, turn, ctx):
        if not ctx.history or self._busy:
            return []
        # A bare "how long does that take?" after a how-to asks about the job, not its object
        # (understanding/action_ref.py), so that rewrite comes first.
        fixed = (action_ref.resolve(turn.raw, ctx.history) or coref.resolve(turn.raw, ctx.history) or
                 demonstrative.resolve(turn.raw, ctx.history))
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
