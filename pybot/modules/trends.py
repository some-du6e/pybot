"""Trend asks: what is popular, in style or trending lately in one area. "Which sneakers are in
right now?", "What colors are big this spring?", "What are people watching these days?", "Are
skinny jeans still in?", "How do I keep up with fashion trends?".

These are not live data: the answers name a few picks that have stayed big for the last few
years, worded as "lately" with no year and no chart claims, plus one line on how to use the
trend. Live or local asks (weather, traffic, showtimes, near me, this weekend, sales, prices,
news, charts) get nothing from this module.

Rows live in pybot/trends/ (any .py file, subfolders too) as TRENDS = [...]:

    {"id": "fashion.jeans",
     "any": ["jean", "jeans", "denim"],         # names of the area; one must be in the message
     "also": [["men", "mens"]],                 # optional; each group must match the message
     "not": ["jean jacket"],                    # optional; none may match the message
     "rank": 2,                                 # 2 an item (jeans, nails, kitchens), 1 a palette
                                                # or a broad area (music, food), 0 fashion overall
     "answer": "Lately straight-leg ... (what is in, then how to wear it)",
     "howto": "...",                            # optional: "how do I keep up with X trends?"
     "colors": "Lately the big denim washes ...",  # optional: "what colors are popular?" about the
                                                # item, even when only the context names it ("I'm
                                                # looking for a new hat. What colors are in?")
     "timely": True,                            # optional: a time cue alone is enough ("any music
                                                # festivals this summer?", "anything good on TV lately?")
     "still": [{"any": ["skinny jeans", "skinny"],   # optional: "are skinny jeans still in?"
                "answer": "Skinny jeans aren't the go-to anymore ..."}]}

Phrases are whole words on the normalized message; a trailing * matches any ending. The
area is looked for in the ask clause first, then in the rest of the message when the ask is
bare ("My old boots finally wore out. Which ones are in style lately?"). The highest rank wins, then a
match in the ask clause, then more `also` groups, then the longer phrase. See docs/trends.md.
"""

import re

from ..core import registry
from ..core.types import Candidate
from ..understanding import wordmatch
from ..understanding.normalize import normalize

SCORE_FOCUS = 0.76      # a trend ask that names its area
SCORE_CONTEXT = 0.72    # a bare trend ask; the area comes from the rest of the message
SCORE_STILL = 0.80      # "are skinny jeans still in?" with a verdict for that item
SCORE_STILL_ROW = 0.45  # a still-in ask about an item with no verdict: what is in instead
SCORE_HOWTO = 0.72      # "how do I keep up with fashion trends?"

_TIME = (r"(?:right now|now|currently|current|these days|nowadays|at the moment|at present|lately"
         r"|recently|this (?:season|year|spring|summer|fall|autumn|winter|month)|this season's"
         r"|this year's|today|today's|latest|newest|still|anymore|any more"
         r"|for (?:this |the )?(?:spring|summer|fall|autumn|winter|season)|of the (?:moment|season))")
# Words that are about trends on their own.
_STRONG = re.compile(r"\b(?:trend|trends|trending|trendy|trendier|trendiest|on trend|in style|in fashion"
                     r"|in vogue|out of style|out of fashion|go(?:es|ing)? out of style|fads?|craze|crazes"
                     r"|all the rage|making a comeback|comeback|must have|must haves"
                     r"|the it (?:bag|shoe|shoes|color|colour|item|piece|accessory|sneaker|boot))\b")
# Popularity words that need a time cue in the same clause: "anything popular with teens lately?"
_POP = re.compile(r"\b(?:popular|popularity|hottest|biggest|coolest|stylish|fashionable"
                  r"|a thing|the thing|in demand|viral|buzzy|best selling|bestselling|best sellers?"
                  r"|catching on|taking off|blowing up|taking over|talked about)\b"
                  # "hot", "cool" and "big" only as "what's hot", "colors are big", not "it's so hot"
                  r"|(?<!\bit )\b(?:is|are) (?!(?:so|too|very|really|super|way|kind of|pretty|getting) )"
                  r"(?:[a-z']+ ){0,3}?(?:hot|cool|big)\b|\b(?:hot|cool|big) new\b")
_TIME_RX = re.compile(r"\b" + _TIME + r"\b")
# "Which sneakers are in right now?", "Are crop tops in or out?", "What's in for fall?"
_IN = re.compile(r"\b(?:is|are)\b(?: [a-z']+){0,5}? (?:still |really |actually )?in(?= (?:" + _TIME[3:-1]
                 + r"|or out|for (?:men|women|guys|girls|kids|teens)|\?)|$)")
# "What are people wearing these days?", "What is everyone watching?"
_DOING = re.compile(r"\b(?:people|kids|teens|teenagers|young people|gen z|millennials|guys|girls|men|women"
                    r"|celebrities|influencers|folks|(?P<e>everyone|everybody))(?: are| is)? (?:all )?"
                    # "What do teens like to wear these days?"
                    r"(?:(?:like|love) to (?:wear|watch|listen to|play|read|eat|drink|buy|use|cook|bake|stream|do)\b|"
                    r"wearing|watching|listening to|playing|reading|eating|drinking|buying"
                    r"|using|into|doing|ordering|cooking|baking|streaming|binging|bingeing|obsessed with"
                    r"|talking about|rocking)\b")
# "How are the kids doing at school these days?" asks after them, not what kids are doing lately.
_HOW_DOING = re.compile(r"\bhow(?: are| is| were|'re) (?:the |my |your |our |his |her |their )?(?:[a-z']+ ){0,2}doing\b")
# "What is everyone wearing to the wedding?" asks what to wear, not what is popular.
_OCCASION = re.compile(r" (?:to|for|at) (?:a|an|the|my|this|our|your|her|his|their)\b")
# "Any popular songs right now?", "Do you know any trendy bars?": a list, though typed yes/no.
_YESNO_LIST = re.compile(r"^(?:any|are there|is there|do you know|know (?:of )?any|got any|have you got"
                         r"|can you (?:name|suggest|recommend|list|tell me)|could you (?:name|suggest|recommend))\b")
# "the newest looks", "current hairstyles", "this season's colors"
_LATEST = re.compile(r"\b(?:latest|newest|current|this season's|this year's|today's|recent)(?: [a-z']+){0,2}"
                     r" (?:styles?|looks?|colou?rs?|designs?|fashions?|cuts?|haircuts?|hairstyles?"
                     r"|silhouettes?|prints?|patterns?|aesthetics?|crazes?|fads?|hits|obsessions?)\b")
# "What's new in fashion?", "What's hot in home decor?", "the latest in skincare"
_NEW_IN = re.compile(r"\b(?:(?:what is|what are|anything|something) (?:new|hot|popular|big|trending|in style)"
                     r" (?:in|for|on)|the latest (?:in|for|on))\b")
# "What's playing in theaters?": recent hits and where this week's lineup is listed.
_THEATERS = re.compile(r"\b(?:in theaters|in theatres|in cinemas|at the cinema|at the movies|on the big screen"
                       r"|now playing|currently playing|now showing|showing in|playing in"
                       # "out in" only before a cinema: "work out in the morning" is not a trend ask
                       r"|out in (?:the |a )?(?:cinemas?|theaters?|theatres?|movie theaters?))\b")
# Rows marked "timely" (festivals, space news) answer any ask with a time cue: "any music
# festivals this summer?". Not "what should I bring to a festival this summer?".
_NOT_TIMELY = re.compile(r"\b(?:bring|pack|wear|how|tips?|prepare|budget|afford|first time|limit|stop|too much"
                         r"|safe|allowed|old enough|age)\b")
# Still-in asks want a verdict on one item. These words ask for one by themselves...
_VERDICT = re.compile(r"\b(?:out of style|out of fashion|outdated|dated|old fashioned|in or out|out or in"
                      r"|coming back|comeback|back in style|back in fashion|go(?:es|ing)? out of style|passe)\b"
                      r"|\b(?:do|does|would|will) (?:people|anyone|anybody|guys|girls|women|men|kids|teens)"
                      r" still (?:wear|use|buy|watch|listen to|play|read|eat|drink|get|have|like)\b")
# ...and these with a trend or popularity word: "are crocs still popular?", "is it still a thing?"
_STILL = re.compile(r"\b(?:still|anymore|any more|over)\b")
_HOWTO = re.compile(r"\b(?:how (?:do|can|could|should|would) (?:i|we|you|one)|how to|ways? to|tips?|advice"
                    r"|ideas? (?:for|on))\b")
# A list ask about colors: an item row's `colors` answers it, even when only the context names the
# item ("I'm looking for a new watch. What colors are popular right now?").
_COLOR_ASK = re.compile(r"\b(?:colou?rs?|colou?rways?|palettes?|hues?|shades?|washes)\b")
# Live, local or dated asks: leave them to other modules. These anywhere in the message...
_LIVE_ANY = re.compile(r"\b(?:weather|forecast|traffic|showtimes?|show times|box office|stock market|stocks"
                       r"|crypto\w*|bitcoin|exchange rates?|near me|nearby|close to me|around here"
                       r"|in my (?:city|town|area|neighborhood|neighbourhood|state|country|region))\b")
# ...and these in the ask clause ("I'm shopping this weekend. What's in style?" is still a trend ask).
_LIVE = re.compile(r"\b(?:weather|forecast|temperature|traffic|showtimes?|show times|what time|playing near"
                   r"|near me|nearby"
                   r"|in my area|around here|this weekend|tonight|on sale|sales?|deals?"
                   r"|discounts?|coupons?|prices?|how much|cost|stocks?|stock market|shares|crypto\w*"
                   r"|bitcoin|exchange rates?|interest rates?|mortgage rates?|housing market|job market"
                   r"|news|headlines|election|scores?|standings|who won|tickets?|concerts?|tour dates"
                   r"|box office|charts?|number one|top 10|top ten|billboard|release dates?|releases?"
                   r"|released|come out|coming out|came out|trending on|on twitter|hashtags?)\b")

# How-to words a rank-0 row allows in the ask clause: "how do I keep up with fashion trends?"
_HOWTO_OK = frozenset("""
    how can could should would we one to keep up follow following incorporate stay staying dress
    dressing more without spending lot lots money budget tip tips ways way advice make making personal
    own top add adding become get getting mix modern still while affordable cheap cheaply am not sure
    know unsure trying try want wanted need update updating refresh freshen
""".split())
# Trend words that do not name an area by themselves.
_WEAK = frozenset(("trend", "trends", "trending", "trendy", "style", "styles", "look", "looks", "items",
                   "pieces", "must have", "essentials", "staples"))

_GENERIC = frozenset("""
    ? a about all and any anything are at be been best big biggest can cool coolest current currently
    days do does for fashion from good great hot hottest i in into is it items kind kinds lately
    latest like look looking me most my new newest now nowadays of on one ones or out people
    picks popular really recently right season some something stuff style styles that the these
    thing things this to today trend trending trends trendy types up what whats which who with would
    year you there here still anymore back coming comeback dated outdated happening going moment
    present month week spring summer fall autumn winter advice tip tips idea ideas suggestion
    suggestions help give start begin recommend recommendations
    fit fits cut cuts shape shapes silhouette silhouettes men women men's women's mens womens guys girls
""".split())
# A bare request after a trend sentence: "I want to try the latest trends. Any advice?"
_BARE_REQUEST = re.compile(r"^(?:(?:do you have |got |have you got )?any (?:advice|tips?|ideas?|suggestions?)"
                           r"|(?:can|could|would) you (?:help|give me (?:some |a few )?(?:advice|tips?|ideas?))"
                           r"|(?:what|where) (?:should|do|can) i (?:start|begin)|where to start"
                           r"|how (?:do|can|should) i (?:start|begin|do (?:it|that|this)))\b")


class _Phrase(object):
    """Whole words on the normalized message; a trailing * matches any ending of the last word."""

    __slots__ = ("text", "nwords", "_words")

    def __init__(self, raw):
        star = raw.strip().endswith("*")
        self.text = normalize(raw.strip().rstrip("*"))
        words = self.text.split()
        self.nwords = len(words)
        # The last word runs on when starred, else it may take a possessive ("mom's").
        self._words = wordmatch.Words([(w, "=", ()) for w in words[:-1]]
                                      + [(words[-1], "*" if star else "s", ())]) if words else None

    def search(self, s):
        return self._words is not None and self._words.span(s) is not None

    def find(self, s):
        """Index of the first match in s, or -1."""
        m = self._words.span(s) if self._words is not None else None
        return m[0] if m else -1


def _phrases(raw):
    return [p for p in (_Phrase(t) for t in raw) if p.text]


class _Row(object):
    __slots__ = ("id", "any", "also", "not_", "rank", "answer", "howto", "colors", "still", "vocab", "stems",
                 "timely")

    def __init__(self, raw, source):
        self.id = raw.get("id") or source
        self.any = _phrases(raw.get("any", ()))
        self.also = [_phrases(group) for group in raw.get("also", ())]
        self.not_ = _phrases(raw.get("not", ()))
        self.rank = int(raw.get("rank", 1))
        self.answer = raw.get("answer", "")
        self.howto = raw.get("howto", "")
        self.colors = raw.get("colors", "")
        self.timely = bool(raw.get("timely", False))
        self.still = [(_phrases(s.get("any", ())), s.get("answer", "")) for s in raw.get("still", ())]
        # Words a rank-0 row allows in the ask clause: its own phrases plus `ok`.
        words = set(normalize(" ".join(raw.get("ok", ()))).split())
        stems = []
        verdicts = [q for v in raw.get("still", ()) for q in v.get("any", ())]
        for t in list(raw.get("any", ())) + [q for group in raw.get("also", ()) for q in group] + verdicts:
            words.update(normalize(t.rstrip("*")).split())
            if t.endswith("*"):
                stems.append(normalize(t.rstrip("*")).split()[-1])
        self.vocab = frozenset(words)
        self.stems = tuple(stems)

    def allows(self, word, howto=False):
        return (word in _GENERIC or word in self.vocab or (howto and word in _HOWTO_OK)
                or (bool(self.stems) and word.startswith(self.stems)))


def trend_kind(turn):
    """"howto", "still", "list" or "timely" (a time cue alone, for festivals and news rows) for a
    trend ask, else None. Looks only at the ask clause, or at the whole message when the ask is a
    bare request for advice."""
    focus = turn.focus or turn.text
    strong = _STRONG.search(focus)
    if turn.qtype in ("howto", "advice") and strong and _HOWTO.search(focus):
        return "howto"
    if turn.qtype in ("howto", "advice", "request") and _BARE_REQUEST.match(focus) and _STRONG.search(turn.text):
        return "howto"
    if turn.qtype == "yesno" and not _YESNO_LIST.match(focus) and (
            _VERDICT.search(focus) or strong or _IN.search(focus)
            or _STILL.search(focus) and _POP.search(focus)):
        return "still"    # "are skinny jeans still in?", "is pink in style?"
    if strong or _IN.search(focus) or _LATEST.search(focus) or _NEW_IN.search(focus):
        return "list"
    if _POP.search(focus) and _TIME_RX.search(focus):
        return "list"
    m = None if _HOW_DOING.search(focus) else _DOING.search(focus)
    if m and (_TIME_RX.search(focus) or m.group("e") and not _OCCASION.search(focus, m.end())):
        return "list"
    if _THEATERS.search(focus):
        return "list"
    if _TIME_RX.search(focus) and not _NOT_TIMELY.search(focus):
        return "timely"
    return None


def _bare(focus):
    """True when the ask clause names nothing of its own ("anything trending at the moment?")."""
    return all(w in _GENERIC for w in focus.split())


class Trends(object):
    name = "trends"
    priority = 3

    def __init__(self):
        self._rows = None

    # Every word some cue needs: trend words, time cues, popularity words, still-in words.
    keywords = frozenset("""
        trend trends trending trendy trendier trendiest style fashion vogue fad fads craze crazes rage
        comeback must popular popularity hot hottest big biggest cool coolest stylish fashionable thing
        demand viral buzzy selling bestselling sellers seller catching taking blowing talked new in
        latest newest current currently recent recently now nowadays days moment present lately still
        anymore more season season's year year's month today today's spring summer fall autumn winter
        everyone everybody outdated dated fashioned out coming back passe over
    """.split())

    def warm(self):
        if self._rows is not None:
            return
        rows = []
        for mod in registry.data_modules("pybot.trends"):
            for raw in getattr(mod, "TRENDS", ()):
                row = _Row(raw, mod.__name__)
                if row.any and row.answer:
                    rows.append(row)
        self._rows = rows

    def rows(self):
        self.warm()
        return self._rows

    def match(self, turn):
        """(row, kind, level) for the best row, or None. Level 1: the ask clause names the area."""
        self.warm()
        text = turn.text
        focus = turn.focus or text
        if _LIVE_ANY.search(text) or _LIVE.search(focus):
            return None
        kind = trend_kind(turn)
        if kind is None:
            return None
        bare = None
        best = None
        color_ask = kind == "list" and _COLOR_ASK.search(focus) is not None
        for idx, row in enumerate(self._rows):
            if kind == "howto" and not row.howto or kind == "timely" and not row.timely:
                continue
            if any(p.search(text) for p in row.not_):
                continue
            groups = 0
            for group in row.also:
                if not any(p.search(text) for p in group):
                    groups = -1
                    break
                groups += 1
            if groups < 0:
                continue
            found = [p for p in row.any if p.search(focus)]
            level = 1
            in_focus = 1
            if not found and color_ask and row.colors:
                # "I'm looking for a new hat. What colors are in?": the item's colors beat the
                # general palettes, but an item the ask names beats one from the context.
                found = [p for p in row.any if p.search(text)]
                in_focus = 0
            if not found:
                if bare is None:
                    bare = _bare(focus)
                if not bare:
                    continue
                found = [p for p in row.any if p.search(text)]
                if not found:
                    continue
                level = 0
            if not groups and all(p.text in _WEAK for p in found):
                continue    # "what's trending in teaching?" names no area of ours
            hits = [p.nwords for p in found]
            if level and not row.rank and not all(row.allows(w, kind == "howto") for w in focus.split()):
                continue    # "what's in style in education?" is not about fashion overall
            if level and row.rank > 0:
                # The ask clause names a specific area: the higher rank wins, then `also` groups.
                # Items only the context names rank by first mention: "I'm getting my nails done
                # to match my dress. What colors are in?" asks about nails.
                first = 0 if in_focus else -min(i for i in (p.find(text) for p in found) if i >= 0)
                key = (1, row.rank, in_focus, first, groups, max(hits), -idx)
            else:
                # Found in the rest of the message, or only a fashion-wide word ("styles") in the
                # ask: the area the user named first wins ("I need new jeans. What styles are in?").
                first = min(i for i in (p.find(text) for p in row.any) if i >= 0)
                key = (0, -first, row.rank, groups, max(hits), -idx)
            if best is None or key > best[0]:
                best = (key, row, level)
        if best is None:
            return None
        return best[1], ("list" if kind == "timely" else kind), best[2]

    def propose(self, turn, ctx):
        found = self.match(turn)
        if found is None:
            return []
        row, kind, level = found
        focus = turn.focus or turn.text
        if kind == "howto":
            if not row.howto:
                return []
            return [Candidate(row.howto, SCORE_HOWTO, self.name, row.id + ".howto")]
        if kind == "still":
            for phrases, answer in row.still:
                if any(p.search(focus) for p in phrases):
                    return [Candidate(answer, SCORE_STILL, self.name, row.id + ".still")]
            if _VERDICT.search(focus) or _STILL.search(focus):
                # "Are bootcut jeans still in?" with no verdict for that item: what is in instead.
                return [Candidate(row.answer, SCORE_STILL_ROW, self.name, row.id)]
        score = SCORE_FOCUS if level else SCORE_CONTEXT
        if kind == "list" and row.colors and _COLOR_ASK.search(focus):
            return [Candidate(row.colors, score, self.name, row.id + ".colors")]
        return [Candidate(row.answer, score, self.name, row.id)]

    def describe(self, text):
        """Debug helper: (row id, kind, level) for a raw message, or None."""
        from ..understanding.normalize import make_turn
        found = self.match(make_turn(text))
        return found and (found[0].id, found[1], found[2])


MODULE = Trends()
