"""Aspects of film and TV topics beyond "what's popular": going to a film festival, how effects are made, what
a genre label means (noir, mockumentary), what review scores mean, binge-watching and sleep, saving money at
the cinema, spinoffs and gifts for a fan of a show. Lists of films and shows are movie_lists.py's and
picks.py's; these answer the question asked about the topic instead of handing over a list."""

_FILM_FEST = ["film festival", "film festivals", "film fest", "film fests", "sundance", "tiff", "tribeca",
              "berlinale", "telluride", "venice film festival", "toronto international film festival",
              "cannes film festival", "sxsw film"]
_MEANING = ["what is", "what are", "what does", "what makes", "what exactly", "mean", "means", "meaning",
            "definition", "define", "count as", "counts as", "considered", "difference", "different",
            "explain", "fit that genre", "actually", "exactly"]

ENTRIES = [
    {"id": "ent.film_tv.film_festival_tips",
     "any": _FILM_FEST,
     "also": [["tips", "tip", "advice", "first", "first time", "make the most", "nervous", "prepare", "plan",
               "expect", "etiquette", "how do i", "what should i", "survive", "get the most"]],
     "not": ["submit*", "submission*", "my film", "my short", "my movie"],
     "answers": ["Book your must-see screenings as soon as the schedule drops, since premieres and buzzy titles "
                 "sell out, then leave gaps for films people are raving about once you're there. Get to popular "
                 "screenings 30 to 45 minutes early, and stay for the Q&A, where the director and cast often "
                 "share the best stories. Pack snacks, water and a charger for long days of back-to-back films."],
     "ask": "Which festival are you going to?",
     "weight": 0.1},
    {"id": "ent.film_tv.film_festival_tickets",
     "any": _FILM_FEST + ["cannes"],
     "also": [["ticket", "tickets", "pass", "passes", "badge", "badges", "get in", "attend", "public", "anyone",
               "regular people", "how much", "cost", "price"]],
     "not": ["submit*", "submission*", "my film", "my short", "my movie"],
     "answers": ["Most film festivals, including Sundance, TIFF, Tribeca and SXSW, sell passes and single "
                 "tickets to the public online a few weeks before, usually around $15 to $35 a screening, and "
                 "rush lines sell any empty seats on the day. Cannes is the exception: its screenings are mostly "
                 "for industry and press badge holders, though anyone can watch the free outdoor beach "
                 "screenings."],
     "ask": "",
     "weight": 0.05},
    {"id": "ent.film_tv.submit_to_festival",
     "any": ["submit*", "submission*", "enter my film", "enter my short", "get my film into", "get my short into"],
     "also": [_FILM_FEST],
     "answers": ["Most festivals take submissions through FilmFreeway, with fees from about $10 to $100 a film "
                 "and early deadlines that are cheaper. Start with smaller regional and genre festivals, which "
                 "programme many more first-time filmmakers than Sundance or Cannes, read each one's rules on "
                 "premiere status and running time, and send a short, strong cut with clean sound and "
                 "subtitles if needed."],
     "ask": "Is it a short or a feature?"},

    # How films are made
    {"id": "ent.film_tv.jurassic_park_effects",
     "any": ["jurassic park", "jurassic world"],
     "also": [["dinosaur*", "effects", "cgi", "real", "realistic", "made", "make", "animatronic*", "look", "looks",
               "how did they", "special effects", "filmed", "created"]],
     "answers": ["It was a mix of both. Stan Winston's team built full-size animatronic dinosaurs, including a T. rex "
                 "weighing about 9,000 pounds, for close-ups like the rainy paddock attack and the sick Triceratops, "
                 "while Industrial Light & Magic's computer animation covered wide, fast shots like the Gallimimus "
                 "stampede. Having real creatures on set for the actors to react to is a big part of why it still "
                 "holds up."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.film_tv.special_effects",
     "any": ["special effects", "visual effects", "cgi", "vfx", "practical effects", "green screen", "green screens",
             "blue screen", "motion capture", "mo cap", "animatronic", "animatronics"],
     "also": [["how", "made", "make", "work", "works", "do they", "did they", "real", "realistic", "look", "looks",
               "created", "filmed", "done"]],
     "not": ["theater*", "theatre*", "stage", "broadway", "musical*", "my video*", "my youtube", "tiktok"],
     "answers": ["Most big films blend practical effects, like makeup, models, animatronics and real stunts, with "
                 "computer graphics added afterwards. Actors perform in front of green or blue screens or giant "
                 "LED walls, motion-capture suits record their movements for digital characters, and effects "
                 "studios such as ILM and Weta build, light and composite the creatures and worlds shot by shot. "
                 "Having something real on set is what sells the digital parts."],
     "ask": ""},

    # What genre labels mean
    {"id": "ent.film_tv.noir",
     "any": ["noir", "neo noir", "film noir", "noirs"],
     "not": ["pinot", "wine*", "grape*"],
     "answers": ["Film noir is the shadowy 1940s and 50s crime style of movies like The Maltese Falcon and "
                 "Double Indemnity: cynical detectives, femmes fatales, corruption and stark high-contrast "
                 "lighting. Neo-noir carries that into later films, often in color, with morally gray antiheroes, "
                 "crime plots, rain-slicked cities and a bleak tone; Chinatown, Blade Runner, Se7en and Drive "
                 "are classic examples."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.film_tv.mockumentary",
     "any": ["mockumentary", "mockumentaries", "mock documentary", "mock documentaries", "mockumentary style"],
     "answers": ["A mockumentary is a scripted comedy filmed as if it were a real documentary: shaky handheld cameras,"
                 " characters giving talking-head interviews and sneaking awkward looks at the lens. The Office, Parks"
                 " and Recreation, Modern Family and What We Do in the Shadows all use it, and This Is Spinal Tap made"
                 " it famous. A regular sitcom plays scenes as plain fiction, often in front of a live crowd or with "
                 "canned laughter, and the characters never acknowledge the camera."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.film_tv.thriller_vs_horror",
     "any": ["thriller", "thrillers"],
     "also": [["horror"], _MEANING],
     "answers": ["Horror aims to scare or disgust you, often with something monstrous or supernatural, while a "
                 "thriller aims to keep you tense and guessing, usually with a human threat, a mystery or a race "
                 "against time. Psychological thrillers like Gone Girl play with your nerves; horror films like "
                 "Hereditary or The Conjuring go for dread and fright, and plenty of films, like Get Out, sit on "
                 "the line."],
     "ask": ""},
    {"id": "ent.film_tv.slasher",
     "any": ["slasher", "slashers", "slasher movie*", "slasher film*"],
     "also": [_MEANING],
     "answers": ["A slasher is a horror film where a masked or mysterious killer stalks and picks off a group, "
                 "often teenagers, one by one, until a last survivor, the 'final girl', fights back. Halloween, "
                 "Friday the 13th, A Nightmare on Elm Street and Scream are the classics."],
     "ask": ""},
    {"id": "ent.film_tv.spaghetti_western",
     "any": ["spaghetti western*"],
     "answers": ["Spaghetti westerns are the cowboy films Italian directors made in the 1960s and 70s, mostly "
                 "shot in Spain, with grittier, more violent and morally murky heroes than Hollywood westerns. "
                 "Sergio Leone's Dollars trilogy with Clint Eastwood, ending in The Good, the Bad and the Ugly, "
                 "and Ennio Morricone's scores defined the style."],
     "ask": ""},
    {"id": "ent.film_tv.found_footage",
     "any": ["found footage"],
     "answers": ["Found footage films are shot as if they were real recordings the characters made, on "
                 "camcorders, phones or security cameras, then discovered later. The shaky first-person view "
                 "makes horror feel real; The Blair Witch Project, Paranormal Activity and Cloverfield are the "
                 "best-known examples."],
     "ask": ""},

    # Review scores
    {"id": "ent.film_tv.rotten_tomatoes",
     "any": ["rotten tomatoes", "tomatometer", "popcornmeter", "audience score", "critic score", "critics score",
             "certified fresh"],
     "not": ["garden*", "grow*", "plant*", "compost*", "recipe*", "sauce"],
     "answers": ["The Tomatometer shows what share of approved critics gave a film a positive review, so 90% means "
                 "nine in ten critics liked it, not that it earned 9 out of 10. The audience score, now called the "
                 "Popcornmeter, is the share of viewers who rated it at least 3.5 out of 5 stars. A big gap between "
                 "them usually means critics and fans wanted different things from the movie."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.film_tv.imdb_metacritic",
     "any": ["imdb", "metacritic", "letterboxd"],
     "also": [["rating", "ratings", "score", "scores", "rated", "mean", "means", "difference", "trust", "work",
               "works", "good", "reliable"]],
     "answers": ["IMDb shows the average of users' 1 to 10 votes, so 7 is generally well liked and 8 or more is "
                 "excellent. Metacritic averages critics' scores out of 100, giving more weight to well-known "
                 "critics, while Rotten Tomatoes only counts the share of critics who were positive at all, so a "
                 "film everyone found merely fine can still score 95% there."],
     "ask": ""},

    # Watching habits
    {"id": "ent.film_tv.binge_watching_sleep",
     "any": ["binge*"],
     "also": [["watch*", "show", "shows", "series", "season*", "episode*", "netflix", "tv", "streaming"],
              ["sleep*", "bed", "bedtime", "tired", "drained", "exhausted", "night", "late", "healthy",
               "unhealthy", "bad for", "habit*", "too much", "stop", "wrecking", "groggy"]],
     "not": ["eat*", "eating", "drink*", "alcohol", "snack*", "food", "purge"],
     "answers": ["An occasional binge is fine, but marathon sessions that run late cut into sleep and leave you "
                 "groggy, mostly because 'one more episode' keeps pushing bedtime back. Decide how many episodes "
                 "you'll watch before you start, turn off autoplay, and stop about an hour before bed so your "
                 "brain can wind down. Getting up to stretch between episodes helps you feel less drained."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.film_tv.cinema_save_money",
     "any": ["movie ticket*", "cinema ticket*", "film ticket*", "the movies", "movie theater", "movie theaters",
             "movie theatre", "cinema", "cinemas", "multiplex", "amc", "regal", "cinemark", "movies"],
     "also": [["save", "saving", "cheap", "cheaper", "pricey", "expensive", "discount*", "deal", "deals",
               "afford*", "budget", "money"]],
     "not": ["movies about", "movie about", "film about", "films about", "broadway", "musical*", "play", "plays", "west end", "opera", "ballet", "stock*", "shares",
             "streaming service*", "subscription*"],
     "answers": ["Go to a weekday matinee or your cinema's discount day, often Tuesday, when tickets can be close "
                 "to half price, and sign up for its free rewards program for member deals. In summer, chains "
                 "like Regal and Cinemark run cheap kids' movie series. Eat before you go or share one large "
                 "popcorn with free refills, since the snack counter is where the bill climbs."],
     "ask": "",
     "weight": 0.18},

    # Specific shows
    {"id": "ent.film_tv.better_call_saul",
     "any": ["better call saul"],
     "answers": ["Yes, Better Call Saul is well worth it, and many critics rate it as highly as Breaking Bad. It's "
                 "a slower, more character-driven prequel about how small-time lawyer Jimmy McGill turns into Saul "
                 "Goodman, with Bob Odenkirk superb in the lead and Mike and Gus back too. Give it a few episodes "
                 "to build; the later seasons are some of the best TV drama ever made."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.film_tv.friends_gift",
     "any": ["friends merchandise", "friends merch", "friends themed", "friends fan", "friends fans",
             "central perk", "obsessed with friends", "loves friends", "love friends", "friends lover",
             "friends gift*"],
     "answers": ["A Central Perk mug, the LEGO Ideas Central Perk set, the Friends trivia or Monopoly board game, or a"
                 " T-shirt with a famous line like 'We were on a break!' or 'Pivot!' are sure hits with fans. The "
                 "official Friends cookbook is fun too, and if you live near one, tickets to The Friends Experience "
                 "make a memorable present."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.film_tv.fan_gift",
     "any": ["merch", "merchandise", "fan gift*", "superfan", "super fan", "huge fan of the show",
             "obsessed with the show"],
     "also": [["gift", "gifts", "present", "presents", "birthday", "christmas"],
              ["show", "series", "movie", "film", "franchise", "sitcom", "anime", "obsessed", "fan", "fans", "loves",
               "love", "into", "favorite", "favourite"]],
     "not": ["band", "singer", "concert*", "team", "club"],
     "answers": ["Fans love gifts that nod to the show's in-jokes: a mug, T-shirt or poster with a famous quote, "
                 "the official LEGO set or Funko Pop if there is one, a trivia game or cookbook based on it, or "
                 "a studio tour or fan experience. Etsy is great for unique fan-made pieces you won't find in "
                 "stores."],
     "ask": "Which show are they into?"},
]
