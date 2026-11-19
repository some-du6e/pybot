"""Follow-ups that pick one item from the last reply's list (task #879): "Which one is the
fastest?" after the swimming strokes, "Which one would you recommend for a beginner?" after
cutting boards, "Which of those is the most popular?" after the kinds of car insurance.

The ask must point back at the list ("which one", "which of those", "which is the ...",
"what's the best one") and say what to pick by: a superlative or comparative ("the fastest",
"more difficult", "the healthiest option"), a recommendation ("which should I get?") or a
word for who or when it is for ("for a beginner", "in the summer"). Asks that bring their own
options ("running or cycling?") are left to compare. Sources, best first:

1. pybot/picks/: facts about items that lists name, each with the traits it leads on
   ("Cannes": biggest, most famous). The item must be named in one of the last two replies.
2. The `pick` line of the LISTS row (pybot/knowledge/lists/) that gave the last reply, for
   "which one should I get?" and asks on a trait the line names.
3. The rest of the bot, asked again with the list's category in place of "which one" ("which
   swimming strokes is the fastest?"), when its answer's first sentence names an item of the
   last reply and says it leads on the asked trait. This answers lists nobody wrote a row for.
4. The last replies themselves, when they already say which item leads on the trait
   ("freestyle (front crawl, the fastest)", "Venice is the oldest").

Sources 2 to 4, and rows found by the domain the user named, answer only when the reply the
turn gets without this module is weak (plain_is_weak): a specific answer stays.

A word the ask brings that the conversation has not used ("What about vegetables? Which ones
are the healthiest?" after fruits) must be one of the pick's traits, or the ask is about
something new and this module stays out. First turns return nothing."""

import re

from ..compose.text import cap, pick
from ..core import registry
from ..core.types import Candidate, Context
from ..memory import followup
from ..understanding.normalize import make_turn, normalize

SCORE_PICK = 0.96   # a curated fact about an item the last list named, on the asked trait
SCORE_LIST = 0.95   # the pick line of the LISTS row that gave the last reply
SCORE_RELAY = 0.94  # another module's answer to the ask with the list's category filled in
SCORE_SAID = 0.93   # the last reply itself said which item leads on the trait (a bare echo)
SCORE_DOMAIN = 0.9  # a row whose `domain` the user named ("yoga"), though no reply named its item
LOOK_BACK = 2       # turns searched for the list, most recent first

# What a pick can be asked by: trait -> (phrases in the ask, phrases in a reply that name the
# leader). Ask phrases include comparatives ("faster" after two options); reply phrases are the
# superlatives list answers use in their descriptions. All are normalized text.
TRAITS = {
    "fastest": ("fastest|quickest|faster|quicker|speediest", "fastest|quickest"),
    "slowest": ("slowest|slower", "slowest"),
    "biggest": ("biggest|largest|bigger|larger", "biggest|largest"),
    "smallest": ("smallest|smaller|tiniest", "smallest|tiniest"),
    "popular": ("most popular|more popular|most common|more common|most famous|more famous|best known|"
                "most well known|best selling|most widely used|most used|most played|most watched|"
                "most visited|most prestigious|more prestigious",
                "most popular|most common|most famous|best known|best selling|most widely used|most played|"
                "most watched|most visited|most prestigious"),
    "hardest": ("hardest|harder|most difficult|more difficult|toughest|tougher|most challenging|"
                "more challenging|most demanding|more demanding|most intense|more intense|most strenuous|"
                "most grueling|most gruelling|most technical|most tiring",
                "hardest|most difficult|toughest|most challenging|most demanding|most intense|most grueling|"
                "most gruelling|most strenuous|most technical"),
    "easiest": ("easiest|easier|simplest|simpler|beginner|beginners|novice|novices|newbie|newbies|"
                "first timer|first timers|starting out|just starting|most beginner friendly",
                "easiest|simplest|beginner friendly|for beginners|for most beginners|for a beginner|"
                "for novices|for first timers"),
    "cheapest": ("cheapest|cheaper|most affordable|more affordable|least expensive|less expensive|"
                 "on a budget|best value",
                 "cheapest|most affordable|least expensive|best value"),
    "priciest": ("most expensive|more expensive|priciest|pricier|costliest", "most expensive|priciest|costliest"),
    "healthiest": ("healthiest|healthier|most nutritious|more nutritious|most healthy|best for you|"
                   "best for your health|least sugar|less sugar",
                   "healthiest|most nutritious|least sugar|lowest in sugar"),
    "oldest": ("oldest|older|earliest|first ever|most historic", "oldest|earliest"),
    "newest": ("newest|newer|most recent|youngest|most modern", "newest|youngest|most recent"),
    "longest": ("longest|longer", "longest"),
    "shortest": ("shortest|shorter", "shortest"),
    "tallest": ("tallest|taller|highest|higher", "tallest|highest"),
    "deepest": ("deepest|deeper", "deepest"),
    "strongest": ("strongest|stronger|most powerful|more powerful", "strongest|most powerful"),
    "safest": ("safest|safer", "safest"),
    "hottest": ("hottest|hotter|spiciest|spicier", "hottest|spiciest"),
    "coldest": ("coldest|colder", "coldest"),
    "heaviest": ("heaviest|heavier", "heaviest"),
    "lightest": ("lightest|lighter", "lightest"),
    "durable": ("most durable|more durable|longest lasting|last longest|lasts longest|lasts the longest",
                "most durable|longest lasting"),
    "comfortable": ("most comfortable|more comfortable|comfiest", "most comfortable|comfiest"),
    "calories": ("burns more calories|burn more calories|burns the most calories|burn the most calories|"
                 "most calories|more calories",
                 "most calories"),
    "best": ("best|better|recommend|suggest|should i get|should i choose|should i pick|should i go with|"
             "should i buy|should i try|should i start with|would you pick|would you choose|would you go with|"
             "your favorite|your favourite|a favorite|a favourite|any favorites|any favourites|top pick",
             "the best|top pick|best all rounder|best overall"),
}

# The ask points back at the list. A noun after "which" ("which stroke is the fastest?") must be
# a pick noun or a word from the recent turns, so a new subject ("which mat is best for
# beginners?" after yoga styles) is not answered from the old list.
_PICK_NOUNS = frozenset("""
    one type kind option style sort brand model version variety choice pick
""".split())
_VERBS = ("is|are|was|were|would|should|do|does|did|has|have|can|could|will|makes|make|gets|get|burns|"
          "burn|tastes|taste|works|work|lasts|last|sounds|sound|seems|seem")
_WHICH_OF = re.compile(r"\bwhich (?:one|ones)\b|\bwhich of (?:them|those|these|the|all|your)\b")
_WHICH_VERB = re.compile(r"\bwhich (?:%s)\b" % _VERBS)
_WHICH_NOUN = re.compile(r"\bwhich (\w+) (?:of (?:them|those|these) )?(?:%s)\b" % _VERBS)
_WHAT_ONE = re.compile(r"\bwhat (?:is|are) the (?:best|most \w+|least \w+|\w+est)(?: \w+)? "
                       r"(?:one|ones|option|options|choice|choices|pick)\b")
# The user brings options of their own: compare answers those.
_OWN_OPTIONS = re.compile(r"\b(?:or|versus|vs)\b|\bbetween \w+")
_ADVERB = re.compile(r"\b(most|more|least|less) \w+ly\b")
_ASK_RE = {k: re.compile(r"\b(?:%s)\b" % a) for k, (a, _) in TRAITS.items()}
_SAY_RE = {k: re.compile(r"\b(?:%s)\b" % s.replace(" ", r"[\s-]+"), re.I) for k, (_, s) in TRAITS.items()}

# Words of an ask that say nothing about what the pick is for.
_STOP = frozenset("""
    a an the of for to in on at by with and or is are was were be been it its this that these those
    them they one ones which what who whom whose i me my mine you your yours we our us he she his her
    would should could can will do does did has have had get got go going make made more most less
    least best better good great nice really very much many some any all both either each other
    someone somebody anyone people person want like love need see try think recommend suggest
    option choice type kind style sort usually generally often typically considered thing just also
    there here than then so if about out up pick choose buy start starting lot lots use used using
    consumed eaten drunk served enjoyed known called seen sounds sound good okay ok well thanks
    thank help helpful interesting cool awesome perfect
    learn master clean maintain grow care cook play find train keep run drive ride wear carry install
    fix read understand take own handle look feel live work
""".split())
_WORD = re.compile(r"[a-z0-9']+")


def stem(w):
    """Plural-blind word: "classes" -> "class", "families" -> "family", "bars" -> "bar". "-ie"
    words share the "-y" form, so "movie" and "movies" meet at "movy"."""
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("ie"):
        return w[:-2] + "y"
    if w.endswith(("sses", "xes", "zzes", "ches", "shes")):
        return w[:-2]
    if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        return w[:-1]
    return w


def _stems(text):
    return {stem(w) for w in _WORD.findall(text)}


def _is_stop(w):
    """A stop word, or the -ing form of one ("running", "making", "using")."""
    if w in _STOP:
        return True
    if w.endswith("ing") and len(w) > 5:
        base = w[:-3]
        return base in _STOP or base + "e" in _STOP or (base[-1:] == base[-2:-1] and base[:-1] in _STOP)
    return False


_TRAIT_WORDS = frozenset(stem(w) for a, _ in TRAITS.values() for p in a.split("|") for w in p.split())


def wanted(text):
    """(traits asked by name, other content words) of a normalized ask: "which one is the most
    physically demanding ?" -> ({"hardest"}, set()); "... for someone who wants to see wildlife ?"
    -> ({"best"}, {"wildlife"}). "best" gives way to a named trait ("best for beginners")."""
    flat = _ADVERB.sub(r"\1", text)
    named = {k for k, rx in _ASK_RE.items() if rx.search(flat)}
    if named - {"best"}:
        named.discard("best")
    words = {w for w in _stems(flat)
             if not _is_stop(w) and w not in _TRAIT_WORDS and len(w) > 2 and not w.endswith("ly")}
    return named, words


def _recent_words(history):
    out = set()
    for user, reply in history[-LOOK_BACK:]:
        out |= _stems(normalize(user or ""))
        out |= _stems(normalize(reply or ""))
    return out


# After a reply that listed options these pick from it too, though they say no "which" (#1005):
# "What would you recommend for a beginner?", "Do you have a favorite?", "What's a good one to
# start with?", "What should I get?", "What's the fastest?".
_RECO = re.compile(
    r"\bwhat (?:would|do|should|could|will) you (?:recommend|suggest|pick|choose|go with|go for|start with)\b"
    r"|\b(?:do|would) you have (?:a|any) (?:favou?rites?|top picks?|recommendations?|suggestions?)\b"
    r"|\bwhat (?:is|are|would be) your (?:favou?rites?|top picks?|recommendations?|pick|choice)\b"
    r"|\bany (?:favou?rites|recommendations|suggestions|top picks)\b"
    r"|\bwhat is (?:a|the) (?:good|great|nice|safe) (?:one|ones|option|choice|pick|bet)\b"
    r"|\bwhat should i (?:start with|try first|try|get|pick|choose|go with|go for)\b"
    r"|\bwhere (?:should|do|would) i start\b"
    r"|\bwhat is the (?:best|most \w+|least \w+|\w+est)(?: (?:of (?:them|those|these|all)|one|ones))? \?$")
# "Is the front crawl the most popular stroke?": a yes/no check on one item of the list.
_CONFIRM = re.compile(r"(?:^|[.?!] |\b(?:so|and|but|ok|okay) )(?:is|are|was|were) (?P<item>[a-z0-9'][a-z0-9' -]*?) "
                      r"(?:really |actually |usually |generally |still |also |considered )?"
                      r"the (?P<rest>(?:most|least|best|\w+est)\b[a-z0-9' -]*?) \?$")


def is_reco(text, reply):
    """Whether a normalized ask without "which" picks from the last reply, a list."""
    return bool(_RECO.search(text)) and not _OWN_OPTIONS.search(text) and is_list(reply)


def is_pick(text, recent):
    """Whether a normalized ask picks from an earlier list: "which one is the fastest ?"."""
    if _OWN_OPTIONS.search(text):
        return False
    if _WHICH_OF.search(text) or _WHAT_ONE.search(text) or _WHICH_VERB.search(text):
        return True
    m = _WHICH_NOUN.search(text)
    if not m:
        return False
    noun = stem(m.group(1))
    return noun in _PICK_NOUNS or noun in recent


# ---------------------------------------------------------------- source 1: pybot/picks/

_rows = []


def _phrase_re(phrases):
    alts = sorted({normalize(p) for p in phrases if p and normalize(p)}, key=len, reverse=True)
    if not alts:
        return None
    return re.compile(r"(?<![a-z0-9])(?:%s)(?![a-z0-9])" % "|".join(re.escape(a) for a in alts))


def rows():
    """The pick rows of pybot/picks/, compiled once."""
    if not _rows:
        for mod in registry.data_modules("pybot.picks"):
            for p in getattr(mod, "PICKS", ()):
                _rows.append({
                    "id": p["id"],
                    "items": _phrase_re(p["items"]),
                    "with": _phrase_re(p.get("with", ())),
                    "domain": _phrase_re(p.get("domain", ())),
                    "traits": frozenset(t if t in TRAITS else stem(normalize(t)) for t in p["traits"]),
                    "answers": p["answers"],
                })
    return _rows


def _level(row, named, strong, words, new):
    """How well a row's traits fit the ask: 0 a named trait, 1 a content word, 2 the generic
    best; None if they don't fit, or the ask brings new words the row does not lead on."""
    traits = row["traits"]
    if new and not traits & new:
        return None
    if traits & strong:
        return 0
    if traits & words:
        return 1
    if traits & named:
        return 2
    return None


def from_domain(named, words, new, asked):
    """The row whose `domain` the user's own recent messages name ("yoga", "dog breeds") and
    that leads on a named trait or a content word of the ask, for lists that did not name it."""
    strong = named - {"best"}
    best = None
    for order, row in enumerate(rows()):
        if row["domain"] is None or not row["domain"].search(asked):
            continue
        level = _level(row, named, strong, words, new)
        if level is None or level > 1:
            continue
        if best is None or (level, order) < best[0]:
            best = ((level, order), row)
    return best[1] if best else None


def from_picks(named, words, new, replies, talk):
    """The pick row that names an item of a recent reply and leads on what the ask wants: a
    named trait ("fastest"), else a content word of the ask ("summer", "wildlife"), else the
    generic best ("which one should I get?"); None if none does. When the ask brings words the
    conversation has not used, the row must lead on one of them. Earlier rows win ties within a
    reply, and the most recent reply wins over an older one. A row's `with` words (a sense
    guard: "butterfly" the stroke) must be in the recent turns."""
    strong = named - {"best"}
    best = None
    for rank, reply in enumerate(replies):
        for order, row in enumerate(rows()):
            level = _level(row, named, strong, words, new)
            if level is None:
                continue
            if row["with"] is not None and not row["with"].search(talk):
                continue
            if not row["items"].search(reply):
                continue
            key = (level, rank, order)
            if best is None or key < best[0]:
                best = (key, row)
    return best[1] if best else None


# ---------------------------------------------------------------- source 2: the reply itself

_SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9'\"(])")
_SPLIT = re.compile(r",\s+|;\s+|:\s+|\s+(?:and|or|while|whereas|but|plus)\s+")
_LEAD = re.compile(r"^.*\b(?:are|is|include|includes|including|has|have|like|such as)\s+", re.I)
_ARTICLE = re.compile(r"^(?:and|or|plus|then|also|with|the|a|an|some|your)\s+", re.I)
_QUAL = (r"(?:(?:usually|generally|often|typically|probably|easily|arguably|by far|still|also|widely|"
         r"considered|seen as|known as|thought of as|regarded as) )*")
_LEADS = re.compile(r"^%s(?:(?:the|by far the) \S|(?:best|most|least|easiest|simplest)\b)" % _QUAL, re.I)
# Another name in the description ("front crawl"): a short noun phrase, not a clause ("protects the
# rim", "for long distances") or a number.
_ALIAS = re.compile(r"^(?!(?:for|with|like|and|or|in|on|at|from|to|by|than|as|also|not|no)\b)"
                    r"(?![a-z]+s\b)[A-Za-z][\w'-]*(?: [\w'-]+){0,2}$")
_BAD_ITEM = re.compile(r"\b(?:you|your|it|they|them|this|that|there|we|i|which|who|if|when)\b", re.I)


def _mask(s):
    """`s` with text inside parentheses blanked, so splitting at commas skips descriptions."""
    out, depth = [], 0
    for ch in s:
        if ch == "(":
            depth += 1
            out.append(ch)
        elif ch == ")":
            depth = max(0, depth - 1)
            out.append(ch)
        else:
            out.append("\x00" if depth else ch)
    return "".join(out)


def _segments(s):
    """(start, end) spans of the list parts of a sentence, split outside parentheses."""
    spans, last = [], 0
    for m in _SPLIT.finditer(_mask(s)):
        spans.append((last, m.start()))
        last = m.end()
    spans.append((last, len(s)))
    return spans


def _clean_item(text):
    text = _LEAD.sub("", text.strip().rstrip(".,;:"))
    prev = None
    while prev != text:
        prev = text
        text = _ARTICLE.sub("", text).strip()
    if not text or len(text.split()) > 5 or _BAD_ITEM.search(text) or not re.search(r"[A-Za-z]", text):
        return ""
    return text


def _plural(item):
    last = item.split()[-1].lower()
    return " and " in item or " or " in item or (last.endswith("s") and not last.endswith(("ss", "us", "is", "ics")))


def _said(sentence, rx):
    """(item, alias, words that say it leads) for the list part of a sentence that says an item
    leads on a trait: ("freestyle", "front crawl", "the fastest") from "... are freestyle (front
    crawl, the fastest), ..."; None if no list part says it plainly."""
    # "Ticket to Ride and Codenames are the easiest to teach": the whole sentence names the items
    whole = re.match(r"^(?P<item>[^,;:()]+?)\s+(?:is|are)\s+(?P<said>%s(?:the|by far the) .*)$" % _QUAL,
                     sentence.strip(), re.I)
    if whole and rx.search(sentence, whole.start("said")):
        item = _clean_item(whole.group("item"))
        if item:
            return item, "", whole.group("said").strip()
    spans = _segments(sentence)
    for m in rx.finditer(sentence):
        for i, (a, b) in enumerate(spans):
            if not a <= m.start() < b:
                continue
            seg = sentence[a:b]
            at = m.start() - a
            open_ = seg.rfind("(", 0, at)
            close = seg.find(")", at)
            if open_ != -1 and close != -1 and ")" not in seg[open_:at]:
                # "freestyle (front crawl, the fastest)"
                item = _clean_item(seg[:open_])
                parts = [p.strip() for p in seg[open_ + 1:close].split(",")]
                said = next((p for p in parts if rx.search(p)), "")
                if not item or not _LEADS.match(said):
                    return None
                alias = [p for p in parts if p != said and _ALIAS.match(p) and not _BAD_ITEM.search(p)]
                return item, (alias[0] if len(alias) == 1 else ""), said
            # "Venice is the oldest", "the center is usually the tallest player"
            hit = re.match(r"^(?P<item>.+?)\s+(?:is|are)\s+(?P<said>%s(?:the|by far the) .*)$" % _QUAL, seg, re.I)
            if hit and hit.start("said") <= at:
                item = _clean_item(hit.group("item"))
                return (item, "", hit.group("said").strip()) if item else None
            # "Cannes, the most famous, ...": the part before names the item
            if re.match(r"^(?:the|by far the) ", seg, re.I) and at <= 12 and i > 0:
                pa, pb = spans[i - 1]
                item = _clean_item(sentence[pa:pb].split("(")[0])
                return (item, "", seg.strip()) if item else None
            return None
    return None


def from_reply(named, replies):
    """One sentence naming the item a recent reply says leads on a named trait, or None."""
    for trait in sorted(named, key=lambda k: (k == "best", k)):
        rx = _SAY_RE[trait]
        for reply in replies:
            for sentence in _SENT.split(reply):
                got = _said(sentence, rx)
                if got:
                    item, alias, said = got
                    head = "%s (%s)" % (cap(item), alias) if alias else cap(item)
                    return "%s %s %s." % (head, "are" if _plural(item) else "is", said.rstrip(".,;: "))
    return None


# ---------------------------------------------------------------- source 2b: the reply's purposes

# "BJJ and Krav Maga for self-defense", "karate and taekwondo are classic picks for kids", "poker
# or blackjack if you like betting games": a clause that says what its items are for.
_GOOD = (r"(?:(?:is|are)\s+(?:(?:usually|often|generally|especially|also|really|perfect|ideal|great|good|"
         r"best|better|handy|made|built|designed|meant|popular|classic|top|safe|lovely|fun|nice|wonderful|"
         r"excellent|brilliant|suited|suitable|well|the|a|an|go[\s-]to|picks?|choices?|bets?|fits?|"
         r"options?|places?|ways?)\s+)*)?")
_HOW = (r"for|if you|when you|suits?|holds?|works? (?:best |well )?(?:for|with)|pairs? (?:best |well )?with|"
        r"goes (?:best |well )?with|go (?:best |well )?with")
_FOR_CLAUSE = re.compile(r"^(?P<items>[^()]+?)\s+%s(?P<how>%s)\s+(?P<purpose>[^()]+?)"
                         r"(?:\s+(?:better|best|well|nicely))?$" % (_GOOD, _HOW), re.I)
# Plain words in an item's description that say it has an asked trait: "(waterproof and affordable)"
# for "which one is the cheapest?".
_BASE = {k: re.compile(r"\b(?:%s)\b" % v, re.I) for k, v in (
    ("cheapest", r"cheap|cheaper|affordable|budget|inexpensive|low[\s-]cost|free"),
    ("easiest", r"easy|easier|simple|beginners?|gentle|gentlest|forgiving"),
    ("healthiest", r"healthy|healthier|nutritious|low[\s-]sugar|no added sugar|high[\s-]fiber|high[\s-]protein"),
    ("fastest", r"fast|quick|speedy"),
    ("popular", r"popular|common|classic|best[\s-]known|famous|iconic|best[\s-]selling"),
    ("durable", r"durable|tough|sturdy|hard[\s-]wearing|long[\s-]lasting|scratch[\s-]resistant"),
    ("comfortable", r"comfortable|comfy|cushioned"),
    ("safest", r"safe|safer"))}
_CLAUSE = re.compile(r"^(?P<items>[^()]+?)\s+%s(?P<how>for|if you|when you)\s+(?P<purpose>[^()]+)$" % _GOOD,
                         re.I)
_CLAUSE = re.compile(r";\s+|,\s+(?:and\s+|while\s+|but\s+|or\s+)?")


def list_items(sentence):
    """The items of a sentence that lists three or more ("The main types are hardwood, laminate,
    tile and carpet." -> ["hardwood", "laminate", "tile", "carpet"]), else []. A list needs two
    commas outside parentheses, so a how-to clause with an "and" is not one."""
    if _mask(sentence).count(", ") < 2:
        return []
    items = [_clean_item(sentence[a:b].split("(")[0]) for a, b in _segments(sentence)]
    items = [i for i in items if i and len(i.split()) <= 4]
    return items if len(items) >= 3 else []


def is_list(reply):
    """Whether a reply lists options: one of its sentences names three or more."""
    return any(list_items(s) for s in _SENT.split(reply or ""))


def from_purpose(named_traits, words, cats, replies):
    """The items a recent reply gave for the purpose the ask names, in the reply's own words:
    "Which one is best for self-defense?" after "... BJJ and Krav Maga for self-defense, ..." ->
    "For self-defense, I'd go with BJJ and Krav Maga."; "Which one is waterproof?" after
    "luxury vinyl plank (waterproof and affordable), ..." -> "I'd go with luxury vinyl plank
    (waterproof and affordable)." `cats` are the list's own words (the ask for it), which every
    item shares, so they can't pick. None unless one clause or description fits best."""
    want = {w for w in words - cats if len(w) > 3}
    base = [_BASE[t] for t in named_traits if t in _BASE]
    if not want and not base:
        return None
    best = None
    for rank, reply in enumerate(replies):
        sentences = _SENT.split(reply)
        named, lower = set(), set()
        for s in sentences:
            for item in list_items(s):
                named |= _stems(normalize(item))
                lower |= {w for w in item.split() if w.islower()}
        named -= cats
        if not named:
            continue
        for s in sentences:
            masked = _mask(s)
            found = []
            for a, b in _segments(s):     # "laminate (cheap, scratch-resistant)"
                seg = s[a:b]
                open_, close = seg.find("("), seg.rfind(")")
                if 0 < open_ < close:
                    desc = seg[open_ + 1:close]
                    got = len(want & _stems(normalize(desc))) + sum(1 for rx in base if rx.search(desc))
                    item = _clean_item(seg[:open_])
                    if got and item:
                        found.append((got, "I'd go with %s (%s)." % (item, desc.strip())))
            start = 0
            for m in list(_CLAUSE.finditer(masked)) + [None]:
                end = m.start() if m else len(s)
                clause = s[start:end].strip().rstrip(".!")
                start = m.end() if m else len(s)
                hit = _FOR_CLAUSE.match(clause)
                if not hit:
                    continue
                got = want & _stems(normalize(hit.group("purpose")))
                item = _clean_item(hit.group("items"))
                if item and item.split()[0].lower() in lower:
                    item = item[0].lower() + item[1:]    # "Boxing and Muay Thai" opened a sentence
                if got and item and _stems(normalize(item)) & named:
                    how, purpose = hit.group("how").lower(), hit.group("purpose").strip()
                    if how.startswith(("if", "when")):
                        text = "%s %s, I'd go with %s." % (cap(how), purpose, item)
                    else:
                        text = "For %s, I'd go with %s." % (purpose, item)
                    found.append((len(got), text))
            if not found:
                continue
            top = max(n for n, _ in found)
            texts = [t for n, t in found if n == top]
            if len(set(texts)) == 1:
                key = (-top, rank)
                if best is None or key < best[0]:
                    best = (key, texts[0])
    return best[1] if best else None


def from_lead(named, replies):
    """The first item of a list whose lead says the whole list leads on the asked trait: "The
    most popular music genres are pop, hip-hop and rap, rock, ..." -> "Pop is the most popular of
    those."; "Some of the healthiest fruits are berries, ..." -> "Berries are the healthiest of
    those." Only the first list of each reply counts."""
    for trait in sorted(named - {"best"}):
        rx = _SAY_RE[trait]
        for reply in replies:
            for sentence in _SENT.split(reply):
                items = list_items(sentence)
                if not items:
                    continue
                hit = re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(items[0]), sentence)
                m = rx.search(sentence[:hit.start()]) if hit else None
                if m:
                    item = items[0]
                    return "%s %s the %s of those." % (cap(item), "are" if _plural(item) else "is",
                                                       m.group(0).lower())
                break
    return None


# ---------------------------------------------------------------- source 3: the LISTS pick line

_list_picks = {}
_PREFIX = 48   # characters of a list answer that identify it at the start of a reply


def list_picks():
    """{start of a LISTS answer: that row's pick line}, for the rows that have one."""
    if not _list_picks:
        from . import examples
        for row in examples.MODULE.rows():
            if row.pick:
                for ans in row.answers:
                    if isinstance(ans, str) and len(ans) >= _PREFIX:
                        _list_picks[ans[:_PREFIX]] = row.pick
        _list_picks.setdefault("", "")
    return _list_picks


def _fits(text, named, words):
    """Whether a sentence answers the ask: it says the item leads on a named trait ("the
    fastest"), or, for a bare "which should I get?", recommends one, or names a purpose word."""
    strong = named - {"best"}
    if strong:
        return any(_SAY_RE[t].search(text) for t in strong)
    if words:
        return bool(words & _stems(normalize(text)))
    return bool(_RECOMMENDS.search(text) or _SAY_RE["best"].search(text))


_RECOMMENDS = re.compile(r"\b(?:best|better|recommend|go with|start with|top pick|ideal|safest bet|"
                         r"good (?:choice|pick|option|bet)|great (?:choice|pick|option|bet)|"
                         r"most popular|all[\s-]rounder|suits most)\b", re.I)


def from_list_pick(named, words, replies):
    """The pick line of the LISTS row a recent reply came from, when it answers the ask and the
    reply has not said it already ("A French door model is the most popular all-rounder")."""
    table = list_picks()
    bare = not (named - {"best"}) and not words   # "which one should I get?": the line is the answer
    for reply in replies:
        line = table.get(reply[:_PREFIX])
        if line and line not in reply and (bare or _fits(line, named, words)):
            return line
    return None


# ---------------------------------------------------------------- source 4: the bot, asked again

_RELAY_BUSY = []
# Answers that are not a pick: lists, fallbacks, the follow-up layers themselves.
_NO_RELAY = frozenset(("examples", "fallback", "core.fallback", "conversation", "generic", "pick_one",
                       "relayed_ask", "restate", "conv_about"))
_MIN_RELAY = 0.45
_WHICH_ONE = re.compile(r"\bwhich (?:one|ones)(?: of (?:them|those|these))?\b|\bwhich of (?:them|those|these)\b")
_WHICH_IS = re.compile(r"\bwhich (?=(?:%s)\b)" % _VERBS)
_SWITCH = re.compile(r"\b(?:what|how) about\b")
# Words of the ask for the list that name no category ("are there any big film festivals?").
_CAT_STOP = frozenset("""
    main different good great popular common top famous favorite favourite type kind sort option
    big new few nice cool interesting coming happening year know wondering curious name list tell
    some any thing way main basic key major
""".split())


def _category(user, reply):
    """The list's category in the user's words: the words of the message that asked for the
    list that the reply used too, at most three ("Are there any big film festivals coming up?"
    + "Yes, the big film festivals come around every year: ..." -> "film festivals")."""
    said = _stems(normalize(reply))
    out = []
    for w in _WORD.findall(normalize(user)):
        s = stem(w)
        if (s in said and len(w) > 2 and not w.isdigit() and not _is_stop(w) and s not in _CAT_STOP
                and s not in _TRAIT_WORDS and w not in out):
            out.append(w)
    return " ".join(out[-3:])


def _relay_text(text, cat):
    """The ask with the category in place of "which one": "which one is the fastest ?" ->
    "which swimming strokes is the fastest ?"; None if the ask has no such slot."""
    if _WHICH_ONE.search(text):
        return _WHICH_ONE.sub("which " + cat, text, count=1)
    m = _WHICH_NOUN.search(text)
    if m:
        if stem(m.group(1)) in _PICK_NOUNS:
            return text[:m.start(1)] + cat + text[m.end(1):]
        missing = " ".join(w for w in cat.split() if stem(w) not in _stems(text))
        return text[:m.start(1)] + (missing + " " if missing else "") + text[m.start(1):]
    m = _WHICH_IS.search(text)
    if m:
        return text[:m.end()] + cat + " " + text[m.end():]
    m = _WHAT_ONE.search(text)
    if m:
        return text[:m.start()] + re.sub(r"\b(?:one|ones|option|options|choice|choices|pick)\b$", cat,
                                         m.group(0)) + text[m.end():]
    return None


def _first_sentence(text):
    return _SENT.split(text.strip(), 1)[0]


def from_relay(turn, ctx, named, words):
    """Another module's answer to the ask with the list's category filled in, when its first
    sentence names an item of the last reply that the asks did not, and says it leads on the
    asked trait. "Which one is the fastest?" after the swimming strokes is asked again as "which
    swimming strokes is the fastest?", and the swimming answer ("Freestyle, or front crawl, is
    the fastest stroke") names freestyle from the list."""
    user, reply = ctx.history[-1]
    if not reply or _SWITCH.search(turn.text):
        return None
    if not named and not (_WHICH_ONE.search(turn.text) or _WHAT_ONE.search(turn.text)):
        return None   # "which countries does it flow through?" asks for facts, not a pick
    cat = _category(user or "", reply)
    text = _relay_text(turn.text, cat) if cat else None
    if not text or text == turn.text:
        return None
    store = ctx.memory.setdefault("_pick_one", {})
    key = (len(ctx.history), text)
    if key in store:
        return store[key]
    asked = _stems(normalize(user or "")) | _stems(turn.text)
    items = {w for w in _stems(normalize(reply)) - asked
             if len(w) > 3 and not _is_stop(w) and w not in _TRAIT_WORDS}
    starts = {r[:60] for _, r in ctx.history if r}
    found = None
    _RELAY_BUSY.append(1)
    followup._busy.append(1)
    try:
        ranked = followup.rank(make_turn(text), Context(ctx.seed, ctx.memory, ctx.history), "pick_one")
    finally:
        followup._busy.pop()
        _RELAY_BUSY.pop()
    tried = 0
    for c in ranked:
        if c.score < _MIN_RELAY or tried == 3:
            break
        if c.module in _NO_RELAY or c.text[:60] in starts:
            continue
        tried += 1
        first = _first_sentence(c.text)
        if items & _stems(normalize(first)) and _fits(first, named, words):
            found = c.text
            break
    store[key] = found
    return found


# ---------------------------------------------------------------- the reply this turn gets anyway

# Replies that do not pick: none, fallbacks (topic tips included), lists, generic topic replies.
_WEAK = frozenset(("fallback", "core.fallback", "generic", "examples"))
_STRONG = 0.5   # a plain answer at this score or more is specific enough to keep


def plain_is_weak(turn, ctx):
    """Whether the reply this turn gets without this module is weak: none, a fallback, a list, a
    generic topic reply, a match under 0.5, or the follow-up layer's guess from the earlier
    messages because the plain best ignored the talk (the tallest NBA players for "which one is
    usually the tallest?" after the positions). Worked out once per turn, with this module busy.
    Only a weak reply gives way to the sources after the rows about a named item: a pick line or
    relayed answer that displaced a specific answer lost on the hidden conversations (#982)."""
    store = ctx.memory.setdefault("_pick_one_plain", {})
    key = (len(ctx.history), turn.text)
    if key not in store:
        _RELAY_BUSY.append(1)
        try:
            best, guess = followup.choose(turn, Context(ctx.seed, ctx.memory, ctx.history), "conversation")
        finally:
            _RELAY_BUSY.pop()
        store[key] = best is None or guess or best.module in _WEAK or best.score < _STRONG
    return store[key]


# ---------------------------------------------------------------- the module

_WHICH = re.compile(r"\bwhich\b|\bones?\b")


class PickOne(object):
    name = "pick_one"
    keywords = ("which", "one", "ones", "what", "where", "any", "do", "would", "is", "are", "was", "were")
    priority = 1

    def warm(self):
        rows()
        list_picks()

    def propose(self, turn, ctx):
        if not ctx.history or not turn.question or _RELAY_BUSY:
            return []
        text = turn.text
        which = bool(_WHICH.search(text))
        if not which and not _RECO.search(text) and not _CONFIRM.search(text):
            return []
        recent = _recent_words(ctx.history)
        if which and is_pick(text, recent):
            loose = False
        elif is_reco(text, ctx.history[-1][1]):
            loose = True    # no "which": every source waits for a weak plain reply
        else:
            return self._confirm(turn, ctx, recent)
        named, words = wanted(text)
        if not named and not words:
            return []
        new = words - recent
        replies = [r for _, r in reversed(ctx.history[-LOOK_BACK:]) if r]
        said = {r for _, r in ctx.history}
        talk = normalize(" ".join((u or "") + " " + (r or "") for u, r in ctx.history[-LOOK_BACK:]))
        found = None
        row = from_picks(named, words, new, [normalize(r) for r in replies], talk)
        if row is not None:
            reply = pick(ctx.rng, row["answers"])
            if reply not in said:
                found = (reply, SCORE_PICK, loose)
        if found is None:
            for reply, score in self._others(turn, ctx, named, words, new, replies):
                if reply and reply not in said:
                    found = (reply, score, True)
                    break
        if found is None or (found[2] and not plain_is_weak(turn, ctx)):
            return []
        return [Candidate(found[0], found[1], self.name, "")]

    def _others(self, turn, ctx, named, words, new, replies):
        """The sources after the rows about a named item, best first; each runs only when the
        ones before it found nothing."""
        if not new:
            yield from_list_pick(named, words, replies), SCORE_LIST
        if named and not new:
            yield from_reply(named, replies), SCORE_SAID
            yield from_lead(named, replies), SCORE_SAID
        if words or named & set(_BASE):
            cats = _stems(normalize(" ".join(u or "" for u, _ in ctx.history[-LOOK_BACK:])))
            yield from_purpose(named, words, cats, replies), SCORE_SAID
        yield from_relay(turn, ctx, named, words), SCORE_RELAY
        asked = normalize(" ".join(u or "" for u, _ in ctx.history[-LOOK_BACK:]))
        row = from_domain(named, words, new, asked)
        if row is not None:
            yield pick(ctx.rng, row["answers"]), SCORE_DOMAIN

    def _confirm(self, turn, ctx, recent):
        """"Is the front crawl the most popular stroke?" after the strokes: "Yes." and the row or
        the reply's own words, when they say that item leads on the trait. A different leader is
        left to the other modules."""
        m = _CONFIRM.search(turn.text)
        if not m:
            return []
        named, words = wanted("the " + m.group("rest"))
        named.discard("best")
        item = {w for w in _stems(m.group("item")) if not _is_stop(w)}
        if not named or not item or words - recent:
            return []
        replies = [r for _, r in reversed(ctx.history[-LOOK_BACK:]) if r]
        talk = normalize(" ".join((u or "") + " " + (r or "") for u, r in ctx.history[-LOOK_BACK:]))
        text, check = None, False
        row = from_picks(named, set(), set(), [normalize(r) for r in replies], talk)
        if row is not None and row["items"].search(m.group("item")):
            text = pick(ctx.rng, row["answers"])
        else:
            line = from_reply(named, replies)
            head = re.split(r" (?:is|are) ", line or "", 1)[0]
            if line and item <= _stems(normalize(head)):
                text, check = line, True
        if not text or text in {r for _, r in ctx.history} or (check and not plain_is_weak(turn, ctx)):
            return []
        return [Candidate("Yes. " + text, SCORE_SAID, self.name, "")]


MODULE = PickOne()
