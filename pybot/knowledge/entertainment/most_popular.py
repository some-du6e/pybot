"""The single most popular one of a kind: "I'm a big fan of superhero movies. What's the most popular one?",
"Which board game is the most popular?", "What's the most popular anime?", "most watched TV show ever". These
used to get the kind's list of picks (qualified.py, the examples lists), which never says which one is on
top. Each answer names the one first, says by what measure, then the runners-up.

"Popular right now" asks are the trends rows' (_NOW); phrasings with the words in a row ("highest grossing
film", "best selling video game") are facts.py's and games.py's, and these rows take the other word orders."""

_MOST = ["most popular", "most famous", "most watched", "most viewed", "most streamed", "most loved",
         "most successful", "most iconic", "most well known", "best known", "biggest", "highest grossing",
         "top grossing", "best selling", "most played", "number one", "the top"]

_NOW = ["right now", "currently", "at the moment", "these days", "lately", "this year", "this week", "this month",
        "this summer", "this weekend", "2023", "2024", "2025", "2026", "newest", "latest", "recent",
        "recently", "upcoming", "trending", "today", "tonight", "now"]

_FILM = ["movie", "movies", "film", "films"]

ENTRIES = [
    {"id": "ent.most.superhero_movie",
     "any": _MOST,
     "also": [["superhero", "superheroes", "marvel", "mcu", "avengers"], _FILM],
     "not": _NOW + ["dc", "batman", "superman", "character*", "actor*", "actress*", "villain*"],
     "weight": 0.15,
     "answers": ["Avengers: Endgame (2019) is the most popular superhero movie, earning about $2.8 billion "
                 "worldwide, more than any other superhero film and second only to Avatar overall. Among fans and "
                 "critics, The Dark Knight (2008) is usually rated the best."],
     "ask": ""},
    {"id": "ent.most.dc_movie",
     "any": _MOST,
     "also": [["dc", "batman", "superman", "dceu", "wonder woman"], _FILM],
     "not": _NOW + ["marvel", "mcu", "avengers", "washington", "character*", "actor*", "villain*"],
     "weight": 0.15,
     "answers": ["The Dark Knight (2008) is DC's most popular and acclaimed movie, thanks largely to Heath Ledger's "
                 "Oscar-winning Joker. At the box office, Aquaman (2018) and Joker (2019) are DC's biggest hits, "
                 "each earning over $1 billion."],
     "ask": ""},
    {"id": "ent.most.pixar_movie",
     "any": _MOST,
     "also": [["pixar*"]],
     "not": _NOW + ["character*"],
     "weight": 0.2,
     "answers": ["Inside Out 2 (2024) is Pixar's biggest hit, earning about $1.7 billion, while Toy Story (1995), the "
                 "first fully computer-animated feature, is the one most people love, with Finding Nemo, Up and Coco "
                 "close behind."],
     "ask": ""},
    {"id": "ent.most.animated_movie",
     "any": _MOST,
     "also": [["animated", "animation", "cartoon", "cartoons", "dreamworks"], _FILM],
     "not": _NOW + ["pixar*", "anime", "character*", "series", "show", "shows", "marvel", "star wars"],
     "weight": 0.15,
     "answers": ["By box office, China's Ne Zha 2 (2025) is the biggest animated movie ever, at over $2 billion; "
                 "among Hollywood ones, Inside Out 2, Frozen II, The Super Mario Bros. Movie and Frozen each passed "
                 "$1.2 billion. The Lion King (1994) and Toy Story are the classics people name most."],
     "ask": ""},
    {"id": "ent.most.disney_movie",
     "any": _MOST,
     "also": [["disney"], _FILM],
     "not": _NOW + ["pixar*", "marvel", "star wars", "character*", "princess*", "song*", "channel", "plus", "world",
                    "land", "park*", "cruise*", "villain*"],
     "weight": 0.15,
     "answers": ["The Lion King (1994) and Frozen (2013) are Disney's most popular animated films, with Frozen II "
                 "among its biggest box-office hits. Counting Marvel and Star Wars, Avengers: Endgame is the biggest "
                 "Disney release of all, at about $2.8 billion."],
     "ask": ""},
    {"id": "ent.most.star_wars_movie",
     "any": _MOST,
     "also": [["star wars"], _FILM],
     "not": _NOW + ["character*", "series", "show", "shows"],
     "weight": 0.15,
     "answers": ["The Empire Strikes Back (1980) is the most loved Star Wars movie with fans and critics, and The "
                 "Force Awakens (2015) is the biggest at the box office, with about $2.07 billion worldwide."],
     "ask": ""},
    {"id": "ent.most.horror_movie",
     "any": _MOST,
     "also": [["horror", "scary movie*", "scary film*"]],
     "not": _NOW + ["game*", "book*", "novel*", "story", "stories", "show", "shows", "series", "character*",
                    "villain*", "monster*", "costume*"],
     "weight": 0.15,
     "answers": ["The Exorcist (1973) is the most famous horror film and, adjusted for inflation, the biggest hit; by "
                 "raw box office, It (2017) leads with about $700 million worldwide. The Shining, Halloween, Scream "
                 "and Get Out are the other titles almost everyone knows."],
     "ask": ""},
    {"id": "ent.most.anime",
     "any": _MOST,
     "also": [["anime", "animes", "manga"]],
     "not": _NOW + _FILM + ["character*", "convention*", "con", "opening*", "song*", "girl", "boy", "villain*"],
     "weight": 0.15,
     "answers": ["One Piece is the most popular anime and manga franchise, running since 1999, and its manga is the "
                 "best-selling comic series ever, with over 500 million copies. Dragon Ball, Naruto, Attack on Titan "
                 "and Demon Slayer are the other giants."],
     "ask": ""},
    {"id": "ent.most.anime_movie",
     "any": _MOST,
     "also": [["anime", "studio ghibli", "ghibli"], _FILM],
     "not": _NOW + ["character*"],
     "weight": 0.15,
     "answers": ["Spirited Away (2001) is the most celebrated anime film, the Studio Ghibli classic that won the Oscar "
                 "for Best Animated Feature. The Demon Slayer films and Your Name are the biggest box-office hits."],
     "ask": ""},
    {"id": "ent.most.sitcom",
     "any": _MOST,
     "also": [["sitcom", "sitcoms", "comedy show", "comedy shows", "comedy series", "tv comedy", "comedy tv show*"]],
     "not": _NOW + ["character*", "actor*", "actress*", "episode*", "quote*", "stand up"],
     "weight": 0.15,
     "answers": ["Friends is the most popular sitcom ever, still one of the most-streamed shows two decades after it "
                 "ended in 2004, with The Office, Seinfeld and The Big Bang Theory close behind. The 1983 M*A*S*H "
                 "finale is the most-watched sitcom episode in US history."],
     "ask": ""},
    {"id": "ent.most.tv_show",
     "any": _MOST,
     "also": [["tv show", "tv shows", "tv series", "television show*", "television series", "show", "shows", "series",
               "netflix show*", "netflix series", "streaming show*"]],
     "not": _NOW + ["broadway", "west end", "musical*", "talk show*", "game show*", "cooking show*", "kids", "children",
                    "anime", "reality", "podcast*", "radio", "youtube*", "car show*", "dog show*", "trade show*",
                    "fashion show*", "magic show*", "comedy", "sitcom*", "world series", "book series", "book*",
                    "movie series", "film series", "game series", "video game series", "character*", "actor*", "60s", "70s",
                    "80s", "90s", "2000s", "2010s", "decade*", "century", "year",
                    "actress*", "cartoon*", "animated", "star wars", "marvel", "light show*", "concert*", "tour*",
                    "halftime", "super bowl", "olympic*", "sport*", "episode of", "song*"],
     "weight": 0.1,
     "answers": ["Game of Thrones is often called the biggest show of the streaming era, Squid Game is Netflix's "
                 "most-watched series ever, with 265 million views of its first season, and Friends and The Office "
                 "are still among the most-streamed shows. The most-watched single episode in US history is the "
                 "1983 finale of M*A*S*H."],
     "ask": ""},
    {"id": "ent.most.musical",
     "any": _MOST,
     "also": [["musical", "musicals", "broadway show*", "broadway musical*", "west end show*", "show on broadway",
               "shows on broadway"]],
     "not": _NOW + ["instrument*", "artist*", "band*", "singer*", "genre*", "song*", "number", "character*",
                    "actor*", "actress*", "theater*", "theatre*"],
     "weight": 0.15,
     "answers": ["The Lion King is the most popular musical by ticket sales, the highest-grossing Broadway show ever, "
                 "while The Phantom of the Opera is the longest-running, with 13,981 performances before it closed in "
                 "2023. Wicked and Hamilton are the biggest hits of recent decades."],
     "ask": ""},
    {"id": "ent.most.podcast",
     "any": _MOST,
     "also": [["podcast", "podcasts"]],
     "not": _NOW + ["host*", "app", "apps", "platform*", "genre*", "topic*", "kids", "true crime"],
     "weight": 0.15,
     "answers": ["The Joe Rogan Experience has been the most popular podcast in the world for years, topping "
                 "Spotify's charts every year, with Call Her Daddy, Crime Junkie and The Daily among the other "
                 "most-listened shows."],
     "ask": ""},
    {"id": "ent.most.video_game",
     "any": _MOST,
     "also": [["video game", "video games", "videogame*", "gaming", "console game*", "pc game*", "xbox game*",
               "playstation game*", "nintendo game*"]],
     "not": _NOW + ["console", "consoles", "character*", "genre*", "franchise*", "company", "companies", "esports",
                    "streamer*", "youtuber*", "mobile", "phone", "board game*", "card game*"],
     "weight": 0.15,
     "answers": ["Minecraft is the most popular video game ever, with over 300 million copies sold and well over 100 "
                 "million people playing every month; Grand Theft Auto V, Tetris and Fortnite, the biggest "
                 "free-to-play game, are close behind."],
     "ask": ""},
    {"id": "ent.most.board_game",
     "any": _MOST,
     "also": [["board game", "board games", "boardgame*", "tabletop game*"]],
     "not": _NOW + ["video", "app", "cafe*", "store*", "shop*"],
     "weight": 0.15,
     "answers": ["Chess is the most played board game in history, and Monopoly is the best-selling commercial one, with "
                 "over 275 million copies sold, ahead of Scrabble and Clue. Among modern games, Catan is the biggest "
                 "hit, with more than 40 million copies."],
     "ask": ""},
]
