"""What is the user asking? Split the message into sentences and clauses, find the ask, and
label it with a question type and a subject.

make_turn() calls parse() once per message and stores the result on the Turn:

    turn.sentences  normalized sentences, in order
    turn.focus      normalized text of the ask clause: "Back from the gym, any easy lunch
                    ideas?" -> "any easy lunch ideas ?"
    turn.qtype      the kind of ask, one of QTYPES
    turn.subject    what the ask is about, articles and filler stripped: "easy lunch".
                    A bare ask ("Do you have any tips?") takes the topic of its context.
    turn.topic      what the context clauses are about: "I'm planning a trip to Peru." ->
                    "trip to peru" ("" when there is no context)
    turn.asks       [(qtype, subject), ...] for every ask in the message, in order

The rules and examples are in docs/understanding.md; tests/test_asks.py is the spec.
Regexes are compiled at import, and a parse costs well under 0.2 ms.
"""

import re

from .normalize import normalize

QTYPES = ("definition", "used_for", "list", "comparison", "howto", "advice", "yesno", "why",
          "when", "quantity", "opinion", "explain", "fact", "request", "statement")

# --------------------------------------------------------------------------- splitting

_SENT_END = re.compile(r"([.!?\u2026]+)[\"'\u201d\u2019)\]]*(?=\s|$)|\n+")
_ABBREV = frozenset(("mr", "mrs", "ms", "dr", "st", "mt", "vs", "jr", "sr", "prof", "approx",
                     "e.g", "i.e", "a.m", "p.m", "u.s", "u.k", "fig", "dept", "inc", "ltd"))
_CHUNK = re.compile(r"\s*[,;:]+\s*|\s+[-\u2013\u2014]+\s+|\s*[()\[\]\u2014]+\s*")
# Inside one normalized chunk, a new clause starts at "and/but/so" + a new subject or ask.
_INNER = re.compile(
    r" (?=(?:and|but|so|or|plus|also) (?:"
    r"(?:i|we) (?:am|are|was|were|have|had|want|need|would|will|do|did|can|could|should|really"
    r"|also|just|still|always|never|think|thought|feel|like|love|hate|enjoy|know|wonder|plan"
    r"|keep|tried|try)\b"
    r"|(?:what|how|why|when|where|which|who|whose)\b"
    r"|(?:is|are|can|could|should|would|will|do|does|did|was|were) (?:i|it|there|we|you|they"
    r"|this|that|these|those|my|the|a|an)\b"
    r"|(?:any|do you|can you|could you|would you)\b"
    r"|my \w+ (?:is|keeps|has|will|seems|does|can not)\b"
    r"|(?:can not|could not|does not know|do not know|is not sure|not sure) ))")


def split_sentences(raw):
    """[(sentence, is_question)] in order. A '.' after an abbreviation or an initial does not
    end a sentence; a '?' anywhere in the closing punctuation makes it a question."""
    out = []
    start = 0
    for m in _SENT_END.finditer(raw):
        punct = m.group(1) or ""
        if punct == ".":
            k = j = m.start()
            while k > start and (raw[k - 1].isalnum() or raw[k - 1] == "."):
                k -= 1
            word = raw[k:j].lower()
            # "doesn't." and "it's." end a sentence: the letter after an apostrophe is not an initial.
            contraction = k > start and raw[k - 1] in "'’"
            if word in _ABBREV or (len(word) == 1 and word.isalpha() and word not in "ia" and not contraction):
                continue
        piece = raw[start:m.end()].strip()
        if piece:
            out.append((piece, "?" in punct))
        start = m.end()
    rest = raw[start:].strip()
    if rest:
        out.append((rest, False))
    return out


def _clauses(sentence):
    """Normalized clauses of one raw sentence, with '?' tokens dropped."""
    out = []
    for chunk in _CHUNK.split(sentence):
        t = normalize(chunk).replace("?", " ")
        t = " ".join(t.split())
        if t:
            out.extend(p for p in _INNER.split(t) if p)
    return out


# --------------------------------------------------------------------------- cleanup

_LEAD = re.compile(
    r"^(?:(?:so|and|but|also|or|well|ok|okay|oh|um|uh|hey|hi|hello|please|then|plus|anyway"
    r"|anyways|just|by the way|quick question|honestly|basically|actually|yeah|yes|alright"
    r"|hmm|now|lastly|finally|besides|additionally|in that case|if so|otherwise|again|first"
    r"|second|next"
    # "Got any tips?" is "any tips?" with the "have you" dropped.
    r"|got(?= any )) )+")
_TRAIL = re.compile(
    r"(?: (?:please|thanks|thank you|for me|for us|then|anyway|anyways|though|exactly|too"
    r"|as well|right now|now|these days|nowadays|today|tonight|tomorrow|this weekend"
    r"|next weekend|this week|next week|this month|next month|this year|next year"
    r"|this summer|this winter|this fall|this spring|this evening|this morning|lately"
    r"|recently|soon|in general|generally|at all|or not|by any chance|if any|if possible"
    r"|if you can|if you could|in school|at school|in class|for school|for class"
    r"|for the first time|again|currently|at the moment|anymore|any more|and stuff"
    r"|or something|or anything|etc|in mind|to me|to us|in detail|briefly|quickly|simply"
    r"|in simple terms|in plain english|in layman's terms|for a kid|for a child|for kids"
    r"|like i am five|like i am 5|instead|instead of that))+$")
_DROP = frozenset(("a", "an", "the", "my", "your", "our", "their", "some", "any", "usually", "typically",
                   "generally", "normally", "exactly", "actually", "really", "basically", ","))
_LEAD_WORDS = frozenset((
    "some", "any", "few", "several", "many", "much", "this", "that", "these", "those", "his",
    "her", "its", "i", "we", "you", "they", "it", "he", "she", "one", "there", "me", "us",
    "them", "people", "also", "just", "even", "still", "ever", "possibly", "maybe", "perhaps",
    "is", "are", "was", "were", "am", "be", "been", "being", "do", "does", "did", "can",
    "could", "will", "would", "should", "shall", "may", "might", "must", "has", "have", "had",
    "not", "to", "of", "about", "on", "for", "with", "regarding", "if", "whether", "kind",
    "sort", "couple", "bit", "little", "lot", "lots", "other", "and", "or", "but", "so"))
_TRAIL_WORDS = frozenset(("for", "of", "on", "in", "at", "to", "with", "about", "from", "by",
                          "into", "and", "or", "is", "are", "was", "were", "be", "do", "does",
                          "did", "can", "could", "should", "would", "will", "so", "like", "have",
                          "has", "had", "need", "needs", "get"))
# A relative clause about the asker ends a noun phrase: "rules i should follow" -> "rules".
_REL = re.compile(r" (?:that|which|where|who|so|i|we|you)(?: (?:i|we|you|they|people|kids|it))?"
                  r" (?:can|could|should|would|will|might|need|have|must|may|am|are|do|want"
                  r"|use|try|get|buy|make|follow|join)\b.*$")
_ADVICE_HEAD = re.compile(
    r"^(?:(?:some|any|a few|few|good|great|helpful|useful|quick|practical|general|other|more"
    r"|basic|simple|expert|your|best) )*(?:tips?|advice|suggestions?|ideas?|recommendations?"
    r"|pointers?|hints?|tricks?|guidance|thoughts|insights?|inspiration|input|help)"
    r"(?: (?:for|on|about|regarding|to|when|with|of|in|if|that|as to|on how to))?(?: |$)")
_ADVICE_TAIL = re.compile(r" (?:tips?|advice|suggestions?|ideas?|recommendations?|pointers?"
                          r"|inspiration|options?)$")
_ADVICE_NOUN_END = re.compile(r" (?:tips?|advice|suggestions?|ideas?|recommendations?|pointers?)$")
_LIST_HEAD = re.compile(
    r"^(?:(?:the|some|any|a few|few|several|different|various|main|major|popular|common|good"
    r"|great|best|top|famous|well known|best known|most popular|most common|key|important"
    r"|basic|\d+|two|three|four|five|six|seven|eight|nine|ten|other|cool|fun|interesting"
    r"|new|of) )*(?:(?:types|type|kinds|kind|sorts|sort|examples|example|varieties|variety"
    r"|forms|categories|styles|genres) of )?")
_LIST_TAIL = re.compile(r" (?:options|types|kinds|varieties|choices|examples|ones|available"
                        r"|out there|there are|are there|to choose from)$")
_GENERIC = frozenset((
    "", "it", "this", "that", "these", "those", "them", "they", "one", "ones", "some", "any",
    "something", "anything", "stuff", "things", "thing", "me", "us", "you", "i", "we",
    "there", "here", "more", "help", "advice", "tips", "ideas", "suggestions", "details",
    "info", "information", "recommendations", "start", "begin", "get started", "do", "work",
    "works", "happen", "form", "go", "mean", "wear", "pack", "bring", "eat", "drink", "buy",
    "get", "use", "choose", "pick", "try", "make", "cook", "say", "expect", "know", "prepare",
    "plan", "consider", "look for", "do next", "choose from", "focus on", "well", "better",
    "best", "good", "right", "best option", "best one", "right one", "best choice", "first",
    "next", "now", "focus", "do first", "do next", "keep in mind", "remember", "look out for",
    "watch out for", "avoid", "include", "method", "way", "option", "choice", "options",
    "store them", "store it", "fix it", "clean it", "use it", "use them", "visit", "travel",
    "buy one", "go there", "get there", "do it", "do this", "do that",
    "formed", "made", "done", "used", "see", "see there", "do there", "eat there", "works",
    "miss", "not miss", "skip", "doing wrong"))


def _clean(s):
    """Subject text: drop articles and possessives, leading function words and trailing filler."""
    if not s:
        return ""
    s = _TRAIL.sub("", " " + s.strip(" ,")).strip()
    words = [w for w in s.split() if w not in _DROP]
    while words and words[0] in _LEAD_WORDS:
        words.pop(0)
    while words and words[-1] in _TRAIL_WORDS:
        words.pop()
    return " ".join(words)


def _clean_list(s):
    s = _LIST_HEAD.sub("", s.strip() + " ").strip()
    s = _REL.sub("", " " + s).strip()
    return _clean(_LIST_TAIL.sub("", " " + s).strip())


_EVAL_LEAD = re.compile(r"^(?:(?:a|an|the|some|any|good|great|nice|decent|cool|best|better|top"
                        r"|really good|solid) )+")


def _clean_advice(s):
    s = _ADVICE_HEAD.sub("", s.strip() + " ").strip()
    s = _EVAL_LEAD.sub("", s + " ").strip()
    s = _REL.sub("", " " + s).strip()
    return _clean(_ADVICE_TAIL.sub("", " " + s).strip())


def _clean_pair(a, b):
    a, b = _clean(a), _clean(b)
    return a + " and " + b if a and b else a or b


_INNER_DROP = frozenset(("do", "does", "did", "is", "are", "was", "were", "am", "should", "can",
                         "could", "would", "will", "shall", "might", "must", "may", "i", "we",
                         "you", "it", "they", "he", "she", "there"))
_TAKE = re.compile(r"^(?:take|takes|took) (?:(?:me|us|you) )?(?:to|for) ")


def _clean_q(s):
    """Subject of a question-shaped ask ("how many legs does a spider have" -> "legs spider"):
    auxiliaries and pronouns go wherever they are."""
    s = _clean(" ".join(w for w in s.split() if w not in _INNER_DROP))
    return _clean(_TAKE.sub("", s))


# --------------------------------------------------------------------------- rules
# Each rule is (qtype, regex). Group "s" is the subject; "a"/"b" are the two sides of a
# comparison; "v" + "s2" is a verb phrase used when "s" is empty ("what should i wear").

_ADV_WORD = (r"(?:tips?|advice|suggestions?|ideas?|recommendations?|pointers?|hints?|tricks?"
             r"|guidance|thoughts|insights?|inspiration)")
_ASKER = r"(?:i|we|you|one|people|someone|somebody|anyone|a person|a beginner|beginners)"
_MODAL = r"(?:should|could|would|can|do|does|shall|must|might)"
_POLITE = r"(?:please |maybe |possibly |kindly |also |just |quickly )*"
_ABOUT = r"(?:about|on|regarding|of|for)"
_COMPARATIVE = (r"(?:better|worse|healthier|cheaper|safer|easier|harder|faster|slower|stronger"
                r"|weaker|bigger|smaller|larger|heavier|lighter|nicer|tastier|more \w+|less \w+)")
_ADVS = (r"(?:(?:just|also|really|still|kind of|sort of|a bit|a little|a little bit|always|so"
         r"|very|quite|pretty|super|totally|completely|honestly|genuinely|getting|currently) )*")
_EMBED_WH = r"(?= (?:what|how|why|when|where|which|who|whose|whom|if|whether)\b)"

# Comparisons can sit anywhere in the ask, so they are searched first.
_COMPARE = [re.compile(p) for p in (
    r"\b(?:difference|differences|distinction|similarities|similarity) (?:is |are )?between "
    r"(?P<a>.+?) and (?P<b>.+)",
    r"^(?:(?:what|which) is )?(?P<a>.+?) (?:vs|versus) (?P<b>.+)",
    r"\b(?:is|are|was|were) (?P<a>.+?) " + _COMPARATIVE + r" (?:than|compared to|compared with) "
    r"(?P<b>.+)",
    r"\bhow (?:is|are|does|do) (?P<a>.+?) (?:different|differ|compare) (?:from|than|to|with) "
    r"(?P<b>.+)",
    r"\b(?:compare|comparing|comparison (?:of|between)) (?P<a>.+?) (?:and|with|to|vs|versus) "
    r"(?P<b>.+)",
    r"\bwhat makes (?P<a>.+?) different (?:from|than) (?P<b>.+)",
    r"\b(?:which|what) (?:one )?(?:is|would be|are) (?:the )?(?:better|best|healthier|cheaper"
    r"|safer|easier|faster|more \w+)(?: (?:for|in|when|if) [^,]+)?(?: ,)?(?: between)? "
    r"(?P<a>[^,]+?) or (?P<b>.+)",
    r"^(?:(?:if|whether) (?:(?:i|we) (?:should|would|could|can)|to)|(?:should|would|could|do"
    r"|can) (?:i|we)) (?:(?:get|buy|choose|pick|go with|use|take|try|learn|play|watch|visit|go for"
    r"|start with|eat|drink|wear|book|rent|adopt|go to|have|make|cook|do) )?(?P<a>.+?) or "
    r"(?P<b>.+)",
    r"^(?:is it|would it be) (?:better|best|healthier|cheaper|smarter|wiser|easier) (?:to )?"
    r"(?P<a>.+?) or (?P<b>.+)",
    r"^(?:are|is) (?P<a>.+?) and (?P<b>.+?) the same(?: thing)?$",
    # "what's the main difference between them?": the two sides come from the context
    r"\b(?:the|a|any|main|key|big|biggest|real|major) (?:difference|differences)(?: (?:between"
    r"|among) (?:them|the two|both|these|those|the 2|the two of them))?$",
)]
# One to three words on each side. Spelled without an optional space inside the repeat, which
# let one long word split three ways and took cubic time ("a" * 3000 ran for minutes).
_BARE_OR = re.compile(r"^(?P<a>[a-z0-9']+(?: [a-z0-9']+){0,2}) or (?P<b>[a-z0-9']+(?: [a-z0-9']+){0,2} ?)$")

# "I was wondering ...", "do you know ...", "can you tell me ...": strip the frame and parse
# what follows (an embedded question, or "about X").
_EMBED = re.compile(
    r"^(?:"
    r"(?:i|we) (?:was|am|were|are|have been) " + _ADVS + r"(?:wondering|curious|unsure|not sure"
    r"|not certain|uncertain|not clear)"
    r"|(?:i|we) (?:just |also |really )?wonder(?:ed)?"
    r"|(?:not sure|unsure|no idea|not certain)"
    r"|(?:i|we) (?:do not|can not|did not|could not|really do not|still do not) (?:really "
    r"|quite |fully |exactly )?(?:know|remember|figure out|decide)"
    r"|(?:i|we) (?:have|had) no (?:idea|clue)"
    r"|(?:i|we) (?:want|need|would like|would love|wanted|needed|would really like|really want"
    r"|really need|am trying|was hoping|am hoping) to (?:know|learn|understand|find out"
    r"|figure out|ask)(?: more)?"
    r"|(?:i|we) (?:have|had|got) (?:a|one|another|a quick|a simple|a small) (?:question|query)"
    r"(?: for you)?"
    r"|(?:do|did|does) (?:you|anyone|anybody|someone|somebody) (?:happen to |even |actually )?"
    r"know(?= (?:what|how|why|when|where|which|who|whose|whom|if|whether|about|anything about"
    r"|much about|a lot about|more about)\b|$)"
    r"|(?:(?:can|could|would|will) (?:you|someone|anyone) )?" + _POLITE + r"(?:tell|show|teach"
    r"|explain to|remind) (?:me|us)" + _EMBED_WH +
    r"|(?:(?:can|could|would|will) (?:you|someone|anyone) )?" + _POLITE + r"(?:explain"
    r"|clarify|describe)" + _EMBED_WH +
    r"|(?:i|we) (?:do not|can not|did not|really do not|still do not) (?:really |quite |fully )?"
    r"(?:understand|get)" + _EMBED_WH +
    r"|(?:(?:he|she|they|my \w+|our \w+) )?(?:can not|could not|does not|do not|did not)"
    r" (?:really )?(?:decide|choose|figure out|work out|pick|know|tell|understand)" + _EMBED_WH +
    r"|(?:he|she|they|my \w+|our \w+) (?:is|are|was|were) (?:not sure|unsure|wondering"
    r"|curious|asking)" +
    r"|(?:any|some) (?:idea|ideas|clue)" + _EMBED_WH +
    r"|(?:(?:can|could) you )?help (?:me|us) (?:understand|figure out|decide|choose|work out)"
    + _EMBED_WH +
    r"|(?:i am|i was|we are) (?:asking|trying to figure out|trying to decide|trying to understand"
    r"|trying to work out|deciding|debating)" + _EMBED_WH +
    r")(?: |$)")
_CHOICE = re.compile(r"\b(?:decide|choose|pick|not sure|unsure)\b")
_EMBED_WEAK = re.compile(
    r"^(?:(?:i|we) (?:am|are|have been|was|were) " + _ADVS + r"confused(?: (?:about|by|with"
    r"|on))?"
    r"|(?:i|we) (?:am|are|have been|was|were) (?:having|experiencing) (?:(?:some|a lot of"
    r"|real|a little) )?(?:trouble|difficulty|difficulties|a hard time|a tough time|problems"
    r"|issues) (?:understanding|figuring out|grasping|deciding|knowing|choosing|remembering"
    r"|working out)"
    r"|(?:i|we) (?:do not|can not|did not|really do not|still do not) (?:really |quite |fully )?"
    r"(?:understand|get))(?: |$)")
_FRAME_ONLY = re.compile(r"^(?:i|we) (?:have|had|got) (?:a|one|another|a quick) question"
                         r"|^quick question$|^question$")
_ABOUT_LEAD = re.compile(r"^(?:about|of|on|regarding|as to|anything about|much about"
                         r"|more about|a bit about|a little about) ")

_BUCKETS = {}
_STRENGTH = {}


def _rules(words, rules, strength=2):
    compiled = [(q, re.compile(p)) for q, p in rules]
    for w in words.split():
        _BUCKETS.setdefault(w, []).extend(compiled)
    for _, rx in compiled:
        _STRENGTH[rx] = strength


_KIND_OF = r"(?:(?:kind|kinds|type|types|sort|sorts|brand|brands|style|styles) of )?"
_PARTICLE = r"(?: (?:on|for|to|up|out|about|with|into|at|in)\b)?"
_SUPERLATIVE = (r"(?:(?!(?:forest|interest|harvest|contest|request|guest|chest|west|test|quest"
                r"|nest|rest|pest|vest|protest|digest|honest|modest|earnest|midwest|everest"
                r"|best)\b)\w{2,}est|most|least|main|primary|first|last|second|third|next|only"
                r"|official|national|latest|average|typical|normal|usual|standard|famous"
                r"|best known|current|one of the \w+)")
_RELATIONAL = (r"(?:capital|name|names|color|colour|date|year|day|time|symbol|formula|chemical"
               r" symbol|scientific name|latin name|plural|opposite|synonym|antonym|answer|score"
               r"|result|record|chance|chances|odds|square root|sum|product|area|perimeter"
               r"|circumference|value|unit|state)")

_rules("what", [
    ("opinion", r"what (?:is|are|was|were) your (?:\w+ )?(?:favorite|favourite|opinion|take|view"
                r"|views|thoughts?|preference|pick|go to)s? ?(?:" + _ABOUT + r" |in |when it comes"
                r" to )?(?P<s>.*)"),
    ("advice", r"what " + _KIND_OF + r"(?P<s>(?:\w+ ){0,4}?)(?:would|do|can|could) you (?:recommend"
               r"|suggest|advise)\b(?P<s2>.*)"),
    ("opinion", r"what do you (?:think|feel|reckon|believe)(?: (?:is|are|would be))?(?: (?:about"
                r"|of))? ?(?P<s>.*)"),
    ("opinion", r"what (?:\w+ ){0,3}?(?:do|would|did) you (?:prefer|choose|pick|like|love|enjoy"
                r"|do|listen to|watch|read|play)\b ?(?P<s>.*)"),
    ("list", r"what " + _KIND_OF + r"(?P<s>.+?) (?:do|does) (?:you|they|the store|the shop) (?:have"
             r"|offer|sell|carry|stock)\b(?P<s2>.*)"),
    # "What are your recommendations?" asks for suggestions, like "any recommendations?"
    ("advice", r"what (?:is|are) your (?:(?:top|best|main|go to|personal) )?(?:tips?|suggestions?"
               r"|recommendations?|ideas?|advice|pointers)\b(?: (?:for|on|about|regarding) )? ?(?P<s>.*)"),
    ("opinion", r"what (?:is|are) your (?P<s>.+)"),
    ("used_for", r"what (?:(?:is|are|was|were) )?(?:the )?(?:main |primary |basic |key |real "
                 r"|actual |exact |most important )?(?:purpose|purposes|function|functions|role"
                 r"|roles|job|point|use|uses|usage) (?:of|for) (?P<s>.+?)(?: (?:is|are|was|were))?$"),
    ("used_for", r"what (?:is|are|was|were) (?P<s>.+?) (?:used for|good for|meant for|used in"
                 r"|useful for)$"),
    ("used_for", r"what (?:is|are) (?:a |an |the )?(?P<s>(?!.*\b(?:i|we|you|should|can|could|some"
                 r"|any)\b)(?:\w+ ){0,2}\w+) for$"),
    ("used_for", r"what (?:can|could|do|should) (?:i|we|you|one|people) (?:use|do with) "
                 r"(?P<s>.+?)(?: for)?$"),
    ("used_for", r"what (?:does|do|did) (?P<s>(?!(?:i|we|you|they) ).+?) do(?: for (?P<s2>.+))?$"),
    ("definition", r"what (?:does|do|did) (?:the word |the term |the phrase )?(?P<s>(?!(?:i|we"
                   r"|you|they) ).+?) (?:mean|stand for|refer to)(?: in .+)?$"),
    ("definition", r"what (?:is|are) (?:the )?(?:meaning|definition|meanings|definitions) of "
                   r"(?:the word |the term |the phrase )?(?P<s>.+)"),
    ("definition", r"what (?:is|was) (?:meant|implied) by (?P<s>.+)"),
    ("definition", r"what do (?:you|they|people|we) mean by (?P<s>.+)"),
    ("definition", r"what (?:is|are) (?:it|they|that|this|these|those)(?: (?:exactly|actually"
                   r"|really|all about|about))?$"),
    ("when", r"what (?:(?:is|are|was|were) )?(?:the |a )?(?:best|ideal|right|good|great|optimal"
             r"|perfect|recommended|worst|cheapest|busiest|nicest|safest) (?:time|times|season"
             r"|seasons|month|months|day|days|age|year|period|hour|week|moment)(?: of (?:the )?"
             r"(?:year|day|week|month))?(?: (?:to|for|of|in|when|i should|we should))? ?(?P<s>.*)"),
    ("when", r"what (?:time|times|season|month|day|year|age|century|decade|date|hour|week|era"
             r"|period)(?: of (?:the )?(?:year|day|week|month))? (?:is|are|was|were|does|do|did"
             r"|should|can|could|will|would|to|of|in)\b ?(?P<s>.*)"),
    ("fact", r"what (?:is|will) (?:be )?(?:the )?(?:(?:current|local|latest) )?(?P<s>(?:weather"
             r"|forecast)\b.*?)(?: (?:like"
             r"|going to be like|be like))?$"),
    ("quantity", r"what (?:(?:is|are|was|were) )?(?:the |a |an )?(?P<s>(?:(?:average|typical|normal"
                 r"|usual|ideal|recommended|minimum|maximum|safe|healthy|standard) )?(?:temperature"
                 r"|amount|number|percentage|size|length|height|weight|distance|speed|cost|price"
                 r"|dosage|dose|ratio|rate|lifespan|life span|life expectancy|calories|depth|width"
                 r"|volume|altitude|elevation|population|boiling point|freezing point"
                 r"|melting point) (?:of|in|on)\b.*)"),
    ("quantity", r"what (?:(?:is|are|was|were) )?(?:the |a )?(?:(?:average|typical|normal|usual"
                 r"|ideal|recommended|right|correct|proper|best|minimum|maximum|safe|good|healthy"
                 r"|standard) )?(?:temperature|temp|amount|number|percentage|percent|size|length"
                 r"|height|weight|distance|speed|cost|price|dosage|dose|portion|ratio|rate"
                 r"|lifespan|life span|life expectancy|calories|budget|depth|width|volume"
                 r"|altitude|elevation|population|boiling point|freezing point|melting point)\b"
                 r"(?: (?:of|for|to|in|should|do|does|is|range"
                 r"|setting|when|i should|that))? ?(?P<s>.*)"),
    ("quantity", r"what (?:is|are|was|were) (?P<s>[0-9].*)"),
    ("howto", r"what (?:(?:is|are|was|were) )?(?:the |a |an |some |any )?(?:(?:single |very )?"
              r"(?:best|easiest|quickest|simplest|fastest|right|proper|correct|safest|most "
              r"effective|cheapest|good|easy|great|quick|simple|fast|effective|efficient|healthy"
              r"|healthiest|better|natural|smart|ideal|recommended|main|basic|first|other) )?"
              r"(?:ways?|methods?|steps?|techniques?|approach|approaches|process|procedure"
              r"|strategy|strategies|secrets?|keys?|tricks?) (?:to|for|of|i can|i should|on how to|in"
              r" order to|to go about)\b ?(?P<s>.*)"),
    ("howto", r"what (?:steps|do i need to do|should i do|can i do|could i do|do i do|must i do"
              r"|can we do|should we do)(?: (?:should i|can i|do i) take)? (?:to|in order to"
              r"|so that|so) (?P<s>.+)"),
    ("advice", r"what (?:should|can|could|do|must|shall) (?:i|we) do (?:if|when|about|with|after"
               r"|before|while|for|on)\b ?(?P<s>.*)"),
    ("advice", r"what (?:do|should) (?:i|we) (?:need to|have to|should) know (?:about|before"
               r"|when) (?P<s>.+)"),
    ("advice", r"what (?:is|are|was|were) (?:the |a |an |one )?(?:(?:most important|main|key"
               r"|biggest|best|first|number one|single most important) )?(?:thing|things|tip|tips"
               r"|factor|factors|rule|rules|consideration|considerations|mistake|mistakes) (?:to"
               r"|i|we|that|when|for|you)\b ?(?P<s>.*)"),
    ("advice", r"what (?:is|are) (?:the )?(?:(?:proper|right|correct|basic|general|usual) )?"
               r"(?:etiquette|dress code|protocol|norms|customs) (?:for|at|in|when|of)\b ?(?P<s>.*)"),
    ("why", r"what (?:causes|caused|cause|makes|made|make|is causing|are causing|could cause"
            r"|might cause|can cause|(?:could|might|would|can|may) be causing) (?P<s>.+)"),
    ("why", r"what (?:is|are|was|were) (?:the )?(?:(?:main|primary|biggest|leading|most common"
            r"|common|real|underlying|root) )?(?:cause|causes|reason|reasons|reasoning"
            r"|explanation|science)(?: (?:of|for|behind|why|that))?\b ?(?P<s>.*)"),
    ("explain", r"what (?:happens|happened|will happen|would happen|goes on|is happening"
                r"|occurs)(?: (?:when|if|to|in|during|after|before|inside|at|on|with|once))?"
                r" ?(?P<s>.*)"),
    ("explain", r"what (?:is|are|was|were) (?:it|life|living|things) like\b ?(?P<s>.*)"),
    ("explain", r"what (?:is|are|was|were) (?P<s>.+?) like$"),
    ("explain", r"what (?:is|are|was|were) (?:the )?(?:history|origin|origins|story"
                r"|significance|importance|meaning behind|idea behind|deal with) (?:of |behind "
                r"|with )?(?P<s>.*)"),
    ("advice", r"what (?:is|are) wrong(?: with)? ?(?P<s>.*)"),
    ("advice", r"what (?:am|are|is) (?:i|we|he|she|it|they|my \w+) doing wrong\b ?(?P<s>.*)"),
    ("advice", r"what " + _KIND_OF + r"(?P<s>.+?) (?:would|will|might|do|does|could) (?:she|he"
               r"|they|my \w+|kids|children|people|guests) (?:like|love|enjoy|want|appreciate"
               r"|need|prefer)\b(?P<s2>.*)"),
    ("explain", r"what (?:is|are) (?:the )?(?:connection|connections|relationship|link|links"
                r"|correlation) (?:between|of) (?P<s>.+)"),
    ("list", r"what (?:is|are) (?:a |an |some )?(?:popular|common|famous|traditional)"
             r" (?P<s>.+)"),
    ("list", r"what (?:are|were|is) (?:some|a few|several|any|a couple of|a couple)\b ?(?:of "
             r"(?:the |your )?)?(?P<s>.*)"),
    ("list", r"what (?:other )?(?:options|choices|alternatives) (?:do|would|could) (?:i|we) have\b"
             r"(?P<s>.*)"),
    ("list", r"what (?:are|were) (?:(?:the|my|your|our) )?(?P<s>.+? (?:options|choices))$"),
    ("advice", r"what " + _KIND_OF + r"(?P<s>.*?) ?\b" + _MODAL + r" (?:i|we|one) (?P<v>\w+" + _PARTICLE + r")"
               r"(?P<s2>.*)"),
    ("advice", r"what " + _KIND_OF + r"(?P<s>.*?) ?\b(?:i|we|one) " + _MODAL + r" (?P<v>\w+" + _PARTICLE + r")"
               r"(?P<s2>.*)"),
    ("advice", r"what (?:(?:kind|kinds|type|types|sort|sorts|brand|brands|style|styles|color"
               r"|colour) of )?(?P<s>.*?) ?\bto (?P<v>wear|eat|cook|make|bake|buy|get|pack|bring"
               r"|use|choose|pick|do|try|read|watch|see|visit|play|drink|order|serve|plant|feed"
               r"|give|expect|look for|say|write|put|add|take|study|learn|listen to|invest in"
               r"|focus on|check|start with|include|avoid)\b(?P<s2>.*)"),
    ("advice", r"what " + _KIND_OF + r"(?P<s>.+?) (?:is|are|would be|works?) (?:good|best|better"
               r"|ideal|recommended|suitable|great|right|perfect|safe|easy|easiest)\b(?P<s2>.*)"),
    ("list", r"what (?:is|are) (?:popular|trending|in style|in fashion|hot|in season|available"
             r"|on trend)\b ?(?P<s>.*)"),
    ("list", r"what (?:are|were) (?:the )?(?:\d+|two|three|four|five|six|seven|eight|nine|ten"
             r"|twelve)\b ?(?P<s>.*)"),
    ("list", r"what (?:are|were) (?:(?:the|my|your|our) )?(?:main|major|different|various"
             r"|primary|basic|key|common|popular|famous|best known|well known|important"
             r"|essential|top|biggest|most popular|most common|most important|most famous|best"
             r"|good|great|current|latest|newest|recent|trending|new|upcoming)\b ?(?P<s>.*)"),
    ("list", r"what (?:are|were) (?:(?:the|my|your|our) )?(?P<s>(?:types|kinds|sorts|varieties"
             r"|forms|parts|layers|stages|steps|phases|rules|benefits|advantages|disadvantages"
             r"|pros|cons|risks|dangers|effects|side effects|symptoms|signs|elements|features"
             r"|characteristics|ingredients|components|properties|names|colors|colours|planets"
             r"|continents|oceans|branches|options|choices|examples|categories|levels"
             r"|principles|laws|traits|qualities|requirements|basics|essentials|fundamentals)"
             r"\b.*)"),
    ("list", r"what (?:(?:types|kinds|sorts|varieties|forms|styles|genres|brands|examples"
             r"|categories) of|options) (?P<s>.+?)(?: (?:are there|exist|are available|is there"
             r"|are|is|do i have|do we have))?$"),
    ("list", r"what (?:are|were) the (?P<s>\w+(?: \w+)? (?:in|of|on|at|from|around|inside)"
             r" .+)"),
    ("list", r"what (?P<s>.+?) (?:are there|exist|are available)$"),
    ("list", r"what (?P<s>.+?) are (?:(?:commonly|most|often|usually|typically|mostly) )?(?:used"
             r"|popular|common|available|trending|in style|in season)\b(?P<s2>.*)"),
    ("list", r"what (?P<s>.+?) are (?:near|nearby|around|close to|in|happening|on|playing"
             r"|showing|open|coming)\b(?P<s2>.*)"),
    ("advice", r"what (?:is|are) (?:the |some |a |an )?(?:alternatives?|substitutes?|replacements?"
               r"|remed(?:y|ies)|solutions?|fix|fixes|cure) ?(?:for|to|when|if|of)?\b ?(?P<s>.*)"),
    ("advice", r"what (?:is|are|was|were) (?:a |an |the |some )?(?:good|great|nice|fun|easy|quick"
               r"|simple|healthy|cheap|affordable|inexpensive|budget friendly|safe|cool|unique"
               r"|creative|interesting|tasty|delicious|comfortable|reliable|effective|decent"
               r"|suitable|best|better|ideal|perfect|recommended|top|smart|stylish|fashionable"
               r"|trendy|warm|light|hearty|romantic|relaxing|beginner friendly|kid friendly"
               r"|family friendly|go to|must have|must see|must try)\b ?(?P<s>.*)"),
    ("fact", r"what (?:(?:is|are|was|were) )?(?:the |a |an )?(?P<s>" + _SUPERLATIVE + r"\b.*)"),
    ("fact", r"what (?:(?:is|are|was|were) )?(?:the |a |an )?(?P<s>" + _RELATIONAL + r" (?:of|for"
             r"|in|on|at|between)\b.*)"),
    ("used_for", r"what (?:a |an |the )?(?P<s>(?!(?:i|we|you|they|it) ).+?) (?:does|do|did"
                 r"|is used for|are used for|is for|are for|is good for)$"),
    ("definition", r"what (?:a |an |the )?(?P<s>(?!(?:i|we|you|they|it|this|that) ).+?) (?:is"
                   r"|are|was|were|means|mean|stands for|refers to|is all about|is about)$"),
    ("definition", r"what (?:is|are) (?:a |an |the )?(?P<s>(?!(?:it|this|that|these|those"
                   r"|there|up|going on|happening|wrong|new|your|my|his|her|their|our)\b).+?)$"),
    ("fact", r"what\b ?(?P<s>.*)"),
])

_rules("how", [
    ("why", r"how come (?P<s>.+)"),
    ("when", r"how (?:soon|early|late) (?P<s>.*)"),
    ("quantity", r"how (?:many|much|long|often|far|old|big|tall|large|high|deep|fast|heavy|hot"
                 r"|cold|warm|wide|small|frequently|quickly|expensive|cheap|loud|strong|thick"
                 r"|bright|short|low|close|regularly)\b ?(?P<s>.*)"),
    ("opinion", r"how (?:are|have) you(?: (?:doing|been|feeling|holding up))?(?: today)?$"),
    ("opinion", r"how (?:do|would|did) you (?:feel|rate|rank)\b ?(?:about )?(?P<s>.*)"),
    ("opinion", r"how (?:is|was) your (?P<s>.+)"),
    ("howto", r"how (?:do|can|could|should|would|might|must|shall|will|did|does) " + _ASKER +
              r"\b ?(?:(?:best|properly|safely|easily|quickly|effectively|actually|successfully"
              r"|even|possibly|ever|really|still) )?(?:go about )?(?P<s>.*)"),
    ("howto", r"how (?:do|can|could|should) (?:my|our) (?:\w+ )?(?:kids?|children|child|son"
              r"|daughter|family|team|students?|parents?) (?P<s>.*)"),
    ("howto", r"how (?:to|best to|do you go about) (?P<s>.+)"),
    ("howto", r"how (?:i|we|you|one) (?:can|could|should|would|might|need to|have to|ought to"
              r"|am supposed to|are supposed to|go about|might be able to) (?P<s>.+)"),
    ("explain", r"how (?:does|do|did|is|are|was|were|can|could|would|will|has|have) (?P<s>.+)"),
    ("explain", r"how\b ?(?P<s>.*)"),
])

_rules("why", [("why", r"why\b ?(?P<s>.*)")])
_rules("when", [
    ("when", r"when (?:is|are|was|were) (?:the |a )?(?:best|ideal|right|good|great|perfect"
             r"|optimal|worst) (?:time|season|month|day|age)(?: of (?:the )?(?:year|day))? (?:to"
             r"|for) (?P<s>.+)"),
    ("when", r"when\b ?(?P<s>.*)"),
])
_rules("where", [
    ("howto", r"where (?:do|should|can|could|would|shall) (?:i|we|you|one) (?:even )?(?:start"
              r"|begin|get started)\b ?(?:(?:with|on|when|if) )?(?P<s>.*)"),
    ("howto", r"where to (?:start|begin|get started)\b ?(?:(?:with|on) )?(?P<s>.*)"),
    ("advice", r"where (?:is|are) (?:a |the |some )?(?:good|best|great|nice|cheap|affordable"
               r"|fun) (?:place|places|spot|spots|area|areas) (?:to|for) (?P<s>.+)"),
    ("advice", r"where (?:can|should|could|do|would|might|shall) (?:i|we|you|one|people)\b "
               r"?(?P<s>.*)"),
    ("advice", r"where to (?P<s>.+)"),
    ("fact", r"where\b ?(?P<s>.*)"),
])
_rules("which", [
    ("advice", r"which (?:\w+ ){0,3}?(?:do|would) you (?:recommend|suggest)\b ?(?P<s>.*)"),
    ("opinion", r"which (?:\w+ ){0,3}?(?:do|would) you (?:like|love|enjoy|prefer|choose|pick)\b"
                r" ?(?P<s>.*)"),
    ("advice", r"which (?P<s>.*?) ?\b" + _MODAL + r" (?:i|we|one) (?P<v>\w+)(?P<s2>.*)"),
    ("advice", r"which (?P<s>(?:(?!(?:is|are|was|were|has|have|does|do|did)\b)\w+ ){1,4}?)to "
               r"(?P<v>(?!(?:the|a|an|my|your|our|this|that)\b)\w+)(?P<s2>.*)"),
    ("advice", r"which (?:is|are) (?:the )?(?:best|better|good|ideal|right|recommended|top)\b"
               r" ?(?P<s>.*)"),
    ("fact", r"which\b ?(?P<s>.*)"),
])
_rules("who whom whose", [
    ("opinion", r"who (?:is|are|was|were) your (?:favorite|favourite)\b ?(?P<s>.*)"),
    ("fact", r"(?:who|whom|whose)\b ?(?P<s>.*)"),
])
_rules("if whether", [("yesno", r"(?:if|whether) (?P<s>.+)")])
_rules("at by in on from until till to for with of", [
    ("when", r"(?:at|by|from|in|on|until|till) what (?:age|time|point|year|month|day|hour|stage"
             r"|season|period|date)\b ?(?P<s>.*)"),
    ("quantity", r"(?:at|to|for) (?:what|how) (?:temperature|speed|height|depth|level|long|many"
                 r"|much)\b ?(?P<s>.*)"),
    ("fact", r"(?:in|on|for|from|with|to|at|by|of) (?:what|which|whom|who|whose) (?P<s>.*)"),
])

_AUX_RULES = [
    # "Would you recommend that I buy a used car?" wants a verdict, like "should I buy a used car?"
    ("yesno", r"(?:would|do|can|could) you (?:recommend|suggest|advise) (?:that )?(?:i|we) (?P<s>.+)"),
    ("advice", r"(?:can|could|would|will) (?:you|someone|anyone) " + _POLITE + r"(?:recommend"
               r"|suggest|advise|propose)\b ?(?:(?:me|us) )?(?P<s>.*)"),
    ("advice", r"(?:can|could|would|will) (?:you|someone|anyone) " + _POLITE + r"(?:give|share"
               r"|offer|send|provide|throw) (?:(?:me|us) )?(?P<s>(?:(?:some|a few|any|a couple of"
               r"|your|good|quick|helpful) )*" + _ADV_WORD + r"\b.*)"),
    ("list", r"(?:can|could|would|will) (?:you|someone|anyone) " + _POLITE + r"(?:name|list"
             r"|give me|share|tell me|show me|think of|come up with) (?:some|a few|several"
             r"|a list of|any|three|five|\d+|a couple of|examples of|some examples of"
             r"|the names of)\b ?(?P<s>.*)"),
    ("howto", r"(?:can|could|would|will) (?:you|someone|anyone) " + _POLITE + r"(?:give|share"
              r"|send|provide|show|write) (?:(?:me|us) )?(?:a |an |the |your |some )?(?:recipe"
              r"|recipes|instructions|guide|tutorial|directions|step by step|steps)\b ?(?:(?:for"
              r"|on|to|of) )?(?P<s>.*)"),
    ("howto", r"(?:can|could|would|will) (?:you|someone|anyone) " + _POLITE + r"(?:show|teach)"
              r" (?:me|us) (?:how )?(?:to )?(?P<s>.+)"),
    ("advice", r"(?:can|could|would|will) (?:you|someone|anyone) " + _POLITE + r"help(?: (?:me"
               r"|us))?(?: out)?\b ?(?:(?:with|to|on|in) )?(?P<s>.*)"),
    ("explain", r"(?:can|could|would|will) (?:you|someone|anyone) " + _POLITE + r"(?:tell|teach"
                r"|give|show) (?:me|us) (?:(?:a bit|a little|more|something|some|a lot|all) )?"
                r"(?:(?:info|information|details|facts) )?(?:about|on|regarding|of) (?P<s>.*)"),
    ("explain", r"(?:can|could|would|will) (?:you|someone|anyone) " + _POLITE + r"(?:explain"
                r"|describe|clarify|summarize|break down|walk me through|outline|elaborate on"
                r"|go over|talk about)\b ?(?:(?:it )?to (?:me|us) )?(?:about )?(?P<s>.*)"),
    ("opinion", r"(?:do|did|would|will) you (?:like|love|enjoy|prefer|hate|dislike|have a "
                r"favou?rite|have any favou?rites?|have favou?rites?|ever|think|believe|reckon"
                r"|feel|agree|play|watch|read|listen|eat|cook|dream|celebrate|follow)\b"
                r" ?(?P<s>.*)"),
    ("opinion", r"have you (?:ever )?(?:been|seen|read|tried|heard|watched|played|visited|eaten"
                r"|listened|used|met|gone|had|done|traveled|travelled)\b ?(?P<s>.*)"),
    ("opinion", r"(?:are|were) you (?:a|an|into|fan|familiar|interested)\b ?(?P<s>.*)"),
    ("advice", r"(?:do|does|would|could|can|will|did) (?:you|anyone|someone|anybody|somebody"
               r"|people) (?:have|know|got|recommend|suggest)\b (?:(?:of|any|some|a few|a couple"
               r"|a couple of|good|great|helpful|useful|quick|practical|simple|basic|general"
               r"|other|more|your) )*(?P<pre>(?:\w+ ){0,3}?)" + _ADV_WORD + r"\b(?: (?:for|on"
               r"|about|regarding|to|of|when|with|if|in|that))? ?(?P<s>.*)"),
    ("advice", r"(?:do|does|would|could|can|will|did) (?:you|anyone|someone|anybody|somebody)"
               r" (?:know|recommend|suggest)(?: of)? (?:any|some|a few|a couple|a good|a great"
               r"|good|great|the best)\b ?(?P<s>.*)"),
    ("advice", r"(?:do|does|would|could|can|will|did) (?:you|anyone|someone|anybody|somebody)"
               r" (?:have|got) (?:any|some|a few)? ?(?:good|great|fun|easy|quick|healthy|cheap"
               r"|recommended|favou?rite)? ?(?P<s>(?:\w+ ){0,3}?(?:recipes?|resources?"
               r"|strategies|techniques|ways|methods|exercises|activities|books?|apps?|games?"
               r"|shows?|movies?|songs?|places?|spots?|restaurants?|websites?|sites?|products?"
               r"|brands?|options|alternatives|remedies|routines?|plans?)\b.*)"),
    ("howto", r"(?:is|are) there (?:a |an |any )?(?:(?:good|easy|better|best|quick|simple|safe"
              r"|right|proper|natural|simpler|faster|cheaper|effective) )?(?:way|ways|method"
              r"|trick|technique) (?:to|for|of|i can|we can|that i can) (?P<s>.+)"),
    ("advice", r"(?:is|are) there (?:a |an |any |some )?(?:good|great|better|best|nice|fun|cheap"
               r"|affordable|easy|healthy|recommended|reliable|popular|decent|top|safe|free)\b"
               r" ?(?P<s>.*)"),
    ("list", r"(?:is|are) there (?:any|some|other|many|different|more|a lot of|lots of) "
             r"(?P<s>.+)"),
    ("yesno", r"(?:is|are|was|were|am|do|does|did|can|could|will|would|should|shall|may|might"
              r"|must|has|have|had)(?: not)?\b ?(?P<s>.*)"),
]
_rules("is are was were am do does did can could will would should shall may might must has"
       " have had", _AUX_RULES)

_IMPERATIVE = [
    ("explain", r"(?:tell|give|share|teach) (?:(?:me|us) )?(?:a|an|some|one|another|a few|\d+|three"
                r"|five) (?:(?:fun|cool|interesting|random|quick|good|surprising|weird|amazing) )*"
                r"(?:facts?|trivia)\b(?: (?:about|on|regarding|of))? ?(?P<s>.*)"),
    ("request", r"(?:tell|give|share|write|make up|sing) (?:(?:me|us) )?(?:a|an|some|one|another"
                r"|a few|\d+) (?:(?:funny|short|good|silly|bedtime|scary|cute|clean|dad|knock"
                r"|knock knock|little|quick|new) )*(?:jokes?|story|stories|riddles?|poems?|songs?"
                r"|puns?|limericks?|haikus?)\b(?: (?:about|on|for|with))? ?(?P<s>.*)"),
    ("definition", r"(?:define|definition of|meaning of|the meaning of|the definition of) (?:the "
                   r"word |the term )?(?P<s>.+)"),
    ("explain", r"(?:tell|teach|give) (?:me|us) (?:(?:a bit|a little|more|something|some|a lot"
                r"|all) )?(?:(?:info|information|details|facts) )?(?:about|on|regarding) (?P<s>.+)"),
    ("explain", r"(?:explain|describe|clarify|summarize|break down|walk me through|outline"
                r"|elaborate on|go over|talk about)\b ?(?:(?:it )?to (?:me|us) )?(?:about )?"
                r"(?P<s>.*)"),
    ("list", r"(?:name|list|give me|share|tell me|show me|think of) (?:some|a few|several|a list"
             r" of|any|three|five|two|four|ten|\d+|a couple of|examples of|some examples of|the"
             r" names of)\b ?(?P<s>.*)"),
    ("advice", r"(?:recommend|suggest|advise)\b ?(?:(?:me|us) )?(?P<s>.*)"),
    ("advice", r"help\b ?(?:(?:me|us) )?(?:out )?(?:(?:with|to|on|in) )?(?P<s>.*)"),
    ("howto", r"(?:give|share|send|show|teach|write) (?:(?:me|us) )?(?:a |an |the |your |some )?"
              r"(?:recipe|recipes|instructions|guide|tutorial|directions|step by step|steps)\b"
              r" ?(?:(?:for|on|to|of) )?(?P<s>.*)"),
    ("howto", r"(?:show|teach) (?:me|us) (?:how )?(?:to )?(?P<s>.+)"),
    ("advice", r"(?:give|share|send) (?:(?:me|us) )?(?P<s>(?:(?:some|a few|any|a couple of|your"
               r"|good|quick) )*" + _ADV_WORD + r"\b.*)"),
    ("advice", r"(?:any|got any) (?:good|great|fun|cool|decent|nice|interesting|recommended"
               r"|favou?rite) (?P<s>.+)"),
    ("advice", r"(?:any|some|a few|got any|have any) (?P<pre>(?:\w+ ){0,3}?)" + _ADV_WORD +
               r"\b(?: (?:for|on|about|regarding|to|when|with|of|if|in))? ?(?P<s>.*)"),
]
_rules("define definition meaning the tell teach give explain describe clarify summarize break"
       " walk outline elaborate go talk name list share show think recommend suggest advise help"
       " send write any some got have a", _IMPERATIVE)

# Requests for suggestions without an advice noun: "Any board games you'd recommend?", "Any podcasts
# worth listening to?", "Know any good houseplants?", and a one-word "Suggestions?" after a context.
_rules("any got know", [
    ("advice", r"(?:got |know )?any (?:(?:good|great|fun|nice|decent|cool|interesting|new|other) )?(?P<s>.+?)"
               r" (?:that )?(?:you|you would|you could|you can|you might|anyone|someone|people)(?: would| could"
               r"| can| might)? (?:personally )?(?:recommend|suggest|advise)(?: (?:for|to) (?:me|us|a beginner"
               r"|beginners))?$"),
    ("list", r"(?:got |know )?any (?:(?:good|great|fun|nice|decent|cool|interesting|new|other) )?(?P<s>.+?)"
             r" (?:that are |which are )?worth (?:trying|reading|watching|visiting|seeing|checking out"
             r"|listening to|playing|buying|getting|a try|a look|a listen|a visit|it)$"),
    ("advice", r"know (?:of )?(?:any|some|a few|a couple of) (?:(?:good|great|fun|nice|decent) )?(?P<s>.+)"),
])
_rules("suggestions suggestion ideas recommendations recommendation tips advice pointers", [
    ("advice", r"(?:suggestions?|ideas|recommendations?|tips|advice|pointers)(?: (?:for|on|about|regarding)"
               r" (?P<s>.+))?$"),
])

# Searched anywhere, after the first-word rules: "tips for X?", "your favorite X?"
_ANYWHERE = [(q, re.compile(p)) for q, p in (
    ("advice", r"(?:^|\b)(?P<pre>(?:\w+ ){0,3}?)" + _ADV_WORD + r" (?:for|on|about|regarding|to"
               r"|when|with) (?P<s>.+)"),
    ("opinion", r"\byour (?:favou?rite|opinion on|thoughts on|take on) (?P<s>.+)"),
    ("when", r"\b(?:best|right|good|ideal) time (?:of (?:the )?year )?(?:to|for) (?P<s>.+)"),
    ("list", r"\b(?:types|kinds|sorts|examples|varieties) of (?P<s>.+)"),
    ("definition", r"\b(?:meaning|definition) of (?P<s>.+)"),
)]

# Requests and problems stated without a question: weaker than an explicit ask.
_IMPLICIT = [(q, re.compile(p)) for q, p in (
    ("advice", r"(?:i|we) (?:am|are|was|were|have been) (?:(?:currently|really|also|just|still)"
               r" )?(?:looking|searching|hunting|shopping) (?:for|to)\b ?(?P<s>.*)"),
    ("advice", r"(?:i|we) (?:(?:really|also|just|still) )?(?:need|could use|would like|would love"
               r"|want|am in need of) (?:(?:some|a little|a bit of|any|a few|your|more) )?"
               r"(?P<pre>(?:\w+ ){0,2}?)(?:help|advice|tips|ideas|suggestions|recommendations"
               r"|guidance|input|inspiration|pointers)\b ?(?:(?:with|on|for|about|in|regarding|to"
               r"|when) )?(?P<s>.*)"),
    ("advice", r"(?:i|we) (?:am|are|have been|was|were) (?:having|experiencing|dealing with"
               r"|facing|struggling with|struggling|stuck on|stuck with|stuck) (?:(?:some|a lot of"
               r"|a hard time|a tough time|real|a little|a bit of) )?(?:(?:difficulty|difficulties"
               r"|trouble|problems|issues|a problem|an issue|problem|issue) )?(?:(?:with|to|when"
               r"|in|on|at) )?(?P<s>.*)"),
    ("advice", r"(?:i|we) (?:am|are) (?:(?:a little|a bit|really|so|very|kind of|quite|getting)"
               r" )?(?:worried|concerned|nervous|anxious|stressed|freaking out|scared|afraid"
               r"|overwhelmed) (?:about|that|with|for|of|by)\b ?(?P<s>.*)"),
    ("advice", r"(?:i|we) (?:can not|could not|can never|do not know how to|keep failing to"
               r"|struggle to|find it hard to|have trouble|have a hard time)\b ?(?P<s>.*)"),
    ("advice", r"(?:my|our) (?P<s>.+?) (?:keeps|keep|will not|would not|is not working|are not"
               r" working|does not work|do not work|stopped working|broke|is broken|are broken"
               r"|is acting|has been acting|is leaking|has stopped)\b"),
    ("advice", r"(?P<s>.+?) (?:keeps|keep) \w+ing\b"),
)]

# What a context clause is about, strongest frame first.
_TOPIC = [(n, re.compile(p)) for n, p in (
    (3, r"(?:i|we) (?:am|are|was|were|have been) (?:(?:currently|really|also|just|still) )?"
        r"(?:looking|searching|hunting|shopping) (?:for|to)\b ?(?P<s>.*)"),
    (3, r"(?:i|we) (?:am|are|was|were|have been) (?:(?:currently|really|also|just|still) )?"
        r"(?:learning|reading|studying|researching|writing|reading up|doing a project|doing"
        r" homework) (?:about|on|up on)\b ?(?P<s>.*)"),
    (3, r"(?:i|we) (?:am|are|was|were|have been) (?:having|experiencing|dealing with|facing)"
        r" (?:(?:some|a lot of|a hard time|a tough time|real) )?(?:(?:difficulty|difficulties"
        r"|trouble|problems|issues|a problem|an issue|problem|issue) )?(?:(?:understanding"
        r"|figuring out|with|to|when|in|on) )?(?P<s>.*)"),
    (3, r"(?:i|we) (?:(?:keep|kept) (?:hearing|reading|seeing)|have (?:been )?(?:heard|read|seen)"
        r"|heard|read|saw|have been hearing|have been reading) (?:(?:a lot|so much|a bit|lots)"
        r" )?(?:about|of) (?P<s>.+)"),
    (3, r"(?:i|we) (?:have|had|keep having|often have|always have) (?:(?:some|a lot of|real) )?"
        r"(?:trouble|difficulty|a hard time|a tough time|problems|issues) (?:(?:with|to|when|in"
        r"|on) )?(?P<s>.*)"),
    (3, r"(?:i|we) (?:am|are|was|were|have been) " + _ADVS + r"(?:worried|concerned|nervous"
        r"|anxious|stressed|scared|afraid|confused"
        r"|struggling|stuck|excited|curious) (?:about|with|by|over|to|on)\b ?(?P<s>.*)"),
    (3, r"(?:i|we) (?:am|are|was|were|have been) (?:(?:currently|really|also|just|still"
        r"|finally) )?(?:trying|hoping|planning|going|off|heading|headed|flying|traveling"
        r"|travelling|preparing|getting ready|aiming|wanting"
        r"|about|thinking|considering|starting|beginning|deciding)(?: (?:to|on|about|of|for))?"
        r" ?(?P<s>.*)"),
    (2, r"(?:i|we) (?:(?:really|also|just|still|would) )?(?:want|need|would like|would love"
        r"|plan|hope|intend|wish)(?: to)? ?(?P<s>.*)"),
    (2, r"(?:i|we) (?:am|are|feel|have been feeling|am feeling|are feeling) (?:(?:so|really|very"
        r"|kind of|a bit|a little|super|pretty) )?(?P<s>bored|hungry|tired|sad|lonely|stressed"
        r"|anxious|sick|cold|hot|thirsty|sleepy|exhausted|overwhelmed|nervous|excited|happy"
        r"|unmotivated|homesick|burned out|burnt out)\b"),
    (2, r"(?:i|we) (?:am|are) (?:new to|into|interested in|obsessed with|passionate about"
        r"|a fan of|a big fan of)\b ?(?P<s>.*)"),
    (2, r"(?:i|we) (?:am|are|have been|was|were) (?P<s>\w+ing\b.*)"),
    (1, r"(?:i|we) (?:(?:just|recently|finally|actually) )?(?:have|had|got|bought|adopted|own"
        r"|started|joined|moved|found|made|received|picked up|signed up for|took up|finished"
        r"|completed|passed|won|graduated|ran|reached|celebrated|booked|planted|painted|cooked"
        r"|baked|built|learned|visited|tried|watched|saw|met|lost|broke|quit)\b ?(?P<s>.*)"),
    (1, r"(?:i|we) (?:(?:really|also|just) )?(?:love|like|enjoy|hate|prefer|adore|miss)\b"
        r" ?(?P<s>.*)"),
    (1, r"(?:i|we) (?:am|are) (?:a|an)\b ?(?P<s>.*)"),
    (1, r"(?:my|our) (?P<s>.*)"),
)]


# --------------------------------------------------------------------------- classify

def _subject(qtype, m):
    g = m.groupdict()
    if "a" in g:
        return _clean_pair(g["a"], g["b"])
    s = (g.get("s") or "").strip()
    if qtype == "advice":
        head = s or (g.get("pre") or "").strip() or g.get("v") or ""
        return _clean_advice(head + " " + (g.get("s2") or ""))
    if qtype == "list":
        return _clean_list(s)
    if g.get("s2"):
        s = s + " " + g["s2"]
    if qtype in ("quantity", "when", "why", "explain", "yesno", "fact"):
        return _clean_q(s)
    return _clean(s)


_LISTY = re.compile(
    r"^(?:(?:some|a few|several|any) (?:of (?:the )?)?)?(?:popular|common|famous|main|different"
    r"|various|good|great|best|top|well known|typical|traditional)\b|^(?:some|a few|several)"
    r" (?:of )?\w")


def _retype(q, raw):
    """An explain/list/yesno ask whose subject is really a request for tips is advice
    ("i was wondering about safety tips"); "tell me about some popular X" is a list."""
    if q in ("list", "explain", "yesno") and (_ADVICE_HEAD.match(raw) or _ADVICE_NOUN_END.search(raw)):
        return "advice", _clean_advice(raw)
    if q == "explain" and _LISTY.match(raw):
        return "list", _clean_list(raw)
    return None


def classify(text, depth=0):
    """(qtype, subject, strength) for one normalized clause. strength is 2 for an explicit ask,
    1 for a request or problem stated without a question, 0 for a statement."""
    t = _TRAIL.sub("", _LEAD.sub("", text))
    if not t:
        return "statement", "", 0
    m = _EMBED.match(t)
    if m and depth < 3:
        rest = _LEAD.sub("", t[m.end():])
        if not rest:
            return "frame", "", 2
        about = _ABOUT_LEAD.match(rest)
        if about:
            rest = rest[about.end():]
        q, s, n = classify(rest, depth + 1)
        if q in ("fact", "yesno") and _CHOICE.search(m.group(0)):
            q = "advice"    # "i can not decide which one", "not sure whether to go"
        if n == 2:
            return q, s, 2
        if about or q == "statement":
            r = _retype("explain", rest)
            return (r[0], r[1], 2) if r else ("explain", _clean(rest), 2)
        return q, s, 2
    m = _EMBED_WEAK.match(t)
    if m and depth < 3:
        # "i am having trouble understanding X": a request, but weaker than a question, so a
        # following "can you explain it?" is the ask and X becomes its topic.
        rest = _LEAD.sub("", t[m.end():])
        q, s, n = classify(rest, depth + 1)
        return (q, s, 1) if n == 2 else ("explain", _clean(rest), 1)
    if _FRAME_ONLY.match(t):
        return "frame", "", 2
    for rx in _COMPARE:
        m = rx.search(t)
        if m:
            return "comparison", _subject("comparison", m), 2
    first = t.split(" ", 1)[0]
    for q, rx in _BUCKETS.get(first, ()):
        m = rx.match(t)
        if m:
            r = _retype(q, m.groupdict().get("s") or "")
            if r:
                return r[0], r[1], _STRENGTH[rx]
            return q, _subject(q, m), _STRENGTH[rx]
    for q, rx in _ANYWHERE:
        m = rx.search(t)
        if m:
            return q, _subject(q, m), 2
    if first not in ("i", "we", "my", "our") and _BARE_OR.match(t):
        m = _BARE_OR.match(t)
        return "comparison", _subject("comparison", m), 2
    for q, rx in _IMPLICIT:
        m = rx.match(t)
        if m:
            return q, _subject(q, m), 1
    return "statement", "", 0


def topic_of(text):
    """(phrase, strength) for a context clause: what it says the user is doing or has."""
    t = _LEAD.sub("", text)
    for n, rx in _TOPIC:
        m = rx.match(t)
        if m:
            s = _clean_advice(m.group("s"))
            if s and s not in _GENERIC:
                return s, n
    return "", 0


# --------------------------------------------------------------------------- parse

class Parse(object):
    __slots__ = ("sentences", "focus", "qtype", "subject", "topic", "asks")

    def __init__(self, sentences, focus, qtype, subject, topic, asks):
        self.sentences = sentences
        self.focus = focus
        self.qtype = qtype
        self.subject = subject
        self.topic = topic
        self.asks = asks


_CONTEXT_START = re.compile(r"^(?:i|we|my|our|it|they|he|she|this|that|there|it is|i am)\b")


def _segments(clauses):
    """Group a sentence's clauses into asks: [(start, end, qtype, subject, strength)].
    A bare frame ("i was wondering") joins the clause after it; plain clauses after an ask
    ("which is better , tea or coffee") belong to it unless they start a new statement."""
    segs = []
    pending = None
    for i, c in enumerate(clauses):
        q, s, n = classify(c)
        if q == "frame":
            pending = i if pending is None else pending
            continue
        if pending is not None:
            start, pending = pending, None
            q, s, n = classify(" ".join(clauses[start:i + 1]))
            if n == 0:
                q, s, n = "explain", _clean(c), 2
            segs.append([start, i + 1, q, s, n])
            continue
        lead = _LEAD.sub("", c)
        joinable = segs and segs[-1][1] == i and segs[-1][4] == 2
        if joinable and ((n == 0 and not _CONTEXT_START.match(lead))
                         or (q == "comparison" and _BARE_OR.match(lead))):
            seg = segs[-1]
            seg[1] = i + 1
            q2, s2, n2 = classify(" , ".join(clauses[seg[0]:i + 1]))
            if n2 == 2:
                seg[2], seg[3] = q2, s2
        elif n:
            segs.append([i, i + 1, q, s, n])
    if pending is not None:
        segs.append([pending, len(clauses), "explain", "", 2])
    return segs


def parse(raw):
    sents = split_sentences(raw or "")
    sentences, units = [], []      # units: (sentence index, clauses, segments, is_question)
    for k, (sent, is_q) in enumerate(sents):
        clauses = _clauses(sent)
        if not clauses:
            continue
        sentences.append(normalize(sent))
        segs = _segments(clauses)
        if is_q and not any(seg[4] == 2 for seg in segs):
            q, s, n = classify(" ".join(clauses))
            segs = [[0, len(clauses), q if n else "yesno", s if n else _clean(" ".join(clauses)), 2]]
        units.append((len(sentences) - 1, clauses, segs, is_q))
    if not units:
        return Parse((), "", "statement", "", "", ())

    explicit = [(u, seg) for u in units for seg in u[2] if seg[4] == 2]
    if explicit:
        asks = explicit
        last = explicit[-1][0][0]
        primary = next(a for a in explicit if a[0][0] == last)
    else:
        implicit = [(u, seg) for u in units for seg in u[2] if seg[4] == 1]
        asks = implicit[:1]
        primary = asks[0] if asks else None

    # Topic: the strongest context clause, the one nearest the ask on ties.
    used = set()
    for u, seg in asks:
        for i in range(seg[0], seg[1]):
            used.add((u[0], i))
    topic, best = "", 0
    for u in units:
        for i, c in enumerate(u[1]):
            if (u[0], i) in used:
                continue
            phrase, n = topic_of(c)
            if n and n >= best:
                topic, best = phrase, n

    if primary is None:
        u = units[-1]
        focus = sentences[u[0]]
        subject = topic or _clean(" ".join(u[1]))
        return Parse(tuple(sentences), focus, "statement", subject, topic, ())

    out = []
    prev = ""
    for u, seg in asks:
        q, s = seg[2], seg[3]
        if s in _GENERIC:
            s = prev or topic
            if q == "explain" and topic:
                q2, s2, n2 = classify(topic)
                if n2 == 2 and q2 in ("comparison", "definition", "used_for", "list"):
                    q, s = q2, s2
        out.append((q, s))
        prev = s or prev
    pu, pseg = primary
    idx = asks.index(primary)
    qtype, subject = out[idx]
    focus = _LEAD.sub("", " ".join(pu[1][pseg[0]:]))
    if pu[3]:
        focus += " ?"
    return Parse(tuple(sentences), focus, qtype, subject, topic, tuple(out))
