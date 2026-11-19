"""Asks from fans on aspects the athlete and team bios (0.84) or the sport cells answer with the
wrong thing: why Jordan played baseball, LeBron against Jordan on titles, why Boston fans hate the
Yankees, Munich 1972, taking kids to a sports bar, finding a bar that shows an out-of-town team,
an easy sport for a newcomer to watch.

Entries that must beat a bio name both the subject and the aspect in two `also` groups and carry
weight 0.2 (0.87); the rest only beat generic cells. The rivalry rows need both teams named and a
rivalry or why word, so "When do the Red Sox play the Yankees?" stays a schedule ask; city asks
("What's the big rivalry in Boston?") stay with aspects_fan.py's city rows.
"""

_JORDAN = ["jordan", "michael jordan", "mj"]
_RIVAL_ASK = ["hate", "hates", "hated", "hating", "rival", "rivals", "rivalry", "rivalries", "feud", "beef",
              "why", "history", "bad blood", "dislike", "can not stand", "cannot stand", "big deal", "still",
              "curse", "vs", "versus", "against", "fans", "fan", "deal with"]
_BAR = ["sports bar", "sports bars", "bar", "bars", "pub", "pubs", "brewery", "breweries", "tavern", "taverns"]
_GAME = ["game", "games", "match", "matches", "sports", "watch", "watching", "super bowl", "fight", "fights",
         "playoff", "playoffs", "game day", "kickoff", "world cup"]

# (key, any, side A, side B, answer): the two teams of a famous rivalry and why it runs hot.
_PAIRS = [
    ("red_sox_yankees", ["red sox", "yankees", "yanks"], ["red sox", "boston", "fenway"],
     ["yankees", "yanks", "bronx bombers"],
     "It's baseball's fiercest rivalry, and it started with a sale: after the 1919 season the Red Sox sold Babe "
     "Ruth to the Yankees, who went on to win 27 World Series while Boston waited 86 years, the 'Curse of the "
     "Bambino'. The teams share a division and often chase the same playoff spot, and Boston's comeback from 0-3 "
     "down against New York in the 2004 playoffs only fed it."),
    ("lakers_celtics", ["lakers", "celtics"], ["lakers"], ["celtics"],
     "The Lakers and Celtics are the NBA's two most successful teams, with 17 and 18 titles, and they've met in "
     "the Finals 12 times: Bill Russell's Celtics beat Jerry West's Lakers again and again in the 1960s, Magic "
     "Johnson and Larry Bird split three Finals in the 1980s, and Kobe Bryant's Lakers and the Celtics traded "
     "titles in 2008 and 2010."),
    ("michigan_ohio_state", ["michigan", "wolverines", "ohio state", "buckeyes"], ["michigan", "wolverines"],
     ["ohio state", "buckeyes", "osu"],
     "Michigan against Ohio State, known simply as The Game, is college football's biggest rivalry: they've met "
     "every year since 1918, usually in the last regular-season game in late November, often with the Big Ten "
     "title or a playoff spot on the line. Fans take it so seriously that Ohio State students cross out the "
     "letter M on campus signs that week."),
    ("duke_unc", ["duke", "blue devils", "unc", "tar heels"], ["duke", "blue devils"],
     ["unc", "north carolina", "tar heels", "carolina"],
     "Duke against North Carolina is college basketball's fiercest rivalry: the campuses are about 10 miles apart "
     "on Tobacco Road, both are perennial title contenders with 11 national championships between them, and they "
     "play at least twice a year, including the regular-season finale. Duke students camp out for weeks in "
     "tents, 'Krzyzewskiville', for seats at Cameron Indoor Stadium."),
    ("bears_packers", ["bears", "packers"], ["bears"], ["packers"],
     "Bears against Packers is the NFL's oldest rivalry, first played in 1921, with more than 200 games since. "
     "They're two of the league's founding-era clubs, 200 miles apart, tied up with legends like George Halas "
     "and Vince Lombardi, and Green Bay pulled ahead in the all-time series in 2017 after decades behind."),
    ("liverpool_man_united", ["liverpool", "manchester united", "man united", "man utd"], ["liverpool"],
     ["manchester united", "man united", "man utd", "man u"],
     "Liverpool against Manchester United is English football's biggest rivalry: the country's two most "
     "successful clubs, with 20 league titles each, from two northern cities 35 miles apart whose rivalry goes "
     "back to the 1800s, when Manchester built a ship canal to bypass Liverpool's port."),
    ("dodgers_giants", ["dodgers", "giants"], ["dodgers"], ["giants"],
     "Dodgers against Giants is one of baseball's oldest rivalries, going back to the 1880s when both played in "
     "New York, Brooklyn against Manhattan. Both teams moved to California in 1958, Los Angeles and San "
     "Francisco, and took the feud with them, including Bobby Thomson's 1951 'Shot Heard 'Round the World'."),
]

ENTRIES = [
    {"id": "sports.rivalry.pair_%s" % key,
     "any": hits,
     "also": [side_a, side_b, _RIVAL_ASK],
     "not": ["ticket", "tickets", "schedule", "next game", "tonight", "score", "scores", "watch", "stream"],
     "weight": 0.2,  # a named team's bio scores 0.84
     "answers": [answer]}
    for key, hits, side_a, side_b, answer in _PAIRS
] + [
    {"id": "sports.olympics.munich_1972",
     "any": ["munich", "1972"],
     "also": [["olympic", "olympics", "massacre", "attack", "attacks", "hostage", "hostages", "israeli", "israel",
               "terror", "terrorist", "terrorists", "athletes", "black september"]],
     "not": ["spitz", "basketball", "beer", "oktoberfest", "bayern"],
     "weight": 0.2,
     "answers": ["At the 1972 Munich Olympics, gunmen from the Palestinian group Black September broke into the "
                 "Olympic Village and took members of Israel's team hostage. Eleven Israeli athletes and coaches "
                 "were killed, along with a West German police officer, after a failed rescue at an airfield. The "
                 "Games paused for a day of mourning, and the attack changed security at every Olympics since."]},

    {"id": "sports.figure_skating.judging_scandal",
     "any": ["scandal", "scandals", "controversy", "controversies", "controversial", "fixed", "rigged", "cheat",
             "cheated", "cheating", "corrupt", "corruption", "bias", "biased"],
     "also": [["skater", "skaters", "skating", "figure skating", "judge", "judges", "judging"],
              ["olympic", "olympics", "games", "ever", "biggest", "famous", "any", "have there been", "history",
               "medal", "medals", "salt lake", "2002"]],
     "weight": 0.2,  # figure_skating.fact (0.82) explains the scoring
     "answers": ["The biggest was Salt Lake City 2002: a French judge said she'd been pressured to favor the Russian "
                 "pair over Canadians Jamie Sale and David Pelletier, and the Canadians were given a second set of "
                 "gold medals. It led to the points-based scoring used today. More recently, Kamila Valieva's "
                 "positive doping test at Beijing 2022 held up the team event's medals for over two years."]},

    {"id": "sports.basketball.lebron_vs_jordan",
     "any": ["lebron", "lebron james"],
     "also": [_JORDAN,
              ["better", "best", "greatest", "goat", "vs", "versus", "or", "compare", "compared", "comparison", "rings",
               "championships", "titles", "argue", "argument", "debate", "who", "more"]],
     "weight": 0.2,  # LeBron's bio (0.84) is half of the comparison
     "answers": ["Michael Jordan won six NBA titles in six Finals trips with the Bulls, each with Finals MVP, plus five "
                 "MVPs. LeBron James has four titles from ten Finals, with Miami, Cleveland and the Lakers, plus four "
                 "MVPs and the all-time scoring record. Jordan's fans point to his perfect Finals record and his "
                 "peak; LeBron's to his longevity and all-round game."]},

    {"id": "sports.basketball.jordan_baseball",
     "any": ["baseball", "white sox", "barons", "birmingham barons"],
     "also": [_JORDAN,
              ["why", "did", "play", "played", "playing", "quit", "retire", "retired", "career", "how good", "switch",
               "switched", "minor league", "minors", "leave", "left"]],
     "not": ["spieth", "nike", "sneaker*", "shoe*", "brand"],
     "weight": 0.2,  # Jordan's bio (0.84) skips his baseball year
     "answers": ["Jordan retired from basketball in October 1993, after his third straight title, saying he'd lost "
                 "the drive, months after his father James was murdered; playing pro baseball had been his dad's "
                 "dream for him. He spent 1994 with the Birmingham Barons, a White Sox minor-league team, hitting "
                 ".202 with 30 steals, then returned to the Bulls in March 1995 with a two-word statement: 'I'm "
                 "back.'"]},

    {"id": "sports.basketball.jordan_number",
     "any": ["number", "numbers", "jersey", "jerseys", "23", "45"],
     "also": [_JORDAN, ["wear", "wore", "wearing", "why", "number", "jersey", "retired", "pick", "picked", "choose",
                        "chose"]],
     "not": ["nike", "sneaker*", "shoe*", "air jordan*", "jordans", "lebron"],
     "weight": 0.2,
     "answers": ["Jordan wore 23 for nearly all his career, picked in high school as roughly half of 45, his older "
                 "brother Larry's number, because he hoped to be at least half as good. He wore 45 for a while after "
                 "his 1995 comeback, and once 12, when his jersey was stolen before a 1990 game in Orlando. The Bulls "
                 "retired 23, and so did the Miami Heat, for whom he never played."]},

    {"id": "sports.basketball.best_player_now",
     "any": ["best player", "best players", "best basketball player", "top player", "top players", "mvp"],
     "also": [["nba", "basketball", "league"],
              ["right now", "now", "today", "currently", "these days", "this season", "at the moment",
               "in the world", "current"]],
     "not": ["all time", "ever", "goat", "history", "women", "wnba", "college", "ncaa", "fantasy"],
     "weight": 0.15,  # generic.live (0.80) only says to look it up
     "answers": ["Nikola Jokic and Shai Gilgeous-Alexander are the usual answers: Jokic, Denver's center, has three "
                 "MVP awards (2021, 2022, 2024) and runs the offense as a passer and scorer, while Gilgeous-Alexander "
                 "won the 2025 MVP, scoring title and championship with Oklahoma City. Giannis Antetokounmpo, Luka "
                 "Doncic and Victor Wembanyama fill out most top-five lists."]},

    {"id": "sports.fans.bar_with_kids",
     "any": ["kid", "kids", "child", "children", "toddler", "toddlers", "baby", "son", "daughter", "minors",
             "under 21", "teen", "teens", "teenager", "family friendly"],
     "also": [_BAR, ["bring", "take", "allowed", "okay", "ok", "can", "welcome"], _GAME],
     "weight": 0.1,
     "answers": ["Usually, yes, during the day and early evening: most sports bars that serve food let kids in with an "
                 "adult, especially for afternoon games, but many turn 21-plus after 8 or 9 p.m. or on big fight "
                 "nights. Call ahead to check, ask for a table away from the bar, and pick a family restaurant with "
                 "screens if it's a late or rowdy game."]},

    {"id": "sports.fans.bar_food",
     "any": ["order", "ordering", "food", "eat", "menu", "appetizer", "appetizers", "snack", "snacks"],
     "also": [_BAR, _GAME],
     "not": ["kid", "kids", "child", "children", "bring food", "own food", "tailgat*", "at home", "my place",
             "my house", "host*"],
     "weight": 0.1,
     "answers": ["Go for shareable plates that are easy to eat while you watch: a few big orders of wings in different "
                 "sauces, loaded nachos, sliders, and fries or onion rings for the table, plus a pitcher or bucket "
                 "deal for drinks. Order the first round before kickoff, when the kitchen gets slammed, and ask about "
                 "game-day specials, since most sports bars run them."]},

    {"id": "sports.fans.out_of_town_team_bar",
     "any": _BAR,
     "also": [["find", "finding", "where", "which", "shows", "show", "showing", "plays", "will have", "airs", "any"],
              ["my team", "my team's", "our team", "out of town", "out of state", "out of market", "far from home",
               "away from home", "but i am a", "i live in", "living in", "moved to", "just moved", "transplant",
               "expat", "back home", "home team", "away games"]],
     "weight": 0.1,
     "answers": ["Search your team's name plus 'bar' and your city, and check the team's official fan club site: most "
                 "NFL and big soccer clubs list 'backers' bars that show every game with the sound on. The city's "
                 "Reddit and Facebook groups for the team's fans are good bets too. Call ahead to confirm they'll "
                 "have your game on, since out-of-market games need packages like NFL Sunday Ticket."]},

    {"id": "sports.watching.easy_sport_newcomer",
     "any": ["easy", "easiest", "beginner", "beginners", "new to", "start with", "get into", "getting into",
             "simple", "simplest", "start watching", "never watched", "do not follow", "does not follow",
             "do not watch", "newbie", "newbies"],
     "also": [["sport", "sports"], ["watch", "watching", "follow", "following", "spectator", "fan", "fans"]],
     "not": ["play", "playing", "join", "kid*", "children", "workout", "exercise", "fitness", "lose weight"],
     "weight": 0.05,
     "answers": ["Start with a sport whose action is easy to follow, like basketball (score, defend, repeat, in about "
                 "two hours) or soccer (one tricky rule, offside, and a 90-minute clock that never stops). Pick a team "
                 "to root for, watch a big game such as a playoff or a World Cup match, where the stakes do the "
                 "explaining, and pick up the rules as they come up."]},

    {"id": "sports.boston.fenway_getting_there",
     "any": ["fenway", "fenway park"],
     "also": [["get to", "getting to", "get there", "how do i get", "subway", "train", "the t", "transit",
               "parking", "drive", "driving", "uber", "lyft", "directions", "station", "bus"]],
     "weight": 0.15,
     "answers": ["Take the T: Kenmore station on the Green Line (B, C and D trains) is a five-minute walk from Fenway, "
                 "and Fenway station on the D branch is close too. Driving is a hassle, with lots nearby charging $40 "
                 "or more on game days, so most fans take transit or get dropped off a few blocks away. Arrive an "
                 "hour early to walk Lansdowne and Jersey Streets."]},

    {"id": "sports.baseball.offseason_visit",
     "any": ["red sox", "yankees", "cubs", "dodgers", "mets", "braves", "astros", "phillies", "mariners", "padres",
             "orioles", "baseball game", "ball game", "mlb game"],
     "also": [["october", "november", "december", "january", "february", "winter", "offseason", "off season"],
              ["catch", "see", "watch", "go to", "attend", "tickets", "game", "visiting", "visit", "trip"]],
     "weight": 0.2,  # a team's bio (0.84) does not say when it plays
     "answers": ["Maybe: the regular season runs from late March to late September, so an October game means the "
                 "playoffs, and only if the team makes them; postseason tickets go on sale once a series is set and "
                 "cost far more. From November to February there are no games at all, but most ballparks run "
                 "stadium tours year-round."]},
]
