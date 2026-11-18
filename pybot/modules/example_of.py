"""Asks for an example of a concept: "Can you give me an example of a plant adaptation?", "What's
an example of weathering?", "Can you give me another example of a simile?", and a bare "Can you
give me an example?" after a turn about one (task #754).

Main gave these the bare fallback or the concept's definition. The reply names one example in
its first sentence and says why it fits, then names a second one. "Another example" skips the
examples the conversation's replies already named, and "some examples" gets two explained ones.
A bare ask takes the concept from the earlier user messages, most recent first.

Concepts and their examples are data in pybot/examples_of/ (EXAMPLES lists):

    {"id": "rocks.sedimentary",
     "any": ["sedimentary rock*", "sedimentary"],   # whole words on the normalized message; * = any ending
     "examples": [("limestone", "Limestone is a classic one: ..."), ...]}   # (name, sentence)

The name is what "another example" looks for in earlier replies. It fires only mid-conversation
for now (ctx.history is not empty), so single replies do not change.
"""

import re

from ..core import registry
from ..core.types import Candidate
from ..understanding.normalize import make_turn, normalize

NAME = "example_of"
SCORE = 0.88        # "an example of X" with X in the table: the ask names exactly what it wants
SCORE_BARE = 0.8    # "Can you give me an example?" about the concept of an earlier message
EARLIER = 2         # earlier user messages a bare ask takes its concept from
LIMIT = 420

# On the normalized message.
_OF = re.compile(r"\b(?:examples?|instances?) (?:of|for) (?P<x>[^?.!]+)")
_BARE = re.compile(r"\b(?:an?|one|another|some|more|other|a few|few|two|three|any|good|simple|real|"
                   r"different|specific|common|everyday|real life|real world|quick) (?:\w+ )?examples?\b"
                   r"|\bfor (?:example|instance)\b|^examples?\b")
_ANOTHER = re.compile(r"\b(?:another|other|more|different|else|new|second|next)\b")
_MANY = re.compile(r"\bexamples\b|\b(?:some|a few|few|two|three|several|any) (?:\w+ )?examples?\b")
# Not a concept ask: "example of how to ...", "an example of what you mean".
_HOW = re.compile(r"^(?:how|what you|what i|when|where|why|who|this|that|it|them|these|those)\b")

# Kinds of earlier turn (Turn.qtype) a bare "Can you give me an example?" can take its concept from.
_CONCEPT_ASKS = frozenset(("definition", "explain", "fact", "why", "comparison", "used_for"))

_rows = None


def _pattern(phrase):
    words = normalize(phrase.rstrip("*")).split()
    body = r"\s+".join(re.escape(w) for w in words)
    return re.compile(r"(?:^| )" + body + (r"[a-z]*" if phrase.endswith("*") else "") + r"(?= |$)")


def _load():
    global _rows
    if _rows is None:
        rows = []
        for mod in registry.data_modules("pybot.examples_of"):
            for raw in getattr(mod, "EXAMPLES", ()):
                pats = [(_pattern(p), len(p.split())) for p in raw["any"]]
                nots = [_pattern(p) for p in raw.get("not", ())]
                rows.append((raw["id"], pats, nots, [(normalize(n), s) for n, s in raw["examples"]]))
        _rows = rows
    return _rows


def concept(text):
    """The table row whose trigger fits the text best (more trigger words win), or None."""
    best, best_key = None, None
    for rid, pats, nots, examples in _load():
        n = max((k for p, k in pats if p.search(text)), default=0)
        if n and any(p.search(text) for p in nots):
            continue
        if n and (best_key is None or n > best_key):
            best, best_key = (rid, examples), n
    return best


def compose(examples, said, many, another):
    """The reply: the first example not named in `said`, explained, then one or two more. A
    name-only example (its text has no full stop) is only ever named in the closing sentence.
    When every explained example was named already, a plain ask gets the first one anyway (an
    earlier definition may have named it in passing) and "another" gets a name-only one."""
    fresh = [(n, s) for n, s in examples if (" " + n + " ") not in said]
    full = [e for e in fresh if _sentence(e[1])]
    if not full and not another:
        fresh = list(examples)
        full = [e for e in fresh if _sentence(e[1])]
    if not full:
        names = [s for n, s in fresh if not _sentence(s)]
        return ("Another one is %s." % names[0]) if names else ""
    parts = [full[0][1]]
    if many and len(full) > 1:
        parts.append(full[1][1])
    named = " " + normalize(" ".join(parts)) + " "
    # Closing names: name-only examples (written as display phrases) the reply has not mentioned yet.
    rest = [s for n, s in fresh if not _sentence(s) and (" " + n + " ") not in named]
    if rest:
        tail = ("Others include %s." % " and ".join(rest[:2])) if many else ("Another one is %s." % rest[0])
        if len(" ".join(parts)) + 1 + len(tail) <= LIMIT:
            parts.append(tail)
    return " ".join(parts)


def _sentence(text):
    """Whether an example's text is a full sentence rather than a bare name."""
    return text.endswith((".", ".\""))


class ExampleOf(object):
    name = NAME
    keywords = frozenset(("example", "examples", "instance", "instances"))
    priority = 0

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        if not ctx.history:
            return []
        text = turn.text
        m = _OF.search(text)
        row, score = None, SCORE
        if m is not None:
            x = m.group("x").strip()
            if _HOW.match(x):
                return []
            row = concept(" " + x + " ")
        elif _BARE.search(text):
            for u, _ in reversed(ctx.history[-EARLIER:]):
                earlier = make_turn(u or "")
                # Only a turn about a concept ("What is friction?"), not a plan that happens to
                # use a trigger word ("We're starting a new family tradition").
                if earlier.qtype in _CONCEPT_ASKS or _OF.search(earlier.text):
                    row = concept(" " + earlier.text + " ")
                if row is not None:
                    break
            score = SCORE_BARE
        if row is None:
            return []
        said = " " + " ".join(normalize(r or "") for _, r in ctx.history) + " "
        another = bool(_ANOTHER.search(text))
        reply = compose(row[1], said, bool(_MANY.search(text)) and not another, another)
        if not reply:
            return []
        return [Candidate(reply, score, NAME, row[0])]


MODULE = ExampleOf()
