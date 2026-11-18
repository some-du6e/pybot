"""Film and TV asks the lists and trend rows answer badly: what a director's cut is, why streaming seasons are
short and take years, superhero fatigue, slow-burn films, whether you need every Marvel film first, the best
Spider-Man film, and whether festivals show films before release."""

_SHOW = ["show", "shows", "series", "tv", "season", "seasons", "netflix", "streaming", "episodes", "stranger things",
         "severance", "the bear", "the last of us", "house of the dragon", "wednesday", "squid game"]

ENTRIES = [
    {"id": "ent.film_tv_more.directors_cut",
     "any": ["director's cut", "directors cut", "director cut", "extended cut", "extended edition*", "final cut",
             "theatrical cut", "snyder cut"],
     "not": ["hair*", "barber*", "salon*", "final cut pro", "editing software"],
     "weight": 0.1,
     "answers": ["A director's cut is a version of a film edited the way its director wanted, usually released after "
                 "a shorter or studio-changed theatrical cut, often with scenes restored or reordered. Famous ones "
                 "include Blade Runner: The Final Cut, Kingdom of Heaven's director's cut and Zack Snyder's Justice "
                 "League; extended editions, like The Lord of the Rings', mostly add scenes back."],
     "ask": ""},
    {"id": "ent.film_tv_more.short_seasons",
     "any": ["short", "shorter", "fewer episodes", "so few episodes", "8 episodes", "eight episodes", "6 episodes",
             "six episodes", "ten episodes", "10 episodes", "22 episodes", "24 episodes"],
     "also": [["season", "seasons"],
              ["episode", "episodes", "show", "shows", "series", "tv", "television", "netflix", "streaming", "sitcom*",
               "network*", "drama*"],
              ["why", "how come", "reason", "used to", "anymore", "nowadays", "these days", "now"]],
     "not": ["short film*", "shorts", "sport*", "football", "basketball", "baseball", "hockey", "soccer", "nfl",
             "nba", "growing season", "flu season", "allergy season", "days"],
     "weight": 0.15,
     "answers": ["Streaming made 8 to 10 episode seasons the norm. Each episode of a big show now costs far more, "
                 "often $10 million or more, stars and directors sign up for fewer months, and streaming services "
                 "don't need to fill a weekly schedule the way network TV did with its 22-episode seasons. Fewer "
                 "episodes also means less filler."],
     "ask": ""},
    {"id": "ent.film_tv_more.season_gaps",
     "any": ["between seasons", "between each season", "next season", "new season", "season 2", "season two",
             "season 3", "season three", "season 5", "season five"],
     "also": [["so long", "take so long", "takes so long", "taking so long", "years", "wait", "waiting", "long gap*",
               "gap", "gaps", "why", "how come"],
              _SHOW + ["show", "shows"]],
     "not": ["when does", "when is", "when will", "release date", "sport*", "football", "nfl", "nba",
             "fantasy football", "fantasy league*", "garden*"],
     "weight": 0.1,
     "answers": ["Big streaming shows now often take two to three years per season. Writing comes first, then months "
                 "of filming fitted around busy stars' schedules, then up to a year of visual effects and editing, "
                 "and the 2023 writers' and actors' strikes pushed many shows back further. Severance, for example, "
                 "waited three years between its first and second seasons."],
     "ask": ""},
    {"id": "ent.film_tv_more.superhero_fatigue",
     "any": ["superhero fatigue", "marvel fatigue", "tired of superhero*", "sick of superhero*", "superhero movies dying",
             "superhero movies dead", "marvel dying", "mcu dying", "superhero movies less popular",
             "superhero movies flop*", "marvel movies flop*", "superhero bubble"],
     "weight": 0.1,
     "answers": ["Somewhat. After Avengers: Endgame in 2019, many Marvel and DC films earned far less, and The Marvels "
                 "and The Flash flopped, as new films and Disney+ series piled up. But hits like Spider-Man: No Way "
                 "Home and Deadpool & Wolverine still made over a billion dollars, so audiences have become choosier "
                 "rather than giving up on superheroes."],
     "ask": ""},
    {"id": "ent.film_tv_more.slow_burn",
     "any": ["slow burn", "slow burns", "slow burning", "slow paced", "slow moving"],
     "also": [["movie*", "film*", "show*", "series", "thriller*", "horror*", "drama*", "book*", "story", "plot"]],
     "not": ["romance novel*", "relationship*", "dating", "candle*", "fire*", "wood*", "metabolism", "computer",
             "internet", "wifi"],
     "answers": ["A slow burn builds tension gradually instead of opening with big action: the first half sets up the "
                 "characters, mood and mystery, and the payoff hits late, which makes it feel earned. Good examples are "
                 "Zodiac, Prisoners, Hereditary, There Will Be Blood and The Silence of the Lambs, and on TV, "
                 "Better Call Saul and Severance."],
     "ask": ""},
    {"id": "ent.film_tv_more.marvel_homework",
     "any": ["every marvel", "all the marvel", "all marvel", "the other marvel", "previous marvel", "older marvel",
             "every mcu", "all the mcu", "seen the others", "seen the other ones", "seen the previous",
             "seen the earlier", "watch the others", "watch the other ones", "watch the previous", "watched the previous",
             "watch them all", "watched them all", "seen them all", "catch up on"],
     "also": [["marvel", "mcu", "avengers", "superhero*"],
              ["need", "have to", "must", "should i", "do i", "necessary", "before", "first", "make sense",
               "understand", "follow", "confus*", "lost"]],
     "weight": 0.1,
     "answers": ["No, most of these movies are made to work on their own: reading a quick recap or watching the "
                 "previous film in that hero's own series is usually enough. Background matters most for the big "
                 "team-ups, like Avengers: Infinity War and Endgame, and for the Disney+ series tie-ins, which a "
                 "two-minute recap video can cover."],
     "ask": ""},
    {"id": "ent.film_tv_more.best_spider_man",
     "any": ["spider man", "spiderman", "spider verse", "spiderverse"],
     "also": [["best", "favorite", "favourite", "top", "greatest", "rank*", "which", "worst"],
              ["movie", "movies", "film", "films", "one"]],
     "not": ["game", "games", "ps4", "ps5", "playstation", "comic*", "costume*", "toy*", "lego", "real spider*",
             "spider bite*", "actor", "actors", "order", "first"],
     "weight": 0.15,
     "answers": ["Spider-Man: Into the Spider-Verse usually tops the lists, an animated, Oscar-winning take with Miles "
                 "Morales, followed by Sam Raimi's Spider-Man 2 (2004) and Tom Holland's Spider-Man: No Way Home, "
                 "which brings all three live-action Spider-Men together. Across the Spider-Verse is a close "
                 "contender too."],
     "ask": ""},
    {"id": "ent.film_tv_more.festival_premieres",
     "any": ["before they are released", "before they come out", "before release", "before they hit theaters",
             "before it is released", "before it comes out", "before anyone else", "unreleased", "early screening*",
             "advance screening*"],
     "also": [["film festival*", "festivals", "festival", "sundance", "cannes", "tiff", "venice", "tribeca", "berlinale"]],
     "not": ["music festival*", "food festival*", "concert*", "album*", "lineup", "line up"],
     "answers": ["Yes, that's mostly what they show: festival films are usually premieres, often world premieres, "
                 "screened months before they reach theaters or streaming, and some never get a wide release at all. "
                 "Distributors watch them to decide what to buy, which is why big festivals like Sundance, Cannes "
                 "and Toronto shape the year's awards race."],
     "ask": ""},
]
