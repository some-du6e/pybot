"""Hobby tables for pybot/modules/hobby_talk.py. Any file here may define:

    HOBBIES = [
        {"id": "knitting",
         "names": ["knitting", "to knit"],      # whole-word phrases of the normalized text
         "loose": [],                           # names that count only in a hobby context
         "not": ["sweater"],                    # optional; any of these in the message drops the row
         "take": "Knitting is a great ...",     # the bot's take: verdict, why, how to start
         "start": "...", "supplies": "...",     # optional facet cells, each a direct answer
         "first": "...", "hard": "...", "cost": "...",
         "ask": "What would you like to knit first?"},   # follow-up for advice answers, "" for none
    ]
    INTERESTS = [{"id": "music", "names": [...], "text": "Since you love music, ...", "ask": "..."}]
    COLLECTIONS = [{"id": "stamps", "names": [...], "store": "Keep stamps in a stockbook ..."},
                   {"id": "any", "generic": True, "names": [], "store": "..."}]

Open every cell with the answer, name real things (stitches, brands, sizes, temperatures) and
keep it under 330 characters so the follow-up still fits. A take starts with the hobby's name
("Pottery is..."): a yes/no ask gets "Yes, pottery is...". Only write a facet cell when it
answers that facet for this craft better than the area's general tip.
"""
