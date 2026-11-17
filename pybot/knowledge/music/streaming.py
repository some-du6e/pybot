"""Music streaming asks past "which service should I use": whether Premium is worth paying for,
fixing repetitive recommendations, lossless audio, family and student plans, moving playlists
between services and what streams pay artists. Prices are US list prices, rounded."""

_SERVICES = ["spotify", "apple music", "youtube music", "amazon music", "tidal", "deezer", "pandora",
             "music streaming", "streaming music", "music service*", "music app*", "streaming service*",
             "music subscription*"]

ENTRIES = [
    {"id": "music.stream.premium_worth",
     "any": ["premium", "paid plan", "paid version", "paid tier", "paid account", "subscription", "subscribe",
             "pay for", "paying for", "upgrade*"],
     "also": [_SERVICES,
              ["worth", "should i", "ads", "ad free", "advert*", "commercials", "benefit*", "difference",
               "what do you get", "what does it", "pros", "get rid of"]],
     "not": ["cancel*", "refund*", "pay artists", "pays artists", "artists get", "family plan*", "student*", "duo",
             "podcast*", "audiobook*", "hulu", "netflix"],
     "ask": "",
     "answers": ["For daily listening, usually yes. For about $12 a month in the US you lose the ads, can play any "
                 "song in any order with unlimited skips, and can download playlists to play offline, so a patchy "
                 "signal on the train stops mattering. Start with the free trial, and check the Student, Duo or "
                 "Family plans."]},
    {"id": "music.stream.recommendations",
     "any": ["discover weekly", "release radar", "daily mix*", "daylist", "recommendations", "recommended songs",
             "algorithm", "suggestions", "suggests", "suggesting", "keeps recommending", "keep recommending",
             "taste profile", "smart shuffle", "radio station*"],
     "also": [_SERVICES + ["discover weekly", "daily mix*", "playlist*"],
              ["same", "variety", "stuck", "repetitive", "repeat*", "reset", "fix", "improve", "ruin*", "messed up",
               "keeps", "always", "change", "diverse", "broaden", "outside", "train", "tweak", "influence",
               "control", "wrong", "kids songs", "children's"]],
     "not": ["can you recommend", "give me recommendations", "any recommendations", "what should i listen",
             "suggest some", "suggest a", "podcast*"],
     "ask": "",
     "answers": ["Feed it new signals: save tracks from styles outside your usual rotation, use Hide song on picks "
                 "that miss, and play full albums by artists you haven't tried. Turn on a Private Session, or "
                 "exclude a playlist from your taste profile, so kids' music or sleep sounds don't skew it; the "
                 "mixes shift within a few weeks."]},
    {"id": "music.stream.lossless",
     "any": ["lossless", "hi fi audio", "hifi audio", "hi res audio", "high res audio", "high resolution audio",
             "hi res music", "flac", "alac", "bitrate", "bit rate", "cd quality", "24 bit"],
     "also": [["audio", "music", "sound", "song*", "stream*", "spotify", "apple music", "tidal", "amazon music",
               "headphones", "earbuds", "airpods", "hear", "worth", "what is", "difference", "mean*"]],
     "not": ["camera", "photo*", "video*", "compress* a file", "zip"],
     "ask": "",
     "answers": ["Lossless audio keeps every bit of the original recording, CD quality or better, instead of "
                 "compressing it the way standard streams do. On Bluetooth earbuds most people can't hear a "
                 "difference, since Bluetooth compresses the sound again, but on wired headphones it can sound a "
                 "little clearer. Apple Music, Amazon Music, Tidal and Spotify Premium include it at no extra cost."]},
    {"id": "music.stream.family_plan",
     "any": ["family plan*", "family account*", "family subscription*", "family sharing", "duo plan*", "duo",
             "share my account", "share an account", "sharing an account", "share a subscription",
             "share my subscription", "share premium", "sharing premium"],
     "also": [_SERVICES],
     "ask": "",
     "answers": ["For three or more people it usually pays off: Spotify Family costs about $20 a month for up to six "
                 "accounts in one household, so four people pay about $5 each instead of $12. Everyone keeps their own "
                 "playlists and recommendations, and Duo, about $17, covers two. Apple Music and YouTube Music have "
                 "similar family plans."]},
    {"id": "music.stream.student_plan",
     "any": ["student", "students", "student plan*", "student discount*", "college student*", "university student*"],
     "also": [_SERVICES + ["premium"]],
     "not": ["teacher*", "class", "classroom", "lesson*", "practice", "learn*"],
     "ask": "",
     "answers": ["Spotify Premium Student is about $6 a month for up to four years at an accredited college, and in "
                 "the US it bundles Hulu with ads. Apple Music's student plan is also about $6 and YouTube Music's "
                 "about $5; each one checks your enrollment through a service like UNiDAYS or SheerID."]},
    {"id": "music.stream.transfer_playlists",
     "any": ["transfer*", "move", "moving", "migrate", "import*", "export*", "bring over", "switch* over"],
     "also": [["playlist*", "library", "my music", "liked songs", "saved songs", "my songs"],
              _SERVICES],
     "not": ["phone to phone", "new phone", "cd", "cds", "mp3 player*", "ipod", "within", "reorder*", "rearrange*",
             "order of", "to the top", "up the list", "queue"],
     "ask": "",
     "answers": ["Use a transfer service like TuneMyMusic, Soundiiz or SongShift: sign in to both services, pick the "
                 "playlists, and it rebuilds them in a few minutes, matching almost every song. Free plans handle a "
                 "playlist or a few hundred songs, and a big library takes a short paid plan."]},
    {"id": "music.stream.artist_pay",
     "any": ["per stream", "per play", "pay artists", "pays artists", "paid per stream", "artists get paid",
             "artist gets paid", "artists make", "artist make", "artists earn", "artist earn", "royalt*",
             "make money from stream*", "money from spotify", "how much do artists", "how much does an artist"],
     "also": [_SERVICES + ["stream", "streams", "streaming"]],
     "ask": "",
     # "Which streaming service pays artists the most?" otherwise takes the service comparison.
     "weight": 0.15,
     "answers": ["Spotify pays roughly $0.003 to $0.005 per stream, so a million streams earn about $3,000 to $5,000, "
                 "shared between the label, the songwriters and the artist. Apple Music pays a bit more, close to a "
                 "cent a stream, and since 2024 Spotify pays nothing for a track with under 1,000 streams a year."]},
]
