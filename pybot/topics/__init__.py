"""Topic tables for the fallback module (pybot/modules/fallback.py).

When no module has a real answer, the fallback finds the topic of the message here and
replies with that topic's general point for the kind of question asked, plus a short
follow-up question. Any .py file in this folder (subfolders too) may define TOPICS = [...]:

    {"id": "pets.dog_exercise",                    # unique, dotted: area.subtopic
     "any": ["walk*", "exercise*", "energy"],      # at least one must match
     "also": [["dog", "puppy"]],                   # optional; each group needs one match
     "not": ["cat"],                               # optional; none may match
     "tip": "Most adult dogs need ...",            # general advice: tips, what should I, statements
     "list": "Popular choices are ...",            # optional: "what are some X" asks
     "howto": "Start by ...",                      # optional: how do I / where do I start
     "fact": "X is ...",                           # optional: what/why/explain/compare asks
     "yesno": "Usually yes ...",                   # optional: is it / can I / do I need asks
     "ask": "How old is your dog?",                # short follow-up question
     "picks": True}                                # optional: the tip is a list of picks (films,
                                                   # games), so fact and yes/no asks it has no
                                                   # slot or cell for skip the topic; or list the
                                                   # id in topics/picks.py

Matching is on whole words of the normalized message ("do not", not "don't"), with "'s"
dropped. A single word also matches its plural ("dog" matches "dogs"); a trailing * matches
any ending ("walk*" matches walks, walking). A missing slot falls back to "tip". Each slot may
be a string or a tuple of wordings. Ids ending in ".general" are the area defaults: they need
only an area word and lose to any matching subtopic. Keep every reply under 300 characters
with its follow-up, and write subtopic triggers specific enough that a near miss does not fire.
"""
