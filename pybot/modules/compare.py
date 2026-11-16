"""Compare two or three things: "what's the difference between X and Y", "X vs Y", "X or Y?",
"how do X and Y differ", "is X better than Y", "are X and Y the same", "I mix up X and Y".

Pair tables live in pybot/compare/ (any .py file, subfolders too) as PAIRS = [...]:

    {"id": "cooking.pans.stainless_nonstick",
     "sides": [["stainless steel", "stainless"],         # names people type for each side
               ["non stick", "nonstick", "teflon"]],     # (plurals are added for you)
     "also": [["pan", "pans", "skillet", "cookware"]],   # optional: each group needs a match
                                                         # somewhere in the message
     "not": ["wok"],                                     # optional: none may appear
     "tight": True,                                      # optional: the sides must be joined
                                                         # directly ("its and it's", "a or an")
     "answer": "Key difference first, then who or what each suits, under 350 characters."}

An entry may have three or more sides and fires when at least two are named; the entry with
more named sides (then fewer unnamed ones, then longer names) wins, so "igneous, sedimentary and
metamorphic" picks the three-way entry and "igneous vs sedimentary" a two-way one if there is
one. Within an entry the longest name wins a stretch of words, so "non verbal" is not also
"verbal".

The module answers only when a sentence is a comparison (see the SCORE_* levels) and two sides
of one entry are named in it, or, for "what's the difference between the two?", anywhere in the
message. Unknown pairs return nothing so other modules can answer.
"""

import re

from ..compose.text import pick
from ..core import registry
from ..core.types import Candidate
from ..understanding.normalize import normalize

SCORE_EXPLICIT = 0.82   # "difference", "differ", "vs", "compare", "the same", "tell apart"
SCORE_PARSED = 0.78     # the parser's comparison ask: "is X better than Y", "should I X or Y"
SCORE_SWAP = 0.70       # "can I use X instead of Y", "substitute X for Y"
SCORE_CHOICE = 0.66     # a bare "X or Y?" question that names two sides

_EXPLICIT = re.compile(
    r"\b(?:differences?|differ|differs|differed|differing|distinguish\w*|distinctions?|vs|versus"
    r"|compar(?:e|ed|es|ing|ison|isons)|alike|similar|similarity|similarities|interchangeabl\w*"
    r"|same thing|the same|same as|apart|mix (?:up|them up)|mixing (?:up|them up)|mixed up"
    r"|confus\w*|different (?:from|than|to)|(?:decide|deciding|choose|choosing|pick|picking"
    r"|torn|stuck|debating|undecided) between)\b"
    r"|\b(?:is|are|was|were|how) (?:\w+ ){1,8}different\b"
    r"|\btell (?:\w+ ){1,5}(?:from|apart)\b")
# "can i use baking powder instead of baking soda", "what can i substitute for butter"
_SWAP = re.compile(r"\b(?:instead of|in place of|substitut\w*|swap\w*|replac\w*|stand in for)\b")
# "is a mile longer than a kilometer", "are dogs smarter than cats"
_COMPARATIVE = re.compile(
    r"\b(?:(?!(?:rather|other|whether|never|ever|either|neither|under|over|after|later)\b)\w{3,}er"
    r"|more \w+|less \w+|better|worse) than\b")
_JOIN_OR = frozenset(("or",))
_JOIN_VS = frozenset(("vs", "versus", "v"))
_JOIN_TIGHT = frozenset(("and", "or", "vs", "versus", "v", "nor", "with"))
_JOIN_FILL = frozenset(("a", "an", "the", "some", "my", "your", "regular", "normal", "just"))
_NEGATION = frozenset(("not", "no", "never", "neither", "nor", "without"))
_QUANTIFIERS = frozenset(("any", "some", "other", "several", "many", "few", "more"))
_REFERS = frozenset(("two", "2", "them", "both", "these", "those", "either", "each", "they"))

_KEYWORDS = ("difference differences differ differs differed differing different distinguish "
             "distinguishes distinguishing distinction distinctions vs versus v compare compared "
             "compares comparing comparison comparisons alike similar similarity similarities "
             "same apart interchangeable interchangeably mix mixing mixed confuse confused "
             "confusing confusion or than better worse between tell instead substitute substitutes "
             "substituting substitution swap replace replacing")


def _plurals(word):
    """The word plus the plural spellings people type for it."""
    out = {word}
    if not word.isalpha() or len(word) < 2:
        return out
    if word.endswith(("s", "x", "z", "ch", "sh")):
        out.add(word + "es")
    else:
        out.add(word + "s")
    if word.endswith("o"):
        out.add(word + "es")
    if word.endswith("y") and word[-2] not in "aeiou":
        out.add(word[:-1] + "ies")
    if word.endswith("f"):
        out.add(word[:-1] + "ves")
    if word.endswith("fe"):
        out.add(word[:-2] + "ves")
    return out


def _words(phrase):
    return tuple(normalize(phrase).split())


def _variants(phrase):
    """Word tuples for a phrase, with plural spellings of its last word."""
    words = _words(phrase)
    if not words:
        return []
    return [words[:-1] + (last,) for last in sorted(_plurals(words[-1]))]


class _Pair(object):
    __slots__ = ("id", "nsides", "also", "not_", "tight", "answers")

    def __init__(self, raw):
        self.id = raw.get("id") or raw.get("source", "?")
        self.nsides = len(raw["sides"])
        self.also = [[" " + " ".join(v) + " " for p in group for v in _variants(p)]
                     for group in raw.get("also", ())]
        self.not_ = [" " + " ".join(v) + " " for p in raw.get("not", ()) for v in _variants(p)]
        self.tight = bool(raw.get("tight"))
        a = raw["answer"]
        self.answers = [a] if isinstance(a, str) else list(a)

    def fits(self, padded):
        if any(p in padded for p in self.not_):
            return False
        return all(any(p in padded for p in group) for group in self.also)


def _joined(words, sides, joiners):
    """True when two different named sides sit next to each other with only a joiner and
    filler words between them ("dslr or a mirrorless", "wet or dry food", "mitosis v meiosis")."""
    spans = sorted((s, e, side) for side, found in sides.items() for (s, e) in found)
    for (a0, a1, sa), (b0, b1, sb) in zip(spans, spans[1:]):
        if sa == sb:
            continue
        gap = words[a1:b0]
        if gap and any(g in joiners for g in gap) and all(g in joiners or g in _JOIN_FILL for g in gap):
            return True
    return False


def _listed(words, sides):
    """True for "any vitamins or supplements", "some cats or dogs": a request for examples,
    not a choice between the two."""
    first = min(s for found in sides.values() for (s, e) in found)
    return any(w in _QUANTIFIERS for w in words[max(0, first - 2):first])


class Compare(object):
    name = "compare"
    keywords = frozenset(_KEYWORDS.split())
    priority = -1

    def __init__(self):
        self._pairs = None
        self._index = {}

    def warm(self):
        if self._pairs is None:
            self._load()

    def _load(self):
        """Index every name (and its plurals) under its first word. A plural spelling that is
        also a listed name of another side of the same entry ("http" -> "https") is dropped."""
        pairs, index = [], {}
        for mod in registry.data_modules("pybot.compare"):
            for raw in getattr(mod, "PAIRS", ()):
                raw = dict(raw)
                raw.setdefault("source", mod.__name__)
                idx = len(pairs)
                pairs.append(_Pair(raw))
                listed = {}
                for side, aliases in enumerate(raw["sides"]):
                    for alias in aliases:
                        listed.setdefault(_words(alias), side)
                for side, aliases in enumerate(raw["sides"]):
                    for alias in aliases:
                        for words in _variants(alias):
                            if listed.get(words, side) != side:
                                continue
                            refs = index.setdefault(words[0], {}).setdefault(words, [])
                            if (idx, side) not in refs:
                                refs.append((idx, side))
        self._index = {w: sorted(d.items(), key=lambda kv: -len(kv[0])) for w, d in index.items()}
        self._pairs = pairs

    def _matches(self, words, padded):
        """[(pair_index, {side: [(start, end)]})] for entries with two or more sides named."""
        hits = {}
        for i, w in enumerate(words):
            for alias, refs in self._index.get(w, ()):
                k = len(alias)
                if tuple(words[i:i + k]) == alias:
                    for idx, side in refs:
                        hits.setdefault(idx, []).append((k, i, side))
        out = []
        for idx in sorted(hits):
            found = hits[idx]
            if len(set(f[2] for f in found)) < 2:
                continue
            found.sort(key=lambda f: (-f[0], f[1]))
            taken, sides = set(), {}
            for k, i, side in found:
                cells = range(i, i + k)
                if any(c in taken for c in cells):
                    continue
                taken.update(cells)
                sides.setdefault(side, []).append((i, i + k))
            pair = self._pairs[idx]
            if len(sides) < 2 or not pair.fits(padded):
                continue
            if pair.tight and not _joined(words, sides, _JOIN_TIGHT):
                continue
            out.append((idx, sides))
        return out

    def _rank(self, idx, sides, words):
        """Sides joined by "or/and/vs" first ("flat or eggshell paint" beats "home ... flat"),
        then more sides named, fewer unnamed, longer names, earlier entry."""
        named = len(sides)
        width = sum(e - s for found in sides.values() for (s, e) in found)
        joined = _joined(words, sides, _JOIN_TIGHT)
        return (joined, named, named - self._pairs[idx].nsides, width, -idx)

    def propose(self, turn, ctx):
        if self._pairs is None:
            self._load()
        best = None   # ((score, rank), idx)
        padded = turn.padded
        referential = False
        for sent in turn.sentences:
            words = [w for w in sent.split() if w != "?"]
            if not words:
                continue
            explicit = _EXPLICIT.search(sent) is not None
            comparative = _COMPARATIVE.search(sent) is not None
            swap = _SWAP.search(sent) is not None
            asks = sent.endswith("?") or turn.question
            negated = any(w in _NEGATION for w in words)
            found = self._matches(words, padded)
            if explicit and not found and _REFERS.intersection(words):
                referential = True
            for idx, sides in found:
                if explicit or _joined(words, sides, _JOIN_VS):
                    score = SCORE_EXPLICIT
                elif comparative:
                    score = SCORE_PARSED
                elif swap:
                    score = SCORE_SWAP
                elif asks and not negated and _joined(words, sides, _JOIN_OR) \
                        and not _listed(words, sides):
                    score = SCORE_CHOICE
                else:
                    continue
                key = (score, self._rank(idx, sides, words))
                if best is None or key > best[0]:
                    best = (key, idx)
        for qtype, subject in turn.asks:
            if qtype != "comparison" or not subject:
                continue
            sub = subject.split()
            for idx, sides in self._matches(sub, padded):
                key = (SCORE_PARSED, self._rank(idx, sides, sub))
                if best is None or key > best[0]:
                    best = (key, idx)
        if best is None and referential:
            for idx, sides in self._matches(turn.words, padded):
                key = (SCORE_EXPLICIT, self._rank(idx, sides, turn.words))
                if best is None or key > best[0]:
                    best = (key, idx)
        if best is None:
            return []
        pair = self._pairs[best[1]]
        return [Candidate(pick(ctx.rng, pair.answers), best[0][0], self.name, pair.id)]


MODULE = Compare()
