"""Name real examples when the user asks for a list of kinds or options: "What are some popular
board games?", "What types of mattresses are there?", "What are my options for car insurance?",
"Can you suggest some herbal teas?".

Rows are data in pybot/knowledge/lists/ (any file under pybot/knowledge/ may define
LISTS = [...]). The phrase syntax is the knowledge module's: whole words on the normalized
message, a trailing * matches any ending of the last word.

    {"id": "food.herbal_teas",
     "any": ["herbal tea*", "tisane*"],     # the category noun; one must be in the ask
     "also": [["sleep", "bedtime"]],        # optional; each group must match the message
     "not": ["iced"],                       # optional; none may match the message
     "weight": 0.0,                         # optional, -0.05 .. 0.05
     "answers": ["Popular herbal teas are ..."]}

The ask clause (Turn.focus) must name the category. A bare ask that only says "options",
"ones" or "types" ("My old rain jacket finally died. What are some good options?") takes
the category from the rest of the message, at a lower score. Among matching rows the more
specific one wins: more matched words and `also` groups. See docs/examples.md.
"""

import re

from ..compose.text import pick
from ..core import registry
from ..core.types import Candidate
from ..understanding import senses
from ..understanding.normalize import normalize
from .fallback import MODULE as _FALLBACK

SCORE_FOCUS = 0.52      # the ask names the category. A list that matched only the category noun is
                        # a topical answer, so a knowledge entry that matched two signals (0.57+) or
                        # one phrase of four words or more (0.53+) wins, and usually leads with the
                        # top pick. At 0.72 the list beat it: val +0.19 at 0.52 (docs/generalization.md)
SCORE_CONTEXT = 0.62    # a bare ask; the category comes from the rest of the message. Here the list
                        # does beat a knowledge entry matched in the context: 0.44 lost 0.19 on val
SCORE_WANT = 0.55       # "I'm looking for a new mattress.": a specific answer from another module
                        # should win, but a list beats a generic fallback
SCORE_ONE_FACT = 0.04   # "what is the longest bone in the body?": the list holds the answer,
                        # but a specific fact, even the topic fallback's (0.05), should win

# Words that do not name a category. A focus made only of these is a bare ask.
GENERIC = frozenset("""
    ? a about achievement alternative alternatives an and any are as at available be best better
    big brand brands can celebrate celebrating choice choices choose classic common commonly
    considered could couple current currently days design designs different do does example examples
    exist
    famous favorite favorites favourite few for from get give good great have hot i idea ideas
    in is it key kind kinds know list lot lots main major many mark me mention milestone model
    models more most much my name nice now nowadays occasion of offer on one ones option options
    or other our out pick picks please popular recommend recommendation recommendations right
    several share should so some sort sorts style styles suggest suggestion suggestions tell
    than that the there these they this those to today top trending trendy try type types
    typical us usual usually varieties variety various version versions way ways we well what
    whats which will with would year years you your
""".split())

# Live or local asks ("near me", "this weekend") need current local data: leave them alone.
_LIVE = re.compile(r"\b(?:near me|nearby|near my|close to me|around me|in my area|in our area"
                   r"|around here|in my (?:city|town|neighborhood|neighbourhood|state)"
                   r"|happening|coming up|upcoming|in theaters|in theatres|currently playing"
                   r"|playing (?:right now|now|tonight)|on tonight|on sale)\b")
# Advice asks that really want examples: "can you suggest some", "any recommendations".
_SUGGEST = re.compile(r"\b(?:suggest\w*|recommend\w*|recs|ideas?|know (?:of )?(?:any|some|a few)"
                      r"|examples?|options?|(?:what|which) (?:kind|kinds|type|types|sort|sorts) of"
                      r"|(?:are|is) there (?:any|some)|any good)\b")
# "What podcasts should I listen to?", "What dog breeds are best for apartments?"
_PICK = re.compile(r"^(?:what|which) (?:\w+ ){1,4}(?:should|could|can|would|do|will|must) (?:i|we) "
                   r"(?:listen to|read|watch|try|play|get|buy|eat|visit|see|cook|make|use|wear|bring|pack"
                   r"|need|grow|plant|learn|consider|look for|check out|choose from)\b"
                   r"|^(?:what|which) .*\b(?:are|is) (?:the )?(?:best|good|great|ideal|popular|easiest"
                   r"|safest|most popular|recommended)\b"
                   r"|^what (?:should|can|could) (?:i|we) (?:bring|pack|make|cook|bake|serve)\b"
                   r"|^who (?:should|could|can|would) (?:i|we) (?:listen to|read|watch|follow|check out)\b")
_NOT_LIST = re.compile(r"\b(?:tips?|advice|how|help|steps?|should i do|hacks?|tricks?)\b")
# "Which board games are fun?" and "Which positions are there?" are typed as fact asks.
_FACT_LIST = re.compile(r"^(?:which|what) .*\b(?:popular|common|famous|good|best|recommended|well known"
                        r"|fun|great|easy|easiest|nice|worth|cool|interesting|important|main|major"
                        r"|different|are there|out there|exist|are available)\b")
# "What are some ways to celebrate?", "How can we mark it?": the rows for celebrations and
# pastimes answer these, though the parser calls some of them how-to asks.
_WAYS = re.compile(r"\b(?:ways to|how to|how (?:can|could|should|do|would) (?:i|we)) (?:celebrate|mark|honor"
                   r"|honour|spend|enjoy|relax|unwind|de stress|destress|stay active|have fun|pass the time"
                   r"|save energy|reduce waste|go green|stay warm|keep warm|stay cool|keep cool)\b")
# "What is the longest bone in the body?" asks for one fact, not a list.
# "What's popular right now?" gets the row's `now` pointer appended.
# "What kind of bike should I get?" gets the row's `pick`, a recommendation, first.
_CHOOSE = re.compile(r"\b(?:should (?:i|we) (?:get|buy|choose|pick|use|try|start with|go with|learn|take|adopt)"
                     r"|do (?:i|we) need|would you recommend|do you recommend|best for (?:me|us|a beginner|beginners)"
                     r"|which (?:one|is best|is better)|(?:what|which) kind of \w+ (?:should|do|would))\b")
_NOW = re.compile(r"\b(?:right now|these days|currently|at the moment|this year|this season|lately"
                  r"|nowadays|trending|latest|new releases?|this month|this week)\b")
_ONE_FACT = re.compile(r"^(?:what|which) (?:is|was) the (?:main|most important|key|primary|largest|biggest"
                       r"|smallest|only|first|last|tallest|longest|fastest) (?:\w+ ){0,3}(?:that|which|who|of|in"
                       r"|on|for|to)\b")
# "I'm looking for some new podcasts.", "I need a new mattress.": a stated need for a kind of thing.
_WANT = re.compile(r"^(?:i am|we are) (?:looking for|searching for|hunting for|in the market for"
                   r"|on the lookout for) (?:some|a|an|new|good|great|nice|fun|few)\b"
                   r"|^(?:i|we) (?:need|want|would like) (?:to (?:find|try|get|buy|read|watch|play|listen to) )?"
                   r"(?:some|a|an) (?:new |good |great |nice |fun |few )*\w+")
# "Is there a list of the noble gases?", "Got any podcast recs?"
_YESNO_LIST = re.compile(r"^(?:is there|are there) (?:a list of|any|some|many|several|different|other"
                         r"|a few)\b|^(?:got|have you got) any\b")
# A bare ask after a how-to or a problem ("I need ideas on how to store my yarn stash. Any
# suggestions?") wants tips, not examples.
_HOWTO_CONTEXT = re.compile(r"\b(?:how to|how i can|how do i|how can i|ideas (?:on|for) how|ideas to|trouble"
                            r"|having (?:a hard time|issues|problems|difficulty|some issues)|struggl\w*"
                            r"|organiz\w*|keep(?:ing)? (?:my|it|them|the)|improv(?:e|ing) my"
                            r"|ways to (?!relax|unwind|celebrate|have fun|spend|stay active|de stress|destress"
                            r"|pass the time|mark|honor)\w+)\b")
# "My shoes smell bad. Any ideas?", "My bread always comes out dense. Any suggestions?": when the
# category is the subject of a sentence about the user's own thing, a bare ask wants a fix, not
# kinds of the thing. A cue that it needs replacing ("My old rain jacket finally died", "my jeans
# don't fit anymore") or a preference ("my favorite cookies are...") still wants options.
_OWN_SUBJECT = re.compile(r"(?:^| )(?:my|our)(?: [a-z']+){0,2}$")
_STATE_VERB = re.compile(r"^(?: (?:always|still|often|sometimes|just|really|never|suddenly|usually|all))*"
                         r" (?:is|are|was|were|keeps?|kept|smells?|smelled|stinks?|tastes?|tasted|looks?|feels?"
                         r"|gets?|got|turns?|turned|comes?|came|has|have|had|will not|would not|does not|do not"
                         r"|did not|can not|seems?|spreads?|shrank|shrunk|fades?|faded|runs?|ran|drains?|leaks?"
                         r"|makes?|made|starts?|started|stopped|tends?|goes|went)\b")
_REPLACE_CUE = re.compile(r"\b(?:died|dies|dead|broke|broken|wore out|worn out|wearing out|gave out|fell apart"
                          r"|falling apart|ripped|torn|outgr\w+|replac\w*|upgrad\w*|new one|anymore|any more"
                          r"|no longer|finally|too old|boring|favou?rites?|usual|go to)\b")


def _own_problem(turn, phrase):
    """True when the context names the category only as the subject of a sentence about the
    user's own thing ("my coffee always tastes bitter") and nothing says it needs replacing."""
    focus = (turn.focus or "").strip()
    seen = False
    for sentence in turn.sentences:
        if focus and sentence.endswith(focus):
            sentence = sentence[:len(sentence) - len(focus)].strip()
        m = phrase.find(sentence) if sentence else None
        if m is None:
            continue
        if (not _OWN_SUBJECT.search(sentence[:m.start()]) or not _STATE_VERB.match(sentence[m.end():])
                or _REPLACE_CUE.search(sentence)):
            return False
        seen = True
    return seen


# Asks about one aspect of a category ("the benefits of green tea", "the parts of a bicycle")
# want that aspect, not kinds of the thing: only rows whose phrases name the aspect answer them.
_ASPECT = re.compile(r"\b(?:benefits?|advantages?|disadvantages?|pros|cons|drawbacks?|downsides?|upsides?"
                     r"|risks?|dangers?|side effects?|effects?|causes?|reasons?|symptoms?|signs?|uses"
                     r"|purposes?|differences?|similarit(?:y|ies)|mistakes?|problems?|issues?|rules?"
                     r"|tips?|facts?|myths?|history of|origins?|ingredients?|steps?|parts?(?! time)|features?"
                     r"|characteristics?|traits?|factors?|requirements?|costs?|prices?|hazards?|functions?"
                     r"|components?|properties of|qualities|duties|responsibilit(?:y|ies)|roles?|stages?"
                     r"|phases?|layers?|elements?|principles?)\b")


def _aspect_stem(word):
    if word.endswith("ies"):
        return word[:-3]
    if word.endswith(("ses", "xes")) and word not in ("causes", "uses"):
        return word[:-2]
    return word[:-1] if word.endswith("s") and not word.endswith(("ss", "pros", "cons")) else word


# A trailing qualifier ("for beginners", "to try") does not name a category.
_QUALIFIER = re.compile(r" (?:for|to|that|which|with|under|in|on|at|if|when|from|i|we) .*$")


def _starred(stem):
    """A word ending in *, minus the words that only share its letters ("tent*" not "tenth")."""
    skip = senses.prefix_exceptions(stem)
    guard = r"(?!(?:" + "|".join(map(re.escape, skip)) + r")(?= |$))" if skip else ""
    return guard + re.escape(stem) + r"[a-z0-9']*"


class _Phrase(object):
    """Whole words on the normalized message. A word ending in * matches any ending ("type* of
    dog*" matches "types of dogs"); other words also match their possessive ("sister's")."""

    __slots__ = ("text", "nwords", "content", "words", "_rx")

    def __init__(self, raw):
        words, stars = [], []
        for tok in raw.split():
            parts = normalize(tok.rstrip("*")).split()
            words.extend(parts)
            stars.extend([False] * (len(parts) - 1) + [tok.endswith("*")] if parts else [])
        pieces = [_starred(w) if st else re.escape(w) + r"(?:'s)?" for w, st in zip(words, stars)]
        self.text = " ".join(words)
        self.nwords = len(words)
        self.content = sum(1 for w in words if w not in GENERIC)
        self.words = list(zip(words, stars))
        self._rx = re.compile(r"(?:^| )" + " ".join(pieces) + r"(?= |$)") if words else None

    def key(self, df):
        """Index key: its rarest word, preferring words that name something. ("prefix", stem)
        for a starred word, ("exact", word) otherwise."""
        w, st = min(self.words, key=lambda ws: (ws[0] in GENERIC, df.get(ws[0], 0), ws[0]))
        return ("prefix" if st else "exact"), w

    def search(self, s):
        return self._rx is not None and self._rx.search(s) is not None

    def find(self, s):
        return self._rx.search(s) if self._rx is not None else None


class _Row(object):
    __slots__ = ("id", "any", "also", "not_", "answers", "weight", "now", "pick", "vocab", "phrase_words")

    def __init__(self, raw, source):
        self.id = raw.get("id") or source
        self.any = [p for p in (_Phrase(t) for t in raw.get("any", ())) if p.text]
        self.also = [[_Phrase(p) for p in group] for group in raw.get("also", ())]
        self.not_ = [_Phrase(p) for p in raw.get("not", ())]
        self.answers = list(raw.get("answers", ()))
        self.weight = max(-0.05, min(0.05, float(raw.get("weight", 0.0))))
        self.now = raw.get("now", "")
        self.pick = raw.get("pick", "")
        texts = self.answers + [self.now, self.pick]
        words = set(normalize(" ".join(a for a in texts if isinstance(a, str))).split())
        phrase_words = set()
        for p in self.any + [q for group in self.also for q in group]:
            phrase_words.add(p.text)
            phrase_words.update(w for w, _ in p.words)
        self.phrase_words = frozenset(phrase_words)
        self.vocab = frozenset(words | phrase_words)

    def covers(self, aspect):
        """True when one of the row's phrases names this aspect ("benefit*" covers "benefits")."""
        return any(w.startswith(aspect) or (len(w) > 3 and aspect.startswith(w)) for w in self.phrase_words)


_ENDINGS = ("", "s", "es", "ing", "ed", "er", "ers", "y", "ies", "ion", "ions", "al", "ally", "ic", "ical",
            "ity", "ities", "ive", "ment", "ments", "ness", "ous", "ary", "aries", "ory", "ories", "ist",
            "ists", "ism", "ian", "ians", "ize", "ise", "ized", "ised", "ful", "ly")


def _routing_words(stems, rows):
    """Words that can start a starred phrase: the stem with common endings, plus every word in
    the rows themselves (phrases and answers) that begins with the stem."""
    vocab = set()
    for row in rows:
        vocab |= row.vocab
    out = set()
    for stem in stems:
        out.update(stem + e for e in _ENDINGS)
        if stem.endswith(("e", "y")):
            out.update(stem[:-1] + e for e in ("ing", "ies", "ied", "ier", "iest", "ion", "ions"))
        out.update(w for w in vocab if w.startswith(stem))
    return out


def _load():
    rows = []
    for mod in registry._walk("pybot.knowledge"):
        for raw in getattr(mod, "LISTS", ()):
            row = _Row(raw, mod.__name__)
            if row.any and row.answers:
                rows.append(row)
    df = {}
    for row in rows:
        for p in row.any:
            for w, _ in p.words:
                df[w] = df.get(w, 0) + 1
    exact, prefix = {}, {}
    for idx, row in enumerate(rows):
        for p in row.any:
            kind, word = p.key(df)
            (prefix if kind == "prefix" else exact).setdefault(word, set()).add(idx)
    return rows, exact, prefix


def list_ask_strength(turn):
    """2 when the ask wants a few examples of a kind of thing, 1 for a stated need ("I'm looking
    for a new mattress.") that a list answers less directly, 0 otherwise."""
    q, focus = turn.qtype, turn.focus or turn.text
    if q in ("list", "howto", "advice") and _WAYS.search(focus):
        return 2
    if q == "list":
        return 2
    if q in ("advice", "yesno", "statement") and _NOT_LIST.search(focus):
        return 0
    if q == "advice":
        return 2 if _SUGGEST.search(focus) or _PICK.match(focus) else 1 if _WANT.match(focus) else 0
    if q == "fact":
        return 2 if _FACT_LIST.match(focus) or _PICK.match(focus) else 0
    if q == "yesno":
        return 2 if _YESNO_LIST.match(focus) else 0
    if q == "statement":
        return 1 if _WANT.match(focus) else 0
    return 0


def is_list_ask(turn):
    return list_ask_strength(turn) > 0


# Capitalized words that are not proper-noun qualifiers.
_NOT_PROPER = frozenset("""
    i earth sun moon solar system english mom dad mum grandma grandpa god internet mr mrs ms dr
    january february march april may june july august september october november december monday
    tuesday wednesday thursday friday saturday sunday
""".split())
_CAP = re.compile(r"(?<![.!?:;\"(\[]\s)(?<![.!?:;\"(\[])(?<!^)\b([A-Z][a-z']+)\b")


def proper_nouns(turn):
    """Lowercased capitalized words inside the ask clause, other than sentence starts: "sports in
    Brazil", "Japanese snacks". A row that never mentions them can't answer that ask."""
    focus = set((turn.focus or "").split())
    out = set()
    for m in _CAP.finditer(turn.raw or ""):
        w = m.group(1).lower().replace("'s", "")
        if w in focus and w not in _NOT_PROPER:
            out.add(w)
    return out


def is_bare(focus):
    """True when the ask clause names no category of its own ("what are my options?")."""
    head = _QUALIFIER.sub("", " " + focus).strip()
    return all(w in GENERIC for w in head.split())


class Examples(object):
    name = "examples"
    priority = 2

    def __init__(self):
        self._data = None
        self._keywords = frozenset()

    @property
    def keywords(self):
        """Every first word of a category phrase (and the usual endings of a starred one)."""
        self.warm()
        return self._keywords

    def warm(self):
        if self._data is not None:
            return
        rows, exact, prefix = _load()
        self._keywords = frozenset(set(exact) | _routing_words(prefix, rows))
        self._data = rows, exact, prefix

    def rows(self):
        self.warm()
        return self._data[0]

    def _candidates(self, turn):
        rows, exact, prefix = self._data
        found = set()
        for w in turn.wordset:
            s = exact.get(w)
            if s:
                found |= s
            for k in range(2, len(w) + 1):
                s = prefix.get(w[:k])
                if s:
                    found |= s
        return found

    def match(self, turn):
        """(row, score) for the best row, or None."""
        self.warm()
        strength = list_ask_strength(turn)
        if not strength:
            return None
        focus = turn.focus or turn.text
        if _LIVE.search(focus):
            return None
        text = turn.text
        bare = None
        howto = None
        best = None
        proper = proper_nouns(turn)
        aspects = {_aspect_stem(a) for a in _ASPECT.findall(focus)}
        rows = self._data[0]
        # Words used in another sense ("deal with stress") can not pick or gate a row.
        tview, fview = senses.View(text), senses.View(focus)
        for idx in sorted(self._candidates(turn)):
            row = rows[idx]
            if proper and not proper <= row.vocab:
                continue
            if aspects and not all(row.covers(a) for a in aspects):
                continue
            if any(p.search(text) for p in row.not_):
                continue
            seen, fseen = tview.text_for(row.id), fview.text_for(row.id)
            groups = 0
            for group in row.also:
                if not any(p.search(seen) for p in group):
                    groups = -1
                    break
                groups += 1
            if groups < 0:
                continue
            hits = [p for p in row.any if p.search(fseen)]
            level, score = 1, SCORE_FOCUS
            if not hits:
                if bare is None:
                    bare = is_bare(focus)
                if not bare:
                    continue
                if howto is None:
                    howto = bool(_HOWTO_CONTEXT.search(text.replace(focus.rstrip(" ?"), " ")))
                if howto:
                    continue
                hits = [p for p in row.any if p.search(seen)]
                if not hits or all(_own_problem(turn, p) for p in hits):
                    continue
                level, score = 0, SCORE_CONTEXT
            # The more specific row wins: content words in the matched phrase count double,
            # then `also` groups, then the row's weight.
            spec = 2 * max(p.content for p in hits) + groups
            score += 0.02 * min(2, groups) + row.weight
            key = (level, spec, row.weight, -len(row.any), row.id)
            if best is None or key > best[0]:
                best = (key, row, score)
        if best is None:
            return None
        score = best[2]
        if _ONE_FACT.match(focus):
            score = min(score, SCORE_ONE_FACT)
        elif strength < 2:
            score = min(score, SCORE_WANT)
        return best[1], round(score, 4)

    def propose(self, turn, ctx):
        found = self.match(turn)
        if found is None:
            return []
        row, score = found
        ans = pick(ctx.rng, row.answers)
        if callable(ans):
            ans = ans(turn, ctx)
        if row.now and _NOW.search(turn.focus or turn.text):
            ans = ans + " " + row.now
        if row.pick and _CHOOSE.search(turn.focus or turn.text):
            ans = row.pick + " " + ans
        return [Candidate(_follow_up(turn, ctx, row, ans), score, self.name, row.id)]


# A list ends with the follow-up question of the message's topic ("How many players, and do you
# like strategy or party games?"), as the topic fallback's replies do, unless it already asks or
# invites something, or the question offers what the user already said ("something creative" ->
# "creative, active or relaxing?"): dev +0.22, val +0.10 (docs/generalization.md).
_ASKS_ALREADY = re.compile(r"\?|\b(?:tell me|let me know)\b", re.I)
# The options a choice question offers: the word before a comma or "or", the word after "or".
_OPTION = re.compile(r"(\w+)(?=,(?! and)| or )| or (?:a |an |the |just |maybe )?(\w+)")
FOLLOW_UP_LIMIT = 450


def _follow_up(turn, ctx, row, ans):
    if _ASKS_ALREADY.search(ans):
        return ans
    topic = _FALLBACK.topic(turn)
    if topic is None or not topic.ask:
        return ans
    ask = pick(ctx.rng, topic.ask)
    options = {normalize(a or b) for a, b in _OPTION.findall(ask.lower())} - GENERIC
    if options & turn.wordset or len(ans) + 1 + len(ask) > FOLLOW_UP_LIMIT:
        return ans
    return ans + " " + ask


MODULE = Examples()
