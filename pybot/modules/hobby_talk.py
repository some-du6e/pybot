"""Creative hobbies: the bot's take on a hobby, hobbies that build on what the user already
likes, starter answers for crafts, and keeping a collection in order.

    "I'm looking for a new hobby, something creative. What do you think about pottery?"
    "I'm thinking of taking up knitting. Would it be a good hobby?"         -> take
    "I'm looking for a new hobby. I've always liked music, so maybe something related."
    "What are some good hobbies for people who like gardening?"           -> builds_on
    "I'm interested in candle making. What do I need to get started?"     -> supplies
    "I'm into calligraphy. Is it hard to learn?"                          -> hard
    "I'm a stamp collector. How should I keep my stamps organized?"       -> store

Rows are data in pybot/knowledge/hobbies/ (any file there may define HOBBIES, INTERESTS or
COLLECTIONS; formats in that folder's __init__.py). Names are whole-word phrases of the
normalized text. A row's `loose` names ("cooking", "writing", "painting") only count when the
message is about hobbies ("hobby", "creative", "free time"...), so "What do you think about
cooking for a crowd?" or "I'm writing a cover letter" stay with their own areas.

Each intent answers only the ask it recognizes and returns nothing otherwise: definitions
("what is macrame") go to the glossary, "X or Y" to compare, "popular X" to examples and the
popular module, and local or live asks to the live module.
"""

import re

from ..core import registry
from ..core.types import Candidate
from . import follow_up

SCORE_TAKE = 0.72     # the bot's take on the hobby the ask names: over topical knowledge and list
                      # answers (0.45 to 0.67), level with exact definitions (glossary 0.72+)
SCORE_ASPECT = 0.68   # a starter cell for the craft and the facet asked (supplies, first project...)
SCORE_BUILDS = 0.66   # hobbies that build on what the user likes, over the generic creative list (0.54-0.64)
SCORE_STORE = 0.66    # keeping a named collection in order, over the display tip of the fallback
SCORE_KINDS = 0.66    # creative hobbies for a stated need (relaxing, cheap, at home), over the generic list

ASPECTS = ("supplies", "first", "hard", "cost", "start")

# The message is about taking up a hobby: a loose name counts only with one of these.
_HOBBY = re.compile(r"\b(?:hobby|hobbies|pastimes?|creative|creatively|crafts?|crafty|crafting|free time|"
                    r"spare time|downtime|something new|new activity|new skill|take up|taking up|took up|"
                    r"get into|getting into|pick up|picking up|for fun|as a beginner|beginners?)\b")
_CREATIVE = re.compile(r"\b(?:creative|creatively|artistic|artsy|crafty|crafts?|crafting)\b")
# Work, school and money contexts: a take on the hobby would miss the point.
_NOT_HOBBY = re.compile(r"\b(?:career|careers|job|jobs|degree|major|business|for a living|professional\w*|"
                        r"side hustle|salary|income|homework|assignment|essay|resume|cover letter|wedding)\b")

_PRONOUN = frozenset(("", "it", "this", "that", "they", "these", "those", "one", "doing it", "doing that",
                      "trying it", "that idea", "the idea", "this idea"))

# The bot's take. Each branch captures what the ask is about; a pronoun points back at the context.
# Yes/no branches are anchored at the start of the ask and must end on the verdict word or a fit
# ("a good hobby", "fun for a beginner"): "Is drawing good for kids?" or "What instrument should I
# learn?" are other questions.
_ADJ = (r"(?:really |very |pretty |actually |a )?(?:good|great|fun|nice|worthwhile|rewarding|enjoyable|interesting|"
        r"cool|wise|smart|decent|relaxing|creative|fulfilling|therapeutic|calming)")
_FIT = (r"(?: (?:hobby|idea|choice|option|one|pick|fit|activity|pastime|start|thing|"
        r"way to (?:relax|unwind|spend (?:my |your )?(?:free |spare )?time|be creative|meet people|start)|"
        r"place to start))?(?: to (?:try|learn|start|pick up|take up|get into|do))?"
        r"(?: for (?:me|a beginner|beginners|someone like me|adults|a newbie|a complete beginner))?")
_LEAD = r"^(?:and |so |but |also |then )?"
_TAKE = re.compile(
    r"\bwhat do you (?:think|reckon|feel) (?:about|of) (?P<a>.*)|\bwhat do you think\b(?P<a2>)"
    r"|" + _LEAD + r"(?:how|what) about (?P<b>.*)"
    r"|\b(?:any )?thoughts (?:on|about) (?P<c>.*)|^(?:any )?thoughts ?\?(?P<c2>)"
    r"|\byour (?:opinion|thoughts|take|view|views) (?:on|of|about) (?P<d>.*)"
    r"|\bhow do you feel about (?P<e>.*)"
    r"|" + _LEAD + r"should i (?:try|take up|get into|start|learn|pick up|go for|give) (?P<f>.*)"
    r"|" + _LEAD + r"(?:do|would) you (?:recommend|suggest) (?P<g>.*)"
    r"|" + _LEAD + r"do you (?:like|enjoy|love) (?P<h>.*)"
    r"|\bwhat (?:are|is) (?:the |some )?(?:benefits?|advantages?|pros|good things|appeal) (?:of|about|to) (?P<i>.*)"
    r"|" + _LEAD + r"(?:is|would|could|will) (?P<j>[a-z0-9 ]+?) (?:be )?(?:a |an )?" + _ADJ + _FIT + r" ?\?? ?$"
    r"|" + _LEAD + r"(?:is|would) (?P<k>[a-z0-9 ]+?) (?:be )?(?:worth (?:it|trying|learning|doing|a try|a shot|"
    r"getting into|picking up|taking up)|right for me|for me|a good fit)\b"
    r"|^(?:do you think|would you say) (?:that )?(?P<l>[a-z0-9 ]+?) (?:is|would be|could be|will be|are|might be) "
    r"(?:a |an )?" + _ADJ + _FIT + r" ?\?? ?$")
_TAKE_GROUPS = ("a", "a2", "b", "c", "c2", "d", "e", "f", "g", "h", "i", "j", "k", "l")
_YES_GROUPS = frozenset(("f", "j", "k", "l"))   # yes/no asks: the take opens with "Yes,"

# Facets of a craft, tried in order: "What do I need to get started?" is a supplies ask.
_ASPECT = (
    ("supplies", re.compile(
        r"\b(?:what|which) (?:\w+ ){0,3}?(?:supplies|materials|tools|equipment|gear|stuff|things|kit|kits|items|"
        r"essentials|basics)\b(?! (?:to|should i) (?:make|knit|crochet|sew|paint|draw|build|carve|stitch))"
        r"|\bwhat (?:do|would|will|should|does) (?:i|you|we|one|a beginner|beginners) (?:really |actually )?"
        r"(?:need|have to buy|need to buy|need to get|buy|get)\b(?! (?:to )?(?:make|knit|crochet|sew|paint|draw)\b)"
        r"|\b(?:supplies|materials|tools|equipment|gear|starter kit|kit) (?:do i need|i need|for (?:a )?beginners?|"
        r"to (?:get started|start|begin))\b"
        r"|\bdo i (?:really )?need (?:a |an |any |special |expensive |my own |to buy (?:a |an )?)?\w+(?: \w+)?"
        r"(?: to (?:start|begin|get started))? \?$"
        r"|\bneed to (?:buy|get) to (?:start|begin|get started)\b|\bshopping list\b")),
    ("first", re.compile(
        r"\b(?:first|beginner|beginners|easy|easiest|simple|starter|good|fun|quick) (?:\w+ )?(?:projects?|patterns?|"
        r"models?|pieces?|designs?)\b"
        r"|\b(?:projects?|patterns?|things) (?:for|to try as) (?:a |an )?(?:beginners?|novices?|newbies?)\b"
        r"|\bwhat (?:should|can|could) (?:i|a beginner) (?:make|knit|crochet|sew|paint|draw|build|carve|stitch|"
        r"fold|bake|write|try making)(?: first| as a beginner| to start| to begin)?\b"
        r"|\bwhat (?:to|should i) (?:make|knit|crochet|sew|paint|draw|build|carve|stitch|fold) first\b")),
    ("hard", re.compile(
        r"\b(?:is|are) (?!there )(?:it|they|that|this|[a-z]+(?: [a-z]+)?) (?:really |very |too |that |so |actually |"
        r"generally )?(?:hard|difficult|easy|tricky|complicated|challenging)(?: to (?:learn|pick up|get into|"
        r"start|master|do|get the hang of))?\b(?! than)"
        r"|\bhow (?:hard|difficult|easy|tricky) (?:is|are|would it be)\b"
        r"|\b(?:hard|difficult|easy) (?:is it )?to (?:learn|pick up|get into|master)\b(?!.* than)"
        r"|\blearning curve\b|\bcan anyone (?:learn|do)\b")),
    ("cost", re.compile(
        r"\b(?:is|are) (?!there )(?:it|they|that|this|[a-z]+(?: [a-z]+)?) (?:an |a )?(?:really |very |too )?"
        r"(?:expensive|costly|pricey|cheap)\b"
        r"|\bhow much (?:does|do|will|would|did) (?:it|that|this|[a-z]+(?: [a-z]+)?) (?:usually |typically )?cost\b"
        r"|\bhow much (?:money )?(?:do|would|will|should) i (?:need|spend|have to spend|expect to spend)\b"
        r"|\b(?:an )?expensive hobby\b|\bon a budget\b|\bstartup cost\w*|\bcost to (?:start|get started|begin)\b")),
    ("start", re.compile(
        r"\bhow (?:do|can|should|would|could|does) (?:i|you|one|a beginner|beginners?|someone) (?:even )?"
        r"(?:get started|start|begin|learn|get into|pick up|take up|try|get going)\b"
        r"|\bwhere (?:do|should|can|could|would) (?:i|you|a beginner|beginners|one) (?:even )?(?:start|begin|learn)\b"
        r"|\bhow to (?:get started|start|begin|learn|get into)\b|\b(?:getting|get) started\b"
        r"|\b(?:tips|advice|pointers|suggestions|recommendations) (?:for|on) (?:a |an )?(?:complete |total |absolute )?"
        r"(?:beginners?|newbies?|novices?|someone (?:new|starting|just starting)|getting started|starting out|"
        r"starting|first timers?)\b"
        r"|\bbeginner (?:tips|advice)\b|\bfirst steps?\b|\bwhat should i know\b|\bbest way to (?:start|begin|learn)\b"
        r"|^(?:do you have )?any (?:tips|advice|pointers)\b|^(?:what are )?some tips\b")),
)

# A liking clause: "I've always loved music", "I'm really into fashion", "people who like gardening".
_LIKES = re.compile(
    r"\b(?:i|we)(?: (?:really|also|just|always|do|still|absolutely|totally|genuinely|truly|especially|have|"
    r"have always|have really|have also|kind of|sort of|mostly))* (?:like|liked|love|loved|enjoy|enjoyed|adore|"
    r"adored|am (?:really |also |very |quite |pretty |kind of |a bit )?(?:into|passionate about|keen on|fond of|"
    r"good at|drawn to|obsessed with|a (?:big |huge )?fan of)|have (?:a |an )?(?:passion|love|interest) (?:for|in))"
    r"\b(?P<rest>.*)"
    r"|\b(?:people|someone|somebody|those|a person|anyone|folks|me) (?:who|that) (?:like|likes|love|loves|"
    r"enjoy|enjoys|is into|are into|am into|is interested in|are interested in|is passionate about)\b(?P<rest2>.*)"
    r"|\b(?:related to|involving|that involves?|something with|connected to|to do with|combines?) (?P<rest3>.*)")
# What a generic ask for hobby ideas may say besides the interest itself.
_GENERIC = frozenset("""
    ? a about activities activity also am an and any anything are as be can could creative creatively do else
    few for fun give good great have hobbies hobby i idea ideas in interesting is it just kind kinds like
    looking maybe me might more my new of on one ones option options or other people person perhaps please
    recommend recommendation recommendations related similar so some someone something somebody sort that the
    there these thing things this those think to try type types want what which who would you your with folks
    anyone combine combines involving involves enjoy enjoys love loves likes suggest suggestion suggestions
    could pick hobbie pastime pastimes outlet outlets get into take up out check consider fit suit suits
    possibly well too them their its should start choose not no very really
""".split())

# Keeping a collection in order. Display asks stay with the topic fallback's display tip, and
# collecting data, rainwater, debts or donations is not a hobby collection.
_COLLECTION = re.compile(r"\b(?:collector|collectors|collectibles?|collectables?|philatel\w*|numismat\w*|"
                         r"collections?|collecting|i collect)\b")
_NOT_COLLECTION = re.compile(r"\b(?:data|rain ?water|garbage|trash|waste|recycling|debts?|tax|taxes|fees?|"
                             r"payments?|donations?|samples?|evidence|feedback|information|info|points|rewards|"
                             r"miles|museum|library|bills?|rent)\b")
_STORE = re.compile(r"\b(?:organi[sz]\w*|stor(?:e|es|ed|ing|age)|keep(?:ing)? (?:\w+ ){0,3}?(?:organi[sz]ed|safe|"
                    r"in (?:good |great |mint |top )?(?:condition|shape|order)|tidy|neat|track|protected|clean|"
                    r"from)|protect\w*|preserv\w*|sort(?:ing)?|catalog\w*|inventory|track of|arrang\w*|clutter\w*|"
                    r"messy|mess|condition|clean(?:ing)?)\b")
_DISPLAY = re.compile(r"\b(?:display\w*|show (?:it|them|off)|showcas\w*|exhibit\w*|hang|frame|framing)\b")
# A choice between things ("knitting or crochet?") is the compare module's.
_CHOICE = re.compile(r"\b(?:or|than|versus|vs|instead of|compared to|compared with|difference)\b")


def _open_ask(focus, skip):
    """True when the ask clause only asks for ideas, or states the need for a hobby, so a reply built
    from the rest of the message answers it: "Any ideas?", "I'm searching for a new hobby, something
    creative." `skip` holds words the reply already covers (the interest or need itself)."""
    if "?" not in focus and _HOBBY.search(focus):
        return True
    return not [w for w in focus.split() if w not in _GENERIC and w not in skip]


def _phrase_rx(phrases):
    return re.compile(r"(?:^| )(?:" + "|".join(re.escape(p) for p in phrases) + r")(?= |$)") if phrases else None


class _Rows(object):
    """Rows of one table with every name in one alternation, longest first, so "creative writing"
    wins over "writing" at the same place."""

    def __init__(self, rows):
        self.rows = rows
        self.by_name = {}
        for row in rows:
            for n in row.get("names", ()):
                self.by_name.setdefault(n, (row, False))
            for n in row.get("loose", ()):
                self.by_name.setdefault(n, (row, True))
            row["_not"] = _phrase_rx(row.get("not", ()))
        names = sorted(self.by_name, key=lambda n: (-len(n), n))
        self.rx = re.compile(r"(?:^| )(" + "|".join(re.escape(n) for n in names) + r")(?= |$)")

    def first(self, text, hobby, whole):
        """The first row named in `text`: loose names need a hobby context, and a row's `not`
        phrases are checked on the whole message."""
        for m in self.rx.finditer(text):
            row, loose = self.by_name[m.group(1)]
            if loose and not hobby:
                continue
            if row["_not"] is not None and row["_not"].search(whole):
                continue
            return row
        return None


def _gather(attr):
    rows = []
    for mod in registry.data_modules("pybot.knowledge.hobbies"):
        rows.extend(getattr(mod, attr, ()))
    return rows


# Function words in multi-word names do not route: every name keeps a content word.
_STOP = frozenset("a an the to my your our of in on as with for and or at from up out own i me is it be".split())


def _words(rows):
    out = set()
    for row in rows:
        for n in list(row.get("names", ())) + list(row.get("loose", ())):
            out.update(w for w in n.split() if w not in _STOP)
    return out


def _yes(text):
    """ "Knitting is a great..." -> "Yes, knitting is a great..." (keeps "LEGO" as it is)."""
    head = text[:2]
    if len(head) == 2 and head[1].islower():
        text = text[0].lower() + text[1:]
    return "Yes, " + text


class HobbyTalk(object):
    name = "hobby_talk"
    priority = 0

    def __init__(self):
        self.hobbies = _Rows(_gather("HOBBIES"))
        self.interests = _Rows(_gather("INTERESTS"))
        self.collections = _Rows(_gather("COLLECTIONS"))
        self.kinds = _Rows(_gather("KINDS"))
        generic = [r for r in self.collections.rows if r.get("generic")]
        self.any_collection = generic[0] if generic else None
        # Likes and needs ("I love music", "something relaxing") count only in a hobby context, so
        # the context words route them; hobby and collection names route the other intents.
        self.keywords = frozenset(_words(self.hobbies.rows) | _words(self.collections.rows) | set("""
            hobby hobbies pastime pastimes creative creatively crafts craft crafty crafting artistic artsy free
            spare downtime skill activity beginner beginners fun collect collects collected collecting collection
            collections collector collectors collectible collectibles collectable collectables philately
        """.split()))

    def propose(self, turn, ctx):
        text = turn.text
        focus = (turn.focus or text).replace("?", " ?").strip()
        focus = " ".join(focus.split())
        hobby = _HOBBY.search(text) is not None
        others = " ".join(s for s in turn.sentences if s.replace("?", " ?").strip() != focus) or text
        for intent in (self._store, self._aspect, self._take, self._builds_on, self._kinds):
            found = intent(turn, ctx, focus, others, hobby)
            if found:
                return [found]
        return []

    def _row(self, table, focus, others, hobby, text):
        return table.first(focus, hobby, text) or table.first(others, hobby, text)

    def _aspect(self, turn, ctx, focus, others, hobby):
        for aspect, rx in _ASPECT:
            if rx.search(focus):
                row = self._row(self.hobbies, focus, others, hobby, turn.text)
                if row is None or not row.get(aspect):
                    return None
                ask = "" if aspect in ("hard", "cost") else row.get("ask", "")
                return Candidate(follow_up.close(turn, ctx, row[aspect], ask), SCORE_ASPECT, self.name,
                                 "hobby.%s.%s" % (row["id"], aspect))
        return None

    def _take(self, turn, ctx, focus, others, hobby):
        m = _TAKE.search(focus)
        if m is None or _NOT_HOBBY.search(turn.text) or _CHOICE.search(focus):
            return None
        group = next(g for g in _TAKE_GROUPS if m.group(g) is not None)
        about = m.group(group).replace("?", " ").strip()
        row = self.hobbies.first(focus, hobby, turn.text)
        if row is None:
            if about not in _PRONOUN and not about.startswith(("it ", "this ", "that ", "doing it", "trying it")):
                return None   # the ask names something that is not a hobby in the table
            row = self.hobbies.first(others, hobby, turn.text)
        if row is None or not row.get("take"):
            return None
        reply = _yes(row["take"]) if group in _YES_GROUPS else row["take"]
        return Candidate(follow_up.close(turn, ctx, reply, row.get("ask", "")), SCORE_TAKE, self.name,
                         "hobby.%s.take" % row["id"])

    def _builds_on(self, turn, ctx, focus, others, hobby):
        if not hobby or _NOT_HOBBY.search(turn.text):
            return None
        row = None
        for sentence in turn.sentences:
            m = _LIKES.search(sentence)
            if m is None:
                continue
            rest = m.group("rest") or m.group("rest2") or m.group("rest3") or ""
            row = self.interests.first(rest.replace("?", " ").strip(), True, turn.text)
            if row is not None:
                break
        if row is None:
            return None
        names = set()
        for n in list(row.get("names", ())) + list(row.get("loose", ())):
            names.update(n.split())
        if not _open_ask(focus, names) and _LIKES.search(focus) is None:
            return None   # a specific ask ("What instrument should I learn?") wants its own answer
        return Candidate(follow_up.close(turn, ctx, row["text"], row.get("ask", "")), SCORE_BUILDS, self.name,
                         "hobby.likes.%s" % row["id"])

    def _kinds(self, turn, ctx, focus, others, hobby):
        if not hobby or not _CREATIVE.search(turn.text) or _NOT_HOBBY.search(turn.text):
            return None
        row = self.kinds.first(turn.text, True, turn.text)
        if row is None:
            return None
        if not _open_ask(focus, set(w for n in row["names"] for w in n.split())):
            return None   # the ask wants something else ("What supplies do I need?")
        return Candidate(follow_up.close(turn, ctx, row["text"], ""), SCORE_KINDS, self.name,
                         "hobby.kinds.%s" % row["id"])

    def _store(self, turn, ctx, focus, others, hobby):
        if not _COLLECTION.search(turn.text) or _NOT_COLLECTION.search(turn.text) or not _STORE.search(turn.text):
            return None
        if _DISPLAY.search(focus) and not _STORE.search(focus):
            return None
        row = self.collections.first(turn.text, True, turn.text) or self.any_collection
        if row is None:
            return None
        return Candidate(follow_up.close(turn, ctx, row["store"], row.get("ask", "")), SCORE_STORE, self.name,
                         "hobby.collect.%s" % row["id"])


MODULE = HobbyTalk()
