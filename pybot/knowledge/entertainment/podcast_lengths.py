"""Podcasts that fit a short slot (task #611): a 10- or 15-minute break or a short commute. The general
podcast picks (ent.qualified.podcasts) list long shows; an ask that names the length gets short ones."""

ENTRIES = [
    {"id": "ent.podcasts.short_episodes",
     "any": ["short podcast*", "quick podcast*", "short episode*", "quick episode*", "podcasts under", "podcast under",
             "episodes under", "bite sized", "under 10 minutes", "under 15 minutes", "under 20 minutes", "10 minute*",
             "15 minute*", "20 minute*", "ten minute*", "fifteen minute*", "twenty minute*", "five minute*",
             "5 minute*", "fit that time", "fit in a break", "fit my break", "short commute", "short break*",
             "quick break*", "short listen*", "quick listen*"],
     "also": [["podcast", "podcasts", "episode", "episodes"]],
     "not": ["start a podcast", "starting a podcast", "my podcast", "make a podcast", "record*", "host a",
             "microphone", "mic"],
     "weight": 0.1,
     "ask": "What topics do you enjoy most?",
     "answers": ["Good fits are The Indicator from Planet Money (about 10 minutes on one money idea), NPR's Short Wave (around 12 "
                 "minutes of science), Up First (the day's news in about 15), TED Talks Daily, Everything Everywhere "
                 "Daily, or the Short Stuff episodes of Stuff You Should Know. Each fits a short break with a minute "
                 "or two to spare."]},
]
