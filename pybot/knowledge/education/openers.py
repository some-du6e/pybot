"""Verdict openers for education answers (this file has no ENTRIES).

`verdict(yes, no, plain, rest)` builds an answer function: a yes/no ask gets `yes + rest` ("Can I go
back to college?" -> "Yes, ..."), a yes/no ask about a worry gets `no + rest` ("Is it too late to go
back?" -> "No, ..."), and any other ask gets `plain + rest`."""

import re

_YESNO = re.compile(r"^(?:are there|is there|is it|is a|is an|is|are|am i|can|could|do|does|did|will|would|should|"
                    r"has|have|was|were) ")
# Worries a "no" answers: "is it too late", "is it bad", "do employers look down on it".
_WORRY = ("too late", "too old", "bad", "a bad idea", "embarrassing", "look down", "looked down", "frowned upon",
          "a mistake", "a waste", "waste of", "stupid", "dumb", "worthless", "useless", "weird", "shameful",
          "a scam", "fake", "for losers", "too hard", "impossible", "look bad", "looks bad", "hurt", "ruin",
          "ruined", "a problem")


def verdict(yes, no, plain, rest):
    def answer(turn, ctx):
        if not _YESNO.match(turn.focus):
            text = plain + rest
        elif any(turn.has(w) for w in _WORRY):
            text = no + rest
        else:
            text = yes + rest
        return text[0].upper() + text[1:]
    return answer
