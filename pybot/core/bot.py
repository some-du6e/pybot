"""Bot: the public entry point. One Bot is one conversation."""

from ..understanding.normalize import make_turn
from . import arbiter, registry, router
from .types import Candidate, Context

FALLBACK = "I'm not sure about that one. Could you tell me a bit more about what you're looking for?"


class Bot(object):
    def __init__(self, seed=0):
        self.seed = seed
        self.memory = {}
        self.history = []
        self.turns = 0
        self.last = None

    def reset(self):
        self.memory = {}
        self.history = []
        self.turns = 0
        self.last = None

    def reply(self, text):
        return self.respond(text).text

    def respond(self, text):
        """Like reply(), but returns the winning Candidate (text, score, module)."""
        turn = make_turn(text or "")
        ctx = Context(self.seed * 1000003 + self.turns, self.memory, self.history)
        candidates = []
        priorities = {}
        for m in router.modules_for(turn):
            priorities[m.name] = getattr(m, "priority", 0)
            for c in m.propose(turn, ctx) or ():
                if not c.module:
                    c.module = m.name
                candidates.append(c)
        best = arbiter.choose(candidates, priorities) or Candidate(FALLBACK, 0.0, "core.fallback")
        self.history.append((text, best.text))
        self.turns += 1
        self.last = best
        return best


def warm():
    """Load everything now instead of on the first reply: the lexicon, every module and its
    data (modules may define warm()), and the routing index. The eval calls this before
    timing anything, so expensive loading belongs here, not in propose()."""
    from ..understanding import normalize
    with registry.loading():
        normalize.normalize("hello")
        registry.knowledge_entries()
        for m in registry.modules():
            w = getattr(m, "warm", None)
            if callable(w):
                w()
        router.modules_for(make_turn("hello"))
