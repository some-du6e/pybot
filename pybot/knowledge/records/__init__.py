"""Record tables for pybot/modules/records.py ("What's the tallest mountain in the world?").

Any file here may define three things (no ENTRIES, so the knowledge module ignores them):

    NOUNS = {"mountain": ("mountains", "peak", "peaks"),       # key: the phrases that name it,
             "land animal": ("land animals", "land mammal")}   # normalized, plurals listed too
    COUNTED = {"moons": ("moon",)}            # things in "which planet has the most moons?"
    RECORDS = [
        {"id": "earth.mountain_tallest",      # unique within records
         "dims": ("tall", "high", "big"),     # rank dimensions (modules/records.py _RANKS);
                                              # "most moons" for a COUNTED ask
         "noun": "mountain",                  # a NOUNS key, or a tuple of keys
         "where": ("", "earth"),              # optional: the places the record holds for. "" is
                                              # the world; others: space, body, sea, land, air,
                                              # crust, sun, or a region (africa, us, uk, ...)
         "holder": ("everest",),              # optional: names that make "Is X the ...?" a yes
         "past": True,                        # optional: not for "alive today" asks
         "text": "Mount Everest is ..."},     # the reply: the record first, one vivid detail
    ]

A noun with a place qualifier also tries the joined key: "the fastest animal on land" looks up
"land animal" when no "animal" row holds for "land". Keep a row's text under about 330
characters, true for every way the row can be asked, and leave out records whose answer changes
from year to year (the richest person, the oldest person alive) unless the row says so.
"""
