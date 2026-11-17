"""Standing-crowd asks at concerts that the venue cells (knowledge/venues/live_music.py) answer
only in general: seeing the stage when you're short or stuck behind tall people, whether moving
up toward the front is rude, and keeping a group together in a big crowd."""

_SHOW = ["concert*", "gig", "gigs", "show", "shows", "crowd*", "festival*", "stage", "band", "bands", "mosh*",
         "general admission", "standing room", "the pit"]
# Shows that are not live music, and seated events where the crowd answer does not fit.
_NOT_MUSIC = ["movie*", "cinema", "film*", "tv", "television", "talk show*", "game show*", "car show*", "dog show*",
              "horse show*", "fashion show*", "trade show*", "air show*", "parade*", "fireworks", "game", "games",
              "match", "matches", "classroom", "school", "lecture", "church", "theater", "theatre", "broadway",
              "musical*", "opera", "ballet"]

ENTRIES = [
    {"id": "music.concert.short_view",
     "any": ["tall people", "tall person", "tall guy*", "taller people", "tall fans", "see the stage", "see over",
             "view of the stage", "block* my view", "block* the view", "blocking me", "front of the crowd",
             "to the front", "toward the front", "towards the front", "closer to the stage", "near the stage",
             "squeeze*", "push* forward", "push* to the front", "push* through", "push* past", "push* my way",
             "better view", "good view", "see anything", "see the band", "see the singer", "see the artist",
             "can not see", "cannot see", "short people", "short person", "i am short", "being short",
             "i am not tall", "i am really short", "i am pretty short", "i am so short"],
     "also": [_SHOW],
     "not": _NOT_MUSIC + ["seat*", "seated", "row"],
     "ask": "",
     "answers": ["Slipping into a gap that opens up is fair game, but shoving through people packed tight is bad "
                 "form, since they probably waited hours for that spot. Shorter fans do best on the barrier (be "
                 "there when doors open), on a step or slope at the back, or by the sound desk, where there's "
                 "often a little clearance. Asking politely works more often than you'd think."]},
    {"id": "music.concert.stay_together",
     "any": ["lose my friends", "lost my friends", "lose each other", "lost each other", "losing each other",
             "get separated", "got separated", "getting separated", "stay together", "staying together",
             "find each other", "finding each other", "lose track of each other", "meeting point", "meeting spot",
             "meet up spot", "lose my group", "lost my group", "lose our group"],
     "also": [_SHOW],
     "not": _NOT_MUSIC + ["kid", "kids", "child", "children", "toddler*", "son", "daughter", "theme park*", "mall"],
     "ask": "",
     "answers": ["Pick a meeting spot you can't miss, like the sound desk or a merch stand, and a time to regroup in "
                 "case phones die. Share live locations before you go in, since signal drops in big crowds and texts "
                 "get through when calls don't, and agree to stay put if you get split up."]},
]
