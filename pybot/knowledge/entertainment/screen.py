"""Screen: film and game ratings, running times, awards, how films get made, what to watch for a
mood or a person, reality TV, live TV without cable, record-holding shows, and celebrities."""

import re

# Watching, not the watch on your wrist ("a good watch for my teenage son"): bare "watch" is never enough.
_WATCH = ["movie", "movies", "film", "films", "to watch", "watch together", "something to watch", "tv show*",
          "a show", "series", "netflix", "binge", "should i watch", "should we watch", "can i watch", "can we watch",
          "could i watch", "could we watch"]

# "What does PG-13 mean?": lead with the rating asked about, then the whole scale.
_RATINGS = [
    (re.compile(r"\bnc 17\b"), "NC-17 means no one 17 or under is admitted, for adult content"),
    (re.compile(r"\bpg 13\b|\bpg13\b"), "PG-13 means some material may be inappropriate for children under 13, like "
                                        "action violence, brief strong language or mild sexual content; it's a "
                                        "warning to parents, not a ban"),
    (re.compile(r"\b(?:rated r|r rated|r rating|an r|rating of r|r movie|r movies)\b"),
     "R means restricted: anyone under 17 needs a parent or adult guardian with them, because of strong language, "
     "violence, sex or drug use"),
    (re.compile(r"\bpg\b(?! 13)"),
     "PG means parental guidance suggested: some material may not suit young children, but anyone can go in"),
    (re.compile(r"\b(?:rated g|g rated|g rating|a g rating)\b"), "G means general audiences: suitable for all ages"),
]


def _rating(turn, ctx):
    text = turn.text
    for rx, line in _RATINGS:
        if rx.search(text):
            return (line + ". The full US scale runs G, PG, PG-13, R and NC-17, and Common Sense Media lists "
                    "exactly what's in each film.")
    return ("US movie ratings run G (all ages), PG (parental guidance suggested), PG-13 (some material may be "
            "unsuitable under 13), R (under 17 needs a parent or guardian) and NC-17 (adults only). Common Sense "
            "Media lists exactly what's in each film.")


def _producer(turn, ctx):
    words = turn.wordset
    if words & {"music", "song", "songs", "record", "album", "albums", "beat", "beats", "track", "tracks", "rapper",
                "singer", "band"}:
        return ("A music producer shapes how a record sounds: they help arrange the song, coach the artist's "
                "performance, choose the sounds and beats, and oversee recording and mixing, a bit like a film "
                "director for music.")
    return ("A film producer runs the project from start to finish: they find the story, raise the money, hire the "
            "director and key crew, keep the shoot on schedule and budget, and oversee editing, marketing and "
            "release. The director makes the creative calls; the producer makes sure the film gets made.")


def _creator_pay(turn, ctx):
    if turn.wordset & {"influencer", "influencers", "instagram", "tiktok", "tiktokers", "instagrammers"}:
        return ("Influencers earn mostly from brand deals, where companies pay for sponsored posts, plus affiliate "
                "links that pay a cut of each sale, creator funds and bonuses from TikTok or Instagram, and their "
                "own products. Rates grow with followers and engagement, from about $100 a post for small accounts "
                "to thousands for big ones.")
    return ("YouTubers earn from ads through the YouTube Partner Program, which opens at 1,000 subscribers and "
            "4,000 watch hours in a year and usually pays a few dollars per thousand views. Most full-time creators "
            "make more from brand sponsorships, plus memberships, Super Chats, merch and affiliate links.")


# Streaming services the message names, in the order a reader would list them, with what each is for.
_SERVICES = [
    ("netflix", ("netflix",), "Netflix has the biggest library and the most originals, like Stranger Things and "
                              "Squid Game"),
    ("disney", ("disney plus", "disney"), "Disney+ has Disney, Pixar, Marvel, Star Wars and National Geographic in "
                                          "one place"),
    ("hulu", ("hulu",), "Hulu has network shows the day after they air plus FX series like The Bear and Shogun"),
    ("max", ("hbo max", "hbo"), "HBO Max has HBO's prestige series like The Last of Us and The White Lotus, plus "
                                "Warner Bros. films and a classic movie collection"),
    ("prime", ("prime video", "amazon prime", "prime"), "Prime Video comes with Amazon Prime and has The Boys, "
                                                        "Reacher and lots of films to rent"),
    ("apple", ("apple tv",), "Apple TV+ is small but strong, with Severance, Ted Lasso and Slow Horses"),
    ("paramount", ("paramount plus", "paramount"), "Paramount+ has CBS shows, Star Trek and the Yellowstone "
                                                   "spin-offs"),
    ("peacock", ("peacock",), "Peacock has NBC shows like The Office, Bravo reality TV and live Premier League "
                              "soccer"),
    ("crunchyroll", ("crunchyroll",), "Crunchyroll has the biggest anime library"),
]


def _streaming(turn, ctx):
    padded = turn.padded
    named = []
    for key, names, blurb in _SERVICES:
        at = min((padded.find(" " + n + " ") for n in names if (" " + n + " ") in padded), default=-1)
        if at >= 0:
            named.append((at, blurb))
    named.sort()
    blurbs = [b for _, b in named][:3]
    words = turn.wordset
    if words & {"family", "families", "kids", "kid", "children", "child", "toddler", "toddlers"}:
        verdict = "For a family, Disney+ is usually the better pick."
    elif words & {"old", "older", "classic", "classics"}:
        verdict = "For older films, HBO Max and its classic movie collection is the best pick."
    elif words & {"anime"}:
        verdict = "For anime, Crunchyroll wins easily."
    elif len(blurbs) == 1:
        verdict = "It's worth keeping if you watch it every week; otherwise subscribe for a month, binge what you want and rotate."
    else:
        verdict = "If you keep just one, Netflix has the widest mix, and you can rotate the others month to month."
    if not blurbs:
        return verdict
    body = blurbs[0] if len(blurbs) == 1 else ", ".join(blurbs[:-1]) + ", while " + blurbs[-1]
    if "difference" in words or "differences" in words:
        return body + ". " + verdict
    return verdict + " " + body + "."

# Monthly US prices as of 2025, rounded: "How much does Disney Plus cost?"
_PRICES = [
    (("netflix",), "Netflix's US plans run about $8 a month with ads, $18 for Standard and $25 for Premium with 4K."),
    (("disney plus", "disney"), "Disney+ costs about $12 a month with ads or $19 without in the US, and the Disney+, "
                                "Hulu and HBO Max bundle saves a lot if you want more than one."),
    (("hulu",), "Hulu costs about $12 a month with ads or $19 without, and Hulu + Live TV is around $90."),
    (("hbo max", "hbo"), "HBO Max costs about $11 a month with ads, $18.50 for Standard and $23 for Premium with 4K."),
    (("prime video", "amazon prime"), "Prime Video comes with Amazon Prime ($15 a month or $139 a year) or costs $9 a "
                                      "month on its own, with ads unless you pay $3 more."),
    (("apple tv",), "Apple TV+ costs about $13 a month, and it's included in the Apple One bundle."),
    (("paramount plus", "paramount"), "Paramount+ costs about $8 a month with ads or $13 for Premium."),
    (("peacock",), "Peacock costs about $11 a month with ads or $17 for Premium Plus."),
    (("spotify",), "Spotify Premium costs about $12 a month for one person in the US, with cheaper Student plans and "
                   "Duo and Family plans for sharing."),
    (("youtube premium",), "YouTube Premium costs about $14 a month, with ad-free videos, downloads and YouTube Music."),
    (("youtube tv",), "YouTube TV costs about $83 a month for 100-plus live channels, including local ones."),
]


def _price(turn, ctx):
    from . import _match_first
    return _match_first(turn, _PRICES) + " Prices change every year or so, so the sign-up page shows the current ones."



ENTRIES = [
    # ---- ratings and running times ----
    {"id": "ent.screen.movie_ratings",
     "any": ["pg 13", "pg13", "rated r", "r rated", "r rating", "rated pg", "pg rated", "pg rating", "nc 17", "pg",
             "rated g", "g rated", "movie rating*", "film rating*", "mpa rating*", "mpaa", "movie ratings"],
     "not": ["game*", "esrb", "pegi", "imdb", "rotten tomatoes", "stars out of"],
     "answers": [_rating]},
    {"id": "ent.screen.game_ratings",
     "any": ["esrb", "pegi", "rated m", "m rated", "rated t", "rated e", "e10", "game rating*", "mature rating",
             "rated mature", "age rating*"],
     "also": [["game", "games", "gaming", "video game*", "esrb", "pegi", "xbox", "playstation", "nintendo",
               "switch", "app", "apps"]],
     "answers": ["Game ratings in the US come from the ESRB: E (everyone), E10+ (10 and up), T (teen, 13+) and M "
                 "(mature, 17+), with AO for adults only. Europe's PEGI uses ages 3, 7, 12, 16 and 18, and the box "
                 "or store page lists why, like violence, language or in-game purchases."]},
    {"id": "ent.screen.movie_length",
     "any": ["average movie*", "average film*", "typical movie*", "typical film*", "most movies", "movies usually",
             "movie usually", "movies last", "movie last", "movie length*", "length of a movie", "how long are movies",
             "how long is a movie", "feature film*", "how long do movies", "how long does a movie last",
             "length of a film", "how long are films", "how long is a film"],
     "also": [["how long", "length", "minutes", "hours", "runtime", "run time", "last", "lasts"]],
     "not": ["make", "making", "made", "shoot", "film a", "theater*", "theatre*", "in theaters", "streaming"],
     "answers": ["Most feature films run 90 minutes to two hours, and big studio releases now average close to two "
                 "hours. Comedies and animated films tend to be shorter, about 90 minutes, while epics like "
                 "Oppenheimer or Avengers: Endgame run three hours; at the cinema, add 15 to 20 minutes of "
                 "trailers."]},
    {"id": "ent.screen.make_a_movie_time",
     "any": ["make a movie", "make a film", "making a movie", "making a film", "film a movie", "shoot a movie",
             "make movies", "make films", "movie to be made", "film to be made", "produce a movie"],
     "also": [["how long", "years", "months", "time"]],
     "answers": ["A big Hollywood film usually takes two to three years from script to screen: months of development "
                 "and planning, about two to four months of shooting, then six months to a year of editing, music "
                 "and visual effects. Animated films often take four years or more."]},
    {"id": "ent.screen.movie_budget",
     "any": ["cost", "costs", "budget*", "expensive", "so much money"],
     "also": [["movie", "movies", "film", "films", "blockbuster*"],
              ["make", "making", "made", "produce*", "production", "to film", "shoot*", "why"]],
     "not": ["ticket*", "popcorn", "snack*", "streaming", "subscription*", "netflix", "rent", "buy", "date",
             "go to the movies", "cinema"],
     "answers": ["A big studio film often costs $150 to $250 million to make, and most of it goes on star salaries, "
                 "hundreds of crew working for months, sets, locations and visual effects, which can run to tens of "
                 "millions alone. Marketing often adds as much again, while small independent films are made for "
                 "under $1 million."]},
    # ---- awards ----
    {"id": "ent.screen.oscars_when",
     "any": ["oscars", "oscar", "academy awards", "academy award"],
     "also": [["when", "what date", "what time", "what day", "this year", "air", "on tv", "where are", "where is",
               "held"]],
     "not": ["who won", "won the most", "most oscars", "vote*", "decided", "chosen", "how are"],
     "answers": ["The Oscars are held every year in late February or March at the Dolby Theatre in Los Angeles and "
                 "air live on ABC in the US, with nominations announced in January. The Academy's website lists "
                 "this year's exact date and host."]},
    {"id": "ent.screen.oscars_how",
     "any": ["oscars", "oscar", "academy awards", "academy award"],
     "also": [["decided", "chosen", "picked", "vote", "votes", "voted", "voting", "who decides", "how do they", "how are",
               "how does", "judged", "how do the", "work"]],
     "answers": ["Oscar winners are voted on by the roughly 10,000 members of the Academy of Motion Picture Arts and "
                 "Sciences, who all work in film. Each branch nominates in its own field, so actors nominate actors "
                 "and directors nominate directors, then all members vote for the winners, with Best Picture "
                 "decided by ranked-choice ballot."]},
    {"id": "ent.screen.most_oscars",
     "any": ["most oscars", "most academy awards", "won the most", "most awards"],
     "also": [["oscar*", "academy award*", "movie*", "film*", "actor*", "actress*"]],
     "answers": ["Three films share the record of 11 Oscars: Ben-Hur (1959), Titanic (1997) and The Lord of the "
                 "Rings: The Return of the King (2003). Katharine Hepburn has the most acting wins, four, and Walt "
                 "Disney won 22, more than anyone."]},
    {"id": "ent.screen.globes_vs_oscars",
     "any": ["golden globe*"],
     "also": [["oscar*", "academy award*", "difference", "versus", "vs", "compare*", "same"]],
     "answers": ["The Oscars are voted on by about 10,000 film professionals in the Academy and cover films only, "
                 "while the Golden Globes are voted on by a few hundred entertainment journalists and honor both "
                 "film and TV, with separate drama and comedy or musical categories. The Globes come first, in "
                 "January, and are watched as an Oscar preview."]},
    # ---- how film and TV get made ----
    {"id": "ent.screen.movie_extra",
     "any": ["movie extra*", "film extra*", "background actor*", "background extra*", "extra in a movie",
             "extra in a film", "be an extra in", "become an extra", "becoming an extra", "work as an extra",
             "extras casting", "background acting", "extra in a tv show", "extras in movies"],
     "answers": ["Sign up with background casting agencies in a city where productions shoot, like Central Casting "
                 "in Los Angeles, New York and Atlanta, and follow casting calls on Backstage or local Facebook "
                 "groups. You'll need a few recent photos, your measurements and flexible days, and expect long "
                 "12-hour shoots for a modest day rate."]},
    {"id": "ent.screen.producer",
     "any": ["producer", "producers", "film producer*", "movie producer*", "music producer*", "executive producer*",
             "record producer*"],
     "also": [["movie*", "film*", "tv", "show*", "hollywood", "music", "record*", "album*", "song*", "studio*",
               "director*", "series"]],
     # A stage producer is scene_facts.theater_producer's.
     "not": ["food chain*", "food web*", "consumer*", "photosynthe*", "ecosystem*", "decomposer*", "theater*",
             "theatre*", "broadway", "west end", "a musical", "the musical", "musicals", "stage show*", "play", "plays"],
     "weight": 0.2,
     "answers": [_producer]},
    # ---- what to watch for a mood or a person ----
    {"id": "ent.screen.feel_good",
     "any": ["feel good", "feelgood", "cheer me up", "cheer up", "uplifting", "comfort movie*", "comfort film*",
             "comfort show*", "happy movie*", "heartwarming", "lift my mood", "lift my spirits", "pick me up",
             "wholesome", "feeling down", "feeling sad", "feeling low", "bad day"],
     "also": [_WATCH],
     "not": ["cry", "make me cry", "sad movie*", "tearjerker*", "game*", "song*", "music"],
     "weight": 0.08,  # over the plain film list (examples, 0.60)
     "answers": ["Try Paddington 2, The Princess Bride, Little Miss Sunshine, School of Rock, Mamma Mia!, The "
                 "Intouchables or Chef: warm, funny and impossible to watch without smiling. For a series, Ted Lasso "
                 "and Schitt's Creek are pure comfort."]},
    {"id": "ent.screen.sad_movies",
     "any": ["make me cry", "tearjerker*", "tear jerker*", "sad movie*", "sad film*", "emotional movie*",
             "emotional film*", "good cry", "make you cry", "heartbreaking", "cry to", "a cry", "sad show*"],
     "also": [_WATCH + ["something"]],
     "not": ["why do i", "why do people", "baby", "toddler"],
     "answers": ["For a good cry, try Up (the first ten minutes alone), Coco, The Notebook, The Green Mile, Marley & "
                 "Me, Hachi: A Dog's Tale or Les Misérables. Coco and Up get adults the hardest, and Hachi and Marley "
                 "& Me will flatten any dog lover."]},
    {"id": "ent.screen.with_parents",
     "any": ["with my parents", "with my mom", "with my dad", "with my grandparents", "with my in laws",
             "with my mum", "with my grandma", "with my grandpa", "with my grandmother", "with my grandfather",
             "with older relatives", "with my mother", "with my father", "with my nan"],
     "also": [_WATCH],
     "answers": ["Pick something everyone enjoys without awkward scenes: The Intouchables, Hidden Figures, The "
                 "Princess Bride, Back to the Future, Paddington 2, Knives Out or Top Gun: Maverick. Classics they "
                 "loved when they were young, like Casablanca or The Sound of Music, go down well too."]},
    {"id": "ent.screen.with_teens",
     "any": ["teen", "teens", "teenager*", "teenage", "13 year old", "14 year old", "15 year old", "16 year old",
             "high schooler*", "tween*"],
     "also": [["tv show*", "shows", "series", "tv", "movie", "movies", "film", "films", "to watch", "watch together",
               "watch with"],
              ["good", "recommend*", "suggest*", "what should", "something", "ideas", "enjoy", "best", "fun"]],
     "not": ["screen time", "too much", "addict*", "limit*", "social media", "phone*", "game*", "talk to", "rules",
             "ban", "allowed", "let my", "should i let"],
     "answers": ["Shows teens and parents both enjoy include Stranger Things, Wednesday, The Good Place, Brooklyn "
                 "Nine-Nine, Avatar: The Last Airbender and The Mandalorian; for movies, try the Spider-Verse films, "
                 "School of Rock or Back to the Future. Common Sense Media lists the content of each by age."]},
    {"id": "ent.screen.sleepover",
     "any": ["sleepover*", "slumber party", "sleep over", "pajama party", "pyjama party"],
     "also": [_WATCH],
     "answers": ["Sleepover classics are Mean Girls, Clueless, The Parent Trap, Freaky Friday, Pitch Perfect, Legally "
                 "Blonde and High School Musical, or a gentle scary pick like Coraline or Goosebumps for younger "
                 "kids. Add popcorn, face masks and a blanket fort."],
     "ask": "How old are the kids?"},
    {"id": "ent.screen.cozy_watch",
     "any": ["rainy", "rainy day", "rainy afternoon", "rainy night", "rainy weekend", "cozy night", "cosy night",
             "cozy evening", "lazy sunday", "lazy day", "snow day", "snowed in", "sick day", "stay in tonight",
             "night in"],
     "also": [_WATCH + ["shows"]],
     "not": ["kids", "children", "toddler*", "date"],
     "answers": ["Go for something cozy and long: a comfort series like Harry Potter or The Lord of the Rings, a "
                 "feel-good pick like Paddington 2 or The Princess Bride, or a twisty whodunit like Knives Out. For "
                 "a show, Gilmore Girls or The Great British Bake Off pairs perfectly with tea and a blanket."]},
    {"id": "ent.screen.movie_marathon",
     "any": ["movie marathon*", "film marathon*", "marathon of movies", "movie binge", "binge movies",
             "back to back movies"],
     "answers": ["Three films is the sweet spot for a day, about six hours with breaks, and a trilogy like Back to "
                 "the Future or Toy Story gives it a theme. Take a 15-minute break between films, have a real meal "
                 "in the middle, and set up blankets and snacks before you start."],
     "ask": "Are you thinking of a theme or a series?"},
    # ---- streaming services ----
    {"id": "ent.screen.streaming_compare",
     "any": ["netflix", "hulu", "disney plus", "hbo max", "hbo", "prime video", "amazon prime", "apple tv",
             "paramount plus", "paramount", "peacock", "crunchyroll", "disney"],
     "also": [["or", "vs", "versus", "difference", "better", "compare", "comparison", "which", "worth", "should i get",
               "between", "cheaper", "best for"],
              ["netflix", "hulu", "hbo", "prime video", "apple tv", "paramount", "peacock", "crunchyroll",
               "streaming", "streamer*", "subscription*"]],
     "not": ["show on", "shows on", "movie on", "movies on", "watch on", "series on", "world", "land", "disneyland",
             "cruise*", "park*", "resort*", "universal studios", "stock*", "shares", "password*", "account sharing"],
     "answers": [_streaming]},
    {"id": "ent.screen.streaming_prices",
     "any": ["netflix", "hulu", "disney plus", "hbo max", "prime video", "apple tv", "paramount plus", "peacock",
             "spotify", "youtube premium", "youtube tv", "disney"],
     "also": [["how much", "cost", "costs", "price", "prices", "per month", "a month", "monthly", "subscription cost",
               "pricing", "expensive", "fee"]],
     "not": ["world", "land", "disneyland", "cruise*", "park*", "resort*", "stock*", "shares", "make money", "ticket*",
             "or", "vs", "versus", "better", "worth"],
     "answers": [_price]},
    {"id": "ent.screen.movies_at_home",
     "any": ["watch movies at home", "watch a movie at home", "home theater", "home theatre", "home cinema",
             "movies at home", "watch films at home", "movie night at home", "movie nights at home", "cinema at home",
             "cinema experience at home", "like a real cinema", "like a real movie theater", "home movie night*"],
     "not": ["snack*", "food", "popcorn", "eat", "kids", "family", "date", "what movie", "which movie", "recommend*",
             "streaming service*", "which service", "which app", "subscription*", "netflix", "hulu", "disney"],
     "answers": ["For a great movie night at home, watch in 4K on a decent TV or projector, add a soundbar for far "
                 "better sound than the TV's speakers, dim the lights and turn off motion smoothing for a cinema "
                 "look. Rent new releases on Apple TV, Prime Video or Google TV, and JustWatch shows which service "
                 "has a film."]},
    {"id": "ent.screen.date_night_movie",
     "any": ["date night", "first date", "date", "romantic evening", "romantic night", "valentine*", "anniversary",
             "with my boyfriend", "with my girlfriend", "with my partner", "with my wife", "with my husband",
             "for a couple", "couples"],
     "also": [["movie", "movies", "film", "films", "to watch", "something to watch", "watch together"]],
     "not": ["sleepover*", "kids", "release date", "come out", "came out", "what date", "up to date", "date of",
             "dates", "dated", "cook*", "dinner", "recipe*"],
     "answers": ["For a date night in, pick something fun that's easy to talk about after: About Time, Crazy, Stupid, "
                 "Love, La La Land, The Princess Bride, 10 Things I Hate About You or Knives Out. Save three-hour epics "
                 "and anything too gory for another night."]},
    # ---- TV ----
    {"id": "ent.screen.reality_tv",
     "any": ["reality tv", "reality show*", "reality television", "reality series", "reality program*",
             "reality competition*", "dating show*"],
     "not": ["virtual reality", "augmented reality"],
     "weight": 0.2,
     "answers": ["Popular reality shows include The Traitors, Love Island, Survivor, The Great British Bake Off, "
                 "RuPaul's Drag Race, Love Is Blind, Selling Sunset and The Real Housewives. The Traitors and Love "
                 "Island are the buzziest lately, while Survivor and Bake Off are long-running favorites."],
     "ask": "Do you like competitions or more drama?"},
    {"id": "ent.screen.live_tv_no_cable",
     "any": ["without cable", "cut the cord", "cord cutting", "cord cutter*", "no cable", "instead of cable",
             "cancel cable", "cancel my cable", "replace cable", "ditch cable", "get rid of cable", "live tv",
             "local channels"],
     "answers": ["Live TV streaming services like YouTube TV, Hulu + Live TV and Sling TV carry the major channels "
                 "for about $40 to $85 a month, and a cheap indoor HD antenna picks up local channels like ABC, CBS, "
                 "NBC and Fox for free. Free apps like Pluto TV and Tubi add live channels too."]},
    {"id": "ent.screen.longest_tv",
     "any": ["longest running", "longest run", "most seasons", "most episodes", "oldest tv show*", "oldest show",
             "running the longest", "been on the longest", "on air the longest"],
     "also": [["tv", "show", "shows", "series", "sitcom*", "television", "cartoon*", "drama*", "soap*", "anime"]],
     "not": ["broadway", "musical*", "west end", "play"],
     "answers": ["The Simpsons is the longest-running American scripted show, on air since 1989 with more than 35 "
                 "seasons and about 800 episodes. Counting every format, NBC's Meet the Press (since 1947) runs "
                 "longest, and Britain's Coronation Street has been on since 1960."]},
    # ---- celebrities ----
    {"id": "ent.screen.celebrity_news",
     "any": ["celebrity news", "celebrity gossip", "celeb news", "celeb gossip", "entertainment news",
             "hollywood news", "hollywood gossip", "celebrity updates", "pop culture news", "news about celebrities",
             "keep up with celebrities", "keep up with celebrity", "follow celebrities", "latest on celebrities"],
     "answers": ["For celebrity news, People, E! News, Entertainment Weekly and Variety cover the big stories, and "
                 "Deadline and The Hollywood Reporter break industry scoops. Following the stars themselves on "
                 "Instagram or TikTok is the fastest way to hear their news first."],
     "ask": "Who are you a fan of?"},
    {"id": "ent.screen.meet_celebrity",
     "any": ["meet"],
     "also": [["celebrit*", "famous", "favorite actor", "favorite singer", "favorite band", "my idol",
               "favourite actor", "favourite singer", "favourite band", "favorite artist", "favourite artist",
               "a star", "movie star*", "pop star*", "an actor", "a singer"]],
     "not": ["new people", "friends", "make friends", "date", "dating", "deadline*"],
     "answers": ["Your best chances are fan conventions like Comic-Con with paid autograph and photo sessions, VIP "
                 "or meet-and-greet concert packages, book signings and premieres, and the stage door after a "
                 "theater show. Be polite and quick, ask before taking a photo, and take a no gracefully."],
     "ask": "Who would you love to meet?"},
    # ---- creators and streaming platforms ----
    {"id": "ent.screen.creator_pay",
     "any": ["youtuber*", "youtube channel*", "youtube", "content creator*", "influencer*", "tiktoker*",
             "instagrammer*", "creators"],
     "also": [["make money", "earn", "earns", "earning", "paid", "get paid", "income", "salary", "make a living",
               "how much do"]],
     "answers": [_creator_pay]},
    {"id": "ent.screen.twitch",
     "any": ["twitch"],
     "not": ["eye", "eyes", "eyelid*", "muscle*", "face", "lip", "lips", "nerve*", "tic", "leg", "arm"],
     "answers": ["Twitch is a live-streaming site, owned by Amazon since 2014, where people broadcast themselves "
                 "playing video games, chatting, making music or art while viewers watch and talk in a live chat. "
                 "It's free to watch, and streamers earn from subscriptions, Bits (tips) and ads."]},
    {"id": "ent.screen.fake_news",
     "any": ["fake news", "misinformation", "disinformation", "fake stories", "fake posts", "hoax*", "false news",
             "fake articles", "fake headlines"],
     "also": [["spot", "tell", "check", "know if", "recognize", "identify", "avoid", "deal with", "how can i", "how do i",
               "what can i do", "fact check*"]],
     "answers": ["Check who posted it and whether trusted outlets like Reuters, AP or the BBC report the same story, "
                 "read past the headline to the date and source, and be wary of posts built to make you angry. "
                 "Reverse-search suspicious photos with Google Lens, and look claims up on Snopes or PolitiFact before "
                 "you share."]},
    {"id": "ent.screen.cut_back_scrolling",
     "any": ["tiktok", "instagram", "social media", "scrolling", "doomscroll*", "reels", "youtube shorts", "youtube",
             "twitter", "facebook", "snapchat", "reddit"],
     "also": [["cut back", "cut down", "too much time", "spend less", "stop scrolling", "less time", "quit",
               "addicted", "addiction", "addictive", "break from", "detox", "hooked", "spend too much",
               "waste time", "wasting time", "wasting so much time", "stop using"]],
     "not": ["kid", "kids", "child", "children", "son", "daughter", "teen", "teens", "teenager*", "toddler*"],
     "answers": ["Set a daily limit in your phone's Screen Time or Digital Wellbeing settings, move the app off your "
                 "home screen or delete it and use the browser version, and turn off its notifications. Keep the "
                 "phone out of the bedroom, and have a replacement ready for idle minutes, like a book, a podcast "
                 "or a short walk."]},
]
