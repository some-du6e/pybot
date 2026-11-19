"""Quantity follow-ups about a thing or place named earlier (task #952):

    "What's the tallest mountain in the world?" -> "How tall is it?"        Everest's height
    "Where is the Grand Canyon?"                -> "How deep is it?"        its depth
    "What's the capital of Italy?"              -> "How old is the city?"   Rome's age
    "What's the capital of Canada?"             -> "How big is the country?" Canada's area and people
    "Tell me about the Moon."                   -> "How far away is it?"    its distance
    "What's the tallest building?"              -> "How many floors does it have?"

The ask gives a dimension (tall, deep, big, old, far, took, climb, a count...) and a subject: a name
("How tall is Mount Fuji?"), a pronoun or "the tower". A pronoun or bare noun is resolved to the most
recent turn that names a known thing: the thing the user asked about, or, after a "what's the
tallest / capital of" ask, the answer our reply named. Only a thing that has a cell for the asked
dimension is answered, and the module never reaches past that turn, so "How old is it?" after a city
the tables know nothing about gets no answer here rather than one about an older topic.

Rows: pybot/knowledge/figures/ (format in its __init__); country, state and city names and
populations come from pybot/knowledge/geography/. Rivers and populations of places are
geo_followups.py's. First turns are left alone, so single-message replies do not change.
"""

import re

from ..core.types import Candidate
from ..knowledge.figures import built, nature, space
from ..knowledge.figures import places as placedata
from ..knowledge.geography import capitals as capdata
from ..knowledge.geography import populations
from ..understanding.normalize import normalize

# Above quantity_followup (0.86 to 0.91), whose clause of our last reply may be about another thing
# (the longest bridge over water after the longest bridge), below the 0.95 of exact intents.
SCORE = 0.92

_ADJ = {"tall": "tall", "high": "tall", "big": "big", "large": "big", "huge": "big", "long": "long",
        "deep": "deep", "wide": "wide", "broad": "wide", "old": "old", "far": "far", "heavy": "heavy",
        "hot": "hot", "warm": "hot", "cold": "cold", "low": "low", "fast": "fast", "salty": "salty"}
_NOUN_DIM = {"height": "tall", "elevation": "tall", "altitude": "tall", "length": "long", "depth": "deep",
             "size": "big", "area": "big", "width": "wide", "diameter": "big", "age": "old", "weight": "heavy",
             "mass": "heavy", "temperature": "hot", "temp": "hot", "distance": "far", "population": "pop"}
# A dimension a row has no cell for falls back to these, in order ("How big is the Eiffel Tower?" gets
# its height). Length never falls back: "how long" may be a duration the ask did not spell out.
_FALLBACK = {"big": ("tall", "long", "deep", "wide"), "wide": ("big",), "hot": ("cold",), "cold": ("hot",),
             "low": ("deep",), "deep": ("low",)}
# Count nouns -> the n:<key> cells that answer them.
_COUNTS = {
    "step": ("step",), "steps": ("step",), "stair": ("step",), "stairs": ("step",),
    "floor": ("floor",), "floors": ("floor",), "story": ("floor",), "stories": ("floor",),
    "storey": ("floor",), "storeys": ("floor",), "levels": ("floor",),
    "room": ("room",), "rooms": ("room",), "bedrooms": ("room",), "bathrooms": ("room",),
    "island": ("island",), "islands": ("island",), "isles": ("island",),
    "soldier": ("soldier",), "soldiers": ("soldier",), "warriors": ("soldier",), "figures": ("soldier", "statue"),
    "statues": ("statue", "soldier"), "statue": ("statue",), "moai": ("statue",), "heads": ("statue",),
    "blocks": ("block",), "stones": ("block",), "bricks": ("block",), "geysers": ("geyser",),
    "trees": ("tree",), "falls": ("fall",), "waterfalls": ("fall",), "ships": ("ship",), "boats": ("ship",),
    "minarets": ("minaret",), "towers": ("minaret",), "lakes": ("lake",), "works": ("work",),
    "paintings": ("work",), "artworks": ("work",), "pieces": ("work",), "objects": ("work",),
    "inmates": ("inmate",), "prisoners": ("inmate",), "coins": ("coin",), "animals": ("animal",),
    "wildebeest": ("animal",), "stars": ("star",), "climbers": ("climber",),
}

_PRON_ONE = frozenset(("it", "that", "this", "that one", "this one", "the thing", "it all", "the whole thing"))
_PRON_MANY = frozenset(("they", "those", "these", "them"))
_GENERIC = frozenset(("place", "thing", "one", "site", "landmark", "spot", "area", "region"))
_CITY_NOUNS = ("city", "capital", "town", "capital city", "place")
_LEAD = re.compile(
    r"^(?:(?:so|and|ok|okay|oh|ooh|also|then|hmm|hm|wait|cool|great|nice|wow|whoa|interesting|but|well|right|"
    r"alright|really|neat|awesome|amazing|thanks|thank you|i see|got it|by the way|btw|just curious|out of "
    r"curiosity|do you know|any idea|i wonder|i was wondering|wondering|can you tell me|could you tell me|"
    r"tell me|please|quick question|one more thing|and also|okay so|ok so|yeah|yes|sure|huh|lol|haha)"
    r"(?: |$))+")
_ADJS = "|".join(sorted(_ADJ, key=len, reverse=True))
_NOUNS = "|".join(sorted(_NOUN_DIM, key=len, reverse=True))
_TAIL = (r"(?P<tail>(?: (?:exactly|approximately|roughly|actually|really|now|today|anyway|anyways|again|in "
         r"total|in all|altogether|overall|in (?:feet|foot|meters|metres|miles|km|kilometers|kilometres|yards)|"
         r"above sea level|above the ground|from the ground|from (?:the )?(?:bottom|base|ground) to (?:the )?top|"
         r"at (?:its|the|their) (?:deepest|highest|tallest|widest|longest|biggest|lowest)(?: (?:point|part|spot))?|"
         r"across|away|end to end|from end to end|top to bottom|from top to bottom|underground|up|down|there|then|"
         r"by now|these days|nowadays|or so|ish|please|though|tho|in real life|in person|at least|about|"
         r"approx|for real|on average|each year|every year|a year|per year))*)")
_X = r"(?P<x>[a-z0-9][a-z0-9 ]*?)"
_PATTERNS = [(re.compile(p + _TAIL + r"$"), kind) for p, kind in (
    (r"^how (?P<adj>" + _ADJS + r") (?:is|are|was|were) " + _X, "adj"),
    (r"^how (?P<adj>" + _ADJS + r") (?P<x>it|that|this|they|those|these|the [a-z ]+?) (?:is|are|was|were)", "adj"),
    (r"^how (?P<adj>" + _ADJS + r")", "adj"),
    (r"^how (?P<adj>tall|high|big|large|long|deep|far|old|hot|cold|warm|low|fast) (?:does|do|did|can|could|will) " +
     _X + r" (?:get|go|reach|rise|stand|stretch|run|extend|grow|become|go down|go up|sit|lie)", "adj"),
    (r"^(?:what|whats|how) (?:is|was|are|were|s) (?:the |its |their )?(?:exact |approximate |total |average |"
     r"current |actual |overall |rough |full |real )?(?P<noun>" + _NOUNS + r")(?: of " + _X + r")?", "noun"),
    (r"^(?:and |what about |how about )?(?:its|their) (?P<noun>" + _NOUNS + r")", "noun"),
    (r"^how many (?P<unit>feet|foot|meters|metres|miles|kilometers|kilometres|km|stories|storeys|floors|years|"
     r"light years) (?:(?P<adj>tall|high|long|deep|wide|old|across|away|big|high up) )?(?:is|are|was|were) " + _X +
     r"(?: (?P<adj2>tall|high|long|deep|wide|old|across|away))?", "unit"),
    (r"^(?:when|what year|what century|how long ago|how many years ago) (?:was|were|did) " + _X +
     r" (?:first )?(?:built|made|constructed|completed|finished|erected|founded|formed|created|established|"
     r"opened|carved|painted|discovered|dug|raised|put up|designed|started|begun|build|make|construct|open|"
     r"form|finish|start|founded|settled)", "old"),
    (r"^(?:when|what year|what century) did (?:they|people|someone|anyone|the [a-z]+) (?:first )?(?:build|make|"
     r"construct|finish|complete|carve|open|paint|dig|erect|create|design|start building|found|settle) " + _X,
     "old"),
    (r"^how long (?:did|does) (?:it|that) take (?:them |people |workers |him |the builders |to build it |)?to "
     r"(?:build|make|construct|finish|complete|carve|paint|dig|create|put up|erect)(?: " + _X + r")?", "took"),
    (r"^how (?:long|many years|many months|many decades) did (?:it|they|people|workers) (?:take )?(?:to )?"
     r"(?:build|make|construct|finish|complete|carve|paint|dig|create|put up|erect)(?: " + _X + r")?", "took"),
    (r"^how long (?:was|were|is) " + _X + r" (?:being built|under construction|in construction)", "took"),
    (r"^how (?:long|many hours|many days) (?:does|do|would|will|did) (?:it|that) (?:usually |normally |"
     r"typically |generally )?take (?:you |people |someone |one |them |a person |most people )?to (?:climb|hike|"
     r"summit|walk around|walk up|hike up|go up|get to the top of|reach the top of|get up|climb up|hike down|"
     r"trek|hike to the top of|climb to the top of)(?: " + _X + r")?", "climb"),
    (r"^how long (?:is|does|would|will) (?:the |a |that |this )?(?:climb|hike|trek|ascent)(?: (?:take|last))?",
     "climb"),
    (r"^(?:how much|what) (?:does|do|did|would) " + _X + r" weigh", "heavy"),
    (r"^how many (?P<count>[a-z]+) (?:does|do|did) " + _X + r" (?:have|hold|contain|get)", "count"),
    (r"^how many (?P<count>[a-z]+) (?:are there|are|is there|were there) (?:in|on|at|inside) " + _X, "count"),
    (r"^how many (?P<count>[a-z]+)(?: are there)?(?: in total| altogether| in all)?", "count"),
    (r"^how many (?P<count>[a-z]+) (?:are there )?(?:to|up to) the top(?: of " + _X + r")?", "count"),
    (r"^how many (?:people|tourists|visitors)(?: a year| each year| every year| per year)? (?:visit|go to|go see|"
     r"see|come to|tour|travel to)(?: " + _X + r")?", "visitors"),
    (r"^how many (?:people|tourists|visitors) (?:visit|go|come)(?: there| here)?", "visitors"),
    (r"^how many (?:visitors|tourists|people) (?:does|do) " + _X + r" (?:get|attract|receive|draw)", "visitors"),
    (r"^how popular is " + _X, "visitors"),
    (r"^how many people (?:live|are living|reside|actually live|still live) (?:there|on it|in it|on " + _X +
     r"|in " + _X.replace("<x>", "<x2>") + r")", "pop"),
    (r"^how much (?:did|does|would) " + _X + r" cost(?: to (?:build|make|construct|climb))?", "cost"),
    (r"^how much (?:did|does|would) (?:it|that) cost to (?:build|make|construct|climb)(?: " + _X + r")?", "cost"),
    (r"^how far (?:away )?(?:is|are|was) " + _X + r"(?: away)?(?: from (?P<frm>[a-z ]+?))?", "far"),
    (r"^how far (?:away )?(?:from (?P<frm>[a-z ]+?))?", "far"),
    (r"^how many (?:people|climbers) (?:have )?(?:died|been killed|perished) (?:on |climbing |trying to climb )?"
     r"(?:" + _X + r")?", "died"),
    (r"^how many (?:people|climbers) (?:have )?(?:climbed|summited|reached the top of|made it to the top of)"
     r"(?: " + _X + r")?", "n:climber"),
    (r"^who (?:first )?(?:climbed|summited|reached the top of|reached the bottom of|got to the top of|"
     r"conquered) " + _X + r"(?: first)?", "first"),
    (r"^when was " + _X + r" first (?:climbed|summited|reached)", "first"),
    (r"^how many (?:people|spectators|fans) (?:could|can|did|does|would) " + _X + r" (?:hold|seat|fit)", "capacity"),
    (r"^how much water (?:flows|goes|falls|pours|runs|comes) (?:over|through|down|off) " + _X, "flow"),
)]
# Words after a name that make it part of another name: "the Pacific Northwest", "Golden Gate Park".
_BLOCK_NEXT = frozenset("""
    northwest coast coastal rim time standard region states city county province airport airlines airways
    university college school street avenue road hotel resort restaurant bar cafe club team fc station park
    diet food cuisine style recipe recipes cruise cruises game games fans tickets stadium scheme schemes
    triangle shorts grass camera film apple apples salt cat cats dog dogs shepherd sauce
""".split())
_SPACE_CUES = frozenset("""
    star stars planet planets space solar orbit orbits astronomy universe galaxy telescope astronaut
    astronauts nasa sky eclipse crater craters moons sunlight moonlight night
""".split())
# The user's own animals, people and things: a pronoun after these may mean them, not a landmark.
_OWN = re.compile(r"\b(?:my|our|his|her) (?:\w+ )?(?:dog|dogs|cat|cats|puppy|kitten|pet|pets|son|daughter|baby|"
                  r"kid|kids|child|children|boy|girl|husband|wife|partner|mom|mum|dad|brother|sister|friend|"
                  r"grandma|grandpa|house|home|car|phone|laptop|computer|tv|plant|plants|tree|bike|book|garden|"
                  r"yard|room|apartment|flat|fish|bird|horse|hamster|rabbit|tortoise|turtle|snake|lizard)\b")
_RECORD = re.compile(r"\b(?:tallest|highest|largest|biggest|longest|deepest|oldest|smallest|widest|hottest|"
                     r"coldest|heaviest|closest|nearest|farthest|furthest|most|capital|capitol|city|cities)\b")

_INDEX = None   # normalized name -> row
_MAXN = 1
_GEO_POP = frozenset()


def _cap(text):
    return text[:1].upper() + text[1:]


def _clean(s):
    s = s.replace("'s ", " ").replace("'s", "").replace("'", "")
    s = re.sub(r"[?!.,;:()\"]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def _keys(names):
    out = set()
    for n in names:
        k = _clean(normalize(n))
        if k.startswith("the "):
            k = k[4:]
        if k:
            out.add(k)
            out.add("the " + k)
    return out


def _load():
    global _INDEX, _MAXN, _GEO_POP
    if _INDEX is not None:
        return
    index, explicit = {}, {}
    for table in (built.FIGURES, nature.FIGURES, space.FIGURES):
        for row in table:
            row = dict(row, kind="thing")
            explicit[row["name"]] = row
            for k in _keys([row["name"]] + list(row["names"])):
                index.setdefault(k, row)
    for table, noun in ((capdata.COUNTRIES, "country"), (capdata.STATES, "state")):
        for display, aliases, capital, note in table:
            cells = {}
            area = placedata.AREAS.get(display)
            if area:
                pop = populations.PLACES.get(display)
                cells["big"] = "%s covers %s.%s" % (_cap(display), area, " It has %s." % pop if pop else "")
            if display in placedata.OLD:
                cells["old"] = placedata.OLD[display]
            if not cells:
                continue
            row = explicit.get(display)
            if row is not None:
                for k, v in cells.items():
                    row.setdefault(k, v)
                continue
            row = dict(cells, name=display, nouns=[noun, "nation"] if noun == "country" else [noun, "province"],
                       kind="place")
            names = [display] + list(aliases)
            if display == "the United States":
                names += ["us", "usa", "the usa", "america", "united states of america", "u s", "u s a"]
            for k in _keys(names):
                if k not in ("us", "the us"):
                    index.setdefault(k, row)
    for display, aliases, country, figure in populations.CITIES:
        cells = {"big": "%s has %s." % (display, figure)}
        if display in placedata.OLD:
            cells["old"] = placedata.OLD[display]
        row = dict(cells, name=display, nouns=list(_CITY_NOUNS), kind="city")
        for k in _keys([display] + list(aliases)):
            index.setdefault(k, row)
    for k in ("georgia", "the georgia", "victoria", "the victoria", "washington", "the washington"):
        index.pop(k, None)   # a state, a lake or a person as often as the place
    _INDEX = index
    _MAXN = max(len(k.split()) for k in index)
    _GEO_POP = frozenset(populations.PLACES) | frozenset(c[0] for c in populations.CITIES)


def _scan(text):
    """Every row named in normalized `text`, in order, longest names first."""
    words, out, i = _clean(text).split(), [], 0
    while i < len(words):
        for n in range(min(_MAXN, len(words) - i), 0, -1):
            row = _INDEX.get(" ".join(words[i:i + n]))
            if row is not None and (i + n >= len(words) or words[i + n] not in _BLOCK_NEXT):
                if row not in out:
                    out.append(row)
                i += n
                break
        else:
            i += 1
    return out


def _ask(text):
    """(dimension, subject or None, match) of the last sentence of normalized `text` that is a quantity
    ask, else None."""
    parts = [p.strip() for p in re.split(r"[?!.;]", text) if p.strip()]
    for part in reversed(parts[-2:]):
        s = _LEAD.sub("", _clean(part)).strip()
        if not s or " and how " in s or " or how " in s:
            continue
        for rx, kind in _PATTERNS:
            m = rx.match(s)
            if m is None:
                continue
            got = _dim(kind, m)
            if got:
                g = m.groupdict()
                x = g.get("x") or g.get("x2")
                return got, (x.strip() if x else None), m
        return None
    return None


def _dim(kind, m):
    g = m.groupdict()
    if kind == "adj":
        return _ADJ.get(g["adj"])
    if kind == "noun":
        return _NOUN_DIM.get(g["noun"])
    if kind == "unit":
        adj = g.get("adj") or g.get("adj2") or ""
        if adj in ("across",):
            return "wide"
        if adj == "away":
            return "far"
        if adj:
            return _ADJ.get(adj.split()[0])
        unit = g["unit"]
        if unit in ("stories", "storeys", "floors"):
            return "n:floor"
        if unit == "years":
            return "old"
        if unit == "light years":
            return "far"
        return "size"   # "how many feet is it?": height, length or depth, whichever the row has
    if kind == "count":
        keys = _COUNTS.get(g["count"])
        return ("count", keys) if keys else None
    return kind


def _cell(row, dim):
    """The reply cell of `row` for `dim`, with the fallbacks, or ""."""
    if isinstance(dim, tuple):
        for key in dim[1]:
            if row.get("n:" + key):
                return row["n:" + key]
        return ""
    if dim == "size":
        for d in ("tall", "long", "deep"):
            if row.get(d):
                return row[d]
        return ""
    if dim == "pop" and row["name"] in _GEO_POP:
        return ""   # geo_followups answers populations of places it knows
    if row.get(dim):
        return row[dim]
    for d in _FALLBACK.get(dim, ()):
        if row.get(d):
            return row[d]
    return ""


def _fits_noun(row, noun):
    if noun in _GENERIC:
        return True
    one = noun[:-1] if noun.endswith("s") and not noun.endswith("ss") else noun
    nouns = set(row.get("nouns", ()))
    return noun in nouns or one in nouns or (one + "s") in nouns


def _weak_ok(row, user, dim):
    """A name that is also a common word ("sun", "moon") counts only in a chat about space or a message
    about the body itself ("Tell me about the Moon", "Why is the sun yellow?"); for how hot or cold, only
    in a chat about space, since "the sun is out" is weather."""
    if not row.get("weak"):
        return True
    text = _clean(user)
    if set(text.split()) & _SPACE_CUES:
        return True
    if dim in ("hot", "cold"):
        return False
    return any(re.search(r"(?:^|\b(?:about|is|does|are|was|of|planet)) (?:the )?" + re.escape(k) + r"\b", text)
               or text.startswith(k + " ") for k in _keys(row["names"]) if not k.startswith("the "))


def _from_history(ctx, dim, noun, plural):
    """The row a pronoun or bare noun points to: the latest turn that names any known thing decides."""
    for user, reply in list(reversed(ctx.history or []))[:2]:
        u, r = normalize(user or ""), normalize(reply or "")
        mine, theirs = _scan(u), _scan(r)
        if not mine and not theirs:
            continue
        if noun is None and _OWN.search(u):
            # "My dog loves the beach at Big Sur. How old is it?": "it" may be the user's own dog.
            return None
        order = [row for row in mine if row["kind"] == "thing"]
        if _RECORD.search(u):
            # "What's the tallest mountain in Japan?", "What's the capital of Canada?": the answer is the
            # thing our reply named, ahead of the place the user named.
            order += [row for row in theirs if row["kind"] in ("thing", "city")]
        order += [row for row in mine if row["kind"] == "city"]
        order += [row for row in mine if row["kind"] == "place"]
        order += theirs
        seen = []
        for row in order:
            if row in seen:
                continue
            seen.append(row)
            if noun and not _fits_noun(row, noun):
                continue
            if plural and not row.get("plural"):
                continue
            if not _weak_ok(row, u, dim):
                continue
            if _cell(row, dim):
                return row
        return None
    return None


def _subject(x):
    """("name", row) | ("pronoun", plural) | ("noun", noun, plural) | None for an ask's subject phrase."""
    if x is None:
        return ("pronoun", False)
    x = x.strip()
    if x in _PRON_ONE or x == "there":
        return ("pronoun", False)
    if x in _PRON_MANY:
        return ("pronoun", True)
    words = x.split()
    if words and words[-1] in ("there", "itself", "themselves", "now", "today"):
        return _subject(" ".join(words[:-1]) or None)
    row = _INDEX.get(x) or _INDEX.get("the " + x)
    if row is not None:
        return ("name", row)
    m = re.match(r"^(?:the|that|this|those|these) (?P<n>[a-z]+(?: [a-z]+)?)$", x)
    if m:
        n = m.group("n")
        return ("noun", n, n.endswith("s") and not n.endswith("ss") and x.split()[0] in ("the", "those", "these"))
    return None


class ThingFigures(object):
    name = "thing_figures"
    keywords = ("how", "what", "whats", "when", "who", "its", "their")
    priority = 0

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        if not ctx.history:
            return []
        _load()
        got = _ask(turn.text)
        if got is None:
            return []
        dim, x, m = got
        subj = _subject(x)
        if subj is None:
            return []
        if subj[0] == "name":
            row = subj[1]
        else:
            noun = subj[1] if subj[0] == "noun" else None
            plural = subj[-1] if subj[0] == "noun" else subj[1]
            row = _from_history(ctx, dim, noun, plural)
        if row is None:
            return []
        text = _cell(row, dim)
        if not text:
            return []
        frm = m.groupdict().get("frm")
        if frm and dim == "far":
            want = set(_clean(frm).split()) - {"the", "a", "here", "us", "our", "my", "planet", "home", "where", "i", "live"}
            if want and not want & set(_clean(normalize(text)).split()):
                return []
        return [Candidate(text, SCORE, self.name, "figures:" + _clean(normalize(row["name"])).replace(" ", "_"))]


MODULE = ThingFigures()
