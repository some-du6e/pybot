"""Restatements mid-conversation: "I see. So, a lot of words come from other languages." or "That
makes sense. So it's like a big cycle?" The user checks what they took from the last answer, and
the reply confirms it in their own words, turned to the second person ("Exactly! It's up to you
to do your research.").

Fires only after a first turn, when the message opens with an understanding marker (I see, that
makes sense, got it, I understand) followed by "so" and a plain statement. A clause that asks
something new ("So, what about...", "So, is it...", "So how do I...") or a second sentence that
asks something goes to the modules that answer questions.
"""

import re

from ..compose.text import cap, pick
from ..core.types import Candidate

_OPEN = re.compile(r"^(?:(?:oh|ah|okay|ok|hmm|alright|right|yes|yeah|wow)[\s,.!]+)*"
                   r"(?:i see(?: what you mean)?|that makes (?:a lot of |more |perfect |total )?sense|i understand(?: now)?|"
                   r"i get it(?: now)?|got it|i think i (?:get|understand) it(?: now)?)[\s,.!]+so\b[\s,]*"
                   r"(?:basically[\s,]+|essentially[\s,]+|in other words[\s,]+|then[\s,]+)?", re.I)
_ASKS = re.compile(r"^(?:what|how|why|where|when|which|who|whom|whose|is|are|am|was|were|do|does|did|can|could|would|"
                   r"should|will|shall|may|might|have|has|had|any|anything|if|tell|please|let|just)\b"
                   r"|\b(?:can you|could you|would you|recommend|suggest|wondering|i need|i want|i would like|i'd like)\b", re.I)
_ME = [(re.compile(p, re.I), r) for p, r in (
    (r"\bI am\b", "you are"), (r"\bI['’]m\b", "you're"), (r"\bI['’]ve\b", "you've"), (r"\bI['’]ll\b", "you'll"),
    (r"\bI['’]d\b", "you'd"), (r"\bI\b", "you"), (r"\bmy\b", "your"), (r"\bme\b", "you"), (r"\bmine\b", "yours"),
    (r"\bmyself\b", "yourself"))]
_CONFIRM = ("Exactly! %s.", "Yes, exactly. %s.", "That's right! %s.")


def claim(raw):
    """What the user says they understood, in the second person, or "" when the message is not a
    restatement or asks something."""
    m = _OPEN.match(raw.strip())
    if m is None:
        return ""
    rest = raw.strip()[m.end():]
    parts = re.split(r"(?<=[.!?])\s+", rest)
    if len(parts) > 1:
        return ""
    said = parts[0].strip().rstrip(".!?").strip()
    if not 3 <= len(said.split()) <= 30 or _ASKS.search(said) or "?" in said:
        return ""
    for rx, to in _ME:
        said = rx.sub(to, said)
    return said


class Restate(object):
    name = "restate"
    keywords = frozenset(("see", "sense", "understand", "got", "get"))
    priority = 6

    def propose(self, turn, ctx):
        if not ctx.history or not turn.wordset & {"so"}:
            return []
        said = claim(turn.raw)
        if not said:
            return []
        return [Candidate(pick(ctx.rng, _CONFIRM) % cap(said), 0.92)]


MODULE = Restate()
