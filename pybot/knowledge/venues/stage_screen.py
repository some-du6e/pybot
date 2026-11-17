"""Live theater, cinemas, film festivals and escape rooms. Show length, cheap theater tickets, food in
the theater, first musicals and operas, theater etiquette, cinema deals, IMAX, film festival tickets
and first visits, and escape room strategy already have answers (pybot/knowledge/entertainment/
stage.py, outings.py, screen.py, picks.py, facts.py, the ent.theater_etiquette fallback row)."""

# Words that make "theater" a cinema: "the best seat in the theater" after "going to the movies".
_MOVIE = [r"movies?", r"films?", r"cinemas?", r"imax", r"popcorn", r"trailers?", r"screenings?", r"showtimes?"]

_CINEMA_ELSEWHERE = ["cost", "food", "dress"]

_CINEMA = {
    "seats": "The sweet spot is about two-thirds of the way back, in the center, where the screen fills your view "
             "without craning your neck and the sound is mixed best. On IMAX and other big premium screens, sit a "
             "little closer, around the middle rows.",
    "etiquette": "Silence your phone and keep the screen off, save the chat for after the film, keep your feet off the "
                 "seats and eat noisy snacks quietly. If someone keeps talking, a polite word or a quiet note to staff "
                 "usually sorts it.",
    "arrive": "Ads and trailers usually run 15 to 25 minutes after the listed time, so with a reserved seat you can "
              "arrive right at showtime; for unreserved seating or a big opening night, get there 15 to 20 minutes "
              "early.",
    "alone": "Going to the movies alone is common and relaxing: you pick the film and the seat, single seats are easy "
             "to get even at busy shows, and nobody notices once the lights go down. Weekday matinees are the quietest "
             "and cheapest.",
    "worth": "Seeing a film in a cinema is worth it for big spectacles like Dune, Oppenheimer or a Marvel movie, "
             "since the giant screen and sound are hard to match at home. For smaller dramas and comedies, waiting a "
             "few weeks for streaming saves money.",
    "kids": "Most cinemas let kids of any age into G and PG films, and in the US under-17s need a parent or guardian "
            "for R-rated films. Many chains run sensory-friendly or parent-and-baby screenings with the lights up and "
            "the volume down, which are great for a first visit.",
}

VENUES = [
    {"id": "theater",
     "names": [r"theat(er|re)s?", r"broadway( shows?| musicals?)?", r"off broadway", r"west end( shows?)?",
               r"musicals?", r"musical theat(er|re)", r"stage (shows?|plays?|productions?)",
               r"a play", r"the play", r"live theat(er|re)", r"opera house", r"the opera", r"an opera",
               r"operas", r"the ballet", r"a ballet", r"playhouse", r"(?<=are )plays", r"(?<=about )plays",
               r"(?<=see )plays", r"(?<=watch )plays", r"(?<=good )plays", r"(?<=famous )plays", r"(?<=popular )plays",
               r"plays and musicals", r"musicals and plays"],
     "not": _MOVIE + [r"home theat(er|re)s?", r"surround sound", r"soundbars?", r"projectors?", r"drive in",
                      r"operating theat(er|re)", r"theat(er|re) of (war|operations)",
                      r"musical (instruments?|chairs|talent|tastes?|abilit(y|ies)|skills?|genres?|notes?|styles?"
                      r"|background|training|knowledge|interests?|family|ear|theory|pieces?|compositions?|works?"
                      r"|terms?|careers?|influences?|hobb(y|ies)|gifts?|toys?)", r"musically",
                      r"(a|the) play (date|dates|area|room|kitchen|mat|pen|yard|ground|time|group|structure|set|station)"],
     "keywords": ["theater", "theaters", "theatre", "theatres", "broadway", "west", "musicals", "musical", "stage",
                  "play", "plays", "opera", "operas", "ballet", "playhouse"],
     "elsewhere": ["etiquette", "length", "tickets", "dress"],
     # Cheap and discount tickets and bringing snacks in: pybot/knowledge/entertainment/stage.py
     "defer": {"cost": r"cheap\w*|discount\w*|save money|saving money|lotter(y|ies)|rush tickets?|tkts|deals?",
               "food": r"bring|own (food|snacks|drinks)|outside (food|drinks)|snacks? (in|into)|sneak|allowed",
               # first visits to the ballet, opera and symphony: pybot/knowledge/entertainment/outings.py, stage.py
               "first_time": r"ballets?|operas?|symphon\w*|orchestras?|philharmonic"},
     "cells": {
         "food": "Book a pre-theater dinner about two and a half hours before curtain: most theaters sit in dining "
                 "districts, and many nearby restaurants have quick pre-theater menus. Eat on the lighter side for a long "
                 "show, and the theater bar sells drinks and snacks for intermission.",
         "history": "Broadway grew up around New York's Times Square in the late 1800s, and its golden age of musicals came "
                    "in the 1940s and 1950s with Oklahoma!, South Pacific and West Side Story. Today its 41 theaters sell "
                    "about 12 million tickets a season.",
         "leave_early": "It's fine to slip out at intermission if you need to, though staying is kinder to the cast. Avoid "
                        "leaving mid-scene; if you must, wait for applause or a scene change and go quietly by the nearest "
                        "aisle.",
         "sing_along": "Save it for the car: singing along during the show distracts the people around you and drowns out "
                       "the cast, though some shows invite the audience in at the curtain call. Clapping and cheering after "
                       "songs is always welcome.",
         "language": "No need: opera houses show translated surtitles above the stage or on seat-back screens, so you can "
                     "follow every line in English. Reading a short synopsis beforehand makes it even easier.",
         "cost": "Broadway tickets usually cost about $80 to $200, and premium seats for hits like Hamilton can top "
                 "$300, while touring shows and regional theaters are often $40 to $100 and community theater $15 to "
                 "$30. Rush tickets, lotteries and the TKTS booth cut prices a lot.",
         "arrive": "Arrive 20 to 30 minutes before curtain to collect tickets, get through security, use the restroom "
                   "and find your seat. Latecomers are often held at the back until a suitable break, which can be 20 "
                   "minutes or more into the show.",
         "seats": "The best seats are usually center orchestra (the stalls), about 6 to 12 rows back, or the front of "
                  "the mezzanine (dress circle), which shows the whole stage and the choreography. Avoid seats marked "
                  "restricted view, the far sides and the very back of the balcony unless the price makes up for it.",
         "applause": "Clap after big songs and at the end of each act, and save the loudest cheers for the curtain "
                     "call, when the cast takes bows. In plays, applause usually waits for the end of scenes or acts, "
                     "and standing ovations come at the very end, so following the crowd is a safe bet.",
         "intermission": "An intermission is a break of about 15 to 20 minutes between acts, usually halfway through a "
                         "show of two to three hours. Use it for the restroom (go early, since lines get long) and a "
                         "drink or snack, and head back when the lights flash or the bell rings.",
         "kids": "Many shows suit kids from about age 6, like The Lion King, Aladdin, Frozen or Matilda, and most "
                 "Broadway theaters don't admit children under 4 and need a ticket for every child. Check the show's "
                 "age guidance, pick a matinee, and talk through the story beforehand.",
         "photos": "Phones go fully off or on silent for the whole show, and photos, video and recording are banned "
                   "during the performance, which ushers enforce. You can usually photograph the stage and set before "
                   "the show and at intermission, and some shows allow photos during the bows.",
         "alone": "Going to the theater alone is easy and common: single seats are often cheaper and easier to find, "
                  "even for sold-out shows, and nobody gives it a second thought. Chat with your neighbors at "
                  "intermission if you like, or just enjoy the show your way.",
         "worth": "Yes, seeing a show live is worth it at least once: the voices, the orchestra and the staging hit "
                  "very differently in person. You don't need top seats, since a matinee, rush tickets or the front of "
                  "the balcony make a great night for much less.",
         "why_popular": "Theater stays popular because it's live: real voices, real sets and an audience reacting "
                        "together, and no two nights are exactly the same. Big musicals like Hamilton, Wicked and The Lion "
                        "King add hit songs and spectacle that draw millions.",
         "benefits": "Live theater builds empathy, sparks conversation and gives a real break from screens, and for kids "
                     "it boosts vocabulary and imagination. It's also a lovely shared night out.",
         "choose": "Pick by what you enjoy: musicals for big songs and dancing, plays for drama or comedy, and a "
                   "long-running hit like The Lion King or Wicked for a first time. Read reviews, check the running time "
                   "and age guidance, and look at the seating chart before you buy.",
         "first_time": "For a first visit, arrive 20 to 30 minutes early, switch your phone fully off and stay quiet "
                       "during the show, saving snacks and chat for intermission. Smart casual clothes are fine, clap "
                       "after big numbers and at the curtain call, and read the synopsis beforehand if it's a complex "
                       "story.",
     }},

    {"id": "cinema",
     "names": [r"cinemas?", r"movie theat(er|re)s?", r"the movies", r"imax", r"multiplex(es)?", r"movie house",
               r"picture house"],
     "not": [r"drive in", r"home (cinema|theat(er|re))s?"],
     "keywords": ["cinema", "cinemas", "theater", "theaters", "theatre", "theatres", "movies", "imax", "multiplex",
                  "multiplexes", "house"],
     "elsewhere": _CINEMA_ELSEWHERE,
     "cells": _CINEMA},

    {"id": "cinema",
     "names": [r"theat(er|re)s?"],
     "need": _MOVIE,
     "not": [r"drive in", r"home theat(er|re)s?", r"broadway", r"west end", r"musicals?", r"plays?", r"opera", r"ballet"],
     "keywords": ["theater", "theaters", "theatre", "theatres"],
     "elsewhere": _CINEMA_ELSEWHERE,
     "cells": _CINEMA},

    {"id": "film_festival",
     "names": [r"film festivals?", r"movie festivals?", r"film fests?", r"cannes( film)? festival", r"festival de cannes",
               r"cannes", r"sundance( film festival)?", r"tribeca( film festival)?", r"tiff",
               r"toronto (international )?film festival", r"berlinale", r"berlin (international )?film festival",
               r"venice (international )?film festival", r"venice festival", r"sxsw film"],
     "not": [r"(visit|visiting|trip|travel\w*|hotel|hotels|beach|beaches|riviera|monaco|vacation|holiday|restaurants?"
             r"|airport|train|stay) (\w+ ){0,3}cannes", r"cannes (beach|beaches|hotel|hotels|restaurants?|airport)",
             r"sundance (resort|catalog|channel)", r"tiff's",
             r"tiff (files?|format|images?)|(jpe?g|png|raw|image|photo|file|format) (\w+ )?(or|vs|versus|and) tiff"],
     "keywords": ["film", "movie", "festival", "festivals", "fest", "fests", "cannes", "sundance", "tribeca", "tiff",
                  "toronto", "berlinale", "berlin", "venice", "sxsw"],
     "elsewhere": ["tickets", "first_time", "how_it_works"],
     "cells": {
         "submit": "Most festivals take submissions through FilmFreeway, with fees of about $30 to $100 and deadlines "
                   "months ahead; programmers watch the entries and pick a lineup, while big festivals like Cannes, "
                   "Venice and Sundance also invite films directly. Sundance gets over 15,000 submissions for about 100 "
                   "feature slots, so start with smaller and regional festivals.",
         "history": "The Venice Film Festival is the oldest, first held in 1932; Cannes was planned for 1939 but first "
                    "held in 1946, and Berlin followed in 1951. Sundance began in Utah in 1978 and took its current name "
                    "in 1991.",
         "dress": "Cannes is famous for its dress code: black tie, meaning a tuxedo or an evening gown, for evening "
                  "premieres at the Palais, and smart clothes for other screenings. Most other festivals, like Sundance, "
                  "Toronto and Tribeca, are casual, so warm layers and comfy shoes for walking between venues matter "
                  "more.",
         "awards": "The top prizes are the Palme d'Or at Cannes, the Golden Lion at Venice and the Golden Bear at Berlin, "
                   "while Toronto's People's Choice Award and Sundance's Grand Jury Prize often point to Oscar "
                   "contenders. Recent Palme d'Or winners include Parasite, Anatomy of a Fall and Anora.",
         "cost": "Single tickets at most festivals cost about $15 to $35, like a pricier cinema ticket, while passes run "
                 "from about $100 to well over $1,000 at Sundance and Toronto. Many festivals add free outdoor screenings "
                 "and rush lines for unsold seats.",
         "when": "The big film festivals run at the same time each year: Sundance in late January, Berlin in February, "
                 "Cannes in May, Venice from late August into September and Toronto in September, with Tribeca in June. "
                 "Exact dates are on each festival's website.",
         "worth": "Yes, if you love movies: you see films months before release, often with the director or cast doing a "
                  "Q&A, and discover gems that never reach cinemas. Toronto and Sundance are the easiest big festivals "
                  "for the public, and small local festivals are cheap and relaxed.",
         "volunteer": "Most film festivals rely on volunteers who usher, scan tickets or staff info desks in exchange for "
                      "free screenings, and Toronto (TIFF), Sundance and Tribeca recruit big volunteer teams every year. "
                      "Applications open a few months before the festival on its website.",
     }},

    {"id": "escape_room",
     "names": [r"escape rooms?", r"escape games?", r"puzzle rooms?", r"exit games?"],
     "keywords": ["escape", "puzzle", "exit"],
     "elsewhere": ["tips"],
     "cells": {
         "how_it_works": "A group of about 2 to 8 players is shut in a themed room and has 60 minutes to find hidden "
                         "clues, solve linked puzzles and open the final lock to escape. A game master watches on camera "
                         "and gives hints when you're stuck, and the door isn't really locked, so you can step out "
                         "anytime.",
         "length": "Most escape rooms give you 60 minutes to play, plus about 10 minutes of briefing before and a debrief "
                   "and photo after, so plan on about 75 to 90 minutes in total.",
         "group": "Most rooms fit 2 to 8 players, and 4 to 6 is the sweet spot: enough people to search and split "
                  "puzzles, not so many that some stand around. Many venues price per person, so bigger groups often pay "
                  "less each.",
         "cost": "Escape rooms usually cost about $25 to $45 per person in the US, or around 20 to 35 pounds in the UK, "
                 "with discounts for weekday and off-peak slots. Private rooms for small groups can cost a bit more per "
                 "head.",
         "thrill": "Most escape rooms aren't scary: they're puzzle adventures like heists, mysteries or treasure hunts. "
                   "Some are horror-themed, with jump scares or live actors, and venues label the fear level on their "
                   "websites, so pick a non-horror room if you'd rather not be spooked.",
         "worth": "Yes, escape rooms are great value for a group: about $25 to $45 each buys an hour of teamwork, "
                  "puzzles and laughs that most people remember. They're best with friends, family or coworkers who like "
                  "solving things together.",
         "why_popular": "Escape rooms are popular because they turn a group into a team racing the clock, with puzzles "
                        "everyone can help solve and a real thrill when the last lock opens. They're great for birthdays, "
                        "team building and dates.",
         "benefits": "They build teamwork, communication and problem-solving, which is why companies book them for team "
                     "building, and they're a fun, screen-free challenge for families and friends.",
         "kids": "Many escape rooms welcome kids from about 8 to 10 with an adult, and teens of 14 to 16 can often play "
                 "without one. Pick a family-friendly, non-horror theme, and check the venue's age rules when you book.",
     }},
]
