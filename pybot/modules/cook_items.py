"""Cooking items by what the ask wants: one named ingredient or home dish and one aspect of it, such
as how long or how hot to cook it, how to tell it is done, which cheese, oil, cut or pan to use, how
to season it, how to store, freeze or ripen it, or whether to make it ahead.

Tables live in pybot/knowledge/cooking/items_*.py as ITEMS rows (layout in docs/cooking.md):
- `names`: regexes on the normalized text that name the item (`~` is a gap of up to four words);
  `not`: regexes for other senses (browser cookies, Turkey the country, pie charts).
- `dish`: True for things being cooked, so "which cheese for lasagna" asks the lasagna row before
  the cheese row; plain ingredients (cheese, flour, butter) leave it out.
- `keys`: the words the router needs to run the module for the row (every word form its names use).
- `words`: other words an ask about the item may use without making it a different ask.
- one cell per aspect (the names in ASPECTS). A cell is a reply, or a list of (regex, reply) pairs
  tried in order against the message, where "" is the default. For method-sensitive aspects the
  default only answers when the message names no cooking method, so "How long do I grill salmon?"
  never gets the oven time.

The aspect is looked for in the ask clause (Turn.focus) and decided by table order, so "How long can
I freeze it?" is a freezing ask, not a cooking-time one. The item may be named in the ask or before
it ("I'm making chili tonight. Can I freeze the leftovers?"); rows named in the ask are tried first.
The module stays out when the row has no cell for the aspect, and when the ask names something the
cell does not cover (leftover content words), so the knowledge entries keep those asks.
"""

import re

from ..core import registry
from ..core.types import Candidate
from ..understanding import focus as _focus
from ..understanding.common_words import COMMON

SCORE = 0.8        # a named aspect of a named food, above the general recipe and method entries (0.57-0.79)
SCORE_DONE = 0.93    # doneness of a named food, above the all-meats temperature list (0.92)

GAP = r"(?:[\w']+ ){0,4}"


def _rx(patterns):
    if not patterns:
        return None
    return re.compile(r"(?:^| )(?:" + "|".join("(?:%s)" % p.replace("~", GAP) for p in patterns) + r")(?= |$)")


# "Chewy instead of crunchy" asks for a texture, not a swap.
NOT_TEXTURE = (r"(?! (being |getting )?(crunchy|crispy|crisp|soft|chewy|cakey|fudgy|dry|hard|flat|thin|thick|fluffy|"
               r"dense|mushy|soggy|gluey|gummy|rubbery|lumpy|watery|runny|tough|sticky|creamy|grainy|icy|raw|burnt|frying|deep frying|"
               r"baking|boiling|grilling|takeout|take out|eating out))")

# Aspects in precedence order: the first one the ask names decides.
ASPECTS = [
    ("freeze", [r"freez(e|es|ing|able)", r"in (the|my|a) freezer", r"freezer (bag|bags|life|safe)"]),
    ("reheat", [r"reheat\w*", r"re heat\w*", r"warm ~up", r"heat ~(back )?up"]),
    ("keeps", [r"how long ~(last|lasts|keep|keeps|stay|stays|be good|is good|are good|good for|be kept|be stored|"
               r"be left|sit out|stay good|stay fresh|be refrigerated|in the fridge|in the refrigerator)",
               r"shelf life", r"how many days", r"expir\w*", r"use by", r"best before", r"sell by",
               r"still (good|ok|okay|fine|safe)"]),
    ("bad", [r"(gone|go|going|went|goes|turned|turning|gotten|got) (bad|off|rancid|sour|moldy|mouldy)", r"spoil\w*",
             r"rotten", r"mou?ld", r"mou?ldy", r"slimy",
             r"smell(s|ing)? (kind of |kinda |sort of |a (little )?(bit )?|slightly |really |very |pretty )?"
             r"(funny|weird|bad|off|sour|strange|fishy|like (vinegar|alcohol|ammonia))",
             r"(is|are) (it|they|\w+) (still )?fresh"]),
    ("soften", [r"soften\w*", r"come to room temperature", r"bring ~to room temperature"]),
    # "Keep it from sticking or burning" asks for a texture, not storage.
    ("store", [r"stor(e|es|ing|ed|age)",
               r"keep ~(fresh|fresher|crisp|longer|from(?! (stick\w*|burn\w*|spread\w*|sink\w*|crack\w*|clump\w*|"
               r"fall\w* apart|break\w* apart|curdl\w*|overcook\w*|boil\w* over|dry\w*|(?:turn|get|go|becom|com)\w* (?:out )?"
               r"(?:dry|tough|rubbery|soggy|mushy|hard|chewy|stringy|gummy|gluey|sticky|lumpy|watery|grainy|icy|slimy))))",
               r"last longer", r"stay fresh\w*",
               r"refrigerat\w*", r"(in|on) the (fridge|refrigerator|counter|pantry)", r"leave ~out",
               r"room temperature", r"turn\w* brown", r"(from|stop\w*|prevent\w*) ~brown\w*", r"wilt\w*"]),
    ("ripe", [r"ripe", r"ripen\w*", r"ripeness", r"unripe",
              r"(pick|picking|choose|choosing|select|selecting|buy|buying|find|finding) (out )?(a |the )?"
              r"(good|ripe|sweet|perfect|best) \w+"]),
    ("ahead", [r"(make|prep|prepare|cook|assemble|bake) ~(ahead|in advance|the (day|night) before|beforehand)",
               r"ahead of time", r"make ahead", r"in advance"]),
    ("swap", [r"instead of" + NOT_TEXTURE, r"substitut\w*", r"replace\w*", r"replacement", r"in place of",
              r"alternative to", r"(do not|did not|does not) have", r"(ran|run|out) out of", r"swap\w*"]),
    ("peel", [r"peel\w*"]),
    ("wash", [r"wash\w*", r"rins(e|es|ed|ing)", r"clean (it|them|the \w+)"]),
    ("tears", [r"cry\w*", r"tears", r"teary", r"eyes (water|watering|sting|burn)"]),
    ("thicken", [r"thick(en|er|ening)?", r"too (thin|runny|watery)", r"runny", r"watery"]),
    ("ingredients", [r"(what|which) ingredients", r"ingredients", r"what (do|will|would|should) (i|we|you) need (to make|for)",
                     r"what (goes|should go|to put|should i put|can i put|do i put) (in|into)", r"made (of|from|with)"]),
    ("toppings", [r"toppings?", r"(top|garnish) (it|them|\w+) with", r"what (to|should i|can i|do i) put on"]),
    ("done", [r"(is|are|it is|they are|its|it has|they have) (cooked through|baked through|done|cooked|ready|set)",
              r"(know|tell|check|see) (when|if|whether)", r"doneness", r"internal temp\w*", r"undercooked",
              r"cooked (all the way )?through", r"(when|how) (is|are) (it|they|\w+) (done|ready)", r"when to flip"]),
    ("time", [r"how long", r"how much time", r"how many (minutes|hours|mins)",
              r"(cooking|baking|roasting|grilling|frying|boiling|cook|bake|roast) times?", r"time (and|or) temp\w*",
              r"minutes per (pound|lb|kilo|kg)"]),
    ("temp", [r"(what|which) (temperature|temp|heat|setting)", r"how hot", r"temperature", r"temp", r"degrees",
              r"(high|medium|low) heat"]),
    ("amount", [r"how much (water|liquid|broth|stock|salt|oil|\w+ (should|do|will|would) (i|we) (make|cook|buy|get))",
                r"ratio", r"how many cups", r"per person", r"per guest", r"for (\d+|two|three|four|five|six|eight|ten|"
                r"twelve|twenty) (people|guests|adults)"]),
    ("use", [r"(what|which) (kind|kinds|type|types|sort|sorts|cut|cuts|variety|varieties|brand|brands) of",
             r"(what|which) ~(should|do|can|would|could) (i|we|you) (use|buy|get|choose|pick|put|add)",
             r"(what|which) ~(is|are|works?) (the )?(best|better|good)", r"best ~(to use|for (it|them|this|that))",
             r"(what|which) ~to use", r"(what|which) \w+ (goes|go) (into|in)"]),
    ("season", [r"seasonings?", r"(how|what) ~season", r"season (it|them|this|that|the|my|our)", r"spices?",
                r"spice ~up", r"herbs?", r"marinades?", r"(dry )?rubs?", r"glaze", r"(more|add|extra|some|of|the) "
                r"flavou?r\w*", r"flavou?rful", r"bland"]),
    ("serve", [r"serve ~with", r"(goes|go|going|pairs?|paired|pairing) (\w+ ){0,2}with", r"side dish\w*", r"sides?",
               r"accompan\w*"]),
    ("texture", [r"(crisp|crispy|crispier|crunchy|crunchier|juicy|juicier|tender|moist|moister|fluffy|fluffier|chewy|"
                 r"chewier|creamy|creamier|flaky|fudgy|fudgier|gooey)",
                 r"(dry|soggy|mushy|sticky|tough|rubbery|gummy|gluey|lumpy|greasy|dense|grainy|flat|chewy|hard|"
                 r"burnt|burn|burns|burned|burning|stuck)( out)?",
                 r"(stick|sticking|sticks|stuck|clump|clumps|clumped|clumping|spread|spreads|spreading|sink|sinks|"
                 r"sank|crack|cracks|cracked|cracking|"
                 r"fall apart|falls apart|falling apart)"]),
    ("method", [r"best (way|method|technique)", r"how (should|do|can|would) (i|we|you) (cook|prepare)",
                r"how to (cook|prepare)", r"(what|which) is the (best |easiest )?(way|method)"]),
]

# Aspects whose answer depends on the cooking method: a list cell's "" default only answers when the
# message names none.
METHOD_ASPECTS = frozenset(("time", "temp", "texture", "method"))
# A row without the asked cell can lend another: "What temperature?" takes the cooking-time cell.
FALLBACK = {"temp": ("time",), "bad": ("keeps",), "store": ("keeps",), "keeps": ("store",), "method": ("time",)}
# Asks where the dish being made is the subject rather than the ingredient being chosen.
DISH_FIRST = frozenset(("use", "ingredients", "season", "serve", "toppings", "amount", "time", "temp", "done",
                        "texture", "method", "ahead", "thicken"))

METHODS = _rx([r"bak(e|es|ed|ing)", r"oven", r"roast\w*", r"broil\w*", r"grill\w*", r"bbq", r"barbecu\w*",
               r"smok(e|ed|er|ing)", r"fr(y|ies|ied|ying)", r"pan ?fr\w*", r"deep fr\w*", r"air ?fr\w*", r"skillet",
               r"saut\w*", r"sear\w*", r"stir ?fr\w*", r"boil\w*", r"simmer\w*", r"poach\w*", r"steam\w*", r"blanch\w*",
               r"microwav\w*", r"slow cook\w*", r"crock ?pot", r"instant pot", r"pressure cook\w*", r"sous vide",
               r"rice cooker", r"stove ?top", r"on the stove", r"brais\w*", r"scrambl\w*"])

# Asks about something no cell answers: thawing, marinating, resting, dough rising, pets and babies.
BLOCK = _rx([r"thaw\w*", r"defrost\w*", r"marinat\w*", r"brin(e|es|ed|ing)", r"rest(ing)? (it|them|the)", r"let it rest",
             r"soak\w*", r"rise", r"rising", r"proof\w*", r"ferment\w*", r"dehydrat\w*", r"can(ning|ned)",
             r"dogs?", r"puppy", r"puppies", r"cats?", r"kittens?", r"pets?", r"parrots?", r"hamsters?", r"rabbits?",
             r"birds?", r"horses?", r"chickens? (lay|coop)", r"backyard chickens", r"hens?",
             r"bab(y|ies)(?! (spinach|carrots?|potatoes|back|bella|kale|arugula|corn|greens|bok choy))", r"toddlers?",
             r"infants?", r"pregnan\w*", r"breastfeed\w*", r"allerg\w*", r"diabet\w*",
             # Cooked food that sat out: the 2-hour rule (cooking.safety.sit_out), not its fridge life.
             r"left (it |them )?(out|on the (stove|stovetop|counter))", r"sat out", r"out (all night|overnight)",
             r"(stove|stovetop|counter) (all night|overnight)", r"forgot to (refrigerate|put (it|them) in the fridge)"])

# An ask that only points back at what the message said before it (what went wrong, why, how do I fix
# it, any tips): the statement carries the aspect, as in a dish that came out mushy, flat or too runny.
_PRON = r"(?:it|this|that|them|these|those|they)"
VAGUE_ASK = re.compile(
    r"^(?:(?:so|and|but|ok|okay|please|honestly) )?(?:"
    r"what (?:went|is going|has gone|could have gone|might have gone|goes) wrong(?: with %(p)s)?"
    r"|what (?:did|do|am|have|could|might|was|is) i (?:be )?(?:do|doing|done|did|mess|messing|messed) (?:wrong|up)"
    r"|what (?:happened|is happening|is wrong|is going on)(?: with %(p)s)?"
    r"|why(?: is %(p)s| does %(p)s(?: keep)? happen(?:ing)?| did %(p)s happen| does %(p)s keep happening"
    r"| does %(p)s do %(p)s| is %(p)s happening| do %(p)s do %(p)s)?"
    r"|what (?:causes|caused|could cause|is causing|would cause|might cause) %(p)s"
    r"|(?:how|what) (?:do|can|could|should|would) (?:i|we|you) (?:fix|save|rescue|stop|prevent|avoid|improve|"
    r"do about) %(p)s(?: from happening)?(?: next time)?"
    r"|how (?:do|can|could|should) (?:i|we) (?:get %(p)s right|do (?:it )?better|make %(p)s better)"
    r"|(?:can|could) (?:i|we|you) (?:fix|save|rescue) %(p)s"
    r"|(?:is|are) %(p)s (?:salvageable|fixable|ruined)"
    r"|(?:is|are) %(p)s (?:still )?(?:bad|spoiled|off|ok|okay|safe|fine)(?: to eat)?(?: or not)?"
    r"|is there (?:a|any) (?:way to fix %(p)s|fix|trick|secret)"
    r"|what (?:can|should|do|could) (?:i|we) do(?: about %(p)s)?(?: now| differently| next time)?"
    r"|any (?:tips|advice|ideas|suggestions|help)(?: for (?:fixing|preventing|avoiding) %(p)s)?"
    r"|tips|advice|help|help me|please help|what is the (?:secret|trick)"
    r")(?: here| now)?(?: \?)?$" % {"p": _PRON})

SEASON_NOUN = _rx([r"spices?", r"herbs?", r"seasonings?"])

# A swap anywhere in the message: "I ran out of ricotta. What cheese can I use?" is not the lasagna cheese ask.
SWAP = _rx([r"instead of" + NOT_TEXTURE, r"substitut\w*", r"replac(e|es|ed|ing|ement)", r"(ran|run) out of", r"swap\w*",
            r"in place of"])

_FILLER = frozenset("""
    i am im we you my our your me us it its it's they them their this that these those there here
    cook cooks cooking cooked make makes making made bake bakes baking baked roast roasting roasted fry frying
    fried grill grilling grilled boil boiling boiled steam steamed saute sauteing sauteed oven stove stovetop
    microwave fryer slow cooker crockpot pot pressure prepare preparing prepared serve serving served eat eating
    eaten dinner lunch breakfast brunch supper tonight today tomorrow later weekend family friends guests party kids
    morning mornings evening night overnight now drink drinks drinking
    recipe recipes dish dishes meal meals food foods batch homemade fresh raw whole piece pieces
    sure idea wondering wonder tip tips advice help long time minutes minute hours hour degrees temperature temp
    heat high medium low properly correctly perfectly right well enough exactly usually typically normally
    planning plan plans want wanted trying try tried need needed should would could might must also really actually
    just still some any much many thing things kind type sort way ways best better good great nice perfect
    first time never before ever again bit little lot lots quick quickly fast easy easily simple
    fridge freezer refrigerator counter container containers bag bags pan pans sheet tray dish
    cup cups pound pounds lb lbs ounce ounces grams kilo inch inches thick thin large small big size sized
    one two three four five six seven eight ten dozen half dozen couple few several
    afraid worried worry scared nervous unsure clue know knowing tell check
    happen happens instead without think thought keep kept getting turn turns turned come comes came
    leftover leftovers left over cooked uncooked safe safely ok okay fine
    like love loves enjoy want wants anyone everyone people person
    less more too very so always often sometimes every why what how when
    per side sides each through together middle center centre inside outside bottom top edges work works
""".split())


def _stem(w):
    for end in ("ing", "ed", "es", "s"):
        if w.endswith(end) and len(w) - len(end) >= 3:
            return w[:-len(end)]
    return w


_STOP = COMMON | _focus._VAGUE | _FILLER
_STOP_STEMS = frozenset(_stem(w) for w in _STOP)

_ASPECT_RX = [(name, _rx(rxs)) for name, rxs in ASPECTS]
_BAD_RX = dict(_ASPECT_RX)["bad"]
_STILL_OK = re.compile(r"\bstill (good|ok|okay|fine|safe)\b")
_rows = None


def _compile(raw):
    r = dict(raw)
    r["_names"] = _rx(r["names"])
    r["_not"] = _rx(r.get("not", ()))
    r["_words"] = frozenset(_stem(w) for w in r.get("words", "").split())
    for key, cell in list(r.items()):
        if isinstance(cell, list) and not key.startswith("_") and key not in ("names", "not"):
            r[key] = [(_rx([rx]) if rx else None, t) for rx, t in cell]
    return r


def _load():
    global _rows
    if _rows is None:
        rows = []
        for mod in registry.data_modules("pybot.knowledge.cooking"):
            rows.extend(_compile(raw) for raw in getattr(mod, "ITEMS", ()))
        _rows = rows
    return _rows


def _named(rows, ask, text):
    """[(row, match, in_ask)] for every row named in the message: rows named in the ask clause first,
    then rows named only before it, each by position (ties: table order, so narrow rows come first)."""
    found, seen = [], set()
    for where, in_ask in ((ask, True), (text, False)):
        hits = []
        for order, r in enumerate(rows):
            if r["id"] in seen:
                continue
            m = r["_names"].search(where)
            if m and not (r["_not"] and r["_not"].search(text)):
                hits.append((m.start(), -(m.end() - m.start()), order, r, m))
        hits.sort(key=lambda h: h[:3])
        taken = []
        for start, neg, order, r, m in hits:
            # A row named inside another row's longer name is that row's ingredient ("rice" in "fried rice").
            if any(t.start() <= m.start() and m.end() <= t.end() and t is not m for t in taken):
                continue
            taken.append(m)
            seen.add(r["id"])
            found.append((r, m if in_ask else None, in_ask))
        if ask == text:
            break
    return found


def _method_named(row, text):
    """True when the message names a cooking method outside the row's own name ("roast chicken")."""
    return bool(METHODS.search(row["_names"].sub(" ", text)))


def _cell(row, name, turn, ask):
    """(reply, aspect used, [matches of the chosen alternative's regex in the ask]) or None. A list
    alternative with an empty reply keeps the module out ("How long do I grill a whole chicken?")."""
    for alt in (name,) + FALLBACK.get(name, ()):
        cell = row.get(alt)
        if not cell:
            continue
        if not isinstance(cell, list):
            return cell, alt, []
        for rx, text in cell:
            if rx is None:
                if name in METHOD_ASPECTS and _method_named(row, turn.text):
                    continue
            elif not rx.search(turn.text):
                continue
            if not text:
                return None
            return text, alt, (list(rx.finditer(ask)) if rx is not None else [])
    return None


def _leftover(ask, spans, known):
    """Content words of the ask outside the matched spans that nothing else in the message or the row
    accounts for: what the ask names that the reply would not answer."""
    chars = list(ask)
    for m in spans:
        for i in range(m.start(), m.end()):
            chars[i] = " "
    return [w for w in "".join(chars).split()
            if w.isalpha() and w not in _STOP and _stem(w) not in _STOP_STEMS and _stem(w) not in known]


class CookItems(object):
    name = "cook_items"
    priority = 2
    _keywords = None

    @property
    def keywords(self):
        """Router words: each row's `keys`."""
        if self._keywords is None:
            self._keywords = frozenset(w for r in _load() for w in r["keys"].split())
        return self._keywords

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        rows = _load()
        text = turn.text
        ask = turn.focus or text
        if BLOCK.search(text) or SWAP.search(text):
            return []
        found = [(name, rx) for name, rx in _ASPECT_RX if rx.search(ask)]
        if not found and ask != text and VAGUE_ASK.match(ask) and text.endswith(ask):
            stated = text[:-len(ask)].strip()
            found = [(name, rx) for name, rx in _ASPECT_RX if rx.search(stated)]
            if found:
                ask = stated
        if not found:
            return []
        names = [n for n, _ in found]
        name = names[0]
        asked = name
        if name == "keeps" and _STILL_OK.search(ask) and _BAD_RX.search(text):
            name = "bad"  # "It smells kind of funny. Is it still okay?" asks whether it has spoiled
        if name == "temp" and "done" in names:
            name = "done"  # "What temperature should chicken be when it's done?"
        if name == "use" and "season" in names and SEASON_NOUN.search(ask):
            name = "season"  # "Which herbs should I add?" asks for the seasoning, not an ingredient to choose
        named = _named(rows, ask, text)
        if not named:
            return []
        if name in DISH_FIRST:
            named.sort(key=lambda x: not x[0].get("dish"))
        context = frozenset(_stem(w) for w in text.replace(ask, " ").split()) if ask != text else frozenset()
        aspect_spans = [m for _, rx in found for m in rx.finditer(ask)]
        method_spans = list(METHODS.finditer(ask))
        name_spans = [m for r, m, in_ask in named if m is not None]
        for row, m, in_ask in named:
            got = _cell(row, name, turn, ask) or (_cell(row, asked, turn, ask) if asked != name else None)
            if got is None:
                continue
            reply, used, alt_spans = got
            spans = aspect_spans + method_spans + name_spans + alt_spans
            if _leftover(ask, spans, context | row["_words"]):
                return []
            score = SCORE_DONE if used == "done" else SCORE
            return [Candidate(reply, score, self.name, "%s.%s" % (row["id"], used))]
        return []


MODULE = CookItems()
