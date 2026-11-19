"""Follow-ups read with the earlier turn as context. The logic lives in pybot/memory/followup.py
(docs/conversations.md); this module only routes every turn there, since a follow-up names no
keyword of its own ("Which one is the biggest?"). First turns return at once."""

from ..memory import followup, more


class Conversation(object):
    name = "conversation"
    always = True
    priority = 0

    def warm(self):
        more.warm()   # the "more" texts for asks for more (memory/more.py)

    def propose(self, turn, ctx):
        if not ctx.history:
            return []
        return followup.propose(turn, ctx, self.name)


MODULE = Conversation()
