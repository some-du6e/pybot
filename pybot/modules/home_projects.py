"""Home projects and rooms, by what the ask wants: "How long does it take to paint a bedroom?", "What
kind of paint should I use on kitchen cabinets?", "Should I lay vinyl plank myself or hire a pro?",
"How can I make my bathroom feel cozier?", "My kids are going to share a bedroom. Any ideas?".

Tables live in pybot/knowledge/home_projects/ (layout in docs/home.md):
- PROJECTS rows name a job (`names`: regexes on the normalized text, `~` is a gap of up to four
  words; `not`: other senses; `words`: words an ask about the job may use freely) and hold one
  reply per aspect: how, start, prep, plan, tools, which, time, cost, budget, mistakes, diy,
  safety, nodrill, worth, value, living, often, height, choose, ideas, yesno. No row answers "lifespan" ("How long does vinyl plank last?").
- ROOMS rows name a room or space and hold one reply per goal: renter, calm, cozy, comfort, bigger,
  brighter, shared, storage, organize, quiet, kids, accessible, pets, shade, update, functional,
  private, decorate, budget, small.

The project or room is looked for in the ask clause first, then in the whole message; the aspect
or goal comes from the ask clause, or from the whole message when the ask is bare ("Any tips?").
The module stays out when the row has no reply for what is asked, or when the ask names something
the reply does not cover ("How long should I wait between coats?" after "I'm painting my bedroom"),
so the knowledge entries that answer those keep them.
"""

import re

from ..core import registry
from ..core.types import Candidate
from ..understanding import focus as _focus
from ..understanding.common_words import COMMON
from . import follow_up
from .knowledge import FACT_ASKS

SCORE_ASPECT = 0.8  # a named aspect of a named job: above compare's general DIY-or-pro reply (0.78)
SCORE_HOW = 0.7     # the steps of a named job, below the knowledge entries written for one job's steps
SCORE_ROOM = 0.74   # a goal for a named room, above the general cozy, look-bigger and storage entries

GAP = r"(?:[\w']+ ){0,4}"

# The router needs one of these words; every row's names and every room name contain one.
KEYWORDS = frozenset("""
    paint paints painted painting repaint repaints repainted repainting coat
    shelf shelves shelving bookshelf bookshelves bookcase bookcases mirror mirrors gallery art artwork picture
    pictures photos frames prints posters curtain curtains drapes rod rods blinds shades shutters
    wallpaper wallpapering wallpapered drywall hole holes plaster dents cracks molding moulding moldings mouldings
    baseboards baseboard trim wainscoting batten beadboard
    flooring floor floors vinyl laminate lvp plank planks tile tiles tiling tiled retile hardwood parquet
    backsplash backsplashes caulk caulking recaulk recaulking caulked silicone grout grouting regrout regrouting
    fixture fixtures chandelier chandeliers pendant pendants sconce sconces
    remodel remodeling remodelling remodeled renovate renovating renovation renovations redo redoing gut gutting
    basement basements ikea flatpack pack assemble assembling assembled assembly
    raised bed beds deck decks decking patio patios balcony balconies porch terrace veranda
    bedroom bedrooms living lounge den kitchen kitchens bathroom bathrooms ensuite powder office study
    workspace nursery playroom kids kid's children's son's daughter's guest spare entryway entry
    entrance foyer hallway hall mudroom closet closets garage apartment studio flat condo dining laundry attic
    share shares shared sharing dorm cellar lanai rooftop wallpapers home house diy projects project refinish
    refinishing restore restoring strip stripping restain stain staining sand sanding yard yards backyard
    backyards garden gardens teen teenager teenager's teen's cabinetry island islands wall walls knock load bearing
    floor plan layout attic attics loft shed sheds pavers dimmer dimmers switch switches outlet outlets gfci toilet
    toilets fan fans paneling panelling panels pine soundproof soundproofing drums drum mantel mantels mantelpiece
    carpet carpets carpeting improvement improvements renovation renovations upgrades fixer addition extension
    sunroom improve improving modernize
""".split())

_ASPECTS = [
    # How long a floor or a coat of paint lasts is not how long the job takes; no row answers it.
    ("lifespan", [r"how long (\w+ ){0,5}(last|lasts|stay|stays|hold up|holds up|survive|survives)", r"lifespan",
                  r"life expectancy", r"how many years"]),
    ("time", [r"how long", r"how much time", r"how many (hours|days|weeks|months)", r"how (quickly|fast|soon)",
              r"(do|finish|done|complete|paint|install|lay|build|tile) (it |this |that |them |everything )?in (a|one|an) "
              r"(single )?(day|weekend|afternoon|evening)", r"timeline", r"time frame", r"take (long|forever)"]),
    ("budget", [r"(on|with|within|under) (a|my|our) (\w+ )?budget", r"budget friendly", r"cheap\w*", r"inexpensive\w*",
                r"affordabl\w*", r"without (spending|breaking the bank)", r"for (less|cheap)", r"low cost",
                r"cost effective\w*", r"sav(e|ing) money", r"frugal\w*", r"(little|not much|no) money"]),
    ("cost", [r"how much (does|do|will|would|should|did|might|could|is|are) " + GAP + r"(cost|costs|run|charge|set me back)",
              r"how much (money|to budget|should i budget|should i spend|to spend|to expect|is it)", r"costs?",
              r"costing", r"price\w*", r"pricey", r"expensive", r"how much (\w+ ){0,3}(charge|pay)"]),
    ("tools", [r"what (tools|supplies|equipment|stuff|things|gear|items)", r"(tools|supplies|equipment)",
               r"(what )?materials (do|will|would|should|must) (i|we|you) (need|buy|get|have)",
               r"what (do|will|would|should|must) (i|we|you) (need|buy|get|have)(?! to (know|consider|do|keep|think|watch"
               r"|look|be|avoid|plan))", r"what is needed", r"shopping list", r"need to (buy|get|have)(?! (it|this) done)"]),
    ("which", [r"what (kind|kinds|type|types|sort|sorts|brand|brands) of", r"what (kind|type|sort) (should|would|do|can) "
               r"(i|we|you) (use|buy|get|choose|pick|go with)", r"which (\w+ )?(paint|caulk|wood|primer|anchors?"
               r"|screws?|tiles?|grout|adhesive|glue|stain|finish|brush|brushes|roller|rollers|lumber|plywood|materials?"
               r"|products?|one|kind|type|brand|sealant|filler|underlayment|bulbs?)",
               r"(best|right|good|ideal|recommended) (\w+ )?(paint|caulk|wood|primer|anchors?|screws?|tiles?|grout|adhesive"
               r"|glue|stain|finish|brush|roller|lumber|plywood|material|product|sealant|filler|underlayment|bulbs?)(?! (job|way))",
               r"(paint|caulk|wood|primer|anchors?|stain|finish|sealant|grout|tile|material) (should|would|do|can|to) (i|we|you) "
               r"(use|buy|get|choose|pick)", r"what (paint|caulk|wood|primer|lumber|stain|finish|tile|grout|materials?|flooring) "
               r"(is|are|should|would|works?|work|to)", r"(best|good) materials?", r"which materials?",
               r"what materials? (\w+ ){0,2}(work|works|are|is|would|to use|should i use|hold up)",
               r"(replace|swap|switch) (it|them|this|that) (out )?(with|for)"]),
    ("mistakes", [r"mistakes?", r"pitfalls?", r"(what|things|anything) (\w+ ){0,2}(to |should i |i should |we should )?avoid",
                  r"(go|goes|went|going) wrong", r"what not to do", r"avoid\w*", r"errors?", r"(watch|look) out for"]),
    ("diy", [r"(myself|ourselves|on (my|our) own|by (myself|ourselves)|diy|do it yourself) or (hire|get|call|pay|use|have|go)",
             r"(hire|hiring|get|getting|call|calling|pay|paying|bring in|use) (a |an |the |some )?(pro|pros|professional"
             r"|professionals|contractor|contractors|handyman|electrician|plumber|painter|painters|installer|installers|tiler"
             r"|someone|somebody)", r"(hire|hiring) (\w+ )?(out|help)",
             r"(should|can|could|would) (i|we) (\w+ ){0,4}(myself|ourselves|on my own|on our own|by myself|diy)",
             r"(i|we) (can|could|should) (\w+ ){0,3}(myself|ourselves|on my own|on our own|by myself|diy)",
             r"(is|it is|how|would it be) (it |this |that )?(really |too )?(hard|difficult|easy|tricky|complicated|doable"
             r"|feasible|realistic|beginner friendly)", r"(hard|difficult|easy|tricky|complicated|doable|realistic) (to do"
             r"|for (a |an )?(beginner|novice|amateur|first timer)|diy|job|project|to diy)",
             r"(can|could) (i|we|a beginner|a novice|an amateur|anyone|someone|a homeowner) (really |actually )?(do|tackle"
             r"|handle|manage|pull off|attempt) (it|this|that)", r"diy friendly", r"(good|easy|simple|suitable) (diy|beginner"
             r"|first) (job|project|task)", r"diy (job|project|task) for (a |an )?(beginner|novice|first timer)",
             r"(need|require\w*) (a |an )?(pro|professional|electrician|plumber|contractor)"]),
    ("safety", [r"(is|are) (it |this |that |the paint |paint |they )?(safe|toxic|harmful|dangerous|bad)", r"safe (for|to|around)",
                r"non ?toxic", r"(zero|low|no) vocs?", r"vocs?", r"fumes", r"off ?gass\w*", r"pregnan\w*"]),
    ("nodrill", [r"without (drilling|nails|holes|making holes|damag\w*|a drill|screws|putting holes|marking)",
                 r"no (drill|drilling|nails|holes|damage)", r"(renter|rental|landlord) (friendly|safe|approved)",
                 r"in (a|my|our) (rental|rented \w+)", r"(i|we) (rent|am renting|are renting)", r"damag\w* (the )?walls?",
                 r"(command|adhesive) (strips|hooks)"]),
    ("worth", [r"(is|it is|would it be) (it |this |that )?(really )?worth", r"worth (it|the|doing|trying|the money|the effort)",
               r"good idea", r"pros and cons", r"(downsides?|drawbacks?|disadvantages?)"]),
    ("often", [r"how often", r"how frequently", r"every (how many|few) (years|months)", r"how many times a (year|month)"]),
    ("start", [r"(where|how) (do|should|can|would) (i|we) (even )?(start|begin)", r"where to (start|begin)",
               r"(not sure|do not know|unsure|no idea) where to (start|begin)", r"first steps?"]),
    ("prep", [r"prep", r"prepping", r"prepar\w*", r"(sand|sanding|prime|priming|primer) (\w+ ){0,3}(first|before)",
              r"(need|have) to (sand|prime|strip|clean|remove)", r"before (i|we|you) (start|begin|paint|install|lay|tile)",
              r"get (\w+ ){0,2}ready"]),
    ("plan", [r"(what|things|anything) (\w+ ){0,4}(consider|think about|keep in mind|plan for|look for|know)",
              r"consider\w*", r"keep in mind", r"(know|think about) before", r"factors"]),
    ("ideas", [r"ideas", r"options", r"inspiration", r"styles", r"designs", r"design", r"trends?", r"trendy",
               r"alternatives?", r"(easy|simple|quick|small|weekend|beginner) (home |house )?(improvements?|upgrades?|updates?"
               r"|fixes|changes)", r"(popular|trendy|common) (choices|ones|looks"
               r"|materials|kinds|types)", r"what (is|are) (popular|trendy|in style)",
               r"what (are|would be) (some|a few|good) (good|easy|simple|fun|quick|beginner|cheap|small)"]),
    ("value", [r"(add|adds|adding|increase|increases|boost|boosts|raise|raises) (\w+ ){0,3}(value|resale)",
               r"(best|good|highest|most) (return|roi|value)", r"worth the (money|investment)", r"pay (off|back)",
               r"(before|when|if|once) (you|i|we|they) (sell|list)( (it|the house|the home|my house|our house))?",
               r"(to|when|before) sell(ing)? (my|our|the|a) (house|home)", r"resale", r"buyers? (like|want|love)"]),
    ("living", [r"(while|and) (still )?living (in|there)", r"live (in|there) (during|while|through)",
                r"stay(ing)? (in the house|home) (during|while)"]),
    ("height", [r"how high", r"what height", r"how (far|much space|much room) (above|from|between|off)",
                r"how low"]),
    ("choose", [r"(decide|deciding|choose|choosing|pick|picking) (between|whether)", r"whether (to|i should|we should)",
                r"(should i|should we) (\w+ ){0,3}or (replace|refinish|reface|paint|repair|keep|buy new)",
                r"(refinish|reface|paint|repair|keep|fix|restore)\w* (\w+ ){0,5}or (just |simply )?(replace|buy new|get new)",
                r"(replace|buy new|get new) (\w+ ){0,5}or (just |simply )?(refinish|reface|paint|repair|keep|fix)"]),
    ("how", [r"how (do|can|should|would|could|will|might|does) (i|we|you|one|someone|a beginner|people)", r"how to",
             r"how (is|are) (it|this|that|they) done", r"(best|easiest|right|proper|correct|simplest|quickest|fastest|safest"
             r"|cleanest|neatest|smartest|good) (way|ways|method|methods|approach|technique)",
             r"(the )?(steps|process|procedure|instructions)", r"step by step", r"walk me through", r"guide",
             r"(any|some|got|need|give me|have|your|share|offer) (\w+ ){0,2}(tips|advice|pointers|suggestions|recommendations"
             r"|guidance|tricks)", r"tips", r"advice", r"suggestions", r"recommendations",
             r"(where|how) (do|should|can|would) (i|we) (even )?(start|begin)", r"where to (start|begin)",
             r"(not sure|do not know|unsure|no idea|wondering) (where|how|what)", r"help( me)?( with)?", r"go about",
             r"what (do|should|can) (i|we) do"]),
]

# A missing cell borrows another: a which-paint ask can take the tools list, "is it worth it" the DIY verdict.
ASPECT_FALLBACK = {"start": ("how",), "prep": ("how",), "plan": ("how",), "budget": ("cost",), "worth": ("diy",),
                   "which": ("ideas",), "tools": ("which",), "choose": ("worth",)}

# Goals, in the order they win when an ask has several: renter changes every answer in a rental, and
# budget and small are constraints on another goal ("make my small bathroom look bigger on a budget").
_GOALS = [
    ("renter", [r"rent", r"renting", r"rental", r"renters?", r"(without (upsetting|annoying|angering|bothering) "
                r"(my |the |our )?)?landlords?", r"lease", r"(security )?deposit",
                r"without (drilling|damag\w*|nails|holes|painting|making holes)", r"no (drilling|holes|nails)",
                r"(not|never) allowed to (paint|drill)", r"removable", r"temporary"]),
    ("calm", [r"calm\w*", r"relax\w*", r"peaceful", r"serene", r"tranquil", r"zen", r"spa like", r"spa", r"restful",
              r"luxur\w*", r"high end", r"upscale", r"hotel like", r"boutique hotel",
              r"soothing"]),
    ("cozy", [r"cozier", r"cosier", r"cozy", r"cosy", r"inviting", r"welcoming", r"homey", r"homier", r"homely", r"hygge",
              r"snug", r"warm(er)? and (inviting|cozy|cosy|welcoming|homey)", r"lived in", r"retreat", r"oasis",
              r"sanctuary", r"haven", r"escape", r"getaway"]),
    # Comfortable is cozy in a bedroom or guest room, but ergonomic in an office (home.room.home_office).
    ("comfort", [r"comfortable", r"comfier", r"comfy", r"more comfort"]),
    ("bigger", [r"bigger", r"larger", r"more spacious", r"spacious", r"roomier", r"open (it |the space |things )?up",
                r"less (cramped|small|tiny|claustrophobic)", r"make the most of", r"maximi[sz]e (the |my )?(space|room)",
                r"more space", r"(feel|feels|look|looks) (so )?(cramped|small|tiny|claustrophobic)"]),
    ("brighter", [r"brighter", r"lighter", r"more (natural )?light", r"(so|really|very|too|quite|pretty|kind of|always"
                  r"|super) dark", r"dark (and|room|rooms|apartment|hallway|basement|space|corner|kitchen|bathroom|bedroom"
                  r"|living room)", r"(feels|looks|is|seems) dark", r"gloomy", r"dingy", r"no windows?", r"windowless",
                  r"brighten\w*", r"like a cave", r"cave like", r"not enough light", r"(little|no) (natural )?light"]),
    ("shared", [r"shar(e|es|ed|ing) (a |one |the |their |this )?(bed)?room", r"(two|both|three) (kids|boys"
                r"|girls|children|siblings|sisters|brothers) (in|sharing|share|to share)", r"bunk beds?"]),
    ("storage", [r"storage", r"store", r"storing", r"(fit|put|keep) (all )?(my |our )?(stuff|things|clothes|shoes|toys"
                 r"|towels|toiletries|tools|books)", r"(more|extra|enough) (space|room) for"]),
    # Organizing asks stay with the knowledge entries, which start with clearing out (keep, donate, toss),
    # as most answers to them do; a room needs its own "organize" cell to take one.
    ("organize", [r"organi[sz]\w*", r"clutter\w*", r"declutter\w*", r"messy", r"mess", r"tidy", r"tidier", r"neat",
                  r"neater"]),
    ("quiet", [r"quiet\w*", r"soundproof\w*", r"sound proof\w*", r"noise\w*", r"noisy", r"loud", r"echo\w*", r"muffle\w*",
               r"(absorb|dampen|block|reduce) (the )?(sound|noise)", r"acoustic\w*"]),
    ("kids", [r"kid (friendly|proof)", r"kidproof", r"child (proof|friendly|safe)", r"childproof\w*",
              r"baby ?proof\w*", r"toddler ?proof\w*", r"safe for (my |our |the |a |young )?(kids|toddler|toddlers|baby"
              r"|babies|children|little ones|grandkids)", r"safer for (kids|children|toddlers|a baby)"]),
    ("accessible", [r"accessib\w*", r"(aging|elderly|older|senior) (parents?|mom|dad|mother|father|relatives?|grandparents?"
                    r"|people|adults|in place)", r"elderly", r"seniors?",
                    r"wheelchair\w*", r"mobility", r"walker", r"disab\w*"]),
    ("pets", [r"pet (friendly|proof)", r"petproof", r"dog (friendly|proof)", r"cat (friendly|proof)",
              r"with (a |my |our |two |the )?(dog|dogs|cat|cats|puppy|kitten|pets)", r"safe for (my |our )?(pets|dog|cat)"]),
    ("shade", [r"(more |some |add |adding |get |for )shade", r"shade (it|from)", r"too (sunny|hot|bright)",
               r"block (the |out the )?sun", r"sun protection", r"(cover|shelter) from the sun"]),
    ("update", [r"moderni[sz]\w*", r"modern", r"updat\w*", r"dated", r"outdated", r"old fashioned", r"refresh\w*",
                r"makeover", r"facelift", r"spruce (it |this |things )?up", r"look (new|newer|nicer|better|fresh)",
                r"nicer", r"revamp\w*", r"transform\w*", r"grown ?up", r"more mature", r"teen friendly"]),
    ("functional", [r"functional", r"function better", r"more efficient", r"practical", r"work better", r"workflow",
                    r"usable", r"more useful", r"ergonomic\w*", r"productive"]),
    ("private", [r"privacy", r"private( from (the |my |our |nosy )?neighbou?rs)?", r"neighbou?rs (can )?see",
                 r"block (the )?(view|neighbou?rs)", r"screen\w* off"]),
    ("decorate", [r"decorat\w*", r"redecorat\w*", r"styl(e|ing)", r"design\w*", r"look (nice|good|pretty|great|stylish)",
                  r"aesthetic", r"theme\w*", r"decor", r"(less )?boring", r"(more )?interesting", r"bland", r"plain",
                  r"character", r"personality", r"dull"]),
    ("budget", [r"(on|with|within|under) (a|my|our) (\w+ )?budget", r"budget", r"cheap\w*", r"inexpensive\w*",
                r"affordabl\w*", r"without (spending|breaking the bank)", r"for less", r"low cost", r"(little|not much|no) money",
                r"frugal\w*", r"thrift\w*", r"dollar store"]),
    ("small", [r"small", r"smaller", r"tiny", r"little", r"cramped", r"narrow", r"compact", r"minuscule"]),
]
GOAL_FALLBACK = {"small": ("bigger", "storage"), "storage": ("bigger",), "calm": ("cozy",), "comfort": ("cozy",),
                 "decorate": ("cozy",)}
MODIFIERS = ("renter", "budget", "small")  # constraints on another goal; they answer alone or, renter, in a rental

# Words an ask can carry without naming a subject of its own ("make it feel cozier", "for a weekend").
_FILLER = frozenset("""
    feel feels feeling look looks looking seem seems turn turning make makes making made room space spaces
    place area areas myself ourselves yourself own home house apartment flat bit lot lots little really actually also
    even just still usually typically generally roughly approximately probably whole entire overall basically
    want wanted wanting trying try plan planning thinking hoping wondering going able possible new old small big
    large tiny average typical standard simple basic quick weekend day job project task work done thing things
    money budget kind sort type way ways people someone person first time recommend suggest say tell know
    advise wise smart good great best better nice right proper well fine okay ok doable worth together
    without mess messy streaks drips properly correctly safely quickly easily myself diy less more very too so quite
    pretty rather extra install installing installed hang hanging hung mount mounting put putting assemble assembling
    build building lay laying fix fixing replace replacing remove removing apply applying do doing finish finishing
    redo redoing use using set setting up ideas figure night nights morning evening weekends add adding get getting
    give giving create creating keep keeping bring bringing something anything everything white black gray grey
    freshly fresh newly recently change changes improvement improvements tweak tweaks narrow wide long tall cramped
    den dens sunroom sunrooms bonus rec media
    navy blue green red yellow beige cream brown pink around inside outside
""".split())


def _stem(w):
    """Ending-blind form for comparing words: painting, painted, paints and paint are one word."""
    for end in ("ing", "ed", "es", "s"):
        if w.endswith(end) and len(w) - len(end) >= 3:
            return w[:-len(end)]
    return w


_STOP = (frozenset(_stem(w) for w in COMMON | _focus._VAGUE | _FILLER) | COMMON | _focus._VAGUE | _FILLER) - {"rooms"}
# "the room" adds nothing to an ask, but "which rooms" is the subject ("What rooms should I remodel first?").


def _rx(patterns):
    if not patterns:
        return None
    return re.compile(r"(?:^| )(?:" + "|".join("(?:%s)" % p.replace("~", GAP) for p in patterns) + r")(?= |$)")


_ASPECT_RX = [(name, _rx(rxs)) for name, rxs in _ASPECTS]
_GOAL_RX = [(name, _rx(rxs)) for name, rxs in _GOALS]

_tables = None


def _compiled(r):
    r["_names"] = _rx(r["names"])
    r["_not"] = _rx(r.get("not", ()))
    r["_words"] = frozenset(_stem(w) for w in r.get("words", "").split())
    for key, cell in list(r.items()):
        if isinstance(cell, list) and not key.startswith("_") and key not in ("names", "not"):
            r[key] = [(_rx([rx]) if rx else None, t) for rx, t in cell]
    return r


def _load():
    global _tables
    if _tables is not None:
        return _tables
    projects, rooms = [], []
    for mod in registry.data_modules("pybot.knowledge.home_projects"):
        for raw in getattr(mod, "PROJECTS", ()):
            r = dict(raw)
            projects.append(_compiled(r))
        for raw in getattr(mod, "ROOMS", ()):
            rooms.append(_compiled(dict(raw)))
    _tables = (projects, rooms)
    return _tables


def _first(rows, text):
    """(row, match) for the row named earliest in `text` (ties: table order, so list narrow rows
    before broad ones), skipping rows whose `not` matches the message."""
    best = None
    for order, r in enumerate(rows):
        m = r["_names"].search(text)
        if m and not (r["_not"] and r["_not"].search(text)):
            key = (m.start(), order)
            if best is None or key < best[0]:
                best = (key, r, m)
    return (best[1], best[2]) if best else (None, None)


def _found(table, text):
    """[(name, first match, every match)] for each entry of an aspect or goal table that matches
    `text`, in table order."""
    out = []
    for name, rx in table:
        ms = list(rx.finditer(text))
        if ms:
            out.append((name, ms[0], ms))
    return out


def _leftover(ask, spans, context, row):
    """Content words of the ask outside the matched spans that the rest of the message lacks and the
    row does not list in `words`: what the ask names that the row's reply would not answer."""
    chars = list(ask)
    for m in spans:
        for i in range(m.start(), m.end()):
            chars[i] = " "
    known = context | row["_words"]
    return [w for w in "".join(chars).split()
            if w.isalpha() and w not in _STOP and (w == "rooms" or _stem(w) not in _STOP) and _stem(w) not in known]


def _room_spans(ask):
    """Matches of room names in the ask: "in my living room" adds nothing to a shelf-hanging ask."""
    return [x for r in _load()[1] for x in r["_names"].finditer(ask)]


def _bare(ask):
    """True when the ask names nothing of its own: "Any ideas for setting it up?", "Where do I start?"."""
    return all(not w.isalpha() or w in _STOP or (w != "rooms" and _stem(w) in _STOP) for w in ask.split())


def _context_words(turn):
    """Stems of the words outside the ask clause."""
    if turn.focus and turn.focus != turn.text and turn.focus in turn.text:
        return frozenset(_stem(w) for w in turn.text.replace(turn.focus, " ").split())
    return frozenset()


DEFER = "defer"  # a row's empty cell: the knowledge entry for that ask answers, and no room goal steps in


def _cell(row, name, fallback, text):
    """(reply, the aspect it answers) from the row's own cell or a borrowed one, else (None, None); an
    empty cell ("which": "") borrows nothing and gives (DEFER, name). A cell can be a list of (regex,
    reply) pairs: the first regex that matches the message picks the reply, "" matches any."""
    for alt in (name,) + fallback.get(name, ()):
        if alt in row:
            cell = row[alt]
            if not cell:
                return DEFER, alt
            if isinstance(cell, list):
                cell = next((t for rx, t in cell if rx is None or rx.search(text)), "")
                if not cell:
                    return DEFER, alt
            return cell, alt
    return None, None


class HomeProjects(object):
    name = "home_projects"
    priority = 2
    keywords = KEYWORDS

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        projects, rooms = _load()
        ask = turn.focus or turn.text
        context = _context_words(turn)
        found = self._project(projects, turn, ask, context)
        if found is None:
            found = self._room(rooms, turn, ask, context)
        if found is None or found == DEFER:
            return []
        reply, score, note = found
        if turn.qtype not in FACT_ASKS and score != SCORE_ROOM:
            # Advice answers about a job close with the topic's follow-up question, as knowledge answers do
            # ("What kind of walls and paint finish are you using?"), but never the area default, which asks
            # for the room or project the user just named; room answers get none for the same reason.
            topic = follow_up._FALLBACK.topic(turn)
            if topic is not None and not topic.general:
                reply = follow_up.close(turn, ctx, reply)
        return [Candidate(reply, score, self.name, note)]

    def _project(self, projects, turn, ask, context):
        projects = [r for r in projects if r['id'] not in _BISECT]
        row, m = _first(projects, ask)
        if row is None:
            row, _ = _first(projects, turn.text)
            if row is None:
                return None  # named in the context only: nothing of the ask is covered by the name
        aspects = _found(_ASPECT_RX, ask)
        spans = [x for a in aspects for x in a[2]] + ([m] if m else []) + _room_spans(ask)
        if _leftover(ask, spans, context, row):
            return None
        named = [a for a in aspects if a[0] != "how"]
        if m is None and _bare(ask):
            # "Any tips?" or "Any ideas?" after "I want to redo my kitchen on a budget": the context names the
            # aspect, and "ideas" only counts for a row with design ideas to give.
            named = [a for a in _found(_ASPECT_RX, turn.text) if a[0] not in ("how", "ideas")]
            if not named and row.get("ideas"):
                named = [a for a in aspects if a[0] == "ideas"]
        if named:
            # The aspect named first (on a tie, the longer phrase) decides, and beats "how": "What's the
            # best way to prep the walls?" asks about prep. A safety worry comes before anything else ("What
            # kind of paint is safe for a baby?"). When the row has no cell for it, stay out rather than
            # answer something else.
            named.sort(key=lambda a: (a[0] != "safety", a[1].start(), a[1].start() - a[1].end()))
            cell, used = _cell(row, named[0][0], ASPECT_FALLBACK, turn.text)
            if not cell or cell == DEFER:
                return cell
            return cell, SCORE_HOW if used == "how" else SCORE_ASPECT, "%s.%s" % (row["id"], used)
        if aspects or (m is None and _bare(ask)):
            # "How do I...?" takes the steps. A bare "Any tips?" or "What do we need to know?" after "We might
            # take out a wall" takes the steps or, for jobs with none, the planning, ideas or which cell; a row
            # whose steps live in a knowledge entry says so with an empty "how".
            for name in ("how",) if aspects else ("how", "plan", "ideas", "which"):
                if name in row:
                    cell, used = _cell(row, name, {}, turn.text)
                    if cell == DEFER:
                        return DEFER
                    return cell, SCORE_HOW, "%s.%s" % (row["id"], used)
            return None
        if m is None:
            return None
        if row.get("yesno") and ask.startswith(("can ", "could ", "should ", "is it ", "do i ")):
            return row["yesno"], SCORE_HOW, "%s.yesno" % row["id"]
        if row.get("how") and turn.qtype in ("statement", "howto", "advice", "request"):
            return row["how"], SCORE_HOW, "%s.how" % row["id"]
        return None

    def _room(self, rooms, turn, ask, context):
        row, m = _first(rooms, ask)
        if row is None:
            row, _ = _first(rooms, turn.text)
            if row is None:
                return None
        goals = _found(_GOAL_RX, ask)
        if not goals and _bare(ask):
            goals = _found(_GOAL_RX, turn.text)  # "My closet is tiny. Any ideas?"
        elif goals:
            spans = [x for g in goals for x in g[2]] + [x for a in _found(_ASPECT_RX, ask) for x in a[2]]
            if _leftover(ask, spans + ([m] if m else []), context, row):
                return None
        names = [g[0] for g in goals]
        main = [n for n in names if n not in MODIFIERS]
        if "renter" in names:
            # Removable versions of any goal, or nothing: home.renting.decorate knows rentals in general.
            return (row["renter"], SCORE_ROOM, "%s.renter" % row["id"]) if row.get("renter") else None
        # The first main goal the room has a cell for; with none, the modifiers answer alone. A main
        # goal the room lacks keeps the module out ("organize my small apartment" is not a small-space ask).
        for name in main or names:
            cell, used = _cell(row, name, GOAL_FALLBACK, turn.text)
            if cell == DEFER:
                return None
            if cell:
                return cell, SCORE_ROOM, "%s.%s" % (row["id"], used)
        return None


_BISECT = set()
MODULE = HomeProjects()
