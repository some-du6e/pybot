"""What order to watch a film series in, or where to start it: "What order should I watch the Marvel movies
in?", "I'm new to the MCU. Where should I start?", "In what order should I watch Star Wars?". Each row
needs its series named; the books are the reading entries' (pybot/knowledge/entertainment/reading.py)."""

_SERIES = [
    (("marvel", "mcu", "avengers"),
     "Release order is the easiest way into the MCU: start with Iron Man (2008), then The Incredible Hulk, Iron Man 2, "
     "Thor, Captain America: The First Avenger and The Avengers, and keep going through Infinity War and Endgame. For "
     "story order, begin with Captain America: The First Avenger and Captain Marvel; Disney+ lists both orders."),
    (("star wars",),
     "Most fans suggest release order: A New Hope, The Empire Strikes Back and Return of the Jedi, then the prequels "
     "(Episodes I to III) and the sequels (VII to IX), with Rogue One just before A New Hope. Story order starts with "
     "The Phantom Menace."),
    (("harry potter", "hogwarts", "wizarding world"),
     "Watch them in release order, which is also story order: Sorcerer's Stone, Chamber of Secrets, Prisoner of "
     "Azkaban, Goblet of Fire, Order of the Phoenix, Half-Blood Prince, then Deathly Hallows Parts 1 and 2. The "
     "Fantastic Beasts films are a prequel series to save for after."),
    (("lord of the rings", "the hobbit", "hobbit", "middle earth", "lotr"),
     "Start with The Lord of the Rings trilogy, in order: The Fellowship of the Ring, The Two Towers and The Return of "
     "the King, in the extended editions if you have time. The Hobbit trilogy is set 60 years earlier but works best "
     "watched after."),
    (("fast and furious", "fast furious", "fast and the furious", "fast saga"),
     "Release order is The Fast and the Furious, 2 Fast 2 Furious, Tokyo Drift, Fast & Furious, Fast Five, Fast & "
     "Furious 6, Furious 7, The Fate of the Furious, F9 and Fast X. For story order, watch Tokyo Drift after Fast & "
     "Furious 6."),
    (("jurassic",),
     "Watch them in release order: Jurassic Park (1993), The Lost World, Jurassic Park III, then Jurassic World, "
     "Fallen Kingdom, Dominion and Jurassic World Rebirth. The original Jurassic Park is the one everyone should see."),
    (("james bond", "bond movies", "bond films", "007"),
     "The Bond films mostly stand alone, so you can start anywhere: Goldfinger is the classic, and Casino Royale is the "
     "best modern entry point. The Daniel Craig films, Casino Royale, Quantum of Solace, Skyfall, Spectre and No Time "
     "to Die, tell one connected story, so watch those in order."),
    (("x men", "xmen"),
     "Release order works best: X-Men, X2, The Last Stand, then X-Men Origins: Wolverine, First Class, Days of Future "
     "Past, Apocalypse, Dark Phoenix, with Logan and the Deadpool films as standouts."),
    (("pirates of the caribbean",),
     "Watch in release order: The Curse of the Black Pearl, Dead Man's Chest, At World's End, On Stranger Tides and "
     "Dead Men Tell No Tales. The first three tell one complete story."),
    (("john wick",),
     "Watch them in order, since each picks up right after the last: John Wick, Chapter 2, Chapter 3: Parabellum and "
     "Chapter 4, then the spin-off Ballerina."),
    (("breaking bad", "better call saul", "el camino"),
     "Watch Breaking Bad first, then the movie El Camino, then Better Call Saul. Better Call Saul is mostly a prequel, "
     "but it's written for people who already know Saul, Mike and Gus, and its final season jumps past Breaking Bad's "
     "ending, so it lands far harder once you've seen the original."),
    (("mission impossible",),
     "Each Mission: Impossible film mostly stands alone, but the series gets more connected from Mission: Impossible "
     "III on; Ghost Protocol, Rogue Nation, Fallout, Dead Reckoning and The Final Reckoning are the best stretch."),
]


def _series(turn, ctx):
    from ..entertainment import _match_first
    return _match_first(turn, _SERIES)


ENTRIES = [
    {"id": "ent.watch_order.series",
     "any": ["what order", "which order", "right order", "best order", "correct order", "watch order", "viewing order",
             "order to watch", "order should i watch", "order do i watch", "order should we watch", "in order",
             "chronological order", "release order", "where should i start", "where do i start", "where to start",
             "which one first", "which should i watch first", "what to watch first", "start with", "the order of",
             "order of the movies", "order of the films", "before or after", "watch first"],
     "also": [[n for names, _ in _SERIES for n in names]],
     "not": ["book*", "novel*", "read", "reading", "game*", "lego", "toys", "comic*", "clean*", "order of the phoenix"],
     "weight": 0.05,
     "answers": [_series],
     "ask": ""},
]
