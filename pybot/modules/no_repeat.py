"""Second questions on the same topic get a fresh reply, not the first answer again.

After "What are good materials for curtains?" comes "Any colors you'd recommend?"; after an
answer on yoga for stress comes "Which type of yoga is best for that?". The best plain reply to
the second question is often the first answer again, word for word or the same knowledge entry
in other words, because the message names the same topic and nothing narrower matches. A reply
the user has just read answers nothing new.

On every turn after the first this module ranks the other modules' candidates the way the
arbiter does. When the winner repeats an earlier reply of the conversation (same text, or same
module and entry), it proposes the best candidate that is new and stays on the topic, just above
the repeat's score: one from the repeated reply's area (follow_up.family) or one that shares two
content words with what the user has said, and in either case a content word of the new
question. Bare fallbacks ("Could you tell me more?") and area defaults (ids ending in
".general") never replace a repeat.

First turns return at once, so single messages never change. Statements and thanks are left
alone. Modules that rank every module themselves (conversation layers) are not re-run here, and
a call from inside another layer's ranking returns nothing, so the layers never nest.
"""

from ..core import router
from ..core.types import Candidate, Context
from ..understanding.common_words import COMMON
from ..understanding.normalize import make_turn, normalize
from .follow_up import family

NAME = "no_repeat"
_KEY = NAME + ".seen"   # memory: {turn index: {candidate text: (module, note)}}
# Conversation layers that rank every module themselves: running them inside this ranking
# would nest one full ranking in another.
_LAYERS = frozenset((NAME, "conversation", "more_asks", "user_facts"))
_FALLBACKS = frozenset(("fallback", "core.fallback"))
# Module names and id parts that say nothing about what a reply is about.
_PLAIN = frozenset(("", "knowledge", "fallback", "core", "examples", "glossary", "compare", "general"))
STEP = 0.001   # how far above the repeat a fresh reply is proposed

_busy = []      # non-empty while this module ranks, so a nested call returns nothing


def _content(text):
    """Content words of a message or reply, plural-blind."""
    out = set()
    for w in normalize(text).split():
        if len(w) > 3 and w not in COMMON and w.isalpha():
            out.add(w[:-1] if w.endswith("s") and not w.endswith("ss") else w)
    return out


def rank(turn, ctx):
    """Every other module's non-empty candidates for the turn, best first in the arbiter's order
    (score, then module priority, then name). The modules share one Context seeded like the
    Bot's, in the router's order, so they draw what they drew for the Bot."""
    sub = Context(ctx.seed, ctx.memory, ctx.history)
    found = []
    for m in router.modules_for(turn):
        if m.name in _LAYERS:
            continue
        prio = getattr(m, "priority", 0)
        for c in m.propose(turn, sub) or ():
            if not c.module:
                c.module = m.name
            if c.text and c.text.strip():
                found.append((c.score, prio, c.module, c))
    found.sort(key=lambda x: x[:3], reverse=True)
    return [x[3] for x in found]


def _key(c):
    return (c.module, c.note) if c.note else None


def _area(c):
    """The area of a reply: the area of its entry or topic id, else its module."""
    return family(c.note) if c.note else c.module


def on_topic(alt, top, talk, ask):
    """Whether a fresh candidate fits the conversation and the new question: it comes from the
    area of the reply it replaces or shares two content words with the user's messages (`talk`),
    and it shares a content word with the new message (`ask`), so a tip about another side of
    the area ("buses are safe" after subway art) does not replace the repeat."""
    words = _content(alt.text)
    if not words & ask:
        return False
    return (_area(alt) == _area(top) and _area(top) not in _PLAIN) or len(words & talk) >= 2


def fresh(ranked, said, keys, talk, ask):
    """The candidate that replaces a repeating winner, or None. `ranked` is best first, `said`
    the earlier reply texts, `keys` their (module, note) pairs, `talk` the content words of the
    user's messages so far and `ask` those of the new message."""
    if not ranked:
        return None
    top = ranked[0]
    if top.text not in said and _key(top) not in keys:
        return None
    for c in ranked[1:]:
        if c.text in said or (_key(c) is not None and _key(c) in keys):
            continue
        if c.module in _FALLBACKS and (not c.note or c.note.endswith(".general")):
            continue
        if c.note and c.note.endswith(".general"):
            continue
        if on_topic(c, top, talk, ask):
            return c
    return None


def _seen(ctx):
    """{turn index: {text: (module, note)}} for every earlier turn. A turn this module ranked
    was stored then; the first turn (which it never ranks) is replayed once with its own seed."""
    store = ctx.memory.setdefault(_KEY, {})
    n = len(ctx.history)
    for k, (user, _reply) in enumerate(ctx.history):
        if k not in store:
            past = Context(ctx.seed - (n - k), {}, ctx.history[:k])
            store[k] = {c.text: _key(c) for c in rank(make_turn(user or ""), past)}
    return store


class NoRepeat(object):
    name = NAME
    always = True   # a second question names no keyword of its own
    priority = 0

    def propose(self, turn, ctx):
        if not ctx.history or _busy or not turn.question:
            return []
        _busy.append(1)
        try:
            ranked = rank(turn, ctx)
            store = _seen(ctx)
            # Merged, not replaced: another layer may rank this turn again with its context in
            # front, and the reply the user gets can come from either ranking.
            store.setdefault(len(ctx.history), {}).update((c.text, _key(c)) for c in ranked)
        finally:
            _busy.pop()
        ask = _content(turn.raw)
        said, keys, talk = set(), set(), set(ask)
        for k, (user, reply) in enumerate(ctx.history):
            said.add(reply)
            got = store.get(k, {}).get(reply)
            if got:
                keys.add(got)
            talk |= _content(user or "")
        c = fresh(ranked, said, keys, talk, ask)
        if c is None:
            return []
        return [Candidate(c.text, min(0.99, ranked[0].score + STEP), self.name, c.note)]


MODULE = NoRepeat()
