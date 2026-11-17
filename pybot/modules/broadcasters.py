"""Who shows a big event: "What channel is the Super Bowl on?", "What network broadcasts the
World Series?", "Where can I watch Wimbledon in the UK?", "Is the World Cup on Fox?", "What
channel are the Oscars on?", "How can I stream the Kentucky Derby?".

TV rights run for years, so the reply names the networks and streaming services in the US
and the UK (pybot/usual/broadcast.py), then where to check. An ask that names no event
("What channel is the game on tonight?") is the live module's; a whole sport ("Where can I
watch NFL games?") is the sports module's.
"""

import re

from ..core.types import Candidate
from ..usual import broadcast as B

SCORE = 0.88


def _rx(bodies):
    return re.compile(r"(?:^| )(?:" + "|".join(bodies) + r")(?= |$|\?)") if bodies else None


# The ask clause asks where to watch something.
_WATCH = _rx([
    r"(?:what|which) (?:tv )?(?:channels?|networks?|stations?)", r"on (?:what|which) (?:tv )?(?:channel|network|station)",
    r"(?:what|which) streaming (?:service|services|app|apps|platform|platforms)", r"broadcasts?", r"broadcasting",
    r"broadcasted", r"televised", r"televises?", r"airs", r"aired", r"airing", r"air on", r"shown on", r"showing on",
    r"shows? (?:it|the \w+(?: \w+){0,2}) (?:live|on tv)", r"who (?:shows|has the rights|carries|airs|broadcasts)",
    r"where (?:can|do|could|should|will) (?:i|we|you) (?:watch|stream|see|catch)", r"where (?:is|are) (?:it|they|the \w+(?: \w+){0,3}) (?:on|shown|broadcast|streaming)",
    r"how (?:can|do|could|will) (?:i|we) (?:watch|stream|see|catch)", r"tv rights", r"broadcast rights",
    r"(?:watch|stream|see) (?:it|them|the \w+(?: \w+){0,3}) (?:on tv|online|live|for free|without cable)",
    r"(?:is|are) (?:it|they|the \w+(?: \w+){0,3}) (?:on|streaming on|shown on) (?:tv|television|cbs|fox|nbc|abc|espn"
    r"|tnt|tbs|bbc|itv|sky|peacock|paramount|netflix|amazon|prime|hulu|youtube)",
])
_UK = _rx([r"uk", r"u k", r"united kingdom", r"britain", r"great britain", r"england", r"scotland", r"wales",
           r"british", r"london", r"bbc", r"itv", r"sky sports"])
_US = _rx([r"us", r"u s", r"you s", r"usa", r"united states", r"america", r"american"])
_ELSEWHERE = _rx([r"canada", r"australia", r"india", r"mexico", r"germany", r"france", r"spain", r"italy", r"japan",
                  r"ireland", r"brazil", r"abroad", r"overseas", r"another country", r"outside the (?:us|uk)"])


class _Event(object):
    __slots__ = ("id", "names", "not_", "us", "uk")

    def __init__(self, raw):
        self.id = raw["id"]
        self.names = _rx(raw["names"])
        self.not_ = _rx(raw.get("not", ()))
        self.us = raw.get("us")
        self.uk = raw.get("uk")

    def find(self, text):
        if self.not_ is not None and self.not_.search(text):
            return 0
        return max((len(m.group().strip()) for m in self.names.finditer(text)), default=0)


_EVENTS = [_Event(raw) for raw in B.EVENTS]


class Broadcasters(object):
    name = "broadcasters"
    keywords = frozenset("""channel channels network networks station stations broadcast broadcasts broadcasting
        broadcasted televised televise air airs aired airing shown showing shows stream streaming streamed watch
        rights tv television fox cbs nbc abc espn tnt tbs bbc itv sky peacock paramount netflix hulu youtube amazon
        prime""".split())
    priority = 4

    def answer(self, turn):
        """(event id, reply) for a where-to-watch ask about a named event, else None."""
        focus = turn.focus or turn.text
        if not _WATCH.search(focus):
            return None
        best, best_len = None, 0
        for e in _EVENTS:
            n = e.find(focus) or e.find(turn.text)
            if n > best_len:
                best, best_len = e, n
        if best is None:
            return None
        text = turn.text
        uk, us = _UK.search(text) is not None, _US.search(text) is not None
        if uk and not us:
            parts = [best.uk or "", best.us or ""]
        elif us and not uk:
            parts = [best.us or best.uk or ""]
        else:
            parts = [best.us or "", best.uk or ""]
        reply = " ".join(p for p in parts if p)
        if _ELSEWHERE.search(text):
            reply += " Elsewhere, a national broadcaster or a pay service usually holds the rights."
        return best.id, reply + " " + B.CHECK

    def propose(self, turn, ctx):
        found = self.answer(turn)
        if found is None:
            return []
        return [Candidate(found[1], SCORE, self.name, found[0])]


MODULE = Broadcasters()
