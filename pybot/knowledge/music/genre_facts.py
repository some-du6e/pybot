"""Genre asks that are not "what is X" or "recommend me X": what a label like world music actually
covers, what sets K-pop apart and how its idols train, why BTS got so big, the 1990s East Coast vs
West Coast rap feud, and why pop hits sound alike. Plain definitions stay in glossary/music_*.py,
genre picks in knowledge/lists/music*.py."""

_KPOP = ["k pop", "kpop", "korean pop"]

ENTRIES = [
    {"id": "music.genre.world_music_label",
     "any": ["world music"],
     "also": [["mean", "means", "meaning", "what is", "what exactly", "define", "definition", "term", "label", "vague",
               "actually", "considered", "count as", "counts as", "called", "category", "genre"]],
     "not": ["recommend*", "suggest*", "suggestion*", "examples", "artists", "playlist*", "songs", "listen to",
             "festival*"],
     "ask": "",
     "answers": ["Record shops and labels coined it in 1987 as a catch-all bin for music from beyond the US and UK "
                 "pop scene: folk and popular styles like West African highlife, Cuban son, Pakistani qawwali and "
                 "Brazilian samba. Plenty of artists dislike the term, since it lumps very different traditions "
                 "together, and the Grammys swapped it for Global Music in 2020."]},
    {"id": "music.genre.kpop_different",
     "any": _KPOP,
     "also": [["different", "difference", "differ*", "vs", "versus", "compared", "unique", "special", "stand out",
               "stands out", "what makes", "sets it apart", "american pop", "western pop", "regular pop", "just pop",
               "normal pop", "us pop"]],
     "not": ["trainee*", "audition*", "j pop", "jpop", "c pop"],
     "ask": "",
     "answers": ["The biggest differences are the system and the show. Korean agencies like HYBE, SM and JYP recruit "
                 "teens and train them for years in singing, dance and languages before launching them as tightly "
                 "drilled groups, and one song can jump from a rap verse to an EDM drop to an R&B chorus. Each "
                 "release, called a comeback, arrives with precise group choreography and a big-budget video."]},
    {"id": "music.genre.kpop_training",
     "any": ["trainee*", "trained", "training", "train", "audition*", "debut", "debuted", "debuts",
             "become an idol", "become a k pop idol", "become a kpop idol", "be an idol", "be a k pop idol"],
     "also": [_KPOP + ["idol", "idols", "hybe", "jyp", "sm entertainment", "yg"]],
     "not": ["album", "albums", "song", "songs", "dance class*", "workout*", "gym"],
     "ask": "",
     "answers": ["Most idols are scouted or pass auditions as young teens, then train for years at agencies like HYBE, "
                 "SM, JYP or YG, often 10 or more hours a day of dance, singing, languages and media coaching, with "
                 "monthly evaluations. Only a small share of trainees ever debut, and many live in agency dorms while "
                 "they train."]},
    {"id": "music.genre.bts_popular",
     "any": ["bts"],
     "also": [["why", "how did", "how come", "so popular", "popular", "so famous", "famous", "so big", "success*",
               "appeal", "hype", "obsessed", "fan base", "fanbase", "army"]],
     "not": ["behind the scenes", "ticket*", "concert*", "tour", "enlist*", "military", "members", "who is", "who are"],
     "ask": "",
     "answers": ["BTS won fans with catchy songs in many styles, tight choreography and lyrics about mental health, "
                 "self-love and growing up, and they talked to fans directly on social media. Their fandom, ARMY, "
                 "pushed Dynamite and Butter to No. 1 in the US, and they even spoke at the United Nations."]},
    {"id": "music.genre.bts_members",
     "any": ["bts"],
     "also": [["members", "member", "who is in", "who are in", "who is bts", "who are bts", "names", "lineup",
               "line up", "how many"]],
     "not": ["behind the scenes", "ticket*"],
     "ask": "",
     "answers": ["BTS has seven members: RM, the leader, plus Jin, Suga, j-hope, Jimin, V and Jungkook. They debuted in "
                 "2013 with Big Hit Entertainment, now HYBE, and all seven finished their South Korean military "
                 "service by 2025."]},
    {"id": "music.genre.coastal_rap_feud",
     "any": ["east coast", "west coast", "coastal rivalry", "coastal feud", "east west", "tupac and biggie",
             "biggie and tupac", "tupac vs biggie", "biggie vs tupac", "2pac and biggie", "death row",
             "bad boy records"],
     "also": [["rap", "rapper*", "hip hop", "rivalry", "feud", "beef", "war", "tupac", "2pac", "biggie", "notorious",
               "suge", "puff*", "diddy"]],
     "not": ["travel*", "trip", "road trip", "drive", "driving", "beach*", "city", "cities", "weather", "move",
             "moving", "live on", "college*", "universit*", "vacation*", "time zone*"],
     "ask": "",
     "answers": ["In the mid-1990s, hip-hop's two biggest labels turned on each other: New York's Bad Boy Records, "
                 "run by Sean Combs with The Notorious B.I.G. as its star, and Los Angeles's Death Row Records under "
                 "Suge Knight, home of Tupac Shakur. Diss tracks like Hit 'Em Up escalated into violence, and both "
                 "rappers were murdered, Tupac in 1996 and Biggie in 1997."]},
    {"id": "music.genre.pop_sounds_same",
     "any": ["sound the same", "sound alike", "sounds the same", "sound so similar", "sound similar",
             "four chords", "4 chords", "same chords", "so repetitive", "same formula", "formulaic", "formula"],
     "also": [["pop", "song", "songs", "music", "hits", "radio", "chart*"]],
     "not": ["my voice", "singing", "sing", "instrument*", "guitar*", "piano*", "learn*", "baby formula", "math*"],
     "ask": "",
     "answers": ["Many hits share the same toolkit: the same four chords (I-V-vi-IV, as in Let It Be and Someone Like "
                 "You), tempos around 100 to 120 beats per minute, and a handful of writer-producers like Max Martin "
                 "working for many stars. Streaming also rewards short songs with a hook in the first seconds, so "
                 "labels chase what already works."]},
]
