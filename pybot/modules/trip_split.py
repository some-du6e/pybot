"""Splitting a trip's days between the cities a message names (task #692, rebuilt from #645).

"We have ten days in Japan. How should we split our time between Tokyo, Kyoto and Osaka?" The place cells
say how long one place needs; this module answers the split. It needs a split ask (split, divide, how many
days in each, spend N days between), a day count and two or more cities from CITIES.

Days go to each city in proportion to what a first visit needs (CITIES), by largest remainder, with at least
one day each; the reply adds the travel time of each known leg (LEGS), and for a leg under 90 minutes it
suggests seeing the smaller city as a day trip from the bigger one. Names that are everyday words (Nice,
Bath, York) or the ask itself (Split) are left out of CITIES."""

import re

from ..core.types import Candidate

SCORE = 0.88

# Name in the normalized message: (shown name, days a first visit needs).
CITIES = {
    "tokyo": ("Tokyo", 4), "kyoto": ("Kyoto", 3.5), "osaka": ("Osaka", 2), "hiroshima": ("Hiroshima", 1.5),
    "nara": ("Nara", 1), "hakone": ("Hakone", 1.5), "nikko": ("Nikko", 1), "kanazawa": ("Kanazawa", 1.5),
    "sapporo": ("Sapporo", 2), "takayama": ("Takayama", 1.5),
    "rome": ("Rome", 3.5), "florence": ("Florence", 3), "venice": ("Venice", 2), "milan": ("Milan", 1.5),
    "naples": ("Naples", 1.5), "amalfi coast": ("the Amalfi Coast", 3), "amalfi": ("the Amalfi Coast", 3),
    "cinque terre": ("Cinque Terre", 2), "bologna": ("Bologna", 1.5), "lake como": ("Lake Como", 2),
    "siena": ("Siena", 1), "pisa": ("Pisa", 1), "verona": ("Verona", 1),
    "paris": ("Paris", 4), "lyon": ("Lyon", 2), "bordeaux": ("Bordeaux", 2), "marseille": ("Marseille", 1.5),
    "london": ("London", 4), "edinburgh": ("Edinburgh", 2.5), "dublin": ("Dublin", 2.5), "oxford": ("Oxford", 1),
    "amsterdam": ("Amsterdam", 3), "brussels": ("Brussels", 1.5), "bruges": ("Bruges", 1.5), "ghent": ("Ghent", 1),
    "berlin": ("Berlin", 3.5), "munich": ("Munich", 2.5), "prague": ("Prague", 3), "vienna": ("Vienna", 3),
    "budapest": ("Budapest", 3), "salzburg": ("Salzburg", 1.5), "krakow": ("Krakow", 2.5),
    "barcelona": ("Barcelona", 3.5), "madrid": ("Madrid", 3), "seville": ("Seville", 2.5),
    "granada": ("Granada", 1.5), "valencia": ("Valencia", 2), "lisbon": ("Lisbon", 3), "porto": ("Porto", 2.5),
    "sintra": ("Sintra", 1), "athens": ("Athens", 2.5), "santorini": ("Santorini", 2.5),
    "mykonos": ("Mykonos", 2), "crete": ("Crete", 4), "naxos": ("Naxos", 2.5), "istanbul": ("Istanbul", 4),
    "cappadocia": ("Cappadocia", 2), "zurich": ("Zurich", 1.5), "lucerne": ("Lucerne", 2),
    "interlaken": ("Interlaken", 2.5), "zermatt": ("Zermatt", 2), "geneva": ("Geneva", 1.5),
    "copenhagen": ("Copenhagen", 2.5), "stockholm": ("Stockholm", 2.5), "oslo": ("Oslo", 2),
    "reykjavik": ("Reykjavik", 2), "helsinki": ("Helsinki", 2),
    "bangkok": ("Bangkok", 3), "chiang mai": ("Chiang Mai", 3), "phuket": ("Phuket", 3), "krabi": ("Krabi", 3),
    "hanoi": ("Hanoi", 2.5), "ha long bay": ("Ha Long Bay", 1.5), "halong bay": ("Ha Long Bay", 1.5),
    "hoi an": ("Hoi An", 2.5), "ho chi minh city": ("Ho Chi Minh City", 2.5), "saigon": ("Ho Chi Minh City", 2.5),
    "siem reap": ("Siem Reap", 2.5), "singapore": ("Singapore", 3), "kuala lumpur": ("Kuala Lumpur", 2.5),
    "bali": ("Bali", 5), "ubud": ("Ubud", 3), "seoul": ("Seoul", 4), "busan": ("Busan", 2),
    "beijing": ("Beijing", 4), "shanghai": ("Shanghai", 3), "hong kong": ("Hong Kong", 3), "taipei": ("Taipei", 3),
    "new york city": ("New York", 4), "new york": ("New York", 4), "nyc": ("New York", 4),
    "washington dc": ("Washington, D.C.", 3), "boston": ("Boston", 2.5), "chicago": ("Chicago", 3),
    "philadelphia": ("Philadelphia", 2), "los angeles": ("Los Angeles", 3.5), "san francisco": ("San Francisco", 3),
    "las vegas": ("Las Vegas", 2), "vegas": ("Las Vegas", 2), "san diego": ("San Diego", 2.5),
    "new orleans": ("New Orleans", 3), "miami": ("Miami", 2.5), "orlando": ("Orlando", 4),
    "seattle": ("Seattle", 2.5), "nashville": ("Nashville", 2.5), "toronto": ("Toronto", 2.5),
    "montreal": ("Montreal", 2.5), "vancouver": ("Vancouver", 3), "quebec city": ("Quebec City", 2),
    "banff": ("Banff", 3), "mexico city": ("Mexico City", 4), "cancun": ("Cancun", 3), "tulum": ("Tulum", 2.5),
    "oaxaca": ("Oaxaca", 3), "cusco": ("Cusco", 3), "machu picchu": ("Machu Picchu", 1.5), "lima": ("Lima", 2),
    "buenos aires": ("Buenos Aires", 4), "rio de janeiro": ("Rio", 4), "rio": ("Rio", 4),
    "sydney": ("Sydney", 4), "melbourne": ("Melbourne", 3), "cairns": ("Cairns", 3), "auckland": ("Auckland", 2),
    "queenstown": ("Queenstown", 3), "marrakech": ("Marrakech", 3), "fes": ("Fes", 2), "cairo": ("Cairo", 3),
    "luxor": ("Luxor", 2), "cape town": ("Cape Town", 4), "dubai": ("Dubai", 3),
}

# Shown name: days a first visit needs.
_NEED = dict(CITIES.values())

# (city, city) by shown name: (minutes, how).
_LEGS = [
    ("Tokyo", "Kyoto", 135, "by bullet train"), ("Kyoto", "Osaka", 15, "by train"),
    ("Tokyo", "Osaka", 150, "by bullet train"), ("Kyoto", "Nara", 45, "by train"), ("Osaka", "Nara", 40, "by train"),
    ("Osaka", "Hiroshima", 90, "by bullet train"), ("Kyoto", "Hiroshima", 105, "by bullet train"),
    ("Tokyo", "Hakone", 90, "by train"), ("Tokyo", "Nikko", 120, "by train"), ("Tokyo", "Hiroshima", 240,
    "by bullet train"), ("Tokyo", "Kanazawa", 150, "by bullet train"), ("Kyoto", "Kanazawa", 135, "by train"),
    ("Rome", "Florence", 95, "by fast train"), ("Florence", "Venice", 125, "by fast train"),
    ("Rome", "Venice", 225, "by fast train"), ("Rome", "Naples", 70, "by fast train"),
    ("Florence", "Pisa", 60, "by train"), ("Florence", "Siena", 75, "by bus"), ("Florence", "Bologna", 40,
    "by fast train"), ("Venice", "Verona", 70, "by train"), ("Milan", "Venice", 145, "by fast train"),
    ("Milan", "Florence", 115, "by fast train"), ("Milan", "Lake Como", 60, "by train"),
    ("Naples", "the Amalfi Coast", 90, "by bus or ferry"), ("Florence", "Cinque Terre", 150, "by train"),
    ("Paris", "London", 140, "on the Eurostar"), ("Paris", "Amsterdam", 200, "by train"),
    ("Paris", "Brussels", 85, "by train"), ("Brussels", "Bruges", 60, "by train"), ("Brussels", "Ghent", 35,
    "by train"), ("Amsterdam", "Brussels", 115, "by train"), ("London", "Amsterdam", 240, "on the Eurostar"),
    ("Paris", "Lyon", 120, "by fast train"), ("London", "Edinburgh", 270, "by train"),
    ("London", "Oxford", 60, "by train"), ("London", "Dublin", 80, "by plane"),
    ("Barcelona", "Madrid", 150, "by fast train"), ("Madrid", "Seville", 155, "by fast train"),
    ("Seville", "Granada", 180, "by bus"), ("Barcelona", "Valencia", 180, "by train"),
    ("Lisbon", "Porto", 180, "by train"), ("Lisbon", "Sintra", 40, "by train"),
    ("Prague", "Vienna", 240, "by train"), ("Vienna", "Budapest", 160, "by train"),
    ("Prague", "Budapest", 420, "by train"), ("Munich", "Salzburg", 90, "by train"),
    ("Vienna", "Salzburg", 150, "by train"), ("Berlin", "Prague", 255, "by train"),
    ("Berlin", "Munich", 240, "by fast train"), ("Prague", "Krakow", 450, "by train"),
    ("Zurich", "Lucerne", 45, "by train"), ("Lucerne", "Interlaken", 120, "by train"),
    ("Zurich", "Interlaken", 120, "by train"), ("Interlaken", "Zermatt", 135, "by train"),
    ("Copenhagen", "Stockholm", 315, "by train"), ("Stockholm", "Oslo", 60, "by plane"),
    ("Athens", "Santorini", 50, "by plane"), ("Athens", "Mykonos", 40, "by plane"),
    ("Santorini", "Mykonos", 150, "by ferry"), ("Athens", "Crete", 55, "by plane"), ("Athens", "Naxos", 45,
    "by plane"), ("Istanbul", "Cappadocia", 80, "by plane"),
    ("Bangkok", "Chiang Mai", 75, "by plane"), ("Bangkok", "Phuket", 85, "by plane"),
    ("Bangkok", "Krabi", 80, "by plane"), ("Hanoi", "Ha Long Bay", 150, "by road"),
    ("Hanoi", "Hoi An", 80, "by plane to Da Nang"), ("Hoi An", "Ho Chi Minh City", 80, "by plane from Da Nang"),
    ("Hanoi", "Ho Chi Minh City", 125, "by plane"), ("Bangkok", "Siem Reap", 65, "by plane"),
    ("Singapore", "Kuala Lumpur", 60, "by plane"), ("Singapore", "Bali", 155, "by plane"),
    ("Seoul", "Busan", 150, "by fast train"), ("Beijing", "Shanghai", 270, "by fast train"),
    ("Hong Kong", "Taipei", 110, "by plane"),
    ("New York", "Washington, D.C.", 180, "by train"), ("New York", "Boston", 230, "by train"),
    ("New York", "Philadelphia", 75, "by train"), ("Boston", "Washington, D.C.", 90, "by plane"),
    ("Los Angeles", "San Francisco", 90, "by plane"), ("Los Angeles", "Las Vegas", 270, "by car"),
    ("Los Angeles", "San Diego", 120, "by car"), ("San Francisco", "Las Vegas", 100, "by plane"),
    ("Miami", "Orlando", 210, "by car or train"), ("Chicago", "New York", 135, "by plane"),
    ("Toronto", "Montreal", 300, "by train"), ("Montreal", "Quebec City", 195, "by train"),
    ("Vancouver", "Banff", 90, "by plane to Calgary and a 90-minute drive"),
    ("Cancun", "Tulum", 120, "by car or bus"), ("Mexico City", "Oaxaca", 70, "by plane"),
    ("Cusco", "Machu Picchu", 210, "by train"), ("Lima", "Cusco", 85, "by plane"),
    ("Buenos Aires", "Rio", 180, "by plane"), ("Sydney", "Melbourne", 90, "by plane"),
    ("Sydney", "Cairns", 180, "by plane"), ("Auckland", "Queenstown", 110, "by plane"),
    ("Marrakech", "Fes", 420, "by train"), ("Cairo", "Luxor", 65, "by plane"),
]
LEGS = {}
for _a, _b, _mins, _how in _LEGS:
    LEGS[(_a, _b)] = LEGS[(_b, _a)] = (_mins, _how)

_CITY_RX = re.compile(r"\b(%s)\b" % "|".join(re.escape(k) for k in sorted(CITIES, key=len, reverse=True)))

_WORDNUM = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
            "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
            "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20,
            "twenty one": 21}
_COUNT = re.compile(r"\b(\d{1,2}|twenty one|%s) (days?|nights?|weeks?)\b"
                    % "|".join(k for k in _WORDNUM if k != "twenty one"))
_FORTNIGHT = re.compile(r"\bfortnight\b")
_LONG_WEEKEND = re.compile(r"\blong weekend\b")

_SPLIT = re.compile(
    r"\b(?:split|splitting|divide|dividing|allocate|allocating|spread|spreading|balance|break up|carve up|"
    r"distribute|share out)\b"
    r"|\bhow (?:many|much) (?:days|nights|time)\b.*\b(?:each|per city|apiece)\b"
    r"|\bhow (?:long|many days|many nights|much time) (?:should|would|do|to|in)\b.*\b(?:each|between)\b"
    r"|\b(?:spend|spending|use|using) (?:\w+ ){0,3}(?:days|nights|weeks?|time) (?:\w+ ){0,4}between\b"
    r"|\b(?:days|nights|time) between\b")
_SKIP = re.compile(r"\b(?:cost|costs|bill|bills|money|budget|pay|paying|expenses|price|prices|fare|fares|"
                   r"time difference|time zone|distance|how far)\b")


def day_count(text):
    """(number, 'days' or 'nights') for the trip length the message gives, or None."""
    m = _COUNT.search(text)
    if m:
        n = int(m.group(1)) if m.group(1).isdigit() else _WORDNUM[m.group(1)]
        unit = m.group(2)
        if unit.startswith("week"):
            return n * 7, "days"
        return n, "nights" if unit.startswith("night") else "days"
    if _FORTNIGHT.search(text):
        return 14, "days"
    if _LONG_WEEKEND.search(text):
        return 3, "days"
    return None


def allocate(days, needs):
    """Whole days per city in proportion to `needs`, at least one each, by largest remainder."""
    total = float(sum(needs))
    raw = [days * w / total for w in needs]
    base = [max(1, int(r)) for r in raw]
    while sum(base) > days:
        i = max((j for j in range(len(base)) if base[j] > 1), key=lambda j: base[j] - raw[j])
        base[i] -= 1
    left = days - sum(base)
    for j in sorted(range(len(raw)), key=lambda j: (-(raw[j] - int(raw[j])), j))[:left]:
        base[j] += 1
    return base


_HOURS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
          11: "eleven", 12: "twelve"}


def _span(mins):
    if mins < 60:
        return "%d minutes" % mins
    hours, rest = divmod(int(round(mins / 15.0)) * 15, 60)
    if rest == 0:
        return "%d hour%s" % (hours, "" if hours == 1 else "s")
    if rest == 30:
        return "%s and a half hours" % _HOURS[hours] if hours > 1 else "an hour and a half"
    return "%d hour%s %d minutes" % (hours, "" if hours == 1 else "s", rest)


def _join(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def compose(days, unit, names):
    needs = [_NEED[n] for n in names]
    dropped = []
    if days < len(names):
        # Fewer days than cities: keep the ones a first visit needs most (days >= 2, so two at least).
        keep = sorted(range(len(names)), key=lambda j: (-needs[j], j))[:days]
        dropped = [names[j] for j in range(len(names)) if j not in keep]
        names = [names[j] for j in sorted(keep)]
        needs = [_NEED[n] for n in names]
    split = allocate(days, needs)
    parts = ["%d in %s" % (d, n) for d, n in zip(split, names)]
    out = ["With %d %s, I'd spend %s." % (days, unit, _join(parts))]
    if dropped:
        out.append("That's too little time for %s as well, so save it for another trip." % _join(dropped))
    elif len(names) >= 3 and days < 2 * len(names) - 1:
        least = min(names, key=lambda n: (_NEED[n], -names.index(n)))
        out.append("That's a lot of packing and moving, so think about dropping %s." % least)
    by_days = dict(zip(names, split))
    notes = []
    for a, b in zip(names, names[1:]):
        leg = LEGS.get((a, b))
        if leg and (leg[0] >= 90 or "plane" in leg[1]):
            notes.append("%s to %s takes about %s %s." % (a, b, _span(leg[0]), leg[1]))
    # A city a short train or bus ride from a bigger one can be a day trip from it.
    for small in names:
        for big in names:
            leg = LEGS.get((big, small))
            if leg and leg[0] < 90 and "plane" not in leg[1] and \
                    (by_days[big], _NEED[big]) > (by_days[small], _NEED[small]):
                notes.append("%s is only %s from %s %s, so you can stay put in %s and see it as a day trip."
                             % (small, _span(leg[0]), big, leg[1], big))
                break
    out.extend(notes[:2])
    if not notes:
        out.append("Put the long travel days early in the morning so you don't lose a whole day.")
    return " ".join(out)


def cities(text):
    """Shown names of the CITIES the text names, in order, each once."""
    seen = []
    for m in _CITY_RX.finditer(text):
        name = CITIES[m.group(1)][0]
        if name not in seen:
            seen.append(name)
    return seen


class TripSplit(object):
    name = "trip_split"
    priority = 5
    keywords = frozenset(("split", "splitting", "divide", "dividing", "allocate", "allocating", "spread",
                          "spreading", "balance", "break", "carve", "distribute", "share", "each", "between",
                          "apiece"))

    def propose(self, turn, ctx):
        text = turn.text
        if not _SPLIT.search(text) or _SKIP.search(text):
            return []
        names = cities(text)
        if len(names) < 2:
            return []
        found = day_count(text)
        if not found or not 2 <= found[0] <= 45:
            return []
        days, unit = found
        return [Candidate(compose(days, unit, names), SCORE, self.name, "trip_split.%d" % len(names))]


MODULE = TripSplit()
