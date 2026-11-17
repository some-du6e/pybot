"""Music, TV, films, games, books, anime and podcasts: what people have loved lately. Weekly charts and
what's in cinemas this week are live data, so the answers point to where those are listed."""

_NOT_MUSIC = ["band aid", "rubber band*", "hair band*", "headband*", "resistance band*", "wedding band*",
              "watch band*", "paint*", "drawing*", "art supplies", "canvas", "makeup artist*",
              "nail artist*", "tattoo*", "hit me", "hit by", "hitting"]

TRENDS = [
    {"id": "media.music", "timely": True, "rank": 1,
     "any": ["music", "artist*", "singer*", "band", "bands", "album*", "musician*", "listen*", "pop music",
             "pop stars", "pop star"],
     "not": _NOT_MUSIC,
     "answer": "Lately the biggest names in pop are Taylor Swift, Sabrina Carpenter, Billie Eilish, Chappell "
               "Roan and Olivia Rodrigo, with Bad Bunny, SZA, Kendrick Lamar and Morgan Wallen leading Latin, "
               "R&B, hip-hop and country. Spotify's Today's Top Hits playlist is the quickest way to hear "
               "what's trending this week."},
    {"id": "media.songs", "timely": True, "rank": 2,
     "any": ["song*", "single*", "tune*", "hit", "hits", "track*"],
     "not": _NOT_MUSIC + ["single parent*", "single mom*", "single dad*", "singles", "track my", "tracking",
                          "track and field", "race track*", "fitness track*", "on track",
                          # Why hits sound alike is music.genre.pop_sounds_same, not what is charting.
                          "sound the same", "sound alike", "sound so similar", "sound similar", "same chords",
                          "four chords", "formula*"],
     "answer": "Songs that have been everywhere lately include Espresso by Sabrina Carpenter, Birds of a "
               "Feather by Billie Eilish, Die With a Smile by Lady Gaga and Bruno Mars, APT. by Rose and "
               "Bruno Mars, and Not Like Us by Kendrick Lamar. For this week's biggest songs, check the "
               "Billboard Hot 100 or Spotify's Top 50."},
    {"id": "media.genres", "rank": 2,
     "any": ["genre*", "type* of music", "kind* of music", "style* of music", "music style*", "music genre*",
             "sound*"],
     "also": [["music", "song*", "listen*", "artist*", "musical", "playlist*"]],
     "answer": "Lately the fastest-growing genres are Latin music and reggaeton, K-pop, Afrobeats, and "
               "country, which has crossed into the mainstream with artists like Morgan Wallen and Zach "
               "Bryan, alongside pop and hip-hop. For something upbeat and new, try Afrobeats artists like "
               "Burna Boy, Tems or Tyla."},
    {"id": "media.kpop", "timely": True, "rank": 3, "any": ["k pop", "kpop", "korean music", "korean pop", "k pop group*"],
     "answer": "Lately the biggest K-pop names are BTS and its members' solo work, BLACKPINK and members like "
               "Rose and Jennie, Stray Kids, SEVENTEEN, aespa, TWICE, ATEEZ and LE SSERAFIM. Stray Kids or "
               "SEVENTEEN are a great start if you like high-energy performances."},
    {"id": "media.country", "rank": 3,
     "any": ["country music", "country song*", "country artist*", "country singer*", "country star*"],
     "answer": "Lately the biggest country stars are Morgan Wallen, Zach Bryan, Luke Combs, Chris Stapleton, "
               "Lainey Wilson and Jelly Roll, and Beyonce's Cowboy Carter and Post Malone's country album "
               "brought in lots of new fans. Zach Bryan is a good pick if you like raw, story-driven "
               "songs."},
    {"id": "media.hiphop", "rank": 3, "any": ["hip hop", "rap", "rapper*", "rap music", "rap song*"],
     "answer": "Lately the biggest names in hip-hop are Kendrick Lamar, Drake, Travis Scott, Tyler, the "
               "Creator, Doja Cat, Future, GloRilla and Doechii, and Kendrick's Not Like Us became one of "
               "the biggest rap songs in years. Tyler, the Creator is a great pick if you like creative, "
               "genre-bending albums."},
    {"id": "media.tv", "timely": True, "rank": 2,
     "any": ["tv", "television", "show", "shows", "series", "netflix", "hulu", "streaming", "binge*",
             "sitcom*", "tv show*", "watch", "watching", "hbo", "disney plus", "prime video",
             "apple tv"],
     "not": ["tv stand*", "smart tv*", "tv brand*", "tv set*", "talk show*", "game show*", "show me",
             "show dog*", "trade show*", "art show*", "fashion show*", "car show*", "dog show*",
             "watch band*", "watch brand*", "watches", "wristwatch*", "anime*", "movie*", "film*",
             "streaming service*", "streaming platform*", "streamer*", "twitch", "youtube*", "watch out",
             "broadway", "musical*", "theater", "theatre", "west end",
             "watch my", "watch our", "watch for",
             # the watch on your wrist: "I'm looking for a new watch. What's trending?"
             "new watch", "nice watch", "luxury watch*", "dress watch*", "dive watch*", "gold watch*",
             "silver watch*", "steel watch*", "men's watch*", "mens watch*", "women's watch*",
             "womens watch*", "ladies watch*", "wrist watch*", "smart watch*", "smartwatch*",
             "apple watch*", "watch style*", "watch strap*", "watch face*", "watch dial*"],
     "answer": "Shows that have had everyone talking lately include The Bear, Severance, The Last of Us, "
               "Wednesday, Squid Game, Shogun, The White Lotus and Adolescence, with Stranger Things still a "
               "favorite. Netflix and most streaming apps also have a Top 10 row that shows what's "
               "trending this week."},
    {"id": "media.movies", "timely": True, "rank": 2, "any": ["movie*", "film*", "flick*", "cinema"],
     "not": ["film festival*", "camera film", "plastic film", "film photography", "film camera*", "filming"],
     "answer": "Films people have loved lately include Oppenheimer, Barbie, Dune: Part Two, Wicked, Inside "
               "Out 2, Sinners, Everything Everywhere All at Once and Top Gun: Maverick. For what's in "
               "cinemas this week, your local cinema's app or Rotten Tomatoes shows the lineup."},
    {"id": "media.video_games", "timely": True, "rank": 2,
     "any": ["game", "games", "gaming", "video game*", "videogame*", "gamer*", "console*", "xbox",
             "playstation", "ps5", "nintendo", "switch game*", "pc game*", "mobile game*", "playing"],
     "not": ["board game*", "card game*", "game night", "ball game*", "sports game*", "game of thrones",
             "football game*", "baseball game*", "basketball game*", "party game*", "drinking game*",
             "game show*", "esport*", "e sport*", "playing cards", "playing field", "playing sports",
             "playing music", "playing guitar", "playing piano", "playing an instrument", "role playing",
             "playing outside", "playing with"],
     "answer": "Games that have stayed huge lately include Fortnite, Minecraft, Roblox, Call of Duty, EA "
               "Sports FC, Elden Ring and Baldur's Gate 3, with cozy picks like Stardew Valley and Animal "
               "Crossing for winding down. For playing with friends, Fortnite, Minecraft or Mario Kart are "
               "easy starts."},
    {"id": "media.esports", "rank": 3,
     "any": ["esport*", "e sport*", "competitive gaming", "pro gaming", "gaming tournament*"],
     "answer": "The biggest esports lately are League of Legends, Counter-Strike 2, Valorant and Dota 2, with "
               "Fortnite, Rocket League, Overwatch 2 and mobile games like Mobile Legends drawing huge crowds "
               "too. The League of Legends World Championship is the most-watched event, and most "
               "tournaments stream free on Twitch or YouTube."},
    {"id": "media.board_games", "rank": 3,
     "any": ["board game*", "tabletop game*", "card game*", "party game*", "game night"],
     "answer": "Board games that have been big lately include Wingspan, Cascadia, Azul, Ticket to Ride and "
               "Catan, plus party favorites like Codenames, Wavelength and Exploding Kittens. Cascadia is a "
               "great pick for families, and Codenames for a big group."},
    {"id": "media.books", "timely": True, "rank": 2,
     "any": ["book", "books", "novel*", "read", "reading", "booktok", "author*", "fiction", "romance*",
             "fantasy book*", "thriller*", "audiobook*", "book club*", "book series"],
     "not": ["book a", "book my", "book an", "booking", "book flight*", "booked", "facebook", "notebook*",
             "chromebook*", "macbook*", "textbook*", "cookbook*", "read my", "reading glasses", "lip reading",
             "reading level*"],
     "answer": "Books that have been everywhere lately include Fourth Wing, A Court of Thorns and Roses, It "
               "Ends With Us, Lessons in Chemistry, Tomorrow, and Tomorrow, and Tomorrow, James by Percival "
               "Everett, and Project Hail Mary, many of them thanks to BookTok. Romantasy, a mix of romance "
               "and fantasy, is the hottest genre right now."},
    {"id": "media.anime", "timely": True, "rank": 3, "any": ["anime*", "manga*"],
     "answer": "Anime that have been big lately include Jujutsu Kaisen, Demon Slayer, Frieren, Solo Leveling, "
               "Spy x Family, Chainsaw Man, Dandadan and One Piece, which is still going strong. Frieren is "
               "a great pick if you want something beautiful and calm, and Jujutsu Kaisen if you want "
               "action."},
    {"id": "media.podcasts", "timely": True, "rank": 3, "any": ["podcast*"],
     "answer": "Podcasts that have been big lately include The Joe Rogan Experience, Call Her Daddy, "
               "SmartLess, The Mel Robbins Podcast, New Heights with Jason and Travis Kelce, Crime Junkie "
               "and The Daily. Apple Podcasts and Spotify both have Top charts that update daily."},
    {"id": "media.youtube", "rank": 3,
     "any": ["youtube*", "youtuber*", "streamer*", "twitch", "content creator*"],
     "answer": "Creators who have been huge lately include MrBeast for big challenge videos, Kai Cenat and "
               "IShowSpeed for live streams, Mark Rober for science builds, and Emma Chamberlain and Dude "
               "Perfect, with video essays and cozy 'day in my life' vlogs also very popular. Tell me what "
               "you're into and I can suggest a few channels."},
    {"id": "media.theater", "rank": 3, "timely": True,
     "any": ["broadway", "musical", "musicals", "west end", "theater show*", "theatre show*", "stage show*"],
     "answer": "Shows that have stayed hugely popular lately include Hamilton, Wicked, The Lion King, "
               "Hadestown, Six and MJ the Musical, along with newer hits like Hell's Kitchen and Maybe "
               "Happy Ending. The theater's own site shows this week's schedule."},
    {"id": "media.in_theaters", "rank": 3,
     "any": ["in theaters", "in theatres", "in cinemas", "at the cinema", "at the movies", "on the big screen",
             "now playing", "now showing", "out in theaters", "playing in theaters", "showing in theaters",
             "showing at the cinema", "at the theater", "at the theatre"],
     "also": [["movie*", "film*", "cinema*", "theater*", "theatre*", "watch", "see", "playing", "showing"]],
     "not": ["musical*", "broadway", "play", "plays", "concert*"],
     "answer": "Recent big-screen hits people have loved include Wicked, Dune: Part Two, Inside Out 2, "
               "Sinners and Superman, but the lineup changes every week, so your local cinema's app or "
               "Rotten Tomatoes shows exactly what's playing and what critics think of it."},
    {"id": "media.film_festivals", "rank": 3, "timely": True,
     "any": ["film festival*", "movie festival*", "film fest*", "cannes", "sundance", "festival circuit"],
     "answer": "Yes, the big film festivals come around every year: Sundance in Utah in January, Berlin in "
               "February, Cannes in May, Venice from late August, and Toronto in September, with SXSW and "
               "Tribeca popular in spring. Cannes and Venice premiere many of the films that go on to win "
               "Oscars."},
    {"id": "media.music_festivals", "rank": 3, "timely": True,
     "any": ["music festival*", "festival*", "music fest*", "coachella", "lollapalooza", "glastonbury"],
     "not": ["film festival*", "movie festival*", "film fest*", "food festival*", "harvest festival*",
             "festival of lights", "lantern festival*", "religious festival*", "cultural festival*"],
     "answer": "Yes, the big music festivals come around every year: Coachella in California in April, "
               "Primavera Sound in Barcelona in early summer, Glastonbury in England in June, Tomorrowland "
               "in Belgium in July, and Lollapalooza in Chicago in August, plus Bonnaroo and Austin City "
               "Limits. Lineups are announced months ahead and tickets sell fast."},
]
