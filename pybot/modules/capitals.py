"""Capitals: "What is the capital of France?", "What's Texas's capital city?", "Is Sydney the capital
of Australia?", "Which country is Nairobi the capital of?", "What are the capitals of Spain and
Portugal?". Answers from pybot/knowledge/geography/capitals.py: the capital first, then the row's
note (the largest city when it is not the capital, split capitals, a recent move).

Fires only when "capital of <known place>" (or "<place>'s capital") is the whole ask, so "What is
the capital of France known for?" and "venture capital" are left to other modules.
"""

import re

from ..core.types import Candidate
from ..knowledge.geography import capitals as data
from ..understanding.normalize import normalize

_CAP = r"(?:capital|capitol)s?(?: cit(?:y|ies))?"
# Asks for a place's capital, run on one normalized sentence without "?". Group x is the place.
_FORWARD = [re.compile(p) for p in (
    r"(?:^| )(?:what|which) (?:exactly |actually )?(?:is|was|are|were) (?:the )?" + _CAP + r" of (?P<x>.+)$",
    r"(?:^| )(?:what|which) (?:city|town|cities) (?:is|are) (?:the )?" + _CAP + r" of (?P<x>.+)$",
    r"(?:^| )(?:what|which) is (?P<x>.+?)'s? " + _CAP + r"$",
    r"(?:^| )(?:know|tell me|tell us|name|need|wondering|wonder|curious|remember|forgot|find out|guess|sure|idea"
    r"|clue|explain|confirm|check)"
    r"(?: what| which city)?(?: is| was)? (?:the )?" + _CAP + r" of (?P<x>.+?)(?: is| was)?$",
    r"(?:^| )where is (?:the )?" + _CAP + r" of (?P<x>.+)$",
    r"^(?:and |so |ok |okay |hey |quick question )?(?:the )?" + _CAP + r" of (?P<x>.+)$",
)]
# "Is Sydney the capital of Australia?", "Isn't Sydney the capital?" (normalized to "is not"), and "Is the
# capital of Australia Sydney?" (group r is the place followed by the city).
_LEAD = r"^(?:so |and |wait |hey |quick question |um |hmm |ok |okay )?"
_YESNO = re.compile(_LEAD + r"(?:is|was) (?:not )?(?!the )(?P<c>.+?) (?:really |actually |still )?(?:the )?"
                    + _CAP + r" of (?P<x>.+)$")
_YESNO_AFTER = re.compile(_LEAD + r"(?:is|was) the " + _CAP + r" of (?P<r>.+)$")
# "Nairobi is the capital of what country?", "Which country has Lima as its capital?"
_REVERSE = [re.compile(p) for p in (
    r"(?:^| )(?P<c>.+?) is (?:the )?capital of (?:what|which) (?:country|state|nation|province)$",
    r"(?:^| )(?:what|which) (?:country|state|nation|province) is (?P<c>.+?) (?:the )?capital of$",
    r"(?:^| )(?:what|which) (?:country|state|nation|province) (?:has|uses) (?P<c>.+?) as (?:its|the|their) capital$",
)]
# Words that may trail the place name: "the capital of Peru for my homework", "... of Chad again".
_FILLER = frozenset("please again exactly now then currently actually anyway called named is was right though by the way "
                    "for my our a an homework quiz test class school kid son daughter project assignment trivia "
                    "game real quick me us".split())
_PREFIXES = ("the ", "the us state of ", "the u s state of ", "the state of ", "state of ", "the province of ",
             "province of ", "the nation of ")

_BY_NAME = None
_BY_CAPITAL = None
_MAXN = 1


def _load():
    global _BY_NAME, _BY_CAPITAL, _MAXN
    if _BY_NAME is not None:
        return
    by_name, by_capital, maxn = {}, {}, 1
    for table, is_state in ((data.COUNTRIES, False), (data.STATES, True)):
        for display, aliases, capital, note in table:
            row = (display, capital, note)
            bare = display[4:] if display.startswith("the ") else display
            names = [bare, display] + list(aliases)
            if is_state:
                names += [bare + " state", "state of " + bare]
            for n in names:
                key = normalize(n)
                # A country keeps its name when a state shares it ("Georgia" is the state; the country row
                # has its own "country of Georgia" names).
                if key and (key not in by_name or is_state):
                    by_name[key] = row
                    maxn = max(maxn, len(key.split()))
            key = normalize(capital)
            # "washington d c" is also typed "washington dc"; "the city of san marino" as "san marino".
            for k in {key, re.sub(r"\b(\w) (?=\w\b)", r"\1", key), re.sub(r"^the city of ", "", key)}:
                by_capital.setdefault(k, []).append(row)
    _BY_NAME, _BY_CAPITAL, _MAXN = by_name, by_capital, maxn


def _place(text):
    """The row for a phrase that is one known place, or several joined by "and" or commas, followed only by
    filler words: [row, ...] or []."""
    for prefix in ("",) + _PREFIXES:
        if prefix and not text.startswith(prefix):
            continue
        rows = _places(text[len(prefix):].split())
        if rows:
            return rows
    return []


def _places(words):
    rows, i = [], 0
    while i < len(words):
        hit = None
        for n in range(min(_MAXN, len(words) - i), 0, -1):
            row = _BY_NAME.get(" ".join(words[i:i + n]))
            if row:
                hit = (n, row)
                break
        if hit is None:
            return rows if rows and all(w in _FILLER for w in words[i:]) else []
        rows.append(hit[1])
        i += hit[0]
        while i < len(words) and words[i] in ("and", ",", "the"):
            i += 1
    return rows


def _sentence(display):
    return display[0].upper() + display[1:]


def _forward(row):
    display, capital, note = row
    if capital in data.CITY_STATES:
        text = "%s is a city-state, so the country and its capital are the same city." % _sentence(display)
    else:
        text = _end("The capital of %s is %s" % (display, capital))
    return text + (" " + note if note else "")


def _end(text):
    """Close a sentence that may already end in an abbreviation ("Washington, D.C.")."""
    return text if text.endswith(".") else text + "."


class Capitals(object):
    name = "capitals"
    keywords = frozenset(("capital", "capitals", "capitol", "capitols"))
    priority = 4

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        _load()
        for s in reversed(turn.sentences or (turn.text,)):
            s = s.replace("?", " ").strip()
            c = self._answer(s)
            if c:
                return [c]
        return []

    def _answer(self, s):
        asked, rows = None, []
        m = _YESNO.search(s)
        if m:
            asked, rows = m.group("c"), _place(m.group("x"))
        else:
            m = _YESNO_AFTER.search(s)
            if m:
                asked, rows = self._split_place(m.group("r"))
        if asked and len(rows) == 1:
            display, capital, note = rows[0]
            key = normalize(capital)
            if key == asked or key.startswith(asked + " ") or key.endswith(" " + asked):
                text = "Yes, %s is the capital of %s." % (capital, display)
            else:
                text = _end("No, the capital of %s is %s" % (display, capital))
            return Candidate(text + (" " + note if note else ""), 0.92, self.name, "capitals.yesno")
        for rx in _REVERSE:
            m = rx.search(s)
            if m:
                words = m.group("c").split()
                for n in range(min(4, len(words)), 0, -1):
                    rows = _BY_CAPITAL.get(" ".join(words[-n:]))
                    if rows:
                        names = " and of ".join(r[0] for r in rows)
                        text = "%s is the capital of %s." % (rows[0][1][0].upper() + rows[0][1][1:], names)
                        if len(rows) == 1 and rows[0][2]:
                            text += " " + rows[0][2]
                        return Candidate(text, 0.9, self.name, "capitals.reverse")
                return None
        for rx in _FORWARD:
            m = rx.search(s)
            if m:
                rows = _place(m.group("x"))
                if len(rows) == 1:
                    return Candidate(_forward(rows[0]), 0.92, self.name, "capitals.of")
                if rows:
                    parts = ["the capital of %s is %s" % (d, c) for d, c, _ in rows]
                    text = _end(_sentence(", ".join(parts[:-1]) + ", and " + parts[-1]))
                    return Candidate(text, 0.9, self.name, "capitals.list")
                return None
        return None

    @staticmethod
    def _split_place(text):
        """("sydney", [row]) for "australia sydney": the longest place name at the start, then the city."""
        words = text.split()
        for n in range(min(_MAXN, len(words) - 1), 0, -1):
            row = _BY_NAME.get(" ".join(words[:n]))
            if row:
                return " ".join(words[n:]), [row]
        return None, []


MODULE = Capitals()
