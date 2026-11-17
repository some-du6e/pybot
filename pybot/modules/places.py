"""Places: where a country is, which continent it is on, what people speak there and what money it uses.

    "Where is Peru?"                         -> region and neighbors, then the capital
    "Which continent is Egypt in?"            -> the continent (or how it spans two), then where
    "Is Mexico in South America?"             -> yes or no, then the continent
    "What language do they speak in Brazil?"  -> the main languages
    "What currency does Japan use?"           -> the currency
    "Where is Nairobi?" / "What country is Lima in?" -> the country it is the capital of
    "Where was Mesopotamia?" / "What continent was ancient Egypt on?" -> knowledge/places/ancient.py
    "Where is the Eiffel Tower?" / "What state is the Grand Canyon in?" -> knowledge/places/landmarks.py

Rows live in pybot/knowledge/places/countries_*.py and share their names and aliases ("holland", "usa",
"ivory coast") with pybot/knowledge/geography/capitals.py. Each ask fires only when the place is the whole
rest of the sentence (plus filler such as "located", "on the map" or "please"), so "Where is the best beach
in Peru?" is left to other modules. Language and currency asks in a message with a trip cue ("we're going
to Peru") score just under travel_destinations, which knows the traveler's version of those answers.
"""

import re

from ..core.types import Candidate
from ..knowledge.geography import capitals as capitals_data
from ..knowledge.places import ancient, countries_africa, countries_americas, countries_asia, countries_europe, landmarks
from ..understanding.normalize import normalize

_TABLES = (countries_africa, countries_asia, countries_europe, countries_americas)

_LOC = r"(?: (?:located|situated|found|positioned))?(?: exactly)?(?: on (?:a|the) (?:world )?(?:map|globe)| in the world| geographically| on earth)?"
_WHERE = [re.compile(p) for p in (
    r"(?:^| )(?:where|whereabouts) (?:exactly |abouts |on earth |in the world )?(?:is|are|was|were) (?P<x>.+?)(?: (?:based|centered"
    r"|centred|from|originally from))?" + _LOC + r"$",
    r"(?:^| )where (?:did|do) (?P<x>.+?) (?:live|come from|originate|start|begin|develop|rise|settle|exist|flourish"
    r"|thrive|grow up|build their (?:empire|cities|city|civilization|pyramids|temples))$",
    r"(?:^| )(?:know|tell me|tell us|show me|wondering|wonder|curious|idea|clue|explain|remind me|sure|forgot|find out"
    r"|figure out|understand|learn) where (?P<x>.+?) (?:is|are)" + _LOC + r"$",
    r"(?:^| )(?:what|which) (?:part|region|area) of the (?:world|globe|map) (?:is|are) (?P<x>.+?)(?: located| situated)?(?: in| on)?$",
    r"(?:^| )where (?:can|do|would|could) (?:i|you|we) find (?P<x>.+?) on (?:a|the) (?:world )?(?:map|globe)$",
)]
_CONT = r"(?:what|which) continent"
_CONTINENT = [re.compile(p) for p in (
    r"(?:^| )" + _CONT + r" (?:is|are|was|were) (?P<x>.+?)(?: (?:located|situated|found|based|centered))?(?: in| on| part of"
    r"| a part of| at| considered part of| from)?$",
    r"(?:^| )" + _CONT + r" (?:did|do|does) (?P<x>.+?) (?:come from|live on|live in|start on|start in|begin on|begin in"
    r"|develop on|develop in|originate on|originate in|originate from|rise on|exist on|exist in|grow up on|flourish on"
    r"|flourish in)$",
    r"(?:^| )" + _CONT + r" (?:does|do) (?P<x>.+?) (?:belong to|belong in|lie in|lie on|sit in|sit on|fall in|fall under"
    r"|come under|count as part of|be in|be on|go in|go under)$",
    r"(?:^| )(?P<x>.+?) (?:is|are) (?:in|on|part of|located in|located on|found in|found on) (?:what|which) continent$",
    r"(?:^| )(?:know|tell me|tell us|wondering|wonder|curious|idea|clue|remind me|sure|forgot|find out|figure out) "
    + _CONT + r" (?P<x>.+?) (?:is|are)(?: located)?(?: in| on| part of)?$",
    r"(?:^| )" + _CONT + r" (?:has|contains|includes|holds) (?P<x>.+)$",
)]
_CONTINENTS = ("africa", "asia", "europe", "north america", "south america", "oceania", "australia", "antarctica",
               "central america", "the americas")
_CNAMES = "|".join(_CONTINENTS)
_LEAD = r"^(?:(?:so|and|ok|okay|hey|hi|um|hmm|wait|also|but|well|quick question|just curious|random question|question)(?: |$))*"
_CONT_YESNO = re.compile(_LEAD + r"(?:is|are) (?P<x>.+?) (?:really |actually |technically |geographically )?"
                         r"(?:in|on|part of|a part of|located in|considered part of|considered|counted as part of|counted as) "
                         r"(?:the continent of )?(?P<c>(?:" + _CNAMES + r")(?: or (?:in |on )?(?:" + _CNAMES + r"))?)"
                         r"(?: or not)?$")
_LANG = r"(?:language|languages|lang)"
_LANGUAGE = [re.compile(p) for p in (
    r"(?:^| )(?:what|which) " + _LANG + r" (?:do|does|did) (?:they|people|you|the people|the locals|locals|most people"
    r"|folks|people mostly|they mainly|people mainly|people usually|they usually|people there|they mostly) "
    r"(?:speak|talk|use)(?: in)? (?P<x>.+)$",
    r"(?:^| )(?:what|which) " + _LANG + r" (?:do|does) (?:the )?(?:people|folks|locals|citizens|residents|natives) "
    r"(?:of|in|from) (?P<x>.+?) (?:speak|talk|use)$",
    r"(?:^| )(?:what|which) " + _LANG + r" (?:is|are|was) (?:mostly |mainly |commonly |usually |primarily |officially "
    r"|most commonly |widely )?(?:spoken|used|talked) in (?P<x>.+)$",
    r"(?:^| )(?:what|which) (?:is|are|was) (?:the )?(?:official |main |national |primary |native |first |most common "
    r"|dominant |common |predominant |local |mother |most spoken )?(?:language|languages|tongue) (?:of|in|spoken in|used in) (?P<x>.+)$",
    r"(?:^| )what (?:do|does) (?:they|people|the people|people mostly|the locals|locals) (?:speak|talk) in (?P<x>.+)$",
    r"(?:^| )(?:what|which) " + _LANG + r" (?:does|do) (?P<x>.+?) (?:speak|use|have)$",
    r"(?:^| )(?:what|which) (?:is|are) (?P<x>.+?)'s? (?:official |main |national |primary )?(?:language|languages)$",
)]
_MONEY = r"(?:currency|currencies|money|cash)"
_CURRENCY = [re.compile(p) for p in (
    r"(?:^| )(?:what|which) " + _MONEY + r" (?:do|does) (?:they|people|you|the people|the locals|locals|i|we) "
    r"(?:use|have|spend|pay with)(?: in)? (?P<x>.+)$",
    r"(?:^| )(?:what|which) " + _MONEY + r" (?:is|are) (?:used|accepted|spent|official) in (?P<x>.+)$",
    r"(?:^| )(?:what|which) " + _MONEY + r" (?:does|do) (?P<x>.+?) (?:use|have)$",
    r"(?:^| )(?:what|which) (?:is|are|was) (?:the )?(?:official |national |local |main )?(?:currency|currencies|money) "
    r"(?:of|in|used in|for)(?: the country of)? (?P<x>.+?)(?: called)?$",
    r"(?:^| )(?:what|which) (?:is|are) (?P<x>.+?)'s? (?:official |national |local )?(?:currency|money)(?: called)?$",
    r"(?:^| )what do (?:they|people|the locals|locals) use (?:for|as) (?:money|currency) in (?P<x>.+)$",
    r"^(?:the )?(?:currency|money) (?:of|in|used in) (?P<x>.+)$",
)]
# "What country is Nairobi in?": capital cities only (landmarks and other cities are not in these tables).
_WHICH = r"(?:what|which) (?:modern |modern day |present day )?(?:country|countries|state|us state|city|province)"
_WHICH_COUNTRY = [re.compile(p) for p in (
    r"(?:^| )" + _WHICH + r" (?:is|are|was|were) (?P<x>.+?) (?:in|located in|found in|part of|in today|on)$",
    r"(?:^| )in " + _WHICH + r" (?:is|are|was|were|can you find|can i find|will i find|do you find) (?P<x>.+?)"
    r"(?: located| found| situated)?$",
    r"(?:^| )where (?:can|could|do|would) (?:i|you|we|one) (?:find|see|visit) (?P<x>.+?)(?: in person)?$",
)]
# Words that may trail the place: "Where is Peru located exactly, please?"
_FILLER = frozenset("please again exactly now currently today nowadays anyway actually really then though right "
                    "located situated found on map globe world in geographically officially mainly mostly usually "
                    "for my our a an homework quiz test class school project assignment trivia real quick".split())
_PREFIXES = ("the country of ", "the nation of ", "the island nation of ", "the island of ", "the country ",
             "country of ", "the ")
# Words that may trail an ancient name: "Where did the Maya people live?", "the Inca civilization".
_ANCIENT_FILLER = _FILLER | frozenset("civilization civilisation civilizations empire empires people peoples kingdom "
                                      "culture society originally ancient times long ago back".split())
_PRONOUNS = frozenset(("it", "there", "that country", "this country", "that place", "the country"))
# Capitals whose names usually mean somewhere else, or need more than one line.
_CITY_SKIP = frozenset(("victoria", "kingston", "georgetown", "san jose", "washington d c", "washington dc", "hamilton",
                        "st john's", "saint john's", "jerusalem", "santiago", "nassau", "castries", "roseau", "belmopan"))
# Aliases that are everyday words, never read as a country mention elsewhere in the message.
_NOT_MENTIONS = frozenset(("us", "you s", "america", "the states", "chad", "jordan", "turkey", "guinea", "china"))
_TRIP = frozenset(("trip", "travel", "traveling", "travelling", "visit", "visiting", "vacation", "holiday", "honeymoon",
                   "fly", "flying", "flight", "backpacking", "cruise", "tour", "touring", "itinerary", "moving", "relocating", "going"))

_BY_NAME = None
_BY_CITY = None
_BY_ANCIENT = None
_BY_LANDMARK = None
_MAXN = 1


def _load():
    global _BY_NAME, _BY_CITY, _BY_ANCIENT, _BY_LANDMARK, _MAXN
    if _BY_NAME is not None:
        return
    rows = {}
    for table in _TABLES:
        for display, continent, where, langs, money in table.COUNTRIES:
            rows[display] = {"display": display, "continent": continent, "where": where, "langs": langs,
                             "money": money, "capital": ""}
    by_name, by_city, maxn = {}, {}, 1
    for display, aliases, capital, _note in capitals_data.COUNTRIES:
        row = rows.get(display)
        if row is None:
            continue
        row["capital"] = capital
        bare = display[4:] if display.startswith("the ") else display
        for n in [bare, display] + list(aliases):
            key = normalize(n)
            if key and key not in by_name:
                by_name[key] = row
                maxn = max(maxn, len(key.split()))
        key = normalize(capital)
        if capital not in capitals_data.CITY_STATES and key not in _CITY_SKIP:
            for k in {key, re.sub(r"^the city of ", "", key)}:
                by_city.setdefault(k, (capital, row))
                maxn = max(maxn, len(k.split()))
    # A capital that shares its country's name ("Luxembourg", "Djibouti") is answered as the country.
    by_city = {k: v for k, v in by_city.items() if k not in by_name}
    by_ancient = {}
    for names, continent, where, when in ancient.ANCIENT:
        row = {"continent": continent, "where": where, "when": when}
        for n in names:
            key = normalize(n)
            by_ancient.setdefault(key, row)
            maxn = max(maxn, len(key.split()))
    by_landmark = {}
    for display, names, continent, where in landmarks.LANDMARKS:
        row = {"display": display, "continent": continent, "where": where}
        for n in names:
            key = normalize(n)
            if key not in by_name and key not in by_city:
                by_landmark.setdefault(key, row)
                maxn = max(maxn, len(key.split()))
    _BY_NAME, _BY_CITY, _BY_ANCIENT, _BY_LANDMARK, _MAXN = by_name, by_city, by_ancient, by_landmark, maxn


def _lookup(text, index, prefixes=_PREFIXES, filler=_FILLER):
    """The row when the phrase is one known name plus filler words only, else None."""
    for prefix in ("",) + prefixes:
        if prefix and not text.startswith(prefix):
            continue
        words = text[len(prefix):].split()
        for n in range(min(_MAXN, len(words)), 0, -1):
            row = index.get(" ".join(words[:n]))
            if row is not None and all(w in filler for w in words[n:]):
                return row
    return None


def _ancient(text):
    return _lookup(text.strip(), _BY_ANCIENT, ("the ", "ancient ", "the ancient "), _ANCIENT_FILLER)


def _landmark(text):
    return _lookup(text.strip(), _BY_LANDMARK, ("the ", "the famous ", "famous "))


def landmark_text(row, kind):
    if kind == "where":
        return row["where"]
    if _full(row["continent"]):
        return row["continent"]
    return "%s is in %s. %s" % (_cap(row["display"]), row["continent"], row["where"])


def _mentioned(text):
    """The one country named anywhere in the message, for "Where is it?" after "We're off to Peru."."""
    words, found, i = text.replace("?", " ").replace(".", " ").split(), [], 0
    while i < len(words):
        for n in range(min(_MAXN, len(words) - i), 0, -1):
            key = " ".join(words[i:i + n])
            row = None if key in _NOT_MENTIONS else _BY_NAME.get(key)
            if row is not None:
                if row not in found:
                    found.append(row)
                i += n - 1
                break
        i += 1
    return found[0] if len(found) == 1 else None


def _cap(text):
    return text[0].upper() + text[1:]


def _full(field):
    return field.endswith(".")


def where_text(row):
    if _full(row["where"]):
        return row["where"]
    text = "%s is %s." % (_cap(row["display"]), row["where"])
    if row["capital"] and row["capital"] not in capitals_data.CITY_STATES:
        text += " Its capital is %s" % row["capital"]
        text += "" if text.endswith(".") else "."
    return text


def continent_text(row):
    if _full(row["continent"]):
        return row["continent"]
    if _full(row["where"]):
        return "%s is in %s. %s" % (_cap(row["display"]), row["continent"], row["where"])
    if row["where"].split(",")[0] == "in " + row["continent"]:
        # "in North America, between Canada and Mexico..." already opens with the continent.
        return "%s is %s." % (_cap(row["display"]), row["where"])
    return "%s is in %s. It's %s." % (_cap(row["display"]), row["continent"], row["where"])


def language_text(row):
    if _full(row["langs"]):
        return row["langs"]
    return "In %s, people speak %s." % (row["display"], row["langs"])


def currency_text(row):
    if _full(row["money"]):
        return row["money"]
    return "%s uses %s." % (_cap(row["display"]), row["money"])


def city_text(city, row):
    if _full(row["where"]):
        return "%s is the capital of %s. %s" % (_cap(city), row["display"], row["where"])
    return "%s is the capital of %s, %s." % (_cap(city), row["display"], row["where"])


def _yes_no(row, asked):
    """"Is Egypt in Africa?": yes or no from the row's continent, then the continent sentence."""
    text = continent_text(row)
    if " or " in asked:
        return text
    asked = asked.replace("the americas", "america")
    named = re.search(r"\b%s\b" % asked, normalize(row["continent"])) is not None
    if asked == "central america":
        is_yes = "Central America" in row["where"]
    elif asked == "australia":
        is_yes = row["display"] == "Australia"
    elif asked == "oceania":
        is_yes = row["continent"] == "Oceania" or row["display"] == "Australia"
    else:
        is_yes = named
    if _full(row["continent"]) and named:
        return text
    return ("Yes. " if is_yes else "No. ") + text


class Places(object):
    name = "places"
    keywords = frozenset(("where", "whereabouts", "continent", "language", "languages", "speak", "spoken", "currency",
                          "currencies", "money", "cash", "country", "located", "africa", "asia", "europe", "america",
                          "oceania", "australia", "antarctica", "americas", "world", "state", "city"))
    priority = 4

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        _load()
        trip = bool(turn.wordset & _TRIP)
        for s in reversed(turn.sentences or (turn.text,)):
            s = s.replace("?", " ").replace(",", " ").strip()
            s = re.sub(r"\s+", " ", s)
            c = self._answer(s, turn, trip)
            if c:
                return [c]
        return []

    def _row(self, x, turn):
        x = x.strip()
        if x in _PRONOUNS:
            return _mentioned(turn.text)
        return _lookup(x, _BY_NAME)

    def _answer(self, s, turn, trip):
        m = _CONT_YESNO.search(s)
        if m:
            row = self._row(m.group("x"), turn)
            if row:
                return Candidate(_yes_no(row, m.group("c")), 0.9, self.name, "places.continent_yesno")
        fact = 0.78 if trip else 0.9
        for rxs, say, score, note in ((_CONTINENT, continent_text, 0.9, "continent"),
                                      (_LANGUAGE, language_text, fact, "language"),
                                      (_CURRENCY, currency_text, fact, "currency"),
                                      (_WHERE, where_text, 0.9, "where")):
            for rx in rxs:
                m = rx.search(s)
                if not m:
                    continue
                row = self._row(m.group("x"), turn)
                if row:
                    return Candidate(say(row), score, self.name, "places." + note)
                if note not in ("where", "continent"):
                    continue
                if note == "where":
                    c = self._city(m.group("x"))
                    if c:
                        return c
                old = _ancient(m.group("x"))
                if old:
                    text = old[note] + (" " + old["when"] if old["when"] else "")
                    return Candidate(text, 0.9, self.name, "places.ancient_" + note)
                mark = _landmark(m.group("x"))
                if mark:
                    return Candidate(landmark_text(mark, note), 0.9, self.name, "places.landmark_" + note)
        for rx in _WHICH_COUNTRY:
            m = rx.search(s)
            if not m:
                continue
            old = _ancient(m.group("x"))
            if old:
                text = old["where"] + (" " + old["when"] if old["when"] else "")
                return Candidate(text, 0.9, self.name, "places.ancient_where")
            mark = _landmark(m.group("x"))
            if mark:
                return Candidate(mark["where"], 0.9, self.name, "places.landmark_where")
            c = self._city(m.group("x"))
            if c:
                return c
        return None

    def _city(self, x):
        hit = _lookup(x.strip(), _BY_CITY)
        if hit is None:
            return None
        capital, row = hit
        return Candidate(city_text(capital, row), 0.88, self.name, "places.capital_city")


MODULE = Places()
