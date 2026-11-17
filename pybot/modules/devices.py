"""Consumer devices: what a gadget does, popular picks, how to choose one, X-vs-Y pairs and
narrow facets (ISO, always-listening speakers, how much RAM).

Tables live in pybot/knowledge/technology/devices/*.py as DEVICES, PAIRS and FACETS lists (no
ENTRIES, so the knowledge module skips them); docs/technology.md describes the format.

The device may be named anywhere in the message, but the intent is read from the ask clause
(Turn.focus, Turn.qtype, Turn.subject), so the usual "I'm thinking of buying a phone." opener
does not turn every phone question into a shopping list. A device answer only fires when the
device heads the subject of the ask ("good laptop for college", not "app for my laptop").
Repairs and troubleshooting ("my phone keeps freezing") are left to other modules.
"""

import re

from ..compose.text import pick
from ..core.types import Candidate
from ..knowledge.technology.devices import (audio_video, cameras, computers, gaming, phones, smart_home,
                                            wearables)
from ..understanding.normalize import normalize

# Data files, in matching order for facets and pairs. Add a new file here.
DATA = (cameras, wearables, smart_home, phones, computers, audio_video, gaming)

FACET_SCORE = 0.8
PAIR_SCORE = 0.82
STRONG_SCORE = 0.74   # device heads the subject and the ask names the intent ("popular", "purpose")
WEAK_SCORE = 0.66     # device heads the subject, intent only from the question type
TIPS_SCORE = 0.7      # "I just got a new X! Any tips?"

# Intent cues, searched in the padded ask clause.
_TYPES = re.compile(r" (?:types?|kinds?|sorts?|categor\w*|varieties|variety|different (?!from|than)\w+)(?= )")
# "What kind of camera should I get?" asks for a pick, not the list of types.
_KIND_PICK = re.compile(r" (?:what|which) (?:kinds?|types?|sorts?) of (?:\w+ ){1,3}(?:should|would|could|do|can) (?:i|we) "
                        r"(?:get|buy|choose|pick|go for|start with|use|invest in)\b")
_POPULAR = re.compile(
    r" (?:popular|top|favou?rites?|recommend\w*|suggest\w*|brands?|models?|options?|alternatives?"
    r"|best(?! (?:way|time|place|practice|practices|thing|settings?|to|for me to|age)\b)"
    r"|which ones?|which (?!is better|one is better)\w+ (?:should|would|do|is|are)"
    r"|(?:a|any|some) good|good ones?|most reliable|worth (?:buying|getting) (?:right now|today)"
    r"|(?:what|which) (?:[a-z0-9']+ ){1,3}(?:is|are|would be) (?:good|best|great|ideal|right|better) for"
    r"|(?<!why )(?:should|would|could) i (?:get|buy|go for|purchase)|to (?:get|buy) (?:for|as)"
    r"|go for)(?= )")
_CHOOSE = re.compile(
    r" (?:look for|looking for in|where (?:to|do|should|can|would|could) (?:i |we |you )?(?:begin|start)|start with"
    r"|(?:how|what) (?:to|do|should|can|would) (?:i |we |you )?(?:choose|pick|decide|select|consider|know)"
    r"|choos\w+|pick(?:ing)?|select(?:ing)?|consider\w*|factors?|specs?|specifications?|features to"
    r"|what (?:matters|is important|should i know)|buying (?:guide|tips|advice)|tips (?:for|on) (?:buying|getting|choosing)"
    r"|before (?:buying|getting|i buy|i get)|need to know|how much should i spend"
    r"|i (?:really )?(?:need|want) (?:a |an )?new|i (?:need|want) to (?:buy|get)|shopping for|in the market for"
    r"|looking to (?:buy|get)|help me (?:choose|pick|find|decide))(?= )")
_ABOUT = re.compile(
    r" (?:purpose|benefits?|advantages?|pros|point (?:of|in)|worth|useful|good for|used for|use (?:it|them|one) for"
    r"|what (?:can|does|do|will) (?!i |we |you |people )(?:a |an |the |my )?[a-z ]{0,30}?(?:do|offer)"
    r"|do i (?:really )?need|why (?:would|should|do) (?:i|you|people)"
    r"|how (?:does|do) (?:a |an |the )?[a-z ]{0,30}?work|tell me (?:about|more)|learn (?:more )?about|what (?:is|are) (?:it|they|that|those|these)"
    r"|what exactly|mean|meaning|definition|explain|main (?:use|uses|job|function|reason)"
    r"|(?:do|does|will|would|can) (?:they|it|these|those|one) (?:really |actually )?(?:work|help|handle)"
    r"|thoughts|what do you think|your (?:opinion|take|view)|opinions?|any good|good idea"
    r"|what (?:is|are) (?:a |an |the )?(?:[a-z0-9']+ ){1,3}\?)(?= |$)")
_COMPARE = re.compile(r" (?:difference|differences|differ\w*|vs|versus|compare\w*|comparison|better|worse"
                      r"|between|instead of|rather than|switch\w*|or)(?= )")
_PROBLEM = re.compile(
    r" (?:not working|stopped working|stop working|does not work|do not work|will not \w+|can not \w+ (?:it|my)"
    r"|keeps? \w+ing|kept \w+ing|broken|broke|cracked|smashed|shattered|freez\w*|frozen|crash\w*"
    r"|repair\w*|fix\w*|glitch\w*|errors?|overheat\w*|drain\w*|stuck|died|dead|dying|water damage"
    r"|dropped|lost|stolen|virus\w*|malware|hacked|slow\w*|lag\w*|trouble with|problems?|issues?"
    r"|forgot\w*|locked out|is locked|passcode)(?= )")
# Just got the device: a vague ask or a plain statement gets first-steps tips, not a buying guide.
_NEW_OWNER = re.compile(r" (?:i (?:just |finally |recently )?(?:got|bought|received|ordered|picked up|treated myself to)"
                        r"|we (?:just |finally )?(?:got|bought)|my (?:brand )?new|got my first|bought my first"
                        r"|was given|got (?:a|an) new|for my birthday|for christmas|as a (?:gift|present))(?= )")
_TIPS_ASK = re.compile(r" (?:tips?|advice|suggestions?|pointers|recommendations|what should i (?:know|do|try)"
                       r"|where (?:do|should) i (?:start|begin)|get(?:ting)? started|how (?:do i|to|should i) "
                       r"(?:use|start|begin|set)|first things?|make the most|any ideas)(?= )")
# "Do they really work on carpet?": the pronoun is the device named before the ask.
_PRONOUN_WORK = re.compile(r" (?:do|does|will|would|can|could) (?:they|it|these|those|them) (?:really |actually |still )?"
                           r"(?:work|help|handle|last)(?= )")
_OWNED = re.compile(r" (?:i (?:just |recently )?(?:got|bought|received|ordered)|my new|got a new|bought a new|was given"
                    r"|have had|i have (?:a|an|the|my)|as a (?:gift|present))(?= )")

# A bare fragment that starts with a quality: "good headphones under 100?"
_BARE_POPULAR = re.compile(r"(?:good|best|top|cheap|budget|affordable|decent|great|recommended) ")
_GIFT = re.compile(r" (?:a |an )?(?:good|great|nice|thoughtful|useful|cool) (?:gift|present|idea)(?= )")

# A facet that asks for a "popular" intent also takes "what kinds of X should I get".
_INTENT_GROUP = {"types": "popular"}

# Words that may come before the device in the subject ("good laptop", "benefit of smart lighting").
_LEAD = frozenset("""
a an the my our your his her their this that these those some any new good best better great top
popular common main basic simple cheap cheaper budget affordable inexpensive decent reliable quality
high end entry level first right nice real regular beginner beginners starter kind kinds type types
sort sorts of brand brands model models purpose point benefit benefits advantage advantages pros
cons use uses using buy buying get getting choose choosing pick picking look looking for when in
need worth upgrade upgrading recommend recommended recommendation recommendations option options
choice choices suggestion suggestions idea ideas about which what is are one own owning having have
should i to go kid kids child children student students family home portable wireless digital
main job function reason really decent solid cool whole different modern latest it them they one ones
mom mum dad parents parent mother father wife husband son daughter grandma grandpa grandmother grandfather
friend boyfriend girlfriend partner brother sister me him us myself gift present make making turn
turning makes sells offers features feature things thing qualities know before most very thinking
considering planning wanting hoping trying
""".split())

# Words that may follow the device in the subject. Anything else is a head noun ("phone case").
_FOLLOW = frozenset("""
for with that which who to under below around in on from if or and as at by than brand brands
model models option options type types kind kinds worth these today nowadays now right is are do
does should would can could will i you me my of out there available market overall money budget
beginner beginners line lineup series technology tech system systems really work works good great nice
decent better best gift present idea be make thoughts opinions
""".split())


def _variants(text):
    """A device name and its plural and possessive spellings, all normalized."""
    out = {text}
    if text.endswith("y") and text[-2:-1] not in ("a", "e", "o", "u"):
        out.add(text[:-1] + "ies")
    else:
        out.add(text + "s")
        out.add(text + "es")
    for v in list(out):
        out.add(v + "'s")
    return out


def _regex(phrases):
    """Whole-word alternation over normalized phrases, longest first; a trailing * matches any ending."""
    parts = []
    for raw in sorted(set(phrases), key=lambda p: (-len(p), p)):
        star = raw.endswith("*")
        text = normalize(raw.rstrip("*"))
        if text:
            parts.append(re.escape(text) + (r"[a-z0-9']*" if star else r"(?:s|es)?(?:'s)?"))
    if not parts:
        return None
    return re.compile(r"(?:^| )(?:" + "|".join(parts) + r")(?= |$)")


_STOP = frozenset("""a an the my of to for in on is are do does i what how which new good best all one
need much have get use make want can it you""".split())


def _key_word(words):
    """The word most likely to be rare in a phrase: the longest one that is not a stop word."""
    pool = [w for w in words if w not in _STOP] or list(words)
    return max(pool, key=lambda w: (len(w), w)) if pool else ""


def _group_keys(group):
    """Routing words for a phrase group; "" marks a phrase made only of stop words.
    @device references need no word of their own: device names are keywords already."""
    keys = set()
    for p in group:
        if p.startswith("@"):
            continue
        fixed = normalize(p.rstrip("*")).split()
        if p.endswith("*") and len(fixed) > 1:
            fixed = fixed[:-1]
        useful = [w for w in fixed if w not in _STOP]
        keys.add(_key_word(useful) if useful else "")
    return keys


def _split_refs(items):
    """Split a phrase list into plain phrases and @device references."""
    refs = frozenset(p[1:] for p in items if p.startswith("@"))
    return [p for p in items if not p.startswith("@")], refs


class _Side(object):
    """A phrase group that matches if a phrase appears or a referenced device was found."""
    __slots__ = ("rx", "refs")

    def __init__(self, items):
        phrases, self.refs = _split_refs(items)
        self.rx = _regex(phrases)

    def match(self, text, found):
        return bool(self.refs & found) or (self.rx is not None and self.rx.search(text) is not None)


class _Facet(object):
    __slots__ = ("id", "any", "also", "not_", "intent", "skip_intent", "focus", "answers")

    def __init__(self, f):
        self.id = f["id"]
        self.any = _regex(f["any"])
        self.also = [_Side(g) for g in f.get("also", ())]
        self.not_ = _regex(f.get("not", ()))
        self.intent = frozenset(f.get("intent", ()))
        self.skip_intent = frozenset(f.get("skip_intent", ()))
        self.focus = _regex(f.get("focus", ()))
        self.answers = f["answers"]

    def allows(self, intent):
        if intent in self.skip_intent or _INTENT_GROUP.get(intent) in self.skip_intent:
            return False
        return not self.intent or intent in self.intent or _INTENT_GROUP.get(intent) in self.intent


class _Pair(object):
    __slots__ = ("id", "a", "b", "also", "not_", "answers")

    def __init__(self, p):
        self.id = p["id"]
        self.a = _Side(p["a"])
        self.b = _Side(p["b"])
        self.also = [_Side(g) for g in p.get("also", ())]
        self.not_ = _regex(p.get("not", ()))
        self.answers = p["answers"]

    def match(self, text, found):
        return (self.a.match(text, found) and self.b.match(text, found)
                and all(g.match(text, found) for g in self.also)
                and (self.not_ is None or not self.not_.search(text)))


def _load_tables():
    devices, pairs, facets, ignore = [], [], [], []
    for mod in DATA:
        devices.extend(getattr(mod, "DEVICES", ()))
        pairs.extend(getattr(mod, "PAIRS", ()))
        facets.extend(getattr(mod, "FACETS", ()))
        ignore.extend(getattr(mod, "IGNORE", ()))
    return devices, pairs, facets, ignore


class Devices(object):
    name = "devices"
    priority = 5

    def __init__(self):
        devices, pairs, facets, ignore = _load_tables()
        self.devices = {}
        self.names = {}       # normalized name variant -> device id ("" for IGNORE phrases)
        self.maxlen = 1
        self.vetoes = {}      # device id -> regex of words that rule the device out
        named = [(raw, "") for raw in ignore] + [(raw, d["id"]) for d in devices for raw in d["names"]]
        for d in devices:
            self.devices[d["id"]] = d
            if d.get("not"):
                self.vetoes[d["id"]] = _regex(d["not"])
        for raw, dev in named:
            for v in _variants(normalize(raw)):
                self.names.setdefault(v, dev)
                self.maxlen = max(self.maxlen, len(v.split()))
        self.pairs = [_Pair(p) for p in pairs]
        self.facets = [_Facet(f) for f in facets]
        # Route on one distinctive word per phrase: a phrase can only match if all its words are there.
        words = set()
        for v, dev in self.names.items():
            if dev:
                words.add(_key_word(v.split()))
        for item in facets:
            # Every group of a facet must match, so routing on one group is enough: the first one
            # (`any`, then each `also`) whose phrases all have a distinctive word.
            groups = [item["any"]] + list(item.get("also", ()))
            keys = [_group_keys(g) for g in groups]
            words.update(next((k for k in keys if "" not in k), keys[0]))
        for item in pairs:
            for p in item["a"]:
                if not p.startswith("@"):
                    words.add(_key_word(normalize(p).split()))
        self.keywords = frozenset(w for w in words if w)

    def warm(self):
        pass

    # -- matching ------------------------------------------------------------------------

    def _scan(self, words):
        """Devices named in a word list: [(start, end, id)], longest name first, no overlaps."""
        out, i, n = [], 0, len(words)
        while i < n:
            hit = None
            for k in range(min(self.maxlen, n - i), 0, -1):
                dev = self.names.get(" ".join(words[i:i + k]))
                if dev is not None:
                    hit = (i, i + k, dev)
                    break
            if hit:
                out.append(hit)
                i = hit[1]
            else:
                i += 1
        return out

    def _found(self, turn):
        found = set()
        for _, _, dev in self._scan(turn.words):
            if not dev:
                continue
            veto = self.vetoes.get(dev)
            if veto is None or not veto.search(turn.text):
                found.add(dev)
        return found

    def _head_device(self, turn, found):
        """The device the ask is about: named in the subject, with only filler before it and no
        head noun right after it ("phone case" is about cases). A subject made only of filler
        ("is it worth it?", "what are the benefits?") hands over to the topic, then the focus."""
        for text in (turn.subject, turn.topic, turn.focus):
            words = (text or "").replace("?", " ").split()
            hits = [h for h in self._scan(words) if h[2] in found]
            if hits:
                start, end, dev = hits[0]
                if all(w in _LEAD for w in words[:start]) and (end == len(words) or words[end] in _FOLLOW):
                    return dev
                return None
            if not all(w in _LEAD for w in words):
                inside = self._inside_device(words, turn, found)
                if inside:
                    return inside
                break
        if all(w in _LEAD for w in turn.subject.split()) or _PRONOUN_WORK.search(" " + turn.focus + " "):
            return self._context_device(turn, found)
        return None

    def _context_device(self, turn, found):
        """A bare ask ("Where should we start?") with no parsed topic: the one device named in the
        sentences before it, if it is not the modifier of another noun."""
        hits = set()
        for sentence in turn.sentences[:-1]:
            words = sentence.split()
            for start, end, dev in self._scan(words):
                if dev in found and (end == len(words) or words[end] in _FOLLOW):
                    hits.add(dev)
        return hits.pop() if len(hits) == 1 else None

    def _inside_device(self, words, turn, found):
        """A subject that is part of a device name in the ask ("glasses" from "what are smart
        glasses?", where the parser dropped "smart") still means that device."""
        core = [w for w in words if w not in _LEAD]
        focus = turn.focus.split()
        for start, end, dev in self._scan(focus):
            if dev in found and all(w in focus[start:end] for w in core):
                return dev
        return None

    @staticmethod
    def _intent(turn):
        focus = " " + turn.focus + " "
        if _BARE_POPULAR.match(turn.focus):
            return "popular", True
        if _KIND_PICK.search(focus):
            return "choose", True
        for rx, intent in ((_GIFT, "about"), (_TYPES, "types"), (_CHOOSE, "choose"), (_POPULAR, "popular"),
                           (_ABOUT, "about")):
            if rx.search(focus):
                return intent, True
        q = turn.qtype
        if q == "list":
            return "popular", False
        if q in ("definition", "used_for", "explain"):
            return "about", False
        if q == "advice":
            return "choose", False
        return None, False

    def propose(self, turn, ctx):
        found = self._found(turn)
        intent, explicit = self._intent(turn)
        padded = " " + turn.text + " "
        focus = " " + turn.focus + " "

        # A named pair beats a facet: "ISO and aperture" asks about both, not just ISO.
        if turn.qtype == "comparison" or _COMPARE.search(padded):
            for p in self.pairs:
                if p.match(turn.text, found):
                    return [Candidate(pick(ctx.rng, p.answers), PAIR_SCORE, self.name, p.id)]

        for f in self.facets:
            if not f.allows(intent):
                continue
            if not f.any.search(turn.text) or (f.focus is not None and not f.focus.search(focus)):
                continue
            if f.not_ is not None and f.not_.search(turn.text):
                continue
            if all(g.match(turn.text, found) for g in f.also):
                return [Candidate(pick(ctx.rng, f.answers), FACET_SCORE, self.name, f.id)]

        if not found:
            return []
        tips = self._tips(turn, ctx, found, padded, focus)
        if tips is not None:
            return tips
        if intent is None:
            return []
        if not (explicit and intent in ("popular", "choose")):
            if _PROBLEM.search(padded):
                return []
            if not explicit and _OWNED.search(padded):
                return []
        if turn.qtype == "comparison":
            return []
        dev = self._head_device(turn, found)
        if dev is None:
            return []
        d = self.devices[dev]
        order = {"types": ("types", "popular"), "popular": ("popular", "choose"),
                 "choose": ("choose", "popular"), "about": ("about",)}[intent]
        for key in order:
            if d.get(key):
                score = STRONG_SCORE if explicit else WEAK_SCORE
                return [Candidate(pick(ctx.rng, d[key]), score, self.name, dev + "." + key)]
        return []

    def _tips(self, turn, ctx, found, padded, focus):
        """First-steps tips for a device the user just got. None when this is not that kind of
        message, so the other intents get their turn."""
        if not _NEW_OWNER.search(padded) or _PROBLEM.search(padded):
            return None
        if turn.qtype != "statement" and not _TIPS_ASK.search(focus):
            return None
        dev = self._head_device(turn, found) or self._context_device(turn, found)
        if dev is None or not self.devices[dev].get("tips"):
            return None
        d = self.devices[dev]
        return [Candidate(pick(ctx.rng, d["tips"]), TIPS_SCORE, self.name, dev + ".tips")]


MODULE = Devices()
