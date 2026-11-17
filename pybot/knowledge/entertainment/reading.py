"""Reading and listening: book clubs, books for reluctant readers and trips, series, the reading
habit, audiobooks, and podcasts to start with, for a commute and on history."""

_BOOK_CLUB = ["book club*", "book group*", "reading group*", "reading club*"]

ENTRIES = [
    {"id": "ent.reading.book_club_pick",
     "any": _BOOK_CLUB,
     "also": [["first book", "what book", "which book", "book to read", "books to read", "pick", "choose", "suggest*",
               "recommend*", "read first", "good book*", "what should we read", "what to read", "ideas"]],
     "answers": ["Pick something readable with plenty to argue about: The Midnight Library, Lessons in Chemistry, "
                 "Little Fires Everywhere, Where the Crawdads Sing, Educated or Project Hail Mary. Keep the first "
                 "pick under about 400 pages, and choose one that's out in paperback and easy to get from the "
                 "library."],
     "ask": "Does the group lean toward fiction or nonfiction?"},
    {"id": "ent.reading.book_club_run",
     "any": _BOOK_CLUB,
     "also": [["run", "running", "host", "hosting", "organize", "organise", "lead", "meeting*", "questions",
               "discussion*", "how do i", "set up", "start", "starting", "tips"]],
     "answers": ["Keep it simple: meet monthly, take turns hosting and picking the book, and open with an easy "
                 "question, like whether everyone enjoyed it, before digging into the characters and the ending. "
                 "Bring five or six discussion questions (many books have reader's guides online), and cap the group "
                 "at about 6 to 12 people so everyone gets to talk."]},
    {"id": "ent.reading.reluctant_reader",
     "any": ["do not read", "does not read", "not a reader", "not much of a reader", "hate reading",
             "hates reading", "reluctant reader*", "do not usually read", "does not usually read", "non reader*",
             "do not like reading", "does not like reading", "do not read much", "does not read much",
             "not into reading", "not a big reader"],
     "also": [["book", "books", "novel*", "something to read", "what to read", "recommend*", "suggest*", "read"]],
     "answers": ["Go short, fast and gripping: The Martian or Project Hail Mary by Andy Weir, The Hunger Games, Gone "
                 "Girl, Holes, or a short novel like Of Mice and Men. Graphic novels like Maus and audiobooks are "
                 "great ways in too, since the goal is a story you can't put down."],
     "ask": "What kind of movies or shows do they enjoy?"},
    {"id": "ent.reading.habit",
     "any": ["reading habit", "read more", "reading again", "back into reading", "into reading again",
             "habit of reading", "make time to read", "make time for reading", "read every day", "read daily",
             "read more books", "get into reading", "start reading again", "reading more"],
     "not": ["kid*", "child*", "son", "daughter", "toddler*", "student*", "class", "read more about", "read more on",
             "learn more"],
     "answers": ["Start with ten pages or ten minutes a day at a set time, like in bed or on your commute, and keep "
                 "your book where your phone usually sits. Read what you genuinely want to, not what you think you "
                 "should, give yourself permission to quit a dull book, and count audiobooks and library apps like "
                 "Libby too."],
     "ask": "What kinds of books have you enjoyed before?"},
    {"id": "ent.reading.page_turners",
     "any": ["page turner*", "beach read*", "vacation read*", "holiday read*", "book for my vacation",
             "book for vacation", "book for the beach", "read on vacation", "read on holiday", "read on the beach",
             "book for a flight", "read on the plane", "book for my trip", "airport book*", "book for the plane",
             "read on my trip", "book for my holiday", "books for my vacation", "books for vacation",
             "read by the pool", "read on a plane", "read on my flight", "book for my flight"],
     "weight": 0.2,
     "answers": ["Great page-turners for a trip are Gone Girl, The Silent Patient, Project Hail Mary, The Seven "
                 "Husbands of Evelyn Hugo, Where the Crawdads Sing, The Da Vinci Code and Big Little Lies. Thrillers "
                 "with short chapters are perfect for reading in bursts at the pool or on a flight."],
     "ask": "Do you like thrillers, romance or something funny?"},
    {"id": "ent.reading.book_series",
     "any": ["book series", "series of books", "series to read", "fantasy series", "new series to read",
             "book saga*", "books in a series", "long series", "series i can get into"],
     "not": ["tv series", "netflix", "show", "shows", "watch"],
     "weight": 0.2,
     "answers": ["Great series to get hooked on are Harry Potter, The Hunger Games, Percy Jackson, A Song of Ice and "
                 "Fire, Brandon Sanderson's Mistborn, The Expanse and Outlander, or Agatha Christie's Poirot "
                 "mysteries. For something newer, try Fourth Wing or Dungeon Crawler Carl."],
     "ask": "Do you like fantasy, mystery or sci-fi?"},
    {"id": "ent.reading.audiobooks_count",
     "any": ["audiobook*", "audio book*", "listening to books", "listening to a book"],
     "also": [["count as reading", "count", "counts", "same as reading", "as good as reading", "cheating",
               "real reading", "considered reading", "better than reading", "instead of reading", "versus reading",
               "vs reading", "or reading", "reading or listening", "worse than reading"]],
     "answers": ["Yes, for most books: studies find people understand and remember a story about as well by listening "
                 "as by reading. Print still has the edge for dense or technical material you need to reread, but "
                 "for novels, memoirs and history, an audiobook absolutely counts."]},
    # ---- podcasts to listen to (making one is pybot/knowledge/technology and devices) ----
    {"id": "ent.reading.podcast_start",
     "any": ["new to podcasts", "never listened to a podcast", "never listened to podcasts", "get into podcasts",
             "getting into podcasts", "start listening to podcasts", "into podcasts", "first podcast",
             "where to start with podcasts"],
     "not": ["start a podcast", "starting a podcast", "my own podcast", "my podcast", "record*", "microphone*",
             "mic", "equipment", "host a podcast", "launch"],
     "weight": 0.2,
     "answers": ["Pick a topic you already love and try its most popular show: The Daily for news, Stuff You Should "
                 "Know for curiosities, Radiolab for science, Serial for true crime or SmartLess for comedy. Use the "
                 "free Apple Podcasts or Spotify app, follow a few, and give each two or three episodes before "
                 "deciding."],
     "ask": "What topics do you enjoy?"},
    {"id": "ent.reading.podcasts_on_the_go",
     "any": ["podcast", "podcasts", "podcast to listen to", "podcasts to listen to", "new podcast*", "good podcast*",
             "podcast for", "podcasts for"],
     "also": [["commute", "commuting", "drive", "driving", "road trip", "car", "walk", "walks", "run", "running",
               "gym", "workout", "flight", "train", "chores", "long trip", "travel"]],
     "not": ["start a podcast", "starting a podcast", "my own podcast", "my podcast", "record*", "microphone*",
             "mic", "equipment", "host a podcast", "launch"],
     "weight": 0.2,
     "answers": ["For a commute or a long drive, story-driven shows keep you hooked: Serial or Crime Junkie for true "
                 "crime, Stuff You Should Know or Freakonomics Radio for curious facts, Dan Carlin's Hardcore "
                 "History for epic history, and SmartLess or Conan O'Brien Needs a Friend for laughs. Download "
                 "episodes before you go."],
     "ask": "Do you like true crime, comedy or learning something?"},
    {"id": "ent.reading.history_podcasts",
     "any": ["podcast", "podcasts"],
     "also": [["history", "historical"]],
     "not": ["start a podcast", "my own podcast", "my podcast"],
     "weight": 0.1,
     "answers": ["Top history podcasts are Dan Carlin's Hardcore History for epic deep dives, The Rest Is History for "
                 "lively chat about every era, Mike Duncan's Revolutions, the BBC's funny You're Dead to Me, and "
                 "Lore for dark folklore and strange true tales."]},
]
