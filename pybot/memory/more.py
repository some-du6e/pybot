"""Asks for more in a conversation: "Any other ideas?", "What else can I do to stay safe?", "Is
there anything else I should consider?", "Are there other options besides those?".

The user wants something new on the topic in play, and the judge sees the earlier replies, so
the first answer again, or another entry that lists the same things in other words, loses. The
follow-up layer (followup.py) asks `pick` for the reply on such a turn. Its candidates, best
first: the plain ranking of the ask, then the ranking of the ask read after the earlier user
messages, then the knowledge entries that match that reading below its best (the knowledge
module answers with one entry, the one usually given already). The first that is new and stays
in the conversation's areas wins:

- new: not an earlier reply, not an earlier reply's entry, and not mostly the content words of
  one earlier reply (SHARE);
- in the areas of the earlier replies (followup.areas), so a stray word of the ask ("bring",
  "shirts") does not pull in another area;
- not a bare fallback or an area default (ids ending in ".general");
- when the ask names its own subject ("any other ways to support her dental health?", "other
  celebrities with fashion lines?"), naming it in its text or id: a fresh tip on another side of
  the topic answers "anything else?", not that.

A plain reply that is new is left to the layer, even from another area: "What are some other
ways to prioritize family time?" after work-life tips is answered by the family entry.

When nothing is new, `pick` returns None and the layer goes on as before: a near-repeat still
says more than "Could you tell me more?". First turns never get here.

Most advice topics have one entry, already used by the first answer, so the best new reply is
the "more" text of an earlier reply (latest first): a second answer on the same topic with other
items. The more texts are keyed by the note of the reply they follow (a knowledge entry id, a
fallback topic id, an examples row id...): MORE tables in pybot/knowledge/more/, or a "more"
field on a knowledge entry. A more text comes before the rankings and also replaces a fallback
tip the plain ranking would give. When the rankings land on a fallback topic whose tip repeats
some of what was said, that topic's own more text answers instead (_second, #917): after a
specific first answer, the topic tip is mostly its basics again.
"""

import re

from ..core import registry
from ..core.types import Candidate, Context
from ..modules.knowledge import MODULE as _KB
from ..understanding.common_words import COMMON
from ..understanding.normalize import make_turn, normalize

SHARE = 0.5   # a reply with this share of its content words in one earlier reply repeats it
RUNNERS = 6   # knowledge entries, best first, that a contextual reading may offer
BASICS = 0.12   # share of a topic tip's content words in the earlier replies: its basics were given
KIN = 2       # content words a more text from the same area must share with the user's messages

# On the normalized message (lowercase, contractions expanded).
_MORE = re.compile(
    r"\b(?:what|anything|something) else\b"
    r"|\bany ?(?:other|others|more)\b(?! questions?\b)"
    r"|\b(?:other|more|additional|further|extra) (?:ideas?|suggestions?|tips?|options?|ways?"
    r"|recommendations?|advice|methods?|techniques?|strategies|alternatives?|choices?|activities|things?"
    r"|steps?|precautions?|exercises?|foods?|places?|ones?)\b"
    r"|\banother (?:idea|suggestion|tip|option|way|recommendation|method)\b"
    r"|\bother than (?:that|this|those|these|them)\b|\bbesides (?:that|this|those|these|them)\b")
# Not an ask for more: "nothing else, thanks", "no other questions", "I don't need anything else",
# or moving on ("can we talk about something else?").
_DONE = re.compile(r"\b(?:nothing|no) (?:else|more|other)\b|\bnot (?:\w+ ){0,3}(?:anything|something) else\b"
                   r"|\b(?:more|other) questions?\b|\bthat is (?:all|it)\b"
                   # "One more thing - how often should I rest?" brings a new question
                   r"|\b(?:one|just) (?:more|last) thing\b|\banother (?:thing|question)\b"
                   r"|\b(?:talk about|change the subject|switch to|move on to) (?:\w+ )?(?:something|anything) else\b")
# Words that say little about what a reply covers.
_STOP = frozenset("""
    about also always another around because before being both cannot could each even every first
    from good great have help into just keep know like make many more most much need only other
    over really should some such sure than that their them then there these they thing things this
    those through very want well were what when where which while will with would your
""".split()) | COMMON
_FALLBACKS = ("fallback", "core.fallback")
# Words of an ask's subject that frame the ask rather than name what it is about, in the
# plural-blind form _content gives ("ways" -> "way").
_FRAME = frozenset(w[:-1] if w.endswith("s") and not w.endswith("ss") else w for w in """
    else anything something other others more another ways tips ideas suggestions options methods
    techniques strategies alternatives choices recommendations advice consider considering know
    aware bring pack take taking keep stay make things try look after care help handle deal manage
    support improve improving prevent avoid protect maintain share general suggest recommend give tell
""".split())


_TABLE = {}   # note -> more texts, filled once by warm()
_TOPICS = set()   # fallback topic ids (pybot/topics), filled by warm()


def _texts(value):
    return [value] if isinstance(value, str) else [t for t in value if isinstance(t, str)]


def warm():
    """Collect the more texts: MORE = {note: text or [texts]} in pybot/knowledge/more/, then the
    "more" field of knowledge entries."""
    if _TABLE:
        return
    table = {"": []}   # never empty once loaded
    for mod in registry.data_modules("pybot.knowledge.more"):
        for note, value in sorted(getattr(mod, "MORE", {}).items()):
            table.setdefault(note, []).extend(_texts(value))
    for e in registry.knowledge_entries():
        if e.get("more") and e.get("id"):
            table.setdefault(e["id"], []).extend(_texts(e["more"]))
    for mod in registry.data_modules("pybot.topics"):
        _TOPICS.update(t["id"] for t in getattr(mod, "TOPICS", ()) if t.get("id"))
    _TABLE.update(table)


def more_texts(note):
    """The more texts that follow a reply with this note ("module|id" wrappers count as the id)."""
    warm()
    return _TABLE.get((note or "").split("|")[-1], ()) if note else ()


def wants_more(turn):
    """Whether the message asks for more of what the conversation is about."""
    text = turn.text
    return bool(_MORE.search(text)) and not _DONE.search(text)


def _content(text):
    out = set()
    for w in normalize(text).split():
        if len(w) > 3 and w.isalpha() and w not in _STOP:
            out.add(w[:-1] if w.endswith("s") and not w.endswith("ss") else w)
    return out


def repeats(text, said):
    """Whether a reply is mostly one of the earlier replies (`said`) in other words."""
    words = _content(text)
    if not words:
        return False
    return any(len(words & _content(s)) >= SHARE * len(words) for s in said)


def _prefix(w):
    """What a word of the ask must start a reply's word with: "save" takes "savings"."""
    return w[:5] if len(w) > 5 else (w[:-1] if w.endswith("e") else w)


def subject(turn):
    """Prefixes of the content words of the ask's own subject ("ways to support her dental health"
    -> dental, health), empty for "any other ideas?"."""
    return frozenset(_prefix(w) for w in _content(turn.subject or "") if w not in _FRAME)


def names(c, want):
    """Whether a reply names the ask's subject (`want`, from subject()) in its text or id."""
    if not want:
        return True
    words = _content(c.text) | _content(" ".join((c.note or "").split(".")[1:]).replace("_", " "))
    return any(w.startswith(p) for p in want for w in words)


def _runners(turn, ctx, used):
    """Candidates for the knowledge entries that match `turn`, best first, not used yet: the
    module itself offers only its best, usually the entry given already. They draw from a Context
    of their own, so the layer's other rankings keep their draws."""
    ranked = getattr(_KB, "ranked", None)   # Knowledge.ranked (#842); without it, no runner-ups
    if ranked is None:
        return []
    sub = Context(ctx.seed + 7, ctx.memory, ctx.history)
    out = []
    for key, e in ranked(turn)[:RUNNERS]:
        if key[0] and e.id not in used:
            c = _KB.answer(e, key[1], turn, sub)
            if c.text and c.text.strip():
                out.append(c)
    return out


def asked(turn):
    """Prefixes of the content words of the sentence that asks for more, frame words aside:
    "Are there any other tips for appliance shopping in general?" -> appli, shopp."""
    for part in reversed(re.split(r"(?<=[.!?])\s+", turn.raw or "")):
        if _MORE.search(normalize(part)):
            return frozenset(_prefix(w) for w in _content(part) if w not in _FRAME)
    return frozenset()


def _extra(turn, picked, said, want, context):
    """(own, kin): the first more text of the earlier replies, latest first, that is new and names
    the ask's subject, as a reply from the same module and note, else None and the best more text
    from their areas (_kin), or None. When the ask has words of its own, the earlier user messages
    or the text must have one: after energy tips, "any other tips for appliance shopping?" is a
    new topic, not more of the last answer."""
    own = asked(turn)
    talk = _content(context)

    def fits(c):
        if c.text in said or repeats(c.text, said) or not names(c, want):
            return False
        return not own or any(w.startswith(p) for p in own for w in talk | _content(c.text))

    for text, module, note, _ in reversed(picked):
        for more in more_texts(note) or more_texts(_parent_topic(note)):
            c = Candidate(more, 0.9, module or "knowledge", note)
            if fits(c):
                return c, None
    return None, _kin(picked, talk, fits)


def _parent_topic(note):
    """The fallback topic a reply's note sits under ("home.pests.ants" -> "home.pests",
    "sports.hockey.high_sticking" -> "sports.hockey"), or "": an entry on one aspect of a topic
    takes the topic's more text when it has none of its own (#917)."""
    warm()
    parts = (note or "").split("|")[-1].split(":")[0].split(".")
    for k in range(len(parts) - 1, 1, -1):
        key = ".".join(parts[:k])
        if key in _TOPICS:
            return key
    return ""


def _area_of(note):
    key = (note or "").split("|")[-1].split(":")[0]
    return key.split(".")[0] if "." in key else ""


def _kin(picked, talk, fits):
    """When no earlier reply has a more text of its own: the more text from the area of an
    earlier reply's note (sleep.*, home.*) that shares the most content words, at least KIN, with
    the earlier user messages, so a sleep chat about night waking gets more sleep tips, not
    nap tips."""
    warm()
    areas = {_area_of(p[2]) for p in picked} - {""}
    best, most = None, KIN - 1
    for key in sorted(_TABLE):
        if _area_of(key) not in areas:
            continue
        for more in _TABLE[key]:
            n = len(_content(more) & talk)
            if n > most:
                c = Candidate(more, 0.9, "knowledge", key)
                if fits(c):
                    best, most = c, n
    return best


def pick(turn, ctx, plain, picked, seen, rank, areas, context):
    """The new reply for an ask for more, or None. `plain` is the plain ranking (best first),
    `picked` the (text, module, note, areas) of the earlier replies, `seen` their areas, `rank`
    and `areas` followup's ranking and area functions, and `context` the earlier user messages."""
    if not seen or not wants_more(turn):
        return None
    said = [p[0] for p in picked]
    ids = {(p[1], p[2]) for p in picked if p[2]}
    used = {p[2] for p in picked if p[2]}

    def unused(c):
        if c.text in said or (c.module, c.note) in ids or c.note in used:
            return False
        return not (c.module in _FALLBACKS and (not c.note or c.note.endswith(".general")))

    def fresh(c):
        return unused(c) and not repeats(c.text, said)

    want = subject(turn)
    extra, kin = _extra(turn, picked, said, want, context)
    top = plain[0] if plain else None
    # A bare ask ("Any other ideas?") wants more of the last answer: its more text beats a reply
    # the ranking guessed from a word of the conversation ("ants in the kitchen" -> kitchen upgrades).
    mine = extra is not None and not want and not asked(turn) and extra.note == picked[-1][2]
    if top is not None and fresh(top) and (areas(top) & seen or want) and not mine and not ((extra or kin) and top.module in _FALLBACKS):
        return _second(top, said, want)   # None: the plain reply adds something, the layer decides
    if extra is not None:
        return extra
    whole = make_turn(context + " " + turn.raw)
    other = None
    for c in rank(whole) + _runners(whole, ctx, used):
        if not unused(c):
            continue
        if names(c, want) and fresh(c) and areas(c) & seen:
            # A topic ranked above this one whose tip repeats is still the topic in play: its
            # more text beats a fresh reply the ranking only reached through a stray word ("ants
            # in the kitchen" -> kitchen upgrades after the pest answer).
            return other or _second(c, said, want) or c
        if other is None:
            # A fallback topic whose tip repeats what was said, even under another area's label
            # (travel.jet_lag after sleep tips for flights, fashion.interview after a work entry
            # on interview clothes), is the topic in play: the layer would give that tip, the
            # basics again, and its more text names other items. The tip need not name the ask's
            # subject when the more text does ("other terms?" after a food-chain answer).
            other = _second(c, said, want)
    return other or kin


def _second(c, said, want):
    """The more text of a fallback topic the rankings found (bare, or wrapped by another module
    under the topic id), or None. A topic tip is the topic's basic advice, which the specific first
    answer has often given in other words ("start with a sketchbook" after a drawing entry): when
    the tip shares BASICS of its words with the earlier replies, its more text names other items."""
    if c.module not in _FALLBACKS and (c.note or "").split("|")[-1] not in _TOPICS:
        return None   # other modules keep their own answer, which a more text would skip
    words = _content(c.text)
    if not words or len(words & _content(" ".join(said))) < BASICS * len(words):
        return None   # a tip on a side the earlier replies left out is new to the user: keep it
    for more in more_texts(c.note):
        m = Candidate(more, c.score, c.module, c.note)
        if more not in said and not repeats(more, said) and names(m, want):
            return m
    return None
