"""Popularity verdicts: "Is knitting a popular hobby?", "I'm getting into jazz. Is it still
popular?", "Are escape rooms popular?", "Is chess dying?"

People ask "is X popular" about things that mostly are, and the reference answers open with
"Yes" plus a fact that shows it. This module answers when understanding/predicate.py reads the
ask as the popular family and a subject from the tables in pybot/knowledge/popular/ is named
in the ask clause, or, for "Is it popular?", in the context. A negated ask ("Is chess dying?")
flips the opening Yes. Sports are left to the sports module, which has its own popular cells.

Table format (any file in pybot/knowledge/popular/ with a POPULAR list):

    {"id": "chess",
     "names": [r"chess"],              # regex fragments, whole words of the normalized text
     "not": [r"chess pieces?"],        # optional: any match drops the row
     "text": "Yes, chess is ..."}      # opens with Yes, or a neutral phrase when it depends
"""

import re

from ..compose.text import pick
from ..core import registry
from ..core.types import Candidate
from ..understanding import predicate

SCORE = 0.62     # over topical knowledge answers (0.45 to 0.6), under the area modules (0.7+)


class _Row(object):
    __slots__ = ("id", "names", "not_", "text")

    def __init__(self, raw):
        self.id = raw["id"]
        self.names = re.compile(r"(?:^| )(?:" + "|".join(raw["names"]) + r")(?= |$|\?)")
        self.not_ = re.compile(r"(?:^| )(?:" + "|".join(raw["not"]) + r")(?= |$|\?)") if raw.get("not") else None
        self.text = raw["text"]

    def match(self, text):
        """Characters matched, or 0."""
        if self.not_ is not None and self.not_.search(text):
            return 0
        return max((len(m.group(0)) for m in self.names.finditer(text)), default=0)


class Popular(object):
    name = "popular"
    keywords = frozenset(("popular", "popularity", "famous", "known", "widespread", "trendy", "demand", "thing", "big",
                          "common", "unpopular", "dying", "niche"))
    priority = 0

    def __init__(self):
        self._rows = None

    def warm(self):
        if self._rows is None:
            self._load()

    def _load(self):
        rows = []
        for mod in registry.data_modules("pybot.knowledge.popular"):
            rows.extend(_Row(raw) for raw in getattr(mod, "POPULAR", ()))
        self._rows = rows

    def _find(self, text):
        best, best_n = None, 0
        for row in self._rows:
            n = row.match(text)
            if n > best_n:
                best, best_n = row, n
        return best

    def propose(self, turn, ctx):
        if turn.qtype not in ("yesno", "opinion"):
            return []
        pred = predicate.parse(turn)
        if pred is None or pred.family != "popular":
            return []
        if self._rows is None:
            self._load()
        row = self._find(" " + (turn.focus or "") + " ")
        if row is None and pred.pronoun:
            row = self._find(turn.text)
        if row is None:
            return []
        text = pick(ctx.rng, row.text)
        return [Candidate(predicate.flip(text) if pred.neg else text, SCORE, note=row.id)]


MODULE = Popular()
