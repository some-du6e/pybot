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


# Topic-id heads that share follow-up questions. An answer from one area does not close with
# another area's question: a phone dropped in the sink is not asked "What kind of rice are you
# cooking?", and a cat scratching the sofa is not asked where you are traveling.
_FAMILY = {"technology": "tech", "cooking": "food", "meals": "food", "education": "edu", "school": "edu",
           "geo": "edu", "shopping": "shop", "money": "shop", "entertainment": "ent", "leisure": "ent",
           "transport": "travel", "vehicles": "travel", "hygiene": "health", "sleep": "health",
           "dreams": "health", "sports": "fitness", "hobbies": "home", "hobby": "home"}


def family(topic_id):
    """The area a topic or entry id belongs to, for matching follow-up questions."""
    head = topic_id.split(".", 1)[0]
    return _FAMILY.get(head, head)


def _words(topic_id):
    return {w[:-1] if w.endswith("s") else w for part in topic_id.split(".")[1:] for w in part.split("_")}


def same_area(answer_id, topic_id):
    """Whether the topic's question suits an answer: the same area, or an answer that names the
    topic's area or subject ("technology.apps.fitness" takes fitness questions, "hobbies.photo.
    print_home" takes those of travel.photos)."""
    want = family(topic_id)
    if any(family(part.split("_")[0]) == want for part in answer_id.split(".")):
        return True
    return bool((_words(answer_id) & _words(topic_id)) - {"general"})


def close(turn, ctx, text, ask=None, area=None):
    """`text` plus the topic's follow-up question, or `text` unchanged. An empty answer stays
    empty: answer functions return "" to step aside, and the arbiter skips empty candidates, so
    a question alone must never become the reply. `ask` (a wording or a tuple of them) replaces
    the topic's question, and "" means no question: a knowledge entry knows the right question
    for its own answer better than the area default does. `area` (the answer's id) keeps the
    topic's question off an answer from another area."""
    if not text.strip() or _ASKS_ALREADY.search(text):
        return text
    if ask is None:
        topic = _FALLBACK.topic(turn)
        if topic is None or not topic.ask:
            return text
        if area is not None and not same_area(area, topic.id):
            return text
        ask = topic.ask
    if not ask:
        return text
    ask = pick(ctx.rng, ask)
    if options(ask) & turn.wordset or len(text) + 1 + len(ask) > LIMIT:
        return text
    return text + " " + ask
