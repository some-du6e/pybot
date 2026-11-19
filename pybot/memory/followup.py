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

import re

from ..core import arbiter, router
from ..core.types import Candidate, Context
from ..modules import glossary
from ..modules.follow_up import family
from ..understanding.coref import _ACK_WORDS
from ..understanding.focus import vague
from ..understanding.normalize import make_turn, normalize
from . import more

_KEY = "followup.picked"   # memory: {turn index: (text, module, note, areas)} of replies so far
RECENT = 3   # earlier turns a follow-up looks back on; keeps every turn's cost flat in long chats
_FALLBACKS = ("fallback", "core.fallback")
# Modules that wrap, restate or rank other answers, or answer in every area: their names say
# nothing about a reply's area, so it comes from the id the reply carries. Wrappers put the id
# behind the module they wrapped ("no_repeat|work.balance"), glossary ids end in the term.
# quantity_followup quotes a clause of an earlier reply, user_facts answers from what the user
# said and thing_figures gives a figure about the thing the last turn named, so all three are in
# the conversation's area already.
_PLAIN = frozenset(("", "knowledge", "fallback", "core.fallback", "examples", "glossary", "no_repeat",
                    "relayed_ask", "restate", "conversation", "conv_about", "conv_coref", "compare",
                    "verdicts", "popular", "enough", "records", "trends", "live", "stages", "generic",
                    "quantity_followup", "user_facts", "thing_figures", "pick_one"))
# The areas family() gives the knowledge id heads ("technology" -> "tech", "sports" -> "fitness").
_AREAS = frozenset(("tech", "food", "edu", "shop", "ent", "travel", "health", "fitness", "home", "pets",
                    "work", "fashion", "family", "music", "weather"))
# Subjects that belong to an area: first words of module names (laptop_brands, pet_species,
# cook_items, devices) and id heads (camera, computers, body, space) that family() keeps as they are.
_SUBJECTS = {"laptop": "tech", "computer": "tech", "device": "tech", "phone": "tech", "camera": "tech",
             "wearable": "tech", "smart": "tech", "screen": "tech", "gaming": "tech", "audio": "tech",
             "online": "tech", "power": "tech", "cook": "food", "meal": "food", "trip": "travel",
             "transit": "travel", "pet": "pets", "cat": "pets", "dog": "pets", "bedtime": "health",
             "sport": "fitness", "photo": "home", "painting": "home", "venue": "ent", "earth": "edu",
             "sci": "edu", "science": "edu", "space": "edu", "math": "edu", "hist": "edu", "lang": "edu",
             "animal": "edu", "body": "edu", "life": "edu", "people": "edu", "first": "edu",
             "planet": "edu", "env": "edu", "civic": "edu", "plant": "edu", "culture": "edu"}
# A definition belongs to the areas of the glossary table that holds its term (pybot/glossary/
# <table>.py). Tables not listed take the area of their name's first word ("sports_hockey" ->
# "fitness", "family_kin" -> "family"); these are the ones whose names do not say it, or that mix
# areas (home_life holds household objects, relatives, pets and clothes).
_TABLE_AREAS = {
    "abbreviations": ("edu",), "body_health": ("health", "edu"), "causes_body": ("health", "edu"),
    "causes_earth": ("edu", "weather"), "causes_made": ("edu",), "causes_why": ("edu",),
    "climate_kinds": ("edu", "weather"), "communication_community": ("edu", "tech"),
    "community_helpers": ("edu", "work"), "culture_media": ("ent", "music", "home", "fitness", "weather"),
    "digital_life": ("tech",), "earth_space": ("edu", "weather"), "environment": ("edu",),
    "everyday_objects": ("home", "edu", "food"), "everyday_objects_more": ("home", "edu", "food"),
    "everyday_tools": ("home",), "foreign_phrases": ("edu", "travel"), "gym_terms": ("fitness",),
    "home_life": ("home", "family", "pets", "fashion", "shop"), "idioms": ("edu",), "jobs": ("work",),
    "language": ("edu",), "language_arts": ("edu",), "language_learning": ("edu",),
    "lifestyle": ("home", "family", "shop", "travel", "food"), "music_arts": ("music", "ent", "home"),
    "number_names": ("edu",), "physical_science": ("edu",), "physics_more": ("edu",),
    "society_arts": ("edu", "home"), "sound_hearing": ("edu",), "study_work": ("edu", "work", "shop"),
    "time_seasons": ("edu", "weather"), "travel_culture": ("travel", "edu"),
    "weather_climate": ("weather", "edu"), "wellbeing": ("health", "fitness"), "word_compounds": ("edu",),
}
# The terms a glossary note names: "glossary.def:mimicry", a wrapper's "glossary|glossary.it:radar",
# compare's pairs "glossary:fable|myth".
_GLOSSARY_NOTE = re.compile(r"(?:^|\|)glossary(?:\.\w+)?:(.+)$")
SCORE = 1.0   # a contextual reply that replaces the plain one must win the arbiter
SHARP = 0.6   # the least score of a contextual answer that replaces a fallback tip of its area
# Non-empty while this layer ranks. Modules that run every other module (relayed_ask) call this
# layer again from inside its own ranking; a nested call returns nothing, so the work stays flat.
_busy = []


def _stem(w):
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w


def _content(text):
    """Plural-blind content words: what a reply or message is about."""
    return {_stem(w) for w in normalize(text).split() if len(w) > 2 and not vague((w,))}


def _area(word):
    """The area a subject word belongs to ("technology", "laptop" -> "tech"), or ""."""
    one = word[:-1] if len(word) > 3 and word.endswith("s") and not word.endswith("ss") else word
    area = _SUBJECTS.get(one) or family(word)
    return area if area in _AREAS else ""


def _glossary_areas(note):
    """The areas of the glossary tables that hold the terms a note names, or None when the note
    is not a glossary one."""
    m = _GLOSSARY_NOTE.search(note)
    if not m:
        return None
    out = set()
    for term in m.group(1).split("|"):
        for table in glossary.MODULE.tables(term):
            out.update(_TABLE_AREAS.get(table) or (_area(table.split("_")[0]),))
    return out


def areas(c):
    """The areas a reply belongs to: its module and the area of its entry or topic id, each with
    the area its subject belongs to, so a laptop_brands reply and a technology.laptops entry
    share "tech", and two replies a wrapper (no_repeat) gave share nothing for that alone. A
    definition takes the areas of its glossary table, so a follow-up to "What is mimicry?" is
    read as part of a science chat."""
    raw = c.note or ""
    out = _glossary_areas(raw) if "glossary" in raw else None
    if out is None:
        out = set()
        note = raw.split("|")[-1].split(":")[0]
        if note:
            out.add(family(note))
            out.add(_area(note.split(".", 1)[0].split("_")[0]))
    if c.module not in _PLAIN:
        out.add(c.module)
        out.add(_area(c.module.split("_")[0]))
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


# Words that react to the last reply ("That sounds great, I'll try that"), not part of the ask.
_REACT = frozenset(_stem(w) for w in _ACK_WORDS)
# Area and kind labels in entry ids: "school.history.rosetta_stone" is about the Rosetta Stone.
_LABELS = frozenset("""
    school health home tech technology food cooking meals travel transport work pets fitness
    sports shopping shop money family fashion entertainment ent weather sleep hobbies hobby music
    education edu geo history science general def glossary tip examples
""".split())


def _about(c):
    """What a reply is about: the content words of its text and of its entry or topic id
    ("smart_lighting.popular" is about smart lighting where its text only names brands)."""
    words = _content(c.text)
    if c.note:
        words |= _content(c.note) - _LABELS
    return words


def _drops_new(best, alt, text, history):
    """Whether the contextual reply drops what the new message adds: the plain reply covers
    more of its new words (ones the conversation has not used, reactions aside) than the
    contextual one, which then answers the earlier messages instead ("I'll try drawing. Any
    tips for a beginner?" after lunch-break ideas got more lunch-break ideas)."""
    new = _content(text) - _talk(history) - _REACT
    return bool(new) and len(_about(best) & new) > len(_about(alt) & new)


def _strays(best, alt, text, history, seen):
    """Whether a confident reply from a new area misses the conversation: the contextual reply
    keeps the new message's own subject, takes up at least as many words of the new message
    and more words of the message and the conversation together, and it stays in the
    conversation (its area, or two of its words)."""
    if _drops_new(best, alt, text, history):
        return False
    talk = _talk(history)
    ask = _content(text)
    mine, theirs = _content(best.text), _content(alt.text)
    if len(theirs & ask) < len(mine & ask):
        return False
    if len(theirs & ask) + len(theirs & talk) <= len(mine & ask) + len(mine & talk):
        return False
    return bool(areas(alt) & seen) or len(theirs & talk) >= 2


def _sharper(tip, alt, text, area):
    """Whether the contextual reply beats a fallback tip: a confident answer that takes up more
    words of the message than the tip ("Which wax works best?" after a ski chat gets the ski-wax
    answer, not general sports tips) and, unless `area` is None, shares one of those areas."""
    if alt is None or alt.module in _FALLBACKS or alt.score < SHARP or alt.text == tip.text:
        return False
    if area is not None and not areas(alt) & area:
        return False
    ask = _content(text)
    return len(_content(alt.text) & ask) > len(_content(tip.text) & ask)


def choose(turn, ctx, skip):
    """(reply, contextual): the contextual reply and True when the plain best for this
    follow-up ignores the conversation, else the plain best (None if there is none) and False."""
    plain = rank(turn, ctx, skip)
    best = next(iter(plain), None)
    picked = _picked(ctx, skip)
    seen = frozenset().union(*[p[3] for p in picked])
    # "Any other ideas?": something the user has not read yet, when there is one (memory/more.py).
    alt = more.pick(turn, ctx, plain, picked, seen, lambda t: rank(t, ctx, skip), areas, context_text(ctx.history))
    if alt is not None:
        return alt, True
    if best is not None and not bare(best):
        mine = areas(best)
        if not seen or not mine:
            return best, False
        if mine & seen:
            if best.module not in _FALLBACKS:
                return best, False
            alt = _contextual(turn.raw, ctx, picked, skip)
            return (alt, True) if _sharper(best, alt, turn.raw, mine & seen) else (best, False)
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
        # A fallback tip from a new area gives way to a reply in the conversation's area, or to a
        # confident answer from any area that takes up more of the message and some of the talk.
        if areas(alt) & seen:
            return alt, True
        sharp = _sharper(best, alt, turn.raw, None) and _content(alt.text) & _talk(ctx.history)
        return (alt, True) if sharp else (best, False)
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
