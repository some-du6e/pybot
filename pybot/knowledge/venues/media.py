"""Kinds of entertainment asked about as a whole: TV, films, video games, board games and podcasts. "I'm
looking for a new video game to play. How much does it usually cost?", "Why are podcasts so popular?",
"Are movies good for kids?". Rows are marked "kind": every aspect needs the kind named in the ask or a
pronoun pointing back to it, since "movie" or "TV" turn up in so many messages. Lists and picks stay with
the lists, picks and trends; video game and board game benefits and first games are hobby_talk's."""

VENUES = [
    {"id": "tv", "kind": True,
     "names": [r"tv shows?", r"television( shows?)?", r"tv series", r"tv", r"sitcoms?", r"binge watching", r"bingeing",
               r"binging"],
     "not": [r"smart tvs?", r"tv (stand|mount|screen|remote|size|brand)s?", r"(buy|buying|new|4k|oled|qled|cheap) tvs?(?! (show|shows|series|program|programs))",
             r"tv (for|in) (my|the) (bedroom|living room)", r"youtube tv", r"apple tv( plus)?", r"live tv"],
     "keywords": ["tv", "television", "shows", "show", "series", "sitcom", "sitcoms", "binge", "bingeing", "binging"],
     "elsewhere": ["choose"],
     "cells": {
         "why_popular": "TV shows are popular because a long story lets you live with characters for years, streaming lets "
                        "you binge whole seasons, and shows give friends and coworkers something to talk about. Today's "
                        "best series, like Succession or The Last of Us, rival films in quality.",
         "benefits": "A good show helps you unwind after a long day, gives you something to share and talk about, and "
                     "documentaries and dramas can teach you a lot. Just set a limit, since bingeing late into the night "
                     "cuts into sleep.",
         "cost": "Streaming services cost about $8 to $25 a month each, with ad-supported plans at the low end, while "
                 "cable usually runs $80 to $150 or more. Free services like Tubi and Pluto TV, and an antenna for local "
                 "channels, cost nothing.",
         "kids": "TV can be good for kids in moderation: shows like Sesame Street, Bluey and Daniel Tiger's Neighborhood "
                 "build language and social skills. Pediatricians suggest about an hour a day of quality shows for kids "
                 "2 to 5, ideally watched together.",
     }},

    {"id": "films", "kind": True,
     "names": [r"movies?", r"films?", r"flicks?"],
     "not": [r"film (camera|cameras|photography|roll|rolls|school|degree|career)", r"plastic film", r"cling film",
             r"(make|making|shoot|shooting|direct|directing|edit|editing) (a |my |short )?(movie|film)s?",
             r"movie (script|scripts|night snacks)"],
     "keywords": ["movie", "movies", "film", "films", "flick", "flicks"],
     # What it costs to make one: pybot/knowledge/entertainment/screen.py
     "defer": {"cost": r"to make|making|made|budgets?|produce|production|studios?|to film|to shoot"},
     "cells": {
         "why_popular": "Movies are popular because they tell a whole story in about two hours, with big-screen "
                        "spectacle, stars and music that pull you in, and they're easy to share with friends and family. "
                        "A film is one of the cheapest, easiest ways to escape for an evening.",
         "benefits": "Movies help you relax and unwind, they spark conversation, and a good drama or documentary builds "
                     "empathy and shows you other places and times. A good laugh or cry with others is a real stress "
                     "reliever, too.",
         "cost": "A cinema ticket in the US averages about $11 to $12, more for IMAX or 3D and in big cities, while "
                 "discount Tuesdays and matinees cost less. Renting a new film online is about $6 to $20, and a streaming "
                 "subscription is about $8 to $25 a month.",
         "choose": "Pick a mood first (laugh, thrill, cry or think), then check a trailer and the ratings on Rotten "
                   "Tomatoes or Letterboxd, or work through a list like IMDb's Top 250. Watching with others, go for a "
                   "well-reviewed crowd-pleaser everyone can enjoy.",
         "kids": "Movies can be great for kids: check the rating (G and PG are made for families) and Common Sense Media "
                 "for age advice. Family favorites like Toy Story, Paddington 2, Coco and Inside Out are safe bets.",
     }},

    {"id": "video_games", "kind": True,
     "names": [r"video ?games?", r"gaming", r"computer games?", r"console games?", r"pc games?"],
     "not": [r"gaming (chairs?|pcs?|laptops?|monitors?|mouse|mice|keyboards?|headsets?|setup|desk|consoles?)",
             r"(make|making|design|designing|develop|developing|code|coding) (a |my )?(video )?games?",
             r"board games?", r"card games?"],
     "keywords": ["video", "game", "games", "videogame", "videogames", "gaming", "computer", "console", "pc"],
     "elsewhere": ["benefits", "kids"],
     "cells": {
         "why_popular": "Video games are popular because they're interactive: you make the choices, master skills and see "
                        "yourself improve, and online games let you play with friends anywhere. Across phones, consoles "
                        "and PCs, over 3 billion people play worldwide.",
         "cost": "New console and PC games usually cost $60 to $80 at launch, indie games $10 to $30, and big games like "
                 "Fortnite and Valorant are free to play. Subscriptions like Xbox Game Pass or PlayStation Plus give you "
                 "hundreds of games for a monthly fee, and Steam sales cut prices a lot.",
         "choose": "Start with what you enjoy elsewhere: stories (try an RPG or adventure), competition (shooters or "
                   "sports), building (Minecraft) or relaxing (Stardew Valley). Watch a few minutes of gameplay on "
                   "YouTube, read reviews on OpenCritic, and check the age rating and your platform.",
     }},

    {"id": "board_games", "kind": True,
     "names": [r"board ?games?", r"tabletop games?", r"tabletop gaming"],
     "keywords": ["board", "boardgame", "boardgames", "games", "game", "tabletop"],
     "elsewhere": ["benefits", "worth", "kids"],
     "cells": {
         "why_popular": "Board games are popular because they bring people together face to face, away from screens, and "
                        "modern games like Catan, Ticket to Ride and Codenames are quick to learn and different every "
                        "time. Board game cafés and Kickstarter have made the hobby boom since the 2010s.",
         "cost": "Most popular board games cost about $20 to $60: party games like Codenames are around $20, Catan and "
                 "Ticket to Ride about $45 to $55, and big strategy games $60 to $150. Libraries and board game cafés "
                 "let you try before you buy.",
         "choose": "Choose by how many players you usually have, how long you want to play and the fun you like: party "
                   "games like Codenames for groups, Ticket to Ride or Catan for light strategy, and co-op games like "
                   "Pandemic if you'd rather team up. BoardGameGeek lists ratings, player counts and ages.",
     }},

    {"id": "podcasts", "kind": True,
     "names": [r"podcasts?"],
     "not": [r"(start|starting|launch|launching|record|recording|host|hosting|make|making|grow|growing|edit|editing)"
             r" (a |my |our )?(own )?podcasts?", r"my podcast", r"podcast (equipment|gear|mic|microphone|setup)"],
     "keywords": ["podcast", "podcasts"],
     "cells": {
         "why_popular": "Podcasts are popular because you can listen anywhere while doing something else, like commuting, "
                        "working out or cooking, and there's a show for every niche, from true crime to history. They're "
                        "free, and hosts start to feel like friends after a few episodes.",
         "benefits": "Podcasts turn dead time into something useful: you can learn a skill, keep up with the news or "
                     "practice a language while commuting or doing chores, and story shows are great for winding down. "
                     "All you need is a phone and headphones.",
         "cost": "Almost all podcasts are free on Apple Podcasts, Spotify and YouTube, paid for by ads; a few offer "
                 "ad-free or bonus episodes for about $3 to $10 a month through Patreon or subscriptions.",
         "choose": "Start with a topic you already love, try the top shows in that category on Apple Podcasts or "
                   "Spotify, and give each two or three episodes before you decide. Friends' favorites and 'best of' "
                   "lists are good shortcuts.",
     }},
]
