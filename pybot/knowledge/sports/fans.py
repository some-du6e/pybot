"""Being a sports fan when no one sport is named: backing local and school teams, choosing a team,
going to more games, keeping up with scores, getting a partner interested, the most passionate
fans, the greatest athletes, careers in sport, watch parties and sports-themed parties, trivia,
getting involved locally, and the bot's own favorite sport. general.py holds the rest of the
sport-in-general entries (streaming, apps, movies, gifts, the most watched events)."""

_SPORTY = ["sport", "sports", "game", "games", "team", "teams", "fan", "fans", "match", "matches", "season",
           "nfl", "nba", "mlb", "nhl", "mls", "soccer", "football", "basketball", "baseball", "hockey", "athletes"]
_WORK = ["project", "projects", "coworker*", "employee*", "staff", "hire", "hiring", "manager", "managers",
         "interview*", "office", "department", "group project"]

ENTRIES = [
    {"id": "sports.fans.support_local",
     "any": ["support my local", "support our local", "support local", "support the local", "support the team*",
             "support my team*", "support our team*", "support them more", "show my support", "show our support",
             "show support", "be a better fan", "better supporter", "get behind the team*", "booster club*"],
     "also": [["team", "teams", "sport", "sports", "club", "clubs", "athletes", "high school", "players", "fan", "fans"]],
     "not": _WORK + ["business*", "shop*", "restaurant*", "farmer*", "artist*", "charity", "charities"],
     "answers": ["Go to games, including the less glamorous ones, and bring friends, since ticket sales and a loud "
                 "crowd matter most. Buy gear from the team store, follow and share their posts, and for school and "
                 "youth teams, join the booster club, help at the concession stand or sponsor them through your "
                 "work."],
     "ask": "Which team do you cheer for?"},
    {"id": "sports.fans.pick_team",
     "any": ["team to support", "team to follow", "team to root for", "team to cheer for", "teams to support",
             "teams to follow", "pick a team", "choose a team", "picking a team", "choosing a team",
             "which team should i", "team should i support", "team should i follow", "team should i root for",
             "adopt a team", "find a team to", "find a team to support", "find a team to follow",
             "find a local team to support", "find a local team to follow", "local team to support",
             "local team to follow", "local team to root for", "local team to cheer for"],
     "also": [_SPORTY + ["root", "cheer", "follow", "support"]],
     "not": _WORK + ["join", "joining", "play on", "play for", "tryout*", "try out"],
     "answers": ["Start local: a team in your city makes it easy to go to games and share the ups and downs with "
                 "neighbors, which is how most fans choose. Otherwise follow a player you love, a style of play you "
                 "enjoy or an underdog with a good story, and watch a few games before you commit. Once you pick, "
                 "stick with them through the bad seasons."],
     "ask": "Which sport are you thinking of following?"},
    {"id": "sports.fans.attend_games",
     "any": ["attend more", "attending more", "go to more", "going to more", "more local games", "local games",
             "games in person", "go to games", "going to games", "attend games", "attending games", "see more games"],
     "also": [["game", "games", "match", "matches", "team", "teams", "sports"]],
     "not": ["video game*", "board game*", "concert*", "show*", "theater", "theatre", "play date*"],
     "answers": ["Check the team's schedule for weeknight games, which are cheaper and less crowded, and try "
                 "minor-league, college and high school games, which cost far less than the pros and are great fun. "
                 "Ticket packs or season tickets save money, and arriving early for warm-ups and easy parking makes "
                 "the day better."]},
    {"id": "sports.fans.local_teams",
     "any": ["local team*", "local sports team*", "teams in my area", "teams in the area", "teams near me",
             "teams in my city", "teams in my town", "teams in town", "teams around here", "games in my area",
             "games in the area", "games in my town", "games in my city", "find out about games",
             "local sports", "local pro team*", "hometown team*"],
     "also": [["watch", "watching", "check out", "recommend", "suggest", "follow", "find", "see", "games", "game",
               "schedule", "tickets", "fan", "fans", "which", "what"]],
     "not": _WORK + ["join", "joining", "play on", "play for", "tryout*", "try out", "sponsor*", "coach*", "volunteer*"],
     "answers": ["Search your city's name with 'sports teams' to see the pro, minor-league and college teams nearby, "
                 "then check their websites or apps for schedules and tickets. Minor-league baseball and hockey, "
                 "college games and local high school teams are cheap, fun and easy to get into, and your local "
                 "paper or TV station lists the week's games."],
     "ask": "Which sports do you like to watch?"},
    {"id": "sports.fans.meet_fans",
     "any": ["meet other fans", "meet fellow fans", "meet other sports fans", "meet sports fans", "other fans of",
             "fan club*", "supporters club*", "supporters group*", "fan group*", "fellow fans", "fans like me",
             "other fans in my", "find other fans"],
     "also": [_SPORTY],
     "answers": ["Join your team's official fan club or a supporters' group, which often hold watch parties at a "
                 "local bar, and look on Meetup, Facebook groups and Reddit for your team's fans in your city. Going "
                 "to games and to the same sports bar on game days is the easiest way to become one of the "
                 "regulars."]},
    {"id": "sports.fans.best_to_watch",
     "any": ["most exciting sport*", "most exciting to watch", "most fun to watch", "most fun sport* to watch",
             "best sport to watch", "best sports to watch", "good sport to watch", "good sports to watch",
             "sport to watch", "sports to watch", "best to watch live", "fun to watch live", "most entertaining sport*",
             "best sport to see live", "most exciting game*"],
     "not": ["with my kids", "for kids", "play", "playing", "workout", "exercise", "your favorite", "do you like",
             "you enjoy"],
     "answers": ["On TV, it's hard to beat a World Cup match, NBA playoff basketball or the last minutes of a close NFL "
                 "game, and live, hockey is often called the best sport to see in person for its speed and noise. "
                 "Tennis Grand Slams, Formula 1 and the Olympics are great to follow too."],
     "ask": "What do you usually watch?"},
    {"id": "sports.fans.home_or_stadium",
     "any": ["at home or at the stadium", "at the stadium or at home", "at home or in person", "in person or at home",
             "in person or on tv", "on tv or in person", "live or on tv", "on tv or live", "stadium or at home",
             "at home or the stadium", "stadium or on tv", "watching at home or", "watch at home or"],
     "also": [_SPORTY + ["stadium", "arena", "ballpark"]],
     "answers": ["At the stadium you get the atmosphere, the crowd and a view of the whole field, which is unbeatable "
                 "for big games, but it costs more. At home you see every play up close with replays and commentary "
                 "for a fraction of the price. Many fans go to a few games a season and watch the rest at home or at "
                 "a sports bar."]},
    {"id": "sports.fans.athlete_pay",
     "any": ["paid so much", "paid too much", "get paid so much", "make so much money", "overpaid", "earn so much",
             "salaries so high", "salaries are so high", "salaries too high", "paid millions", "make millions",
             "earn millions"],
     "also": [["athlete", "athletes", "player", "players", "sport", "sports", "nba", "nfl", "mlb", "nhl", "soccer",
               "football", "basketball", "baseball"]],
     "answers": ["Top athletes earn so much because only a few hundred people can do what they do, and leagues make "
                 "billions from TV deals, tickets and sponsors, which players' unions win a large share of. Careers "
                 "are short, often just a few years, and most athletes in smaller sports or the minor leagues earn "
                 "modest pay."]},
    {"id": "sports.fans.keep_up",
     "any": ["keep up with", "keep track of", "stay up to date", "stay updated", "stay on top of", "follow the scores",
             "follow all the", "keep up to date"],
     "also": [["score", "scores", "sports", "results", "standings", "my team", "my teams", "games", "league", "leagues",
               "sports news"]],
     "not": ["homework", "grades", "bills", "emails", "email", "work", "news in general"],
     "answers": ["Turn on alerts in the ESPN or theScore app for your teams, which push live scores, final results and "
                 "big news, and follow your teams on social media for highlights. For deeper coverage, try The "
                 "Athletic or a daily sports newsletter, and each league's own app has the most detail."]},
    {"id": "sports.fans.partner_interest",
     "any": ["get them interested", "get her interested", "get him interested", "get my partner interested",
             "get my wife interested", "get my husband interested", "get my girlfriend interested",
             "get my boyfriend interested", "is not into sports", "are not into sports", "not a sports fan",
             "not a fan of sports", "does not like sports", "do not like sports", "hates sports", "hate sports",
             "is not a sports fan"],
     "also": [["sport", "sports", "game", "games", "team", "football", "soccer", "basketball", "baseball", "hockey"]],
     "answers": ["Make it social rather than technical: watch a big game together with good food and friends, explain "
                 "the basics during breaks, and pick a team or player with a story they'll care about. A live game "
                 "often wins people over with the atmosphere, and doing something they love in return keeps it "
                 "fair."]},
    {"id": "sports.fans.passionate",
     "any": ["most passionate fan*", "most loyal fan*", "best fans", "craziest fans", "loudest fans",
             "most dedicated fan*", "most devoted fan*", "biggest fan bases", "largest fan bases", "best fan base",
             "biggest fanbase*", "most passionate supporters"],
     "answers": ["Soccer fans are usually called the most passionate, from Argentina's Boca Juniors and Brazil's "
                 "derbies to Europe's singing ultras, and college football crowds in the US are famously loud. "
                 "Cricket fans in India and Pakistan, Green Bay Packers fans, who own their team, and New Zealand's "
                 "rugby fans are on most lists too."]},
    {"id": "sports.fans.greatest_athlete",
     "any": ["greatest athlete*", "best athlete*", "greatest sportsman", "greatest sportsmen", "greatest sportsperson",
             "greatest sports star*", "best sportsman", "best sportsperson", "athlete of all time",
             "athletes of all time", "greatest sports figure*"],
     "not": ["female", "women", "woman", "girl", "girls", "high school", "my son", "my daughter", "student"],
     "answers": ["Michael Jordan topped ESPN's list of the 20th century's greatest athletes, ahead of Babe Ruth and "
                 "Muhammad Ali, and Pele, Usain Bolt, Michael Phelps, Serena Williams and Wayne Gretzky are in every "
                 "debate. Jim Thorpe, who won Olympic gold and played pro football and baseball, is often called the "
                 "most versatile ever."]},
    {"id": "sports.fans.career",
     "any": ["job in sports", "jobs in sports", "career in sports", "careers in sports", "sports industry",
             "work in sports", "working in sports", "sports career*", "sports job*", "sports management",
             "sports marketing", "sports journalism", "sports journalist*", "sports broadcasting", "job in the sports",
             "career in the sports"],
     "answers": ["Sports jobs go well beyond playing: team marketing, ticket sales, social media, journalism and "
                 "broadcasting, analytics, event management, coaching, athletic training and sports medicine. Most "
                 "people get in through internships or volunteering with teams and events, a degree in sports "
                 "management, communications or kinesiology helps, and networking matters a lot."],
     "ask": "Which side of sports interests you most?"},
    {"id": "sports.fans.watch_party",
     "any": ["watch party", "viewing party", "super bowl party", "game day party", "gameday party", "football party",
             "world cup party", "big game party", "superbowl party", "playoff party"],
     "not": ["movie*", "film*", "tv show*", "oscars", "award show*", "netflix"],
     "answers": ["Set up the TV where everyone can see it, decorate in the teams' colors, and serve easy finger food "
                 "like wings, sliders, nachos, chili and dips, with drinks in coolers so nobody misses a play. Add fun "
                 "with a squares pool or prediction cards for small prizes, and ask guests to wear their team's "
                 "jersey."],
     "ask": "How many people are you expecting?"},
    {"id": "sports.fans.themed_party",
     "any": ["sports themed party", "sports themed birthday", "sports party", "sports birthday", "sports theme*"],
     "not": ["watch party", "viewing party", "super bowl", "world cup"],
     "weight": 0.1,   # a named sports theme beats the general kids' party list (0.66)
     "answers": ["Decorate with jerseys, pennants and balls, and set up game stations like a penalty shootout, a "
                 "basketball hoop, relay races or a mini obstacle course. Hand out medals or trophies as favors, serve "
                 "stadium food like hot dogs, popcorn and cupcakes iced like balls, and ask guests to wear their "
                 "favorite team's jersey."],
     "ask": "How old is the birthday kid?"},
    {"id": "sports.fans.trivia",
     "any": ["sports trivia", "sports fact*", "fun fact* about sport*", "interesting fact* about sport*",
             "trivia about sport*", "sports quiz*", "fun sports fact*", "sports trivia question*"],
     "weight": 0.15,   # over the examples module's popular-sports list (0.52 to 0.62)
     "answers": ["Here are a few: golf is the only sport played on the moon, by astronaut Alan Shepard in 1971, a "
                 "baseball has exactly 108 double stitches, and the Olympic rings' colors, with the white background, "
                 "include a color from every national flag of 1913, when they were designed. Want trivia about a "
                 "particular sport?"]},
    {"id": "sports.fans.community",
     "any": ["involved in local sports", "involved in my community's sports", "involved in community sports",
             "involved in sports", "involved with sports", "community sports", "local sports scene",
             "involved in youth sports", "involved in my local sports", "involved in the local sports"],
     "weight": 0.15,   # over the examples module's popular-sports list
     "answers": ["Volunteer: youth leagues always need coaches, referees, scorekeepers and team parents, and you don't "
                 "need to be an expert. You can also join an adult rec league, help a booster club or fundraiser, or "
                 "simply go to local high school and college games, which teams really appreciate."],
     "ask": "Would you rather play, coach or help behind the scenes?"},
    {"id": "sports.team.health",
     "any": ["team sport*", "playing on a team", "being on a team"],
     "also": [["health", "healthy", "fitness", "fit", "heart", "body", "physical", "weight", "bones"]],
     "not": ["work", "office", "job", "injur*"],
     "answers": ["Team sports give you a mix of running, jumping and quick changes of direction that builds heart and "
                 "lung fitness, strong bones and muscles, and coordination, and the fun of the game keeps people "
                 "exercising longer. They also lift mood and lower stress, partly through the friendships they bring."]},
    {"id": "sports.team.friends",
     "any": ["team sport*", "playing on a team", "being on a team", "joining a team"],
     "also": [["friend", "friends", "friendship*", "social", "socialize", "lonely", "belong", "belonging"]],
     "not": ["work", "office", "job", "coworker*"],
     "answers": ["Team sports put you with the same people every week, working toward a shared goal, so friendships "
                 "grow naturally through practices, wins, losses and the chat afterward. Adult rec leagues are one of "
                 "the easiest ways to meet people in a new town, and many have social events too."]},
    {"id": "sports.team.oldest",
     "any": ["oldest team sport*", "first team sport*", "most ancient team sport*"],
     "answers": ["Hurling in Ireland, said to be over 3,000 years old, the Mesoamerican ballgame, played from about "
                 "1600 BC, and polo, first played in ancient Persia, are among the oldest team sports, and Native "
                 "American peoples played lacrosse for centuries before Europeans arrived."]},
    {"id": "sports.team.sizes",
     "any": ["how many players"],
     "also": [["team sports", "different sports", "each sport", "different team", "various sports", "most sports"]],
     "answers": ["On the field at once: soccer, cricket, field hockey and American football have 11 a side, rugby union "
                 "15, rugby league 13, baseball 9, water polo and netball 7, ice hockey and volleyball 6, and "
                 "basketball 5, while Australian rules football has 18."]},
    {"id": "sports.fans.bot_favorite",
     "any": ["your favorite sport*", "you have a favorite sport", "sport do you like", "sports do you like",
             "sport do you enjoy", "sports do you enjoy", "do you like sports", "you a sports fan", "do you follow sports",
             "do you watch sports", "sport do you like to watch"],
     "answers": ["It's hard to pick one, but I love the drama of soccer's World Cup and a close basketball game that "
                 "comes down to the last shot, and Wimbledon is great to watch too. What's your favorite sport?"]},
]
