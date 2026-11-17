"""Entertainment facts: record holders (highest rated and highest grossing films, best-selling board
games), how the big awards pick winners and when they air, the big film festivals by name, the
games everyone talks about, the Super Bowl halftime show, and the biggest K-pop groups."""

# ---- award shows: (names, how winners are chosen, when and where) ----
_AWARDS = [
    (("grammys", "grammy", "grammy awards"),
     "Grammy winners are voted on by the Recording Academy's roughly 13,000 voting members, who are working "
     "musicians, producers, songwriters and engineers; members vote only in their own fields plus the big general "
     "categories, like Album and Record of the Year.",
     "The Grammys are held every year in early February in Los Angeles and air live on CBS, with nominations "
     "announced in November."),
    (("emmys", "emmy", "emmy awards"),
     "Emmy winners are voted on by members of the Television Academy, about 25,000 people who work in TV, with each "
     "peer group voting in its own categories, so actors pick the acting winners and writers the writing ones.",
     "The Primetime Emmys are held every September in Los Angeles, with nominations announced in July, and the "
     "broadcast rotates between the big US networks."),
    (("tonys", "tony awards", "tony award"),
     "Tony winners are voted on by about 800 theater professionals and journalists, after a committee picks the "
     "nominees from the season's Broadway shows.",
     "The Tony Awards are held every June in New York, often at Radio City Music Hall, and air live on CBS."),
    (("baftas", "bafta", "bafta awards"),
     "BAFTA winners are voted on by the British Academy of Film and Television Arts' roughly 7,000 members, who work "
     "in film and TV.",
     "The BAFTA Film Awards are held every February in London, a few weeks before the Oscars."),
]


def _award(want_when):
    def answer(turn, ctx):
        padded = turn.padded
        for names, how, when in _AWARDS:
            if any((" " + n + " ") in padded for n in names):
                return when if want_when else how
        return _AWARDS[0][2] if want_when else _AWARDS[0][1]
    return answer


_AWARD_NAMES = [n for names, _, _ in _AWARDS for n in names]

# ---- film festivals by name ----
_FESTIVALS = [
    (("sundance", "sundance film festival"),
     "Sundance is America's biggest festival for independent film, founded by Robert Redford and held every January "
     "in Park City, Utah, until its move to Boulder, Colorado, in 2027. It launched films like Little Miss Sunshine, "
     "Whiplash and CODA, and many screenings are open to the public."),
    (("cannes film festival", "cannes festival", "festival de cannes"),
     "The Cannes Film Festival is the world's most glamorous film festival, held every May on the French Riviera, "
     "where the top prize is the Palme d'Or. It's mostly for the film industry and press, though the public can "
     "catch free open-air screenings on the beach."),
    (("tiff", "toronto international film festival", "toronto film festival"),
     "The Toronto International Film Festival (TIFF) runs every September and is one of the biggest festivals open "
     "to the public; its People's Choice Award is a famous early sign of an Oscar contender."),
    (("venice film festival", "venice international film festival"),
     "The Venice Film Festival, held from late August into September, is the oldest film festival in the world, "
     "founded in 1932, and its top prize is the Golden Lion."),
    (("tribeca film festival", "tribeca festival"),
     "The Tribeca Festival, held every June in New York, was founded by Robert De Niro in 2002 to help revive Lower "
     "Manhattan and now shows films, TV, games and immersive work, with lots of public screenings."),
    (("berlinale", "berlin film festival", "berlin international film festival"),
     "The Berlinale, held every February in Berlin, is one of the big three European film festivals, and it sells "
     "hundreds of thousands of tickets to the public; its top prize is the Golden Bear."),
    (("sxsw", "south by southwest"),
     "SXSW (South by Southwest) is a huge festival every March in Austin, Texas, mixing film premieres, music "
     "showcases and tech and culture talks."),
]


def _festival(turn, ctx):
    padded = turn.padded
    for names, text in _FESTIVALS:
        if any((" " + n + " ") in padded for n in names):
            return text
    return _FESTIVALS[0][1]


# ---- games people ask "what is X?" about ----
_GAMES = [
    (("league of legends",),
     "League of Legends is a free online battle arena game by Riot Games: two teams of five pick champions and fight "
     "to destroy the other team's base, the Nexus. Out since 2009, it's one of the biggest esports in the world, "
     "and its World Championship draws millions of viewers."),
    (("valorant",),
     "Valorant is a free tactical shooter by Riot Games where two teams of five take turns attacking and defending a "
     "bomb site, each player using an agent with special abilities. It's like Counter-Strike with superpowers, and "
     "a big esport."),
    (("fortnite",),
     "Fortnite is a free battle royale game by Epic Games: 100 players drop onto an island, gather weapons and build "
     "cover, and the last one standing wins as the storm shrinks the map. It's known for its cartoon style, dances "
     "and constant crossover events."),
    (("minecraft",),
     "Minecraft is a building and survival game made of blocks: you mine resources, craft tools and build anything "
     "you can imagine, alone or with friends. Creative mode gives you unlimited blocks, and it's the best-selling "
     "video game of all time."),
    (("roblox",),
     "Roblox is a free platform with millions of games made by its own players, from obbies (obstacle courses) to "
     "role-play towns and tycoon games. It's hugely popular with kids, and users can buy Robux for avatar items and "
     "game extras."),
    (("among us",),
     "Among Us is a party game for 4 to 15 players on a spaceship: crewmates do tasks while one or two secret "
     "impostors sabotage and eliminate them, and everyone meets to vote out whoever seems sus."),
    (("counter strike", "cs2", "csgo", "cs go"),
     "Counter-Strike 2 is a free tactical shooter by Valve where terrorists try to plant a bomb and counter-"
     "terrorists try to stop them, in rounds of five versus five. It's one of the oldest and biggest esports."),
    (("overwatch", "overwatch 2"),
     "Overwatch 2 is a free team shooter by Blizzard where two teams of five heroes, each with unique abilities, "
     "battle to capture points or escort a payload."),
    (("apex legends",),
     "Apex Legends is a free battle royale by Respawn where squads of three pick legends with special abilities and "
     "fight to be the last team standing."),
    (("elden ring",),
     "Elden Ring is a huge open-world action RPG by FromSoftware, known for tough bosses, freedom to explore and "
     "lore co-written with George R. R. Martin. It won Game of the Year in 2022."),
    (("stardew valley",),
     "Stardew Valley is a cozy farming game where you inherit your grandfather's farm: grow crops, raise animals, "
     "fish, mine and befriend the townspeople at your own pace, alone or in co-op."),
    (("animal crossing",),
     "Animal Crossing: New Horizons is a relaxing Nintendo Switch game where you build life on an island of animal "
     "villagers: decorate, fish, catch bugs and design your home in real time, day by day."),
    (("zelda", "legend of zelda"),
     "The Legend of Zelda is Nintendo's adventure series where Link explores Hyrule, solves dungeons and fights "
     "Ganon to save Princess Zelda; Breath of the Wild and Tears of the Kingdom are the open-world high points."),
    (("pokemon", "pok mon"),
     "Pokémon is the world's biggest media franchise: in the games you catch, train and battle creatures like "
     "Pikachu to become champion, and it also spans a trading card game, an anime and Pokémon Go."),
    (("call of duty",),
     "Call of Duty is Activision's blockbuster military shooter series, with a new game most years, a story "
     "campaign, online multiplayer and the free battle royale Warzone. It's rated M for mature players."),
    (("grand theft auto", "gta"),
     "Grand Theft Auto is Rockstar's open-world crime series where you explore a huge city by car and on foot, "
     "doing missions or just causing chaos; GTA V is one of the best-selling games ever, and GTA VI is due next. "
     "It's rated M for adults."),
]


def _game(turn, ctx):
    padded = turn.padded
    for names, text in _GAMES:
        if any((" " + n + " ") in padded for n in names):
            return text
    return _GAMES[0][1]


_GAME_NAMES = [n for names, _ in _GAMES for n in names]
_WHAT_IS = ["what is", "what are", "tell me about", "how does", "how do you play", "explain", "heard of",
            "talking about", "what kind of game", "is it", "about"]

ENTRIES = [
    {"id": "ent.facts.highest_rated_movie",
     "any": ["highest rated", "best rated", "top rated", "best movie ever", "best film ever", "best movie of all time",
             "best film of all time", "greatest movie of all time", "greatest film of all time", "number one movie",
             "greatest movie ever", "greatest film ever"],
     "also": [["movie", "movies", "film", "films", "of all time", "ever"]],
     "not": ["kids", "family", "horror", "comedy", "animated", "disney", "tv", "show", "series", "2024", "2025", "2026",
             "this year", "last year"],
     "answers": ["The Shawshank Redemption has topped IMDb's user ratings for years, just ahead of The Godfather and "
                 "The Dark Knight, while critics' polls more often crown Citizen Kane or Vertigo."]},
    {"id": "ent.facts.highest_grossing_movie",
     "any": ["highest grossing", "top grossing", "biggest box office", "box office record*", "most successful movie",
             "most successful film", "grossed the most", "highest earning movie", "highest earning film",
             "earned the most at the box office"],
     "also": [["movie", "movies", "film", "films", "box office", "of all time"]],
     "not": ["this year", "last year", "weekend", "actor*", "actress*"],
     "answers": ["Avatar (2009) is the highest-grossing film of all time, with about $2.9 billion worldwide, ahead of "
                 "Avengers: Endgame, Avatar: The Way of Water and Titanic. Adjusted for inflation, Gone with the Wind "
                 "(1939) comes out on top."]},
    {"id": "ent.facts.best_selling_board_game",
     "any": ["most popular board game*", "best selling board game*", "most played board game*", "most sold board game*",
             "most famous board game*", "biggest board game*", "board game of all time", "board games of all time",
             "most popular game of all time"],
     "not": ["video", "console", "app"],
     "answers": ["Chess is the most played board game in history, and Monopoly is the best-selling commercial one, with "
                 "more than 275 million copies sold, ahead of Scrabble, Clue and Trivial Pursuit; Catan is the biggest "
                 "modern hit, with over 40 million sold."]},
    {"id": "ent.facts.awards_how",
     "any": _AWARD_NAMES,
     "also": [["decided", "chosen", "picked", "vote", "votes", "voted", "voting", "who decides", "how are", "how do",
               "how does", "judged", "work", "winners"]],
     "not": ["when", "what date", "who won", "who will win"],
     "answers": [_award(False)]},
    {"id": "ent.facts.awards_when",
     "any": _AWARD_NAMES,
     "also": [["when", "what date", "what time", "what day", "this year", "air", "on tv", "held", "where are",
               "where is"]],
     "not": ["who won", "won the most", "most grammys", "vote*", "decided", "chosen"],
     "answers": [_award(True)]},
    {"id": "ent.facts.film_festivals",
     "any": [n for names, _ in _FESTIVALS for n in names],
     "also": [["what is", "what s", "tell me about", "heard of", "where is", "when is", "what happens", "famous for",
               "known for", "about", "explain", "information"]],
     "not": ["ticket*", "pass", "passes", "attend", "first time", "expect", "wear", "pack", "bring"],
     "answers": [_festival]},
    {"id": "ent.facts.film_festival_first_time",
     "any": ["film festival*", "movie festival*", "sundance", "tribeca film festival", "tiff", "berlinale",
             "cannes film festival"],
     "also": [["first time", "expect", "tips", "what is it like", "never been", "what happens", "advice"]],
     "answers": ["At a film festival you see premieres months before they reach cinemas, often with the director and "
                 "cast doing a Q&A afterward. Plan your schedule early, since popular screenings sell out, get in line "
                 "30 minutes before, and leave time between films for lines and food."],
     "ask": "Which festival are you going to?"},
    {"id": "ent.facts.games_what_is",
     "any": _GAME_NAMES,
     "also": [_WHAT_IS],
     "not": ["year old", "years old", "kid", "kids", "son", "daughter", "safe", "appropriate", "okay for", "ok for",
             "age", "too young", "old enough", "addict*", "too much", "all day", "limit*"],
     "answers": [_game]},
    {"id": "ent.facts.halftime_show",
     "any": ["halftime show*", "half time show*", "halftime performer*", "halftime performance*"],
     "answers": ["The Super Bowl halftime show is a roughly 13-minute concert in the middle of the NFL's championship "
                 "game in February, one of the most-watched performances of the year, with recent headliners like "
                 "Usher, Kendrick Lamar and Bad Bunny. The NFL and Apple Music pick the star, and performers are paid "
                 "only union scale."]},
    {"id": "ent.facts.kpop_groups",
     "any": ["k pop", "kpop", "korean pop"],
     "also": [["group", "groups", "band", "bands", "idols", "popular", "famous", "biggest", "best", "who are"]],
     # How idols train and debut is music.genre.kpop_training.
     "not": ["right now", "lately", "these days", "this year", "currently", "train", "trained", "training",
             "trainee*", "audition*", "debut*"],
     "answers": ["The biggest K-pop groups are BTS, BLACKPINK, Stray Kids, TWICE, SEVENTEEN, aespa, ENHYPEN and NewJeans, "
                 "and BTS is the most successful of all, with several Billboard Hot 100 number ones. BLACKPINK is the "
                 "biggest girl group in the world."]},
]
