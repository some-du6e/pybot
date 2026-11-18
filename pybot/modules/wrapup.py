"""Wrap-ups mid-conversation: "Thanks for the help!", "Okay, I'll try that.", "That sounds great,
I'll look into memory foam mattresses." The reply thanks the user back in a sentence or two tied
to what was discussed: the plan they just named ("Trying the green lentils sounds like a great
plan."), then a send-off for what the conversation is about ("Have a wonderful time at the
wedding!"), sometimes with one short last tip.

It fires only mid-conversation (ctx.history is not empty) and only when nothing is left of the
message once its thanks, acknowledgement and plan clauses are taken out, so a new question or new
details ("Thanks! What about for kids?", "Yes, please make a list", "I live in Denver") go to the
modules that answer them. A thanks on the first turn stays with smalltalk. Send-offs live in
pybot/modules/wrapup_sendoffs.py.
"""

import re

from ..compose.text import cap, pick
from ..core.types import Candidate
from ..memory import user_facts
from ..understanding.normalize import make_turn, normalize
from .fallback import MODULE as _FALLBACK
from . import wrapup_sendoffs as _sendoffs

# Matched on the normalized text (contractions expanded: "i will", "that is", "i am").
_FOR = r"(?: for(?: (?!i |but |also |what |how |why |where |which |when |who |if |so |and i )[a-z']+){1,12})?"
_THANKS = (r"(?:many |big |huge )?(?:thank you|thanks|thank u|cheers|much appreciated|i (?:really |truly |do )?appreciate"
           r"(?: (?:it|that|this|you|everything|all of (?:it|this|that)|all (?:that|this)|(?:the|your|all (?:the|your))"
           r"(?: [a-z]+){1,3}))?)(?: (?:so|very) much| a lot| a bunch| a ton| tons| again| a million| heaps| loads)*" + _FOR)
_WOW = (r"(?:okay|ok|alright|all right|right|great|awesome|perfect|cool|nice|wonderful|amazing|excellent|fantastic|sweet|"
        r"brilliant|lovely|super|gotcha|got it|understood|noted|(?<!i )will do|sure|yes|yeah|yep|wow|oh|ah|aha|good|interesting|"
        r"fair enough|true|no|nope|hmm|well|so|then|now|definitely|absolutely|exactly|really)")
# Longer phrases first: the first alternative that fits wins, and "good" alone would leave "to know".
_GOOD = (r"(?:(?:exactly |just )?what i (?:needed|was looking for)|a (?:lot of|big|huge|great) help|a relief|"
         r"(?:good|great|nice) to know|news to me|new to me|worth (?:a try|trying|a shot)|(?:easy|simple) enough|"
         r"(?:a )?(?:(?:really |very )?(?:good|great|nice|fun|smart|solid|clever|brilliant|helpful|useful|wonderful|perfect) )?"
         r"(?:plan|idea|ideas|tip|tips|suggestion|suggestions|point|advice|option|options|choice|start|place to start|list|"
         r"recommendation|recommendations)|"
         r"great|good|helpful|useful|perfect|awesome|interesting|fascinating|amazing|wonderful|cool|fun|easy|doable|"
         r"reasonable|manageable|nice|delicious|lovely|fantastic|excellent|informative|smart|simple|straightforward|clear|"
         r"true|right|fair|tasty|beautiful|exciting|incredible|neat|handy|practical|reassuring|encouraging|insightful)")
_ACKS = [
    _WOW,
    r"(?:that|this|it|those|these|they|all of (?:that|this)|all (?:that|this)|everything) (?:is|are|was|were|sounds?|seems?|looks?)"
    r"(?: like)?(?: (?:really|very|so|super|pretty|quite|all|extremely|incredibly|definitely|actually|such|a|really a))* " + _GOOD,
    r"(?:sounds?|seems?|looks?)(?: like)?(?: (?:really|very|so|super|pretty|quite|a))* " + _GOOD,
    r"(?:(?:that|this|it) )?(?:makes|made) (?:a lot of |perfect |total |complete |so much |more |much more )?sense(?: now)?",
    r"(?:that|this|it|you|those|these) (?:really |definitely |both )?(?:helps|helped|help)(?: (?:a lot|me|me a lot|so much|a bunch|a ton|out))*",
    r"(?:that|this) (?:clears|cleared) (?:it|that|things|everything) up",
    r"(?:you have been|you are|you were) (?:(?:really|very|so|super|a|such a) )*(?:helpful|great|amazing|awesome|kind|"
    r"(?:big|great|huge) help|the best|a lifesaver|a life saver|a star)",
    r"(?:good|great|nice|glad) to know",
    r"(?:good|great|nice|smart|fun) (?:idea|ideas|tip|tips|advice|point|suggestion|suggestions|plan)",
    r"(?:i|we) (?:really )?(?:like|love) (?:that|this|it|those|these|the sound of (?:that|it)|(?:that|this|your) (?:idea|suggestion|plan))",
    r"i (?:think i )?(?:see|understand|get it|get that|got it|get|follow)(?: (?:it|that|now|better|what you mean|the difference|it all))*",
    r"(?:now )?i (?:know|understand) (?:what to do|where to start|more|a lot more|better|how it works)(?: now)?",
    r"that is (?:all|it|everything)(?: i (?:needed|need|wanted|wanted to know|need to know|was looking for))?(?: for (?:now|today))?",
    r"i am (?:all )?(?:set|good|sorted)(?: (?:now|for now|then))?",
    r"(?:i have )?no (?:more|other|further) questions?(?: (?:for now|right now))?",
    r"nothing else(?: for now)?",
    r"(?:i think )?(?:i am|i feel) (?:(?:so|really|much|a lot|very|super|pretty|more|a bit|a little) )*(?:excited|ready|better|"
    r"confident|relieved|glad|happy|grateful|inspired|motivated|prepared|informed|equipped|reassured)(?: now)?(?: (?:to (?:try|get started|start)(?: (?:it|this|that|them))?|about (?:it|this|that)))?",
    r"have a (?:good|great|nice|lovely) (?:day|one|night|evening|weekend)",
    r"(?:bye|goodbye|see you|talk (?:to you )?(?:later|soon)|take care)(?: (?:later|soon|now))?",
    r"(?:and )?(?:i will )?see how (?:it|that|they|things|everything) (?:goes|go|works|turns out)",
    r"(?:and )?(?:i will )?(?:let you know|report back)(?: how (?:it|that|they|things|everything) (?:goes|go|went|turns? out))?",
]
_ACK = re.compile(r"(?:^| )(?:" + "|".join(_ACKS) + r")(?= |$)")
_THANK = re.compile(r"(?:^| )" + _THANKS + r"(?= |$)")
_MODALS = (r"(?:will|am going to|are going to|am gonna|are gonna|might|may|should|can|could|need to|have to|plan to|shall|"
           r"would|will have to|will need to)")
_PLAN = re.compile(r"(?:^| )(?:(?:so|then|and|i think|i guess|i suppose|maybe|perhaps|probably|definitely|yes|yeah) )*"
                   r"(?:i|we) " + _MODALS + r"(?P<plan>(?: [a-z']+)+)$")
_STOP_PLAN = re.compile(r"(?:^| )(?:but|how|what|why|where|which|when|who|whether|if|wonder|please|anything|any|know|"
                        r"recommend|suggest|tell|explain|question|questions|or|because|although|though)(?= |$)")
_FILLER = frozenset("""a again ah also and as but dude enough everything for friend hey lot man mate much now oh pal pybot
    really so the then too um very well yes you""".split())
_LEAD = frozenset("definitely probably certainly totally really just also now first then actually surely absolutely".split())
# Verbs that start a plan someone makes after advice ("I'll try that", "I'll look into it").
VERBS = frozenset("""
    add adopt aim apply ask avoid bake book bookmark borrow bring brush budget buy call cancel change charge check choose
    clean compare consider contact cook cut decorate discuss do download drink drop eat email encourage enjoy experiment
    explore feed figure find fix focus follow get give go google grab head hire install invest invite join keep let limit
    listen look make mention move note opt order organize pack pay pick plan plant play post practice practise prepare print
    put read reach reduce relax remember rent replace research rest return review run save schedule search see send set
    settle share shop show sign sort speak spend start stay stick stop store stretch study swap switch take talk teach test
    text think track train treat try turn update upgrade use visit wait walk watch wear work write
    bike breathe brew carry cycle dance floss hike hydrate jog layer meditate nap prep ride sit skip sleep soak stand swim
    unplug wake warm wash
""".split())
_NO_ECHO = frozenset("""a about again all an and around at both down each either everything for from in into it its
    me more my of off on one ones out over some something that the them these they this those through to try up us
    with you your shot go look""".split())
_SWAP = {"my": "your", "me": "you", "i": "you", "myself": "yourself", "mine": "yours", "our": "your", "us": "you",
         "we": "you", "ourselves": "yourselves", "i'm": "you're", "am": "are"}
_RAW_PLAN = re.compile(r"\b(?:I|we)(?:['\u2019]ll| will| am going to|['\u2019]m going to|['\u2019]m gonna| am gonna| might| should| can| could| need to|"
                       r" have to| plan to)\s+(?P<plan>[^.!?;,]+)", re.I)
_RAW_LEAD = re.compile(r"^(?:(?:definitely|probably|certainly|totally|really|just|also|now|first|then|actually|surely|"
                       r"absolutely|try to|try and|make sure to|be sure to|go ahead and|go and)\s+)+", re.I)
_RAW_TAIL = re.compile(r"\s+(?:then|too|as well|for sure|now|first|later|soon|again|thanks|thank you)$", re.I)
_DOUBLE = frozenset("get put set cut run swim stop shop plan sit jog chat dig hit drop grab plug skip slim prep step".split())

# A plan that settles a purchase ("I'll go with the Echo") gets "Enjoy your new speaker!", not "find the perfect".
_DECIDED = frozenset(("Going", "Getting", "Buying", "Ordering", "Picking", "Choosing", "Taking"))
_OPEN = ("You're welcome!", "You're very welcome!", "Happy to help!", "Glad I could help!", "My pleasure!")
_OPEN_GOT = ("You're welcome! I'm glad it makes sense now.", "Happy to help! I'm glad that cleared it up.",
             "You're welcome, I'm glad it clicked!")
_ACK_ONLY = ("Glad that helps!", "I'm glad that's useful!", "Happy to help!")
_ECHO = ("%s sounds like a great plan.", "%s is a great idea.", "%s sounds like a smart move.")
_PLAN_ONLY = ("Sounds like a plan!", "That sounds like a good plan!", "Great, that sounds like a plan!")
# "Yes, thanks" and "Sure, that would help" accept something offered: the reply should deliver it.
_OFFER = re.compile(r"(?:(?:oh|okay|ok|well) )?(?:yes|yeah|yep|yup|sure|please)(?= |$)")
_UNDERSTOOD = re.compile(r"(?:^| )(?:makes? (?:a lot of |perfect |total |more )?sense|i (?:think i )?(?:understand|get it|get|see|got it|follow)"
                         r"|clear(?:s|ed)? (?:it|that|things) up|explaining|clarifying)(?= |$)")


def ing(verb):
    """try -> trying, make -> making, get -> getting."""
    if verb.endswith("ie"):
        return verb[:-2] + "ying"
    if verb in _DOUBLE:
        return verb + verb[-1] + "ing"
    if verb.endswith("e") and not verb.endswith(("ee", "ye", "oe")):
        return verb[:-1] + "ing"
    return verb + "ing"


def _squeeze(s):
    return " " + " ".join(s.split()) + " "


def parse(text):
    """("thanks" | "plan" | "ack", understood) when the normalized message is only a wrap-up, else None."""
    if not text or _OFFER.match(text) and not _UNDERSTOOD.search(text) or " please " in " " + text + " ":
        return None
    rest = " " + text + " "
    thanks = bool(_THANK.search(rest))
    rest = _squeeze(_THANK.sub(" ", rest))
    understood = bool(_UNDERSTOOD.search(text))
    acked = bool(_ACK.search(rest))
    rest = _squeeze(_ACK.sub(" ", _squeeze(_ACK.sub(" ", rest))))
    plan = False
    m = _PLAN.search(rest.rstrip())
    if m is not None:
        words = m.group("plan").split()
        lead = [w for w in words if w not in _LEAD]
        if not lead or len(words) > (16 if thanks else 12) or _STOP_PLAN.search(m.group("plan")):
            return None
        if lead[0] in ("try", "make") and len(lead) > 1 and lead[1] in ("to", "sure"):
            lead = [w for w in lead[2:] if w not in ("to", "sure")] or lead
        if not thanks and lead[0] not in VERBS:
            return None
        plan = True
        rest = rest[:m.start()]
    if any(w not in _FILLER for w in rest.split()):
        return None
    if thanks:
        return "thanks", understood
    if plan and (acked or not rest.strip()):
        return "plan", understood
    if acked:
        return "ack", understood
    return None


def echo(raw):
    """The plan the user named, as a gerund phrase in the second person, or "" when it is only a
    pronoun ("I'll check those out") or too long to repeat."""
    m = None
    for m in _RAW_PLAN.finditer(raw):
        pass
    if m is None:
        return ""
    plan = _RAW_LEAD.sub("", m.group("plan").strip())
    while True:
        cut = _RAW_TAIL.sub("", plan)
        if cut == plan:
            break
        plan = cut
    words = plan.split()
    if len(words) < 2 or len(plan) > 60:
        return ""
    verb = words[0].lower()
    if verb not in VERBS or verb in ("let", "think", "see", "do", "give", "keep", "remember", "note", "figure", "wait"):
        return ""
    if verb == "consider" and words[1].lower().endswith("ing"):
        words, verb = words[1:], words[1].lower()
        if len(words) < 2:
            return ""
    rest = words[1:]
    if not any(w.lower().strip("'") not in _NO_ECHO for w in rest):
        return ""
    if any(w.lower() in ("and", "or", "but") for w in rest):
        return ""
    out = [_SWAP.get(w.lower(), w) for w in rest]
    head = verb if verb.endswith("ing") else ing(verb)
    return cap(head) + " " + " ".join(out)


_OPENER = re.compile(r"^([A-Z][^!,.?]*?)([!,])\s*")


def _named(first, name):
    """The opener with the name the user gave: "You're welcome, Ben!", "Happy to help, Mei! I'm
    glad that cleared it up." An opener that runs on after a comma ("You're welcome, I'm glad it
    clicked!") ends at the name instead."""
    m = _OPENER.match(first or "")
    if not name or not m:
        return first
    rest = first[m.end():]
    return "%s, %s!%s" % (m.group(1), name, " " + cap(rest) if rest else "")


class WrapUp(object):
    name = "wrapup"
    keywords = frozenset("""thanks thank appreciate appreciated cheers will going gonna sounds sound makes sense helps helped
        helpful got see understand get okay ok alright great awesome perfect cool nice wonderful amazing excellent fantastic
        good interesting set all""".split())
    priority = 6

    def propose(self, turn, ctx):
        if not ctx.history or "?" in turn.raw:
            return []
        got = parse(turn.text)
        if got is None:
            return []
        kind, understood = got
        users = [normalize(u or "") for u, _ in ctx.history] + [turn.text]
        topic = None
        for u in ctx.history[:2]:
            topic = _FALLBACK.topic(make_turn(u[0] or ""))
            if topic is not None:
                break
        said = " ".join(r or "" for _, r in ctx.history).lower()
        plan = echo(turn.raw)
        decided = plan.split(" ", 1)[0] in _DECIDED
        send = _sendoffs.sendoff(users, topic.id if topic is not None else "", ctx.rng, said, decided)
        if kind == "thanks":
            first = pick(ctx.rng, _OPEN_GOT if understood and not plan else _OPEN)
        elif kind == "plan":
            first = "" if plan else pick(ctx.rng, _PLAN_ONLY)
        else:
            first = pick(ctx.rng, _OPEN_GOT[1:] if understood else _ACK_ONLY)
        parts = [_named(first, user_facts.facts(ctx.memory).get("name"))]
        if plan:
            parts.append(pick(ctx.rng, _ECHO) % plan)
        parts.append(send)
        text = " ".join(p for p in parts if p)
        return [Candidate(text, 0.98 if kind == "thanks" else 0.9, note=kind)]


MODULE = WrapUp()
