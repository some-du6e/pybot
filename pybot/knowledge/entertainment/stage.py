"""Stage: Broadway and West End shows (length, records, cheap seats, a first musical, Hamilton),
food in theaters and cinemas, and a first opera."""

_STAGE = ["broadway", "west end", "musical", "musicals", "a play", "stage show*", "theater show*",
          "theatre show*", "broadway show*", "the theater", "the theatre", "opera", "operas", "ballet"]

ENTRIES = [
    {"id": "ent.stage.show_length",
     "any": _STAGE + ["hamilton", "wicked", "the lion king", "les mis*", "phantom of the opera"],
     "also": [["how long", "length", "running time", "runtime", "run time", "hours", "intermission*", "interval"]],
     "not": ["been running", "been on", "on broadway since", "longest", "how long has", "instrument*", "practice",
             "practise", "lesson*"],
     "answers": ["Most Broadway and West End musicals run about two and a half hours with one 15 to 20-minute "
                 "intermission, while plays are often closer to two hours; Hamilton runs about 2 hours 45 minutes. "
                 "Each show lists its running time on its website, and latecomers may have to wait for a break to "
                 "be seated."]},
    {"id": "ent.stage.longest_running",
     "any": ["longest running", "longest run", "longest runs", "most performances", "oldest show*",
             "running the longest", "been running the longest"],
     "also": [["broadway", "west end", "musical", "musicals", "play", "theater", "theatre"]],
     "answers": ["The Phantom of the Opera holds the Broadway record: it ran for 35 years and nearly 14,000 "
                 "performances before closing in 2023. Of the shows still running, Chicago (since 1996) and The "
                 "Lion King (since 1997) are the longest, and in London Agatha Christie's The Mousetrap has played "
                 "since 1952."]},
    {"id": "ent.stage.cheap_tickets",
     "any": ["broadway", "west end", "musical", "musicals", "theater ticket*", "theatre ticket*", "show tickets",
             "hamilton", "wicked", "play tickets"],
     "also": [["cheap*", "discount*", "affordable", "save money", "deal", "deals", "budget", "less expensive",
               "lottery", "lotteries", "rush"]],
     "not": ["instrument*", "lesson*", "school"],
     "answers": ["Try the TKTS booth in Times Square (or Leicester Square in London) for same-day seats at up to 50% "
                 "off, digital lotteries and rush tickets on TodayTix or the show's own site for about $30 to $50, "
                 "and weekday matinees, which cost less than weekend evenings. Long-running shows discount more "
                 "often than the newest hits."]},
    {"id": "ent.stage.first_musical",
     "any": ["first musical", "first broadway", "first west end", "first time on broadway", "first time seeing a musical",
             "first time at a musical", "never seen a musical", "never been to a musical", "never been to broadway",
             "best musicals", "best musical to see", "best broadway musical*", "best broadway show*", "good musicals",
             "a good musical to", "which musical should", "what musical should", "musical to see",
             "musicals to see", "show to see on broadway", "shows to see on broadway", "broadway show to see",
             "for a first musical", "as a first musical", "first show on broadway"],
     "not": ["instrument*", "talent*", "abilit*", "skill*", "genre*", "lesson*"],
     "weight": 0.1,
     "answers": ["Great first musicals are The Lion King for its jaw-dropping staging, Wicked for big songs and a fun "
                 "story, Hamilton if you like hip-hop and history, and Hadestown or Moulin Rouge! for something "
                 "newer. The Phantom of the Opera closed on Broadway in 2023 but still plays in London."],
     "ask": "Do you like big dance numbers or a moving story?"},
    {"id": "ent.stage.hamilton",
     "any": ["hamilton"],
     "also": [["musical", "show", "broadway", "tickets", "see", "seeing", "going to", "watch*", "know", "soundtrack",
               "songs", "worth"]],
     "not": ["lewis hamilton", "who was alexander hamilton", "treasury", "duel", "founding father*"],
     "answers": ["Hamilton is almost entirely sung and rapped, so listening to the cast album first helps you follow "
                 "the fast lyrics. It tells the story of founding father Alexander Hamilton with a diverse cast, runs "
                 "about 2 hours 45 minutes with one intermission, and is recommended for ages 10 and up, with some "
                 "swearing."]},
    {"id": "ent.stage.food_in_theater",
     "any": ["bring food", "outside food", "bring snacks", "bring my own snack*", "bring drinks", "bring a drink",
             "bring my own food", "food in", "snacks in", "eat in", "drinks in", "eat during", "eating during",
             "bring candy", "sneak snacks", "sneak food", "bring snacks into", "bring food into"],
     "also": [["theater*", "theatre*", "cinema*", "movie*", "broadway", "show", "musical*", "play"]],
     "weight": 0.2,
     "answers": ["Most movie theaters officially ban outside food and drink, though a small snack rarely gets "
                 "checked. Live theaters usually let you take drinks and wrapped snacks bought inside to your seat, "
                 "but not outside food. Check the venue's website, and unwrap anything noisy before the show "
                 "starts."]},
    {"id": "ent.stage.first_opera",
     "any": ["opera", "operas"],
     "also": [["first", "beginner*", "start", "new to", "never been", "recommend*", "which", "what should i see",
               "good opera*", "best opera*", "easy", "introduction"]],
     "not": ["phantom of the opera", "opera house", "soap opera*", "opera browser", "opera gx", "wear", "dress"],
     "answers": ["Start with a short, tuneful classic: Puccini's La Bohème or Madama Butterfly, Bizet's Carmen, "
                 "Mozart's The Magic Flute or Verdi's La Traviata. Most opera houses show translated surtitles above "
                 "the stage, so you can follow every word, and reading the plot first makes it even easier."]},
]
