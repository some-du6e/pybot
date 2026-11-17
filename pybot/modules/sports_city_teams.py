"""Local pro teams for a named place: "What are some local teams in the Chicago area?", "I'm
moving to Denver, which teams should I root for?", "Does Seattle have an NBA team?", "What hockey
team plays in Pittsburgh?".

The ask needs a team word in a which-teams frame and a city, metro or state from
pybot/usual/city_teams.py; the last place named in the ask clause wins, else the last in the
message ("moving from Boston to Denver"). A league or sport word narrows the reply to that league,
and a city without one gets "No, ... doesn't have an NBA team right now" plus its other teams. A
message naming one of the teams ("Are the Red Sox any good?") is about that team, so it is left to
the sports module unless it asks for the other teams. Amateur asks (joining a team, kids' leagues,
team building at work) and game-day asks (tonight, scores, tickets) are other modules'.
"""

import re

from ..core.types import Candidate
from ..understanding.normalize import normalize
from ..usual.city_teams import CITIES

SCORE = 0.86            # a city's teams
SCORE_LEAGUE = 0.88     # a city's team in one named league

_BIG = [("nfl", "football"), ("mlb", "baseball"), ("nba", "basketball"), ("nhl", "hockey")]
_EXTRA = [("mls", "MLS"), ("wnba", "the WNBA"), ("cfl", "the CFL")]
_LEAGUE = {"nfl": "NFL", "mlb": "MLB", "nba": "NBA", "nhl": "NHL", "mls": "MLS", "wnba": "WNBA", "cfl": "CFL"}
# A league's sport played in another league the city does have: no NBA team, but a WNBA one.
_SAME_SPORT = {"nba": "wnba", "nfl": "cfl"}
_SPORT = {"nfl": "football", "mlb": "baseball", "nba": "basketball", "nhl": "hockey", "mls": "soccer",
          "wnba": "WNBA", "cfl": "CFL"}
# The league an ask is about. Earlier rows win, so "women's basketball" is the WNBA, not the NBA.
_LEAGUE_RX = [(k, re.compile(r"(?:^| )(?:" + rx + r")(?= |$|\?)")) for k, rx in [
    ("wnba", r"wnba|women ?s basketball"),
    ("cfl", r"cfl|canadian football"),
    ("nfl", r"nfl|american football|football"),
    ("mlb", r"mlb|baseball"),
    ("nba", r"nba|basketball"),
    ("nhl", r"nhl|hockey"),
    ("mls", r"mls|soccer")]]

_TEAM = r"(?:teams?|franchises?|(?:football|soccer|sports?|rugby|pro) clubs?)"
_ASK = re.compile(
    r"(?:^| )(?:(?:what|which|who|any|how many) (?:\w+ ){0,5}?" + _TEAM + r"(?= |$|\?)"
    r"|" + _TEAM + r" (?:are |is )?(?:there |based |located |that play |play |playing )?(?:in|near|around|from|out of) "
    r"|(?:root|rooting|cheer|cheering) for"
    r"|(?:does|do|is|are|has|have) (?:\w+ ){1,4}(?:have|has|got) (?:a|an|any|its own|their own) (?:\w+ ){0,3}"
    + _TEAM + r"(?= |$|\?)"
    r"|(?:tell me about|list|name|recommend|suggest) (?:\w+ ){0,4}" + _TEAM + r"(?= |$|\?))")
# Amateur, work and game-day asks: "join a team in Boston", "team building in Chicago", "which team won in Miami".
_NOT = re.compile(
    r"(?:^| )(?:team ?building|team bonding|coworkers?|colleagues|employees|join|joining|joined|try ?outs?|tryouts?"
    r"|play on|play for|sign up|signing up|coach|coaching|volunteer\w*|rec|recreational|adult league|amateur|youth"
    r"|little league|high school|college|university|school|travel team|club team|fantasy|esports|trivia|league night"
    r"|won|win|wins|winning|beat|lost|champions?|championships?|super bowl|world series|stanley cup|finals"
    r"|playoffs?|score|scores|tonight|today|tomorrow|this weekend|tickets?|schedule|indy 500|indycar)(?= |$|\?)")
_OWN_TEAM = re.compile(r"(?:^| )(?:our|my|your|his|her|their) (?:\w+ )?team(?= |$|\?)|team (?:at|from) work")
_OTHER = re.compile(r"(?:^| )(?:other|besides|apart from|aside from|except|as well as|beyond)(?= |$|\?)")
_YESNO = re.compile(r"^(?:does|do|is|are|has|have|can)\b")
# Team names that are everyday words stay out of the "names a team" check ("the heat in Miami").
_COMMON = frozenset("heat magic thunder jazz wild fire union crew storm sky dream lightning stars sun kings giants "
                    "jets nets suns twins rays reds royals blues mercury tempo".split())


def _plain(name):
    return normalize(name[4:] if name.startswith("the ") else name)


def _build():
    names, teams = {}, set()
    for row in CITIES:
        for n in row["names"]:
            names.setdefault(normalize(n), row)
        for key in _LEAGUE:
            for t in row.get(key, ()):
                p = _plain(t)
                if p and p not in _COMMON:
                    teams.add(p)
    alt = "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True))
    place = re.compile(r"(?:^| )(" + alt + r")(?=(?: |$|\?|'s))")
    team = re.compile(r"(?:^| )(?:" + "|".join(re.escape(t) for t in sorted(teams, key=len, reverse=True))
                      + r")(?= |$|\?|'s)")
    return names, place, team


_NAMES, _PLACE, _NAMED_TEAM = _build()


def _join(items):
    """"a, b and c", dropping a repeated "the" after the first item: "the Rangers, Islanders and Devils"."""
    items = list(items)
    if items and items[0].startswith("the ") and all(i.startswith("the ") for i in items):
        items = [items[0]] + [i[4:] for i in items[1:]]
    if len(items) <= 1:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def _list(items):
    return ", ".join(items[:-1]) + " and " + items[-1] if len(items) > 1 else "".join(items)


def _all_teams(row, skip=None, extras=("mls", "wnba", "cfl")):
    """"the Patriots (football), ... and the Bruins (hockey), plus the New England Revolution in MLS"."""
    big = ["%s (%s)" % (_join(row[k]), sport) for k, sport in _BIG if row.get(k) and k != skip]
    extra = ["%s in %s" % (_join(row[k]), where) for k, where in _EXTRA if row.get(k) and k != skip and k in extras]
    if big and extra:
        return _list(big) + ", plus " + _list(extra)
    return _list(big + extra)


def _cap(s):
    return s[:1].upper() + s[1:]


def _find_place(focus, text):
    for where in (focus, text):
        found = [m.group(1) for m in _PLACE.finditer(where)]
        if found:
            return _NAMES[found[-1]]
    return None


def reply(focus, text):
    """(row id, reply) for a which-teams ask about a known place, else None."""
    if not _ASK.search(text) or _NOT.search(text) or _OWN_TEAM.search(text):
        return None
    if _NAMED_TEAM.search(text) and not _OTHER.search(text):
        return None
    row = _find_place(focus, text)
    if row is None:
        return None
    if row.get("reply"):
        return row["id"], row["reply"], SCORE
    league = next((k for k, rx in _LEAGUE_RX if rx.search(focus)), None) or \
        next((k for k, rx in _LEAGUE_RX if rx.search(text)), None)
    yes = _YESNO.search(focus) is not None
    area = row["area"]
    if league is None:
        out = ("Yes, " + area if yes else _cap(area)) + " has " + _all_teams(row) + "."
        if row.get("more") and len(out) < 300:
            out += " " + row["more"]
        return row["id"], out, SCORE
    mine = row.get(league)
    if mine:
        noun = "team is" if len(mine) == 1 else "teams are"
        out = "%s%s's %s %s %s." % ("Yes, " if yes else "", area if yes else _cap(area), _SPORT[league], noun, _join(mine))
        rest = _all_teams(row, skip=league, extras=("mls",))
        if rest:
            out += " Its other big-league teams are " + rest + "."
        return row["id"] + "." + league, out, SCORE_LEAGUE
    out = "%s%s doesn't have %s %s team right now" % ("No, " if yes else "", area if yes else _cap(area),
                                                     "a" if league in ("wnba", "cfl") else "an",
                                                     _LEAGUE[league])
    gone = (row.get("gone") or {}).get(league)
    out += (": " + gone + "." if gone else ".")
    same = _SAME_SPORT.get(league)
    if same and row.get(same):
        out += " For %s, %s play in %s." % (_SPORT[league], _join(row[same]), dict(_EXTRA)[same])
    rest = _all_teams(row, skip=same if same and row.get(same) else None)
    if rest:
        out += " Its big-league teams are " + rest + "."
    return row["id"] + ".no_" + league, out, SCORE_LEAGUE


class SportsCityTeams(object):
    name = "sports_city_teams"
    keywords = frozenset("team teams franchise franchises club clubs root rooting cheer cheering".split())
    priority = 3

    def propose(self, turn, ctx):
        found = reply(turn.focus or turn.text, turn.text)
        if found is None:
            return []
        rid, text, score = found
        return [Candidate(text, score, self.name, rid)]


MODULE = SportsCityTeams()
