"""Films, documentaries and series about one sport: "Is there a good golf movie?", "Any good films
about skating?", "What's the best F1 documentary?", "Is there a tennis series on Netflix?".

The general sports-film entries (sports.movies, ent.movie_lists.sports) answer "a sports movie",
but a named sport fell through: "a good hockey movie" got the rules of hockey, "movies about
baseball" the crowd-pleaser film list, and the fallback ent.movies row lost a val Sports reply
(task #185, docs/entertainment.md). Each row is (sport, phrases naming it, films sentence,
documentaries-and-series sentence, extra `not` phrases); the reply leads with the second sentence
when the ask names a documentary, series or show. The entry needs a screen word too, so the
sport alone never reaches it.
"""

import re

# A screen word must appear. "series" alone is fine once its sports senses are ruled out below.
_SCREEN = ["movie", "movies", "film", "films", "flick", "flicks", "biopic", "biopics", "documentary",
           "documentaries", "docuseries", "docu series", "series", "tv show", "tv shows", "a show",
           "show about", "shows about", "good show", "good shows", "best show", "best shows", "netflix show",
           "netflix shows", "show to watch", "shows to watch", "show to binge", "something to watch",
           "what to watch"]

_NOT = [
    # a series of games, not a TV series
    "world series", "series of", "test series", "playoff series", "championship series", "series lead",
    "the series", "best of seven", "series win", "series sweep",
    # asks about one title's facts, cast or length, which need that title's answer
    "who played", "who plays", "who starred", "who stars", "who was in", "cast", "who directed",
    "directed by", "box office", "how many oscars", "running time", "run time", "runtime",
    # filming a game or a movie theater
    "to film", "film my", "film our", "film his", "film her", "film the game", "camera", "cameras",
    "to record", "record my", "record our", "recording", "drone", "drones", "movie theater", "movie theatre",
    "movie theaters", "video game", "video games",
    # game film is how teams study opponents
    "game film", "film study", "study film", "studying film", "film session", "film sessions",
]

_DOC_ASK = re.compile(r" (?:documentar\w*|docuseries|docu series|series|tv shows?|shows?) ")
_YES_ASK = re.compile(r"^(?:is there|are there|has there been|have there been|have they made|do they make|"
                      r"do you know (?:of )?(?:a|an|any|some)|is anyone|are any) ")

# (sport, phrases, films, documentaries and series, more `not` phrases, docs may lead[, weight: 0.1])
_ROWS = [
    ("baseball", ["baseball", "mlb", "little league", "softball"],
     "Great baseball movies include Field of Dreams, The Sandlot, Moneyball, A League of Their Own, Bull "
     "Durham, 42, about Jackie Robinson, and The Natural.",
     "The best baseball documentaries are Ken Burns's Baseball on PBS and The Battered Bastards of Baseball "
     "on Netflix, a fun underdog story.",
     [], True),
    ("basketball", ["basketball", "nba", "wnba", "march madness"],
     "Great basketball movies include Hoosiers, Coach Carter, He Got Game, White Men Can't Jump, Love & "
     "Basketball, Hustle and Space Jam.",
     "The Last Dance, the 10-part series on Michael Jordan's Chicago Bulls, is the must-watch basketball "
     "documentary, along with Hoop Dreams.",
     [], True),
    ("football", ["football", "nfl", "american football", "college football", "super bowl"],
     "Great football movies include Remember the Titans, Rudy, Friday Night Lights, The Blind Side, Any Given "
     "Sunday and Invincible, and if you mean soccer, Bend It Like Beckham.",
     "The best football documentaries are NFL Films' A Football Life, HBO's Hard Knocks and Netflix's "
     "Quarterback and Last Chance U, and for soccer, Welcome to Wrexham.",
     ["soccer", "premier league", "champions league", "fantasy football"], True),
    ("soccer", ["soccer", "premier league", "champions league", "world cup", "mls", "la liga"],
     "Great soccer films include Bend It Like Beckham, Escape to Victory, The Damned United, Goal!, Shaolin "
     "Soccer and Next Goal Wins, and Ted Lasso is the feel-good series.",
     "The best soccer documentaries are Welcome to Wrexham, Sunderland 'Til I Die, All or Nothing: Manchester "
     "City and Diego Maradona.",
     ["rugby", "cricket"], True),
    ("hockey", ["hockey", "nhl"],
     "Great hockey movies include Miracle, about the 1980 US Olympic team, Slap Shot, The Mighty Ducks, Goon "
     "and Youngblood.",
     "The best hockey documentaries are Red Army, the Soviet side of the Cold War rivalry, and ESPN's Of "
     "Miracles and Men, about the 1980 Miracle on Ice.",
     [], True),
    ("boxing", ["boxing", "boxer", "boxers"],
     "Great boxing movies include Rocky, Raging Bull, Million Dollar Baby, Creed, Cinderella Man, The Fighter "
     "and Ali.",
     "When We Were Kings, about Muhammad Ali's 1974 Rumble in the Jungle with George Foreman, won the Oscar "
     "for best documentary.",
     ["boxing day", "dog", "dogs", "puppy", "shorts", "briefs", "underwear"], True),
    ("golf", ["golf", "golfer", "golfers", "golfing", "pga"],
     "Great golf movies include the comedies Caddyshack and Happy Gilmore, plus Tin Cup, The Legend of "
     "Bagger Vance, The Greatest Game Ever Played and The Phantom of the Open.",
     "Netflix's Full Swing follows top pros through a season on tour, and HBO's two-part Tiger tells Tiger "
     "Woods's story.",
     ["mini golf", "golf cart", "golf carts"], True),
    ("tennis", ["tennis", "wimbledon"],
     "Great tennis movies include King Richard, about the Williams sisters' father, Battle of the Sexes, Borg "
     "vs McEnroe, Challengers and Wimbledon.",
     "Netflix's Break Point follows players through a Grand Slam season, and Strokes of Genius relives the "
     "2008 Federer-Nadal Wimbledon final.",
     ["table tennis", "tennis elbow"], True),
    ("racing", ["formula 1", "formula one", "f1", "nascar", "car racing", "motor racing", "motorsport",
                "motorsports", "race car", "race cars", "racing driver", "racing drivers", "indycar", "indy 500",
                "le mans", "racing"],
     "Great racing movies include Rush, about the 1976 Formula 1 rivalry of James Hunt and Niki Lauda, Ford v "
     "Ferrari, F1 with Brad Pitt, Days of Thunder, Gran Turismo and the comedy Talladega Nights.",
     "Senna is one of the best sports documentaries ever made, and Netflix's Formula 1: Drive to Survive is "
     "the series that hooked a new generation of fans.",
     ["horse", "horses", "jockey", "jockeys", "bike", "bikes", "cycling", "greyhound", "greyhounds", "boat",
      "boats", "heart", "thoughts", "mind"], True),
    ("running", ["running", "runner", "runners", "marathon", "marathons", "track and field", "sprinter",
                 "sprinters", "ultramarathon", "ultramarathons", "jogging"],
     "Great running movies include Chariots of Fire, about two British sprinters at the 1924 Olympics, "
     "McFarland, USA, Without Limits, Race, about Jesse Owens, and Brittany Runs a Marathon.",
     "The best running documentaries are The Barkley Marathons: The Race That Eats Its Young, a cult "
     "favorite, and Free to Run, about how jogging went mainstream.",
     ["long running", "longest running", "running late", "running out", "movie marathon", "movie marathons",
      "film marathon", "tv marathon", "binge"], True),
    ("surfing", ["surf", "surfing", "surfer", "surfers", "big wave surfing"],
     "Great surf movies include Point Break, Blue Crush, Soul Surfer, Chasing Mavericks and Big Wednesday.",
     "The Endless Summer (1966) is the classic surf documentary, and Riding Giants tells the story of big-wave "
     "surfing.",
     ["surf the web", "surfing the web", "surf the internet", "surfing the internet", "channel surfing",
      "internet", "web"], True),
    ("skateboarding", ["skateboard", "skateboards", "skateboarding", "skateboarder", "skateboarders", "skater",
                       "skaters", "skate park", "skatepark", "skating"],
     "Great skateboarding films include Lords of Dogtown, Mid90s and Skate Kitchen.",
     "The best skateboarding documentaries are Dogtown and Z-Boys, about the 1970s California crew that "
     "invented modern skating, and the Oscar-nominated Minding the Gap.",
     ["ice skating", "figure skating", "figure skater", "figure skaters", "roller skating", "speed skating",
      "ice skater", "ice skaters"], True),
    ("cycling", ["cycling", "cyclist", "cyclists", "tour de france", "bike race", "bike races", "bike racing",
                 "bmx"],
     "Great cycling films include Breaking Away, American Flyers, Premium Rush and The Program, about Lance "
     "Armstrong, plus the BMX cult classic Rad.",
     "Netflix's Tour de France: Unchained goes inside the race, and Icarus, about doping in sport, won the "
     "Oscar for best documentary.",
     ["spin class", "indoor cycling"], True),
    ("wrestling", ["wrestling", "wrestler", "wrestlers", "wwe"],
     "Great wrestling movies include The Wrestler with Mickey Rourke, Foxcatcher, The Iron Claw, about the Von "
     "Erich family, Fighting with My Family, about WWE star Paige, and Vision Quest.",
     "Beyond the Mat is the classic pro wrestling documentary, and the Netflix comedy series GLOW is set in "
     "1980s women's wrestling.",
     ["sumo"], True),
    ("martial_arts", ["martial art", "martial arts", "karate", "kung fu", "judo", "taekwondo", "jiu jitsu", "mma",
                      "ufc", "kickboxing"],
     "Great martial arts movies include Enter the Dragon with Bruce Lee, Crouching Tiger, Hidden Dragon, The "
     "Karate Kid, Ip Man, The Raid, Rumble in the Bronx and Warrior, about MMA.",
     "Cobra Kai continues The Karate Kid as a hit series, and ESPN's Be Water tells Bruce Lee's story.",
     [], True),
    ("olympics", ["olympic", "olympics", "olympian", "olympians", "gymnast", "gymnasts", "gymnastics",
                  "figure skating", "figure skater", "ice skating", "ski jumping", "bobsled", "bobsleigh", "skiing",
                  "snowboarding"],
     "Great Olympic movies include Miracle, Cool Runnings, about Jamaica's first bobsled team, Chariots of "
     "Fire, I, Tonya, about figure skater Tonya Harding, Eddie the Eagle, Race and The Boys in the Boat.",
     "Icarus, which uncovered Russia's Olympic doping scheme, won the Oscar for best documentary, and "
     "Netflix's Athlete A covers the USA Gymnastics scandal.",
     [], True),
    ("climbing", ["climbing", "climber", "climbers", "rock climbing", "mountaineering", "mountaineer",
                  "mountaineers", "everest", "bouldering", "free solo"],
     "Free Solo, about Alex Honnold's rope-free climb of El Capitan, won the Oscar for best documentary, and "
     "The Dawn Wall, Meru, Touching the Void and 14 Peaks are just as gripping.",
     "For drama, Everest retells the 1996 disaster, and Cliffhanger and Vertical Limit are the action "
     "classics.",
     ["corporate ladder", "prices", "rates"], False),
    ("chess", ["chess"],
     "The Queen's Gambit is the chess series everyone loves, and the best chess films are Searching for Bobby "
     "Fischer, Pawn Sacrifice, about Fischer's 1972 match with Boris Spassky, and Queen of Katwe.",
     "Magnus follows Magnus Carlsen's rise to world champion, and the documentary Bobby Fischer Against the "
     "World covers Fischer's genius and decline.",
     [], False),
    ("horse_racing", ["horse racing", "horse race", "horse races", "racehorse", "racehorses", "jockey", "jockeys",
                      "kentucky derby", "triple crown", "thoroughbred", "thoroughbreds"],
     "Great horse racing movies include Seabiscuit, Secretariat, National Velvet, Dreamer and Phar Lap.",
     "HBO's Luck, with Dustin Hoffman, is a drama series set at a California racetrack.",
     [], False),
    ("cricket", ["cricket"],
     "Great cricket films include Lagaan, the Oscar-nominated Bollywood epic, 83, about India's 1983 World Cup "
     "win, and M.S. Dhoni: The Untold Story.",
     "Fire in Babylon is the great cricket documentary, about the West Indies teams of the 1970s and 80s.",
     ["jiminy", "insect", "insects", "bug", "bugs", "chirp", "chirping"], True),
    ("rugby", ["rugby"],
     "Invictus, about Nelson Mandela and South Africa's 1995 Rugby World Cup win, is the classic rugby film, "
     "and Forever Strong is a good underdog story.",
     "Netflix's Six Nations: Full Contact goes behind the scenes of rugby's Six Nations championship.",
     [], True),
    ("swimming", ["swimming", "swimmer", "swimmers"],
     "Good swimming films include The Swimmers, about Syrian refugee sisters Yusra and Sara Mardini, Nyad, "
     "about Diana Nyad's swim from Cuba to Florida, and Pride, about a Philadelphia swim team.",
     "HBO's The Weight of Gold, narrated by Michael Phelps, is a documentary about Olympians' mental health.",
     ["swimming pool", "swimming pools"], True),
    ("bowling", ["bowling", "ten pin bowling"],
     "Kingpin, with Woody Harrelson and Bill Murray, is the classic bowling comedy, and The Big Lebowski's "
     "bowling-alley scenes are legendary.",
     "The documentary A League of Ordinary Gentlemen follows pro bowlers trying to revive the sport.",
     ["cricket"], False),
    ("billiards", ["billiards", "pool hall", "pool player", "pool players", "snooker", "playing pool",
                   "shooting pool"],
     "The Hustler, with Paul Newman as Fast Eddie Felson, and its sequel The Color of Money, with Tom Cruise, "
     "are the classic pool films.",
     "", [], False),
    ("rowing", ["rowing", "rower", "rowers", "crew team"],
     "The Boys in the Boat, about the University of Washington crew that won gold at the 1936 Berlin Olympics, "
     "is the big rowing film, and The Social Network has a famous rowing race at Henley.",
     "", ["rowing machine", "rowing machines"], False),
    ("volleyball", ["volleyball", "beach volleyball"],
     "The Miracle Season, about an Iowa high school team, is the best-known volleyball film, and the anime "
     "Haikyu!! is a huge fan favorite.",
     "", [], False),
    ("lacrosse", ["lacrosse"],
     "Crooked Arrows, about a Native American high school team, is the best-known lacrosse film, and the "
     "sport's roots as a Haudenosaunee game are a big part of its story.",
     "", [], False),
    ("extreme_sports", ["extreme sport", "extreme sports", "action sports", "adrenaline sports"],
     "Great extreme sports films include Free Solo, about climbing El Capitan without ropes, Point Break, "
     "Lords of Dogtown and Riding Giants, and The Art of Flight is the snowboarding classic.",
     "", [], False),
    ("fishing", ["fishing", "fly fishing", "angling"],
     "Great fishing films include A River Runs Through It, about fly fishing in Montana, The Old Man and the "
     "Sea and Salmon Fishing in the Yemen.",
     "", ["phishing", "fishing for"], False),
    ("dance", ["dance", "dancing", "dancer", "dancers", "ballet", "ballroom", "hip hop dance"],
     "Great dance movies include Dirty Dancing, Footloose, Saturday Night Fever, Billy Elliot, Step Up, Black "
     "Swan, Center Stage and Save the Last Dance.",
     "For documentaries, First Position follows young ballet dancers to a big competition, and Pina is Wim "
     "Wenders's tribute to choreographer Pina Bausch.",
     ["first dance", "wedding", "weddings", "school dance", "prom", "dance party", "dance parties"], True),
    # Last: any sport or a fan of sports, for asks that name no sport ("I'm a big sports fan. Any good
    # movies?"). No weight, so the general list (sports.movies, 0.64) keeps "a sports movie".
    ("general", ["sport", "sports", "athlete", "athletes", "sportsman", "sportswoman", "sports fan",
                 "sports fans", "sports lover", "sports lovers", "underdog", "underdogs", "underdog story"],
     "Great sports movies include Rocky, Remember the Titans, Moneyball, Hoosiers, Miracle, Rudy, A League of "
     "Their Own, Cool Runnings, Creed and Ford v Ferrari.",
     "The Last Dance, about Michael Jordan's Chicago Bulls, and the Oscar winners Free Solo and Icarus are the "
     "standout sports documentaries.",
     ["sports bar", "sports bars", "sports car", "sports cars", "sports drink", "sports drinks", "sports bra",
      "sports bras", "sports betting", "sports injury", "sports injuries", "esports"], True, 0.05),
]


def _answer(films, docs, docs_lead):
    def answer(turn, ctx):
        focus = turn.focus or turn.text
        first, second = films, docs
        if docs and docs_lead and _DOC_ASK.search(" " + focus + " "):
            first, second = docs, films
        text = (first + " " + second).strip()
        if _YES_ASK.match(focus):
            text = "Yes! " + text
        return text
    return answer


ENTRIES = [
    {"id": "sports.screen." + sport,
     "any": phrases,
     "also": [_SCREEN],
     "not": _NOT + extra_not,
     # over the general sports-film lists (0.64), which name no film for most sports
     "weight": weight,
     "ask": "Have you seen any of these?",
     "answers": [_answer(films, docs, docs_lead)]}
    for sport, phrases, films, docs, extra_not, docs_lead, weight in [r + (0.1,) * (7 - len(r)) for r in _ROWS]
]
