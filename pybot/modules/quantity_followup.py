"""Quantity follow-ups answered from the last reply: "how long does that take?", "how often should
I do it?", "how much does that cost?", "how many sets should I do?", "what temperature?".

    "My kettle is full of limescale, how do I get rid of it?" -> "... let it sit for an hour. ..."
    "How long does that take?" -> "About an hour. Bring it to a boil and let it sit for an hour."

The answer is the clause of the last reply (or the one before it) that holds a quantity of the
asked kind: a duration, a frequency, a price, an amount, a count, a temperature or a distance. The
module steps aside on first turns, when no recent reply holds such a quantity, and when the ask
names something the conversation never mentioned ("how long does it take to become a pilot?"
after a reply about what pilots do), so the topic modules answer it instead.
"""

import re

from ..core.types import Candidate

_NUMW = (r"(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|"
         r"forty(?:-five)?|fifty|sixty|seventy|eighty|ninety|a hundred|hundred)")
_NUM = (r"(?:\d+(?:[.,]\d+)?(?:\s*(?:-|–|to|or)\s*\d+(?:[.,]\d+)?)?|" + _NUMW +
        r"(?:\s*(?:-|–|to|or)\s*" + _NUMW + r")?)")
_QUAL = (r"(?:(?:about|around|roughly|approximately|at least|up to|under|over|less than|more than|no more "
         r"than|no less than|another|a further|only|just|a good|a full|nearly|almost|usually|typically) )")
_SOME = r"(?:" + _NUM + r"|a few|a couple of|a couple|several|half an?|an?)"
_TIME_UNIT = r"(?:seconds?|minutes?|mins?|hours?|hrs?|days?|nights?|weeks?|months?|years?|decades?)"
_RATE = r"(?: (?:a|per|each|every) (?:day|night|week|month|year|session|side|time|workout))?"

_DURATION = re.compile(r"\b(?:" + _QUAL + r"?" + _SOME + r"[ -]" + _TIME_UNIT +
                       r"(?: or (?:two|so|more|longer))?" + _RATE +
                       r"|overnight|all day|all night)\b", re.I)
_FREQUENCY = re.compile(
    r"\b(?:" + _QUAL + r"?(?:once|twice|" + _NUM + r" times|a few times|several times|a couple of times|"
    r"once or twice|" + _NUMW + r" or " + _NUMW + r" times)(?: (?:a|per|each|every) "
    r"(?:day|night|week|month|year|season|hour|morning|evening)| daily| weekly| monthly| a day| a week)"
    r"|(?:" + _NUM + r"|a few|several|a couple of) (?:[\w-]+ )?(?:sessions?|days|nights|workouts|classes|runs|"
    r"visits|walks|meals|lessons|feeds|feedings|rides|swims) (?:a|per|each|every) (?:day|night|week|month|year)"
    r"|every (?:other |few |couple of |single |" + _NUM + r" )?" + _TIME_UNIT +
    r"|every (?:morning|evening|night|time you \w+|season|spring|fall|autumn|winter|summer)"
    r"|daily|weekly|monthly|yearly|annually|nightly|hourly|fortnightly|biweekly|quarterly"
    r"|each (?:day|night|week|month|year|morning|evening)|most days|once a \w+)\b", re.I)
_COST = re.compile(r"(?:\b" + _QUAL + r")?(?:[$£€]\s?\d[\d,.]*k?(?:\s*(?:-|–|to)\s*[$£€]?\s?"
                   r"\d[\d,.]*k?)?(?: (?:a|per|each) \w+)?|\b\d[\d,.]* (?:dollars|euros|pounds|bucks|cents)\b|"
                   r"\bfree\b)", re.I)
_AMOUNT = re.compile(r"\b" + _QUAL + r"?(?:" + _SOME + r"|half a|one or two|two or three)[ -](?:cups?|"
                     r"tablespoons?|tbsp|teaspoons?|tsp|grams?|g|kilograms?|kg|ounces?|oz|pounds?|lbs?|"
                     r"liters?|litres?|ml|milliliters?|glasses|glass|drops?|pinch(?:es)?|handfuls?|scoops?|"
                     r"servings?|portions?|pieces?|slices?|cloves?|gallons?|quarts?|pints?|inches|inch|cm|"
                     r"centimeters?|feet|foot|meters?|metres?|percent|calories|kcal|mg|milligrams?|doses?|"
                     r"pills?|tablets?|capsules?|layers?|coats?|bottles?|cans?|loads?)\b|\b\d+ ?%", re.I)
_TEMPERATURE = re.compile(r"\b" + _QUAL + r"?\d+(?:\s*(?:-|–|to)\s*\d+)? ?(?:° ?|degrees? )?"
                          r"(?:F|C|Fahrenheit|Celsius)\b(?: \(\d+(?:\s*(?:-|–|to)\s*\d+)? ?°? ?[FC]\))?")
_DISTANCE = re.compile(r"\b" + _QUAL + r"?" + _SOME + r"[ -](?:miles?|km|kilometers?|kilometres?|meters?|"
                       r"metres?|feet|foot|yards?|blocks?|steps)\b", re.I)
_COUNT = re.compile(r"\b" + _QUAL + r"?(?:" + _NUM + r"|a few|a couple of|several|a dozen)((?: [\w-]+){1,3})",
                    re.I)

# A duration that is only the "per" part of a rate ("twice a week", "30 minutes a day").
_RATE_BEFORE = re.compile(r"(?:times|once|twice|per|each|every|\d|" + _TIME_UNIT + r")\s*$", re.I)

# What the user asks for, read on the normalized ask clause.
_ASK_FREQUENCY = re.compile(r"\bhow (?:often|frequently|regularly|many times)\b|\bhow many (?:days|nights|times) "
                            r"(?:a|per|each|every) \w+|\bhow much (?:often|frequently)\b")
_ASK_DURATION = re.compile(r"\bhow long\b(?! ago)|\bhow much time\b|\bhow many (?:seconds|minutes|hours|days|"
                           r"nights|weeks|months|years)\b|\bhow soon\b|\bhow quickly\b|"
                           r"\bhow far (?:ahead|in advance|out|before|beforehand)\b")
_ASK_COST = re.compile(r"\bhow much\b(?:(?! time\b)[\w' ]){0,40}?\b(?:cost|costs|charge|charges|run|set me back|"
                       r"pay|spend|budget)\b|\bhow (?:expensive|pricey|cheap)\b|\bwhat (?:does|do|will|would|did) "
                       r"\w+ (?:\w+ )?cost\b|\bhow much (?:is|are|was|were) (?:it|that|this|they|those|these|one|a "
                       r"ticket|tickets|the tickets|entry|admission)\b|\bhow much money\b|\bwhat is the price\b|"
                       r"\bhow much do they go for\b")
_ASK_TEMPERATURE = re.compile(r"\bwhat temperature\b|\bwhich temperature\b|\bhow hot\b|\bat what temp|\bwhat "
                              r"(?:heat|oven temperature|temp)\b")
_ASK_DISTANCE = re.compile(r"\bhow far\b")
_ASK_AMOUNT = re.compile(r"\bhow much\b(?! time\b| money\b)")
_ASK_COUNT = re.compile(r"\bhow many (\w+)(?: and (\w+))?")

_KINDS = (("frequency", _ASK_FREQUENCY, _FREQUENCY), ("duration", _ASK_DURATION, _DURATION),
          ("cost", _ASK_COST, _COST), ("temperature", _ASK_TEMPERATURE, _TEMPERATURE),
          ("distance", _ASK_DISTANCE, _DISTANCE), ("amount", _ASK_AMOUNT, _AMOUNT), ("count", _ASK_COUNT, _COUNT))

_PATTERN = dict((k, p) for k, _, p in _KINDS)

# Words of an ask that name nothing: question words, pronouns, helpers, quantity and rate words.
_STOP = frozenset("""
    a about after again all also am an and any are as at be been before being both but by can could
    did do does doing done each else even every for from get gets getting go going had has have having
    he her hers him his how i if in into is it its just kind kinds least let like long lot many may
    me more most much must my need needed needs normally of often on once one or other our ours out
    over per really roughly say she should so some sort take takes taking than that the their them
    then there these they thing things this those time times to typically usually us very want was
    we were what when where whether which while who why will with would you your yours approximately
    around generally exactly frequently regularly soon quickly long longer last lasts lasting usual
    day days night nights week weeks month months year years hour hours minute minutes second seconds
    morning evening ok okay got great good sounds sound thanks thank cool nice interesting see makes
    sense helpful perfect alright right well oh question one last thing also wait hmm hey actually
    cost costs costing price pay spend money expensive cheap far temperature hot degrees ideally
    check use make put leave give wait start stop continue repeat expect allow aim normal average
    sit soak stay add
    until till ahead advance beforehand prior
    best recommended recommend suppose supposed tell know think guess try trying plan planning maybe
    yes yeah yep sure
""".split())
# Words that name nothing new for one kind of ask: "what temperature should the oven be?".
_GENERIC = {"temperature": frozenset(("oven", "heat", "set", "setti", "therm", "grill", "water"))}
_ANAPHORS = frozenset("it that this these those them they her him its their".split())
_SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(])")
_PAREN = re.compile(r"\s*\([^)]*\)")
_WORD = re.compile(r"[a-z]+")


# Words that mean the same thing in a quantity ask and its answer: "how long will it last?" is
# answered by "it stays good for 3 to 4 days", "in the freezer" by "frozen, it keeps a month".
_SAME = {"last": "keep", "lasts": "keep", "lasting": "keep", "keeps": "keep", "kept": "keep", "frozen": "freeze", "freezer": "freeze", "froze": "freeze",
         "freezing": "freeze", "fridge": "refrigerator", "refrigerated": "refrigerator",
         # Waiting the same way: "how long should it steep?" is answered by "leave it for 12 hours".
         "steep": "leave", "steeping": "leave", "soak": "leave", "soaking": "leave", "rest": "leave",
         "resting": "leave", "sit": "leave", "sitting": "leave", "stand": "leave", "leave": "leave"}
_NOT_ASKING = re.compile(r"\b(?:one )?last (?:question|thing|one)\b|\bat last\b")


def _stem(w):
    w = _SAME.get(w, w)
    for suf in ("ing", "ed", "es", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            w = w[:-len(suf)]
            break
    return w[:5]


def _stems(text):
    return {_stem(w) for w in _WORD.findall(_STAYS_GOOD.sub("keeps", text.lower()))}


_STAYS_GOOD = re.compile(r"\bstay(?:s|ed)? (?:good|fresh|safe)\b")
_STOP_STEMS = frozenset(_stem(w) for w in _STOP)


def ask_kind(focus):
    """(kind, stems of the counted nouns) for a quantity ask, or None: "how many sets and reps"
    -> ("count", {"set", "rep"}), "how often" -> ("frequency", set())."""
    for kind, ask, _ in _KINDS:
        m = ask.search(focus)
        if m:
            nouns = set()
            if kind == "count":
                nouns = {_stem(n) for n in m.groups() if n and n not in _STOP}
                if not nouns:
                    continue
            if kind == "duration":
                length = _ASK_LENGTH.search(focus)
                if length and not _stems(length.group("x")) & _TAKES_TIME:
                    return "distance", nouns  # "how long is the Nile?" asks for a length
                nouns = set(asked_units(focus))
            return kind, nouns
    return None


# "How long is X?" asks for a time only when X takes time: "how long is the flight / the wait /
# it", but "how long is the Nile / the Great Wall / a marathon?" asks for a length.
_ASK_LENGTH = re.compile(r"\bhow long (?:is|are|was|were) (?:the |a |an |this |that |these |those |its |their |"
                         r"your |my )?(?P<x>[a-z][a-z ]*)")
_TAKES_TIME = frozenset(_stem(w) for w in """
    it that this they them there too long flight flights trip drive ride journey commute movie film show
    episode season course program programme class lesson semester term degree process wait line queue hike
    walk run game match concert ceremony service life lifespan day night week month year shift break holiday
    vacation honeymoon pregnancy gestation warranty treatment recovery procedure surgery session workout nap
    cycle period phase stage delay layover stay visit tour cruise festival event party wedding meeting
    interview exam test quarantine training internship residency apprenticeship contract lease battery video
    song album speech podcast play musical performance winter summer spring fall autumn monsoon routine
""".split())


_UNITS = ("second", "minute", "hour", "day", "week", "month", "year")
_UNIT = re.compile(r"\b(second|minute|min|hour|hr|day|night|week|month|year)s?\b")


def _unit(word):
    return {"min": "minute", "hr": "hour", "night": "day"}.get(word, word)


def asked_units(focus):
    """The time units a "how many weeks/days/hours" ask accepts: the one it names and its
    neighbors ("how many weeks?" takes "5 to 10 days" or "2 months" too), else an empty set."""
    m = re.search(r"\bhow many (seconds|minutes|hours|days|nights|weeks|months|years)\b", focus)
    if not m:
        return frozenset()
    i = _UNITS.index(_unit(m.group(1)[:-1]))
    return frozenset(_UNITS[max(0, i - 1):i + 2])


_EVERY_BEFORE = re.compile(r"\b(?:every|each|per)(?: other| few| couple of)?\s*$", re.I)


def _matches(kind, nouns, text):
    """The quantity phrases of `kind` in `text`, as (start, end, phrase)."""
    out = []
    for m in _PATTERN[kind].finditer(text):
        phrase = m.group(0).strip()
        if kind == "duration" and re.match(r"(?:an?|each|per) ", phrase, re.I) and \
                _RATE_BEFORE.search(text[:m.start()]):
            continue
        if kind == "duration" and _EVERY_BEFORE.search(text[:m.start()]):
            continue  # "every 24 hours" says how often, not how long it takes
        if kind == "duration" and nouns and not {_unit(u) for u in _UNIT.findall(phrase.lower())} & nouns:
            continue  # "how many weeks?" wants weeks (or days, or months), not "20 to 30 minutes"
        if kind == "count" and not (_stems(m.group(1)) & nouns):
            continue
        out.append((m.start(), m.end(), phrase))
    return out


def _chunks(sentence):
    """The sentence cut into clauses at semicolons, colons and commas, parentheticals dropped. A
    list stays one clause: "Dense ones like potatoes, carrots, squash and beets take 30 to 45
    minutes" (items of three words or fewer after "like", "such as" or "including", or at the
    start of a clause, run on to the item that ends the list)."""
    s = _PAREN.sub("", sentence).strip().rstrip(".!?")
    out, seps = [], []
    for part in re.split(r"\s*[;:]\s+", s):
        merged, in_list = [], False
        for p in (p for p in re.split(r",\s+", part) if p):
            words = p.lower().split()
            short = len(words) <= 3
            tail = len(words) <= 5 and (words[0] in ("the", "a", "an") or "and" in words or "or" in words)
            if merged and (in_list or tail or len(merged[-1].split()) <= 3 or
                           short and _LIST_HEAD.search(merged[-1])):
                merged[-1] = merged[-1] + ", " + p
                in_list = short
            else:
                merged.append(p)
                in_list = False
        seps.extend(["; "] + [", "] * (len(merged) - 1))
        out.extend(merged)
    return out, seps


_LIST_HEAD = re.compile(r"\b(?:like|such as|including|especially)\b", re.I)
_RANGE = re.compile(r"\b\d+ ?(?:to|-|\u2013|or) ?\d+\b")


def _question_words(turn_sentences):
    """The words of the sentences that ask something, leaving out reactions ("That sounds easy.")."""
    asks = [s for s in turn_sentences if "?" in s or s.split()[:1] and s.split()[0] in _ASK_START]
    return " ".join(asks or turn_sentences[-1:])


_ASK_START = frozenset("how what which when where who why and so also do does is are can could should".split())


def _content(text, nouns):
    """Stems of the words in the ask that name something ("roast", "walk", "filter")."""
    text = _STAYS_GOOD.sub("keeps", _NOT_ASKING.sub(" ", text))
    words = [w for w in _WORD.findall(text) if (w not in _STOP or w in _SAME) and w not in _ANAPHORS and len(w) > 2]
    return {_stem(w) for w in words} - nouns


def _pick(reply, kind, nouns, content, travel=False):
    """(clause text, quantity phrases) from the sentence of `reply` that best answers the ask:
    the clause holding the quantity, with the clauses right after it that add a related one."""
    best = None
    sentences = _SENTENCE.split(reply.strip())
    for i, sentence in enumerate(sentences):
        chunks, seps = _chunks(sentence)
        hits = [_matches(kind, nouns, c) for c in chunks]
        for j, h in enumerate(hits):
            if not h:
                continue
            first = j
            while first > 0 and _LEANS_BACK.match(chunks[first]):
                first -= 1
            span = " ".join(chunks[first:j + 1])
            key = (len(content & _stems(span)), len(content & _stems(sentence)), -i, -j)
            if best is None or key > best[0]:
                best = (key, chunks, seps, hits, first, j)
    if best is None:
        return None
    key, chunks, seps, hits, first, j = best
    if content and not key[1] and content - _stems(reply):
        return None
    other = {"duration": "frequency", "frequency": "duration"}.get(kind)
    last = j
    k = last + 1
    while k < len(chunks):
        related = hits[k] or (other and _matches(other, set(), chunks[k])) or _RANGE.search(chunks[k])
        if related:
            last = k
        elif not (_LEANS_BACK.match(chunks[k]) and k + 1 < len(chunks)):
            break
        k += 1
    text = chunks[first] + "".join(seps[k] + chunks[k] for k in range(first + 1, last + 1))
    text = _AND.sub("", text)
    phrases = [ph for h in hits[first:last + 1] for _, _, ph in h]
    i = -key[2]
    after = sentences[i + 1] if last == len(chunks) - 1 and i + 1 < len(sentences) else ""
    near = " ".join(sentences[max(0, i - 1):i + 1])
    if not _for_the_ask(kind, content, text, ". ".join(chunks[last + 1:] + sentences[i + 1:]), travel, near):
        return False  # the quantity belongs to another step: an older reply's would fit even less
    return text, phrases, after


# Steps of a job, each with its own time: a clause about one of them does not answer an ask
# about another ("let the batter rest 5 to 10 minutes" is not how long pancakes take to cook).
_WAITS = frozenset(_stem(w) for w in """
    rest resting rested sit sitting soak soaking soaked stand standing cool cooling cooled chill chilling
    chilled marinate marinating rise rising proof proofing steep steeping settle settling thaw thawing thawed
    defrost defrosting leave leaving dry drying
""".split())
_COOK_VERBS = "cook bake fry grill roast simmer saute sear steam toast griddle"
_COOKS = frozenset(_stem(w) for w in """
    cook cooking cooked bake baking baked fry frying fried grill grilling grilled roast roasting roasted
    simmer simmering saute sauteing sauteed sear searing seared steam steaming steamed toast toasting griddle
""".split())
# A cooking step still to come: the verb opens a clause ("Cook on a buttered pan", "then bake"),
# so "a paste of baking soda" is not one.
_COOK_STEP = re.compile(r"(?:^|[.;:,!?]\s+|\b(?:then|and|and then|next)\s+)(?:" + "|".join(_COOK_VERBS.split()) +
                        r")\b", re.I)
_STEPS = _WAITS | _COOKS | frozenset(_stem(w) for w in """
    freeze freezing frozen knead kneading mix mixing whisk whisking stir stirring blend blending boil boiling
    boiled preheat preheating heat heating heated microwave microwaving brew brewing charge charging charged
""".split())


# Things named after a step, not the step: "baking soda", "a baking sheet".
_NOT_A_STEP = re.compile(r"\bbaking (?:soda|powder|sheet|sheets|dish|tray|pan|paper|mix)\b", re.I)


def _for_the_ask(kind, content, clause, rest, travel=False, near=""):
    """Whether the quantity in `clause` belongs to what the user asks about: the clause names the
    thing asked ("how often should I brush her teeth?" -> "brush her teeth a few times a week"),
    not another step of the job ("let the batter rest 5 to 10 minutes" is not how long pancakes
    cook), and a bare "how long does that take?" never gets a waiting step that the cooking still
    follows. A travel-time ask needs a travel clause, not "plan three days in Rome"."""
    have = _stems(_NOT_A_STEP.sub(" ", clause))
    steps = have & _STEPS
    asked = content | _COOKS if _stem("cook") in content else content  # "bake for 30 minutes" cooks it
    if content and not (asked & have):
        # "It runs about 6,650 km" names the Nile through "it", unless it is a step of the job.
        if steps or not _ANAPHORS & set(_WORD.findall(clause.lower())) or not asked & _stems(near):
            return False
    if asked & _STEPS and steps and not (asked & steps):
        return False
    if kind == "duration" and not content and steps & _WAITS and _COOK_STEP.search(rest.strip()):
        return False
    if travel and not _TRAVEL_CLAUSE.search(clause):
        return False
    return True


# How long the trip itself takes: "how long does it take to get there?", "how long is the flight?"
_ASK_TRAVEL = re.compile(r"\b(?:get|getting|go|fly|flying|drive|driving|travel|traveling|travelling|commute|"
                         r"take the (?:train|bus|ferry))(?: (?:there|here|back|to|from|by))\b|\b(?:flight|"
                         r"flights|drive there|reach it|arrive)\b")
_TRAVEL_CLAUSE = re.compile(r"\b(?:fly|flying|flight|flights|drive|driving|train|trains|bus|buses|ferry|car|by "
                            r"air|nonstop|non-stop|direct|journey|commute|away|ride|transfer|layover|by road|by "
                            r"rail)\b", re.I)
# A second question in the same message ("..., and what kind should I use?") wants the plain reply,
# which can answer both halves.
_PIECES = re.compile(r"[,;:]\s+(?:and |or |but |also )?|\s+(?:and|or|also)\s+(?=(?:what|which|where|who|why|"
                     r"when|is|are|do|does|should|can|could|will|would)\b)")
_OTHER_ASK = re.compile(r"^(?:and |also |or |plus |but |so )*(?:what|which|where|who|why|when|is there|are there|"
                        r"is it|are they|do i|does it|should i|can i|could i|do you|will it|would it)\b")


def _two_part(sentences):
    """Whether the message asks something besides the quantity."""
    for sentence in sentences:
        for piece in _PIECES.split(sentence.strip(" ?")):
            if _OTHER_ASK.match(piece) and not ask_kind(piece) and not piece.startswith("what about"):
                return True
    return False


_LEANS_BACK = re.compile(r"^(?:like|or|but|which|ideally|especially|depending|usually|typically|plus|about|around|"
                         r"roughly|for|until|up to|at least|or so|with|without|while|whereas)\b", re.I)
_TAKES = re.compile(r"\b(?:take|takes|took|last|lasts)\b")
# A sentence that is the next step of the same job: "Pour it out, scrub ... and rinse."
_NEXT_STEP = re.compile(r"^(?:pour|rinse|wipe|drain|scrub|wash|dry|remove|serve|repeat|flip|turn|cover|stir|"
                        r"strain|hang|let it (?:cool|dry|rest)|leave it to (?:cool|dry))\b[^.!?]*[.!]?$", re.I)
# "Yes, a 10 to 20 minute nap..." answered a yes-no ask; the quantity ask wants the rest.
_YES = re.compile(r"^(?:yes|no|yeah|sure|absolutely|definitely|of course),? ", re.I)
_AND = re.compile(r"^(?:and|then|and then|so|plus) ", re.I)


def _lead(phrase, focus):
    """A short direct answer to a duration ask: "It takes about an hour.", "About 20 minutes."."""
    if re.match(_QUAL, phrase + " ", re.I):
        return phrase[0].upper() + phrase[1:] + "."
    if re.search(r"\btakes?\b", focus):
        return "It takes about " + phrase + "."
    return "About " + phrase + "."


def answer(focus, sentences, history):
    """The reply to a quantity follow-up, as (text, score), or None. `focus` is the normalized ask
    clause, `sentences` the message's normalized sentences, `history` the (message, reply) pairs."""
    found = ask_kind(focus)
    if not found or not history:
        return None
    kind, nouns = found
    if _two_part(sentences or (focus,)):
        return None
    asked = _question_words(sentences or (focus,))
    content = _content(asked, nouns) - _GENERIC.get(kind, frozenset())
    talk = _stems(" ".join(u + " " + r for u, r in history[-2:]))
    if _stem("cook") in content - talk:  # "how long do I cook it?" after "Bake at 450 F for 30 minutes"
        content = (content - {_stem("cook")}) | (talk & _COOKS)
    if content - talk:
        return None
    picked = None
    for back in range(1, min(2, len(history)) + 1):
        picked = _pick(history[-back][1], kind, nouns, content, bool(_ASK_TRAVEL.search(asked)))
        if picked is not None:
            break
    if not picked:
        return None
    clause, phrases, after = picked
    if len(clause) < 12 or len(clause) > 330:
        return None
    clause = _YES.sub("", clause) or clause
    text = clause[0].upper() + clause[1:]
    if kind == "duration" and not content and len(set(p.lower() for p in phrases)) == 1 and \
            (_TAKES.search(focus) or len(focus.split()) <= 3):
        if _NEXT_STEP.match(after) and len(text) + len(after) < 300:
            text += ", then " + after[0].lower() + after[1:].rstrip(".!")
        text = _lead(phrases[0], focus) + " " + text
    text += "."
    anaphoric = bool(_ANAPHORS & set(asked.split()))
    # "How much water do I need?" after "use about 1 1/2 cups of water per cup of rice": the clause
    # names all the ask names, so it answers it as surely as "how long does that take?".
    named = content and content <= _stems(clause)
    score = 0.86 if (anaphoric or not content or named) else 0.45
    return text, score


_busy = []   # non-empty while this module ranks the others, so a nested call returns nothing
# Greetings and request words in the user's messages, which name no topic.
_CHAT = frozenset(_stem(w) for w in "hi hello hey tip tips idea ideas help advice suggestion suggestions name "
                  "here please wondering".split())


def _covered(turn, ctx, kind, nouns, content, anaphoric):
    """Whether the reply this turn gets without this module already answers the ask with a
    quantity of its kind: "how often should I water them?" gets the houseplant entry's "about
    once a week", and the contextual layer can say "3 to 4 times a week", which says more than a
    clause of the last reply repeated. That reply is the contextual layer's choice with this
    module busy (pybot/memory/followup.py: the plain best, or the contextual reply when the plain
    one ignores the conversation), worked out the same way whether or not that layer is ranking
    right now, so every call for a turn agrees. A plain pick must be specific (score 0.5 or more,
    no fallback); any pick must be new (no earlier reply) and on the topic: it names what the ask
    names, or, for an ask that points back ("these exercises", "how long does that take?"),
    shares two words with the last exchange. The modules get a fresh Context with the turn's
    seed, so the Bot's own rng is left as it was."""
    from ..core.types import Context
    from ..memory import followup
    best, contextual = followup.choose(turn, Context(ctx.seed, ctx.memory, ctx.history), "conversation")
    if best is None:
        return False
    # The layer proposes a contextual reply above everything (a topic tip, "fitness.flexibility",
    # included), so only a plain pick needs to be a specific answer.
    if not contextual and (best.score < 0.5 or best.module in ("fallback", "core.fallback")):
        return False
    if best.text in {r for _, r in ctx.history} or not _matches(kind, nouns, best.text):
        return False
    if best.module == "no_repeat":
        return False  # the ask led back to the entry the last reply came from: its clause is the answer
    user, reply = ctx.history[-1]
    have = _stems(best.text)
    # It must stay in the conversation: the daily fluid guide after rice tips comes from an area no
    # reply so far came from, so it answers another question than "how much water do I need?" or
    # "how long should it sit after?". A stretching tip after a flexibility reply stays. A pick
    # with no area must name something the user brought up before.
    seen = frozenset().union(*[p[3] for p in followup._picked(ctx, "conversation")])
    mine = followup.areas(best)
    if mine and seen and not mine & seen:
        return False
    topic = _stems(" ".join(u or "" for u, _ in ctx.history[-2:])) - _STOP_STEMS - _CHAT
    if not mine and topic and not topic & have:
        return False
    talk = _stems((user or "") + " " + (reply or "")) - _STOP_STEMS
    return bool(content & have) or (anaphoric or not content) and len(talk & have) >= 2


class QuantityFollowUp(object):
    name = "quantity_followup"
    keywords = frozenset(("long", "often", "frequently", "regularly", "much", "many", "far", "temperature",
                          "hot", "expensive", "pricey", "cost", "soon", "quickly"))
    priority = 3

    def propose(self, turn, ctx):
        if not ctx.history or _busy:
            return []
        focus = turn.focus or turn.text
        got = answer(focus, turn.sentences, ctx.history)
        if not got:
            return []
        kind, nouns = ask_kind(focus)
        asked = _question_words(turn.sentences or (focus,))
        content = _content(asked, nouns) - _GENERIC.get(kind, frozenset())
        _busy.append(1)
        try:
            if _covered(turn, ctx, kind, nouns, content, bool(_ANAPHORS & set(asked.split()))):
                return []
        finally:
            _busy.pop()
        # The note's head names this module, which pybot/memory/followup.py counts as no area of
        # its own: the reply quotes the conversation, so the contextual layer keeps it. Its tail
        # names the clause, so a second quantity ask ("how often do I feed it?", then "how many
        # days until it's ready?") is not taken for a repeat of the first by no_repeat.
        slug = "_".join(re.findall(r"[a-z0-9]+", got[0].lower())[:6])
        return [Candidate(got[0], got[1], note="quantity_followup.last_reply." + slug)]


MODULE = QuantityFollowUp()
