"""Bare "What about X?" follow-ups (task #813): pybot/understanding/about.py rewrites the message
as the previous ask about X ("What about the color red?" after "What does the color blue mean?"
becomes "what does the color red mean ?"), and the other modules answer the rewritten turn,
slightly above what they offer for the bare message. Answers the user has already read in this
conversation are dropped. First turns and messages the rewrite leaves alone return nothing, so
single replies never change."""

from ..core import router
from ..core.types import Candidate, Context
from ..understanding import about
from ..understanding.normalize import make_turn
from .conv_coref import MODULE as _COREF

BONUS = 0.05
CAP = 0.94
# Modules that replay the conversation themselves: running them again here only costs time.
SKIP = frozenset(("conv_about", "conv_coref", "conversation", "no_repeat", "more_asks", "user_facts"))


class ConvAbout(object):
    name = "conv_about"
    keywords = ("about",)
    priority = 0

    def __init__(self):
        self._busy = False

    def propose(self, turn, ctx):
        # Inside conv_coref's pass the message is already rewritten; nesting adds nothing.
        if not ctx.history or self._busy or _COREF._busy:
            return []
        fixed = about.resolve(turn.raw, ctx.history)
        if not fixed:
            return []
        new = make_turn(fixed)
        # Same draws as a fresh pass over the rewritten turn; the Bot's own rng is left alone.
        sub = Context(ctx.seed, ctx.memory, ctx.history)
        said = frozenset(r for _, r in ctx.history)
        out = []
        self._busy = True
        try:
            for m in router.modules_for(new):
                if m.name in SKIP:
                    continue
                for c in m.propose(new, sub) or ():
                    if c.text and c.text not in said:
                        out.append(Candidate(c.text, min(CAP, c.score + BONUS), c.module or m.name, c.note))
        finally:
            self._busy = False
        return out


MODULE = ConvAbout()
