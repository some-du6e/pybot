"""Answer from knowledge entries (pybot/knowledge/**/*.py, ENTRIES lists).

Entry format (see SWARM.md for guidance):

    {"id": "pets.dogs.potty_training",                 # unique, dotted
     "any": ["potty train*", "house train*", "housebreak*"],   # at least one must match
     "also": [["dog", "dogs", "puppy", "puppies"]],    # optional; each group needs one match
     "not": ["cat", "cats"],                           # optional; none may match
     "answers": ["Take your puppy out first thing in the morning...", "..."],  # variants
     "weight": 0.0}                                    # optional, -0.2 .. +0.2

Phrases are matched as whole words on the normalized message (lowercase, contractions
expanded: write "do not", not "don't"). A trailing * matches any ending of the last word:
"train*" matches train, trains, trained, training. An answer may also be a function
(turn, ctx) -> str for replies that need the user's own words.
"""

import re

from ..compose.text import pick
from ..core import registry
from ..core.types import Candidate
from ..understanding import senses
from ..understanding.normalize import normalize
from . import follow_up

# Kinds of ask (Turn.qtype) that want a fact, so the answer gets no follow-up question.
FACT_ASKS = frozenset(("definition", "used_for", "explain", "fact", "why", "comparison", "quantity", "when"))


class _Phrase(object):
    __slots__ = ("text", "star", "nwords", "_rx")

    def __init__(self, raw):
        raw = raw.strip()
        self.star = raw.endswith("*")
        self.text = normalize(raw.rstrip("*"))
        self.nwords = len(self.text.split())
        self._rx = None
        if self.star and self.text:
            head, _, last = self.text.rpartition(" ")
            skip = senses.prefix_exceptions(last)  # "tent*" must not match "tenth"
            guard = r"(?!(?:" + "|".join(map(re.escape, skip)) + r")(?= |$))" if skip else ""
            self._rx = re.compile(r"(?:^| )" + (re.escape(head) + " " if head else "") + guard
                                  + re.escape(last) + r"[a-z0-9']*(?= |$)")

    def fixed_words(self):
        """Words that must appear exactly (a starred last word is only a prefix)."""
        words = self.text.split()
        return words[:-1] if self.star else words

    def match(self, turn, seen=None):
        """`seen` is (text, padded) as the entry sees the message (senses.View), else the turn's."""
        if not self.text:
            return False
        text, padded = seen or (turn.text, turn.padded)
        if not self.star:
            return (" " + self.text + " ") in padded
        return self._rx.search(text) is not None


class _Entry(object):
    __slots__ = ("id", "any", "also", "not_", "answers", "weight")

    def __init__(self, e):
        self.id = e.get("id") or e.get("source", "?")
        self.any = [_Phrase(p) for p in e.get("any", ())]
        self.also = [[_Phrase(p) for p in group] for group in e.get("also", ())]
        self.not_ = [_Phrase(p) for p in e.get("not", ())]
        self.answers = list(e.get("answers", ()))
        self.weight = max(-0.2, min(0.2, float(e.get("weight", 0.0))))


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
        """Index each trigger phrase under its rarest exact word (or, for a single starred word,
        its prefix), so common words like "how" or "my" do not make every entry a candidate.
        Built in locals and published at the end, so an interrupted load leaves nothing half-built."""
        entries = [e for e in (_Entry(raw) for raw in registry.knowledge_entries()) if e.any and e.answers]
        df = {}
        for e in entries:
            for p in e.any:
                for w in set(p.fixed_words()):
                    df[w] = df.get(w, 0) + 1
        exact, prefix = {}, {}
        for idx, e in enumerate(entries):
            for p in e.any:
                fixed = p.fixed_words()
                if fixed:
                    key = min(fixed, key=lambda w: (df.get(w, 0), w))
                    exact.setdefault(key, set()).add(idx)
                elif p.text:
                    prefix.setdefault(p.text, set()).add(idx)
        self._exact, self._prefix = exact, prefix
        self._entries = entries

    def _candidates(self, turn):
        found = set()
        for w in turn.wordset:
            s = self._exact.get(w)
            if s:
                found |= s
            for k in range(2, len(w) + 1):
                s = self._prefix.get(w[:k])
                if s:
                    found |= s
        return found

    def propose(self, turn, ctx):
        if self._entries is None:
            self._load()
        best = None
        view = senses.View(turn.text)  # words used in another sense can not pick or gate an entry
        for idx in sorted(self._candidates(turn)):
            e = self._entries[idx]
            seen = view.pair_for(e.id)
            hits = [p for p in e.any if p.match(turn, seen)]
            if not hits:
                continue
            if any(p.match(turn) for p in e.not_):
                continue
            groups = 0
            ok = True
            for group in e.also:
                if any(p.match(turn, seen) for p in group):
                    groups += 1
                else:
                    ok = False
                    break
            if not ok:
                continue
            longest = max(p.nwords for p in hits)
            score = 0.45 + min(0.2, 0.1 * (len(hits) - 1)) + min(0.2, 0.1 * groups) + min(0.1, 0.02 * longest) + e.weight
            score = max(0.3, min(0.92, score))
            # Ties go to the more specific entry (more matched words and groups, fewer triggers), then id.
            key = (round(score, 6), sum(p.nwords for p in hits) + groups, -len(e.any), e.id)
            if best is None or key > best[0]:
                best = (key, e)
        if best is None:
            return []
        score, e = best[0][0], best[1]
        ans = pick(ctx.rng, e.answers)
        if callable(ans):
            ans = ans(turn, ctx)
        if turn.qtype not in FACT_ASKS:
            # Advice and list answers close with the topic's follow-up question, as fallback tips
            # do; facts don't: val +0.12, dev +0.06 (docs/generalization.md).
            ans = follow_up.close(turn, ctx, ans)
        return [Candidate(ans, score, self.name, e.id)]


MODULE = Knowledge()
