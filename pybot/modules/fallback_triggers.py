"""Fallback topic trigger lists, matched with string searches instead of one compiled regex each.

modules/fallback.py used to compile each trigger list (a topic's `any`, each `also` group, its
`not`, and the verdict cells' groups) into the regex

    (?:^| )(?:F1|F2|...)(?= |$|\\?)

where each F is `fallback._fragment` of one trigger, longest fragment first. That was 980 regexes and
about 0.45 s of warm(). `Group` gives the same `findall` and `search` results on any text: the same
match strings, from the same positions, with the same fragment winning where two could match. It
tries the fragments in the regex's order and backtracks the way the regex does:

- each word before the last must be followed by one space; after a preposition (fallback._PREP)
  one determiner word and a space may come next (fallback._DET), tried with it first, then without;
- the last word is one of its forms (fallback._forms), or, when the trigger ends in *, its stem
  followed by any letters, digits or apostrophes, unless the whole word is a prefix exception;
- the match then ends at a space, a "?", or the end of the text.

A fragment can only start where its first word (or the stem every form starts with) does, so
`str.find` on that lead finds every place worth trying. tests/test_fallback_triggers.py checks
the results against the regexes on many messages.
"""

WORD_CHARS = frozenset("abcdefghijklmnopqrstuvwxyz0123456789'")
DETS = ("a", "an", "the", "my", "your", "our", "his", "her", "their", "this", "that", "some")


def _ends(s, e, n):
    """Whether (?= |$|\\?) holds at e."""
    return e == n or s[e] == " " or s[e] == "?" or (e == n - 1 and s[e] == "\n")


def _det(s, i):
    """Length of the determiner and space at i, else 0 (at most one can be there)."""
    for d in DETS:
        if s.startswith(d, i) and s.startswith(" ", i + len(d)):
            return len(d) + 1
    return 0


class Fragment(object):
    """One trigger: head words [(word, preposition?)], then its last word's forms, or its stem."""

    __slots__ = ("head", "forms", "stem", "skip", "lead")

    def __init__(self, head, forms=None, stem=None, skip=()):
        self.head = tuple(head)
        self.forms = tuple(forms) if forms is not None else None
        self.stem = stem
        self.skip = tuple(skip)
        if self.head:
            self.lead = self.head[0][0] + " "
        elif self.forms is not None:
            lead = self.forms[0]
            for f in self.forms[1:]:
                while not f.startswith(lead):
                    lead = lead[:-1]
            self.lead = lead
        else:
            self.lead = stem

    def end(self, s, i, n, h=0):
        """Where the regex fragment's match from i ends, or -1 (from head word h on)."""
        head = self.head
        while h < len(head):
            w, prep = head[h]
            if not s.startswith(w, i):
                return -1
            i += len(w)
            if i >= n or s[i] != " ":
                return -1
            i += 1
            h += 1
            if prep:
                d = _det(s, i)
                if d:
                    e = self.end(s, i + d, n, h)
                    if e >= 0:
                        return e
        if self.forms is not None:
            for f in self.forms:
                if s.startswith(f, i) and _ends(s, i + len(f), n):
                    return i + len(f)
            return -1
        for w in self.skip:
            if s.startswith(w, i) and _ends(s, i + len(w), n):
                return -1
        if not s.startswith(self.stem, i):
            return -1
        e = i + len(self.stem)
        while e < n and s[e] in WORD_CHARS:
            e += 1
        return e if _ends(s, e, n) else -1


class Match(object):
    """What re.search returned, as far as fallback and predicate use it."""

    __slots__ = ("text",)

    def __init__(self, text):
        self.text = text

    def group(self):
        return self.text


class Group(object):
    """Fragments in the regex's order of alternatives."""

    __slots__ = ("frags", "needles")

    def __init__(self, frags):
        self.frags = tuple(frags)
        by_needle = {}
        for k, f in enumerate(self.frags):
            by_needle.setdefault(" " + f.lead, []).append(k)
        self.needles = tuple((needle, tuple(ks)) for needle, ks in by_needle.items())

    def _matches(self, s, first):
        find = (" " + s).find
        starts = None
        for needle, ks in self.needles:
            j = find(needle)
            while j >= 0:
                if starts is None:
                    starts = []
                starts.extend([(j, k) for k in ks])
                j = find(needle, j + 1)
        if starts is None:
            return []
        if len(starts) > 1:
            starts.sort()
        out, pos, n, frags = [], 0, len(s), self.frags
        for i, k in starts:
            start = i - 1 if i else 0  # the space before the word, or ^
            if start < pos:
                continue  # inside the last match: the regex goes on from its end
            e = frags[k].end(s, i, n)
            if e >= 0:
                out.append(s[start:e])
                if first:
                    break
                pos = e
        return out

    def findall(self, s):
        return self._matches(s, False)

    def search(self, s):
        m = self._matches(s, True)
        return Match(m[0]) if m else None
