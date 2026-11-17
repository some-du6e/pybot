"""Health: feeling overwhelmed. Where to start when everything piles up, and saying no.

An overwhelming workload belongs to work.stress.overwhelmed, homework to the education entries,
clutter to home.declutter and saying no to a boss or coworker to work.balance.say_no; those
name their setting and score higher, or are kept out with `not` lists."""

from ._shared import KIDS, PETS, STRESS_WORDS

START = ["where do i start", "where to start", "where do i begin", "where to begin", "how do i start",
         "get organized", "getting organized", "get organised", "prioritize", "prioritise", "too much to do",
         "so much to do", "do not know where", "break it down", "get on top of", "get everything done",
         "handle everything", "cope with everything", "juggling"]

ENTRIES = [
    {"id": "health.overwhelm.start",
     "any": ["overwhelm*", "too much on my plate", "so much on my plate", "a lot on my plate", "drowning in"],
     "also": [START],
     "not": PETS + KIDS + ["homework", "assignment*", "exam*", "studying", "school", "class", "classes", "clutter",
                           "declutter*", "mess", "messy", "wedding", "moving", "move house", "new baby",
                           "at work", "my job", "workload", "boss", "coworker*", "emails", "inbox"],
     "answers": ["Get it all out of your head first: write down everything on your mind, then circle the two or three "
                 "things that truly matter this week and postpone or drop the rest. Break the first one into a "
                 "10-minute step and start there, since momentum makes the rest feel lighter, and take a short walk "
                 "when it piles up again."],
     "ask": ""},

    {"id": "health.overwhelm.say_no",
     "any": ["say no", "saying no", "set boundaries", "setting boundaries", "people pleas*", "too many commitments",
             "overcommit*", "spread too thin", "stretched too thin", "stretched thin", "always say yes",
             "can not say no"],
     "also": [STRESS_WORDS + ["tired", "exhausted", "too much", "drained", "people", "friends", "family",
                              "everyone"]],
     "not": PETS + KIDS + ["my boss", "manager", "coworker*", "colleague*", "at work", "my job", "workload",
                           "extra work", "toddler", "teen*", "drugs", "alcohol", "peer pressure", "salesperson",
                           "telemarketer*"],
     "answers": ["A short script helps: thank them, give a brief honest reason or none at all, and offer an "
                 "alternative only if you mean it, like \"Thanks for thinking of me, but I can't take that on right "
                 "now.\" Pause before agreeing to anything (\"Let me check and get back to you\"), and remember that "
                 "every yes uses time you could spend recharging."],
     "ask": ""},
]
