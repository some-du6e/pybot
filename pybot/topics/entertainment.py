"""Fallback topics: entertainment subtopics, one kind of ask each.

The area default (ent.general) and the broad topics (movies, tv, games, theater, streaming) live
in leisure.py. Most of those are lists of picks, which modules/fallback.py skips for fact asks,
so the records people ask about (highest-grossing film, best-selling game, longest-running show)
have their own topics here. Each keeps its parent's follow-up question, since knowledge and
examples answers close with it too. Format in pybot/topics/__init__.py."""

THEATER = ["broadway", "west end", "musical", "musicals", "theater", "theatre", "theaters", "theatres", "play",
           "plays", "opera", "ballet", "stage show*"]

TOPICS = [
    {"id": "ent.movie_records",
     "any": ["highest grossing", "box office record*", "biggest box office", "top grossing", "most successful",
             "most oscars", "most academy awards", "most awards", "best selling", "most money", "most expensive",
             "biggest movie*", "most watched"],
     "also": [["movie", "movies", "film", "films", "cinema", "box office", "oscar*", "academy award*"]],
     "fact": "Avatar (2009) is the highest-grossing film of all time, at about $2.9 billion worldwide, followed by Avengers: Endgame, Avatar: The Way of Water and Titanic. Ben-Hur, Titanic and The Lord of the Rings: The Return of the King share the record for the most Oscars, 11 each.",
     "ask": "What genre are you in the mood for?"},
    {"id": "ent.game_records",
     "any": ["best selling", "most popular", "most played", "most sold", "of all time", "biggest", "most successful",
             "best console*", "best selling console*"],
     "also": [["video game", "video games", "game", "games", "gaming", "console", "consoles", "playstation", "xbox",
               "nintendo"]],
     "not": ["board game*", "card game*", "sport*", "football", "soccer", "basketball", "baseball", "olympic*"],
     "fact": "Minecraft is the best-selling video game of all time, with over 300 million copies, followed by Grand Theft Auto V and Tetris, while Fortnite and Roblox draw the most players today. The PlayStation 2 is the best-selling console ever, at about 160 million.",
     "ask": "Which console or platform do you play on?"},
    {"id": "ent.tv_records",
     "any": ["longest running", "most watched", "most episodes", "most seasons", "most emmys", "most popular",
             "highest rated", "of all time", "greatest", "best ever"],
     "also": [["tv", "television", "tv show*", "series", "sitcom*", "show", "shows"]],
     "not": THEATER + ["movie*", "film*", "podcast*", "game*"],
     "fact": "The Simpsons is the longest-running American scripted TV series, on the air since 1989 with over 750 episodes. The most-watched episode in US history is the 1983 finale of M*A*S*H, with about 106 million viewers, and Breaking Bad and The Sopranos often top best-ever lists.",
     "ask": "Do you like comedy, drama or something lighter?"},
    {"id": "ent.theater_etiquette",
     "any": ["etiquette", "first time", "first show", "what to wear", "what should i wear", "dress code", "dress up",
             "how to behave", "manners", "applaud*", "clap", "clapping", "phone", "intermission", "arrive",
             "late", "rules"],
     "also": [THEATER],
     "tip": "Arrive 20 to 30 minutes early, switch your phone fully off, and stay quiet and seated during the performance; applaud after songs or scenes and at the curtain call. Smart-casual clothes are fine for most shows, and unwrap any sweets before it starts.",
     "ask": "What are you going to see?"},
]

BACKSTAGE = ("Backstage is mostly corridors, dressing rooms, a catering area and production offices, busy with "
             "crew rather than parties; artists rest, warm up and do meet-and-greets there. Fans usually get in "
             "through VIP or meet-and-greet packages, radio contests or a pass from the artist's team.")
CONCERT = ["concert", "concerts", "gig", "gigs", "show", "shows", "tour", "live music"]

TOPICS += [
    {"id": "ent.backstage",
     "any": ["backstage", "meet and greet*", "vip pass*", "green room"],
     "also": [["concert", "concerts", "gig", "gigs", "band", "bands", "singer*", "artist*", "musician*"]],
     "tip": BACKSTAGE,
     "fact": BACKSTAGE,
     "ask": "Who would you love to meet?"},
    {"id": "ent.concert_tickets",
     "any": ["ticket", "tickets", "presale*", "resale", "ticketmaster", "stubhub", "sold out", "seats"],
     "also": [CONCERT + ["festival*", "band*", "singer*"]],
     "tip": "Buy from the official seller, usually Ticketmaster, AXS or the venue, and sign up for the artist's presale, since the best seats go first. If it sells out, use resale with a buyer guarantee, like StubHub or verified fan resale, and never pay a stranger by bank transfer.",
     "ask": "Who are you going to see?"},
]

# The other senses and parts of "theater" (task #185): ent.theater answered a cinema seat, a home
# theater system, an acting class and opera surtitles with Broadway picks.
TOPICS += [
    {"id": "ent.movie_theater",
     "any": ["movie theater", "movie theaters", "movie theatre", "movie theatres", "cinema", "cinemas", "multiplex"],
     "tip": "For the best seat, sit in the middle of a row about two-thirds of the way back, where the sound is "
            "mixed, and book online to pick it. Recliners and premium screens like IMAX and Dolby Cinema cost more, "
            "while matinees and discount Tuesdays are the cheapest.",
     "ask": "What are you going to see?"},
    {"id": "tech.home_theater",
     "any": ["home theater", "home theaters", "home theatre", "home theatres", "home cinema", "home cinemas",
             "surround sound", "media room"],
     "tip": "A soundbar with a wireless subwoofer is the easiest big upgrade over TV speakers, and a 5.1 setup, an "
            "AV receiver with five speakers and a subwoofer, adds true surround sound. Pair it with a 4K TV or "
            "projector, sit about 1 to 1.5 screen diagonals away and dim the room.",
     "ask": "How big is the room?"},
    {"id": "ent.acting",
     "any": ["acting class*", "drama class*", "theater class*", "theatre class*", "acting lesson*", "audition*",
             "community theater", "community theatre", "drama club", "theater club", "theatre club", "school play",
             "theater actor", "theatre actor", "stage actor", "learn acting", "learn to act", "drama school",
             "amateur dramatics", "theater group", "theatre group", "improv class*", "acting career"],
     "not": ["singing", "choir", "band", "orchestra", "tv show", "talent show", "reality show"],
     "tip": "Join a community theater or take a beginner acting or improv class: most welcome newcomers, and you'll "
            "work on voice, movement and making scenes feel real. For auditions, prepare a one-minute monologue "
            "that suits you, learn it cold, and take small roles or crew jobs to build experience.",
     "ask": "Is this for you or your child?"},
    {"id": "ent.opera",
     "any": ["opera", "operas", "opera house", "opera houses"],
     "not": ["soap opera*", "opera browser", "oprah"],
     "tip": "Most opera houses show surtitles, a translation above the stage or on your seatback, so you don't need "
            "Italian or German; read the plot summary first. Start with a tuneful classic like La Boheme, Carmen or "
            "The Magic Flute, and expect 2.5 to 3.5 hours with intermissions.",
     "fact": "Opera tells a story mostly through singing, with an orchestra, sets and costumes. It began in Italy "
             "around 1600, and Verdi, Puccini and Mozart wrote the most-performed works. Most performances run 2.5 "
             "to 3.5 hours with intermissions, and surtitles translate the words.",
     "ask": "Which opera are you seeing?"},
    {"id": "ent.school_concert",
     "any": ["school concert*", "band concert*", "concert band", "choir concert*", "orchestra concert*", "recital",
             "recitals", "piano recital*", "dance recital*", "spring concert*", "winter concert*", "holiday concert*"],
     "tip": "School concerts and recitals usually run 45 to 90 minutes. Arrive 15 minutes early for a good seat, "
            "silence your phone, film only your child's piece without blocking anyone's view, and clap at the end "
            "of each piece. Flowers or a small treat afterward make it special.",
     "ask": "What does your child play?"},
    {"id": "ent.ballet",
     "any": ["ballet", "ballets"],
     "not": ["class", "classes", "lesson*", "learn*", "beginner*", "start ballet", "take ballet", "adult ballet",
             "barre", "ballet flat*", "ballet shoe*", "ballet slipper*", "dancer*", "studio"],
     "tip": "A ballet runs about two hours with one or two intermissions, and since nobody speaks, read the story in "
            "the program first. Tchaikovsky's The Nutcracker, Swan Lake and Sleeping Beauty are perfect first "
            "ballets; clap after big solos and at the end of each act.",
     "fact": "Ballet is a classical dance form that tells a story through movement and music, without words. It "
             "began in the Italian and French royal courts in the 1500s and 1600s, which is why its steps have "
             "French names like plie and pirouette.",
     "ask": "Which ballet are you seeing?"},
]

YESNO = {
    "ent.tv": {
        "worth:netflix|hulu|disney|max|hbo|prime video|paramount|peacock|apple tv|streaming|subscription*": "Yes, if "
            "you watch it most weeks: one service costs about $8 to $23 a month, less than a couple of movie "
            "tickets. Many people rotate, subscribing for a month or two to binge a show, then switching.",
    },
}
