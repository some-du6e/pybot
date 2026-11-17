"""Family situations people ask about with their own context: parents who push for perfect grades,
and a sibling or parent who shuts down in an argument while the user wants to talk it out.

Without these the asks got the catch-all `family.general` tip, or an entry that matched one loose word
("stressing" went to stress relief). Teen curfews, a parent who yells, feeling heard, a grandparent who
ignores the house rules and the twin, half-sibling and by-marriage facts live in parent_asks.py.
"""

from .words import PARENTS, PARTNER, SIB

_WORK = ["boss", "coworker*", "co worker*", "colleague*", "manager", "employee*", "customer*", "client*"]


ENTRIES = [
    {"id": "family.communication.parent_pressure",
     "any": ["pressure", "pressuring me", "pressures me", "pushing me", "push me", "pushes me", "expect too much",
             "expectations", "straight a's", "straight as", "perfect grades", "all a's", "too strict", "so strict"],
     "also": [["my parents", "my mom", "my dad", "my mum", "my mother", "my father", "my family", "my folks"],
              ["grade", "grades", "school", "college", "study", "studying", "exam", "exams", "test", "tests",
               "straight a's", "straight as", "all a's", "gpa", "report card", "university"]],
     "not": PARTNER + ["peer pressure", "blood pressure", "tire pressure", "water pressure", "my son",
                       "my daughter", "my kids", "my child"],
     "answers": ["Pick a calm moment, not right after a grade comes back, and start with what you agree on: 'I know "
                 "you want me to do well, and I want that too.' Then be specific about what the pressure is doing, "
                 "like losing sleep or dreading tests, and suggest what would help, such as judging effort instead "
                 "of grades. If it's hard to say out loud, write them a letter, or ask a school counselor to help "
                 "you start the conversation."],
     "ask": ""},
    {"id": "family.siblings.conflict_styles",
     "any": ["shuts down", "shut down", "shuts off", "goes quiet", "go quiet", "silent treatment", "stonewall*",
             "withdraws", "walks away", "needs space", "need space", "talk things out", "talk it out",
             "talk it through", "talk things through", "cool off", "cool down"],
     "also": [SIB + PARENTS + ["cousin", "cousins"],
              ["disagree", "disagreement", "disagreements", "argue", "argument", "arguments", "fight", "fights",
               "conflict", "conflicts", "upset", "tension", "communicate"]],
     "not": PARTNER + _WORK + ["computer", "laptop", "phone", "pc", "my son", "my daughter", "my kids"],
     "answers": ["You just handle conflict differently: one of you needs time to process, the other wants it "
                 "settled now. Agree on a pause, so when things get tense either of you can say 'I need some time' "
                 "and you both come back to it later that day. When you talk, keep it short and calm, say 'I feel' "
                 "instead of 'you always', and ask for their side before giving yours. Texting first can help someone who freezes "
                 "up face to face."],
     "ask": ""},
]
