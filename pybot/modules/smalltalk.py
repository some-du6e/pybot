"""Greetings, thanks and goodbyes when that is all the message says."""

from ..compose.text import pick
from ..core.types import Candidate

GREET = frozenset(("hi", "hello", "hey", "hiya", "howdy", "greetings", "yo", "morning", "evening", "afternoon"))
FILLER = frozenset(("there", "good", "pybot", "bot", "again", "everyone", "all"))
THANKS = frozenset(("thanks", "thank", "you", "so", "much", "a", "lot", "very", "cheers", "appreciate", "it", "i"))
BYE = frozenset(("bye", "goodbye", "see", "you", "later", "ya", "night", "good", "take", "care", "cya"))


class SmallTalk(object):
    name = "smalltalk"
    keywords = GREET | frozenset(("thanks", "thank", "cheers", "bye", "goodbye", "cya"))
    priority = 5

    def propose(self, turn, ctx):
        w = turn.wordset
        if not w:
            return []
        if w <= GREET | FILLER and w & GREET:
            return [Candidate(pick(ctx.rng, ("Hello! How can I help you today?", "Hi there! What can I do for you?")), 0.97)]
        if w <= THANKS and (w & {"thanks", "thank", "cheers", "appreciate"}):
            return [Candidate(pick(ctx.rng, ("You're welcome! Anything else I can help with?",
                                             "Happy to help. Let me know if anything else comes up.")), 0.97)]
        if w <= BYE and (w & {"bye", "goodbye", "later", "night", "cya", "care"}):
            return [Candidate(pick(ctx.rng, ("Bye for now, take care!", "See you later. Have a good one!")), 0.97)]
        return []


MODULE = SmallTalk()
