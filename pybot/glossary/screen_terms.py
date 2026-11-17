"""Film, TV, anime, stage and concert labels people hear a friend use ("My friend keeps calling Parasite a
dark comedy. What does that mean?", "What's a cold open?", "What is a green room?"). The older storytelling
and game terms are entertainment_terms.py's; jobs are entertainment_jobs.py's."""

TERMS = [
    {"term": "dark comedy", "aka": ["black comedy", "dark comedies", "black comedies", "dark comedy film",
                                    "dark comedy movie"], "no_plural": True,
     "def": "A dark comedy, or black comedy, finds humor in grim subjects like death, crime or war, so you laugh at "
            "things that are normally too serious to joke about. Fargo, Dr. Strangelove, In Bruges and Parasite are "
            "famous examples."},
    {"term": "popcorn movie", "aka": ["popcorn movies", "popcorn flick", "popcorn flicks", "popcorn film",
                                      "popcorn films", "popcorn blockbuster", "popcorn blockbusters"],
     "no_plural": True,
     "def": "A popcorn movie is a fun, easy crowd-pleaser, usually a big action, adventure or superhero film made "
            "for thrills on the big screen rather than deep thought, like the Jurassic World or Fast & Furious "
            "films. It's the kind you enjoy with a tub of popcorn and don't need to analyze."},
    {"term": "sung through musical", "aka": ["sung through", "sung through musicals", "sungthrough musical",
                                             "through sung musical"], "no_plural": True,
     "def": "A sung-through musical tells its story almost entirely in song, with little or no spoken dialogue "
            "between the numbers. Les Miserables, Evita, Jesus Christ Superstar and most of Hamilton are sung "
            "through, while shows like Wicked or The Music Man mix songs with spoken scenes."},
    {"term": "prestige tv", "aka": ["prestige television", "prestige drama", "prestige dramas", "prestige show",
                                    "prestige shows", "prestige series"], "no_plural": True,
     "def": "Prestige TV means big-budget, carefully written drama series that feel like long films, with movie "
            "stars, top directors and complex characters, like The Sopranos, Breaking Bad, Succession and The "
            "Last of Us. HBO's dramas from the late 1990s are usually credited with starting it."},
    {"term": "soft reboot", "aka": ["soft reboots"], "no_plural": True,
     "def": "A soft reboot freshens up a franchise without erasing its past: it starts a new story, mostly with new "
            "characters, but keeps the old films in its history, like Jurassic World or Star Trek (2009). It lets "
            "a studio reach new fans without losing the old ones."},
    {"term": "legacy sequel", "aka": ["legacy sequels", "requel", "requels"], "no_plural": True,
     "def": "A legacy sequel continues an old franchise decades later, bringing back the original stars alongside "
            "new characters who take over, like Top Gun: Maverick, Star Wars: The Force Awakens or Scream (2022). "
            "Some fans call them requels, part sequel and part remake."},
    {"term": "director's cut", "aka": ["directors cut", "director s cut", "directors cuts", "director's cuts"],
     "no_plural": True,
     "def": "A director's cut is a version of a film edited the way the director wanted, often longer or with "
            "scenes the studio removed, released after the cinema version. Blade Runner: The Final Cut, Kingdom of "
            "Heaven and Zack Snyder's Justice League are famous examples."},
    {"term": "cold open", "aka": ["cold opens", "cold opening", "cold openings"], "no_plural": True,
     "def": "A cold open is a scene that starts a TV episode before the opening titles or theme song, jumping "
            "straight into a joke or the action to hook you. The Office and Saturday Night Live are famous for "
            "theirs."},
    {"term": "dramedy", "aka": ["dramedies", "comedy drama", "comedy dramas"],
     "def": "A dramedy mixes drama and comedy: it deals with real, often serious problems but stays funny along "
            "the way, like The Bear, Barry, Shrinking or Little Miss Sunshine. TV dramedies often run 30 minutes "
            "like a sitcom, but without a laugh track."},
    {"term": "whodunit", "aka": ["whodunnit", "whodunits", "whodunnits", "who done it", "who dunnit", "who dun it"],
     "def": "A whodunit is a mystery built around one question, who committed the crime, giving you clues and "
            "suspects so you can try to solve it before the detective does. Agatha Christie's Murder on the Orient "
            "Express and the Knives Out films are classic examples."},
    {"term": "biopic", "aka": ["biopics", "biographical film", "biographical films", "biographical movie",
                               "biographical movies", "bio pic"],
     "def": "A biopic (short for biographical picture) is a film about a real person's life, like Bohemian "
            "Rhapsody about Freddie Mercury, Oppenheimer or Elvis. Most bend or combine events to fit a life into "
            "two hours, so they're based on the facts rather than exact."},
    {"term": "docuseries", "aka": ["docu series", "documentary series", "docuseries show"], "no_plural": True,
     "def": "A docuseries is a documentary told over several episodes instead of one film, which leaves room for "
            "a long true story, like Making a Murderer, The Last Dance, Tiger King or Planet Earth."},
    {"term": "tentpole movie", "aka": ["tentpole movies", "tentpole film", "tentpole films", "tent pole movie",
                                       "tent pole movies", "tent pole film", "tentpole release", "tentpole releases"],
     "no_plural": True,
     "def": "A tentpole movie is one of a studio's biggest releases of the year, a big-budget film like a Marvel "
            "or Star Wars movie expected to earn enough to hold up the studio's whole slate, the way a pole holds "
            "up a tent. Most open in summer or over the holidays."},
    {"term": "isekai", "aka": ["isekai anime", "isekai manga", "isekai show", "isekai shows"], "no_plural": True,
     "def": "Isekai, Japanese for 'another world', is an anime and manga genre where an ordinary person is "
            "transported to, or reborn in, a fantasy world, often with game-like powers. Sword Art Online, Re:Zero "
            "and That Time I Got Reincarnated as a Slime are popular examples."},
    {"term": "shonen", "aka": ["shounen", "shonen anime", "shonen manga", "shonen jump"], "no_plural": True,
     "def": "Shonen is anime and manga aimed mainly at teenage boys: action stories about friendship, rivalry and "
            "training to get stronger, like Dragon Ball, Naruto, One Piece and Demon Slayer. Shojo is the "
            "counterpart aimed at teenage girls, often focused on romance and relationships."},
    {"term": "green room", "aka": ["green rooms"], "no_plural": True,
     "def": "A green room is the lounge backstage where performers and guests wait, relax and get ready before "
            "they go on stage or on camera, usually with snacks, drinks, mirrors and a screen showing the stage. "
            "Despite the name, it's rarely painted green."},
    {"term": "general admission", "aka": ["general admission ticket", "general admission tickets", "ga ticket",
                                          "ga tickets", "ga floor", "general admission floor", "general admission pit"],
     "no_plural": True,
     "def": "General admission (GA) means a ticket with no assigned seat: you stand or sit anywhere in the GA area, "
            "first come, first served, so arriving early gets you closer to the stage. At concerts, GA floor "
            "tickets are usually standing room right in front of the stage."},
    {"term": "front of house", "aka": ["foh", "front of house staff", "front of the house"], "no_plural": True,
     "def": "Front of house is everything the audience or customers see: in a theater or concert venue, the lobby, "
            "box office, ushers and the sound desk out in the crowd where the engineer mixes the show, and in a "
            "restaurant, the dining room, hosts and servers. Back of house is the kitchen or backstage."},
]
