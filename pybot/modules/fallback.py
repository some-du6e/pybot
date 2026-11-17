"""Last resort when nothing else fits: a short, useful reply about the detected topic.

Topic tables live in pybot/topics/ (TOPICS lists, format in pybot/topics/__init__.py). The
reply is the matched topic's slot for the kind of ask (turn.qtype: tips, options, how-to,
yes/no, definition, ...) plus that topic's short follow-up question. Scores stay below 0.1, so
any real answer from another module wins.

Two cases keep the old ask-for-details reply, word for word: live or local asks ("next bus",
"weather today", "near me", "in my city", see understanding/live.py), where an honest reply
beats a made-up fact, and messages with no known topic.
"""

import re

from ..compose.text import cap, pick
from ..core import registry
from ..core.types import Candidate
from ..understanding import senses
from ..understanding.live import is_live
from ..understanding.normalize import normalize

GENERIC_Q = ("That's a good question. It depends on the details, so could you tell me a bit more about your situation?",
             "Good question. Can you give me a little more detail so I can point you in the right direction?")
GENERIC_S = ("That sounds interesting. Tell me more about it?",
             "I see. What would you like to know about it?")

# Which slot answers which kind of ask, best first. A slot a topic lacks falls through to the next.
SLOTS = {
    "advice": ("tip",), "opinion": ("tip", "fact"), "request": ("tip",), "statement": ("tip",),
    "howto": ("howto", "tip"),
    "list": ("list", "tip"),
    "yesno": ("yesno", "tip"),
    "definition": ("fact", "tip"), "used_for": ("fact", "tip"), "explain": ("fact", "tip"),
    "fact": ("fact", "tip"), "why": ("fact", "tip"), "comparison": ("fact", "tip"),
    "quantity": ("fact", "tip"), "when": ("fact", "tip"),
}
LIMIT = 300

_NEWS = re.compile(r"(?:^| )(?:i|we) (?:just |finally )?(?:got|adopted|bought|brought home|welcomed) (?:a |an |my |our )?(?:new |little )?"
                   r"(?:puppy|kitten|dog|cat|pet|baby|car|house|home|apartment|bike)(?= |$)"
                   r"|(?:^| )(?:i|we) (?:just )?(?:got engaged|got married|got promoted|got the job|got a new job|graduated)(?= |$)")
_POSSESSIVE = re.compile(r"'s(?= |$)")
# "I'm interested in learning more about X." parses as a statement but wants an explanation.
_LEARN = re.compile(r"(?:^| )(?:interested in|want to|would like to|keen to|hoping to) (?:learn|learning|know|knowing|find out|hear)"
                    r"(?: a bit| a little)?(?: more)? about ")


def _kind(turn):
    if turn.qtype == "statement" and _LEARN.search(turn.text):
        return "explain"
    return turn.qtype


def _forms(word):
    """A single trigger word also matches its plural."""
    if word.endswith("y") and len(word) > 2 and word[-2] not in "aeiou":
        return (word, word[:-1] + "ies")
    if word.endswith(("s", "x", "z", "ch", "sh")):
        return (word, word + "es")
    return (word, word + "s")


def _fragment(trigger):
    raw = trigger.strip()
    t = _POSSESSIVE.sub("", normalize(raw.rstrip("*"))).strip()
    head, _, last = t.rpartition(" ")
    if raw.endswith("*"):
        skip = senses.prefix_exceptions(last)
        guard = r"(?!(?:" + "|".join(map(re.escape, skip)) + r")(?= |$|\?))" if skip else ""
        return (re.escape(head) + " " if head else "") + guard + re.escape(last) + r"[a-z0-9']*"
    lasts = "|".join(re.escape(f) for f in _forms(last))
    return (re.escape(head) + " " if head else "") + "(?:" + lasts + ")"


def _group(triggers):
    """One regex for a trigger list. Longer triggers come first, so "house training" wins
    over "house" at the same position."""
    if not triggers:
        return None
    frags = sorted((_fragment(t) for t in triggers), key=lambda f: (-len(f), f))
    return re.compile(r"(?:^| )(?:" + "|".join(frags) + r")(?= |$|\?)")


class _Topic(object):
    __slots__ = ("id", "any", "also", "not_", "slots", "ask", "general", "order")

    def __init__(self, raw, order):
        self.id = raw["id"]
        self.any = _group(raw.get("any", ()))
        self.also = [_group(g) for g in raw.get("also", ()) if g]
        self.not_ = _group(raw.get("not", ()))
        self.slots = {k: raw[k] for k in ("tip", "list", "howto", "fact", "yesno") if raw.get(k)}
        self.ask = raw.get("ask") or ""
        self.general = self.id.endswith(".general")
        self.order = order

    def hits(self, seen, text, focus):
        """How specifically this topic matches, or None when it does not apply: one point per
        distinct `any` trigger matched (a quarter more per extra word, double in the ask clause)
        plus one per `also` group, then characters matched. `also` words only gate the topic,
        so broad groups don't inflate it, and a long phrase in the context can't outweigh the
        thing actually asked about. `any` and `also` match `seen`, the text with words used in
        another sense blanked (understanding/senses.py); `not` matches the plain text."""
        if self.any is None or (self.not_ is not None and self.not_.search(text)):
            return None
        found = set(m.strip() for m in self.any.findall(seen))
        if not found:
            return None
        for g in self.also:
            if g.search(seen) is None:
                return None
        points = sum((0.75 + 0.25 * len(m.split())) * (2 if (" " + m + " ") in focus else 1) for m in found)
        return points + len(self.also), sum(len(m) for m in found)


class Fallback(object):
    name = "fallback"
    always = True
    priority = -100

    def __init__(self):
        self._topics = None

    def warm(self):
        if self._topics is None:
            self._load()

    def _load(self):
        topics = []
        for mod in registry.data_modules("pybot.topics"):
            for raw in getattr(mod, "TOPICS", ()):
                if raw.get("id") and raw.get("any") and (raw.get("tip") or raw.get("fact")):
                    topics.append(_Topic(raw, len(topics)))
        self._topics = topics

    def topic(self, turn):
        """The best matching topic for this turn, or None."""
        if self._topics is None:
            self._load()
        text = _POSSESSIVE.sub("", turn.text)
        view = senses.View(text)
        focus = " " + _POSSESSIVE.sub("", turn.focus or turn.text) + " "
        wanted = SLOTS.get(_kind(turn), ("tip",))[0]
        best, best_key = None, None
        for t in self._topics:
            if t.general and wanted == "fact" and "fact" not in t.slots:
                # An area tip doesn't answer a question of fact; the honest reply does better (val).
                continue
            n = t.hits(view.text_for(t.id), text, focus)
            if n:
                # Equal matches: prefer the topic that has the slot this kind of ask wants.
                key = (not t.general, n[0], wanted in t.slots, n[1], -t.order)
                if best is None or key > best_key:
                    best, best_key = t, key
        return best

    def compose(self, turn, topic, ctx):
        slot = "tip"
        for name in SLOTS.get(_kind(turn), ("tip",)):
            if name in topic.slots:
                slot = name
                break
        if slot not in topic.slots:
            slot = "fact"
        core = pick(ctx.rng, topic.slots[slot])
        if _NEWS.search(turn.sentences[0] if turn.sentences else turn.text):
            core = "Congratulations! " + core
        ask = pick(ctx.rng, topic.ask) if topic.ask else ""
        if ask and slot != "fact" and len(core) + 1 + len(ask) <= LIMIT:
            core = core + " " + ask
        return cap(core)

    def propose(self, turn, ctx):
        topic = None if is_live(turn) else self.topic(turn)
        if topic is None:
            # Same call as before this module knew topics, so these replies do not change.
            if turn.question:
                text = pick(ctx.rng, GENERIC_Q)
            else:
                text = pick(ctx.rng, GENERIC_S)
            return [Candidate(text, 0.01)]
        return [Candidate(self.compose(turn, topic, ctx), 0.03 if topic.general else 0.05, note=topic.id)]


MODULE = Fallback()
