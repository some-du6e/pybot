"""Usual meal times by country: "What time do Italians usually eat dinner?", "When do people
in Germany eat lunch?", "What time is dinner in the UK?", "Do Spaniards really eat dinner
that late?", "What time do Americans eat dinner?".

Meal times are stable customs, so the reply gives them for the country named
(pybot/usual/meals.py, which borrows the travel tables' "meals" cells where they exist). An
ask with no country ("What time should I eat dinner?") is not one of these. The travel module
answers the same cell for "...in Spain" asks at a higher score, so the two agree.
"""

import re

from ..core.types import Candidate
from ..knowledge.travel import practical_africa_oceania, practical_americas, practical_asia, practical_europe
from ..usual import meals

SCORE = 0.79

_MEAL = r"(?:lunch|dinner|breakfast|supper|meals?|lunchtime|dinnertime)"
_ASK = re.compile(
    r"(?:^| )(?:"
    r"what time (?:do|does|is|are|will|would|should) (?:[\w']+ ){0,6}?(?:eat|have|serve|take)(?: [\w']+){0,2} " + _MEAL +
    r"|when (?:do|does|is|are|should|will|would) (?:[\w']+ ){0,6}?(?:eat|have|serve|take)(?: [\w']+){0,2} " + _MEAL +
    r"|what time is " + _MEAL + r"|(?:lunch|dinner|breakfast|supper|meal) ?times?|(?:usual|normal|typical) " + _MEAL +
    r" (?:time|times|hours)|(?:eat|have) (?:their |his |her )?(?:lunch|dinner|supper) (?:so |really |very |that |too )?"
    r"(?:late|early)|how (?:late|early) (?:do|does|is|are) (?:[\w']+ ){0,4}?(?:eat|have)"
    r")(?= |$|\?)")


def _rx(bodies):
    return re.compile(r"(?:^| )(?:" + "|".join(bodies) + r")(?= |$|\?)")


def _cells():
    cells = {}
    for mod in (practical_europe, practical_asia, practical_americas, practical_africa_oceania):
        for place, row in mod.CELLS.items():
            if "meals" in row:
                cells[place] = row["meals"]
    return cells


_CELLS = _cells()
_COUNTRIES = [(c["id"], _rx(c["names"]), _CELLS.get(c.get("cell"), c.get("text"))) for c in meals.COUNTRIES]
_COUNTRIES = [c for c in _COUNTRIES if c[2]]


class MealTimes(object):
    name = "meal_times"
    keywords = frozenset("lunch dinner breakfast supper meal meals lunchtime dinnertime eat".split())
    priority = 3

    def answer(self, turn):
        focus = turn.focus or turn.text
        if not _ASK.search(focus):
            return None
        for text in (focus, turn.text):
            for cid, rx, reply in _COUNTRIES:
                if rx.search(text):
                    return cid, reply
        return None

    def propose(self, turn, ctx):
        found = self.answer(turn)
        if found is None:
            return []
        return [Candidate(found[1], SCORE, self.name, found[0])]


MODULE = MealTimes()
