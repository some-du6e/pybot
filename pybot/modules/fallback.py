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

from ..compose.answer import answer_first
from ..compose.text import cap, pick
from ..core import registry
from ..core.types import Candidate
from ..understanding import predicate, senses
from ..understanding.common_words import COMMON
from ..understanding.live import is_live
from ..understanding.normalize import normalize
from . import fallback_rank
from . import fallback_triggers as triggers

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

# Sharing news earns a warm opener that names the news: "I have a new puppy at home, and..." ->
# "Congratulations on the new puppy!" (the references react this way before the advice).
_NEWS = re.compile(r"(?:^| )(?:i|we) (?:just |finally )?(?:got|adopted|bought|brought home|welcomed) (?:a |an |my |our )?(?:new |little )?"
                   r"(?P<thing>puppy|kitten|dog|cat|pet|baby|car|house|home|apartment|bike)(?= |$)(?! scan)"
                   r"|(?:^| )(?:i|we) (?:have|got) (?:a |an )(?:new|brand new) (?P<pet>puppy|kitten|dog|cat|pet|baby)(?= |$)(?! scan)"
                   r"|(?:^| )(?:i|we) (?:just )?(?:got engaged|got married|got promoted|got the job|got a new job|graduated)(?= |$)")
_POSSESSIVE = re.compile(r"'s(?= |$)")
# "I'm interested in learning more about X." parses as a statement but wants an explanation.
_LEARN = re.compile(r"(?:^| )(?:interested in|want to|would like to|keen to|hoping to) (?:learn|learning|know|knowing|find out|hear)"
                    r"(?: a bit| a little)?(?: more)? about ")


def _kind(turn):
    if turn.qtype == "statement" and _LEARN.search(turn.text):
        return "explain"
    return turn.qtype


# A plain fact ask that wants a pick ("What's the best horror movie?", "the most popular board
# game") is answered by a list of picks; other fact asks are not (see Fallback.rank).
_PICK_ASK = re.compile(r"\b(?:best|greatest|top|most popular|favou?rites?|good|great|classic|classics|must see"
                       r"|must watch|underrated|recommend\w*|worth watching|worth playing|worth reading|funniest|scariest"
                       r"|saddest)\b")

# Asks for one fact: the fact slot leads with the sentence that answers it (compose/answer.py).
# School primers hold facts, not steps, and use one text for every ask, so every ask gets it.
# Tip slots keep their order even for fact asks: reordering them lost on val (1 better, 4 worse).
_FACT_KINDS = frozenset(("fact", "quantity", "when", "definition", "used_for", "why",
                         "comparison", "explain"))


def _answers_first(turn, topic, slot):
    kind = _kind(turn)
    if slot == "fact" and kind in _FACT_KINDS:
        return True
    return topic.id.startswith("school.")


def _forms(word):
    """A single trigger word also matches its plural."""
    if word.endswith("y") and len(word) > 2 and word[-2] not in "aeiou":
        return (word, word[:-1] + "ies")
    if word.endswith(("s", "x", "z", "ch", "sh")):
        return (word, word + "es")
    return (word, word + "s")


# After a preposition inside a trigger, a determiner may follow: "driving in snow" also
# matches "driving in the snow", "kind of pet" matches "kind of a pet".
_PREP = frozenset(("in", "on", "at", "for", "of", "to", "with", "from", "into", "about"))
_DET = r"(?:(?:a|an|the|my|your|our|his|her|their|this|that|some) )?"


def _phrase(words):
    return "".join(re.escape(w) + " " + (_DET if w in _PREP else "") for w in words)


def _fragment(trigger):
    """(the trigger's regex fragment, the same fragment for fallback_triggers.Group)."""
    raw = trigger.strip()
    t = _POSSESSIVE.sub("", normalize(raw.rstrip("*"))).strip()
    words = t.split() or ["\x00"]
    head, last = words[:-1], words[-1]
    parts = [(w, w in _PREP) for w in head]
    if raw.endswith("*"):
        skip = senses.prefix_exceptions(last)
        guard = r"(?!(?:" + "|".join(map(re.escape, skip)) + r")(?= |$|\?))" if skip else ""
        return _phrase(head) + guard + re.escape(last) + r"[a-z0-9']*", triggers.Fragment(parts, stem=last, skip=skip)
    forms = _forms(last)
    lasts = "|".join(re.escape(f) for f in forms)
    return _phrase(head) + "(?:" + lasts + ")", triggers.Fragment(parts, forms=forms)


def _group(trigger_list):
    """A trigger list as one regex of its fragments would match it, longer fragments first, so
    "house training" wins over "house" at the same position. fallback_triggers.Group gives that
    regex's results without compiling it: 980 such regexes cost 0.45 s of warm()."""
    if not trigger_list:
        return None
    frags = sorted((_fragment(t) for t in trigger_list), key=lambda f: (-len(f[0]), f[0]))
    return triggers.Group([f for _, f in frags])


def _needs(trigger):
    """What a message must contain for `trigger` to match, as _fragment builds it: the words
    before the last one exactly, then the last word in one of its _forms, or as a prefix when
    it is starred. A determiner after a preposition is optional, so it is never needed. None
    when the trigger can match nothing."""
    raw = trigger.strip()
    words = _POSSESSIVE.sub("", normalize(raw.rstrip("*"))).strip().split()
    if not words:
        return None
    if raw.endswith("*"):
        return words[:-1], (), words[-1]
    return words[:-1], _forms(words[-1]), None


def _tokens(text):
    """The words a trigger can see in `text`, "?" split off as the trigger regexes allow."""
    return frozenset(text.replace("?", " ? ").split(" "))


class _Topic(object):
    __slots__ = ("id", "any", "also", "not_", "slots", "ask", "general", "picks", "order", "names", "needs")

    def __init__(self, raw, order):
        self.id = raw["id"]
        self.any = _group(raw.get("any", ()))
        self.needs = [n for n in (_needs(t) for t in raw.get("any", ())) if n]
        self.names = fallback_rank.name_words(self.id)
        self.also = [_group(g) for g in raw.get("also", ()) if g]
        self.not_ = _group(raw.get("not", ()))
        self.slots = {k: raw[k] for k in ("tip", "list", "howto", "fact", "yesno") if raw.get(k)}
        self.ask = raw.get("ask") or ""
        self.general = self.id.endswith(".general")
        self.picks = bool(raw.get("picks"))
        self.order = order

    def hits(self, seen, text):
        """What this topic matches, or None when it does not apply: the distinct `any`
        matches, the words its `also` groups matched, and the characters matched. `any` and
        `also` match `seen`, the text with words used in another sense blanked
        (understanding/senses.py); `not` matches the plain text."""
        if self.any is None or (self.not_ is not None and self.not_.search(text)):
            return None
        found = set(m.strip() for m in self.any.findall(seen))
        if not found:
            return None
        matched = set()
        for g in self.also:
            m = g.search(seen)
            if m is None:
                return None
            matched.update(m.group().split())
        for m in found:
            matched.update(m.split())
        return found, matched, sum(len(m) for m in found)


def _index(topics):
    """({word: topic indexes}, {prefix: topic indexes}). Each `any` trigger is filed under the
    rarest thing it needs (one of its exact words, its last word's forms, or a starred last
    word's prefix), avoiding COMMON words, so a topic is tested only when one of its triggers
    could match."""
    df = {}
    for t in topics:
        for head, forms, star in t.needs:
            for key in set(head) | set(forms) | ({"*" + star} if star else set()):
                df[key] = df.get(key, 0) + 1
    by_word, by_prefix = {}, {}
    for i, t in enumerate(topics):
        for head, forms, star in t.needs:
            options = [(w in COMMON, df[w], 0, (w,)) for w in head]
            options.append((star in COMMON, df["*" + star], 1, (star,)) if star else
                           (all(f in COMMON for f in forms), sum(df[f] for f in set(forms)), 0, forms))
            _, _, kind, keys = min(options)
            for key in keys:
                (by_prefix if kind else by_word).setdefault(key, set()).add(i)
    return by_word, by_prefix


class Fallback(object):
    name = "fallback"
    always = True
    priority = -100

    def __init__(self):
        self._topics = None
        self._by_word = {}
        self._by_prefix = {}

    def warm(self):
        if self._topics is None:
            self._load()

    def _load(self):
        topics, cells, picks = [], {}, set()
        for mod in registry.data_modules("pybot.topics"):
            for raw in getattr(mod, "TOPICS", ()):
                if raw.get("id") and raw.get("any") and (raw.get("tip") or raw.get("fact")):
                    topics.append(_Topic(raw, len(topics)))
            for tid, c in getattr(mod, "YESNO", {}).items():
                cells.setdefault(tid, {}).update(c)
            picks.update(getattr(mod, "PICKS", ()))    # topics/picks.py
        for t in topics:
            t.picks = t.picks or t.id in picks
            # yes/no cells by predicate (pybot/topics/verdicts/, see understanding/predicate.py)
            slot = cells.get(t.id) or t.slots.get("yesno")
            if slot:
                t.slots["yesno"] = predicate.Cells(slot, _group)
        self._by_word, self._by_prefix = _index(topics)
        self._topics = topics

    def _candidates(self, text):
        """Indexes of the topics whose triggers can match `text`, in table order: every topic
        rank() would find, without running each topic's regex on every message."""
        found = set()
        for w in _tokens(text):
            s = self._by_word.get(w)
            if s:
                found.update(s)
            for k in range(1, len(w) + 1):
                s = self._by_prefix.get(w[:k])
                if s:
                    found.update(s)
        return sorted(found)

    def rank(self, turn):
        """[(key, topic)] for every topic that matches this turn, best first. Points: one per
        distinct `any` match (a quarter more per extra word, double when it is part of the
        ask), plus one per `also` group. `also` words only gate the topic, so broad groups
        don't inflate it, and a long phrase in the context can't outweigh the thing actually
        asked about. The other signals are explained in fallback_rank.py."""
        if self._topics is None:
            self._load()
        text = _POSSESSIVE.sub("", turn.text)
        view = senses.View(text)
        focus = " " + _POSSESSIVE.sub("", turn.focus or turn.text) + " "
        wanted = SLOTS.get(_kind(turn), ("tip",))[0]
        pred = predicate.parse(turn) if wanted == "yesno" else None
        sig = fallback_rank.Signals(text, focus, turn.text, " " + (turn.focus or turn.text) + " ", turn.question)
        picking = _kind(turn) == "fact" and _PICK_ASK.search(focus) is not None
        found = []
        for i in self._candidates(text):
            t = self._topics[i]
            if t.general and wanted == "fact" and "fact" not in t.slots:
                # An area tip doesn't answer a question of fact; the honest reply does better (val).
                continue
            if t.picks and wanted == "fact" and "fact" not in t.slots and not picking:
                continue    # nor does a list of picks ("Who directed Jurassic Park?" got films)
            if t.picks and wanted == "yesno" and not predicate.fits(t.slots.get("yesno"), turn, pred):
                continue    # nor a yes/no ask its cells don't cover ("Is it weird to go alone?")
            h = t.hits(view.text_for(t.id), text)
            if h:
                found.append((t, h))
        phrases = [" " + m + " " for _, h in found for m in h[0] if (" " + m + " ") in sig.head]
        out = []
        for t, (matches, matched, chars) in found:
            points = len(t.also)
            in_head = 0
            in_focus = False
            for m in matches:
                asked = sig.asked(m, phrases)
                points += (0.75 + 0.25 * len(m.split())) * (2 if asked else 1)
                in_head += asked and (" " + m + " ") in sig.head
                in_focus = in_focus or (" " + m + " ") in focus
            about = sig.subj is not None and sig.about(t, matched)
            has = predicate.fits(t.slots.get("yesno"), turn, pred) if wanted == "yesno" else wanted in t.slots
            # A topic matched only by context words that ignores the owned subject ("my puppy",
            # "my laptop") ranks below every topic about it. Equal points prefer the slot this
            # kind of ask wants, then the narrower topic (more `also` gates: anniversary x
            # celebrate over celebrate), then matches in the head of the ask ("common injuries
            # | for runners"), then a topic about the family member the message is about.
            key = (about or in_focus or not sig.strong, not t.general, points, has, len(t.also),
                   in_head, about, chars, -t.order)
            out.append((key, t))
        out.sort(key=lambda kt: kt[0], reverse=True)
        return out

    def topic(self, turn):
        """The best matching topic for this turn, or None."""
        ranked = self.rank(turn)
        return ranked[0][1] if ranked else None

    def compose(self, turn, topic, ctx):
        slot, core = "tip", None
        for name in SLOTS.get(_kind(turn), ("tip",)):
            if name == "yesno":
                core = predicate.cell(topic.slots.get("yesno"), turn, ctx.rng)
                if core is None:
                    continue    # no cell for this predicate: the next slot answers
            if name in topic.slots:
                slot = name
                break
        if slot not in topic.slots:
            slot = "fact"
        if core is None:
            core = pick(ctx.rng, topic.slots[slot])
            if _answers_first(turn, topic, slot):
                core = answer_first(core, turn, LIMIT)
        news = _NEWS.search(turn.sentences[0] if turn.sentences else turn.text)
        if news:
            thing = news.group("thing") or news.group("pet")
            core = ("Congratulations on the new %s! " % thing if thing else "Congratulations! ") + core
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
