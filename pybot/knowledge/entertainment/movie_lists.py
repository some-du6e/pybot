"""Films by qualifier: "What are some movies set in Paris?", "good 80s movies", "famous movie
quotes", "French films", "movies like Harry Potter", "ways to watch movies for free". Each row is
(id, qualifier phrases, answer); the entry needs a film word too, so the generic crowd-pleaser
list (pybot/knowledge/lists/entertainment.py ent.movies) is left only the asks that name no
qualifier. Genres with their own list rows (horror, comedy, sci-fi, family, Disney, documentary,
Christmas, action, classics, date night) stay with those rows."""

_FILM = ["movie", "movies", "film", "films", "flick", "flicks", "cinema"]

# (id, phrases, answer). Phrases are normalized ("80s", not "'80s"); a trailing * matches endings.
_ROWS = [
    ("free_to_watch", ["for free", "free movies", "free movie", "without paying", "watch free", "free streaming",
                       "free sites", "free apps", "free websites", "free ways"],
     "You can stream films free and legally on Tubi, Pluto TV, The Roku Channel and Plex, which play ads, and on "
     "Kanopy and Hoopla with a library card. YouTube also has a free movies section."),
    ("where_to_stream", ["websites to watch", "sites to watch", "apps to watch", "where to watch", "where can i watch",
                         "places to watch", "ways to watch"],
     "The big places to stream films are Netflix, Prime Video, Disney+, HBO Max, Hulu and Apple TV, and you can rent "
     "new releases on Apple TV, Prime Video or Google TV. JustWatch shows which service has any film, and Tubi, "
     "Pluto TV and Kanopy are free."),
    ("set_in_paris", ["set in paris", "about paris", "paris movies", "filmed in paris", "take place in paris"],
     "Films set in Paris include Amélie, Midnight in Paris, Ratatouille, Before Sunset, Funny Face, An American in "
     "Paris and Hugo, and Emily in Paris is the series everyone knows."),
    ("set_in_new_york", ["set in new york", "about new york", "new york movies", "nyc movies", "filmed in new york"],
     "Films set in New York include Breakfast at Tiffany's, When Harry Met Sally, Home Alone 2, Taxi Driver, "
     "Ghostbusters, Spider-Man, The Devil Wears Prada and Annie Hall."),
    ("set_in_london", ["set in london", "about london", "london movies", "filmed in london"],
     "Films set in London include Notting Hill, Love Actually, Paddington, Mary Poppins, Bridget Jones's Diary, "
     "Harry Potter, Sherlock Holmes and Kingsman."),
    ("set_in_italy", ["set in italy", "set in rome", "about italy", "italy movies", "rome movies",
                      "filmed in italy"],
     "Films set in Italy include Roman Holiday, Call Me by Your Name, Under the Tuscan Sun, Eat Pray Love, The "
     "Talented Mr. Ripley, Luca and Gladiator."),
    ("set_in_japan", ["set in japan", "set in tokyo", "about japan", "japan movies", "filmed in japan"],
     "Films set in Japan include Lost in Translation, Spirited Away, Your Name, Seven Samurai, Shoplifters, Kill "
     "Bill: Vol. 1 and The Last Samurai."),
    ("friendship", ["friendship", "about friends", "best friends", "about friendship"],
     "Great films about friendship are The Shawshank Redemption, Stand by Me, Toy Story, The Intouchables, Good Will "
     "Hunting, The Lord of the Rings, Superbad and Thelma & Louise."),
    ("true_story", ["true story", "true stories", "real events", "real life events", "based on a true",
                    "based on true", "real story"],
     "Films based on true stories include Schindler's List, Apollo 13, The Social Network, Hidden Figures, Catch Me "
     "If You Can, The Pursuit of Happyness, Moneyball and Oppenheimer."),
    ("quotes", ["quote", "quotes", "movie lines", "film lines", "one liners", "famous lines", "best lines"],
     "Famous movie quotes include \"Here's looking at you, kid\" (Casablanca), \"May the Force be with you\" (Star "
     "Wars), \"I'll be back\" (The Terminator), \"There's no place like home\" (The Wizard of Oz), \"You can't "
     "handle the truth!\" (A Few Good Men) and \"I'm the king of the world!\" (Titanic)."),
    ("directors", ["famous director*", "best director*", "great director*", "greatest director*",
                   "popular director*", "top director*", "famous filmmaker*", "best filmmaker*", "movie directors",
                   "film directors"],
     "Famous film directors include Steven Spielberg (Jaws, E.T.), Alfred Hitchcock (Psycho, Vertigo), Christopher "
     "Nolan (Inception, Oppenheimer), Martin Scorsese (Goodfellas), Stanley Kubrick (2001: A Space Odyssey), Quentin "
     "Tarantino (Pulp Fiction) and Greta Gerwig (Barbie)."),
    ("stars", ["movie star*", "film star*", "famous actor*", "famous actress*", "best actor*", "best actress*",
               "hollywood star*", "greatest actor*", "greatest actress*", "popular actor*", "popular actress*",
               "biggest stars"],
     "The biggest movie stars include Tom Hanks, Meryl Streep, Leonardo DiCaprio, Denzel Washington, Tom Cruise, "
     "Scarlett Johansson, Dwayne Johnson and Zendaya, with legends like Marilyn Monroe, Audrey Hepburn and Humphrey "
     "Bogart."),
    ("decade_50s", ["50s", "1950s", "fifties"],
     "Great films from the 1950s include Singin' in the Rain, Rear Window, Some Like It Hot, Vertigo, 12 Angry Men, "
     "Sunset Boulevard and Ben-Hur."),
    ("decade_60s", ["60s", "1960s", "sixties"],
     "Great films from the 1960s include Psycho, Breakfast at Tiffany's, The Sound of Music, Lawrence of Arabia, "
     "2001: A Space Odyssey, Dr. Strangelove and The Good, the Bad and the Ugly."),
    ("decade_70s", ["70s", "1970s", "seventies"],
     "Great films from the 1970s include The Godfather, Jaws, Star Wars, Rocky, Alien, One Flew Over the Cuckoo's "
     "Nest, Taxi Driver and Annie Hall."),
    ("decade_80s", ["80s", "1980s", "eighties"],
     "Great 80s films include Back to the Future, E.T., The Breakfast Club, Raiders of the Lost Ark, Ghostbusters, "
     "Die Hard, The Princess Bride and Top Gun."),
    ("decade_90s", ["90s", "1990s", "nineties"],
     "Great 90s films include Pulp Fiction, Jurassic Park, The Lion King, Titanic, The Matrix, Forrest Gump, Toy "
     "Story, Home Alone and The Shawshank Redemption."),
    ("decade_2000s", ["2000s", "early 2000s", "noughties"],
     "Great films from the 2000s include The Lord of the Rings, The Dark Knight, Finding Nemo, Gladiator, Shrek, "
     "Mean Girls, Pirates of the Caribbean and Spirited Away."),
    ("decade_2010s", ["2010s"],
     "Great films from the 2010s include Inception, Get Out, Parasite, Avengers: Endgame, La La Land, Mad Max: Fury "
     "Road, Frozen and The Social Network."),
    ("best_picture", ["best picture", "won an oscar", "oscar winning", "oscar winners", "academy award winning",
                      "won oscars", "won the oscar"],
     "Recent Best Picture winners include Anora, Oppenheimer, Everything Everywhere All at Once, CODA, Nomadland and "
     "Parasite, and classic winners include Casablanca, The Godfather, Titanic and The Lord of the Rings: The Return "
     "of the King."),
    ("foreign", ["foreign", "foreign language", "international films", "international movies", "non english",
                 "world cinema"],
     "Great foreign-language films include Parasite (Korea), Amélie (France), Spirited Away (Japan), Pan's Labyrinth "
     "(Mexico and Spain), Cinema Paradiso (Italy), The Lives of Others (Germany) and Crouching Tiger, Hidden Dragon."),
    ("french", ["french movie*", "french film*", "french cinema", "in french"],
     "Great French films include Amélie, The Intouchables, La Haine, The 400 Blows, Breathless, Portrait of a Lady on "
     "Fire and Anatomy of a Fall."),
    ("korean", ["korean"],
     "Great Korean films include Parasite, Oldboy, Train to Busan, The Handmaiden, Memories of Murder, Burning and "
     "Decision to Leave."),
    ("japanese", ["japanese"],
     "Great Japanese films include Spirited Away, Seven Samurai, Your Name, My Neighbor Totoro, Tokyo Story, "
     "Shoplifters and Drive My Car."),
    ("italian", ["italian"],
     "Great Italian films include Cinema Paradiso, Life Is Beautiful, La Dolce Vita, Bicycle Thieves, The Great "
     "Beauty and The Good, the Bad and the Ugly."),
    ("spanish", ["spanish", "mexican", "latin american"],
     "Great Spanish-language films include Pan's Labyrinth, Roma, Volver, Y Tu Mamá También, The Orphanage, Talk to "
     "Her and The Secret in Their Eyes."),
    ("indian", ["bollywood", "indian", "hindi", "tamil", "telugu"],
     "Great Indian films include 3 Idiots, Dangal, Lagaan, Dilwale Dulhania Le Jayenge, RRR, Baahubali and Taare "
     "Zameen Par."),
    ("german", ["german"],
     "Great German films include The Lives of Others, Run Lola Run, Good Bye Lenin!, Das Boot, Downfall and All Quiet "
     "on the Western Front."),
    ("chinese", ["chinese", "hong kong"],
     "Great Chinese-language films include Crouching Tiger, Hidden Dragon, Hero, In the Mood for Love, Farewell My "
     "Concubine, Raise the Red Lantern and Kung Fu Hustle."),
    ("british", ["british", "english films", "uk movies", "uk films"],
     "Great British films include Love Actually, Notting Hill, Paddington 2, Hot Fuzz, Lawrence of Arabia, The King's "
     "Speech, Trainspotting and Four Weddings and a Funeral."),
    ("learn_english", ["learn english", "learning english", "practice english", "improve my english",
                       "english learners", "esl"],
     "Films with clear everyday English are great for learners: Toy Story, Finding Nemo, The Devil Wears Prada, "
     "Forrest Gump, The King's Speech, Notting Hill and Harry Potter. Watch with English subtitles on."),
    ("thrillers", ["thriller*", "suspense", "suspenseful", "edge of my seat", "edge of your seat"],
     "Great thrillers include Se7en, Gone Girl, The Silence of the Lambs, Prisoners, Zodiac, Rear Window, No Country "
     "for Old Men and Nightcrawler. For something lighter, try North by Northwest or Knives Out."),
    ("war", ["war movie*", "war film*", "about war", "world war", "wwii", "ww2", "vietnam war"],
     "Great war films include Saving Private Ryan, Dunkirk, 1917, Apocalypse Now, Platoon, Full Metal Jacket, Black "
     "Hawk Down and All Quiet on the Western Front."),
    ("sports", ["sports movie*", "sports film*", "about sports", "football movie*", "basketball movie*",
                "baseball movie*", "boxing movie*", "soccer movie*"],
     "Great sports films include Rocky, Remember the Titans, Rudy, Moneyball, Hoosiers, Creed, Million Dollar Baby, "
     "The Blind Side and Ford v Ferrari."),
    ("musicals", ["musical movie*", "musical film*", "movie musical*", "film musical*", "musicals"],
     "Great movie musicals include The Sound of Music, Singin' in the Rain, La La Land, The Greatest Showman, Mamma "
     "Mia!, Grease, West Side Story and Wicked."),
    ("underrated", ["underrated", "hidden gem*", "overlooked", "lesser known", "not many people have seen",
                    "nobody has seen", "under the radar"],
     "Underrated gems include The Nice Guys, Edge of Tomorrow, Arrival, Moon, Hunt for the Wilderpeople, Prisoners, "
     "The Fall and Paddington 2, which really is that good."),
    ("short_films", ["short film*", "short movie*", "animated shorts"],
     "Great short films to start with are Pixar's Bao and Piper, Hair Love, La Jetée, Skin and The Neighbors' "
     "Window, and YouTube channels like Omeleto and Short of the Week host hundreds more."),
    ("trivia", ["trivia", "fun facts", "trivia questions", "quiz questions"],
     "Some movie trivia: the first Best Picture winner was Wings; the highest-grossing film ever is Avatar; the "
     "spaceship in Alien is the Nostromo; Toy Story was the first fully computer-animated feature; and Titanic, "
     "Ben-Hur and The Return of the King share the record of 11 Oscars."),
    ("soundtracks", ["soundtrack*", "film score*", "movie score*", "movie music", "film music", "theme song*", "movie songs"],
     "Iconic film soundtracks include Star Wars, Jurassic Park and Jaws by John Williams, Interstellar and Inception "
     "by Hans Zimmer, The Lord of the Rings, Titanic, Guardians of the Galaxy's Awesome Mix and Purple Rain."),
    ("plane", ["on a plane", "on the plane", "on a flight", "long flight", "on the flight", "in flight"],
     "On a plane, pick easy crowd-pleasers that don't need a big screen: Knives Out, The Princess Bride, Paddington "
     "2, The Intern, Chef, Crazy Rich Asians or a Pixar film. Save Dune or Oppenheimer for the cinema."),
    ("coming_of_age", ["coming of age", "teen movie*", "high school movie*", "growing up"],
     "Coming-of-age favorites include The Breakfast Club, Lady Bird, Stand by Me, The Perks of Being a Wallflower, "
     "Booksmart, Eighth Grade, Juno and Dead Poets Society."),
    ("time_travel", ["time travel"],
     "Great time travel films are Back to the Future, Looper, Edge of Tomorrow, About Time, Groundhog Day, 12 "
     "Monkeys, Interstellar and Primer."),
    ("dogs", ["dog movie*", "about dogs", "dog film*", "movies with dogs", "about a dog"],
     "Great dog films are Marley & Me, A Dog's Purpose, Hachi: A Dog's Tale, Homeward Bound, Isle of Dogs, Bolt, "
     "Beethoven and Lady and the Tramp."),
    ("space", ["space movie*", "about space", "space film*", "astronaut*", "outer space"],
     "Great space films are Interstellar, Gravity, The Martian, Apollo 13, 2001: A Space Odyssey, Arrival, First Man "
     "and Hidden Figures."),
    ("heist", ["heist*", "robbery", "bank robbery"],
     "Great heist films are Ocean's Eleven, Heat, The Italian Job, Inside Man, Baby Driver, Logan Lucky, Now You See "
     "Me and Inception, a heist inside a dream."),
    ("plot_twist", ["plot twist*", "twist ending*", "mind bending", "mind blowing", "make you think", "twists"],
     "Films with great twists include The Sixth Sense, The Usual Suspects, Shutter Island, Fight Club, The Prestige, "
     "Memento, Gone Girl and Parasite."),
    ("inspiring", ["inspiring", "inspirational", "motivational", "motivating", "uplifting true"],
     "Inspiring films include The Pursuit of Happyness, Rocky, Hidden Figures, Good Will Hunting, Dead Poets Society, "
     "Forrest Gump, The Shawshank Redemption and Soul."),
    ("reviews", ["review*", "ratings", "critics", "rotten tomatoes", "imdb", "letterboxd", "metacritic",
                 "recommendation app*", "recommendation site*", "recommendation website*", "find good movies",
                 "find good films", "discover movies", "discover new movies", "discover films", "movie apps",
                 "film apps", "movie websites", "film websites", "movie sites", "film sites"],
     "Rotten Tomatoes shows what critics think, IMDb and Letterboxd show how audiences rate a film, and Metacritic "
     "averages the big reviews. For picks that suit you, browse Letterboxd lists, and JustWatch shows where each film "
     "is streaming."),
    ("movie_night", ["movie night ideas", "movie night idea", "ideas for a movie night", "ideas for movie night",
                     "plan a movie night", "planning a movie night", "host a movie night", "hosting a movie night",
                     "movie night theme*", "themed movie night*", "movie party", "make movie night"],
     "For a fun movie night, pick a theme (a trilogy, a decade or one director), set up a snack bar with popcorn "
     "toppings, dim the lights, pile on blankets and pillows, and let everyone vote from a shortlist of three films so "
     "nobody spends an hour scrolling."),
    ("upcoming", ["coming out", "upcoming", "release date*", "come out soon", "out soon", "coming soon",
                  "new releases", "next year", "being released", "come out next"],
     "IMDb's and Rotten Tomatoes' Coming Soon pages and the release calendars on Fandango or your cinema's app list "
     "what's on the way, with trailers on YouTube. Big studio films are dated a year or more ahead, so the calendars "
     "are reliable."),
    ("theaters", ["best movie theater*", "good movie theater*", "best cinema*", "good cinema*", "cinema chain*",
                  "movie theater chain*", "best place to watch movies", "best theaters", "best movie theatre*"],
     "The big US cinema chains are AMC, Regal and Cinemark, which have IMAX and Dolby Cinema screens for blockbusters, "
     "while Alamo Drafthouse is loved for dine-in shows and strict no-talking rules. Local independent cinemas are "
     "great for classics and indie films."),
]

# Titles people ask "something like X" about: (names, answer).
_LIKE = [
    (("harry potter",), "If you loved Harry Potter, try The Chronicles of Narnia, Percy Jackson, Fantastic Beasts, The "
                        "Golden Compass, Miss Peregrine's Home for Peculiar Children and Stardust."),
    (("star wars",), "If you love Star Wars, try Dune, Guardians of the Galaxy, Star Trek, The Fifth Element, Avatar, "
                     "and the series The Mandalorian and Andor."),
    (("lord of the rings", "the hobbit"), "If you love The Lord of the Rings, try The Princess Bride, Willow, Stardust, "
                                          "The NeverEnding Story, Dune, and the series House of the Dragon and The "
                                          "Wheel of Time."),
    (("marvel", "avengers", "spider man", "iron man"), "If you love Marvel, try the Spider-Verse films, The Dark Knight, "
                                                        "The Incredibles, X-Men: Days of Future Past, Deadpool, and "
                                                        "the series The Boys and Invincible."),
    (("interstellar",), "If you loved Interstellar, try Arrival, Gravity, The Martian, Contact, Inception, 2001: A Space "
                        "Odyssey and Ad Astra."),
    (("inception",), "If you loved Inception, try Memento, The Prestige, Interstellar, Tenet, Shutter Island, The "
                     "Matrix and Paprika, the anime that inspired it."),
    (("the matrix",), "If you loved The Matrix, try Inception, Blade Runner 2049, Ghost in the Shell, Dark City, "
                      "Edge of Tomorrow and Ex Machina."),
    (("the notebook",), "If you loved The Notebook, try A Walk to Remember, Dear John, The Fault in Our Stars, Me "
                        "Before You, About Time and Titanic."),
    (("titanic",), "If you loved Titanic, try The Notebook, Pearl Harbor, Atonement, Romeo + Juliet, Out of Africa and "
                   "Doctor Zhivago."),
    (("movies like frozen", "films like frozen", "similar to frozen", "loved frozen", "liked frozen",
      "fans of frozen"), "If your family loved Frozen, try Tangled, Moana, Encanto, Brave, Wish and The Little Mermaid."),
    (("toy story",), "If you loved Toy Story, try Monsters, Inc., Up, Finding Nemo, The Lego Movie, Inside Out, Coco and "
                     "the Paddington films."),
    (("hunger games",), "If you loved The Hunger Games, try Divergent, The Maze Runner, Battle Royale, Ender's Game, The "
                        "Giver and the series Squid Game."),
    (("twilight",), "If you loved Twilight, try The Vampire Diaries, Warm Bodies, Beautiful Creatures, Red Riding Hood, "
                    "Divergent and The Twilight Saga's own spin-off books."),
    (("john wick",), "If you love John Wick, try The Raid, Nobody, Atomic Blonde, Extraction, The Equalizer, Mission: "
                     "Impossible - Fallout and Ballerina."),
    (("mean girls",), "If you loved Mean Girls, try Clueless, 10 Things I Hate About You, Easy A, Heathers, Legally "
                      "Blonde, Booksmart and Bottoms."),
    (("knives out",), "If you loved Knives Out, try Glass Onion, Murder on the Orient Express, Clue, Gosford Park, "
                      "Death on the Nile and the series Only Murders in the Building."),
    (("jurassic park", "jurassic world"), "If you loved Jurassic Park, try King Kong, Jaws, The Lost World, Godzilla, "
                                          "Kong: Skull Island and Pacific Rim."),
    (("fast and furious", "fast furious"), "If you love Fast & Furious, try Baby Driver, Gone in 60 Seconds, Need for "
                                           "Speed, The Italian Job, Rush and Ford v Ferrari."),
    (("top gun",), "If you loved Top Gun, try Top Gun: Maverick, F1, Days of Thunder, Ford v Ferrari, Mission: "
                   "Impossible and Edge of Tomorrow."),
    (("shrek",), "If you loved Shrek, try Puss in Boots: The Last Wish, How to Train Your Dragon, Kung Fu Panda, "
                 "Madagascar, Tangled and The Bad Guys."),
    (("pitch perfect",), "If you loved Pitch Perfect, try Mamma Mia!, The Greatest Showman, Sing, Bring It On, School of "
                         "Rock and the series Glee."),
    (("breaking bad",), "If you loved Breaking Bad, watch Better Call Saul next, then Ozark, Narcos, The Wire, Fargo and "
                        "Sopranos."),
    (("the office",), "If you love The Office, try Parks and Recreation, Brooklyn Nine-Nine, Superstore, Abbott "
                      "Elementary, The Good Place and the original UK Office."),
    (("shows like friends", "show like friends", "series like friends", "sitcoms like friends", "the show friends",
      "watching friends", "rewatching friends"), "If you love Friends, try How I Met Your Mother, New Girl, Brooklyn Nine-Nine, Seinfeld, Happy Endings "
                   "and Frasier."),
    (("stranger things",), "If you love Stranger Things, try Dark, The Umbrella Academy, Wednesday, Locke & Key, Paper "
                           "Girls and the films Super 8 and The Goonies."),
    (("game of thrones",), "If you love Game of Thrones, try House of the Dragon, The Last Kingdom, Vikings, The "
                           "Witcher, Shogun and Rome."),
    (("grey s anatomy", "greys anatomy"), "If you love Grey's Anatomy, try The Pitt, Station 19, New Amsterdam, The Good "
                                          "Doctor, Private Practice and Scrubs."),
    (("squid game",), "If you loved Squid Game, try Alice in Borderland, All of Us Are Dead, Sweet Home, The 8 Show and "
                      "the film Battle Royale."),
    (("bridgerton",), "If you love Bridgerton, try Queen Charlotte, Outlander, Sanditon, Persuasion, Emma and The "
                      "Gilded Age."),
    (("the crown",), "If you love The Crown, try Victoria, Downton Abbey, The Gilded Age, Wolf Hall and the film The "
                     "King's Speech."),
    (("gilmore girls",), "If you love Gilmore Girls, try Virgin River, Hart of Dixie, Bunheads, Sweet Magnolias, "
                         "Everwood and Ginny & Georgia."),
    (("shows like suits", "series like suits", "the show suits", "watching suits"), "If you love Suits, try The Good Wife, Billions, Better Call Saul, The Lincoln Lawyer, White Collar and "
                 "How to Get Away with Murder."),
    (("ted lasso",), "If you love Ted Lasso, try Schitt's Creek, Abbott Elementary, The Good Place, Parks and "
                     "Recreation and Shrinking."),
    (("succession",), "If you loved Succession, try Industry, Billions, The White Lotus, Mad Men, Veep and Yellowstone."),
    (("shows like wednesday", "series like wednesday", "the show wednesday", "wednesday addams",
      "watching wednesday"), "If you love Wednesday, try The Addams Family films, Chilling Adventures of Sabrina, Stranger "
                     "Things, Lockwood & Co. and A Series of Unfortunate Events."),
    (("the last of us",), "If you love The Last of Us, try Station Eleven, The Walking Dead, Chernobyl, Fallout and the "
                          "films 28 Days Later and Children of Men."),
]


def _like(turn, ctx):
    padded = turn.padded
    for names, text in _LIKE:
        if any((" " + n + " ") in padded for n in names):
            return text
    return _LIKE[0][1]


_NOT = ["horror*", "scary", "christmas", "disney", "pixar", "documentar*", "anime", "date night", "rom com*", "romcom*",
        "kids", "children", "family", "toddler*", "watch tonight", "streaming service*"]

# Rows that name a genre, subject, place, era or language. Weighted to 0.67 so they beat the plain crowd-pleaser
# lists of the examples module (0.60 to 0.64) that would otherwise answer "a good war movie" with any film.
_KINDS = ("set_in_paris", "set_in_new_york", "set_in_london", "set_in_italy", "set_in_japan", "friendship",
          "true_story", "decade_50s", "decade_60s", "decade_70s", "decade_80s", "decade_90s", "decade_2000s",
          "decade_2010s", "best_picture", "foreign", "french", "korean", "japanese", "italian", "spanish", "indian",
          "german", "chinese", "british", "war", "sports", "musicals", "underrated", "coming_of_age", "time_travel",
          "dogs", "space", "heist", "plot_twist", "inspiring", "thrillers")
# "I'm in my 60s" is an age, not a decade of films.
_NOT_AGE = ["in my", "in our", "in his", "in her", "in their", "years old", "year old"]


def _not(rid):
    if rid in ("free_to_watch", "where_to_stream"):
        return ["horror*", "scary"] + (["free", "for free", "without paying"] if rid == "where_to_stream" else [])
    return _NOT + (_NOT_AGE if rid.startswith("decade_") else [])


ENTRIES = [
    {"id": "ent.movie_lists." + rid,
     "any": phrases,
     "also": [_FILM],
     "not": _not(rid),
     "weight": 0.08 if rid in _KINDS else 0.0,
     "answers": [answer]}
    for rid, phrases, answer in _ROWS
] + [
    {"id": "ent.movie_lists.like_title",
     "any": [n for names, _ in _LIKE for n in names],
     "also": [["movies like", "films like", "shows like", "series like", "movie like", "film like", "show like",
               "something like", "anything like",
               "similar to", "similar", "if i liked", "if i loved", "if you liked", "if you loved", "fans of",
               "just finished", "finished watching", "what should i watch next", "watch next", "what to watch next",
               "watch after", "more like"],
              _FILM + ["show", "shows", "series", "watch", "binge"]],
     "not": ["who directed", "who plays", "who played", "how many", "when did", "when was", "what year", "cast",
             "theme park", "universal", "studio tour", "books", "book", "read"],
     "weight": 0.1,
     "answers": [_like]},
]
