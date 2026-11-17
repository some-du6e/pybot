"""Where entertainment came from and how its roles work: the first video games and consoles, what a
director does, and whether the book beats the film. Asks about a person's own first game ("my first
console") are ent.games.first_game's; becoming a director is ent.insider.become_director's."""

_PAST = ["what was", "which was", "what is the first", "who invented", "who made the first", "who created",
         "invented", "invent", "invention", "history", "oldest", "ever made", "first ever", "ever created",
         "when was", "when did", "came out first", "come out", "began", "origin*", "how did"]

_SCREEN_OR_STAGE = ["film", "films", "movie", "movies", "cinema", "hollywood", "theater", "theatre", "play",
                    "plays", "stage", "musical", "musicals", "tv", "television", "series", "show", "shows",
                    "broadway", "opera"]

ENTRIES = [
    {"id": "ent.origins.first_video_game",
     "any": ["first video game*", "first computer game*", "first arcade game*", "first game console*",
             "first console*", "first home console*", "first gaming console*", "history of video games",
             "history of gaming", "video game history", "gaming history", "oldest video game*",
             "video games invented", "video games were invented", "invented video games",
             "invented the video game", "video games start", "video games began", "video games come from"],
     "also": [_PAST],
     "not": ["my first", "your first", "our first", "his first", "her first", "their first", "for my",
             "board game*", "card game*", "should i", "should we", "recommend*", "buy", "buying"],
     "answers": ["The first big video game hit was Pong, Atari's table tennis arcade game from 1972, the same "
                 "year the Magnavox Odyssey became the first home console. Earlier experiments came first: "
                 "Tennis for Two on a lab oscilloscope in 1958 and Spacewar! on a university computer in 1962. "
                 "Space Invaders (1978) and Pac-Man (1980) then made arcades a worldwide craze."],
     "ask": ""},
    {"id": "ent.origins.director_role",
     "any": ["what does a director", "what does the director", "what do directors", "what does a film director",
             "what does a movie director", "director do", "directors do", "director does", "role of a director", "role of the director",
             "job of a director", "job of the director", "director responsible for", "directors responsible for",
             "what is a director", "director actually do"],
     "also": [_SCREEN_OR_STAGE],
     "not": ["company", "companies", "board of directors", "business", "corporate", "managing director",
             "funeral", "school", "hr", "finance", "sales", "marketing", "art director", "creative director",
             "music director", "musical director", "casting director", "become", "becoming", "career",
             # a stage-only director: entertainment/scene_facts.py
             "theater director*", "theatre director*", "stage director*", "director of a play", "director of the play",
             "drama club", "community theater", "community theatre", "school play"],
     "answers": ["A director turns the script into the finished show: they decide how every scene looks and "
                 "plays, guide the actors' performances, and pick the camera shots with the cinematographer, "
                 "then shape the final cut with the editor. Producers handle the money, hiring and schedule; "
                 "the director owns the creative vision. In theater, the director casts, rehearses and stages "
                 "the play."],
     "ask": ""},
    {"id": "ent.origins.book_or_film",
     "any": ["book better", "books better", "better than the book*", "better than the novel*", "book or the movie*",
             "book or the film*", "books or the movies", "books or the films", "movie or the book*",
             "film or the book*", "movies or the books", "read the book first", "read the books first",
             "read the book before", "read the books before", "book before the movie", "book before the film",
             "books before the movies", "book first", "books first", "movie better", "movies better",
             "film better", "films better", "show better", "series better"],
     "also": [["book", "books", "novel", "novels", "read", "reading"],
              ["movie", "movies", "film", "films", "adaptation*", "show", "series", "tv"]],
     "not": ["textbook*", "workbook*", "facebook", "notebook*", "booking", "book a", "book tickets", "book my"],
     "answers": ["Most fans say the book, since a novel has room for characters' thoughts, side plots and "
                 "details that a two-hour film has to cut, while the film wins on spectacle, music and "
                 "performances. Reading first lets you picture the story your own way, then you can enjoy the "
                 "movie as a different take on it."],
     "ask": "Which story are you thinking of?"},
]
