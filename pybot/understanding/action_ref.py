"""Quantity follow-ups whose "that" or "it" is the job the user just asked how to do (task #942).

After "How do I tape an ankle for basketball?", "How long does that take?" asks how long the
taping takes, not the ankle, so the noun rewrite coref and demonstrative make ("how long does
ankle take ?") loses what the question is about. resolve(raw, history) rewrites the bare ask with
the previous message's action instead:

    "How do I back up my iPhone?"            "How long does that take?"  -> "how long does it take to back up my iphone ?"
    "I want to knit a scarf. Any tips?"      "How long will it take me?" -> "how long does it take to knit a scarf ?"
    "How do I clean the fans in my laptop?"  "How often should I do it?" -> "how often should i clean the fans in my laptop ?"

Only these bare asks change: how long or how much time "that"/"it"/"this" takes or lasts, and
how often or how long to do it. The action is the verb phrase of the previous user message's
how-to question ("how do I ...", "what's the best way to ...") or, failing that, of its plan
("I want to ...", "I'm trying to ..."), cut before a reason or a condition ("so the yolks don't
turn green"). Everything else returns "", so coref and demonstrative handle it as before.
"""

import re

from .normalize import make_turn

_LEAD = r"^(?:(?:and|so|ok|okay|cool|great|nice|also|but|then|oh|alright|perfect) )*"
_TAKE = re.compile(_LEAD + r"how (?:long|much time|many (?:minutes|hours|days|weeks|months|years)) (?:does|will|would|should|could|can|might|is going to|do) "
                   r"(?:that|it|this|all that|all of that|the whole thing) (?:usually |normally |typically |generally "
                   r"|roughly |actually |really )?(?:take|last|need)(?: me| us| you| a beginner| someone| people)?"
                   r"(?: to do)?(?: usually| normally| typically| roughly| on average| in total| overall| to finish)?"
                   r" ?\??$")
_OFTEN = re.compile(_LEAD + r"how (?:often|frequently|regularly|many times a (?:day|week|month|year)) "
                    r"(?:should|do|can|would|must|could) (?:i|we|you) (?:do|repeat) (?:that|it|this)"
                    r"(?: again)? ?\??$")
_DO_LONG = re.compile(_LEAD + r"how long (?:should|do|can|would|must|could) (?:i|we|you) (?:do|keep doing|keep up) "
                      r"(?:that|it|this)(?: for)?(?: each time| every time| at a time| each day| a day)? ?\??$")

# The previous message's action: a how-to question first, then a plan.
_HOWTO = re.compile(r"\b(?:how (?:do|can|should|would|could|might|must) (?:i|we|you|one)|(?:what is|whats) (?:the|a) "
                    r"(?:best|easiest|quickest|fastest|right|proper|safest|simplest|good|correct) way to|is there a "
                    r"(?:good |easy |quick |simple |safe )?way to|what is the trick to|how to) "
                    r"(?:go about |best |properly |safely |actually |even |quickly |easily )?(?P<vp>[a-z].*)$")
_PLAN = re.compile(r"\b(?:i|we|and|but) (?:want|need|would like|am trying|are trying|am going|are going|plan|am planning|"
                   r"are planning|hope|am hoping|have to|would love) to (?:finally |start to |learn to |try to )?"
                   r"(?P<vp>[a-z].*)$")
_CUT = re.compile(r" (?:so that|so|because|since|without it|before i|before we|but|and what|and how|and which|and is|"
                  r"and are|and do|and does|and should|and can|or should|any tips|any advice|any ideas|is there|"
                  r"what do you|do you have|if possible|please)\b.*$")
# Verb phrases that hold no action of their own, or point at something else again.
_NOT_START = frozenset("""
    a an the my your our his her their this that these those it they them i we you he she there here
    be is are was were am do does did get have has had make know tell think feel say ask help
""".split()) - frozenset(("get", "make", "do"))
_POINTERS = frozenset("it its they them this that these those".split())
_LIGHT = frozenset(("do", "make", "get"))


def _action(message):
    """The verb phrase of the job the message asks about, or ""."""
    sentences = [s.replace(" ?", "").strip() for s in make_turn(message or "").sentences]
    for pattern in (_HOWTO, _PLAN):
        for sentence in reversed(sentences):
            m = pattern.search(sentence)
            if not m:
                continue
            vp = _CUT.sub("", m.group("vp")).strip()
            words = vp.split()
            if len(words) < 2 or len(words) > 12 or words[0] in _NOT_START or _POINTERS & set(words):
                continue
            if words[0] in _LIGHT and len(words) < 3:
                continue  # "do it", "make one": nothing to name
            return vp
    return ""


def resolve(raw, history):
    """The bare quantity ask in `raw` rewritten with the previous message's action, or ""."""
    if not history:
        return ""
    turn = make_turn(raw or "")
    if not turn.sentences:
        return ""
    ask = turn.sentences[-1].strip()
    if _TAKE.match(ask):
        head = "how long does it take to "
    elif _OFTEN.match(ask):
        head = "how often should i "
    elif _DO_LONG.match(ask):
        head = "how long should i "
    else:
        return ""
    action = _action(history[-1][0])
    if not action and len(history) > 1 and len((history[-1][0] or "").split()) <= 8:
        action = _action(history[-2][0])  # "How long does that take?" then "And how often should I do it?"
    if not action:
        return ""
    before = " ".join(s.replace(" ?", "") for s in turn.sentences[:-1])
    return (before + ". " if before else "") + head + action + " ?"
