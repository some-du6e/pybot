"""Embedded and relayed asks: answer the question inside "My kid asked me why plants have roots and
I blanked", "His worksheet asks what comes next in 2, 4, 8, 16", "Do you know why Mars looks red?"
or "I was wondering how bees make honey".

Knowledge triggers and the other modules are written for questions in question order ("why do plants
have roots"), so a framed clause in statement order ("why plants have roots") plus a generic tail
("Can you explain it simply?") leaves the message to the fallback. This module rewrites the message:
the framed clause becomes a direct question (the auxiliary moves to the front, or do-support:
"why mars looks red" -> "why does mars look red ?") and goes last, as the ask; the other sentences
stay before it as context, except those with no content of their own ("Can you remind me which one
it is?"). It runs the other modules on the rewrite and proposes their best answer a little below that
answer's own score, so a module that already answered the full message keeps the reply.

Clauses about the asker stay with the other modules: "My son asked me why he has to go to school"
(he/she/I), "My boss asked me if I could work Saturday" (a request), and "I do not know what to do"
(an infinitive outside a relayed frame).
"""

import re

from ..core import arbiter, router
from ..core.types import Candidate, Context
from ..understanding.normalize import make_turn

_WH = r"(?:why|how|what|which|who|whom|whose|where|when|whether|if)"

# Someone else asked: "my little brother asked me", "our teacher asked us today", "a friend wants to know".
_PERSON = (r"(?:kid|kids|son|sons|daughter|daughters|child|children|sister|sisters|brother|brothers|nephew"
           r"|nephews|niece|nieces|grandson|grandsons|granddaughter|granddaughters|grandkid|grandkids|grandchild"
           r"|grandchildren|student|students|class|pupil|pupils|friend|friends|coworker|coworkers|colleague"
           r"|colleagues|boss|partner|husband|wife|mom|mum|mother|dad|father|parents|toddler|teen|teenager"
           r"|roommate|boyfriend|girlfriend|neighbor|neighbour|cousin|stepson|stepdaughter|grandma|grandpa"
           r"|grandmother|grandfather|aunt|uncle|preschooler|kindergartner|grader|old|teacher|customer|client)")
_ASKED = (r"(?:asked|asks|was asking|is asking|were asking|are asking|keeps asking|kept asking|keep asking"
          r"|has been asking|have been asking|wants to know|want to know|wanted to know|was wondering"
          r"|is wondering|were wondering|are wondering|wondered|wonders|would like to know|is curious"
          r"|was curious|got curious|came home asking|came to me asking"
          r"|(?:and i )?(?:were|are|have been|got into an?) (?:arguing|debating|argument|debate)(?: about| over)?)")
_WHEN = (r"(?:tonight|today|yesterday|earlier|again|recently|this (?:morning|afternoon|evening|week)"
         r"|last (?:night|week)|the other day|out of nowhere|at (?:dinner|breakfast|lunch|bedtime|school)"
         r"|in the car|on (?:the|our) [a-z]+(?: [a-z]+)?|during [a-z]+(?: [a-z]+)?|while [a-z]+(?: [a-z]+){0,4})")
_RELAYED = re.compile(
    r"\b(?:(?:my|our|his|her|their|the|a|one of my|one of our)(?: [a-z0-9']+){0,3}? " + _PERSON +
    r"s?|someone|somebody|people|everyone)"
    r"(?: (?:just|also|then|once|recently|suddenly|randomly|finally|always|innocently|actually|really|even))*"
    r" " + _ASKED + r"(?: (?:me|us|him|her|them|the class))?(?: " + _WHEN + r")*"
    r" (?P<clause>" + _WH + r" .+)$")
# A task asks it: "my kid's homework asks", "the worksheet says", "her science teacher asked the class".
_TASK = re.compile(
    r"\b(?:(?:my|our|his|her|their|the|a|this|one)(?: [a-z0-9']+){0,3}? )?(?:homework|worksheet|quiz|test|exam|assignment|textbook|project|flashcard|flashcards|lesson)"
    r"(?: (?:question|problem|sheet))? (?:just |also )?(?:asks|asked|says|said|wants to know|wanted to know"
    r"|is asking|was asking)(?: (?:us|me|them|him|her))? (?P<clause>" + _WH + r" .+)$")
# The user wonders: "i have always wondered", "do you know", "can you tell me", "i am not sure".
_SELF = re.compile(
    r"(?:^|\b)(?:"
    r"(?:i|we)(?: (?:have|had|am|are|was|were|always|often|sometimes|just|really|also|never|kind of|sort of"
    r"|been|ever|honestly|still))*"
    r" (?:wonder|wondered|wondering|curious(?: about)?|(?:want|wanted|need|would like|would love"
    r"|would really like) to (?:know|understand|find out|learn)|trying to (?:understand|figure out|work out)"
    r"|(?:do|did|can|could) not (?:really |quite |fully |even |exactly )?(?:know|understand|get|remember"
    r"|figure out)|never (?:understood|knew)|not (?:really |quite |entirely |totally )?sure"
    r"|have no (?:idea|clue)|forgot|forget|(?:arguing|debating|argued|disagree|disagreed)(?: about| over| on)?)"
    r"|(?:have you )?ever wondered|just curious"
    r"|(?:do|does|would) (?:you|anyone|anybody|someone|somebody)(?: (?:happen to|actually|even))? know"
    r"|any (?:idea|ideas|clue)"
    r"|(?:(?:can|could|would|will) (?:you|someone|anyone|somebody) )?(?:please )?(?:tell|remind|teach"
    r"|explain to) (?:me|us)"
    r"|(?:(?:can|could|would|will) (?:you|someone|anyone|somebody) )?(?:please )?explain"
    r"|help me (?:understand|figure out)"
    r") (?P<clause>" + _WH + r" .+)$")

# Where the clause ends: "why plants have roots and i was not sure", "... but i forgot".
_CUT = re.compile(r" (?:and|but|so|because|since|though|although)(?: honestly| then| now)?"
                  r" (?:i|we|my answer|nobody|none of us)\b.*$| (?:lol|haha|hmm|help)$")

# Sentences made only of these words carry no content: "can you remind me which one it is ?",
# "i honestly did not know what to say", "what is the simple answer ?".
_EMPTY = frozenset("""
a about actually again also am an and answer any anyone are as at be been blank blanked blanking but can clue
correct could did do does explain explanation fact for forgot get give good got had have he help her him his
honestly how i idea ideas in is it just kid kids know knew let like little me mean my no not now of ok okay on
one or out please quick quickly real really remember remind right say she short should simple simply so son
daughter sure tell terms thanks that the their them then there they this to true understand up was way we
well were what which why will with words would wrong yes you your ? stumped clueless totally completely
""".split())

_AUX = frozenset("is are was were am can could will would should shall may might must does do did".split())
_HAVE = frozenset(("has", "have", "had"))
_MODAL = frozenset("would could should will shall may might must".split())
_HOW = frozenset("""long far much many big old hot cold fast tall deep heavy often high large small wide early late
soon loud bright strong hard thick safe dangerous rare common smart important close expensive cheap""".split())
_WH_NOUN = frozenset("""color colour colors colours kind kinds type types sort sorts time year years day days size shape
part parts animal animals planet planets country countries language languages number numbers age temperature
percentage percent sound sounds food foods job jobs sport sports word words letter letters instrument
instruments gas gases metal metals element elements organ organs bone bones muscle muscles era period century
month months season seasons ocean oceans continent continents state states city cities""".split())
# A word after one of these is a noun, not the clause's verb ("the light", "of rain").
_NOT_VERB_AFTER = frozenset("""the a an my your our their his her its this that these those some any every each no of in
on for to with at by from about into onto than as like and or many few more most much such very too""".split())
# Words that end the main clause: a verb after them belongs to another clause.
_BREAK = frozenset("when because if while after before since until so but though although".split())
_REL = frozenset(("who", "that", "which", "whose"))

# Base forms of verbs that show up in framed asks. Nouns that double as verbs and would be misread as
# the clause's verb ("why house plants die") are left out: plant, light, rock, water, rain, snow, color.
_BASES = """
absorb act adapt add age appear arrive attract bake bark beat become begin behave believe bend bite blink bloom
blow boil bounce break breathe brighten build burn burrow buzz call carry catch cause celebrate change charge chew
chirp choose circle clean climb close collect come communicate connect contain control cook cool cost count crack
crawl create cross cry curl cut decay decide depend detect die dig disappear discover dissolve divide drain draw
dream drink drip drive drop dry eat echo elect end enter equal erode erupt evaporate evolve exist expand explode let
fade fall feed feel ferment fight fill find fit fix flash float flood flow fly follow form freeze function gather
get give glow go govern grow hang happen hatch hate heal hear heat help hibernate hide hit hold hop howl hum hunt
hurt itch join jump keep kick kill know land last laugh lay lead lean learn leave lie lift like live look lose
love make mark mate matter mean measure melt migrate mix move multiply need nest open orbit pass pay peel pick
play point pollute pop pour power prefer prevent produce protect pull purr push rattle react read reach recycle
reflect remember repel require rest return revolve ride ring rise roar roll rot rotate run rust say see seem sell
send separate serve set shake shape shed shine shiver shrink sing sink sit sleep slide smell sneeze snore sound
sparkle speak spell spin spit split spoil spread sprout squeak stand start stay steer stick sting stink stop
store stretch study subtract survive sweat swim swing take talk taste teach tell think throw tilt travel trigger
turn twinkle twist use vibrate vote wake walk want warm wash waste watch wear weigh win wilt wobble work worry
write yawn
""".split()
_IRREGULAR = {
    "became": "become", "began": "begin", "bent": "bend", "bit": "bite", "blew": "blow", "broke": "break",
    "built": "build", "caught": "catch", "chose": "choose", "came": "come", "cost": "cost", "dug": "dig",
    "drew": "draw", "drank": "drink", "drove": "drive", "ate": "eat", "fell": "fall", "fed": "feed", "felt": "feel",
    "fought": "fight", "found": "find", "flew": "fly", "froze": "freeze", "got": "get", "gave": "give",
    "went": "go", "grew": "grow", "hung": "hang", "heard": "hear", "hid": "hide", "held": "hold", "hurt": "hurt",
    "kept": "keep", "knew": "know", "laid": "lay", "led": "lead", "left": "leave", "lost": "lose", "made": "make",
    "meant": "mean", "paid": "pay", "read": "read", "rode": "ride", "rang": "ring", "rose": "rise", "ran": "run",
    "said": "say", "saw": "see", "sold": "sell", "sent": "send", "shook": "shake", "shone": "shine",
    "shrank": "shrink", "sang": "sing", "sank": "sink", "sat": "sit", "slept": "sleep", "slid": "slide",
    "spoke": "speak", "spun": "spin", "spat": "spit", "stood": "stand", "stuck": "stick", "stung": "sting",
    "stank": "stink", "swam": "swim", "swung": "swing", "took": "take", "taught": "teach", "told": "tell",
    "thought": "think", "threw": "throw", "woke": "wake", "wore": "wear", "won": "win", "wrote": "write",
}
_DOUBLE = frozenset("stop drop hop plan pop rot spot step skip slip trip grab rub hug beg chop nap wrap tap clap "
                    "knit admit prefer control".split())


def _third(b):
    if b.endswith(("s", "sh", "ch", "x", "z", "o")):
        return b + "es"
    if b.endswith("y") and b[-2:-1] not in "aeiou":
        return b[:-1] + "ies"
    return b + "s"


def _past(b):
    if b.endswith("e"):
        return b + "d"
    if b.endswith("y") and b[-2:-1] not in "aeiou":
        return b[:-1] + "ied"
    if b in _DOUBLE:
        return b + b[-1] + "ed"
    return b + "ed"


def _verb_forms():
    out = {}
    for b in _BASES:
        out.setdefault(b, (b, "do"))
    for b in _BASES:
        out.setdefault(_third(b), (b, "does"))
    for b in _BASES:
        out.setdefault(_past(b), (b, "did"))
    for p, b in _IRREGULAR.items():
        out.setdefault(p, (b, "did"))
    return out


_VERBS = _verb_forms()


def _wh_phrase(w):
    """Split a clause's words into the wh-phrase and the rest: "how long" + "a million seconds is"."""
    if w[0] == "how" and w[1] == "come":
        return ["why"], w[2:]
    if w[0] == "how" and w[1] in _HOW:
        i = 3 if w[1] == "far" and w[2:3] == ["away"] else 2
        if w[1] in ("many", "much") and i < len(w) and w[i] not in _NOT_VERB_AFTER and w[i] not in _AUX \
                and w[i] not in _HAVE and w[i] not in _VERBS and w[i] not in ("i", "we", "you", "they", "it"):
            i = 3
            if i + 1 < len(w) and w[i] == "of":
                i += 2  # "how many hours of sleep"
        return w[:i], w[i:]
    if w[0] in ("which", "whose") or (w[0] == "what" and w[1] in _WH_NOUN):
        if w[1] not in _AUX and w[1] not in _HAVE and w[1] not in _NOT_VERB_AFTER:
            i = 2
            if i + 1 < len(w) and w[i] == "of":
                i += 2
            return w[:i], w[i:]
    return w[:1], w[1:]


def _find_verb(rest):
    """(index, kind) of the clause's main verb in `rest` (rest[0] starts the subject), or (None, None).
    kind is "aux" (move it to the front) or "do" (do-support)."""
    for k in range(1, len(rest)):
        x, prev = rest[k], rest[k - 1]
        if x in _BREAK or x in _REL:
            return None, None
        if x in _AUX:
            return k, "aux"
        if x in _HAVE:
            nxt = rest[k + 1] if k + 1 < len(rest) else ""
            if nxt == "been" or nxt.endswith("ed") or nxt.endswith("en") or nxt in _IRREGULAR:
                return k, "aux"
            return k, "do"
        if x in _VERBS and prev not in _NOT_VERB_AFTER:
            return k, "do"
    return None, None


def _front(words, k, kind):
    """Question order for `words` (subject first) whose main verb is words[k]."""
    x = words[k]
    if kind == "aux":
        return [x] + words[:k] + words[k + 1:]
    if x in _HAVE:
        base, do = "have", {"has": "does", "have": "do", "had": "did"}[x]
    else:
        base, do = _VERBS[x]
    return [do] + words[:k] + [base] + words[k + 1:]


def question(clause, relayed=False):
    """The framed clause as a direct question, or None when it should stay with the other modules.

    "why plants have roots" -> "why do plants have roots", "how long a million seconds is" -> "how long is
    a million seconds", "if summer happens because ..." -> "does summer happen because ...". A clause
    that is already in question order ("which ocean is the biggest", "who invented the light bulb")
    comes back as it is."""
    w = clause.split()
    if len(w) < 2:
        return None
    if w[0] in ("if", "whether"):
        rest = w[1:]
        if not rest or rest[0] in ("i", "me") or (relayed and rest[0] in ("he", "she")):
            return None
        k, kind = _find_verb(rest)
        if k is None or (rest[0] in ("we", "you") and rest[k] in _MODAL):
            return None
        return " ".join(_front(rest, k, kind))
    wh, rest = _wh_phrase(w)
    if not rest:
        return None
    if rest[0] == "to":
        return " ".join(wh + rest) if relayed else None
    if rest[0] in ("i", "me") or (relayed and rest[0] in ("he", "she")):
        return None
    if rest[0] in _AUX or rest[0] in _HAVE:
        return " ".join(wh + rest)
    if wh[0] in ("what", "who", "which", "whose") and rest[0] in _VERBS:
        return " ".join(wh + rest)
    k, kind = _find_verb(rest)
    if k is None:
        return " ".join(wh + rest)
    if rest[0] == "we" and rest[k] in ("would", "will", "could", "might"):
        return None  # plans, not facts: "when we would get there", "where we could go"
    if wh == ["what"] and kind == "do" and k + 1 < len(rest) and rest[k + 1] != "to":
        # "what animals live in the desert": "what animals" is the subject, not "what" + "animals ... live".
        return " ".join(wh + rest)
    return " ".join(wh + _front(rest, k, kind))


def rewrite(turn):
    """The message with its framed ask as a direct question, or None when there is no frame."""
    sents = list(turn.sentences)
    for i, s in enumerate(sents):
        s = s.rstrip(" ?")
        m = _RELAYED.search(s) or _TASK.search(s)
        relayed = m is not None
        if m is None:
            m = _SELF.search(s)
        if m is None:
            continue
        clause = _CUT.sub("", m.group("clause")).strip()
        q = question(clause, relayed)
        if not q:
            return None
        before = [x for x in sents[:i] if x.strip(" ?")]
        lead = s[:m.start()].strip()
        lead = re.sub(r"(?:^| )(?:and|but|so|then|well|hey|hi|ok|okay|um|quick question)$", "", lead).strip()
        if lead:
            before.append(lead)
        after = [x for x in sents[i + 1:] if not all(t in _EMPTY for t in x.split())]
        # The framed question goes last, so it is the ask and the user's own follow-up is context: the
        # full message, with that follow-up as its ask, already gets the other reading.
        parts = [x if x.endswith("?") else x + " ." for x in before + after] + [q + " ?"]
        return " ".join(parts)
    return None


class RelayedAsk(object):
    name = "relayed_ask"
    # Every frame contains one of these words.
    keywords = frozenset(("asked", "asks", "asking", "wondering", "wondered", "wonder", "wonders", "curious",
                          "know", "homework", "worksheet", "quiz", "test", "exam", "assignment", "textbook",
                          "project", "flashcard", "flashcards", "lesson", "tell", "remind", "teach", "explain",
                          "idea", "ideas", "clue", "sure", "understand", "understood", "knew", "remember",
                          "forgot", "forget", "figure", "learn"))
    priority = 0
    # A relayed answer must be at least topical; below this the full message's own reply stands.
    floor = 0.3

    def propose(self, turn, ctx):
        text = rewrite(turn)
        if not text or text.rstrip(" ?.") == turn.text.rstrip(" ?."):
            return []
        sub = make_turn(text)
        sub_ctx = Context(ctx.seed, ctx.memory, ctx.history)
        cands, priorities = [], {}
        for m in router.modules_for(sub):
            if m.name == self.name:
                continue
            priorities[m.name] = getattr(m, "priority", 0)
            for c in m.propose(sub, sub_ctx) or ():
                if not c.module:
                    c.module = m.name
                cands.append(c)
        best = arbiter.choose(cands, priorities)
        if best is None or best.score < 0.04:
            return []
        note = best.module + "|" + (best.note or "")
        if best.score < self.floor:
            # A topic fallback for the framed question ("weather.rainbow") beats the full message's,
            # which the frame words pick ("my students asked me" -> teaching tips), but no real answer.
            return [Candidate(best.text, 0.06, self.name, note)]
        return [Candidate(best.text, best.score - 0.02, self.name, note)]


MODULE = RelayedAsk()
