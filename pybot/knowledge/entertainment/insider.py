"""How entertainment works from the inside: backstage, film sets and conventions, how streaming
services and feeds make their choices, how charts work, who makes games, and where film began."""

_LIKE = ["what is it like", "what it is like", "what is it really like", "what happens", "what goes on", "how does it work",
         "describe", "really like", "like to be", "like to work", "like to visit", "like being"]

ENTRIES = [
    {"id": "ent.insider.backstage_theater",
     "any": ["backstage", "behind the scenes", "back stage"],
     "also": [["broadway", "theater", "theatre", "musical*", "play", "west end", "opera", "ballet", "stage show*"]],
     "not": ["concert*", "gig", "gigs", "band", "bands", "tour", "festival*"],
     "answers": ["Backstage at a big show is cramped and busy: actors share small dressing rooms, quick-change booths "
                 "sit just off stage, and a stage manager calls every light and scene change from a headset. Many "
                 "theaters run backstage tours, and fans can meet the cast at the stage door after the show."]},
    {"id": "ent.insider.film_set",
     "any": ["film set*", "movie set*", "set of a movie", "set of a film", "film shoot*", "movie shoot*",
             "filming a movie", "making of a movie", "on a movie set", "on a film set", "tv set*"],
     "also": [_LIKE + ["work", "works", "happens", "how long", "day on"]],
     "not": ["concert*", "theater", "theatre", "broadway", "musical*", "set up", "set the", "buy", "smart tv"],
     "answers": ["A film set involves a lot of waiting: a crew of dozens to hundreds sets up lights, cameras and sound "
                 "for every shot, and each scene is filmed many times from different angles, so a 12-hour day may "
                 "produce only a few minutes of the finished film. Actors rest in trailers between setups while the "
                 "assistant director keeps it all on schedule."]},
    {"id": "ent.insider.conventions",
     "any": ["comic con*", "comiccon*", "comic convention*", "gaming convention*", "game convention*", "fan convention*",
             "anime convention*", "fan expo", "pax", "gamescom", "comics convention*", "cosplay convention*"],
     "also": [_LIKE + ["big ones", "biggest", "popular", "best", "famous", "any good", "happening", "where"]],
     "not": ["bring", "pack", "wear", "geneva convention*", "work convention*", "business", "sales", "trade show*",
             "naming convention*", "convention center", "conventional"],
     "answers": ["The biggest fan conventions are San Diego Comic-Con in July and New York Comic Con in October, PAX and "
                 "Gamescom for video games, Anime Expo in Los Angeles, and Comiket in Tokyo, the largest of all. Expect "
                 "huge halls of booths, celebrity panels, game demos, artist alley and cosplay everywhere, with long "
                 "lines for the big events."],
     "ask": "Are you more into comics, games or anime?"},
    {"id": "ent.insider.convention_bring",
     "any": ["comic con*", "comiccon*", "comic convention*", "gaming convention*", "game convention*", "fan convention*",
             "anime convention*", "anime expo", "fan expo", "con"],
     "also": [["bring", "pack", "take", "wear", "prepare", "first time", "tips"]],
     "not": ["pros and cons", "con artist*", "scam*"],
     "answers": ["Bring a charged phone and power bank, comfy shoes, a refillable water bottle and snacks, cash for "
                 "artist alley, and a tote bag for merch. Buy your badge early, plan panels and autographs in the "
                 "schedule app, and pack light, since you'll be on your feet all day."]},
    {"id": "ent.insider.feed_algorithms",
     "any": ["algorithm*"],
     "also": [["social media", "tiktok", "instagram", "youtube", "facebook", "feed", "feeds", "for you page", "fyp",
               "what i see", "recommend*", "suggest*", "twitter", "reels", "netflix", "spotify"]],
     "not": ["coding", "programming", "computer science", "sorting", "write an algorithm", "learn algorithms",
             "data structures"],
     "weight": 0.2,
     "answers": ["Feeds rank posts by how likely you are to engage: they track what you like, comment on, share, "
                 "rewatch or linger over, and show more of the same, while posts already getting lots of engagement "
                 "get pushed to more people. Tapping 'Not interested', muting or unfollowing changes your feed "
                 "quickly."]},
    {"id": "ent.insider.streaming_money",
     "any": ["streaming service*", "streaming platform*", "netflix", "streamers", "spotify", "disney plus", "hulu"],
     "also": [["make money", "earn money", "profit*", "business model", "revenue", "how do they make"]],
     "not": ["artist*", "musician*", "creator*", "youtuber*", "twitch", "save money", "cheaper", "cancel"],
     "answers": ["Mostly from monthly subscriptions, plus cheaper ad-supported plans that also earn from commercials; "
                 "Netflix alone has more than 300 million paying members. They spend billions on original shows and "
                 "films to keep people from cancelling, and Amazon and Apple also use streaming to sell their other "
                 "products."]},
    {"id": "ent.insider.charts",
     "any": ["billboard chart*", "billboard hot 100", "hot 100", "billboard 200", "music charts", "music chart",
             "top 40", "uk charts", "official charts", "spotify charts", "number one song", "number 1 song",
             "pop charts"],
     "also": [["how", "work", "works", "decided", "counted", "calculated", "what is", "what are", "mean"]],
     "answers": ["The Billboard Hot 100 ranks the week's most popular songs in the US by combining streams, radio "
                 "airplay and sales, and the Billboard 200 does the same for albums. Streaming counts the most today, "
                 "and new charts come out every Tuesday; the UK's Official Charts work the same way and land on "
                 "Fridays."]},
    {"id": "ent.insider.game_developer",
     "any": ["game developer*", "game dev", "game devs", "game design*", "video games are made", "games are made",
             "make video games", "making video games", "develop video games", "developing video games",
             "make a video game", "making a video game", "how video games get made"],
     "answers": ["Game developers build video games: programmers code the gameplay, physics and graphics, designers "
                 "plan the levels, rules and characters, artists and animators create the look, and writers, sound "
                 "designers and testers round out the team. Most use engines like Unity or Unreal, and a big game "
                 "takes hundreds of people three to five years."],
     "ask": "Are you thinking of making games yourself?"},
    {"id": "ent.insider.first_movie",
     "any": ["first movie", "first film", "first movies", "first films", "history of film", "history of cinema",
             "history of movies", "invented movies", "invented the movie*", "invented film", "first motion picture",
             "movies began", "cinema began", "movies were invented", "first talkie", "first feature film"],
     "also": [["first", "history", "invented", "began", "begin", "start", "started", "oldest", "when", "who"]],
     "not": ["my first", "your first", "first movie i", "first date", "first time", "baby", "toddler",
             "kids first", "child s first", "watch first", "see first"],
     "answers": ["The first moving pictures appeared in the late 1880s: Louis Le Prince's Roundhay Garden Scene (1888) "
                 "is the oldest surviving film, and in 1895 the Lumière brothers held the first public screening in "
                 "Paris. The first feature-length film was The Story of the Kelly Gang (1906), and The Jazz Singer "
                 "(1927) was the first talkie."]},
    {"id": "ent.insider.rpg_mmo",
     "any": ["rpg", "rpgs", "mmo", "mmos", "mmorpg*", "role playing game*", "roleplaying game*"],
     "also": [["what is", "what are", "what does", "mean", "means", "difference", "stand for", "explain"]],
     "not": ["tabletop", "dungeons and dragons", "d d", "rocket", "grenade"],
     "answers": ["An RPG (role-playing game) puts you in charge of a character who grows stronger through a story, "
                 "like Skyrim, Final Fantasy or Baldur's Gate 3, usually played alone. An MMO (massively multiplayer "
                 "online game) is an online world shared with thousands of players at once, like World of Warcraft; "
                 "an MMORPG is both at the same time."]},
    {"id": "ent.insider.movie_vs_series",
     "any": ["tv series", "tv show", "series", "a show"],
     "also": [["movie", "movies", "film", "films"], ["difference", "different", "versus", "vs", "compare*"]],
     "not": ["streaming service*", "netflix", "hulu", "disney", "hbo"],
     "answers": ["A movie tells one complete story in about two hours, while a TV series tells its story over many "
                 "episodes and seasons, so it has room for more characters and slower arcs. Limited series sit in "
                 "between: one season with a planned ending, like Chernobyl or The Queen's Gambit."]},
    {"id": "ent.insider.make_films",
     "any": ["make films", "make a film", "make short films", "make a short film", "making films", "making a film",
             "making short films", "make movies", "make a movie", "making movies", "filmmaking", "film making",
             "shoot a short film", "shoot short films"],
     "also": [["learn", "learning", "start", "started", "begin", "beginner*", "how do i", "how can i", "where do i",
               "tips", "first", "want to", "get into"]],
     "not": ["how long", "cost*", "budget*", "expensive", "career", "director", "job"],
     "answers": ["Start with your phone and a free editor like DaVinci Resolve or CapCut: write a one-page script, "
                 "shoot a two-minute short in good light with clear sound, and edit it tight. Rewatch films you love "
                 "for shots to copy, and try a weekend challenge like the 48 Hour Film Project to find "
                 "collaborators."],
     "ask": "What kind of films would you like to make?"},
    {"id": "ent.insider.become_director",
     "any": ["film director", "movie director", "become a director", "becoming a director", "be a director",
             "director of films", "directing films", "directing movies", "direct movies", "direct films"],
     "also": [["become", "becoming", "how do i", "how can i", "how to", "career", "start", "get into", "want to be",
               "dream", "what does it take", "path"]],
     "not": ["who directed", "who is the director", "who was the director", "best director", "famous director*"],
     "answers": ["Most directors start by making their own short films, at film school or with friends on a phone, "
                 "then work up through jobs on sets like production assistant or assistant director while entering "
                 "festivals. Build a reel of your shorts, network at festivals, and keep writing, since many "
                 "directors break in by directing their own scripts."],
     "ask": "Have you made any short films yet?"},
]
