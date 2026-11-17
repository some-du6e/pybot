"""Records: superlative asks about the world, answered from the tables in pybot/knowledge/records/.

"What's the tallest mountain in the world?", "Which ocean is the deepest?", "What is Africa's
longest river?", "I'm learning about rivers. What's the longest one?", "Which animal lives the
longest?", "Which planet has the most moons?", "Is Everest the highest mountain?".

An ask is answered only when all of it is understood: a rank ("tallest", "most populated"), a
noun a table knows ("mountain", "land animal"), and nothing after the noun but place and filler
words ("in the world", "ever", "in the human body", "in Africa"). "The biggest dog for a small
flat", "the second largest ocean" and "the tallest mountain in Colorado" are left to other
modules: a record about the wrong thing loses to an honest reply. Table format: the docstring
of pybot/knowledge/records/__init__.py; notes in docs/school.md.
"""

import re

from ..core import registry
from ..core.types import Candidate
from ..understanding.normalize import normalize

# Rank phrases -> the dimension rows are filed under. Longer phrases are tried first.
_RANKS = {
    "biggest": "big", "largest": "big", "hugest": "big",
    "smallest": "small", "tiniest": "small", "littlest": "small", "teeniest": "small",
    "tallest": "tall", "highest": "high", "longest": "long", "shortest": "short",
    "fastest": "fast", "quickest": "fast", "speediest": "fast", "swiftest": "fast",
    "slowest": "slow", "deepest": "deep", "oldest": "old", "earliest": "old", "most ancient": "old",
    "youngest": "young", "newest": "young", "weakest": "weak",
    "hottest": "hot", "warmest": "hot", "coldest": "cold", "chilliest": "cold",
    "heaviest": "heavy", "most massive": "heavy", "lightest": "light",
    "strongest": "strong", "most powerful": "strong", "loudest": "loud", "noisiest": "loud",
    "brightest": "bright", "closest": "close", "nearest": "close",
    "farthest": "far", "furthest": "far", "most distant": "far",
    "hardest": "hard", "easiest": "easy", "densest": "dense", "lowest": "low", "widest": "wide",
    "driest": "dry", "wettest": "wet", "rainiest": "wet",
    "deadliest": "deadly", "most dangerous": "deadly", "most deadly": "deadly", "most lethal": "deadly",
    "most venomous": "venomous", "most poisonous": "poisonous", "most toxic": "poisonous",
    "smartest": "smart", "most intelligent": "smart", "cleverest": "smart", "brainiest": "smart",
    "most populated": "populous", "most populous": "populous",
    "most spoken": "spoken", "most widely spoken": "spoken", "most used": "spoken",
    "most widely used": "spoken", "most commonly spoken": "spoken", "most commonly used": "common",
    "most popular": "popular", "most famous": "famous", "most common": "common",
    "most abundant": "common", "most plentiful": "common", "most widespread": "common",
    "most visited": "visited", "rarest": "rare", "most endangered": "rare",
    "most expensive": "expensive", "most valuable": "expensive",
    "most active": "active", "busiest": "busy", "most watched": "watched", "most viewed": "watched",
    "most followed": "followed", "most subscribed": "followed", "most streamed": "streamed",
    "best selling": "bestselling", "top selling": "bestselling", "biggest selling": "bestselling",
    "most sold": "bestselling",
    "longest living": "longlived", "longest lived": "longlived", "first": "first",
}
_RANK_RX = "|".join(re.escape(r) for r in sorted(_RANKS, key=len, reverse=True))

# Words after the noun. Each maps to a qualifier: "" (anywhere, ever), "now" (still alive),
# a part of nature ("space", "body", "sea", "land", "air", "crust", "earth", "sun") or a region.
_REGIONS = {
    "africa": ("africa", "the african continent"),
    "europe": ("europe", "the european continent", "the eu", "the european union"),
    "asia": ("asia", "the asian continent"),
    "north america": ("north america",),
    "south america": ("south america", "latin america"),
    "oceania": ("australia", "oceania", "australasia"),
    "antarctica": ("antarctica",),
    "us": ("the us", "the usa", "the you s", "the you s a", "us", "usa", "america", "the united states",
           "the united states of america", "the states", "united states"),
    "uk": ("the uk", "uk", "britain", "great britain", "the united kingdom", "united kingdom"),
    "england": ("england",),
    "scotland": ("scotland",),
    "canada": ("canada",),
    "japan": ("japan",),
    "china": ("china",),
    "india": ("india",),
}
_PLACES = {
    "": ("the world", "the whole world", "the entire world", "all the world", "our world",
         "the planet", "our planet", "existence", "history", "all of history", "recorded history",
         "human history", "nature", "the wild", "the animal kingdom", "the plant kingdom"),
    "earth": ("earth", "the earth", "planet earth", "our earth"),
    "space": ("the solar system", "our solar system", "the universe", "our universe", "space",
              "outer space", "the galaxy", "our galaxy", "the milky way", "the sky", "the night sky",
              "our sky", "our night sky", "the sky at night"),
    "body": ("the human body", "the body", "your body", "our body", "our bodies", "my body",
             "a human body", "humans", "a human", "the human", "people", "a person", "us humans"),
    "sea": ("the ocean", "the oceans", "the sea", "the seas", "the water", "the world's oceans",
            "the deep sea", "the ocean floor"),
    "land": ("land", "the land", "dry land"),
    "air": ("the air", "the atmosphere", "earth's atmosphere", "the earth's atmosphere",
            "our atmosphere", "air", "the sky above us"),
    "crust": ("the earth's crust", "earth's crust", "the crust", "the ground"),
}
_FILLER_TAILS = (
    "anywhere", "worldwide", "globally", "on the globe", "in the world ever", "ever", "ever recorded", "ever measured", "ever found", "ever discovered", "ever built",
    "ever made", "ever seen", "ever known", "ever invented", "of all time", "known", "known to man",
    "known to science", "known to humans", "recorded", "on record", "that we know of", "we know of",
    "you know", "you know of", "that you know of", "that exists", "that has ever existed",
    "that ever existed", "that ever lived", "that has ever lived", "that ever was", "who ever lived",
    "who has ever lived", "to have ever lived", "to ever live", "ever to live", "to ever exist",
    "there is", "there are", "there has ever been", "please", "exactly", "by area", "by size",
    "by land area", "by volume", "by length", "by height", "by weight", "in size", "in area",
    "in length", "in height", "in terms of size", "in terms of area", "in terms of length",
    "to learn", "to play", "to learn to play", "to visit", "to travel to", "to go to", "for tourists",
    "among tourists", "with tourists", "for travelers", "for travellers",
    "to master", "for english speakers", "for an english speaker", "on the periodic table",
    "in the periodic table", "and how big is it", "and how tall is it", "and how long is it",
    "and how deep is it", "and how old is it", "and how fast is it", "and how high is it",
    "and how heavy is it", "and how far is it", "and where is it", "and where is it located",
    "and what is it called", "called", "named", "to earth", "to the earth", "to us", "from earth",
    "from the earth", "to our planet", "is", "are", "was", "were", "in school", "at school",
    "for school", "for class", "for my class", "for a project", "for my project", "for my homework",
    "for homework", "for a quiz", "for my quiz", "for a test", "in science class", "in geography",
    "taken", "made", "built", "printed", "written", "painted", "launched", "invented", "discovered",
    "created", "sent", "published", "founded", "opened", "ever taken", "ever printed", "ever written",
    "ever painted", "ever launched", "ever sent", "ever published", "in history", "in the world's history",
    "on youtube", "on spotify",
)
# "the biggest country by population" asks for the most populous one.
_POP_TAILS = ("by population", "in population", "in terms of population", "population wise",
              "by number of people", "by people")
_NOW_TAILS = ("alive", "alive today", "still alive", "living today", "today", "now", "right now",
              "currently", "at the moment", "these days", "in the world today", "in the world right now")


def _tails():
    out = {}
    for t in _FILLER_TAILS:
        out[t] = ""
    for t in _NOW_TAILS:
        out[t] = "now"
    for t in _POP_TAILS:
        out[t] = "pop"
    out["to the sun"] = out["to our sun"] = out["from the sun"] = "sun"
    for qual, names in list(_PLACES.items()) + list(_REGIONS.items()):
        for n in names:
            for prep in ("in", "on", "of", "around", "across", "inside", "within"):
                out.setdefault(prep + " " + n, qual)
    out["underwater"] = out["under the sea"] = out["under water"] = "sea"
    for t in ("to go to space", "to go into space", "to travel to space", "to travel into space", "to fly to space",
              "to fly into space", "to orbit the earth", "to orbit earth", "to reach space", "in orbit",
              "go to space", "go into space", "fly into space", "to be sent to space", "to be sent into space",
              "sent to space", "sent into space", "launched into space"):
        out[t] = "space"
    out["in the world's oceans"] = "sea"
    return out


_TAIL = _tails()
_TAIL_FIRST = sorted(_TAIL, key=lambda t: -len(t))
# Possessive places before the rank: "the world's tallest", "Africa's longest", "Earth's biggest".
_POSS = {"world": "", "planet": "", "earth": "earth", "the earth": "earth",
         "solar system": "space", "the solar system": "space", "our solar system": "space",
         "universe": "space", "the universe": "space", "galaxy": "space", "the body": "body",
         "human body": "body", "the human body": "body", "body": "body", "ocean": "sea"}
for _q, _names in _REGIONS.items():
    for _n in _names:
        _POSS.setdefault(_n, _q)
_POSS_RX = "|".join(re.escape(p) for p in sorted(_POSS, key=len, reverse=True))

# Words a noun phrase may start with that change nothing: "the oldest known artifact", "the
# biggest living animal", "the largest type of whale", "the largest of the oceans".
_NP_FILLER = ("known", "living", "wild", "natural", "naturally occurring", "single", "recorded",
              "real", "actual", "true", "kind of", "kinds of", "type of", "types of", "species of",
              "sort of", "variety of", "breed of", "of the", "of all the", "of all", "one of the",
              "the", "a", "an", "existing", "modern", "individual", "ever")
_NP_FILLER_FIRST = sorted(_NP_FILLER, key=lambda t: -len(t))
_ONE = frozenset(("", "one", "ones"))

# A head that asks for the record: what comes before "the <rank>". Anything else ("what should I
# pack to climb the tallest mountain") is not a record ask.
_HEAD = re.compile(
    r"(?:^|.* )(?:"
    r"(?:what|which|who|where|when) (?:is|are|was|were)(?: actually| really| currently| officially)?"
    r"(?: the names? of| one of| some of| among| known as)?"
    r"|where (?:can|could|do|would) (?:i|we|you|one) (?:find|see)"
    r"|(?:in )?(?:what|which) year (?:is|was|were|did)|when did|how long ago (?:was|were|did)"
    r"|how (?:tall|big|long|deep|old|fast|high|heavy|large|far|hot|cold|wide|loud|bright|strong"
    r"|small|many people live in) (?:is|are|was|were)"
    r"|(?:tell me|tell us|name|know|wondering|wonder|curious|learn|learning|facts|fact|guess"
    r"|remind me|find out|any idea|no idea|explain|share)(?: about| what| which| who| where)?"
    r"(?: is| are| was| were)?(?: the names? of| one of| some of)?"
    r")$")
# "Is Everest the highest mountain?", "Is it true that the blue whale is the biggest animal?"
_YESNO = re.compile(r"^(?:is|was|are|were)(?: not)?(?: it true that| it right that)?"
                    r"(?P<subj>(?: [a-z0-9']+){1,4}?)(?: (?:is|was|are|were))?"
                    r"(?: (?:really|actually|still|truly|officially|definitely))?$")
_YESNO_BAD = frozenset(("it", "i", "you", "we", "they", "to", "there", "this", "that", "my", "your"))

_STD = re.compile(r"(?:^| )(?:the (?:very )?|(?:the )?(?P<poss>" + _POSS_RX + r")'s? (?:very )?)"
                  r"(?P<rank>" + _RANK_RX + r")(?P<rest>(?: [a-z0-9' ]+)?)$")
# "Which ocean is the deepest?", "What animal is the fastest on land?"
_REV = re.compile(r"(?:^| )(?:what|which) (?P<np>[a-z0-9' ]+?) (?:is|are|was|were) (?:the )?(?:very )?"
                  r"(?P<rank>" + _RANK_RX + r")(?P<rest>(?: [a-z0-9' ]+)?)$")
# "Which animal lives the longest?", "What bird flies the highest?"
_VERB = re.compile(r"(?:^| )(?:what|which) (?P<np>[a-z0-9' ]+?) (?P<verb>lives|live|runs|run|swims|swim|"
                   r"flies|fly|grows|grow|can run|can swim|can fly) (?:the )?(?P<rank>longest|fastest|"
                   r"highest|tallest|biggest|largest|oldest|farthest|furthest)(?P<rest>(?: [a-z0-9' ]+)?)$")
_VERBS = {"lives": "live", "runs": "run", "swims": "swim", "flies": "fly", "grows": "grow"}
_VERB_PLACE = {"run": "land", "swim": "sea", "fly": "air"}
# "Which planet has the most moons?", "What country has the largest population?"
_MOST_RX = (r"(?:has|have|had|holds|won|got|earned)(?: won| got| earned| received)? the (?:most|greatest number of|"
            r"largest number of|highest number of|biggest number of|most number of|record for the most|"
            r"record for most) (?P<obj>[a-z0-9' ]+)$")
_MOST = re.compile(r"(?:^| )(?:what|which) (?P<np>[a-z0-9' ]+?) " + _MOST_RX)
# "Who has won the most Olympic medals?": the noun is a person.
_WHO_MOST = re.compile(r"(?:^| )who " + _MOST_RX)
# "Which language is spoken by the most people?"
_SPOKEN = re.compile(r"(?:^| )(?:what|which) (?P<np>[a-z0-9' ]+?) (?:is|are) (?:spoken|used|understood) by the "
                     r"(?:most|largest number of|greatest number of|highest number of) (?:people|speakers|humans)"
                     r"(?P<rest>(?: [a-z0-9' ]+)?)$")
# "When did humans first go to space?", "When did people first climb Everest?"
_FIRST_ADV = re.compile(r"(?:^| )(?:when|what year|in what year|who|what|which) (?:did|was|were) (?:the )?"
                        r"(?P<np>[a-z0-9' ]+?) first (?P<rest>[a-z0-9' ]+)$")
# "Who first climbed Mount Everest?": the verb in the past, turned into "to climb mount everest".
_WHO_FIRST = re.compile(r"(?:^| )who first (?P<verb>[a-z]+) (?P<rest>[a-z0-9' ]+)$")
_PAST = {"climbed": "climb", "reached": "reach", "sailed": "sail", "swam": "swim", "ran": "run", "walked": "walk",
         "flew": "fly", "went": "go", "circumnavigated": "circumnavigate", "conquered": "conquer",
         "summited": "summit", "scaled": "scale", "broke": "break", "traveled": "travel", "travelled": "travel",
         "piloted": "pilot", "orbited": "orbit"}
_MOST_POP = re.compile(r"(?:^| )(?:what|which) (?P<np>[a-z0-9' ]+?) (?:has|have|had) the "
                       r"(?:largest|biggest|highest|greatest) population(?P<rest>(?: [a-z0-9' ]+)?)$")

_INDEX = None      # (dim, noun key) -> [row, ...]
_NOUNS = None      # noun phrase -> noun key
_OBJECTS = None    # counted-thing phrase -> key, for "has the most <thing>"
_NOUN_MAXN = 1


def _load():
    global _INDEX, _NOUNS, _OBJECTS, _NOUN_MAXN
    if _INDEX is not None:
        return
    index, nouns, objects = {}, {}, {}
    for mod in registry.data_modules("pybot.knowledge.records"):
        for key, phrases in getattr(mod, "NOUNS", {}).items():
            for p in (key,) + tuple(phrases):
                nouns[normalize(p)] = key
        for key, phrases in getattr(mod, "COUNTED", {}).items():
            for p in (key,) + tuple(phrases):
                objects[normalize(p)] = key
        for row in getattr(mod, "RECORDS", ()):
            row = dict(row)
            row["where"] = tuple(row.get("where", ("", "earth")))
            row["holder"] = tuple(normalize(h) for h in row.get("holder", ()))
            keys = row["noun"] if isinstance(row["noun"], tuple) else (row["noun"],)
            for dim in row["dims"]:
                for k in keys:
                    index.setdefault((dim, k), []).append(row)
    _INDEX, _NOUNS, _OBJECTS = index, nouns, objects
    _NOUN_MAXN = max(len(p.split()) for p in nouns) if nouns else 1


def _strip_filler(words):
    text = " ".join(words)
    changed = True
    while changed and text:
        changed = False
        for f in _NP_FILLER_FIRST:
            if text == f:
                return ""
            if text.startswith(f + " "):
                text = text[len(f) + 1:]
                changed = True
                break
    return text


def _tail_quals(text):
    """The qualifiers in a tail made only of known tail phrases, else None."""
    quals = []
    text = text.strip()
    while text:
        for t in _TAIL_FIRST:
            if text == t or text.startswith(t + " "):
                quals.append(_TAIL[t])
                text = text[len(t):].strip()
                break
        else:
            return None
    return quals


def _np_and_tail(rest):
    """(noun key or "" for 'one', [qualifiers]) for the words after a rank, else None. The longest
    noun phrase that leaves a clean tail wins: "point in the ocean" before "point"."""
    words = rest.split()
    for i in range(len(words), -1, -1):
        np = " ".join(words[:i])
        if np not in _NOUNS:
            np = _strip_filler(words[:i])
            if np not in _ONE and np not in _NOUNS:
                continue
        quals = _tail_quals(" ".join(words[i:]))
        if quals is not None:
            return (_NOUNS.get(np, ""), quals)
    return None


def _context_noun(turn, sentence):
    """A noun a table knows, from the other sentences: "I'm learning about rivers. What's the
    longest one?" """
    best = ""
    for s in turn.sentences:
        if s == sentence:
            continue
        words = s.replace("?", " ").split()
        for i in range(len(words)):
            for n in range(min(_NOUN_MAXN, len(words) - i), 0, -1):
                key = _NOUNS.get(" ".join(words[i:i + n]))
                if key:
                    return key
    return best


def _qual(quals, extra=None):
    """One qualifier from a list (None when two places clash), and whether 'now' was asked."""
    now = "now" in quals
    places = set(q for q in quals if q not in ("", "now", "pop"))
    if extra:
        places.add(extra)
    if len(places) > 1:
        return None, now
    return (places.pop() if places else ""), now


def _dim(rank, quals):
    """The dimension asked: "the biggest country by population" is the most populous one."""
    return "populous" if "pop" in quals else _RANKS[rank]


def _find(dim, key, qual, now):
    if not dim or not key or qual is None:
        return None
    for k, q in ((key, qual), ((qual + " " + key) if qual else None, "")):
        if not k:
            continue
        for row in _INDEX.get((dim, k), ()):
            if q in row["where"] and not (now and row.get("past")):
                return row
    return None


class Records(object):
    name = "records"
    keywords = frozenset(r.split()[0] for r in _RANKS)
    priority = 3

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        _load()
        for s in reversed(turn.sentences or (turn.text,)):
            clean = " ".join(s.replace("?", " ").split())
            row, yesno = self._match(turn, s, clean)
            if row:
                text = row["text"]
                if yesno and " or " not in clean and any((" " + h + " ") in (" " + clean + " ")
                                                         for h in row["holder"]):
                    text = "Yes. " + text
                return [Candidate(text, 0.8, self.name, "records." + row["id"])]
        return []

    def _match(self, turn, sentence, s):
        m = _WHO_FIRST.search(s)
        if m and m.group("verb") in _PAST:
            got = _np_and_tail("to " + _PAST[m.group("verb")] + " " + m.group("rest"))
            if got:
                qual, now = _qual(got[1])
                return _find("first", got[0] or "person", qual, now), False
        m = _FIRST_ADV.search(s)
        if m:
            np, rest = m.group("np"), m.group("rest")
            for phrase in (np + " " + rest, np + " to " + rest):
                got = _np_and_tail(phrase)
                if got and got[0]:
                    qual, now = _qual(got[1])
                    return _find("first", got[0], qual, now), False
            got, quals = _np_and_tail(np), _tail_quals(rest)
            if got and got[0] and quals is not None:
                qual, now = _qual(got[1] + quals)
                return _find("first", got[0], qual, now), False
        m = _SPOKEN.search(s)
        if m:
            got = _np_and_tail(m.group("np"))
            quals = _tail_quals(m.group("rest") or "")
            if got and got[0] and quals is not None:
                qual, now = _qual(got[1] + quals)
                return _find("spoken", got[0], qual, now), False
        m = _MOST_POP.search(s)
        if m:
            got = _np_and_tail(m.group("np"))
            quals = _tail_quals(m.group("rest") or "")
            if got and got[0] and quals is not None:
                qual, now = _qual(got[1] + quals)
                return _find("populous", got[0], qual, now), False
        m = _WHO_MOST.search(s)
        if m:
            obj = self._counted(m.group("obj"))
            if obj:
                qual, now = _qual(obj[1])
                return _find("most " + obj[0], "person", qual, now), False
            return None, False
        m = _MOST.search(s)
        if m:
            got = _np_and_tail(m.group("np"))
            obj = self._counted(m.group("obj"))
            if got and got[0] and obj:
                qual, now = _qual(got[1] + obj[1])
                return _find("most " + obj[0], got[0], qual, now), False
            return None, False
        m = _VERB.search(s)
        if m:
            got = _np_and_tail(m.group("np"))
            verb = m.group("verb").split()[-1]
            verb = _VERBS.get(verb, verb)
            quals = _tail_quals(m.group("rest") or "")
            if got and got[0] and quals is not None:
                dim = "longlived" if (verb == "live" and m.group("rank") == "longest") else _dim(m.group("rank"), quals)
                qual, now = _qual(got[1] + quals, _VERB_PLACE.get(verb))
                return _find(dim, got[0], qual, now), False
            return None, False
        m = _REV.search(s)
        if m:
            got = _np_and_tail(m.group("np"))
            rest = (m.group("rest") or "").strip()
            quals = _tail_quals(rest[4:] if rest == "one" or rest.startswith("one ") else rest)
            if quals is None:
                # "Which country was the first to give women the vote?": the noun runs on after the rank.
                got = _np_and_tail(m.group("np") + " " + rest)
                quals = [] if got else None
            if got and quals is not None:
                key = got[0] or _context_noun(turn, sentence)
                qual, now = _qual(got[1] + quals)
                return _find(_dim(m.group("rank"), got[1] + quals), key, qual, now), False
        m = _STD.search(s)
        if not m:
            return None, False
        head = s[:m.start()].strip()
        ym = _YESNO.match(head)
        yesno = bool(ym) and ym.group("subj").split()[0] not in _YESNO_BAD
        if not (yesno or _HEAD.match(head) or (not head and "?" in sentence)):
            return None, False
        got = _np_and_tail(m.group("rest") or "")
        if not got:
            return None, False
        key, quals = got
        if not key:
            key = _context_noun(turn, sentence)
        poss = m.group("poss")
        qual, now = _qual(quals, _POSS.get(poss) or None if poss else None)
        return _find(_dim(m.group("rank"), quals), key, qual, now), yesno

    @staticmethod
    def _counted(text):
        words = text.split()
        for i in range(len(words), 0, -1):
            key = _OBJECTS.get(" ".join(words[:i]))
            if key:
                quals = _tail_quals(" ".join(words[i:]))
                if quals is not None:
                    return key, quals
        return None


MODULE = Records()
