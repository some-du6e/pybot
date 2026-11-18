"""Does the ask clause name its own subject, apart from the context around it?

"I'm starting a new job in a lab. Any tips for improving my communication skills?" asks about
communication skills; the lab is context. "I'm looking for a new frying pan. Can you suggest
some affordable options?" asks about the pan: the ask only adds "affordable". A matcher that
found its trigger words only in the context should yield to one that matched the ask in the
first case, and not in the second.

`own_subject(turn)` tells the two apart from the Turn fields filled by asks.py: it returns an
Ask when the ask brings content words the context does not have, else None. `Ask.names(phrase
words, star)` says whether a trigger matched in the ask names one of those new words, so "dog"
in "My dog has fleas. Can my dog eat bananas?" does not tie a flea answer to the ask.
"""

from .common_words import COMMON

# Words that name no subject of their own: kinds of answer, qualities and stock verbs. A subject
# made only of these ("affordable options", "fun activities", "good brands") is the context's.
_VAGUE = frozenset("""
    option options idea ideas way ways thing things tip tips suggestion suggestions advice
    recommendation recommendations kind kinds type types sort sorts brand brands product products
    item items place places activity activities alternative alternatives choice choices example
    examples stuff method methods step steps strategy strategies technique techniques resource
    resources info information detail details basics pointer pointers trick tricks hack hacks
    affordable cheap cheaper cheapest inexpensive budget friendly easy easier easiest simple simplest
    quick quicker quickest fast faster healthy healthier healthiest great nice fun cool popular
    common better top different safe safer natural effective efficient practical useful helpful
    important main key basic beginner beginners right perfect ideal unique creative interesting
    cute fancy decent solid reliable recommended favorite favourite usual typical normal
    give take put keep find help try use start begin stop avoid improve choose pick buy
""".split())


def vague(words):
    """True when `words` name nothing of their own: function words, _VAGUE ones ("any tips"), "?"."""
    return all(w in COMMON or w in _VAGUE or not w.isalpha() for w in words)


def _stem(w):
    """Plural-blind form for comparing ask and context words: fleas/flea, dogs/dog."""
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w


# Words for dealing with, judging or talking about a situation: an ask whose new words are only
# these ("How do I handle this?", "Should I be worried?", "Is it my fault?") is about its context.
_COPING = frozenset(_stem(w) for w in """
    handle handling deal dealing cope coping manage approach address tackle navigate respond
    response react reaction fix solve resolve stop prevent calm overcome
    worry worried worrying concern concerned serious something wrong okay ok fine fault blame
    problem issue situation phase overreacting normal true
    punish punishment discipline consequence consequences intervene step let ignore wait
    talk say tell explain discuss bring raise support reassure comfort happen happening
""".split())


class Ask(object):
    """The ask clause: `seen` is (text, padded) for phrase matchers, `fresh` the stems of its
    content words that the rest of the message does not have."""

    __slots__ = ("seen", "fresh")

    def __init__(self, text, fresh):
        self.seen = (text, " " + text + " ")
        self.fresh = fresh

    def names(self, words, star=False):
        """Whether a phrase of `words` names a fresh word. `star` says which words are prefixes:
        True for the last one, or one flag per word."""
        if not isinstance(star, (tuple, list)):
            star = [False] * (len(words) - 1) + [star]
        for w, st in zip(words, star):
            if any(f.startswith(w) for f in self.fresh) if st else _stem(w) in self.fresh:
                return True
        return False

    def points_back(self):
        """Whether the ask's new words only ask how to deal with the context ("How should I
        respond?", "Is it my fault?"), so the context is what it asks about."""
        return self.fresh <= _COPING


def own_subject(turn):
    """An Ask when the message has context besides the ask and the ask's subject adds content
    words of its own, else None."""
    focus, subject = turn.focus, turn.subject
    if not focus or not subject or focus == turn.text or subject == turn.topic:
        return None
    words = subject.split()
    padded = " " + focus + " "
    rest = set(_stem(w) for w in turn.text.replace(focus, " ").split())
    fresh = set(_stem(w) for w in focus.split() if not vague((w,))) - rest
    content = [w for w in words if not vague((w,))]
    if not content or any((" " + w + " ") not in padded for w in content):
        return None
    if not any(_stem(w) in fresh for w in content):
        return None
    return Ask(focus, frozenset(fresh))
