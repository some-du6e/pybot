"""Picks with a reason: superheroes, famous comedians and magicians, what to
read after Harry Potter, which service has the most films, IMAX, cheap cinema days, finding shows."""

ENTRIES = [
    {"id": "ent.picks.superheroes",
     "any": ["superhero", "superheroes", "super hero*", "comic book hero*", "marvel hero*", "dc hero*"],
     "also": [["popular", "famous", "best", "favorite", "favourite", "greatest", "top", "who are", "most loved",
               "well known"]],
     "not": ["movie*", "film*", "costume*", "party", "show*", "series"],
     "answers": ["The most popular superheroes are Spider-Man, Batman and Superman, followed by Iron Man, Wonder Woman, "
                 "Captain America, the Hulk and Wolverine. Spider-Man is Marvel's biggest hero and Batman is DC's, and "
                 "both have starred in dozens of comics, shows and films."]},
    {"id": "ent.picks.comedians",
     "any": ["comedian", "comedians", "stand up comic*", "standup comic*", "stand up comedy", "standup comedy",
             "comedy special*"],
     "also": [["famous", "popular", "best", "funniest", "who are", "favorite", "favourite", "top", "greatest",
               "recommend*", "good", "suggest*", "watch"]],
     "not": ["front row", "pick on", "heckl*", "how long", "become a comedian", "how do i become", "expect",
             "first time", "alone", "by myself"],
     # pybot/knowledge/lists/entertainment.py ent.comedians answers list asks; this row fills the asks it skips.
     "weight": -0.1,
     "answers": ["Famous stand-up comedians include Dave Chappelle, Jerry Seinfeld, Chris Rock, Ali Wong, John Mulaney, "
                 "Kevin Hart, Nate Bargatze and Bill Burr, plus legends like Richard Pryor, George Carlin and Robin "
                 "Williams. Most have specials on Netflix, so it's easy to sample a few."],
     "ask": "Do you like clean comedy or something edgier?"},
    {"id": "ent.picks.magicians",
     "any": ["magician", "magicians", "illusionist*"],
     "also": [["famous", "popular", "best", "greatest", "who are", "who is", "top", "well known", "favorite",
               "favourite"]],
     "not": ["hire", "party", "birthday", "become"],
     "answers": ["The most famous magicians are Harry Houdini, the legendary escape artist, David Copperfield, who made "
                 "the Statue of Liberty vanish on TV, David Blaine, Penn & Teller, Criss Angel and Dynamo. Shin Lim, "
                 "who won America's Got Talent, is a star of close-up card magic."]},
    {"id": "ent.picks.after_harry_potter",
     "any": ["harry potter"],
     "also": [["read next", "what to read", "books like", "similar", "what should i read", "read after",
               "next book", "other books", "more books"]],
     "not": ["movie*", "film*", "watch", "theme park", "universal", "wizarding world", "studio tour"],
     "answers": ["If you loved Harry Potter, try Percy Jackson for magic-school fun with Greek gods, Nevermoor by "
                 "Jessica Townsend, Philip Pullman's His Dark Materials, The Chronicles of Narnia, or Six of Crows "
                 "for something older and darker. For adults, The Name of the Wind and The Magicians scratch the same "
                 "itch."],
     "ask": "Was it the magic, the friendships or the mystery you loved most?"},
    {"id": "ent.picks.most_movies_service",
     "any": ["streaming service*", "streaming platform*", "streaming app*", "which service", "which app"],
     "also": [["most movies", "most films", "biggest library", "largest library", "most content", "most shows",
               "best selection", "biggest selection", "lots of movies", "most titles", "old movies", "classic movies",
               "older movies", "best movies"]],
     "answers": ["By sheer numbers, Amazon Prime Video and the free, ad-supported Tubi have the most movies, many "
                 "thousands each, while Netflix has the most popular originals and HBO Max is strongest for classics "
                 "and Warner Bros. films. With a library card, Kanopy streams great films free."]},
    {"id": "ent.picks.imax",
     "any": ["imax"],
     "also": [["worth", "better", "should i", "is it good", "is it worth", "pay extra", "what is"]],
     "not": ["difference", "vs", "versus", "regular and", "and regular"],
     "answers": ["It's worth it for big spectacle films made or formatted for IMAX, like Oppenheimer, Dune or Top Gun: "
                 "Maverick, where the taller screen and stronger sound make a real difference. For dramas and "
                 "comedies a regular screen is fine, and a true IMAX laser theater beats the smaller IMAX screens at "
                 "many multiplexes."]},
    {"id": "ent.picks.cheap_movie_days",
     "any": ["weekday", "weekdays", "tuesday*", "cheaper day", "cheapest day", "cheap tickets", "cheaper tickets",
             "discount day*", "matinee*", "save money"],
     "also": [["movie*", "cinema*", "movie theater*", "the movies", "film*"]],
     "not": ["streaming", "netflix", "rent", "buy", "broadway", "musical*", "theatre", "play"],
     "answers": ["Yes, weekdays are cheaper and quieter: many chains run discount Tuesdays, like AMC's Discount "
                 "Tuesdays and Regal's Value Days, and weekday matinees are the cheapest seats of all. Friday and "
                 "Saturday nights, especially on opening weekend, are the busiest."]},
    {"id": "ent.picks.discover_shows",
     "any": ["discover new", "find new", "find good", "discover good", "keep track of", "find something to watch",
             "find shows", "find movies", "decide what to watch", "never know what to watch", "what to watch next"],
     "also": [["tv show*", "shows", "series", "tv", "movie", "movies", "film", "films", "to watch"]],
     "answers": ["Use JustWatch or Reelgood to see what's new across all your streaming services, check the Top 10 "
                 "rows in Netflix and other apps, and browse critics' picks on Rotten Tomatoes. Letterboxd for films "
                 "and Serializd for TV show what friends are watching and rating."]},
]

# ---- TV by genre: "I'm looking for a good mystery show." (first match wins, most specific first) ----
_TV_GENRES = [
    (("true crime",), "Gripping true crime docuseries include The Staircase, Making a Murderer, The Jinx, Tiger King and "
                      "American Murder: The Family Next Door."),
    (("k drama*", "korean drama*", "korean show*"), "Great K-dramas to start with are Crash Landing on You, Squid Game, "
                                                    "Extraordinary Attorney Woo, Reply 1988, Business Proposal and "
                                                    "Goblin."),
    (("mystery", "mysteries", "detective*", "whodunit*", "murder mystery"),
     "Great mystery shows include Only Murders in the Building, Sherlock, Broadchurch, Mare of Easttown, Poker Face, "
     "True Detective (season 1) and Agatha Christie's Poirot."),
    (("crime", "gangster*", "mafia", "heist*"), "Top crime dramas are Breaking Bad, The Wire, The Sopranos, Ozark, "
                                                "Narcos, Fargo and Mindhunter."),
    (("spy", "espionage"), "Great spy series are Slow Horses, The Americans, Killing Eve, The Night Agent, Homeland and "
                           "The Bureau."),
    (("medical", "hospital", "doctor show*"), "Top medical dramas are The Pitt, Grey's Anatomy, House, ER, Scrubs and "
                                              "The Good Doctor."),
    (("legal", "lawyer*", "courtroom"), "Great legal shows are Suits, Better Call Saul, The Good Wife, The Lincoln "
                                        "Lawyer and How to Get Away with Murder."),
    (("superhero*",), "The best superhero series are The Boys, Invincible, Daredevil, Loki, WandaVision and Peacemaker."),
    (("zombie*", "post apocalyptic", "apocalypse"), "The best zombie and end-of-the-world shows are The Last of Us, The "
                                                    "Walking Dead, Kingdom, All of Us Are Dead, Black Summer and "
                                                    "Station Eleven."),
    (("thriller*", "suspense*", "psychological"), "Gripping thriller series include Bodyguard, The Night Agent, "
                                                  "Mindhunter, Mr. Robot, Sharp Objects, You and Dark."),
    (("sci fi", "science fiction", "scifi", "space"), "Great sci-fi shows are Severance, Black Mirror, The Expanse, "
                                                      "Andor, Dark, Silo, Fallout and Stranger Things."),
    (("fantasy", "dragons", "magic"), "Top fantasy series are Game of Thrones, House of the Dragon, Arcane, The Witcher, "
                                      "The Wheel of Time and His Dark Materials."),
    (("horror", "scary", "creepy"), "Scary shows worth bingeing are The Haunting of Hill House, Midnight Mass, "
                                    "Yellowjackets, Stranger Things, From and The Walking Dead."),
    (("historical", "period drama*", "period piece*", "history"), "Great period dramas are Shogun, The Crown, Downton "
                                                                  "Abbey, Bridgerton, Peaky Blinders, Chernobyl and "
                                                                  "The Last Kingdom."),
    (("war",), "The best war series are Band of Brothers, The Pacific, Masters of the Air and Generation Kill."),
    (("romance", "romantic", "love story", "love stories"), "Romantic series to fall for include Bridgerton, Normal "
                                                            "People, Outlander, Heartstopper, Virgin River and Emily "
                                                            "in Paris."),
    (("action",), "Action-packed series include Reacher, The Boys, Jack Ryan, Daredevil, 24 and Invincible."),
    (("animated", "cartoon*", "animation"), "Top animated series are Arcane, Avatar: The Last Airbender, BoJack "
                                            "Horseman, Rick and Morty, The Simpsons and Bluey."),
    (("comedy", "comedies", "funny", "sitcom*", "laugh"), "The best comedy series include The Office, Parks and "
                                                          "Recreation, Brooklyn Nine-Nine, Schitt's Creek, Abbott "
                                                          "Elementary, Ted Lasso and Friends."),
    (("drama", "dramas"), "Acclaimed dramas include Succession, The Bear, The Crown, Mad Men, The Sopranos, The Last of "
                          "Us and This Is Us."),
]
_TV_GENRE_WORDS = [w for names, _ in _TV_GENRES for w in names]
# Words of an ask for picks ("any good sitcoms?", "what should I watch?", "I'm in the mood for a thriller").
_PICK_ASK = ["good", "best", "great", "top", "popular", "recommend*", "suggest*", "suggestion*", "idea", "ideas",
             "to watch", "to binge", "binge*", "worth watching", "should i watch", "should we watch", "can i watch",
             "can we watch", "watch next", "what to watch", "love", "loved", "like", "liked", "favorite*",
             "favourite*", "must see", "must watch", "new show*", "new series", "looking for", "in the mood",
             "list", "classic*", "acclaimed", "fun", "fan of", "into", "enjoy", "what are some", "are there any"]
# The TV set, the law, history lessons and drama in someone's life are not genres.
_NOT_TV_GENRE = ["noise*", "sound*", "smell*", "remote", "screen", "screens", "picture quality", "flicker*", "broken",
                 "hdmi", "wifi", "wi fi", "volume", "is it legal", "legally", "illegal", "legal to", "history of",
                 "drama at", "drama in my", "drama with", "deal with", "dealing with", "avoid", "handle", "handling",
                 "drama queen", "drama free", "no drama", "friend drama", "relationship drama", "school drama",
                 "office drama", "work drama", "drama class*", "drama club*", "drama school*", "drama teacher*",
                 "drama student*", "drama therapy"]


def _tv_genre(turn, ctx):
    from ..entertainment import _match_first
    return _match_first(turn, _TV_GENRES)


# ---- video games by platform: "What's a good game for the PS5?" ----
_PLATFORMS = [
    (("ps5", "ps4", "playstation", "play station"),
     "Top PlayStation games are Astro Bot, Marvel's Spider-Man 2, God of War Ragnarök, Ghost of Tsushima, Elden Ring, "
     "Final Fantasy VII Rebirth and Gran Turismo 7. Astro Bot is pure joy for anyone, and God of War is the epic pick."),
    (("switch", "nintendo"),
     "The best Switch games are Zelda: Tears of the Kingdom, Mario Kart, Super Mario Odyssey, Animal Crossing, Super "
     "Smash Bros. Ultimate and Pokémon, and on the Switch 2, Mario Kart World and Donkey Kong Bananza."),
    (("xbox", "game pass"),
     "Top Xbox games are Forza Horizon 5, Halo Infinite, Indiana Jones and the Great Circle, Starfield, Sea of Thieves "
     "and Gears 5, with hundreds more on Game Pass for a monthly fee."),
    (("pc", "steam", "computer", "laptop"),
     "Top PC games are Baldur's Gate 3, Cyberpunk 2077, Elden Ring, Hades II, The Witcher 3, Counter-Strike 2 and "
     "Stardew Valley, and Steam sales make them much cheaper."),
    (("phone", "mobile", "iphone", "android", "ipad", "tablet"),
     "Great phone games are Monument Valley, Stardew Valley, Clash Royale, Pokémon Go, Alto's Odyssey and Genshin "
     "Impact, and the free NYT Games app has Wordle and the crossword."),
    (("vr", "quest", "oculus", "virtual reality"),
     "The best VR games are Beat Saber, Superhot VR, Walkabout Mini Golf, Asgard's Wrath 2, Pistol Whip and Half-Life: "
     "Alyx on PC."),
]


def _platform(turn, ctx):
    from ..entertainment import _match_first
    return _match_first(turn, _PLATFORMS)


ENTRIES += [
    # The second group is the ask for picks; it lifts a genre list (0.67) over the plain TV list (examples, 0.62).
    {"id": "ent.picks.tv_by_genre",
     "any": _TV_GENRE_WORDS,
     "also": [["tv show*", "shows", "series", "tv", "sitcom*", "docuseries", "a show", "show to watch", "show to binge",
               "binge", "k drama*", "korean drama*", "drama", "dramas", "miniseries", "mini series"],
              _PICK_ASK],
     "not": ["movie", "movies", "film", "films", "book", "books", "novel*", "podcast*", "game", "games", "song*",
             "anime", "reality", "documentar*", "cooking", "talk show*", "game show*", "kids", "children", "teen*",
             "family", "fashion show*", "art show*", "trade show*", "car show*", "dog show*", "show me", "tv stand*",
             "tv mount*", "smart tv*", "magic show*", "comedy club*", "stand up", "standup", "comedian*", "tickets",
             "tonight", "expect", "first time", "alone", "by myself", "live comedy"] + _NOT_TV_GENRE,
     "answers": [_tv_genre],
     "ask": "Do you want something light or something gripping?"},
    {"id": "ent.picks.games_by_platform",
     "any": ["ps5", "ps4", "playstation", "nintendo switch", "switch game*", "switch 2", "for the switch", "on the switch",
             "for switch", "on switch", "nintendo", "xbox", "game pass", "pc game*", "steam", "games on my pc",
             "phone game*", "mobile game*", "games on my phone", "game on my phone", "iphone game*", "android game*",
             "ipad game*", "tablet game*", "quest game*", "vr game*", "virtual reality game*", "for my pc",
             "on my pc", "for pc", "on pc", "computer game*"],
     "also": [["game", "games"], ["good", "best", "recommend*", "suggest*", "top", "fun", "new", "should i play",
                                  "what to play", "worth playing", "must play", "favorite"]],
     "not": ["year old", "years old", "kid", "kids", "child", "children", "son", "daughter", "toddler*", "co op",
             "coop", "two player", "2 player", "relaxing", "cozy", "cosy", "retro", "board game*", "card game*",
             "console", "buy a", "which console", "vs", "versus", "or a", "or an", "gaming pc"],
     "answers": [_platform],
     "ask": "What kinds of games do you usually enjoy?"},
]
