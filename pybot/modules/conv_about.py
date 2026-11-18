"""Bare "What about X?" follow-ups (task #813): pybot/understanding/about.py rewrites the message
as the previous ask about X ("What about the color red?" after "What does the color blue mean?"
becomes "what does the color red mean ?"), and the other modules answer the rewritten turn,
slightly above what they offer for the bare message.

Only answers that name X are offered (or, beside a plain fallback, the fallback's tip for the
conversation's topic): a rewritten turn can match the earlier topic instead ("is black fine at
a wedding" for "What about a pocket square?"). The plain reply stays when it
already fits: not a fallback, and naming both X and something else the user said ("dogs dig out
of boredom" for "What about dogs? My friend's dog digs all day."). Answers the user has already
read in this conversation are dropped. First turns and messages the rewrite leaves alone return
nothing, so single replies never change."""

from ..core import router
from ..core.types import Candidate, Context
from ..understanding import about, coref
from ..understanding.common_words import COMMON
from ..understanding.normalize import make_turn, normalize
from .conv_coref import MODULE as _COREF

BONUS = 0.05
CAP = 0.94
FITS = 0.45   # a plain reply at least this sure that names X and the topic is kept
# Modules that replay the conversation themselves: running them again here only costs time.
SKIP = frozenset(("conv_about", "conv_coref", "conversation", "no_repeat", "more_asks", "user_facts"))
_FALLBACKS = frozenset(("fallback", "core.fallback"))
_PLAIN_WORDS = COMMON | coref._ACK_WORDS | coref._VAGUE | coref._FUNCTION | coref._PREPOSITIONS


def stems(text):
    """Rough stems of the content words of a text: "Healthier dogs" -> {"healt", "dog"}."""
    out = set()
    for w in normalize(text).replace("'s ", " ").split():
        if len(w) >= 3 and w.isalpha() and w not in _PLAIN_WORDS:
            if w.endswith("s") and not w.endswith("ss"):
                w = w[:-1]
            out.add(w[:5])
    return out


def _best(cands, priorities):
    best, key = None, None
    for c in cands:
        k = (c.score, priorities.get(c.module, 0), c.module)
        if c.text and c.text.strip() and (best is None or k > key):
            best, key = c, k
    return best


def fits(reply, x, talk):
    """Whether the plain reply already answers "what about X": not a fallback, sure enough, and
    naming X and another content word of what the user has said (`talk`)."""
    if reply is None or reply.score < FITS or reply.module in _FALLBACKS:
        return False
    words = stems(reply.text)
    return bool(words & x) and bool(words & (talk - x))


class ConvAbout(object):
    name = "conv_about"
    keywords = ("about",)
    priority = 0

    def __init__(self):
        self._busy = False

    def _run(self, turn, ctx, priorities):
        # Same draws as a fresh pass over the turn; the Bot's own rng is left alone.
        sub = Context(ctx.seed, ctx.memory, ctx.history)
        out = []
        for m in router.modules_for(turn):
            if m.name in SKIP:
                continue
            priorities[m.name] = getattr(m, "priority", 0)
            for c in m.propose(turn, sub) or ():
                out.append(Candidate(c.text, c.score, c.module or m.name, c.note))
        return out

    def propose(self, turn, ctx):
        # Inside conv_coref's pass the message is already rewritten; nesting adds nothing.
        if not ctx.history or self._busy or _COREF._busy:
            return []
        fixed = about.resolve(turn.raw, ctx.history)
        if not fixed:
            found = about.second(turn.raw, ctx.history)
            return self._second(turn, ctx, *found) if found else []
        x = stems(" ".join(about.subject(turn.raw)))
        if not x:
            return []
        said = frozenset(r for _, r in ctx.history)
        talk = stems(turn.raw)
        for user, _ in ctx.history:
            talk |= stems(user or "")
        priorities = {}
        self._busy = True
        try:
            plain = _best(self._run(turn, ctx, priorities), priorities)
            if plain is not None and plain.text not in said and fits(plain, x, talk):
                return []
            found = self._run(make_turn(fixed), ctx, priorities)
        finally:
            self._busy = False
        # Beside a plain fallback, a fallback tip for the conversation's topic is still better
        # than asking for more ("sort one shelf at a time" for shoes after closet tips).
        topical = plain is None or plain.module in _FALLBACKS
        return [Candidate(c.text, min(CAP, c.score + BONUS), c.module, c.note)
                for c in found if c.text and c.text not in said
                and (stems(c.text) & x or topical and c.module in _FALLBACKS)]

    def _second(self, turn, ctx, fixed, x_words, follow):
        """"What about X? <a question of its own>" (task #849): the question is answered with X
        and the earlier context in it. Only answers naming X (or, for an X like "when I'm not
        home", the question's own new words) are offered, and a plain reply naming X and the
        question's other words stays."""
        x = stems(" ".join(x_words))
        q = stems(" ".join(follow))
        if x:
            need = x
        else:
            earlier = set()
            for user, _ in ctx.history:
                earlier |= stems(user or "")
            need = q - earlier
        if not need:
            return []
        said = frozenset(r for _, r in ctx.history)
        priorities = {}
        self._busy = True
        try:
            plain = _best(self._run(turn, ctx, priorities), priorities)
            if (plain is not None and plain.text not in said and plain.score >= FITS
                    and plain.module not in _FALLBACKS):
                words = stems(plain.text)
                if words & x and words & (q - x):
                    return []
            found = self._run(make_turn(fixed), ctx, priorities)
        finally:
            self._busy = False
        topical = plain is None or plain.module in _FALLBACKS
        return [Candidate(c.text, min(CAP, c.score + BONUS), c.module, c.note)
                for c in found if c.text and c.text not in said
                and (stems(c.text) & need or topical and c.module in _FALLBACKS)]


MODULE = ConvAbout()
