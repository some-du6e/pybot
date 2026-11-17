"""Yes/no verdict cells for the fallback topics, by predicate.

Any .py file here may define YESNO = {topic id: cells}. The fallback merges them into that
topic's `yesno` slot and answers a yes/no ask with the cell for its predicate family
(understanding/predicate.py parses "Is coffee bad for you?" as healthy, negated):

    YESNO = {
        "food.coffee": {
            "healthy": "Yes, for most adults coffee is fine in moderation: ...",
            "safe:pregnan*": "...",          # only when one of these triggers is in the message
            "not": ["kids", "dog*"],          # no cell at all when one of these is
        },
    }

Write every cell for the plain word of its family ("Is it safe?", "Is it hard?", "Is it
worth it?") and open with the verdict: "Yes", "No", "Not really", "Generally, yes" or
"Usually, yes" flip for the opposite word ("dangerous", "easy", "a waste of money"). When the
answer depends on the details, open with a neutral phrase instead ("It can be:", "It depends
on..."), never with a yes or no the flip would turn wrong. Give one or two specifics that
back the verdict, at most 250 characters so the topic's follow-up question still fits.
Families: safe, healthy, okay, polite, normal, worry, popular, worth, idea, good, should,
need, can, hard, late, works, enough, cost, legal, eco (see CHAIN in predicate.py for which
cell answers a family that has none). Only write a cell when the topic decides the answer;
otherwise leave it out and the topic's tip answers as before.
"""
