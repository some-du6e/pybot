"""Routes between two named cities: the interstates for a US drive ("What highways do I take from
Chicago to Denver?", "How long is the drive from Dallas to Houston?") and nonstop flight times
anywhere ("How long is the flight from New York to London?").

Cities and corridors are data (pybot/knowledge/transport/routes.py). A drive is the shortest path
over the corridors, with a penalty for each change of road, told as legs ("I-80 west across ...
to Salt Lake City, then I-15 south ..."), with the distance and driving time. A flight time comes
from the great-circle distance at airliner speeds.

Answers only when the message names both ends ("from A to B", "between A and B", "to B from A")
and asks for the route, the time or the distance (or states the trip with no other ask). Live asks
(traffic, closures, today's conditions) and pairs the corridors can't join sensibly get nothing.
"""

import heapq
import math
import re

from ..core import registry
from ..core.types import Candidate

_FLY = frozenset(("flight", "flights", "fly", "flying", "flew", "plane", "nonstop", "airline", "airlines"))
# Someone taking the train or the bus wants that trip's time, not the drive (knowledge/transport/rail_times.py).
_RAIL = frozenset(("train", "trains", "rail", "railway", "railroad", "amtrak", "acela", "eurostar", "shinkansen", "tgv",
                   "ktx"))
_BUS = frozenset(("bus", "buses", "coach", "greyhound", "flixbus", "megabus"))
_DRIVE = frozenset(("drive", "driving", "drove", "road", "roads", "route", "routes", "highway", "highways",
                    "interstate", "interstates", "freeway", "freeways", "car", "trip"))
# Mail and freight take their own time, not the drive's or the flight's ("How long does a package take
# from New York to LA?"), and a trip by bike, on foot or by boat is not a drive.
_CARGO = frozenset(("package", "packages", "parcel", "parcels", "letter", "letters", "mail", "mailing", "mailed",
                    "shipping", "shipped", "ship", "ships", "postage", "usps", "fedex", "dhl", "freight", "delivery",
                    "deliveries", "deliver", "delivered"))
_NOT_DRIVEN = frozenset(("bike", "bikes", "biking", "bicycle", "bicycling", "cycle", "cycling", "walk", "walking",
                         "walked", "hike", "hiking", "run", "running", "jog", "jogging", "swim", "swimming", "sail",
                         "sailing", "boat", "ferry", "ferries", "cruise", "kayak", "canoe", "horseback"))
_DRIVEN = frozenset(("drive", "driving", "drove", "car"))
_ROUTE_ASK = re.compile(r"\b(roads?|routes?|highways?|interstates?|freeways?|which way|what way|best way|directions"
                        r"|how (do|should|would|can) (i|we) (drive|get)|go via|go through|pass through|which states"
                        r"|what states|take the)\b")
_TIME_ASK = re.compile(r"\b(how long|how far|how many (miles|hours|days|km|kilometers|kilometres)|distance|drive time"
                       r"|driving time|travel time|flight time|flying time|duration|take to (drive|get|fly))\b")
_LIVE = re.compile(r"\b(right now|today|tonight|currently|traffic|road closures?|closed|construction|weather|tolls?"
                   r"|gas prices?|cheap(est)? flights?|tickets?|book(ing)?|fares?|deals?)\b")
# A question this module doesn't answer, even with both ends named: tips, packing, stops, sights.
_OTHER_ASK = re.compile(r"\b(tips|advice|pack|packing|bring|stop|stops|see|visit|sights|eat|stay|hotels?|budget"
                        r"|cost|costs|safe|safety|kids|dog)\b")

_HOME = frozenset(("live in", "living in", "based in", "am in", "are in", "stay in", "staying in", "leave from",
                   "leaving from", "start in", "starting in"))

SWITCH_KM = 120  # a change of road costs this much extra, so routes keep to a few long legs
SLOW_ROAD = 1.2  # US highways are slower than interstates and turnpikes ("US-101" vs I-5)
ROAD_FACTOR = 1.07  # waypoint-to-waypoint distance to road distance
MAX_DETOUR = 1.45  # path length over straight-line distance beyond which the corridors don't fit

SCORE_ROUTE = 0.86
SCORE_TIME = 0.84
SCORE_FLIGHT = 0.82

_data = None


def _km(a, b):
    """Great-circle distance in km between two (lat, lon) points."""
    lat1, lon1, lat2, lon2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 6371.0 * 2 * math.asin(math.sqrt(h))


def _load():
    global _data
    if _data is not None:
        return _data
    mods = [m for m in registry.data_modules("pybot.knowledge.transport") if hasattr(m, "CORRIDORS")]
    cities, aliases, corridors, states, rail, flight_only = {}, {}, [], {}, {}, {}
    for m in mods:
        cities.update(m.CITIES)
        aliases.update(m.ALIASES)
        flight_only.update(getattr(m, "FLIGHT_ALIASES", {}))
        corridors.extend(m.CORRIDORS)
        states.update(getattr(m, "STATES", {}))
        for a, b, text in getattr(m, "RAIL", ()):
            rail[frozenset((a, b))] = text
    names = dict((k, k) for k in cities)
    names.update(flight_only)
    names.update(aliases)
    longest = max(len(n.split()) for n in names)
    graph = {}
    for rid, (road, stops) in enumerate(corridors):
        slow = 1.0 if road.startswith("I-") or "Turnpike" in road else SLOW_ROAD
        for a, b in zip(stops, stops[1:]):
            d = _km(cities[a][1:3], cities[b][1:3])
            graph.setdefault(a, []).append((b, rid, d, d * slow))
            graph.setdefault(b, []).append((a, rid, d, d * slow))
    _data = {"cities": cities, "names": names, "longest": longest, "graph": graph, "corridors": corridors,
             "states": states, "rail": rail, "flight_only": frozenset(n for n in flight_only if n not in aliases and n not in cities)}
    return _data


def find_cities(words):
    """[(start index, end index, city key)] for every known city name in `words`, longest first."""
    data = _load()
    out, i = [], 0
    while i < len(words):
        hit = None
        for n in range(min(data["longest"], len(words) - i), 0, -1):
            key = data["names"].get(" ".join(words[i:i + n]))
            if key:
                hit = (i, i + n, key)
                break
        if hit:
            out.append(hit)
            i = hit[1]
        else:
            i += 1
    return out


def endpoints(words):
    """(origin, destination) city keys named as "from A to B", "between A and B" or "to B from A"."""
    found = find_cities(words)
    origin = dest = None
    for start, end, key in found:
        before = words[start - 1] if start else ""
        if before == "from" and origin is None:
            origin = key
        elif before == "to" and dest is None:
            dest = key
        elif before == "between" and origin is None:
            origin = key
        elif before == "and" and origin is not None and dest is None and "between" in words[:start]:
            dest = key
    if origin and not dest:
        # "How far is Boston from New York?": the city just before "from" is where you're going.
        for start, end, key in found:
            if end < len(words) and words[end] == "from" and key != origin:
                dest = key
                break
    if dest and not origin:
        # "I live in Chicago and want to drive to Denver": where the user lives or is.
        for start, end, key in found:
            if start >= 2 and " ".join(words[start - 2:start]) in _HOME and key != dest:
                origin = key
                break
    if origin and dest and origin != dest:
        return origin, dest
    return None


def _path(origin, dest):
    """[(city, road id)] along the shortest corridor path, or None."""
    graph = _load()["graph"]
    if origin not in graph or dest not in graph:
        return None
    start = (origin, -1)
    best = {start: 0.0}
    prev = {}
    heap = [(0.0, origin, -1)]
    while heap:
        cost, city, rid = heapq.heappop(heap)
        if cost > best.get((city, rid), float("inf")):
            continue
        if city == dest:
            steps, state = [], (city, rid)
            while state in prev:
                steps.append(state)
                state = prev[state]
            return list(reversed(steps))
        for nxt, nrid, _, d in graph[city]:
            c = cost + d + (SWITCH_KM if rid not in (-1, nrid) else 0.0)
            if c < best.get((nxt, nrid), float("inf")):
                best[(nxt, nrid)] = c
                prev[(nxt, nrid)] = (city, rid)
                heapq.heappush(heap, (c, nxt, nrid))
    return None


def _direction(road, a, b):
    """The signed direction: odd-numbered roads run north-south and even ones east-west, whatever
    the map says ("I-15 north" from Los Angeles to Las Vegas)."""
    dy = b[0] - a[0]
    dx = (b[1] - a[1]) * math.cos(math.radians((a[0] + b[0]) / 2))
    digits = "".join(ch for ch in road if ch.isdigit())
    if digits:
        north_south = int(digits) % 2 == 1
    else:
        north_south = abs(dy) > abs(dx)
    if north_south:
        return "north" if dy > 0 else "south"
    return "east" if dx > 0 else "west"


def _and(items):
    items = list(items)
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def _legs(origin, steps):
    """[(road, from city, to city, cities passed)] with consecutive steps on one road merged."""
    legs, here = [], origin
    for city, rid in steps:
        if legs and legs[-1][0] == rid:
            legs[-1][3].append(legs[-1][2])
            legs[-1] = (rid, legs[-1][1], city, legs[-1][3])
        else:
            legs.append((rid, here, city, []))
        here = city
    return legs


def _leg_text(leg, first, last):
    data = _load()
    cities, states = data["cities"], data["states"]
    rid, a, b, passed = leg
    road = data["corridors"][rid][0]
    ca, cb = cities[a], cities[b]
    head = "%s %s" % (road, _direction(road, ca[1:3], cb[1:3]))
    crossed = []
    for c in passed:
        st = cities[c][3]
        if st not in (ca[3], cb[3]) and st in states and states[st] not in crossed:
            crossed.append(states[st])
    majors = [cities[c][0] for c in passed if cities[c][4]][:3]
    via = ""
    if 3 <= len(crossed) <= 8 or (crossed and not majors):
        via = "across " + _and(crossed)
    elif majors:
        via = "through " + _and(majors)
    return head, via, (cb[0] if not last else "")


def _hours(miles):
    speed = 68.0 if miles > 300 else (62.0 if miles > 100 else 58.0)
    h = miles / speed
    if h < 1.5:
        return "about %d minutes" % max(int(round(h * 60 / 10.0)) * 10, 10)
    lo, hi = int(round(h * 0.94)), int(round(h * 1.06))
    if hi <= lo:
        return "about %d hours" % lo
    return "%d to %d hours" % (lo, hi)


def _days(miles):
    h = miles / 68.0
    if h <= 9:
        return ""
    lo, hi = int(math.ceil(h / 9.0)), int(math.ceil(h / 7.0))
    words = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
    lo_w, hi_w = words[min(lo, 10)], words[min(hi, 10)]
    if lo == hi:
        return ", so plan on %s days on the road" % lo_w
    return ", so plan on %s or %s days on the road" % (lo_w, hi_w) if hi == lo + 1 else \
        ", so plan on %s to %s days on the road" % (lo_w, hi_w)


def _round(x, step):
    return int(round(x / float(step))) * step


def _miles_text(km):
    miles = km * 0.621
    step = 50 if miles >= 1000 else (10 if miles >= 100 else 5)
    kstep = 100 if km >= 1500 else (10 if km >= 150 else 5)
    return "%s miles (%s km)" % (format(_round(miles, step), ","), format(_round(km, kstep), ","))


def drive(origin, dest):
    """(route sentence, distance sentence) for a US drive, or None when the corridors don't fit."""
    data = _load()
    cities = data["cities"]
    steps = _path(origin, dest)
    if not steps:
        return None
    total, here = 0.0, origin
    for city, _ in steps:
        total += _km(cities[here][1:3], cities[city][1:3])
        here = city
    straight = _km(cities[origin][1:3], cities[dest][1:3])
    if straight < 30 or total > MAX_DETOUR * straight:
        return None
    legs = _legs(origin, steps)
    a, b = cities[origin][0], cities[dest][0]
    parts = [_leg_text(leg, i == 0, i == len(legs) - 1) for i, leg in enumerate(legs)]
    if len(legs) == 1:
        head, via, _ = parts[0]
        route = "From %s to %s, take %s the whole way%s" % (a, b, head, (", " + via) if via else "")
    else:
        texts = [" ".join(x for x in (head, via, ("to " + end) if end else "") if x) for head, via, end in parts]
        route = "The main route from %s to %s is %s, then %s to %s" % (a, b, ", then ".join(texts[:-1]), texts[-1], b)
    km = total * ROAD_FACTOR
    miles = km * 0.621
    dist = "about %s, or %s of driving%s." % (_miles_text(km), _hours(miles), _days(miles))
    return route + ".", dist, [data["corridors"][leg[0]][0] for leg in legs], (a, b)


def rail(origin, dest):
    """The train time between two cities, or None when the pair isn't in the rail table."""
    data = _load()
    cities = data["cities"]
    a, b = cities[origin][0], cities[dest][0]
    text = data["rail"].get(frozenset((origin, dest)))
    if text:
        return text.format(a=a, b=b)
    km = _km(cities[origin][1:3], cities[dest][1:3])
    if km < 150:
        return None
    # Better an honest pointer than another module's answer about getting around one of the two cities.
    return ("I don't have the timetable for trains between %s and %s, but the rail operator's site or app (Amtrak in the "
            "US, VIA Rail in Canada, Trainline in Europe) shows the routes and trip times. As the crow flies, the two "
            "are about %s apart." % (a, b, _miles_text(km)))


def bus(origin, dest):
    """A bus-time sentence for a US pair the corridors cover: the drive plus stops."""
    found = drive(origin, dest)
    if not found:
        return None
    data = _load()
    cities = data["cities"]
    miles = _km(cities[origin][1:3], cities[dest][1:3]) * 0.621
    if miles < 60:
        return None
    a, b = found[3]
    drive_time = found[1].split(", or ")[1].split(" of driving")[0]
    return ("By bus, %s to %s takes a little longer than driving, which is %s, because buses stop along the way and "
            "crawl through city traffic. Greyhound and FlixBus serve most routes like this, and booking online ahead "
            "is cheapest." % (a, b, drive_time))


def fly(origin, dest):
    """Flight-time sentences between two cities."""
    cities = _load()["cities"]
    ca, cb = cities[origin], cities[dest]
    d = _km(ca[1:3], cb[1:3])
    if d < 150:
        return None
    lo, hi = d / 880.0 + 0.5, d / 800.0 + 0.75  # cruise plus taxiing, climb and approach
    if d > 14500:
        lo, hi = lo + 2.0, hi + 3.0
        text = "There's usually no nonstop between %s and %s, so with one connection plan on about %d to %d hours " \
               "in total; it's roughly %s." % (ca[0], cb[0], int(lo), int(math.ceil(hi)), _miles_text(d))
        return text
    if hi < 3:
        lo_h, hi_h = round(lo * 2) / 2.0, round(hi * 2) / 2.0  # half hours
        num = lambda x: ("%g" % x)
        if hi_h <= lo_h:
            span = "about %s hour%s" % (num(lo_h), "" if lo_h == 1 else "s")
        else:
            span = "about %s to %s hours" % (num(lo_h), num(hi_h))
    else:
        lo_i, hi_i = int(round(lo)), int(round(hi))
        if hi_i <= lo_i:
            hi_i = lo_i + 1
        span = "about %d to %d hours" % (lo_i, hi_i)
    text = "A nonstop flight from %s to %s takes %s; it's roughly %s." % (ca[0], cb[0], span, _miles_text(d))
    dx = abs((cb[2] - ca[2]) * math.cos(math.radians((ca[1] + cb[1]) / 2)))
    if d > 2500 and dx > abs(cb[1] - ca[1]):
        text += " Flights heading east are often an hour or so quicker thanks to the jet stream."
    return text


# "How long does it take to get over jet lag?" after a flight from A to B asks about the body, not the trip.
_AFTER_TRIP = re.compile(r"\b(?:jet ?lag\w*|get over|recover\w*|adjust\w*|acclimat\w*)\b")

class Routes(object):
    name = "routes"
    priority = 2
    keywords = _FLY | _DRIVE | frozenset(("far", "distance", "long", "miles", "hours", "get"))

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        text = turn.text
        if _LIVE.search(text):
            return []
        pair = endpoints(turn.words)
        if not pair:
            return []
        focus = turn.focus or text
        if _AFTER_TRIP.search(focus):
            return []
        route_ask, time_ask = bool(_ROUTE_ASK.search(focus)), bool(_TIME_ASK.search(focus))
        asked = route_ask or time_ask
        if not asked and ("?" in text or _OTHER_ASK.search(focus)):
            return []
        words = turn.wordset
        if words & _CARGO:
            return []
        # A country stands in for its main airport city only on a flight ("Australia from the UK").
        flight_only = _load()["flight_only"]
        if not words & _FLY and any(" ".join(turn.words[a:b]) in flight_only for a, b, _ in find_cities(turn.words)):
            return []
        if words & _RAIL and not words & _FLY:
            if not time_ask:
                return []
            answer = rail(*pair)
            return [Candidate(answer, SCORE_TIME, self.name, "rail_time")] if answer else []
        if words & _BUS and not words & _FLY:
            if not time_ask:
                return []
            answer = bus(*pair)
            return [Candidate(answer, SCORE_TIME, self.name, "bus_time")] if answer else []
        if words & _FLY:
            if not time_ask:
                return []
            answer = fly(*pair)
            return [Candidate(answer, SCORE_FLIGHT, self.name, "flight")] if answer else []
        if not (words & _DRIVE or time_ask) or (words & _NOT_DRIVEN and not words & _DRIVEN):
            return []
        found = drive(*pair)
        if not found:
            return []
        route, dist, roads, (a, b) = found
        if time_ask and not route_ask:
            reply = "The drive from %s to %s is %s" % (a, b, dist)
            reply += (" Most of it is on %s." % _and(roads[:2])) if len(roads) > 1 else " It's %s the whole way." % roads[0]
            return [Candidate(reply, SCORE_TIME, self.name, "drive_time")]
        score = SCORE_ROUTE if asked else 0.70
        return [Candidate(route + " It's " + dist, score, self.name, "drive_route")]


MODULE = Routes()
