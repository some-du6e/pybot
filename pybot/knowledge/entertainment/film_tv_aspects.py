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

# What a genre-label ask says besides the label, so the entry counts as matching the ask.
_ASK_WORDS = ["genre", "genres", "style", "styles", "mean", "means", "meaning", "what is", "what are", "what makes",
              "makes", "define*", "definition", "explain*", "film", "films", "movie", "movies", "show", "shows",
              "watch*", "recommend*", "best", "good", "start", "example*", "like", "classic*", "difference",
              "different", "count", "counts", "fit", "fits", "label", "term", "called", "call", "calling", "sitcom",
              "sitcoms", "comedy", "comedies", "series", "why", "how"]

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
     "weight": 0.2},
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
     "also": [_ASK_WORDS],
     "answers": ["Film noir is the shadowy 1940s and 50s crime style of movies like The Maltese Falcon and "
                 "Double Indemnity: cynical detectives, femmes fatales, corruption and stark high-contrast "
                 "lighting. Neo-noir carries that into later films, often in color, with morally gray antiheroes, "
                 "crime plots, rain-slicked cities and a bleak tone; Chinatown, Blade Runner, Se7en and Drive "
                 "are classic examples."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.film_tv.mockumentary",
     "any": ["mockumentary", "mockumentaries", "mock documentary", "mock documentaries", "mockumentary style"],
     "also": [_ASK_WORDS],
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
     # Any word of an ask about the scores, so the entry outranks a bare definition of "percentage".
     "also": [["mean", "means", "meaning", "percentage", "percent", "score", "scores", "number", "numbers",
               "rating", "ratings", "rate", "rated", "how", "what", "why", "work", "works", "difference",
               "different", "differ*", "critic*", "audience*", "fresh", "rotten", "splat", "trust", "reliable",
               "accurate", "believe", "imdb", "letterboxd", "metacritic", "vs", "versus", "gap"]],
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
             "movie theatre", "cinema", "cinemas", "multiplex", "amc", "regal", "cinemark", "movies", "movie night", "movie nights",
             "movie outing*", "night at the movies", "trip to the movies"],
     "also": [["save", "saving", "cheap", "cheaper", "pricey", "expensive", "discount*", "deal", "deals",
               "afford*", "budget", "money"]],
     "not": ["movies about", "movie about", "film about", "films about", "broadway", "musical*", "play", "plays", "west end", "opera", "ballet", "stock*", "shares",
             "streaming service*", "subscription*", "at home", "home theater*", "projector*",
             "backyard"],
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
     # A fan named in the context ("my teen is obsessed with Friends") is not a gift ask by itself.
     "also": [["gift*", "present", "presents", "birthday", "christmas", "holiday*", "stocking*", "secret santa",
               "merch*", "buy", "buying", "get her", "get him", "get them", "surprise", "souvenir*", "collectible*",
               "anniversary", "valentine*", "themed"]],
     "answers": ["A Central Perk mug, the LEGO Ideas Central Perk set, the Friends trivia or Monopoly board game, or a"
                 " T-shirt with a famous line like 'We were on a break!' or 'Pivot!' are sure hits with fans. The "
                 "official Friends cookbook is fun too, and if you live near one, tickets to The Friends Experience "
                 "make a memorable present."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.film_tv.fan_gift",
     "any": ["merch", "merchandise", "fan gift*", "superfan", "super fan", "huge fan of the show",
             "obsessed with the show", "star wars", "harry potter", "marvel", "lord of the rings", "stranger things",
             "game of thrones", "doctor who", "star trek", "the simpsons", "seinfeld", "gilmore girls",
             "grey's anatomy", "pokemon", "studio ghibli", "the mandalorian", "breaking bad", "ted lasso",
             "schitt's creek", "bluey", "loves the office", "love the office", "obsessed with the office",
             "fan of the office", "the office fan*", "dunder mifflin"],
     "also": [["gift", "gifts", "present", "presents", "birthday", "christmas"],
              ["show", "series", "movie", "film", "franchise", "sitcom", "anime", "obsessed", "fan", "fans", "loves",
               "love", "into", "favorite", "favourite"]],
     "not": ["band", "singer", "concert*", "team", "club"],
     "answers": ["Fans love gifts that nod to the show's in-jokes: a mug, T-shirt or poster with a famous quote, "
                 "the official LEGO set or Funko Pop if there is one, a trivia game or cookbook based on it, or "
                 "a studio tour or fan experience. Etsy is great for unique fan-made pieces you won't find in "
                 "stores."],
     "ask": "Which show are they into?"},
    # Screen asks beyond what to watch
    {"id": "ent.film_tv.post_credits",
     "any": ["post credit*", "post credits", "after credits", "after the credits", "end credit*", "mid credit*",
             "credits scene*", "credit scene*", "stinger", "stingers", "during the credits", "through the credits"],
     "not": ["credit card*", "credit score*", "tax credit*"],
     "answers": ["Post-credit scenes reward fans who stay and tease what's coming next. Marvel made them a habit "
                 "after Nick Fury's surprise appearance at the end of Iron Man in 2008 set up The Avengers: a "
                 "mid-credits scene usually pays off a joke or loose end, while the very last one hints at the "
                 "next film. MediaStinger tells you whether a movie has one before you go."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.film_tv.limited_series",
     "any": ["limited series", "miniseries", "mini series", "anthology series", "anthology show*",
             "anthology season*", "limited run series"],
     "answers": ["A limited series, or miniseries, tells one complete story in a set run of episodes, usually four "
                 "to ten, with no further seasons planned; Chernobyl, The Queen's Gambit and Baby Reindeer are "
                 "examples. An anthology series, like True Detective, Fargo or Black Mirror, tells a new story with "
                 "new characters each season or episode, so you can start anywhere."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.film_tv.show_cancelled",
     "any": ["cancel*", "canceled", "cancelled", "axed", "get the axe", "renew*", "picked up for"],
     "also": [["show", "shows", "series", "season", "seasons", "sitcom*", "netflix", "hbo", "hulu", "network*",
               "streamer*", "tv", "television"]],
     "not": ["subscription*", "membership*", "account", "free trial", "refund*", "billing", "charge*", "plan",
             "plans", "cancel netflix", "cancel my netflix", "cancel hulu", "cancel my hulu", "cancel disney",
             "cancel max", "cancel hbo", "order", "flight*", "wedding", "meeting*", "appointment*", "concert*",
             "gig*", "tour", "game", "match", "license", "passport"],
     "answers": ["Shows usually get cancelled because the audience isn't big enough for what they cost. Streamers "
                 "like Netflix look closely at how many people start a season and finish it within the first few "
                 "weeks, and every new season costs more as cast and crew pay rises, so a well-reviewed show with "
                 "modest viewing often loses out. Networks weigh ratings and ad money too, and fan campaigns have "
                 "rescued a few, like Brooklyn Nine-Nine and Lucifer."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.film_tv.avoid_spoilers",
     "any": ["spoiler*", "spoiled", "spoil it", "spoil the", "spoiling it", "spoiling the"],
     "also": [["avoid", "avoiding", "dodge", "stay away", "steer clear", "escape", "keep away", "block", "mute",
               "how do i", "how can i", "tips", "without", "behind", "catch up", "catching up", "ruin*"]],
     "not": ["food", "milk", "fruit", "meat", "leftover*", "fridge", "child", "kid", "kids", "grandkid*", "car",
             "cars", "dog", "dogs", "baby", "brat*"],
     "answers": ["Mute the show's title, the characters' names and its hashtags on X, Instagram, TikTok and Reddit, "
                 "and turn off entertainment news alerts until you catch up. Steer clear of YouTube's home page and "
                 "comment sections, the worst places for spoilers, ask friends to keep group chats clean, and try "
                 "to watch within a few days of each release, when staying in the dark is easiest."],
     "ask": "Which show are you catching up on?"},
    {"id": "ent.film_tv.long_movies",
     "any": ["so long", "too long", "longer", "long these days", "long nowadays", "three hours", "3 hours",
             "runtime*", "run time*", "running time*"],
     "also": [["movie", "movies", "film", "films", "blockbuster*", "marvel"], ["why", "how come", "reason",
                                                                              "reasons"]],
     "not": ["how long is", "how long does", "how long do", "how long will", "how long until", "how long before",
             "come out", "streaming", "line", "lines", "queue*", "wait*", "trailer*", "ads"],
     "answers": ["Big films have grown longer because studios want an event worth the ticket price, star "
                 "directors like Christopher Nolan and Martin Scorsese have the clout to keep long cuts, and "
                 "franchise films pack in more characters and setups for sequels; Oppenheimer runs three hours and "
                 "Killers of the Flower Moon nearly three and a half. The typical film is still around two hours, "
                 "though."],
     "ask": ""},
    {"id": "ent.film_tv.directors_cut",
     "any": ["director s cut", "directors cut", "director cut", "extended edition*", "extended cut*",
             "extended version*", "theatrical cut*", "theatrical version*", "snyder cut", "unrated cut",
             "unrated version*"],
     "answers": ["The theatrical cut is the version shown in cinemas, often trimmed for running time or at the "
                 "studio's request, while a director's cut or extended edition restores scenes the director "
                 "wanted, like Blade Runner's Final Cut or Kingdom of Heaven's much-praised director's cut. The "
                 "Lord of the Rings extended editions add about two hours across the trilogy and are worth it for "
                 "fans, but the theatrical versions are tighter for a first watch."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.film_tv.laugh_track",
     "any": ["laugh track*", "canned laugh*", "laughing track*", "fake laugh*", "laughter track*",
             "studio audience*"],
     "also": [["sitcom*", "show", "shows", "tv", "series", "comedy", "comedies", "friends", "big bang theory",
               "seinfeld", "office", "why", "real", "fake"]],
     "not": ["ticket*", "be in", "join", "attend", "audition*"],
     "answers": ["Laugh tracks began in the 1950s, when producers wanted TV comedies to feel like a night at the "
                 "theater and cue viewers at home to laugh, using sound engineer Charley Douglass's 'laff box'. "
                 "Many sitcoms, like Friends and The Big Bang Theory, were taped in front of a real studio audience, "
                 "with the laughter cleaned up afterwards, while single-camera comedies like The Office and Abbott "
                 "Elementary skip it."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.film_tv.criterion",
     "any": ["criterion collection", "criterion channel", "criterion edition*", "criterion release*",
             "criterion blu ray*", "criterion disc*", "criterion closet", "criterion sale"],
     "answers": ["The Criterion Collection releases important classic and art-house films, from Kurosawa and "
                 "Bergman to Wes Anderson, in carefully restored Blu-ray and 4K editions packed with commentaries, "
                 "essays and interviews. Its streaming service, the Criterion Channel, costs about $11 a month, "
                 "and Barnes & Noble's twice-yearly half-price sale is the classic time to buy the discs."],
     "ask": "",
     "weight": 0.1},
    # Starting or judging a particular series
    {"id": "ent.film_tv.doctor_who_start",
     "any": ["doctor who"],
     "also": [["start", "starting", "begin", "beginning", "where", "first", "new to", "get into", "getting into",
               "watch", "watching", "order", "jump in", "which series", "which season", "newcomer*", "beginner*"]],
     "answers": ["Start with the 2005 revival, Series 1 with Christopher Eccleston, which was made for newcomers and "
                 "explains everything you need. If you'd rather jump in later, Matt Smith's first episode, 'The "
                 "Eleventh Hour' (2010), is a fresh start too, and the standalone 'Blink' from Series 3 is a great "
                 "taster. The classic 1963 to 1989 episodes can wait until you're hooked."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.film_tv.got_final_season",
     "any": ["game of thrones"],
     "also": [["season 8", "eighth season", "final season", "last season", "ending", "finale", "the end"],
              ["hate*", "hated", "disappoint*", "bad", "ruin*", "worst", "why", "so much", "upset", "angry", "mad",
               "criticized", "backlash"]],
     "not": ["house of the dragon"],
     "answers": ["Fans felt the final season rushed everything: it had only six episodes to wrap up stories that "
                 "needed far more time, after the show had run past George R. R. Martin's books. Big turns, like "
                 "Daenerys burning King's Landing and Bran becoming king, felt unearned without the slow build "
                 "earlier seasons gave, and a fan petition to remake the season got over a million signatures."],
     "ask": "",
     "weight": 0.2},
    # Labels and staying power
    {"id": "ent.film_tv.cult_classic",
     "any": ["cult classic*", "cult film*", "cult movie*", "cult following", "cult hit*", "cult favorite*",
             "cult favourite*", "cult show*", "cult tv"],
     "also": [_ASK_WORDS + ["become", "becomes", "became", "turn into", "turns into", "get", "gets", "end up"]],
     "answers": ["A cult classic is a film or show that often flopped or was ignored at first but won a small, "
                 "devoted following that rewatches, quotes and celebrates it for years, sometimes because it's so "
                 "strange, or so bad, that it's fun. The Rocky Horror Picture Show, The Big Lebowski, Donnie Darko "
                 "and The Room are famous examples, kept alive by midnight screenings and fan events."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.film_tv.sitcom_staying_power",
     "any": ["is friends", "friends still", "friends so", "obsessed with friends", "love friends", "loves friends",
             "watch friends", "watching friends", "watches friends", "watched friends", "rewatch friends",
             "rewatching friends", "rewatches friends", "binge friends", "binges friends", "binging friends",
             "bingeing friends", "into friends", "fan of friends", "the show friends", "friends reruns",
             "friends episode*", "friends was", "friends has", "the office", "seinfeld", "the simpsons", "parks and rec*", "brooklyn nine nine",
             "how i met your mother", "big bang theory", "gilmore girls", "sitcom", "sitcoms", "old show*",
             "old sitcom*", "comfort show*", "comfort tv", "comfort watch*"],
     "also": [["still popular", "so popular", "still so popular", "so loved", "still loved", "still love",
               "still watch*", "rewatch*", "re watch*", "over and over", "again and again", "never get old",
               "never gets old", "hold up", "holds up", "aged well", "still relevant", "stand the test of time",
               "decades later", "years later", "comfort", "why do people love", "why does everyone love",
               "why is everyone obsessed", "why are people obsessed", "so obsessed"]],
     "not": ["recommend*", "suggest*", "like the office", "like friends", "similar", "shows like", "cast",
             "where can i", "where to", "stream*", "netflix", "max", "peacock", "office chair*", "office space*",
             "work", "job", "coworker*", "boss"],
     "answers": ["Shows like Friends and The Office stay popular because they're comfort TV: likable characters "
                 "you feel you know, quick jokes and short, low-stakes episodes you can drop into anywhere, even "
                 "half-watching. Streaming put every episode in front of a new generation, and their themes, like "
                 "finding your people in your twenties or getting through a dull job with friends, haven't aged."],
     "ask": "",
     "weight": 0.15},
]
