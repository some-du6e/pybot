"""Follow-ups that lean on the conversation: answer them with the earlier turn as context.

"Which one is the biggest?", "Are any of those free?" or "What about for women?" name no
topic of their own, so on their own they get the bare fallback, or a fallback tip from
whatever area one stray word points to ("Do you think he has separation anxiety?" after a
barking dog got stress tips for people). The conversation module (pybot/modules/
conversation.py) calls `propose` on every turn after the first. It matches the message again
with the earlier user messages in front of it, the way a single message carries its context
("My dog barks when I leave. Is it separation anxiety?"), with every earlier user message in
front from the third turn on: asks.py keeps the new ask as the
focus and resolves "that" / "those" to the earlier subject, and the knowledge module ranks
entries that match the new ask first.

The contextual reply replaces the plain one only when the plain one knows nothing of the
conversation: the bare fallback, a fallback tip from an area no earlier reply came from, or a
confident answer from a new area that shares fewer words with the message and the
conversation than the contextual reply ("Which brands are the most reliable?" after a laptop
question got car brands). Answers in the conversation's area keep their place, so
self-contained follow-ups ("Is it safe to take melatonin every night?") are answered as
before. A contextual reply that repeats an earlier reply (same text or same entry) or is
itself a generic fallback is never used. Statements and thanks are left alone. First turns
never get here, so single-message replies do not change.
"""

from ..core import arbiter, router
from ..core.types import Candidate, Context
from ..modules.follow_up import family
from ..understanding.focus import vague
from ..understanding.normalize import make_turn, normalize

_KEY = "followup.picked"   # memory: {turn index: (text, module, note, areas)} of replies so far
RECENT = 3   # earlier turns a follow-up looks back on; keeps every turn's cost flat in long chats
_FALLBACKS = ("fallback", "core.fallback")
# Module names and id heads that say nothing about the area of a reply.
_PLAIN = frozenset(("", "knowledge", "fallback", "core.fallback", "examples", "glossary"))
SCORE = 1.0   # a contextual reply that replaces the plain one must win the arbiter
# Non-empty while this layer ranks. Modules that run every other module (relayed_ask) call this
# layer again from inside its own ranking; a nested call returns nothing, so the work stays flat.
_busy = []


def _content(text):
    """Plural-blind content words: what a reply or message is about."""
    return {w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w
            for w in normalize(text).split() if len(w) > 2 and not vague((w,))}


def areas(c):
    """The areas a reply belongs to: its module and the area of its entry or topic id."""
    out = {c.module}
    if c.note:
        out.add(family(c.note))
    return frozenset(out - _PLAIN)


def bare(c):
    return c.module in _FALLBACKS and not c.note


def _generic(c):
    return c.module in _FALLBACKS and (not c.note or c.note.endswith(".general"))


def rank(turn, ctx, skip):
    """Every other module's candidates for a turn, best first, in the arbiter's order. The
    modules get a fresh Context with the turn's seed, so they draw what they drew for the
    Bot, and the Bot's own rng is left as it was."""
    sub = Context(ctx.seed, ctx.memory, ctx.history)
    found, priorities = [], {}
    for m in router.modules_for(turn):
        if m.name == skip:
            continue
        priorities[m.name] = getattr(m, "priority", 0)
        for c in m.propose(turn, sub) or ():
            if not c.module:
                c.module = m.name
            if c.text and c.text.strip():
                found.append(c)
    found.sort(key=lambda c: (c.score, priorities.get(c.module, 0), c.module), reverse=True)
    return found


def _picked(ctx, skip):
    """(text, module, note, areas) of the last RECENT replies. One this layer gave was recorded
    when it was given; any other is found again by replaying that turn with its own seed."""
    store = ctx.memory.setdefault(_KEY, {})
    n = len(ctx.history)
    out = []
    for k in range(max(0, n - RECENT), n):
        user, reply = ctx.history[k]
        got = store.get(k)
        if got is None or got[0] != reply:
            past = Context(ctx.seed - (n - k), ctx.memory, ctx.history[:k])
            c = next((c for c in rank(make_turn(user or ""), past, skip) if c.text == reply), None)
            got = (reply, c.module, c.note, areas(c)) if c else (reply, "", "", frozenset())
            store[k] = got
        out.append(got)
    return out


def context_text(history):
    """What the follow-up leans on: the earlier user messages (the last RECENT), in order. The
    first one usually sets the topic ("I'm going to a wedding in a black suit"), so a third turn
    ("And what about cufflinks?") still reads as part of it after a second turn on another
    aspect."""
    return " ".join(u or "" for u, _ in history[-RECENT:])


def _contextual(text, ctx, picked, skip):
    """The best reply to the message read after the earlier user message, skipping replies
    already given (same text or same entry) and generic fallbacks; None if there is none."""
    said = {p[0] for p in picked}
    ids = {(p[1], p[2]) for p in picked if p[2]}
    for c in rank(make_turn(context_text(ctx.history) + " " + text), ctx, skip):
        if c.text in said or (c.module, c.note) in ids or _generic(c):
            continue
        return c
    return None


def _talk(history):
    """The content words of the last RECENT turns, said by the user and by us."""
    talk = set()
    for u, r in history[-RECENT:]:
        talk |= _content(u or "") | _content(r)
    return talk


def _strays(best, alt, text, history, seen):
    """Whether a confident reply from a new area misses the conversation: the contextual reply
    takes up at least as many words of the new message and more words of the message and the
    conversation together, and it stays in the conversation (its area, or two of its words)."""
    talk = _talk(history)
    ask = _content(text)
    mine, theirs = _content(best.text), _content(alt.text)
    if len(theirs & ask) < len(mine & ask):
        return False
    if len(theirs & ask) + len(theirs & talk) <= len(mine & ask) + len(mine & talk):
        return False
    return bool(areas(alt) & seen) or len(theirs & talk) >= 2


def choose(turn, ctx, skip):
    """(reply, contextual): the contextual reply and True when the plain best for this
    follow-up ignores the conversation, else the plain best (None if there is none) and False."""
    best = next(iter(rank(turn, ctx, skip)), None)
    picked = _picked(ctx, skip)
    seen = frozenset().union(*[p[3] for p in picked])
    if best is not None and not bare(best):
        mine = areas(best)
        if not seen or not mine or mine & seen:
            return best, False
    alt = _contextual(turn.raw, ctx, picked, skip)
    if alt is None:
        return best, False
    if best is None or bare(best):
        # An answer on the conversation's topic beats "could you tell me more?"; one that shares
        # no word with anything said (tall-clothing tips in a number-pattern chat) does not.
        if _content(alt.text) & (_talk(ctx.history) | _content(turn.raw)):
            return alt, True
        return best, False
    if best.module in _FALLBACKS:
        # A fallback tip from a new area gives way to a reply in the conversation's area only.
        return (alt, True) if areas(alt) & seen else (best, False)
    return (alt, True) if _strays(best, alt, turn.raw, ctx.history, seen) else (best, False)


def propose(turn, ctx, skip):
    """The conversation module's candidates: [] on first turns, statements and thanks, and
    whenever the plain reply already fits the conversation. The reply this turn will get is
    recorded either way, so later turns need not replay it."""
    if not ctx.history or _busy or not (turn.question or turn.qtype != "statement"):
        return []
    _busy.append(1)
    try:
        c, contextual = choose(turn, ctx, skip)
    finally:
        _busy.pop()
    if c is not None:
        ctx.memory.setdefault(_KEY, {})[len(ctx.history)] = (c.text, c.module, c.note, areas(c))
    if not contextual:
        return []
    return [Candidate(c.text, SCORE, skip, c.note)]
