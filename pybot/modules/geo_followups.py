"""Geography asks people make after a capital, country or river answer, and the same asks as first
messages (task #850):

    "What's the population of Tokyo?" / "How many people live in Canada?"   -> the figure
    "What's the population?" / "How many people live there?"                -> the place the conversation
        is about; after a capital or largest-city ask, that city and its country
    "Which countries does the Danube flow through?" / "How long is the Nile?" / "Where does the Amazon
        start?" / "Where does the Rhine end?"                                -> the river row
    "Which countries does it flow through?" / "How long is it?" after a river answer -> the same, with the
        river from the conversation (only when it talked about rivers, so "How long is it?" after a Nile
        cruise is left alone)
    "What currency do they use?" / "What's the language?" after a country answer -> places' answer, low,
        so a traveler's answer from another module still wins
    "Is Sydney the capital?" after "What's the capital of Australia?"      -> yes or no for that country

Figures live in pybot/knowledge/geography/populations.py and rivers in rivers.py; place names and
aliases come from capitals.py. A place or river the tables do not know gets no answer.
"""

import re

from ..core.types import Candidate
from ..knowledge.geography import capitals as capdata
from ..knowledge.geography import populations, rivers
from ..understanding.normalize import normalize
from . import places

SCORE = 0.88
LOW = 0.45  # language and currency follow-ups: other modules know the traveler's version

_LEAD = (r"^(?:(?:so|and|ok|okay|oh|also|then|hmm|wait|cool|great|nice|wow|interesting|but|well|right|alright"
         r"|what about|how about)(?: |$))*")
_POP_WORDS = r"(?:people|persons|residents|inhabitants|citizens|humans|folks)"
_NAMED_POP = [re.compile(p) for p in (
    r"(?:^| )(?:what|whats) (?:is|was|s) (?:the )?(?:current |total |estimated |approximate |exact |overall |present "
    r"|latest |rough )?population (?:of|in|for) (?P<x>.+)$",
    r"(?:^| )(?:what|how big|how large|how high) is (?P<x>.+?) (?:current |total )?population$",
    r"(?:^| )how (?:many|much) " + _POP_WORDS + r" (?:live|living|are living|reside|are|are there|there are) "
    r"(?:in|on) (?P<x>.+)$",
    r"(?:^| )how many " + _POP_WORDS + r" call (?P<x>.+?) home$",
    r"(?:^| )how many " + _POP_WORDS + r" (?:does|do|did) (?P<x>.+?) have$",
    r"(?:^| )how (?:populated|populous|crowded) is (?P<x>.+)$",
    r"(?:^| )(?:how big|how large|what) is the population (?:of|in) (?P<x>.+)$",
    r"(?:^| )(?:tell me|know|wondering|wonder|curious|idea|find out|remind me|sure) (?:what |about )?(?:the )?"
    r"population (?:of|in) (?P<x>.+?)(?: is| was)?$",
    r"^(?:the )?population (?:of|in) (?P<x>.+)$",
)]
# Population asks that name no place: "What's the population?", "How many people live there?"
_BARE_POP = [re.compile(_LEAD + p + r"$") for p in (
    r"(?:(?:what|whats) (?:is|s) )?(?:the |its |their )?(?:current |total |approximate )?population"
    r"(?: (?:there|of it|of that|of the (?:city|country|capital|place|state)|then|now|like|size))?",
    r"how (?:many|much) " + _POP_WORDS + r" (?:live|living|are living|reside|are) (?:there|in it|over there"
    r"|in (?:that|this|the) (?:city|country|place|state|capital))",
    r"how (?:many|much) " + _POP_WORDS + r" (?:are there|live there|are in it)",
    r"how many " + _POP_WORDS + r" (?:does|do) (?:it|they|that (?:city|country)|the (?:city|country|capital)) have",
    r"how (?:populated|populous|crowded) is (?:it|that|the (?:city|country|capital)|that (?:city|country))",
)]
_PRONOUNS = frozenset(("it", "there", "that", "this", "they", "over there", "that country", "this country",
                       "the country", "that city", "this city", "the city", "that place", "this place", "the place",
                       "the capital", "the capital city", "that state", "the state"))
# What "what is X population" leaves in X when no place is named: "What is the population?"
_NO_PLACE = frozenset(("the", "its", "their", "the current", "the total", "the estimated", "the approximate"))
# Things a river name can describe, which "it" then means instead: "We're doing a Nile cruise. How long is it?"
_NOT_THE_RIVER = frozenset("""
    cruise cruises trip trips tour tours vacation holiday boat boats ride journey voyage safari hike excursion
    visit flight documentary movie film book show series song game festival race marathon swim delta valley
    basin rainforest forest jungle region company store app
""".split())

_FLOW = r"(?:flow|flows|run|runs|go|goes|pass|passes|travel|travels|wind|winds|cut|cuts|stretch|stretches)"
_THROUGH = [re.compile(p) for p in (
    r"(?:^| )(?:what|which|how many) (?:countries|country|states|state|nations|places|provinces) (?:does|do|did) "
    r"(?P<x>.+?) " + _FLOW + r" (?:through|across|in|by|past)$",
    r"(?:^| )(?:what|which|how many) (?:countries|country|states|state|nations|places|provinces) (?:does|do|did) "
    r"(?P<x>.+?) (?:cross|touch|pass through|go through|run through|flow through|border|reach|span)$",
    r"(?:^| )(?:what|which|how many) (?:countries|country|states|nations) (?:is|are) (?P<x>.+?) in$",
    r"(?:^| )(?:what|which) (?:countries|country|states) (?:are|is) (?:on|along) (?P<x>.+)$",
    r"(?:^| )(?:what|which) (?:countries|country|states) (?:does|do) (?P<x>.+?) (?:flow|run|go|pass) through$",
    r"(?:^| )where (?:does|do) (?P<x>.+?) (?:flow|run)(?: through)?$",
)]
_THROUGH_YN = re.compile(
    r"(?:^| )(?:does|do|did|is|can) (?P<x>.+?) (?:also )?(?:flow|run|go|pass|travel|reach)(?:ing)? (?:through|into|across|in) "
    r"(?:any |other |more |several |many |multiple |different |a lot of |lots of )*(?:other )?"
    r"(?:countries|country|states|nations|places)(?: (?:too|as well|besides .+|other than .+|apart from .+|except .+"
    r"|outside .+))?$")
_LENGTH = [re.compile(p) for p in (
    r"(?:^| )how (?:long|many (?:miles|km|kilometers|kilometres)(?: long)?) (?:is|was) (?P<x>.+?)(?: in (?:miles|km"
    r"|kilometers|kilometres|total))?(?: long)?$",
    r"(?:^| )(?:what|whats) (?:is|s) (?:the )?(?:total |exact |approximate )?length of (?P<x>.+)$",
    r"(?:^| )(?:what|whats) (?:is|s) (?P<x>.+?) length$",
    r"(?:^| )how (?:long|far) does (?P<x>.+?) (?:run|flow|stretch|go)(?: for)?$",
)]
_SOURCE = [re.compile(p) for p in (
    r"(?:^| )where (?:does|do|did) (?P<x>.+?) (?:start|begin|originate|come from|rise|flow from|start from|begin from"
    r"|get its water from|get its water)$",
    r"(?:^| )(?:what|where) (?:is|s|are) (?:the )?(?:source|sources|origin|start|beginning|headwaters) of (?P<x>.+)$",
)]
_MOUTH = [re.compile(p) for p in (
    r"(?:^| )where (?:does|do|did) (?P<x>.+?) (?:end|finish|empty|drain|end up|flow out|meet the (?:sea|ocean)"
    r"|flow into|run into|empty into|drain into|flow to|lead to|go)(?: into| to)?$",
    r"(?:^| )(?:what|which) (?:sea|ocean|body of water|gulf|bay) (?:does|do|did) (?P<x>.+?) (?:flow|empty|drain|run|go"
    r"|end|lead|feed)(?: into| in| to)?$",
    r"(?:^| )(?:what|where) (?:is|s) (?:the )?mouth of (?P<x>.+)$",
)]
_RIVER_TALK = re.compile(r"\b(?:rivers?|flows?|flowing|tributary|tributaries|stream|streams)\b")
_RIVER_PRONOUNS = frozenset(("it", "that", "this", "the river", "that river", "this river", "the same river"))
_RIVER_FILLER = frozenset("exactly approximately roughly about in total altogether overall long miles km please "
                          "again then today now".split())
_PLACE_FILLER = frozenset("now currently today right these days nowadays approximately roughly about exactly in "
                          "total altogether overall as of please again actually anyway itself alone proper area "
                          "metro 2023 2024 2025".split())
_PLACE_PREFIXES = ("the country of ", "the nation of ", "the city of ", "the state of ", "the province of ",
                   "the island of ", "the island nation of ", "the town of ")

# "Is Sydney the capital?" (the capitals module answers it when the country is named).
_CAPCHECK = re.compile(_LEAD + r"(?:is|was|is not|was not) (?P<c>.+?) (?:really |actually |still |also |not |even )?"
                       r"(?:the |its |their )?(?:capital|capitol)(?: city)?(?: (?:too|as well|then|either|of it|there"
                       r"|instead|of that country|or not))?$")

_LANG_BARE = re.compile(_LEAD + r"(?:(?:what|which) (?:language|languages) (?:do|does|did) (?:they|people|the people"
                        r"|the locals|locals|you|most people|folks|people there) (?:speak|talk|use)(?: there| over there"
                        r"| in that country| in it)?|(?:what|whats) (?:is|s|are) (?:the|their|its) (?:official |main "
                        r"|national |native |local |primary )?(?:language|languages)(?: there| spoken there)?"
                        r"|(?:the )?(?:official |main |national |local )?(?:language|languages))$")
_MONEY_BARE = re.compile(_LEAD + r"(?:(?:what|which) (?:currency|currencies|money) (?:do|does|did) (?:they|people"
                         r"|the people|the locals|locals|you|we|i) (?:use|have|spend|pay with)(?: there| over there"
                         r"| in that country| in it)?|(?:what|whats) (?:is|s|are) (?:the|their|its) (?:official "
                         r"|national |local |main )?currency(?: called| there| used there)?"
                         r"|(?:the )?(?:official |local |national )?currency)$")

# Aliases that are everyday words, names or short forms: matched in an ask, never when scanning earlier turns.
_NO_SCAN = frozenset(("us", "america", "la", "l a", "sf", "dc", "d c", "rio", "vegas", "chad", "jordan", "turkey",
                      "guinea", "georgia", "niger", "victoria", "washington", "the big apple", "manhattan"))
# Names that mean a city and its state about equally: answer both.
_BOTH = {"new york": ("New York City", "New York"), "washington": ("Washington, D.C.", "Washington")}

_INDEX = None      # normalized name -> ("place" | "city", display)
_RIVERS = None     # normalized river reference -> row
_CITY_ROWS = {}    # display -> (country, figure)
_CAPITAL_OF = {}   # place display -> (capital, note)
_CAPITAL_NAMES = {}  # normalized capital -> capital
_MAXN = 1
_RMAXN = 1


def _load():
    global _INDEX, _RIVERS, _MAXN, _RMAXN
    if _INDEX is not None:
        return
    index, maxn = {}, 1
    for table, is_state in ((capdata.COUNTRIES, False), (capdata.STATES, True)):
        for display, aliases, capital, note in table:
            _CAPITAL_OF.setdefault(display, (capital, note))
            _CAPITAL_NAMES.setdefault(normalize(capital), capital)
            if display not in populations.PLACES:
                continue
            bare = display[4:] if display.startswith("the ") else display
            names = [bare, display] + list(aliases)
            if is_state:
                names += [bare + " state", "state of " + bare]
            if display == "the United States":
                names += ["the us", "usa", "the usa", "america", "the united states of america", "the u s",
                          "the u s a", "u s a"]
            for n in names:
                key = normalize(n)
                if not key or key == "us":
                    continue
                if key not in index or is_state:
                    index[key] = ("place", display)
                    maxn = max(maxn, len(key.split()))
    for display, aliases, country, figure in populations.CITIES:
        _CITY_ROWS[display] = (country, figure)
        for n in [display] + list(aliases):
            key = normalize(n)
            if key and (key not in index or index[key][0] != "place"):
                index[key] = ("city", display)
                maxn = max(maxn, len(key.split()))
    index.pop("victoria", None)
    river_index, rmaxn = {}, 1
    for row in rivers.RIVERS:
        name, aliases, bare_ok = row[0], row[1], row[2]
        for n in [name] + list(aliases):
            key = normalize(n)
            forms = ["the " + key, key + " river", "the " + key + " river", "river " + key, "the river " + key]
            if bare_ok or key.endswith(" river"):
                forms.append(key)
            for f in forms:
                river_index.setdefault(f, row)
                rmaxn = max(rmaxn, len(f.split()))
    _INDEX, _RIVERS, _MAXN, _RMAXN = index, river_index, maxn, rmaxn


def _clean(s):
    s = s.replace("'s ", " ").replace("'s", "").replace("'", "")
    s = re.sub(r"[?!.,;:]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _scan(text, index, maxn, skip=_NO_SCAN):
    """Every (start, value) of a known name in normalized `text`, longest names first, left to right."""
    words, out, i = _clean(text).split(), [], 0
    while i < len(words):
        for n in range(min(maxn, len(words) - i), 0, -1):
            key = " ".join(words[i:i + n])
            hit = index.get(key)
            if hit is not None and key not in skip:
                out.append(hit)
                i += n
                break
        else:
            i += 1
    return out


def _lookup_place(x):
    """("place" | "city" | "both", display) when phrase x is one known place plus filler, else None."""
    x = x.strip()
    for prefix in ("",) + _PLACE_PREFIXES:
        if prefix and not x.startswith(prefix):
            continue
        rest = x[len(prefix):]
        if rest in _BOTH:
            return ("both", rest)
        words = rest.split()
        for n in range(min(_MAXN, len(words)), 0, -1):
            hit = _INDEX.get(" ".join(words[:n]))
            if hit is None:
                continue
            tail = [w for w in words[n:] if w not in _PLACE_FILLER]
            if not tail:
                return hit
            if hit[0] == "city":
                # "Paris, France": the city's own country may trail it.
                country = _INDEX.get(" ".join(tail))
                if country and country[1] == _CITY_ROWS[hit[1]][0]:
                    return hit
            return None
    return None


def _lookup_river(x):
    words = x.strip().split()
    for n in range(min(_RMAXN, len(words)), 0, -1):
        row = _RIVERS.get(" ".join(words[:n]))
        if row is not None and all(w in _RIVER_FILLER for w in words[n:]):
            return row
    return None


def _cap(text):
    return text[0].upper() + text[1:]


def _asks_city(text):
    return bool(re.search(r"\b(?:capital|capitals|capitol|city|cities|largest|biggest)\b", text))


def _subject(turn, ctx):
    """The place a bare population ask is about: ("city", display, country or None) or ("place", display, None)."""
    own = _scan(turn.text, _INDEX, _MAXN)
    if own:
        kind, display = own[0]
        return (kind, display, None)
    for user, reply in list(reversed(ctx.history or []))[:3]:
        u = normalize(user)
        found = _scan(u, _INDEX, _MAXN)
        cities = [d for k, d in found if k == "city"]
        lands = [d for k, d in found if k == "place"]
        if cities:
            return ("city", cities[0], None)
        if lands and _asks_city(u):
            # "What's the capital of Japan?" then "What's the population?": the city and its country.
            for k, d in _scan(normalize(reply), _INDEX, _MAXN):
                if k == "city" and _CITY_ROWS[d][0] == lands[0]:
                    return ("city", d, lands[0])
        if lands:
            return ("place", lands[0], None)
        found = _scan(normalize(reply), _INDEX, _MAXN)
        if found:
            kind, display = found[0]
            return (kind, display, None)
    return None


def _country(turn, ctx):
    """The country the conversation is about, for language, currency and capital follow-ups."""
    for text in [turn.text] + [t for pair in list(reversed(ctx.history or []))[:2] for t in (normalize(pair[0]),
                                                                                        normalize(pair[1]))]:
        for kind, display in _scan(text, _INDEX, _MAXN):
            if kind == "place":
                return display
            if kind == "city":
                return _CITY_ROWS[display][0]
    return None


def _place_sentence(display):
    return "%s has %s." % (_cap(display), populations.PLACES[display])


def _city_sentence(display):
    return "%s has %s." % (display, _CITY_ROWS[display][1])


def _pop_reply(kind, display, country=None):
    if kind == "both":
        city, state = _BOTH[display]
        return "%s has %s. %s State has %s." % (city, _CITY_ROWS[city][1], state, populations.PLACES[state])
    if kind == "city":
        text = _city_sentence(display)
        if country and country in populations.PLACES:
            text += " %s as a whole has %s." % (_cap(country), populations.PLACES[country])
        return text
    return _place_sentence(display)


def _river_ref(x, turn, ctx):
    """The river row phrase x names, or the conversation's river when x is a pronoun."""
    x = x.strip()
    if x not in _RIVER_PRONOUNS:
        return _lookup_river(x)
    for user, reply in list(reversed(ctx.history or []))[:2]:
        u = normalize(user)
        if set(u.split()) & _NOT_THE_RIVER:
            return None
        named = _scan(u, _RIVERS, _RMAXN, ())
        r = normalize(reply)
        if not (_RIVER_TALK.search(u) or _RIVER_TALK.search(turn.text) or re.search(r"\brivers?\b", r)):
            return None
        if named:
            return named[0]
        found = _scan(r, _RIVERS, _RMAXN, ())
        if found:
            return found[0]
    return None


class GeoFollowups(object):
    name = "geo_followups"
    keywords = frozenset("""
        population populated populous crowded people residents inhabitants citizens live living
        river rivers flow flows run runs long length miles km source start begin originate end empty drain mouth
        countries country states sea ocean capital capitol currency language languages
    """.split()) | frozenset(normalize(r[0]).split()[0] for r in rivers.RIVERS) | frozenset(
        normalize(a).split()[0] for r in rivers.RIVERS for a in r[1])
    priority = 4

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        _load()
        for s in reversed(turn.sentences or (turn.text,)):
            s = _clean(s)
            if not s:
                continue
            c = self._answer(s, turn, ctx)
            if c:
                return [c]
        return []

    def _answer(self, s, turn, ctx):
        history = bool(ctx.history)
        for rx in _NAMED_POP:
            m = rx.search(s)
            if m:
                x = m.group("x").strip()
                if x in _PRONOUNS or x in _NO_PLACE:
                    break
                hit = _lookup_place(x)
                if hit:
                    return Candidate(_pop_reply(*hit), SCORE, self.name, "geo.population")
                if re.search(r"\b(?:the )?(?:world|earth|planet)\b", x) and len(x.split()) <= 3:
                    return Candidate(populations.WORLD, SCORE, self.name, "geo.population_world")
                return None
        if any(rx.search(s) for rx in _BARE_POP) or self._pronoun_pop(s):
            hit = _subject(turn, ctx)
            if hit and (hit[0] == "city" or hit[1] in populations.PLACES):
                return Candidate(_pop_reply(*hit), SCORE, self.name, "geo.population_followup")
            return None
        c = self._river(s, turn, ctx)
        if c:
            return c
        if not history:
            return None
        m = _CAPCHECK.search(s)
        if m:
            return self._capital_check(m.group("c").strip(), turn, ctx)
        for rx, say, note in ((_LANG_BARE, places.language_text, "geo.language_followup"),
                              (_MONEY_BARE, places.currency_text, "geo.currency_followup")):
            if rx.search(s):
                country = _country(turn, ctx)
                row = _places_row(country)
                if row:
                    return Candidate(say(row), LOW, self.name, note)
                return None
        return None

    @staticmethod
    def _pronoun_pop(s):
        for rx in _NAMED_POP:
            m = rx.search(s)
            if m and m.group("x").strip() in _PRONOUNS:
                return True
        return False

    def _river(self, s, turn, ctx):
        for rxs, field, note in ((_THROUGH, 4, "through"), (_LENGTH, 5, "length"), (_SOURCE, 6, "source"),
                                 (_MOUTH, 7, "mouth")):
            for rx in rxs:
                m = rx.search(s)
                if not m:
                    continue
                row = _river_ref(m.group("x"), turn, ctx)
                if row:
                    return Candidate(row[field], SCORE, self.name, "geo.river_" + note)
        m = _THROUGH_YN.search(s)
        if m:
            row = _river_ref(m.group("x"), turn, ctx)
            if row:
                text = row[4]
                lead = "Yes, " if row[3] else "No, "
                return Candidate(lead + text[0].lower() + text[1:], SCORE, self.name, "geo.river_through")
        return None

    def _capital_check(self, c, turn, ctx):
        if c in _PRONOUNS or c not in _CAPITAL_NAMES and _INDEX.get(c, ("",))[0] != "city":
            return None
        country = None
        for user, reply in list(reversed(ctx.history))[:2]:
            for text in (normalize(user), normalize(reply)):
                lands = [d for k, d in _scan(text, _INDEX, _MAXN) if k == "place"]
                if lands:
                    country = lands[0]
                    break
            if country:
                break
        if country is None or country not in _CAPITAL_OF:
            return None
        capital, note = _CAPITAL_OF[country]
        key = normalize(capital)
        if c == key or key.startswith(c + " ") or _plain(c) == _plain(key):
            text = "Yes, %s is the capital of %s." % (capital, country)
        else:
            named = _CAPITAL_NAMES.get(c) or (_INDEX.get(c) or ("", c.title()))[1]
            text = "No, the capital of %s is %s, not %s." % (country, capital, named)
            text = text.replace("..", ".")
        if note:
            text += " " + note
        return Candidate(text, 0.9, self.name, "geo.capital_check")


_ACCENTS = {ord(a): b for a, b in zip("áàâãäéèêëíìîïóòôõöúùûüçñ", "aaaaaeeeeiiiiooooouuuucn")}


def _plain(text):
    return text.translate(_ACCENTS)


_PLACES_ROWS = None


def _places_row(display):
    global _PLACES_ROWS
    if display is None:
        return None
    if _PLACES_ROWS is None:
        places._load()
        _PLACES_ROWS = {row["display"]: row for row in places._BY_NAME.values()}
    return _PLACES_ROWS.get(display)


MODULE = GeoFollowups()
