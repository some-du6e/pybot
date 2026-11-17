"""Kinds of ask, for knowledge entries that say which asks they answer.

An entry may carry "qtypes" (it answers only these kinds of ask) or "not_qtypes" (it skips
these); modules/knowledge.py checks them. A kind is a Turn.qtype (asks.QTYPES) or one of the
derived kinds in DERIVED, which cut across the qtypes:

    ideas   the ask wants options to pick from, not a method: ideas or suggestions, kinds or
            types of a thing, popular ones, toppings, fillings, flavors and add-ins, side
            dishes and what to serve with a dish. The
            parser labels these advice, list, fact and even yesno, so no qtype can stand in.
            Asking for ideas on how to do something wants a method, so it is not an ideas ask.

The words are looked for in the ask clause (Turn.focus), so a context sentence that mentions a
side dish does not turn a how-long ask into an ideas ask. A bare ask that names nothing of its
own (any suggestions, can you help) is about its context, as Turn.subject is: then the other
clauses decide, and the bare ask's own "suggestions" counts for nothing, since it only asks
for help.
"""

import re

from .asks import QTYPES
from .focus import vague

DERIVED = ("ideas",)
KINDS = frozenset(QTYPES + DERIVED)

# "ideas", not "idea": a good idea to do something asks whether it is wise.
_IDEA_WORDS = re.compile(
    r"(?:^| )(?:ideas|suggestions?|suggest|inspiration|kinds|types|sorts|varieties"
    r"|toppings|fillings|flavors|flavours|add ins|mix ins"
    r"|(?:what|which) (?:kinds?|types?|sorts?)|popular"
    r"|side dish(?:es)?|sides"
    r"|(?:a|good|nice|easy|quick|simple|healthy|tasty|best|great|what|which|any|some) side"
    r"(?! effects?(?= |$)| of(?= |$)| by(?= |$)| hustle| job| gig| plank| table| bar(?= |$))"
    r"|serve (?:\w+ ){0,3}(?:with|alongside)|go(?:es)? (?:well |nicely |best |great )?(?:with|alongside)"
    r"|pairs? (?:well |nicely |best )?with|pairing|pairings)(?= |$)")

# A method ask, even when it asks for ideas or suggestions; a "why" ask wants a reason.
_HOW = re.compile(r"(?:^| )(?:how (?:to|do|does|can|could|should|would|i|we|you)|ways? to|steps? (?:to|for))(?= |$)"
                  r"|^(?:but |so |and )?why ")

# Kinds the user already has ("two kinds of bread") ask for nothing.
_COUNTED = re.compile(r"(?:^| )(?:two|three|four|five|both|several|\d+) (?:kinds|types|sorts|varieties)(?= |$)")

# Asks that want a method, a number, a reason, a time or a meaning are never ideas asks.
_NOT_IDEAS = frozenset(("howto", "quantity", "why", "when", "definition"))


# Verbs of a bare ask for help or an opinion, on top of focus.vague's words.
_ASK_VERBS = frozenset(("think", "thoughts", "recommend", "suggest", "advise", "say", "know", "help", "please"))


def _bare(focus):
    return vague([w for w in focus.split() if w != "?" and w not in _ASK_VERBS])


def _asks_options(text):
    return bool(_IDEA_WORDS.search(_COUNTED.sub(" ", text))) and not _HOW.search(text)


def is_ideas(turn):
    """True when the ask wants options (see the module docstring)."""
    if turn.qtype in _NOT_IDEAS:
        return False
    focus = turn.focus or turn.text
    if not _bare(focus):
        return _asks_options(focus)
    return focus != turn.text and _asks_options(turn.text.replace(focus, " ").strip())


def kinds(turn):
    """The kinds of the ask: its qtype and the derived kinds that apply."""
    if is_ideas(turn):
        return frozenset((turn.qtype, "ideas"))
    return frozenset((turn.qtype,))
