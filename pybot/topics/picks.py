"""Topics whose tip is a list of picks: films, shows, games and books.

modules/fallback.py skips these for a fact ask they have no fact slot for, unless the ask wants
a pick ("What's the best horror movie?", "the most popular board game"), and for a yes/no ask
their cells don't cover: a list of films is no answer to "Who directed Jurassic Park?" or "Is it
weird to go to the movies alone?". Removing every ent.* topic had made 11 val replies better,
and most of those were asks like these. Lists of places, dishes and apps stay out: "where" and
"what can I" asks want those picks, and adding 23 such topics made a val reply 0.7 worse with
none better. A topic can also set "picks": True itself."""

PICKS = {
    # Entertainment
    "ent.movies", "ent.tv", "ent.games", "ent.board_games", "ent.podcasts", "ent.horror", "ent.comedy",
    "ent.romance", "ent.family_movies", "ent.documentaries", "ent.scifi", "ent.action", "ent.anime",
    "ent.party_games", "ent.karaoke", "ent.streaming", "ent.something_fun", "ent.rainy_day",
    # Books
    "hobbies.reading",
}
