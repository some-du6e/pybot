"""How films and TV reach people, for asks the title lists and trend rows answer badly: how soon a film comes to
streaming, how long films stay in theaters, how TV ratings are measured, weekly vs all-at-once releases,
festival prizes, where a title is streaming, paying for several services, and true-crime picks."""

_MOVIE = ["movie", "movies", "film", "films", "blockbuster*", "new release*"]
_SERVICES = ["netflix", "disney plus", "max", "hbo max", "peacock", "paramount plus", "prime video", "hulu",
             "apple tv"]

ENTRIES = [
    {"id": "ent.screen_extras.streaming_window",
     "any": ["streaming", "on streaming", "to streaming", "hit streaming", "streaming services", "digital",
             "digitally", "on demand", "to rent", "rent it", "home release", "dvd", "blu ray", "netflix",
             "disney plus", "hbo max", "peacock", "paramount plus", "prime video", "hulu"],
     "also": [["how long", "how soon", "when will", "when do", "when does", "how many days", "how many weeks",
               "how many months", "after release", "after they come out", "after it comes out", "after theaters",
               "after the theater", "after the cinema", "wait for", "waiting for", "until it", "until they"],
              _MOVIE + ["theater*", "theatre*", "cinema*", "box office"]],
     "not": ["tv show*", "series", "season*", "episode*", "song*", "album*", "game*", "music", "leave netflix",
             "leaving", "removed", "taken off", "subscription*", "cancel*", "price*", "cost*", "how long is",
             "how long are"],
     "answers": ["Usually a few weeks to a few months. Most big studio films come out to rent or buy digitally about "
                 "30 to 45 days after they open in theaters, sometimes in as little as 17, and reach a subscription "
                 "service like Disney+, Max, Peacock or Paramount+ about two to four months after release. Netflix's "
                 "own films often stream within a few weeks of a short theater run, or straight away."],
     "ask": ""},
    {"id": "ent.screen_extras.theater_run",
     "any": ["stay in theaters", "stay in theatres", "stay in cinemas", "stay in the theater", "stay in the cinema",
             "in theaters for", "in theatres for", "in cinemas for", "play in theaters", "playing in theaters",
             "showing in theaters", "out of theaters", "leave theaters", "leaves theaters", "leave cinemas",
             "still be in theaters", "still in theaters", "still be showing", "theatrical run*", "stay in theaters for",
             "stay on the big screen"],
     "also": [["how long", "how many weeks", "how many days", "how many months", "how soon", "when", "until",
               "still", "before"]],
     "weight": 0.2,
     "answers": ["Most movies play in theaters for about four to six weeks, and big hits can stay two or three "
                 "months, on fewer screens and at fewer showtimes as the weeks go by. Smaller films may last only a "
                 "week or two, so if you want to see one on the big screen, go in its first couple of weekends."],
     "ask": ""},
    {"id": "ent.screen_extras.tv_ratings",
     "any": ["ratings", "nielsen", "viewership", "viewing figures", "how many people watch", "how many people watched",
             "how many viewers", "most watched"],
     "also": [["tv", "television", "show", "shows", "series", "netflix", "streaming", "episode*", "network*",
               "broadcast*", "channel*", "super bowl"],
              ["measure*", "count*", "calculated", "track*", "work", "works", "how do they know", "how are",
               "how does", "who decides", "who measures", "determined", "know how many", "figure out", "what is",
               "what are", "mean"]],
     "not": ["age rating*", "rated r", "pg", "pg 13", "content rating*", "parental", "rotten tomatoes", "imdb",
             "review*", "stars", "credit", "energy", "app store", "player ratings", "fifa", "chess"],
     "answers": ["In the US, Nielsen measures TV ratings with meters in a panel of about 40,000 homes picked to mirror "
                 "the country, now combined with viewing data from smart TVs and cable boxes. A rating point means 1% "
                 "of all TV homes watched. Streaming services track viewing themselves, and Netflix posts a weekly Top "
                 "10 with hours watched."],
     "ask": ""},
    {"id": "ent.screen_extras.release_schedule",
     "any": ["all at once", "all the episodes", "all episodes", "whole season", "entire season", "every episode",
             "weekly", "one episode a week", "an episode a week", "each week", "every week", "binge model",
             "drop all", "drops all", "release them all"],
     "also": [["release*", "drop", "drops", "dropped", "put out", "puts out", "come out", "comes out", "air", "airs"],
              _SERVICES + ["streaming", "streamers", "shows", "show", "episode*", "series", "season*"]],
     "not": ["podcast*", "album*", "manga", "comic*", "youtube", "how many episodes", "trash", "recycl*", "garbage",
             "workout*"],
     "answers": ["Netflix made dropping whole seasons popular because it lets people binge, which turns a new show into "
                 "a big event its first weekend and keeps viewers subscribed. Many services, like Disney+, Max and "
                 "Apple TV+, release weekly instead, since spacing episodes out keeps a show talked about for months "
                 "and keeps people paying longer; some split the difference with a few episodes at launch or a "
                 "season in two parts."],
     "ask": ""},
    {"id": "ent.screen_extras.palme_dor",
     "any": ["palme d'or", "palme d or", "palme dor", "palme", "golden palm"],
     "not": ["palm tree*", "palm oil", "palm reading"],
     "weight": 0.15,
     "answers": ["The Palme d'Or, French for Golden Palm, is the top prize at the Cannes Film Festival, chosen by a jury "
                 "of filmmakers and actors from the 20 or so films in the main competition. It's one of the most "
                 "prestigious awards in film, and a win often boosts a movie's Oscar chances: Parasite and Anora both "
                 "won it and went on to take Best Picture."],
     "ask": ""},
    {"id": "ent.screen_extras.golden_lion",
     "any": ["golden lion"],
     "also": [["film*", "movie*", "festival*", "venice", "prize*", "award*", "won", "win", "wins", "winner*"]],
     "not": ["tamarin*", "monkey*"],
     "weight": 0.15,
     "answers": ["The Golden Lion is the top prize at the Venice Film Festival, the world's oldest film festival, held "
                 "each year in late August and September. Along with Cannes' Palme d'Or and Berlin's Golden Bear it's "
                 "one of the three most prestigious festival awards, and winners like Nomadland and The Shape of Water "
                 "went on to win Best Picture."],
     "ask": ""},
    {"id": "ent.screen_extras.golden_bear",
     "any": ["golden bear"],
     "also": [["film*", "movie*", "festival*", "berlin", "berlinale", "prize*", "award*", "won", "win", "wins",
               "winner*"]],
     "not": ["nicklaus", "golf*", "cal", "berkeley", "california", "football"],
     "weight": 0.15,
     "answers": ["The Golden Bear is the top prize at the Berlin International Film Festival, the Berlinale, held each "
                 "February and known for political and art-house films. Along with Cannes' Palme d'Or and Venice's "
                 "Golden Lion it's one of the three most prestigious festival awards, picked by an international jury "
                 "from the films in competition."],
     "ask": ""},
    {"id": "ent.screen_extras.true_crime_picks",
     "any": ["true crime"],
     "also": [["show*", "series", "documentar*", "docuseries", "docu series", "to watch", "watching", "netflix", "tv",
               "binge", "recommend*", "suggest*", "something", "good", "best", "like", "likes", "love", "loves",
               "enjoy*", "into", "fan", "fans", "watch"]],
     "not": ["podcast*", "book*", "novel*", "read", "reading", "listen*", "audiobook*"],
     "answers": ["If you like true crime, start with Making a Murderer, The Jinx, The Staircase, The Keepers and Wild "
                 "Wild Country, all gripping documentary series. For scripted takes on real cases, try Mindhunter, "
                 "about the FBI's first profilers, or When They See Us, and Only Murders in the Building is a fun "
                 "comedy about true-crime podcast fans."],
     "ask": ""},
    {"id": "ent.screen_extras.where_to_stream",
     "any": ["which streaming service", "what streaming service", "which streaming services", "what streaming services",
             "which service", "what service", "which platform", "what platform", "where to watch", "where i can watch",
             "where can i watch", "where to stream", "where i can stream", "where can i stream", "where it is streaming",
             "where it is playing", "which app", "which service has", "what service has", "which app has"],
     "also": [["find out", "figure out", "check", "look up", "know", "tell", "search", "how do i find", "how can i find",
               "how to find", "easiest way", "quick way", "website", "app"],
              ["show*", "movie*", "film*", "series", "title*", "something", "documentar*", "anime"]],
     "not": ["music", "song*", "podcast*", "football", "soccer", "nfl", "nba", "game", "games", "match", "live sport*"],
     "answers": ["Search the title on JustWatch or Reelgood, free sites and apps that show every service streaming, "
                 "renting or selling it in your country and can alert you when it arrives somewhere new. Typing the "
                 "title plus 'where to watch' into Google works too, and the Google TV and Apple TV apps show which of "
                 "your services has it."],
     "ask": ""},
    {"id": "ent.screen_extras.several_services",
     "any": ["streaming services", "streaming service", "streaming subscriptions", "streaming subscription",
             "subscriptions", "streaming apps", "streamers"],
     "also": [["several", "multiple", "many", "more than one", "all of them", "all these", "so many", "too many",
               "a few", "two", "three", "four", "both", "every", "stack*"],
              ["worth", "should i", "should we", "need", "pay", "paying", "keep", "cancel*", "cut", "save", "afford",
               "expensive", "cost*", "adds up", "add up"]],
     "not": ["music", "spotify", "apple music", "tidal", "pandora", "song*", "podcast*", "audible", "gym*",
             "meal kit*", "software", "adobe", "microsoft", "game pass", "xbox", "playstation"],
     "answers": ["Usually not all at once. Most people get the best value from one or two services they use every "
                 "week, rotating the rest: subscribe for a month to binge the show you want, then cancel, since there "
                 "are no contracts. Bundles like Disney+, Hulu and Max, ad-supported plans and free services like Tubi "
                 "and Pluto TV cut the cost further."],
     "ask": ""},
]
