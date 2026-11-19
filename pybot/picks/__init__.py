"""Pick tables for pybot/modules/pick_one.py: every .py file here defines PICKS = [...].

    {"id": "sports.freestyle",
     "items": ["freestyle", "front crawl"],   # one must be named in a recent reply
     "with": ["stroke", "strokes", "swim"],   # optional sense guard: one must be in the recent turns
     "traits": ["fastest", "popular"],        # trait keys of pick_one.TRAITS, or plain words
                                              # the ask may bring ("summer", "kids", "wildlife")
     "answers": ["Freestyle (front crawl) is the fastest stroke: ..."]}

Answers name the item first and give the reason in a sentence or two. Rows earlier in a file
win ties, so put the usual answer before the runner-up."""
