"""Ordered sequences for pybot/modules/stages.py: "What is the first stage of a frog's life cycle?",
"What comes after the pupa?", "How many stages does a grasshopper have?", "What does a tadpole turn
into?", "What is the last stage of a star's life?".

Any file here may define SEQUENCES (no ENTRIES, so the knowledge module ignores it):

    SEQUENCES = [
        {"id": "frog",
         "names": ("frog", "frogs", "toad"),     # words that name the sequence; the longest match wins
         "implied": ("tadpole", "froglet"),      # stage words that name it on their own
         "of": "a frog's life cycle",            # "The first stage of <of> is ..."
         "unit": "stage",                        # stage, phase or step (default stage)
         "cycle": True,                          # the last stage leads back to the first
         "strict": False,                        # True: needs "life cycle" or "life stages" in the
                                                 # message, not just "stage" (plants, people, birds)
         "not": ("pet",),                        # phrases that rule the sequence out
         "summary": "...",                       # optional: the whole reply for count and list asks
         "stages": [
             {"name": "egg",                     # short name for lists and "after the egg stage"
              "aka": ("egg", "eggs", "spawn"),   # how people name this stage
              "label": "the egg",                # "The first stage ... is <label>."
              "a": "an egg",                     # "A tadpole turns into <a>."
              "text": "Frogs lay ..."},          # one or two sentences about this stage
         ]},
    ]

Keep each stage's text true when it follows "The second stage ... is <label>." and "After the X
stage comes <label>.", and under about 230 characters.
"""
