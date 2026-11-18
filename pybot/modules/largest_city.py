"""Largest city of a country, state or province: "What's the biggest city in Canada?", "Is Sydney the
largest city in Australia?", "Is Paris also France's largest city?", and the follow-up "Is it the
largest city too?" after a capital question, which takes the place from the earlier turns (task #751).

Places, their other names and capitals come from knowledge/geography/capitals.py. LARGEST names the
largest city where it is not the capital, SAME lists places whose capital is also the largest city;
a place in neither gets no answer, so the reply is never a guess. Asks about the world or a continent
are left to the records module."""

import re

from ..core.types import Candidate
from ..knowledge.geography import capitals as capdata
from ..understanding.normalize import normalize

SCORE = 0.9

# display name in capitals.py -> (largest city, what to add about it)
LARGEST = {
    "the United States": ("New York City", "with over 8 million people and nearly 20 million in its metro area"),
    "Canada": ("Toronto", "with about 3 million people and over 6 million in the Greater Toronto Area"),
    "Australia": ("Sydney", "with about 5.5 million people, though Melbourne is now almost as big"),
    "Brazil": ("São Paulo", "with about 11.5 million people and over 21 million in its metro area"),
    "China": ("Shanghai", "with nearly 25 million people"),
    "India": ("Mumbai", "with about 12.5 million people in the city itself, though the Delhi metro area has "
                        "grown bigger"),
    "Turkey": ("Istanbul", "with about 15.5 million people"),
    "Switzerland": ("Zürich", "with about 440,000 people"),
    "New Zealand": ("Auckland", "home to about a third of all New Zealanders"),
    "Pakistan": ("Karachi", "with about 20 million people"),
    "Vietnam": ("Ho Chi Minh City", "with about 9 million people"),
    "Nigeria": ("Lagos", "the country's business hub and one of Africa's biggest cities"),
    "South Africa": ("Johannesburg", "the country's economic center"),
    "Morocco": ("Casablanca", "the country's main port and business center"),
    "the United Arab Emirates": ("Dubai", "with about 3.6 million people"),
    "Tanzania": ("Dar es Salaam", "with over 5 million people"),
    "Bolivia": ("Santa Cruz de la Sierra", "the country's fastest-growing city"),
    "Kazakhstan": ("Almaty", "with about 2.2 million people"),
    "Myanmar": ("Yangon", "the former capital"),
    "Côte d'Ivoire": ("Abidjan", "the economic capital"),
    "Sri Lanka": ("Colombo", "the commercial capital"),
    "Scotland": ("Glasgow", "with about 630,000 people"),
    # US states
    "California": ("Los Angeles", "with nearly 4 million people"),
    "Texas": ("Houston", "with about 2.3 million people"),
    "Florida": ("Jacksonville", "counting people inside city limits, though Miami has the biggest metro area"),
    "New York": ("New York City", "with over 8 million people"),
    "Illinois": ("Chicago", "with about 2.7 million people"),
    "Pennsylvania": ("Philadelphia", "with about 1.6 million people"),
    "Washington": ("Seattle", "with about 750,000 people"),
    "Nevada": ("Las Vegas", "with about 650,000 people"),
    "Michigan": ("Detroit", "with about 630,000 people"),
    "Oregon": ("Portland", "with about 630,000 people"),
    "Louisiana": ("New Orleans", "with about 360,000 people"),
    "Missouri": ("Kansas City", "with about 510,000 people"),
    "North Carolina": ("Charlotte", "with about 900,000 people"),
    "New Jersey": ("Newark", "with about 300,000 people"),
    "Maryland": ("Baltimore", "with about 570,000 people"),
    "Kentucky": ("Louisville", "with about 620,000 people"),
    "Wisconsin": ("Milwaukee", "with about 560,000 people"),
    "Minnesota": ("Minneapolis", "just across the Mississippi from Saint Paul"),
    "Alaska": ("Anchorage", "home to about 40 percent of Alaskans"),
    "Virginia": ("Virginia Beach", "with about 450,000 people"),
    "Kansas": ("Wichita", "with about 400,000 people"),
    "Nebraska": ("Omaha", "with about 480,000 people"),
    "New Mexico": ("Albuquerque", "with about 560,000 people"),
    "Montana": ("Billings", "with about 120,000 people"),
    "Vermont": ("Burlington", "on Lake Champlain"),
    "New Hampshire": ("Manchester", "with about 115,000 people"),
    "Maine": ("Portland", "on the coast of Casco Bay"),
    "Connecticut": ("Bridgeport", "just ahead of Stamford and New Haven"),
    "Delaware": ("Wilmington", "with about 70,000 people"),
    "South Carolina": ("Charleston", "which recently passed Columbia"),
    "Alabama": ("Huntsville", "which recently passed Birmingham"),
    # Canadian provinces
    "Quebec": ("Montreal", "with about 1.8 million people"),
    "British Columbia": ("Vancouver", "with about 2.6 million people in Metro Vancouver"),
    "Alberta": ("Calgary", "with about 1.3 million people"),
}

# Places whose capital is also the largest city.
SAME = frozenset((
    "France", "Germany", "the United Kingdom", "England", "Wales", "Northern Ireland", "Ireland", "Spain",
    "Portugal", "Italy", "Greece", "the Netherlands", "Austria", "Hungary", "Poland", "Romania", "Bulgaria",
    "Serbia", "Croatia", "Slovakia", "Slovenia", "Sweden", "Norway", "Denmark", "Finland", "Iceland", "Estonia",
    "Latvia", "Lithuania", "Ukraine", "Russia", "Japan", "South Korea", "Thailand", "Indonesia", "Malaysia",
    "Bangladesh", "Nepal", "Afghanistan", "Iran", "Iraq", "Saudi Arabia", "Jordan", "Lebanon", "Egypt",
    "Algeria", "Tunisia", "Libya", "Kenya", "Ethiopia", "Uganda", "Rwanda", "Angola", "Zambia", "Zimbabwe",
    "Senegal", "Mali", "Mongolia", "Cambodia", "Mexico", "Cuba", "Jamaica", "Argentina", "Chile", "Peru",
    "Colombia", "Uruguay", "Paraguay",
    "Arizona", "Colorado", "Hawaii", "Idaho", "Indiana", "Iowa", "Massachusetts", "Mississippi",
    "Ohio", "Oklahoma", "Rhode Island", "Tennessee", "Utah", "Wyoming", "Arkansas", "West Virginia",
    "Ontario",
))

_ASK = re.compile(r"\b(?:largest|biggest|most populous|most populated|most crowded) (?:city|cities|town|metropolis)\b"
                  r"|\b(?:city|cities|town) (?:is|has) the (?:largest|biggest|most) (?:population|people)\b"
                  r"|\b(?:which|what) city is (?:the )?(?:largest|biggest|most populous)\b")
# The world, a continent or a region: not one place's largest city.
_WIDE = re.compile(r"\b(?:world|earth|planet|europe|asia|africa|oceania|south america|north america|latin america"
                   r"|middle east|caribbean|scandinavia|history|ever|universe)\b")
# "Washington, D.C." is a city, not the state of Washington.
_SKIP = re.compile(r"\bwashington d ?c\b|\bdistrict of columbia\b")
# "Is Sydney (also) the largest city ...": group c is what they name, maybe "it" or "the capital".
_YESNO = re.compile(r"^(?:so |and |but |wait |ok |okay |oh |hmm |then |also )?(?:is|was|is not|was not) "
                    r"(?P<c>[a-z' .-]+?) (?:also |still |really |actually |even |not )?(?:the |its |their |\w+ s )?"
                    r"(?:largest|biggest|most populous|most populated)\b")
_IT = frozenset(("it", "that", "this", "the capital", "the capital city", "this city", "that city", "the city",
                 "its capital", "their capital"))

_PLACES = None  # normalized name -> display name
_CAPITAL = {}   # display name -> capital
_MAXN = 1


def _load():
    global _PLACES, _MAXN
    if _PLACES is not None:
        return
    places, maxn = {}, 1
    for table, is_state in ((capdata.COUNTRIES, False), (capdata.STATES, True)):
        for display, aliases, capital, _note in table:
            if display not in LARGEST and display not in SAME:
                continue
            _CAPITAL[display] = capital
            bare = display[4:] if display.startswith("the ") else display
            names = [bare, display] + list(aliases)
            if is_state:
                names += [bare + " state", "state of " + bare]
            if display == "the United States":
                names = [n for n in names if normalize(n) != "us"] + ["the us"]
            for n in names:
                key = normalize(n)
                if key and (key not in places or is_state):
                    places[key] = display
                    maxn = max(maxn, len(key.split()))
    _PLACES, _MAXN = places, maxn


def _find_place(text):
    """The display name of the last known place named in normalized `text`, or None."""
    words = text.replace("?", " ").replace("'s ", " ").split()
    found, i = None, 0
    while i < len(words):
        for n in range(min(_MAXN, len(words) - i), 0, -1):
            hit = _PLACES.get(" ".join(words[i:i + n]))
            if hit:
                found = hit
                i += n
                break
        else:
            i += 1
    return found


def _ask_clause(turn):
    """The normalized last question of the message ("That's helpful. Is it the biggest city?" gives "is it
    the biggest city"): normalized text keeps no sentence breaks, so this splits the raw message."""
    parts = [p for p in re.split(r"(?<=[.!?])\s+", (turn.raw or "").strip()) if p.strip()]
    asks = [p for p in parts if p.rstrip().endswith("?")]
    return normalize((asks or parts or [""])[-1]).rstrip(" ?")


def _largest(display):
    if display in LARGEST:
        return LARGEST[display]
    return _CAPITAL[display], ""


def _named(city, c):
    """True when phrase `c` names `city` ("new york" for New York City, "sao paulo" for São Paulo)."""
    key = normalize(city)
    return c in (key, key.replace(" city", ""), _plain(key)) or _plain(c) == _plain(key)


def _plain(text):
    return text.translate(_ACCENTS)


_ACCENTS = {ord(a): b for a, b in zip("áàâãäéèêëíìîïóòôõöúùûüçñ", "aaaaaeeeeiiiiooooouuuucn")}


class LargestCity(object):
    name = "largest_city"
    keywords = frozenset(("largest", "biggest", "populous", "populated", "crowded"))
    priority = 5

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        _load()
        text = turn.text
        m = _ASK.search(text)
        if not m or _WIDE.search(text) or _SKIP.search(text):
            return []
        place = _find_place(text[m.end():]) or _find_place(text[:m.start()])
        if place is None:
            # "Is it also the largest city?" after "What's the capital of Australia?": the earlier turns name it.
            for user, reply in reversed(getattr(ctx, "history", None) or []):
                place = _find_place(normalize(user)) or _find_place(normalize(reply))
                if place:
                    break
        if place is None:
            return []
        city, fact = _largest(place)
        capital = _CAPITAL[place]
        y = _YESNO.search(_ask_clause(turn))
        asked = None
        if y:
            c = y.group("c").strip()
            if c in _IT or c == "capital" or c.startswith(("the capital", "capital ")):
                # "Is it the largest city too?" after a capital question: "it" is that capital. conv_coref
                # rewrites that "it" as "capital" or "capital of japan", which name the capital too.
                last = (getattr(ctx, "history", None) or [("", "")])[-1]
                if c.startswith("the capital") or "capital" in normalize(last[0]) or capital in last[1]:
                    asked = normalize(capital)
            elif c != normalize(place) and c != "the":
                asked = c
        return [Candidate(_reply(place, city, fact, capital, asked), SCORE, self.name,
                          "largest_city." + ("check" if asked else "what"))]


def _reply(place, city, fact, capital, asked):
    lead = "%s is the largest city in %s" % (city, place)
    if fact:
        lead += ", " + fact
    if city == capital:
        body = lead + ", as well as its capital."
    else:
        body = lead + ". The capital is %s" % capital + ("" if capital.endswith(".") else ".")
    if asked is None:
        return body[0].upper() + body[1:]
    if _named(city, asked):
        return "Yes, " + body
    if _named(capital, asked):
        return "No, %s is the capital but not the biggest city. %s." % (capital, lead)
    return "No. " + body


MODULE = LargestCity()
