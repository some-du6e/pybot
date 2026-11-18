"""Arithmetic: "what is 12 times 8?", "what's 20% of 150?", "square root of 81", "half of 3/4",
"count to 20", "count by 5s", "what comes next: 3, 6, 9, 12?", "what comes after 99?".

The parsing and wording live in pybot/maths/ (calc.py, explain.py, sequences.py); this module
only routes and scores. It speaks only when a clause is wholly a sum, a count or a pattern ask,
so numbers in stories ("I have 2 kids and 3 dogs"), ages, clock times, dates, scores and
formations ("a 4-4-2") get nothing from it. Replies lead with the answer and add one line of
working. Counting in other languages covers 1 to 10 (1 to 20 for Spanish, French, German and
Italian). Primes, factors, rounding, Roman numerals and number words are not handled here."""

import re

from ..core.types import Candidate
from ..maths import calc, explain, sequences, stories
from ..maths.numbers import NUMBER_WORDS
from ..understanding.lead_in import strip_acks

SCORE = 0.95
SCORE_STORY = 0.9
SCORE_UNSURE = 0.6

# Digits survive normalization as words ("12 + 8" -> "12 8"), so the module routes on number words.
_NUMBERS = (frozenset(str(n) for n in range(10001)) | frozenset(str(n * 100) for n in range(1001))
            | frozenset(str(n * 1000) for n in range(1001))
            | frozenset("%dx%d" % (a, b) for a in range(21) for b in range(21)))
_CUES = frozenset("""plus minus times multiplied multiply divided divide squared cubed sqrt root percent
half double twice triple sum product quotient average mean median count counting next pattern sequence
series subtract add x twos threes fives tens""".split())

_COUNTING = frozenset(("count", "counting"))
_ABOUT_LEAD = re.compile(r"^\s*(?:and |so |ok |okay )?(?:what|how) about\s+", re.I)
_SENTENCE = re.compile(r"(?<=[!?])\s+|(?<=\.)\s+|\n+")


def _clauses(raw):
    return [c for c in _SENTENCE.split(raw) if c.strip()]


class Arithmetic(object):
    name = "arithmetic"
    keywords = _NUMBERS | NUMBER_WORDS | _CUES
    priority = 5

    def propose(self, turn, ctx):
        try:
            return self._propose(turn)
        except (ArithmeticError, ValueError, IndexError, KeyError, TypeError, AttributeError,
                RecursionError):
            return []

    def _propose(self, turn):
        raw = turn.raw or ""
        words = turn.wordset
        if len(raw) > 400 or not (re.search(r"\d", raw) or words & NUMBER_WORDS or words & _COUNTING):
            return []
        if "count" in words or "counting" in words:
            text = sequences.count_reply(raw)
            if text:
                return [Candidate(text, SCORE, self.name, "arithmetic.count")]
        # A follow-up may open with "That makes sense." or "What about" before the pattern or the
        # "what comes after" ask.
        core = _ABOUT_LEAD.sub("", strip_acks(raw))
        if len(re.findall(r"\d+", raw)) >= 3 or len(words & NUMBER_WORDS) >= 3:
            text = sequences.pattern_reply(core)
            if text:
                sure = not text.startswith("I can't see")
                return [Candidate(text, SCORE if sure else SCORE_UNSURE, self.name, "arithmetic.pattern")]
        if words & {"after", "before", "between"}:
            text = sequences.neighbor_reply(core)
            if text:
                return [Candidate(text, SCORE, self.name, "arithmetic.neighbor")]
        if "out" in words or "/" in raw:
            res = calc.story_percent(raw)
            if res is not None:
                return [Candidate(explain.reply(res, raw.lower()), SCORE, self.name, "arithmetic.score")]
        for clause in _clauses(raw):
            res = calc.analyze(clause)
            if res is None:
                continue
            text = explain.reply(res, clause.lower())
            if text:
                return [Candidate(text, SCORE, self.name, "arithmetic." + res.kind)]
        text = stories.story_reply(raw)
        if text:
            return [Candidate(text, SCORE_STORY, self.name, "arithmetic.story")]
        return []


MODULE = Arithmetic()
