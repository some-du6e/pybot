"""Dreams by theme: "I keep dreaming that I'm falling. What does it mean?", "Do people often dream
about being chased?", "Why can't I remember my dreams?", "How do I stop having nightmares?"

The theme comes from the part of the message that tells the dream (from "dream", "dreamt" or
"nightmare" to the end of that sentence), so "I'm flying to Paris tomorrow. Last night I dreamt my
teeth fell out" is a teeth dream. The ask picks the wording: what it means (the theme's text),
whether it's common ("Yes, ..."), or how to stop it (advice for recurring dreams and nightmares).
Dream asks with no theme ("Why do we dream?") answer from ASKS. Data in
pybot/knowledge/sleep/dreams.py. Other senses ("my dream job", "dream of becoming a vet") and
animals' or babies' dreams are left alone.

Scores: 0.74 with a theme, above the sleep aspect table (0.72) and the dreams topic fallback;
0.7 for a dream ask without one, unless its row sets "score" (a dream journal: 0.74).
"""

import re

from ..core.types import Candidate
from ..knowledge.sleep import dreams as _data

SCORE_THEME = 0.74
SCORE_ASK = 0.7


def _rx(body):
    return re.compile(r"(?:^| )(?:" + body + r")(?= |$)")


DREAM = _rx(r"dream|dreams|dreamt|dreamed|dreaming|nightmares?")
NOT = _rx(r"dream (?:job|jobs|vacation|holiday|home|house|car|wedding|trip|destination|team|school|college|career|life"
          r"|role|kitchen|garden|come true|big)|dreams? come true|dream(?:ing)? of (?:becoming|being|owning|opening"
          r"|starting|visiting|going|traveling|travelling|having|getting|moving|living|working)|my dream is"
          r"|(?:his|her|their|our|my|your|a|the) dream (?:of|to|is)|american dream|pipe dream|day ?dream\w*"
          r"|dream ?catchers?|follow (?:my|your|their) dreams?|living the dream|achieve (?:my|your|their) dreams?"
          r"|dream team|dreamworks|dreamy|dogs?|cats?|pupp(?:y|ies)|kittens?|pets?|animals?|bab(?:y|ies)|infants?"
          r"|toddlers?")
_STOP = _rx(r"stop|stopping|get rid of|prevent|avoid|make (?:it|them) stop|have (?:fewer|less)|how (?:do|can) i not"
            r"|cure|end them|deal with|cope with|what (?:can|should) i do|any (?:tips|advice|ideas)|help me")
_COMMON = _rx(r"common|normal|often|usual|typical|do (?:other |most |a lot of |lots of |many )?people|does everyone"
              r"|lots? of people|many people|most people|everyone|everybody|others|anyone else|just me")
_RECURRING = _rx(r"recurring|same dream|same nightmare|(?:keep|keeps|kept) (?:having|getting|dreaming)"
                 r"|again and again|over and over|every night|for (?:weeks|months|years)")
_RECUR_NOTE = " A dream that keeps coming back often fades once the worry behind it is dealt with."


class _Theme(object):
    __slots__ = ("id", "rx", "not_", "text", "cultures")

    def __init__(self, row):
        self.id = row["id"]
        self.rx = _rx(row["theme"])
        self.not_ = _rx(row["not"]) if row.get("not") else None
        self.text = row["text"]
        self.cultures = [(_rx(rx), text) for rx, text in row.get("cultures", ())]

    def culture(self, story):
        """What cultures make of this dream ("teeth falling out means a death"), or None."""
        for rx, text in self.cultures:
            if rx.search(story):
                return text
        return None


class _Ask(object):
    __slots__ = ("id", "rx", "also", "text", "stop", "score")

    def __init__(self, row):
        self.id = row["id"]
        self.rx = _rx(row["ask"])
        self.also = _rx(row["also"]) if row.get("also") else None
        self.text = row["text"]
        self.stop = row.get("stop", "")
        self.score = row.get("score", SCORE_ASK)

    def matches(self, where):
        return self.rx.search(where) is not None and (self.also is None or self.also.search(where) is not None)


THEMES = [_Theme(r) for r in _data.THEMES]
ASKS = [_Ask(r) for r in _data.ASKS]
_BY_ID = dict((a.id, a) for a in ASKS)
# Asks about something other than what the dream means beat its theme: "My grandma says dreams of teeth
# falling out mean someone will die. Is that a belief in other cultures too?", "I keep dreaming I'm flying.
# Can I learn to control it?"
_OWN = [a for a in ASKS if a.id in ("dreams.die_myth", "dreams.landing", "dreams.journal_blank", "dreams.lucid",
                                    "dreams.journal",
                                    "dreams.cultures", "dreams.theories",
                                    "dreams.future", "dreams.recall", "dreams.food", "dreams.blind", "dreams.colour",
                                    "dreams.length", "dreams.faces")]


# The ask is about the jolt the dream ends with, told before it ("I fall and jerk awake right before I hit the
# ground. What causes that?"): sleep.landing answers it, not what falling means.
_JOLT = _rx(r"jerk\w*|jolt\w*|twitch\w*|startl\w*|(?:wake|wakes|waking|woke) (?:\w+ )?up|what (?:causes|makes|triggers)"
            r" (?:that|this|it)|why (?:does|do|did|is) (?:that|this|it)(?: happen\w*)?|how come")


def told(turn):
    """The part of the message that tells the dream: from the first dream word to the end of each
    sentence that has one."""
    parts = []
    for s in turn.sentences or (turn.text,):
        m = DREAM.search(s)
        if m:
            parts.append(s[m.start():])
    return " ".join(parts)


def _lower_first(text):
    return text[:1].lower() + text[1:]


class SleepDreams(object):
    name = "sleep_dreams"
    keywords = frozenset(("dream", "dreams", "dreamt", "dreamed", "dreaming", "nightmare", "nightmares"))
    priority = 0

    def propose(self, turn, ctx):
        text = turn.text
        if not DREAM.search(text) or NOT.search(text):
            return []
        focus = turn.focus or text
        # "I want to try lucid dreaming. Can a dream diary help?": the goal told before the ask is the point,
        # and the lucid answer covers the journal
        if _BY_ID["dreams.lucid"].matches(text) and _BY_ID["dreams.journal"].matches(focus):
            lucid = _BY_ID["dreams.lucid"]
            return [Candidate(lucid.text, lucid.score, self.name, lucid.id)]
        story = told(turn)
        stop = _STOP.search(focus) is not None
        theme = None
        for t in THEMES:
            if t.rx.search(story) and not (t.not_ is not None and t.not_.search(story)):
                theme = t
                break
        if theme is not None:
            for a in _OWN:
                if a.matches(focus):
                    own = theme.culture(story) if a.id == "dreams.cultures" else None
                    if own:
                        return [Candidate(own, SCORE_THEME, self.name, theme.id + ":cultures")]
                    return [Candidate(a.text, SCORE_THEME, self.name, a.id)]
            land = _BY_ID["dreams.landing"]
            if land.matches(text) and _JOLT.search(focus):
                return [Candidate(land.text, SCORE_THEME, self.name, land.id)]
        if theme is not None and not stop:
            ans = theme.text
            if _COMMON.search(focus):
                ans = "Yes, " + _lower_first(ans)
            elif _RECURRING.search(text) and len(ans) + len(_RECUR_NOTE) <= 380:
                ans += _RECUR_NOTE
            return [Candidate(ans, SCORE_THEME, self.name, theme.id)]
        if stop and theme is None:
            # "I want to start a dream diary. Any tips?" asks how to keep one, not how to stop dreaming:
            # rows with a score of their own answer before the stop advice.
            for where in (focus, text):
                for a in ASKS:
                    if a.score > SCORE_ASK and a.matches(where):
                        return [Candidate(a.text, a.score, self.name, a.id)]
        if stop:
            row = _BY_ID["dreams.nightmares"] if _BY_ID["dreams.nightmares"].rx.search(text) else _BY_ID[
                "dreams.recurring"]
            return [Candidate(row.stop, SCORE_THEME if theme else SCORE_ASK, self.name, row.id + ":stop")]
        for where in (focus, text):
            for a in ASKS:
                if a.matches(where):
                    return [Candidate(a.text, a.score, self.name, a.id)]
        return []


MODULE = SleepDreams()
