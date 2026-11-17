"""The follow-up question that closes a reply: the `ask` of the message's topic in pybot/topics/,
which the topic fallback adds to its tips. Examples lists and knowledge answers to advice asks
close with it too (docs/generalization.md: it gained on val for tips, lists and advice answers).

No question is added when the reply already asks or invites something ("Tell me a genre you
enjoy..."), when it would push the reply past LIMIT characters, or when the question offers a
choice the user already made ("I want a creative hobby" skips "creative, active or relaxing?").
Not a module: it has no MODULE, so the registry does not run it.
"""

import re

from ..compose.text import pick
from ..understanding.normalize import normalize
from .fallback import MODULE as _FALLBACK

LIMIT = 450

_ASKS_ALREADY = re.compile(r"\?|\b(?:tell me|let me know)\b", re.I)
# The options a choice question offers: the word before a comma or "or", the word after "or".
_OPTION = re.compile(r"(\w+)(?=,(?! and)| or )| or (?:a |an |the |just |maybe )?(\w+)")
_NOT_OPTIONS = frozenset("""
    a an and any anything both do else for in is it just less maybe more most much of on one or
    other own some something the to with you your
""".split())


def options(ask):
    """The words a choice question offers: "creative, active or relaxing?" -> those three."""
    return {normalize(a or b) for a, b in _OPTION.findall(ask.lower())} - _NOT_OPTIONS


def close(turn, ctx, text, ask=None):
    """`text` plus the topic's follow-up question, or `text` unchanged. An empty answer stays
    empty: answer functions return "" to step aside, and the arbiter skips empty candidates, so
    a question alone must never become the reply. `ask` (a wording or a tuple of them) replaces
    the topic's question, and "" means no question: a knowledge entry knows the right question
    for its own answer better than the area default does."""
    if not text.strip() or _ASKS_ALREADY.search(text):
        return text
    if ask is None:
        topic = _FALLBACK.topic(turn)
        if topic is None or not topic.ask:
            return text
        ask = topic.ask
    if not ask:
        return text
    ask = pick(ctx.rng, ask)
    if options(ask) & turn.wordset or len(text) + 1 + len(ask) > LIMIT:
        return text
    return text + " " + ask
