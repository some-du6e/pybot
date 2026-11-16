"""Last resort when nothing else fits. Always runs, always loses to a real answer."""

from ..compose.text import pick
from ..core.types import Candidate


class Fallback(object):
    name = "fallback"
    always = True
    priority = -100

    def propose(self, turn, ctx):
        if turn.question:
            text = pick(ctx.rng, ("That's a good question. It depends on the details, so could you tell me a bit more about your situation?",
                                  "Good question. Can you give me a little more detail so I can point you in the right direction?"))
        else:
            text = pick(ctx.rng, ("That sounds interesting. Tell me more about it?",
                                  "I see. What would you like to know about it?"))
        return [Candidate(text, 0.01)]


MODULE = Fallback()
