"""Sunrise, sunset and day length by month, season and place: "What time does the sun set in
the winter?", "When does it get dark in December?", "What time is sunrise in the summer?",
"How many hours of daylight are there in winter?", "When is the shortest day of the year?",
"When do the days start getting longer?", "When is the earliest sunset?", "What time does the
sun set in Iceland in the summer?".

The yearly pattern is stable, so the reply gives the times for the month, season or place
asked (pybot/usual/daylight.py). An ask about today ("What time is sunset today?", "this
week") or with no month, season or place ("What time does the sun set?") is the live
module's; a why ask ("Why are winter days shorter?") is the seasons knowledge entry's.
"""

import re

from ..core.types import Candidate
from ..understanding.live import here_and_now
from ..usual import daylight as D

SCORE = 0.86


def _rx(bodies):
    return re.compile(r"(?:^| )(?:" + "|".join(bodies) + r")(?= |$|\?)")


_KINDS = [
    ("sunset", _rx([r"sun ?sets?", r"sun setting", r"sundown", r"sun go(?:es)? down", r"sun going down",
                    r"gets? dark", r"getting dark", r"dark (?:outside|out)", r"dusk", r"nightfall"])),
    ("sunrise", _rx([r"sun ?rises?", r"sun rising", r"sun comes? up", r"sun coming up", r"gets? light",
                     r"getting light", r"light (?:outside|out) in the morning", r"dawn", r"daybreak", r"first light"])),
    ("length", _rx([r"hours of (?:day ?light|sun ?light|sunshine|light)", r"daylight hours", r"day ?length",
                    r"(?:how long|how short) (?:is|are) (?:the )?days?", r"length of (?:the )?days?",
                    r"how much (?:day ?light|sun ?light)"])),
]
# "The shortest day trip", "the longest day of the week": not about daylight.
_NOT_DAY = r"(?! (?:trips?|hikes?|tours?|jobs?|shifts?|of (?:the|my|our) (?:week|month|trip|vacation)|to|at work|in history))"
# Year-round asks that need no month or season.
_FACTS = [
    ("earliest_sunset", _rx([r"earliest sunsets?", r"sun sets? (?:the )?earliest", r"earliest (?:time )?(?:the )?sun sets"])),
    ("latest_sunset", _rx([r"latest sunsets?", r"sun sets? (?:the )?latest", r"latest (?:time )?(?:the )?sun sets"])),
    ("latest_sunrise", _rx([r"latest sunrises?", r"sun rises? (?:the )?latest", r"darkest mornings?"])),
    ("earliest_sunrise", _rx([r"earliest sunrises?", r"sun rises? (?:the )?earliest"])),
    ("shortest", _rx([r"shortest days?" + _NOT_DAY, r"darkest days?" + _NOT_DAY, r"winter solstice",
                      r"least (?:amount of )?daylight"])),
    ("longest", _rx([r"longest days?" + _NOT_DAY, r"summer solstice", r"most (?:amount of )?daylight"])),
    ("longer", _rx([r"days? (?:start |begin )?(?:to )?(?:get|getting|grow|growing) longer", r"days are getting longer",
                    r"evenings? (?:start )?(?:get|getting) lighter", r"lighter evenings"])),
    ("shorter", _rx([r"days? (?:start |begin )?(?:to )?(?:get|getting) shorter", r"days are getting shorter",
                     r"evenings? (?:start )?(?:get|getting) darker"])),
]
_SEASONS = [
    ("winter", _rx([r"winter\w*", r"december", r"january", r"february", r"christmas"])),
    ("summer", _rx([r"summer\w*", r"june", r"july", r"august"])),
    ("spring", _rx([r"spring\w*", r"march", r"april", r"may"])),
    ("fall", _rx([r"fall", r"autumn\w*", r"september", r"october", r"november", r"halloween", r"thanksgiving"])),
]
_MONTH = _rx([m.lower() for m in D.MONTHS] + [r"jan", r"feb", r"apr", r"jun", r"jul", r"aug", r"sept?", r"oct",
                                                  r"nov", r"dec"])
_SHORT = {"jan": 1, "feb": 2, "apr": 4, "jun": 6, "jul": 7, "aug": 8, "sep": 9, "sept": 9, "oct": 10, "nov": 11,
          "dec": 12}
_REGIONS = [(r["id"], _rx(r["names"]), r) for r in D.REGIONS]
_UK = _rx([r"uk", r"u k", r"united kingdom", r"britain", r"great britain", r"england", r"london", r"scotland",
           r"wales", r"british", r"manchester", r"edinburgh"])
# Why asks are the seasons entries' (pybot/knowledge/school), and so is "which season has...".
_WHY = re.compile(r"^(?:why|how come|what causes|what makes|(?:which|what) season)\b")
# "Dark" asks: the sky darkens a while after the sun goes down.
_DARK = _rx([r"gets? dark", r"getting dark", r"dark (?:outside|out)", r"nightfall"])
DARK_NOTE = " It gets properly dark about half an hour after sunset."


def _month(text):
    m = _MONTH.search(text)
    if m is None:
        return None
    word = m.group().strip()
    return _SHORT.get(word) or (D.MONTHS.index(word.capitalize()) + 1)


class Daylight(object):
    name = "daylight"
    keywords = frozenset("""sun sunset sunsets sunrise sunrises sundown dark darker darkest light lighter daylight
        dawn dusk daybreak nightfall solstice days day""".split())
    priority = 4

    def answer(self, turn):
        """(note, reply) for a sunrise, sunset or day-length ask, else None."""
        focus = turn.focus or turn.text
        if _WHY.match(focus) or turn.qtype == "why" or here_and_now(focus):
            return None
        region = next(((rid, row) for rid, rx, row in _REGIONS if rx.search(turn.text)), None)
        season = next((s for s, rx in _SEASONS if rx.search(focus) or rx.search(turn.text)), None)
        for key, rx in _FACTS:
            if rx.search(focus):
                if region is not None:
                    return "region." + region[0], self._region(region, season, _month(turn.text))
                return "fact." + key, D.FACTS[key]
        kind = next((k for k, rx in _KINDS if rx.search(focus)), None)
        if kind is None:
            return None
        dark = DARK_NOTE if kind == "sunset" and _DARK.search(focus) else ""
        month = _month(focus) or _month(turn.text)
        if region is not None:
            return "region." + region[0], self._region(region, season, month)
        if month is not None and kind != "length":
            row = D.SUN[month]
            times = row[1::2] if kind == "sunset" else row[0::2]
            verb = "sets" if kind == "sunset" else "rises"
            if _UK.search(turn.text):
                text = "In %s, the sun %s around %s in London, and around %s in New York." % (
                    D.MONTHS[month - 1], verb, times[2], times[0])
            else:
                text = "In %s, the sun %s around %s in New York, %s in Los Angeles and %s in London." % (
                    D.MONTHS[month - 1], verb, times[0], times[1], times[2])
            note = D.MONTH_NOTES.get(month, "") if kind == "sunset" else ""
            return "month.%s.%d" % (kind, month), text + dark + note + " " + D.CHECK
        if season is None:
            return None
        return "season.%s.%s" % (kind, season), D.SEASONS[season][kind] + dark + " " + D.CHECK

    @staticmethod
    def _region(region, season, month):
        """The region's two sentences, the asked season first. South of the equator a month names
        the opposite season: July is winter in Sydney."""
        rid, row = region
        if rid == "southern" and month is not None:
            season = "winter" if 5 <= month <= 9 else "summer"
        first, second = ("summer", "winter") if season in ("summer", "spring") else ("winter", "summer")
        return row[first] + " " + row[second] + " " + D.CHECK

    def propose(self, turn, ctx):
        found = self.answer(turn)
        if found is None:
            return []
        return [Candidate(found[1], SCORE, self.name, found[0])]


MODULE = Daylight()
