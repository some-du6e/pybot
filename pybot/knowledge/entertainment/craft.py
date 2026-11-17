"""What makes a good one: the qualities behind a good game story, film, horror film, board game, TV show,
podcast, villain, musical, book or song ("Why do some games have such great plots?", "What separates a great
horror film from a bad one?"). These used to get the ask-for-details reply, or a list of titles from the
qualified rows. Each answer names the two or three qualities that matter, then one or two titles that show
them.

Every entry needs a craft ask (_CRAFT); "popular", "rated" and "cost" asks are someone else's (why popular
is the venues tables', ratings are screen.py's). The specific kinds (horror, comedy, game stories) carry more
weight than the plain medium, so "a good horror movie" beats "a good movie"."""

_CRAFT = ["what makes", "think makes", "really makes", "exactly makes", "truly makes", "actually makes", "makes a good", "makes a great", "makes for a good", "makes for a great", "makes it good",
          "makes them good", "makes it great", "makes them great", "key to a good", "key to a great",
          "keys to a good", "secret to a good", "secret to a great", "secrets of a good", "elements of a good",
          "elements of a great", "ingredients of a good", "ingredients for a good", "ingredients of a great",
          "qualities of a good", "qualities of a great", "qualities make", "characteristics of a good",
          "what goes into a good", "what goes into a great", "what separates a good", "what separates great",
          "what separates the good", "what separates the best", "hallmarks of a good", "what should a good",
          "what does a good", "what do good", "what do great", "what do the best", "need to be good"]

_NOT_CRAFT = ["popular", "so successful", "successful", "famous", "rated", "rating", "ratings", "cost", "costs",
              "expensive", "cheap", "money", "budget", "pg", "age rating", "legal", "illegal"]

_GAMES = ["video game", "video games", "game", "games", "gaming", "rpg", "rpgs", "gamer", "gamers"]

_GADGETS = ["chair", "chairs", "pc", "pcs", "laptop*", "computer*", "monitor*", "mouse", "keyboard*", "headset*",
            "console*", "controller*", "setup", "router", "graphics card*", "gpu", "gaming phone*", "tv"]

_SPORT = ["football", "soccer", "basketball", "baseball", "hockey", "tennis", "golf", "rugby", "cricket", "coach*",
          "referee*", "chess"]

ENTRIES = [
    {"id": "ent.craft.game_story",
     "any": ["story", "stories", "storytelling", "story telling", "narrative", "narratives", "plot", "plots",
             "storyline", "storylines", "writing", "tell stories", "tell a story", "tell their stories"],
     "also": [_GAMES, _CRAFT + ["how do video games tell", "how do games tell", "how games tell",
                                "how video games tell", "role of story", "role of the story", "importance of story",
                                "how important is story", "how important is the story", "does story matter",
                                "does the story matter", "do stories matter"]],
     "not": _NOT_CRAFT + _GADGETS + ["board game*", "card game*", "bedtime"],
     "weight": 0.2,
     "answers": ["A good video game story gives you characters you care about and choices or actions that "
                 "actually matter, and it's told through the play itself, what you do, explore and find, not just "
                 "cutscenes. Clear stakes, a world with its own history and pacing that fits the gameplay help "
                 "too, as in The Last of Us, Red Dead Redemption 2 and Disco Elysium."],
     "ask": ""},
    {"id": "ent.craft.video_game",
     "any": _GAMES,
     "also": [_CRAFT],
     "not": _NOT_CRAFT + _GADGETS + _SPORT + ["board game*", "card game*", "game night*", "party game*",
                                              "drinking game*", "game show*", "designer*", "developer*", "story",
                                              "stories", "storytelling", "narrative*", "plot", "plots", "writing",
                                              "villain*", "trailer*", "streamer*", "youtube*", "twitch"],
     "weight": 0.1,
     "answers": ["A good video game feels great to control, gives you clear goals and a steady sense of progress, "
                 "and keeps adding new challenges just as you master the old ones. Fair difficulty, rewarding "
                 "exploration and polish are what make you want one more try, as in Zelda: Breath of the Wild, "
                 "Hades or Super Mario Odyssey."],
     "ask": ""},
    {"id": "ent.craft.board_game",
     "any": ["board game", "board games", "tabletop game*", "card game", "card games", "boardgame*"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT + ["designer*", "store*", "shop*", "cafe*", "table", "tables"],
     "weight": 0.15,
     "answers": ["A good board game is quick to learn but gives you real choices every turn, keeps everyone "
                 "involved even when it isn't their go, and stays tense to the end instead of being decided early. "
                 "It should also fit its group and play time, which is why Ticket to Ride, Catan and Codenames "
                 "are such favorites."],
     "ask": ""},
    {"id": "ent.craft.story",
     "any": ["story", "stories", "storytelling", "story telling", "plot", "plots", "storyline", "storylines",
             "narrative", "narratives", "screenplay", "screenplays", "script", "scripts"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT + _GAMES + ["news", "newspaper*", "journalis*", "bedtime", "instagram", "snapchat",
                                   "facebook", "social media", "success story", "cover story", "story points",
                                   "short story collection", "interview*", "resume", "job", "sales", "brand*",
                                   "marketing", "pitch", "essay*", "speech*", "presentation*"],
     "weight": 0.1,
     "answers": ["A good story has a character who wants something badly, obstacles that make it hard to get, and "
                 "stakes that make us care whether they succeed. It builds tension, changes the character along "
                 "the way and ends in a way that feels surprising but earned, the shape you see in everything from "
                 "fairy tales to Star Wars."],
     "ask": ""},
    {"id": "ent.craft.movie",
     "any": ["movie", "movies", "film", "films", "cinema", "motion picture*"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT + ["theater", "theatre", "theaters", "theatres", "cinemas", "night*", "snack*", "popcorn",
                          "seat*", "projector*", "screen size", "camera*", "phone*", "date", "marathon*", "trailer*",
                          "horror", "scary", "comedy", "comedies", "funny", "documentar*", "villain*", "musical*",
                          "classic", "cult", "photography", "photo", "photos", "wrap", "plastic", "cling"],
     "weight": 0.1,
     "answers": ["A good movie has a story you care about: characters who want something, real obstacles and an "
                 "ending that pays off what came before. A tight script, strong acting, and direction, music and "
                 "editing that set the mood make the difference, and the best films, like The Godfather or "
                 "Parasite, leave you thinking about them afterwards."],
     "ask": ""},
    {"id": "ent.craft.classic_movie",
     "any": ["classic", "classics", "timeless", "masterpiece*", "stand the test of time"],
     "also": [["movie", "movies", "film", "films", "cinema"], _CRAFT + ["stand the test of time", "considered a"]],
     # A cult classic is a different thing (glossary/entertainment_terms.py, film_tv_aspects.cult_classic).
     "not": _NOT_CRAFT + ["cult", "car", "cars", "book*", "novel*", "song*", "album*", "rock", "game*"],
     "weight": 0.05,
     "answers": ["A film becomes a classic when it still works decades later: a story and characters that speak "
                 "to something timeless, and something new in how it was made that later films copied. Casablanca, "
                 "The Godfather and Star Wars all changed what movies could do, and people keep rewatching and "
                 "quoting them."],
     "ask": ""},
    {"id": "ent.craft.horror",
     "any": ["horror", "scary movie*", "scary film*", "scary stor*", "scary show*"],
     "also": [_CRAFT + ["makes them scary", "makes it scary"]],
     "not": _NOT_CRAFT + ["house", "haunted house*", "halloween costume*", "nightmare*", "my child", "my kid*",
                          "game*"],
     "weight": 0.15,
     "answers": ["Good horror builds dread more than it leans on jump scares: characters you like in real danger, "
                 "a threat you barely see, and sound and silence used to keep you on edge. The best ones, like The "
                 "Shining, Get Out and Hereditary, are also about a real fear underneath, such as grief, "
                 "isolation or family."],
     "ask": ""},
    {"id": "ent.craft.comedy",
     "any": ["comedy", "comedies", "sitcom", "sitcoms", "funny movie*", "funny film*", "funny show*", "joke",
             "jokes", "comedian", "comedians", "stand up", "stand up comedy", "humor", "humour"],
     "also": [_CRAFT + ["what makes something funny", "makes it funny", "makes something funny", "so funny"]],
     "not": _NOT_CRAFT + ["sense of humor", "sense of humour", "partner", "boyfriend", "girlfriend", "husband",
                          "wife", "date", "desk", "desks", "meeting*", "stand up meeting*", "paddle*", "inside joke*",
                          "prank*", "at work", "bully*", "teasing"],
     "weight": 0.15,
     "answers": ["Good comedy comes from surprise and timing: a clear setup, then a punchline that goes somewhere "
                 "you didn't expect, delivered at just the right beat. The best comedies, like The Office or "
                 "Groundhog Day, build jokes out of characters we like whose flaws keep landing them in trouble."],
     "ask": ""},
    {"id": "ent.craft.tv_show",
     "any": ["tv show", "tv shows", "tv series", "television show*", "television series", "a show good",
             "a good show", "a great show", "a series good", "a good series", "a great series", "web series",
             "streaming show*", "streaming series", "netflix series", "drama series", "binge worthy", "bingeable"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT + ["book*", "novel*", "world series", "baseball", "talk show*", "game show*", "dog show*",
                          "car show*", "fashion show*", "slideshow*", "slide show*", "trade show*", "workout*"],
     "weight": 0.1,
     "answers": ["A good TV show has characters you want to spend time with week after week, a hook in the first "
                 "episode, and episodes that each satisfy on their own while building a bigger story. Breaking "
                 "Bad and Succession show how strong writing and consistent characters keep a series gripping "
                 "for several seasons."],
     "ask": ""},
    {"id": "ent.craft.podcast",
     "any": ["podcast", "podcasts", "podcasting"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT + ["microphone*", "mic", "mics", "equipment", "gear", "software", "app", "apps"],
     "weight": 0.15,
     "answers": ["A good podcast has a clear topic or format, hosts with real chemistry or expertise, and clean, "
                 "easy-to-hear sound. It respects your time with tight editing, comes out on a regular schedule and "
                 "gives you a reason to come back, like a story that continues, running jokes or great guests."],
     "ask": ""},
    {"id": "ent.craft.villain",
     "any": ["villain", "villains", "antagonist", "antagonists", "bad guy", "bad guys"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT,
     "weight": 0.15,
     "answers": ["A great villain believes they're right, wants something that clashes with the hero's goal, and "
                 "is genuinely capable, so the danger feels real. A personal link to the hero and a touch of "
                 "sympathy make them stick in your mind, as with Darth Vader, the Joker in The Dark Knight and "
                 "Thanos."],
     "ask": ""},
    {"id": "ent.craft.musical",
     "any": ["musical", "musicals", "broadway show", "broadway shows", "musical theater", "musical theatre"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT + ["instrument*", "musical ability", "musically", "ear", "talent*", "child", "kid*",
                          "person", "someone", "people"],
     "weight": 0.15,
     "answers": ["A good musical has songs that move the story forward or show what the characters feel, so the "
                 "music carries the plot rather than pausing it. An early 'I want' song, a few melodies you leave "
                 "humming and a big showstopper near the end of the first act are classic signs, as in Wicked, "
                 "Les Miserables and Hamilton."],
     "ask": ""},
    {"id": "ent.craft.documentary",
     "any": ["documentary", "documentaries", "docuseries", "docu series"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT,
     "weight": 0.15,
     "answers": ["A good documentary tells a true story the way a good drama does: real people with something at "
                 "stake, a question that pulls you through, and footage or interviews that show rather than "
                 "tell. Fair, careful research matters too; Free Solo, Planet Earth and My Octopus Teacher are "
                 "great examples."],
     "ask": ""},
    {"id": "ent.craft.actor",
     "any": ["actor", "actors", "actress", "actresses", "acting", "performer", "performers"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT + ["voice actor*", "acting out", "acting up", "acting weird", "acting strange", "dog",
                          "cat", "child", "kid", "toddler", "teen*", "son", "daughter", "boss", "coworker*"],
     "weight": 0.1,
     "answers": ["Good actors listen and react truthfully in the moment, so a scene feels lived rather than "
                 "recited. They do the homework on who their character is and what they want, control their "
                 "voice and body, and take direction well; Meryl Streep and Denzel Washington are famous for "
                 "making every line feel real."],
     "ask": ""},
    {"id": "ent.craft.book",
     "any": ["book", "books", "novel", "novels"],
     "also": [_CRAFT],
     "not": _NOT_CRAFT + ["cookbook*", "cook book*", "textbook*", "notebook*", "facebook", "booking*", "book a",
                          "book an", "to book", "yearbook*", "phone book", "guest book", "bookcase*", "bookshelf",
                          "bookshelves", "kindle", "e reader*", "ereader*", "children", "kids", "picture book*",
                          "club*", "cover*", "title*", "publisher*", "agent*", "report*", "review*", "summary", "essay*"],
     "weight": 0.1,
     "answers": ["A good book pulls you in with characters who feel real and a story or idea you care about, then "
                 "keeps you turning pages with tension and questions you want answered. Clear, vivid writing that "
                 "lets you picture it, and an ending that lands, are what make people recommend it, as with To "
                 "Kill a Mockingbird or Harry Potter."],
     "ask": ""},
    {"id": "ent.craft.song",
     "any": ["song", "songs", "songwriting", "melody", "melodies", "lyrics", "tune", "tunes"],
     "also": [_CRAFT + ["makes a song catchy", "makes songs catchy", "so catchy", "catchy"]],
     "not": _NOT_CRAFT + ["bird*", "whale*", "wedding*", "first dance", "karaoke", "funeral*", "workout*",
                          "playlist*", "tune up", "piano tun*", "guitar tun*", "fine tune*"],
     "weight": 0.1,
     "answers": ["A good song has a memorable melody and a hook, usually in the chorus, that sticks after one "
                 "listen, with lyrics that feel honest or tell a story. A clear structure of verses, chorus and "
                 "bridge builds and releases tension, and a strong vocal and production bring it home, like "
                 "'Bohemian Rhapsody' or 'Rolling in the Deep'."],
     "ask": ""},
]
