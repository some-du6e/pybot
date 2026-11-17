"""Word origins: "Where does the word quarantine come from?", "What's the etymology of kindergarten?",
"What language does safari come from?", "Why is it called a hamburger?", "How did the teddy bear get
its name?", "What did nice originally mean?", "What is Bluetooth named after?", "What does scuba stand
for?", and a word named earlier: 'My kid asked why we say "OK". Where did that word come from?'.
Answers from pybot/knowledge/school/word_origins.py, source word and meaning first.

The ask must be about the word itself: "Where does chocolate come from?" asks where the food comes
from, so a plain "where does X come from" needs "the word/name/term" (or X in quotes). A word the
table does not hold gets no answer, so other modules can still reply.
"""

import re

from ..core.types import Candidate
from ..knowledge.school import word_origins as data

_NOUN = r"(?:word|term|name|phrase|expression|saying)"
_FROM = (r"(?:actually |originally |really |even |first )?(?:come|comes|came|originate|originated|originates|stem"
         r"|stems|derive|derives|derived)(?: from)?")
_SLOT = r"(?P<x>[a-z][a-z' ]{0,40}?)"
_TAIL = r"(?: if .*| when .*| even .*| though .*| because .*| in english.*| anyway| exactly)?$"

# (shape, score). Shapes run on one normalized sentence without "?"; group x is the word. An ask that names
# "the word" or "etymology" or "what language" is exact intent (0.93): it outranks "where does chocolate come
# from" food entries, which answer where the thing comes from.
_SHAPES = [(re.compile(p), s) for p, s in (
    (r"(?:^| )where (?:does|did|do|is|was|are|were) (?:the |this |that )?(?:english )?" + _NOUN + r"s? (?:for )?"
     + _SLOT + r" " + _FROM + r"(?: |$)", 0.93),
    (r"(?:^| )where (?:does|did|do) " + _SLOT + r" " + _FROM + r" as a (?:word|name)", 0.86),
    (r"(?:^| )where (?:do|did|does) (?:the )?names? (?:of|for) (?:the )?" + _SLOT + r" " + _FROM + r"(?: |$)", 0.86),
    # "Is it true that the word salary comes from salt?", "Does the word nice really come from Latin?"
    (r"(?:^| )(?:the )?" + _NOUN + r"s? " + _SLOT + r" (?:really |actually |originally )?(?:comes|came|derives"
     r"|derived|is derived|was derived|stems) from", 0.84),
    (r"(?:^| )(?:does|did|do) (?:the )?" + _NOUN + r"s? " + _SLOT + r" (?:really |actually |originally )?(?:come"
     r"|derive|stem) from", 0.84),
    (r"(?:^| )(?:origin|origins|etymology|history|roots?|derivation|source|beginnings?|story) (?:of|behind) (?:the )?"
     r"(?:english )?" + _NOUN + r"s? " + _SLOT + _TAIL, 0.93),
    (r"(?:^| )etymology (?:of|behind|for) (?:the )?" + _SLOT + _TAIL, 0.93),
    (r"(?:^| )(?:what|which) language (?:does|did|do|is|was|are|were) (?:the )?(?:" + _NOUN + r" )?" + _SLOT
     + r" (?:come from|comes from|originally come from|originally from|from|derived from|borrowed from|taken from)"
       r"(?: |$)", 0.93),
    (r"(?:^| )who (?:invented|came up with|coined|made up|created|first used) (?:the )?" + _NOUN + r"s? " + _SLOT
     + _TAIL, 0.84),
    (r"(?:^| )how (?:did|does|do) (?:the )?(?:" + _NOUN + r" )?" + _SLOT + r" get (?:its|their|the|that|his|her) "
     r"name", 0.84),
    (r"(?:^| )where (?:does|did) (?:the )?" + _SLOT + r" get (?:its|their) name", 0.84),
    (r"(?:^| )why (?:is|was|are|were) (?:it|this|that|they|these|those) called (?:a |an |the )?" + _SLOT + _TAIL,
     0.82),
    (r"(?:^| )why (?:do|did|does) (?:we|they|people|you|americans|english speakers) call (?:it|them|this|that|these"
     r"|those) (?:a |an |the )?" + _SLOT + _TAIL, 0.82),
    (r"(?:^| )what (?:does|did|do) (?:the )?(?:" + _NOUN + r" )?" + _SLOT + r" (?:originally|first|initially|once) "
     r"mean", 0.84),
    (r"(?:^| )what (?:does|did|do) (?:the )?(?:" + _NOUN + r" )?" + _SLOT + r" used to mean", 0.84),
    (r"(?:^| )(?:original|first) meaning of (?:the )?(?:" + _NOUN + r" )?" + _SLOT + _TAIL, 0.84),
    (r"(?:^| )(?:what|who) (?:is|was|are|were) (?:the |a |an )?" + _SLOT + r" named after", 0.82),
    (r"(?:^| )(?:is|was|are|were) (?:the |a |an )?" + _SLOT + r" (?:really |actually )?named after", 0.82),
)]
# "Why is a hamburger called a hamburger?": both names must be the word (or "that").
_CALLED = re.compile(r"(?:^| )why (?:is|was|are|were) (?:a |an |the )?" + _SLOT + r" called (?:a |an |the )?"
                     r"(?P<y>[a-z][a-z' ]{0,40}?)" + _TAIL)
# "What does scuba stand for?" for the words that began as abbreviations.
_STAND = re.compile(r"(?:^| )what (?:does|did|do) (?:the )?(?:" + _NOUN + r" )?" + _SLOT + r" (?:actually |really "
                    r"|originally )?stand for")
_ACRONYMS = frozenset(("ok", "wifi", "laser", "radar", "scuba"))
# "<sentence naming the word>. Where did that word come from?"
_BACK = [re.compile(p) for p in (
    r"(?:^| )where (?:does|did|do|is|was) (?:that|this|the|these|those) " + _NOUN + r"s? " + _FROM,
    r"(?:^| )(?:origin|origins|etymology|history|roots?) of (?:that|this|the) " + _NOUN + r"s?$",
    r"(?:^| )(?:what|which) language (?:does|did|is|was) (?:that|this|the) " + _NOUN + r" (?:come from|from)",
    r"(?:^| )how did (?:that|this|the) " + _NOUN + r" (?:get started|start|begin|come about)",
)]
# A word in quotes in the raw message: "OK", 'salary', “nice”.
_QUOTED = re.compile(r"(?:^|(?<=[\s(]))[\"“‘'«]([A-Za-z][A-Za-z .-]{0,28}?)[\"”’'»]"
                     r"(?=[\s.,!?;:)]|$)")
_LEAD = re.compile(r"^(?:the|a|an|word|words|term|name|this|that|english|our|my|your) ")
_TRAIL = re.compile(r" (?:actually|originally|really|even|exactly|anyway|come|comes|came)$")
_HOLD = frozenset(("that", "this", "so", "that way", "this way", "like that", "it"))
# Words too common to take from a context sentence unless they are quoted.
_COMMON = frozenset(("may", "march", "august", "ok", "nice", "bug", "school", "girl", "window", "music", "holiday",
                     "alarm", "echo", "clue", "tea", "orange"))
_CUES = frozenset(("come", "comes", "came", "origin", "origins", "originate", "originated", "originates",
                   "originally", "etymology", "derive", "derived", "derives", "stem", "stems", "language", "called",
                   "call", "named", "name", "stand", "mean", "meaning", "invented", "coined", "history", "story",
                   "root", "roots", "source", "first", "initially", "once"))
_KEYS = None


def _load():
    global _KEYS
    if _KEYS is None:
        keys = sorted(set(data.ORIGINS) | set(data.ALIASES), key=len, reverse=True)
        _KEYS = re.compile(r"(?<![a-z])(" + "|".join(re.escape(k) for k in keys) + r")(?![a-z])")


def _key(x):
    """Table key for an asked-about word ("the word salary", "hot dogs"), or None."""
    x = x.strip(" '")
    prev = None
    while prev != x:
        prev = x
        x = _TRAIL.sub("", _LEAD.sub("", x)).strip(" '")
    x = data.ALIASES.get(x, x)
    if x in data.ORIGINS:
        return x
    for cut in ("es", "s"):
        if x.endswith(cut) and x[:-len(cut)] in data.ORIGINS:
            return x[:-len(cut)]
    return None


def _quoted(raw):
    """The first quoted word in the raw message that the table holds."""
    for q in _QUOTED.findall(raw):
        k = _key(q.lower().replace("-", " ").replace(".", "").strip())
        if k:
            return k
    return None


def _named_before(sentences):
    """The one table word named in earlier sentences, skipping common words that were not quoted."""
    found = set()
    for s in sentences:
        for m in _KEYS.finditer(s):
            k = _key(m.group(1))
            if k and k not in _COMMON:
                found.add(k)
    return found.pop() if len(found) == 1 else None


class WordOrigins(object):
    name = "word_origins"
    keywords = _CUES
    priority = 4

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        _load()
        sentences = [s.replace("?", " ").strip() for s in (turn.sentences or (turn.text,))]
        for i in range(len(sentences) - 1, -1, -1):
            s = sentences[i]
            k, score = self._ask(s)
            if not k and any(p.search(s) for p in _BACK):
                k, score = _quoted(turn.raw) or _named_before(sentences[:i]), 0.84
            if k:
                return [Candidate(data.ORIGINS[k], score, self.name, "origin:" + k)]
        return []

    def _ask(self, s):
        m = _CALLED.search(s)
        if m:
            k, y = _key(m.group("x")), m.group("y").strip()
            if k and (y in _HOLD or _key(y) == k):
                return k, 0.84
        best = (None, 0.0)
        for p, score in _SHAPES:
            m = p.search(s)
            if m and score > best[1]:
                k = _key(m.group("x"))
                if k:
                    best = (k, score)
        if best[0]:
            return best
        m = _STAND.search(s)
        if m:
            k = _key(m.group("x"))
            if k in _ACRONYMS:
                return k, 0.84
        return None, 0.0


MODULE = WordOrigins()
