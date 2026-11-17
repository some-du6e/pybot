"""Climate of a place: "What's the climate like in Brazil?", "What kind of climate does Egypt have?",
"What climate zone is Florida in?", "What's the weather usually like in Iceland?", "Is Singapore hot
all year?". Answers from pybot/knowledge/geography/climates.py; places are named as in capitals.py.

Fires only on a climate ask (the word climate, or weather that is usual, typical or year-round)
naming exactly one known place. Stands aside for climate change, a trip or a month (best time to
visit, packing: travel_destinations and live own those), comparisons (compare), superlatives ("Which
state has the warmest climate?"), growing things ("What climate do mangoes grow in?") and other senses
("the political climate", "climate control").
Score 0.84: over travel_destinations' best-time rows (0.80) and the glossary's "climate" (up to 0.78).
"""

import re

from ..core.types import Candidate
from ..knowledge.geography import capitals, climates
from ..understanding.normalize import normalize

SCORE = 0.84

_ASK = re.compile(
    r"(?:^| )(?:climate|climates|climatic"
    r"|weather (?:is |be )?(?:usually|typically|generally|normally|mostly)"
    r"|(?:usual|typical|average|normal) weather"
    r"|weather (?:like )?(?:all |throughout the |during the |most of the |through the )year"
    r"|what are the seasons like|seasons like"
    r"|(?:hot|cold|warm|rainy|sunny) (?:all year|year round|all the time))(?= |$)")
_NOT = re.compile(
    r"(?:^| )(?:climate change|global warming|warming|climate crisis|climate action|climate policy\w*"
    r"|political|politics|economic|economy|business|investment|social|market|climate control\w*"
    r"|current climate|this climate|best time|when (?:is|should|to|would|can|do|does)|visit\w*|trip|trips"
    r"|travel\w*|vacation\w*|holiday\w*|honeymoon|cruise|pack|packing|wear|bring|today|tomorrow|tonight"
    r"|this week|next week|this weekend|right now|forecast|currently|this month|next month|this year"
    r"|january|february|march|april|may|june|july|august|september|october|november|december"
    r"|difference|differences|differ|compare|compared|comparison|versus|vs|than"
    r"|grow|grows|growing|grown|plant|plants|crop|crops|pepper|peppers|wine|wines|coffee|tea"
    # Superlatives and "which state" asks want one place, not a climate (records and others own them).
    r"|warmest|coldest|hottest|wettest|driest|sunniest|rainiest|best|worst|nicest|most|least"
    r"|which (?:state|states|country|countries|city|cities|place|places|part|parts|region|regions|area|areas)"
    # Whether a climate suits something ("better for my asthma", "good for surfing") is another ask.
    r"|better for|good for|bad for|best for|asthma|allerg\w*|arthritis|health|healthy|skin)(?= |$)")
# Aliases that are also everyday words; "the us" is kept below.
_SKIP = frozenset(("us", "you s", "you s a"))

_INDEX = None
_MAXN = 1


def _load():
    global _INDEX, _MAXN
    if _INDEX is not None:
        return
    index, maxn = {}, 1
    names = []
    for table in (capitals.COUNTRIES, capitals.STATES):
        for display, aliases, _capital, _note in table:
            if display not in climates.CLIMATES:
                continue
            bare = display[4:] if display.startswith("the ") else display
            names.append((display, [bare, display] + list(aliases)))
    names.append(("the United States", ["the us", "the usa", "the united states of america"]))
    for display, aliases in climates.REGIONS.items():
        names.append((display, [display] + list(aliases)))
    names.extend(climates.ALIASES.items())
    for display, aliases in names:
        for n in aliases:
            key = normalize(n)
            if key and key not in _SKIP:
                index.setdefault(key, display)
                maxn = max(maxn, len(key.split()))
    _INDEX, _MAXN = index, maxn


def _places(words):
    """The display names of the known places in `words`, longest names first, each counted once."""
    found, i = [], 0
    while i < len(words):
        for n in range(min(_MAXN, len(words) - i), 0, -1):
            display = _INDEX.get(" ".join(words[i:i + n]))
            if display:
                if display not in found:
                    found.append(display)
                i += n
                break
        else:
            i += 1
    return found


class PlaceClimate(object):
    name = "place_climate"
    keywords = frozenset(("climate", "climates", "climatic", "weather", "seasons", "hot", "cold", "warm",
                          "rainy", "sunny"))
    priority = 3

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        _load()
        text = turn.text.replace("?", " ")
        if not _ASK.search(text) or _NOT.search(text):
            return []
        places = _places(text.split())
        if len(places) != 1:
            return []
        return [Candidate(climates.CLIMATES[places[0]], SCORE, self.name, "climate:" + places[0])]


MODULE = PlaceClimate()
