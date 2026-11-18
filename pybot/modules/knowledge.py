"""Answer from knowledge entries (pybot/knowledge/**/*.py, ENTRIES lists).

Entry format (see SWARM.md for guidance):

    {"id": "pets.dogs.potty_training",                 # unique, dotted
     "any": ["potty train*", "house train*", "housebreak*"],   # at least one must match
     "also": [["dog", "dogs", "puppy", "puppies"]],    # optional; each group needs one match
     "not": ["cat", "cats"],                           # optional; none may match
     "focus": [["potty", "pee*", "accident*", "train*"]],  # optional; groups the ask must match
     "answers": ["Take your puppy out first thing in the morning...", "..."],  # variants
     "ask": "How old is your puppy?",                  # optional follow-up; "" for none
     "not_qtypes": ["ideas"],                          # optional; kinds of ask it skips
     "weight": 0.0}                                    # optional, -0.2 .. +0.2

"qtypes" (the kinds of ask the entry answers) and "not_qtypes" (the kinds it skips) take
Turn.qtype values and the derived kinds of understanding/ask_kinds.py, such as "ideas" for asks
that want options: a method answer keeps off them with "not_qtypes": ["ideas"]. They test the
ask, where a `not` word tests the whole message. Entries without them answer every kind.

Phrases are matched as whole words on the normalized message (lowercase, contractions
expanded: write "do not", not "don't"). A * matches any ending of its word, on any word:
"train*" matches train, trains, trained, training, and "type* of dog*" matches "types of dogs".
An answer may also be a function
(turn, ctx) -> str for replies that need the user's own words.

When the ask names its own subject ("I just started a new job. How do I deal with a difficult
coworker?"), entries that matched the ask rank above entries that matched only the context
(understanding/focus.py, docs/calibration.md).

"focus" groups are `also` groups for the ask clause: when the ask names its own subject, each
group needs a match in Turn.focus, so "We want a greener home. Which plastics go in the blue
bin?" skips an eco-living primer whose focus is [["green*", "eco", "sustainab*", ...]]. A bare
ask ("Any tips?", "Where do we start?") or one that only points back ("How should I handle
it?", focus.Ask.points_back) is about its context, so then the groups test the whole message.
Give it to an entry whose triggers name a goal or situation people set up
as context ("keep my house clean", "go green") and whose answer only fits asks about that
goal; list the words such an ask uses, not "tips" or "ideas". It only ever drops the entry, and
on val the context's entry is usually the better reply, so opt in where a misfire is measured
(docs/calibration.md).

Answers to advice asks end with a follow-up question (modules/follow_up.py): the entry's `ask`
when it has one, else the question of the message's fallback topic, which is often the area
default ("What kind of pet do you have?" after "my dog..."), when that topic is in the entry's
own area (follow_up.family). Answers to factual asks get none.
"""

from ..compose.text import pick
from ..core import registry
from ..core.types import Candidate
from ..understanding import ask_kinds, focus, senses, wordmatch
from ..understanding.common_words import COMMON
from ..understanding.normalize import normalize
from . import follow_up

# An `also` group that holds a how-to phrase ("how do i", "best way") or a method noun ("tips") gates on
# the kind of ask, and any message using that phrase passes it, whatever it asks about. Other wordings
# of the same ask pass it too: a how-to group passes a how-to ask the parser read in any form ("Is there
# a way to clean my oven?", "What's the trick to it?"), and either kind passes another method noun
# ("any advice on cleaning the oven?").
_HOW_PHRASES = frozenset(("how", "how do i", "how can i", "how to", "how do you", "how should i", "how would i",
                          "how could i", "how do we", "how can we", "best way", "best way to", "easiest way",
                          "quickest way", "fastest way", "right way", "proper way", "way to", "ways to"))
_METHOD_NOUNS = frozenset(("tips", "tip", "advice", "pointers", "hints", "hint", "tricks", "trick", "hacks", "hack"))
# Only these mark an entry's group as a method ask: its "hack*" means hacking and its "trick*" a dog's
# tricks, so a security entry gated on "hack*" does not pass "Any tips for my video meeting?".
_METHOD_GROUP = _METHOD_NOUNS - frozenset(("tricks", "trick", "hacks", "hack"))

# Kinds of ask (Turn.qtype) that want a fact, so the answer gets no follow-up question.
FACT_ASKS = frozenset(("definition", "used_for", "explain", "fact", "why", "comparison", "quantity", "when"))


class _Phrase(object):
    """Whole words on the normalized message. Any word ending in * is a stem: "type* of dog*"
    matches "types of dogs", minus the words that only share its letters ("tent*" not "tenth")."""

    __slots__ = ("text", "star", "stars", "nwords", "word", "vague", "_words")

    def __init__(self, raw):
        words, stars = [], []
        for tok in raw.split():  # normalize() maps word by word, so this is normalize(raw) word for word
            parts = normalize(tok.rstrip("*")).split()
            if parts:
                words.extend(parts)
                stars.extend([False] * (len(parts) - 1) + [tok.endswith("*")])
        self.text = " ".join(words)
        self.stars = tuple(stars)  # per word: whether it is a stem
        self.star = any(stars)
        self.nwords = len(words)
        # One word and no star: it matches exactly when it is one of the message's words.
        self.word = self.text if self.nwords == 1 and not self.star else None
        self.vague = focus.vague(words)  # "tips", "how do i": names no subject
        self._words = None
        if self.star:
            self._words = wordmatch.Words([(w, "*", senses.prefix_exceptions(w)) if st else (w, "=", ())
                                           for w, st in zip(words, stars)])

    def fixed_words(self):
        """Words that must appear exactly (a starred word is only a prefix)."""
        return [w for w, st in zip(self.text.split(), self.stars) if not st]

    def stems(self):
        """The starred words, as the prefixes they match."""
        return [w for w, st in zip(self.text.split(), self.stars) if st]

    def match(self, turn, seen=None):
        """`seen` is (text, padded) as the entry sees the message (senses.View), else the turn's."""
        if not self.text:
            return False
        padded = seen[1] if seen else turn.padded
        if not self.star:
            return (" " + self.text + " ") in padded
        return self._words.test(padded)


def _split(phrases):
    """(the one-word phrases as a set, the other phrases), so a set test answers most of a list."""
    return frozenset(p.word for p in phrases if p.word), [p for p in phrases if not p.word]


def _matches_any(phrases, split, turn, seen, words):
    """Whether one of `phrases` matches, as `any(p.match(turn, seen) ...)` would say. When no word
    is blanked for the entry (`seen` is None), its one-word phrases are a set test on `words`."""
    if seen is not None:
        return any(p.match(turn, seen) for p in phrases)
    single, rest = split
    return not single.isdisjoint(words) or any(p.match(turn) for p in rest)


def _touches(e, hits, ask):
    """Whether one of the entry's matched triggers, or a phrase of its `also` groups, is in the
    ask clause and names a word the ask adds to the context (`ask` from focus.own_subject):
    "tips" or a "dog" the context also has does not tie an entry to the ask."""
    for group in [hits] + e.also:
        for p in group:
            if not p.vague and p.match(None, ask.seen) and ask.names(p.text.split(), p.stars):
                return True
    return False


def _asked(e, turn, seen, words, ask):
    """Whether each of the entry's `focus` groups matches the ask clause, or anywhere in the message
    when the ask is about its context: it names no subject of its own (`ask` is None: "Any tips?")
    or only asks how to deal with it ("How should I respond?", focus.Ask.points_back)."""
    if ask is None or ask.points_back():
        return all(_matches_any(g, split, turn, seen, words) for g, split in zip(e.focus, e.focus_split))
    return all(any(p.match(None, ask.seen) for p in g) for g in e.focus)


class _Entry(object):
    __slots__ = ("id", "any", "also", "not_", "answers", "ask", "weight", "also_split", "not_split", "qtypes",
                 "not_qtypes", "focus", "focus_split", "also_kind")

    def __init__(self, e, phrase=_Phrase):
        self.id = e.get("id") or e.get("source", "?")
        self.any = [phrase(p) for p in e.get("any", ())]
        self.also = [[phrase(p) for p in group] for group in e.get("also", ())]
        self.not_ = [phrase(p) for p in e.get("not", ())]
        self.answers = list(e.get("answers", ()))
        self.ask = e.get("ask")  # None: the fallback topic's question
        self.weight = max(-0.2, min(0.2, float(e.get("weight", 0.0))))
        self.also_split = [_split(group) for group in self.also]
        # Per group: 2 when it holds a how-to phrase, 1 for a method noun only, 0 otherwise (see _HOW_PHRASES).
        self.also_kind = [2 if any(p.text in _HOW_PHRASES for p in g) else
                          1 if any(p.text in _METHOD_GROUP for p in g) else 0 for g in self.also]
        self.not_split = _split(self.not_)
        self.qtypes = frozenset(e["qtypes"]) if e.get("qtypes") else None  # None: every kind
        self.not_qtypes = frozenset(e.get("not_qtypes", ()))
        self.focus = [[phrase(p) for p in group] for group in e.get("focus", ())]
        self.focus_split = [_split(group) for group in self.focus]

    def fits(self, kinds):
        """Whether the entry answers an ask of these kinds (ask_kinds.kinds)."""
        return (self.qtypes is None or not kinds.isdisjoint(self.qtypes)) and kinds.isdisjoint(self.not_qtypes)


class Knowledge(object):
    name = "knowledge"
    always = True
    priority = 0

    def __init__(self):
        self._entries = None
        self._exact = {}
        self._prefix = {}

    def warm(self):
        if self._entries is None:
            self._load()

    def _load(self):
        """Index each trigger phrase under its rarest exact word, passing over COMMON ones (or,
        when it has no other exact word, its longest stem as a prefix), so "how" or "my" do not
        make every entry a candidate.
        Built in locals and published at the end, so an interrupted load leaves nothing half-built."""
        made = {}  # the same `not` lists recur in hundreds of entries; a phrase never changes once built

        def phrase(raw):
            p = made.get(raw)
            if p is None:
                p = made[raw] = _Phrase(raw)
            return p

        entries = [e for e in (_Entry(raw, phrase) for raw in registry.knowledge_entries()) if e.any and e.answers]
        df = {}
        for e in entries:
            for p in e.any:
                for w in set(p.fixed_words()):
                    df[w] = df.get(w, 0) + 1
        exact, prefix = {}, {}
        for idx, e in enumerate(entries):
            for pos, p in enumerate(e.any):
                fixed, stems = p.fixed_words(), p.stems()
                # A stem is a better key than a COMMON word: "celebrat* their" goes under "celebrat".
                if fixed and not (stems and set(fixed) <= COMMON):
                    key = min(fixed, key=lambda w: (w in COMMON, df.get(w, 0), w))
                    exact.setdefault(key, []).append((idx, pos))
                elif stems:
                    prefix.setdefault(max(stems, key=len), []).append((idx, pos))
        self._exact = {k: tuple(v) for k, v in exact.items()}
        self._prefix = {k: tuple(v) for k, v in prefix.items()}
        self._entries = entries

    def _candidates(self, turn, words=None):
        """{entry index: positions in its `any` list of the phrases whose key is in the message}.
        A phrase can only match when its key word (or prefix) is one of the message's words, so
        the entry's other phrases are never tested. Same result as testing every phrase."""
        pairs = set()
        for w in (words if words is not None else frozenset(turn.text.split(" "))):
            s = self._exact.get(w)
            if s:
                pairs.update(s)
            for k in range(1, len(w) + 1):
                s = self._prefix.get(w[:k])
                if s:
                    pairs.update(s)
        found = {}
        for idx, pos in pairs:
            found.setdefault(idx, []).append(pos)
        return found

    def scored(self, turn):
        """(key, entry) for every entry that matches the turn, in index order. The best key is the
        entry `propose` answers with; `ranked` lists the runner-ups too, for the conversation layers
        that want an entry not used yet ("Any other tips?")."""
        if self._entries is None:
            self._load()
        view = senses.View(turn.text)  # words used in another sense can not pick or gate an entry
        words = frozenset(turn.text.split(" "))  # what a whole-word test on turn.padded sees
        ask = focus.own_subject(turn)
        howto = turn.qtype == "howto"
        method = not _METHOD_NOUNS.isdisjoint(words)
        kinds = None  # the ask's kinds, worked out for the first entry that declares qtypes
        for idx, positions in sorted(self._candidates(turn, words).items()):
            e = self._entries[idx]
            seen = view.pair_for(e.id)
            hits = [e.any[i] for i in positions if e.any[i].match(turn, seen)]
            if not hits:
                continue
            # A word used in another sense can not rule an entry out either: the `not` "trick*"
            # that keeps dog tricks out of basic commands passes "what's the trick to training my dog?".
            if _matches_any(e.not_, e.not_split, turn, seen, words):
                continue
            # A how-to group passes any how-to or tips ask, but a tips group passes only another method
            # noun: a how-to ask passing it would let a general tips entry outrank the specific how-to
            # ("How do I share my screen in a Zoom meeting?" is not video call tips).
            if not all(_matches_any(g, split, turn, seen, words) or (kind and method) or (kind == 2 and howto)
                       for g, split, kind in zip(e.also, e.also_split, e.also_kind)):
                continue
            if e.focus and not _asked(e, turn, seen, words, ask):
                continue
            if e.qtypes is not None or e.not_qtypes:
                if kinds is None:
                    kinds = ask_kinds.kinds(turn)
                if not e.fits(kinds):
                    continue
            groups = len(e.also)
            longest = max(p.nwords for p in hits)
            score = 0.45 + min(0.2, 0.1 * (len(hits) - 1)) + min(0.2, 0.1 * groups) + min(0.1, 0.02 * longest) + e.weight
            score = max(0.3, min(0.92, score))
            # When the ask names its own subject ("I'm starting a job in a lab. Any tips for my
            # communication skills?"), an entry that matched only the context ranks below one that
            # matched the ask. Then ties go to the more specific entry (more matched words and
            # groups, fewer triggers), then id.
            in_ask = ask is None or _touches(e, hits, ask)
            yield (in_ask, round(score, 6), sum(p.nwords for p in hits) + groups, -len(e.any), e.id), e

    def ranked(self, turn):
        """[(key, entry)] for every entry that matches the turn, best first; key[1] is its score."""
        return sorted(self.scored(turn), key=lambda x: x[0], reverse=True)

    def propose(self, turn, ctx):
        best = max(self.scored(turn), key=lambda x: x[0], default=None)
        if best is None:
            return []
        return [self.answer(best[1], best[0][1], turn, ctx)]

    def answer(self, e, score, turn, ctx):
        """The Candidate for entry `e` at `score`: one of its answers, with the topic's follow-up
        question on advice and list answers."""
        ans = pick(ctx.rng, e.answers)
        if callable(ans):
            ans = ans(turn, ctx)
        if turn.qtype not in FACT_ASKS:
            # Advice and list answers close with the topic's follow-up question, as fallback tips
            # do; facts don't: val +0.12, dev +0.06 (docs/generalization.md).
            ans = follow_up.close(turn, ctx, ans, e.ask, e.id)
        return Candidate(ans, score, self.name, e.id)


MODULE = Knowledge()
