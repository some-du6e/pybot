"""Everyday asks from fans and parents watching sport that the sport x aspect cells miss: why the
Axel has an extra half turn, why tennis says "love", what a power play is, the famous doping
cases, a city's big rivalry, splitting a pay-per-view, dating an old racket.

SPORTS rows here extend sports defined elsewhere (no "names"): their facts are added after the
sport's own (modules/sports.py).
"""

_RIVAL = ["rival", "rivals", "rivalry", "rivalries", "derby", "derbies", "trash talk", "trash talking",
          "trash talks", "crosstown", "feud", "feuds", "grudge match*", "archrival*", "arch rival*"]
_BEIJING = ["beijing", "2008", "eight gold*", "8 gold*", "eight medals", "8 medals", "eight golds", "spitz",
            "8 for 8", "eight for eight"]
_DOPING = ("Russia's state-run doping program is probably the biggest: at Sochi 2014, anti-doping staff secretly "
           "swapped tainted urine samples for clean ones through a hole in the lab wall, and Russia was later "
           "barred from competing under its own flag. Ben Johnson was stripped of his 1988 100 m gold within "
           "days, and Marion Jones gave back her five medals from Sydney 2000.")
_RIVAL_NOT = ["kentucky derby", "epsom", "horse*", "demolition derby", "roller derby", "soap box derby",
              "derby hat*", "derby shoe*", "business rival*", "sibling*", "brother", "sister", "coworker*", "ex"]

# City or college -> its big sports rivalries. One entry each, gated on a rivalry word.
_CITY_RIVALRIES = [
    ("chicago", ["chicago", "chicagoan", "chicagoans", "wrigley", "wrigleyville"],
     "Baseball in Chicago means Cubs vs White Sox: the North Side club at Wrigley Field against the South "
     "Side club at Rate Field, and when they meet it's the Crosstown Classic. Football fans have an even "
     "older grudge, the Bears against the Green Bay Packers, going back to 1921."),
    ("new_york", ["new york", "nyc", "manhattan", "brooklyn", "bronx"],
     "New York's crosstown rivalry is the Yankees vs the Mets, the Subway Series, but the Yankees' fiercest rival "
     "is the Boston Red Sox. In hockey the Rangers, Islanders and Devils can't stand each other, and the Knicks' "
     "oldest rivals are the Boston Celtics."),
    ("boston", ["boston", "bostonian", "bostonians", "fenway"],
     "Boston's great rivalry is the Red Sox vs the New York Yankees, baseball's most famous feud, which peaked when "
     "Boston came back from 0-3 down in the 2004 playoffs. The Celtics vs the Los Angeles Lakers is the NBA's "
     "biggest rivalry, and the Bruins vs the Montreal Canadiens is one of hockey's oldest."),
    ("los_angeles", ["los angeles", "angelenos"],
     "In Los Angeles it's the Dodgers vs the San Francisco Giants, a feud the two clubs brought west from New York "
     "in 1958, and the Lakers vs the Boston Celtics, the NBA's most famous rivalry. In college sports, USC vs UCLA "
     "splits the city."),
    ("san_francisco", ["san francisco", "bay area", "oakland"],
     "The Bay Area's big one is the Giants vs the Los Angeles Dodgers, baseball's longest-running feud. For the "
     "49ers it's the Dallas Cowboys and Seattle Seahawks, and in college football Cal vs Stanford play the Big "
     "Game."),
    ("philadelphia", ["philadelphia", "philly"],
     "Philadelphia's fiercest rivalry is the Eagles vs the Dallas Cowboys, with the New York Giants close behind. "
     "In hockey it's the Flyers vs the Pittsburgh Penguins, and in baseball the Phillies vs the New York Mets."),
    ("dallas", ["dallas", "dfw", "fort worth"],
     "In Dallas it's the Cowboys vs their NFC East rivals, above all the Philadelphia Eagles, with the Giants and "
     "Washington close behind. The city also hosts college football's Red River Rivalry, Texas vs Oklahoma, every "
     "October at the Cotton Bowl during the State Fair."),
    ("green_bay", ["green bay", "wisconsin", "milwaukee"],
     "For Wisconsin it's the Packers vs the Chicago Bears, the NFL's oldest rivalry, played since 1921, with the "
     "Minnesota Vikings a close second. In baseball, Brewers fans save their loudest boos for the Chicago Cubs."),
    ("pittsburgh", ["pittsburgh", "pittsburghers"],
     "Pittsburgh's big ones are the Steelers vs the Baltimore Ravens, the AFC North's most physical rivalry, and "
     "the Penguins vs the Philadelphia Flyers, the Battle of Pennsylvania."),
    ("detroit", ["detroit"],
     "Detroit fans still talk about the Red Wings vs the Colorado Avalanche brawls of the late 1990s and the "
     "Original Six feud with the Chicago Blackhawks. The Lions' rivals are the Packers, Bears and Vikings, and "
     "college fans live for Michigan vs Ohio State."),
    ("st_louis", ["st louis", "saint louis"],
     "St. Louis's great rivalry is the Cardinals vs the Chicago Cubs, one of baseball's oldest, with fans of both "
     "packing each other's ballparks."),
    ("toronto_montreal", ["toronto", "montreal"],
     "In Canada the classic is the Toronto Maple Leafs vs the Montreal Canadiens, hockey's oldest rivalry, going "
     "back to 1917; between them the two clubs have 37 Stanley Cups."),
    ("alberta", ["edmonton", "calgary", "alberta"],
     "Alberta's rivalry is the Battle of Alberta, the Edmonton Oilers vs the Calgary Flames, which hit its peak in "
     "the 1980s when the two met in the playoffs year after year."),
    ("ohio_michigan", ["ohio state", "columbus", "buckeye", "buckeyes", "ann arbor", "wolverines",
                       "university of michigan"],
     "The big one is Ohio State vs Michigan, known simply as The Game: played since 1897, usually on the last "
     "Saturday of the regular season in late November, and the biggest rivalry in college football."),
    ("alabama_auburn", ["alabama", "auburn", "tuscaloosa"],
     "In Alabama it's the Iron Bowl, Alabama vs Auburn, played every November and so heated that families split "
     "down the middle. Alabama's other big rival is Tennessee, the Third Saturday in October game."),
    ("north_carolina", ["duke", "unc", "chapel hill", "durham", "tar heels", "tar heel", "north carolina"],
     "It's Duke vs North Carolina in basketball: two powerhouse programs about 10 miles apart, and their two games "
     "a season are some of the loudest nights in sport."),
    ("manchester", ["manchester"],
     "In Manchester it's United vs City, the Manchester derby, and United vs Liverpool, England's biggest "
     "rivalry, between the two most successful clubs in English football."),
    ("liverpool", ["liverpool", "merseyside"],
     "Liverpool's local rivalry is the Merseyside derby against Everton, across Stanley Park, and its biggest is "
     "Liverpool vs Manchester United, England's two most successful clubs."),
    ("london", ["london"],
     "London's biggest is the North London derby, Arsenal vs Tottenham Hotspur. Chelsea vs Tottenham is nearly as "
     "bitter, and West Ham vs Millwall is the fiercest in the East End."),
    ("spain", ["madrid", "barcelona"],
     "Spain's biggest rivalry is El Clasico, Real Madrid vs Barcelona, one of the most-watched club games in the "
     "world. In the capital, Real vs Atletico is the Madrid derby, and Barcelona's local rival is Espanyol."),
    ("milan", ["milan", "milano"],
     "In Milan it's AC Milan vs Inter, the Derby della Madonnina: the two clubs share the San Siro stadium and the "
     "city splits right down the middle."),
    ("rome", ["rome", "roma", "lazio"],
     "Rome's rivalry is the Derby della Capitale, AS Roma vs Lazio, at the shared Stadio Olimpico, one of the most "
     "intense derbies in Europe."),
    ("glasgow", ["glasgow"],
     "Glasgow's rivalry is the Old Firm, Celtic vs Rangers, one of the oldest and fiercest in world football, "
     "between two clubs that have won nearly every Scottish title."),
    ("buenos_aires", ["buenos aires"],
     "In Buenos Aires it's the Superclasico, Boca Juniors vs River Plate, famous for the noise at Boca's La Bombonera "
     "stadium and often called the most passionate rivalry in football."),
]

ENTRIES = [
    {"id": "sports.rivalry.city_%s" % key,
     "any": names,
     "also": [_RIVAL],
     "not": _RIVAL_NOT,
     "answers": [answer]}
    for key, names, answer in _CITY_RIVALRIES
] + [
    {"id": "sports.cycling.tour_de_france",
     "any": ["tour de france", "yellow jersey", "maillot jaune", "polka dot jersey", "green jersey"],
     "not": ["fashion", "outfit", "costume", "who won", "who has won", "who will win", "who is winning",
             "winners", "last year", "this year", "most wins", "most titles", "ever won", "armstrong"],
     "answers": ["It's a three-week race every July, split into 21 daily stages (flat sprints, mountains and time "
                 "trials) that add up to about 3,400 km. Each rider's stage times are added together and the smallest "
                 "total in Paris wins; the current overall leader rides in the yellow jersey, while the green, "
                 "polka-dot and white jerseys reward sprinters, climbers and young riders."]},

    {"id": "sports.skating.axel_half_turn",
     "any": ["axel", "axels"],
     "also": [["half", "rotation", "rotations", "turn", "turns", "revolution*", "spin", "spins", "3 5", "2 5", "1 5",
               "extra", "why", "hard", "harder", "hardest", "difficult", "different", "jump", "jumps"]],
     "answers": ["Every figure skating jump lands going backward, but the Axel is the only one launched while skating "
                 "forward, so the skater has to turn half a rotation more to come down facing the right way. That's "
                 "why a triple Axel is really 3.5 turns and the toughest of the six jumps; Ilia Malinin landed the "
                 "first quad, 4.5 turns, in 2022."]},

    {"id": "sports.tennis.love_zero",
     "any": ["love mean*", "love instead", "love for zero", "zero love", "say love", "says love", "saying love",
             "call it love", "called love", "call zero love", "calls zero love", "love all", "love 15", "15 love",
             "love fifteen", "fifteen love", "30 love", "40 love", "thirty love", "forty love", "love game",
             "means love", "why love", "word love", "term love", "love in tennis", "love stand*", "use love",
             "uses love"],
     "answers": ["In tennis, 'love' means zero. Its origin is a mystery: one popular story says it comes from the "
                 "French l'oeuf, 'the egg', for the shape of a zero, and another says a player with no points is "
                 "playing 'for love', for nothing. Scoring then runs 15, 30, 40 and game, with deuce at 40-40."]},

    {"id": "sports.tennis.scoring_15_30_40",
     "any": ["15 30 40", "15 30 and 40", "fifteen thirty forty", "15 30 45", "go to 40", "goes to 40", "skip 45",
             "skips 45", "instead of 45", "40 instead", "jumps to 40", "jump to 40", "why 40", "not 45",
             "count by 15", "counts by 15", "15 points"],
     "also": [["tennis", "score", "scores", "scoring", "point", "points", "game", "games", "deuce"]],
     "answers": ["Nobody knows for certain, but the favorite theory is that medieval players scored on a clock face, "
                 "moving the hand a quarter turn per point: 15, 30, 45 and then the full hour for the game. 45 was "
                 "probably cut to 40 so deuce could be played out before the hand came round, and 'love' for zero "
                 "may come from l'oeuf, French for egg."]},

    {"id": "sports.hockey.power_play",
     "any": ["power play", "power plays", "powerplay", "powerplays", "penalty kill", "penalty killing",
             "shorthanded", "short handed", "man advantage"],
     "also": [["hockey", "nhl", "penalty", "penalties", "penalty box", "sin bin", "ice", "puck", "skater", "skaters",
               "goal", "goals", "minutes", "minute", "team", "teams", "buddy", "game", "mean", "means"]],
     "not": ["cricket", "politics", "political", "office", "relationship*", "negotiat*", "video game*"],
     "answers": ["When a player is sent to the penalty box, their team must play a skater short, usually four against "
                 "five, and the side with the extra player is 'on the power play'. It lasts for the length of the "
                 "penalty, typically two minutes, and ends early if the team with the advantage scores; the "
                 "shorthanded side is 'killing the penalty'."]},

    {"id": "sports.hockey.penalties",
     "any": ["penalty", "penalties", "penalty box", "sin bin", "two minute*", "five minute*", "minor penalty",
             "major penalty", "misconduct"],
     "also": [["hockey", "nhl", "puck", "skater", "skaters", "rink"]],
     # A named penalty ("What's a hooking penalty?") wants its definition: the glossary's.
     "not": ["power play", "power plays", "soccer", "nfl", "rugby", "field hockey", "penalty kick*", "penalty shot*",
             "shootout*", "fine", "fines", "tax", "taxes", "speeding", "hooking", "slashing", "tripping",
             "high sticking", "cross checking", "boarding", "roughing", "holding", "interference", "icing",
             "offside", "charging", "spearing", "elbowing", "kneeing"],
     "answers": ["Most hockey penalties are two-minute minors for tripping, hooking, slashing, holding, interference, "
                 "roughing or high-sticking, and the player sits in the penalty box while his team plays a man short. "
                 "Fighting and dangerous hits like boarding draw five-minute majors, and a high stick that draws "
                 "blood is a four-minute double minor."]},

    {"id": "sports.olympics.doping_cases",
     "any": ["doping", "doped", "steroid", "steroids", "drug cheat*", "performance enhancing", "peds",
             "banned substance*", "drug test*", "failed test*", "failed a test", "drug scandal*"],
     "also": [["olympic", "olympics", "olympian", "olympians", "games", "medal", "medals", "gold"]],
     "not": ["tour de france", "armstrong", "baseball", "mlb", "nfl", "nba", "video game*", "pain", "doctor",
             "prescription", "asthma", "acne"],
     "answers": [_DOPING]},

    {"id": "sports.olympics.phelps_2008",
     "any": ["phelps*"] + _BEIJING,
     "also": [["phelps*"], _BEIJING],
     "weight": 0.1,  # Phelps and Beijing named: beats his general bio (0.84)
     "answers": ["In Beijing in 2008, Phelps entered eight events and won gold in every one, beating the seven golds "
                 "Mark Spitz took at Munich 1972, the record for a single Olympics. He broke the world record in seven "
                 "of them, and two wins were razor-close: the 100 m butterfly by 0.01 seconds and the 4x100 m "
                 "freestyle relay, rescued by Jason Lezak's anchor leg."]},

    {"id": "sports.watch.ppv_home_split",
     "any": ["pay per view", "ppv", "ppvs"],
     "also": [["split", "chip in", "share", "sharing", "friends", "buddies", "guests", "party", "my place",
               "my house", "at home", "host", "hosting", "group", "legal", "allowed"]],
     "answers": ["Yes, that's fine: buying a fight and watching it at your place with friends who chip in counts as a "
                 "private viewing. What you can't do is charge people admission or show it in a bar, restaurant or "
                 "other public venue, which needs a commercial license."]},

    {"id": "sports.watch.sports_bar_big_night",
     "any": ["sports bar", "sports bars", "bar", "pub", "brewery"],
     "also": [["reserve", "reservation", "reservations", "book", "booking", "table", "tables", "call ahead",
               "show up early", "get there early", "arrive early", "how early", "seats", "seat", "cover charge",
               "walk in"],
              ["fight", "fights", "game", "big game", "match", "super bowl", "ufc", "boxing", "final", "finals",
               "playoff", "playoffs", "world cup", "march madness", "fight night", "game day"]],
     "not": ["bar exam", "bar mitzvah", "bat mitzvah", "candy bar", "granola bar", "pull up bar", "salad bar"],
     "answers": ["Ring the bar a few days before: on big fight or game nights lots of places book tables, sometimes "
                 "with a minimum spend or a cover charge at the door. If it's first come, first served, be there well "
                 "before the main event (two hours isn't too early for a group), and grab seats facing a screen that "
                 "has the commentary on."],
     "ask": ""},

    {"id": "sports.college.campus_game_visit",
     "any": ["game", "games", "game day", "gameday", "football game", "football games", "basketball game",
             "basketball games", "home game", "home games"],
     "also": [["campus", "college", "university", "alma mater", "freshman", "freshmen", "dorm", "parents weekend",
               "family weekend"],
              ["visit", "visiting", "catch", "see", "attend", "attending", "go to", "tickets", "worth", "which"]],
     "not": ["video game*", "board game*", "drinking game*", "card game*", "esports", "online", "app", "apps",
             "study", "class", "classes", "party", "parties", "icebreaker*", "play"],
     "answers": ["The big event is a home football game on a fall Saturday: pick a conference or rivalry game, buy "
                 "tickets early from the athletics website since those sell out, and arrive a few hours before "
                 "kickoff for the tailgates and the band. In winter a home basketball game is cheaper, easier to "
                 "get into and just as loud."]},

    {"id": "sports.collecting.vintage_racket_date",
     "any": ["racket", "rackets", "racquet", "racquets"],
     "also": [["old", "vintage", "antique", "wooden", "wood", "grandpa", "grandfather", "grandparents", "attic",
               "estate sale", "thrift", "garage sale", "basement"],
              ["date", "dating", "decade", "how old", "age", "era", "year", "years", "when was", "when it was",
               "worth", "value", "valuable", "collectible", "sell"]],
     "not": ["replace", "replacing", "upgrade", "new racket", "restring*", "string tension", "grip size",
             "years old and", "year old"],
     "answers": ["Start with the maker's stamp and model name on the throat or handle, which you can look up. Solid "
                 "one-piece wood usually means before the 1930s; frames glued from thin layers of wood were the "
                 "standard from then through the 1970s; steel or aluminum frames appeared in the late 1960s; and "
                 "graphite pushed wood out in the early 1980s. A wooden press sold with it also points to before "
                 "1980."]},

    {"id": "sports.collecting.memorabilia_value",
     "any": ["memorabilia", "baseball card*", "trading card*", "sports card*", "football card*", "basketball card*",
             "hockey card*", "rookie card*", "signed ball*", "signed baseball*", "signed jersey*", "game worn",
             "game used", "autograph", "autographs", "autographed"],
     "also": [["worth", "value", "valuable", "appraise", "appraised", "appraisal", "sell", "selling", "price",
               "authentic", "authenticate", "authenticated", "real", "fake", "grade", "graded", "grading",
               "how much"]],
     "answers": ["Value comes down to rarity, condition and proof that it's genuine. Look up recently sold prices, not "
                 "asking prices, on eBay or in Heritage and Goldin auction results, and before selling anything that "
                 "might be worth more than a few hundred dollars, get cards graded by PSA, Beckett or SGC and "
                 "autographs checked by PSA/DNA, JSA or Beckett."]},

    {"id": "sports.basketball.jordan_nike_money",
     "any": ["jordan brand", "nike deal", "nike", "air jordan", "air jordans", "jordans", "sneaker", "sneakers",
             "shoe deal", "endorsement*"],
     "also": [["jordan", "michael jordan", "mj"],
              ["make", "makes", "made", "earn", "earns", "earned", "paid", "money", "royalty", "royalties", "worth",
               "income", "per year", "a year", "each year", "how much"]],
     "weight": 0.2,  # Jordan, Nike and money all named: beats his general bio (0.84)
     "not": ["cost", "costs", "price", "prices", "buy", "buying", "worth it", "size", "sizes", "sizing", "resell*",
             "resale", "retail", "fake", "real", "legit", "clean", "cleaning"],
     "answers": ["His deal gives him around a 5% cut of Jordan Brand sales, now over $6 billion a year, which Forbes "
                 "put at about $256 million for him in 2022 alone. His salary over his entire NBA career added up to "
                 "only about $94 million, so the shoes have paid him many times what basketball did."]},
]

SPORTS = [
    {"id": "olympics",
     "facts": [
         # How testing works goes before the famous cases, which "doping" and "steroids" would also match.
         ([r"(?<!failed a )(?<!failed )(?<!fail a )(?<!fails a )(drug|doping|dope) (test|tests|testing|tested|testers|"
           r"control|controls|check|checks)",
           r"(how|what) (do|does|did|can) (they|officials|testers|the ioc|wada|anyone) (\w+ ){0,3}(catch|test|"
           r"detect)", r"(catch|caught|detect|detected) (\w+ ){0,4}(cheat\w*|dop\w*|drugs?|steroids?)",
           r"\b(wada|anti doping|antidoping)\b"],
          "Athletes give urine and sometimes blood samples, both after events and in surprise tests at home or "
          "in training, since top athletes must tell testers where they'll be for one hour every day. Samples are "
          "frozen and can be retested for up to ten years as methods improve, and a biological passport tracks "
          "each athlete's blood values over time to catch doping no single test would."),
         ([r"\b(doping|doped|steroids?|drug (cheats?|tests?|scandals?)|performance enhancing|banned substances?)\b"],
          _DOPING)]},
    {"id": "track",
     "facts": [([r"olympic records?\b.*\b(100|hundred)\b", r"\b(100|hundred) ?(m|meters?|metres?|meter dash|dash)\b.*"
                 r"olympic records?"],
                "Usain Bolt holds the men's Olympic 100 m record, 9.63 seconds, from the London 2012 final; his "
                "world record of 9.58 came at the 2009 World Championships in Berlin. The women's Olympic record is "
                "10.61 seconds, set by Elaine Thompson-Herah at Tokyo 2020.")]},
]
