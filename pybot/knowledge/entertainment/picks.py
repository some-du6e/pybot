"""Picks with a reason: film classics, superheroes, famous comedians and magicians, family TV, what to
read after Harry Potter, which service has the most films, IMAX, cheap cinema days, finding shows."""

ENTRIES = [
    {"id": "ent.picks.classic_movies",
     "any": ["classic movie*", "classic film*", "old movie*", "old film*", "black and white movie*",
             "black and white film*", "golden age of hollywood", "must see classic*", "must see movie*",
             "must watch movie*", "best movies of all time", "best films of all time", "greatest movies",
             "greatest films", "movies everyone should see", "movies everyone should watch", "all time classics",
             "old hollywood"],
     "not": ["kids", "children", "family", "christmas", "horror", "disney", "streaming service*"],
     "weight": 0.1,
     "answers": ["Must-see classics include Casablanca, The Godfather, Citizen Kane, Singin' in the Rain, Psycho, 12 "
                 "Angry Men, Lawrence of Arabia, Some Like It Hot and It's a Wonderful Life. If you only watch two, "
                 "start with Casablanca and The Godfather."],
     "ask": "Do you like dramas, comedies or thrillers best?"},
    {"id": "ent.picks.superheroes",
     "any": ["superhero", "superheroes", "super hero*", "comic book hero*", "marvel hero*", "dc hero*"],
     "also": [["popular", "famous", "best", "favorite", "favourite", "greatest", "strongest", "top", "who are",
               "most loved", "well known"]],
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
    {"id": "ent.picks.family_tv",
     "any": ["family show*", "family tv", "family series", "show for the family", "shows for the family",
             "show to watch with my kids", "shows to watch with my kids", "show with my kids", "tv show with my kids",
             "show the whole family", "shows the whole family", "show for kids and adults", "family friendly show*",
             "family friendly series", "tv with my kids", "watch with my kids"],
     "also": [["show", "shows", "series", "tv", "watch"]],
     "not": ["movie", "movies", "film", "films", "game show*"],
     "answers": ["Shows the whole family enjoys include Bluey (parents love it too), Avatar: The Last Airbender, "
                 "Gravity Falls, The Mandalorian, Planet Earth and The Great British Bake Off, and Malcolm in the "
                 "Middle or The Good Place for older kids. Common Sense Media lists the right age for each."],
     "ask": "How old are your kids?"},
    {"id": "ent.picks.after_harry_potter",
     "any": ["harry potter"],
     "also": [["read next", "what to read", "books like", "similar", "what should i read", "read after",
               "next book", "other books", "more books", "fan of", "fans", "loved", "love"]],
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
     "also": [["show", "shows", "series", "tv", "movie", "movies", "film", "films", "watch"]],
     "answers": ["Use JustWatch or Reelgood to see what's new across all your streaming services, check the Top 10 "
                 "rows in Netflix and other apps, and browse critics' picks on Rotten Tomatoes. Letterboxd for films "
                 "and Serializd for TV show what friends are watching and rating."]},
]
