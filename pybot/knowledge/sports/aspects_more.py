"""Sports asks about aspects the sport tables lack (task #882): gear people wonder whether they need,
rules fans run into while watching, youth coaching and sports-parent questions, and a few fan facts.

Each entry answers one aspect however it is asked; the sports module answers the sport's own cells
(rules, scoring, format...) at 0.80, so entries that compete with a cell carry a second trigger or a
weight, and `not` lists keep them off the neighbouring asks that already have better rows.
"""

_SOCCER = ["soccer", "football", "futsal", "u8", "u9", "u10", "u11", "u12", "u14"]
_NEED = ["need", "needs", "necessary", "required", "require", "requires", "have to", "has to", "must", "mandatory",
         "compulsory", "should", "worth", "really", "necessity", "optional", "recommended", "is it ok"]

_HOCKEY = ("hockey", "ice", "rink", "nhl", "hats", "caps")


def _hat_trick(turn, ctx):
    if turn.has_any(_HOCKEY):
        return ("A hat trick is three goals by one player in a single game. Hockey fans celebrate one by throwing their "
                "hats onto the ice, a custom usually traced to a Toronto hatmaker in the 1940s who gave a free hat to "
                "any player who scored three. Arena staff gather the hats afterward, and many teams donate them or "
                "give one to the player as a keepsake.")
    return ("A hat trick is three goals by one player in a single game, in soccer, hockey and other sports. The name "
            "comes from cricket, where in 1858 a bowler who took three wickets with three balls was given a hat.")


ENTRIES = [
    # -- gear people ask whether they need --------------------------------------------------------
    {"id": "sports.gear.mouthguard_need",
     "any": ["mouthguard", "mouthguards", "mouth guard", "mouth guards", "gum shield", "gumshield", "mouthpiece"],
     "also": [_NEED],
     "not": ["falls out", "falling out", "fall out", "keeps falling", "fit", "fits", "fitting", "boil", "mold*",
             "clean*", "wash*", "smell*", "grind*", "clench*", "snor*", "sleep*", "night", "trumpet", "saxophone",
             "clarinet", "replace*", "how often", "which", "what kind", "what type",
             "best", "buy", "brand", "brands", "recommend a"],
     "answers": ["Yes, it's worth it. Mouthguards are required in youth football, ice hockey, lacrosse and boxing, and "
                 "dentists recommend one for basketball, soccer, wrestling, rugby and martial arts too, where elbows, "
                 "heads and falls knock out a lot of teeth. A $10 to $20 boil-and-bite guard is fine for most players; "
                 "get an orthodontic one if they wear braces."],
     "ask": ""},
    {"id": "sports.helmets.mips",
     "any": ["mips"],
     "not": ["processor*", "cpu", "cpus", "computer*", "architecture", "instruction*", "chip", "chips", "assembly",
             "benchmark*"],
     "answers": ["MIPS (Multi-directional Impact Protection System) is a thin, low-friction liner inside the helmet "
                 "that lets the head move 10 to 15 mm relative to the shell in an angled impact, which cuts the "
                 "twisting force on the brain that most falls produce. It adds about $20 to $40 to the price and is "
                 "worth having, but a certified helmet that fits snugly matters more than any extra feature."],
     "ask": ""},
    {"id": "sports.soccer.cleats_vs_sneakers",
     "any": ["cleats", "soccer shoes", "soccer boots", "football boots", "turf shoes"],
     "also": [["sneakers", "trainers", "running shoes", "tennis shoes", "regular shoes", "normal shoes",
               "gym shoes"] + _NEED, _SOCCER],
     "not": ["baseball", "softball", "lacrosse", "american football", "nfl", "golf", "hiking", "rain boots",
             "snow boots", "cycling", "bike", "track", "flag football", "rugby", "field hockey"],
     "answers": ["For games on grass, yes: soccer cleats give the grip you need to cut, stop and turn, and most leagues "
                 "expect them, though sneakers are fine for a first practice, futsal or an indoor session, and turf "
                 "shoes work on artificial grass. Molded rubber cleats for kids cost about $25 to $50; skip metal "
                 "studs, and don't use baseball cleats, whose toe stud most soccer leagues ban."],
     "ask": ""},

    # -- rules fans run into while watching ---------------------------------------------------------
    {"id": "sports.soccer.cards",
     "any": ["yellow card", "yellow cards", "red card", "red cards", "second yellow", "straight red"],
     "not": ["birthday", "greeting", "credit", "debit", "report card", "business card", "gift card", "sd card",
             "memory card", "graphics card", "tarot", "uno", "christmas", "rugby", "field hockey", "recipe"],
     "answers": ["A yellow card is a caution: the referee shows it for a reckless foul, arguing with the referee, "
                 "time-wasting or deliberately stopping an attack, and the player stays on. A second yellow in the "
                 "same match becomes a red, and a red card means the player is sent off and the team plays a player "
                 "short for the rest of the game, usually followed by a ban for at least the next match."],
     "ask": ""},
    {"id": "sports.hockey.hat_trick_hats",
     "any": ["hat trick", "hat tricks", "throw hats", "throwing hats", "throw their hats", "throw caps",
             "hats on the ice", "hats onto the ice", "hats on to the ice", "throw hats on the ice"],
     "also": [["hockey", "ice", "rink", "nhl", "fans", "goal", "goals", "scored", "scores", "score", "player",
               "soccer", "game", "match"]],
     "not": ["cricket", "graduat*", "commencement"],
     "answers": [_hat_trick],
     "ask": ""},
    {"id": "sports.volleyball.kick",
     "any": ["kick", "kicks", "kicked", "kicking", "with your foot", "with my foot", "with your feet", "with my feet",
             "use your feet", "use my feet", "use your foot", "with your leg", "with my leg"],
     "also": [["volleyball"],
              ["can you", "can i", "allowed", "legal", "illegal", "against the rules", "is it ok", "rule", "rules",
               "count", "counts", "fault", "foul"]],
     "not": ["serve", "serving"],
     "answers": ["Yes. Under international and most league rules you can play the ball with any part of your body, "
                 "feet included, as long as it's a single clean contact, so a kick save off a hard spike is legal. "
                 "Some recreational leagues keep a house rule against it, so check with yours."],
     "ask": ""},
    {"id": "sports.cycling.tour_jerseys",
     "any": ["polka dot jersey", "polka dot", "green jersey", "white jersey", "jerseys", "king of the mountains",
             "points jersey", "best young rider", "climber's jersey", "sprinter's jersey"],
     "also": [["tour de france", "the tour", "giro", "vuelta", "cycling", "cyclist", "cyclists", "rider", "riders",
               "race", "stage", "stages", "peloton"]],
     "not": ["soccer", "football", "hockey", "basketball", "baseball", "buy*", "wash*", "size*"],
     "weight": 0.1,
     "answers": ["The Tour de France has four leader's jerseys: yellow for the lowest total time overall, green for "
                 "the points leader (usually a sprinter, from points at stage finishes and intermediate sprints), "
                 "polka dot for the King of the Mountains (points for reaching the top of climbs first) and white "
                 "for the best overall rider aged 25 or under."],
     "ask": ""},

    # -- youth sports: coaching and parents ---------------------------------------------------------
    {"id": "sports.coaching.practice_length",
     "any": ["practice", "practices", "training session", "training sessions", "sessions"],
     "also": [["how long", "how many minutes", "how many hours", "length", "how often", "how many times",
               "how many days", "times a week"],
              ["team", "kids", "youth", "u8", "u9", "u10", "u11", "u12", "u14", "under 8", "under 10", "under 12",
               "coach", "coaching", "players", "league", "club", "squad", "year olds"]],
     "not": ["piano", "violin", "guitar", "instrument", "music", "driving", "law", "nursing", "medical",
             "dental", "private practice", "meditation", "yoga"],
     "weight": 0.1,
     "answers": ["Keep it age-based: about 45 minutes to an hour once or twice a week for under-8s, 60 to 75 minutes "
                 "two or three times a week for 8- to 12-year-olds, and 90 minutes to two hours for high schoolers. "
                 "Keep everyone moving with short drills and small-sided games, and give water breaks every 15 to "
                 "20 minutes."],
     "ask": ""},
    {"id": "sports.coaching.ball_hog",
     "any": ["pass more", "pass instead", "passing more", "ball hog", "ball hogs", "hog the ball",
             "hogs the ball", "hogging the ball", "share the ball", "only dribble", "just dribble",
             "just dribbling", "keep dribbling", "dribble too much", "dribbles too much", "selfish",
             "instead of dribbling", "instead of just dribbling"],
     "also": [["kid", "kids", "players", "team", "son", "daughter", "child", "children", "teammate", "teammates",
               "coach", "coaching", "u8", "u9", "u10", "u11", "u12", "they"],
              ["soccer", "basketball", "football", "hockey", "lacrosse", "futsal", "dribbl*", "pass", "passing",
               "ball"]],
     "not": ["dog", "dogs", "puppy", "cat", "relationship", "boyfriend", "girlfriend", "husband", "wife", "accurate*",
             "accuracy", "technique", "better passes", "harder"],
     "weight": 0.1,
     "answers": ["Make passing pay: in scrimmages, a goal or basket only counts after three passes, or players get "
                 "two or three touches or dribbles before they must pass. Keep-away games like a 4 v 1 rondo, praise "
                 "for the pass that set up a score, and pointing out the open teammate help too. Heavy dribbling is "
                 "normal for young kids; passing usually clicks around 9 or 10."]},
    {"id": "sports.coaching.youth_formation",
     "any": ["formation", "formations", "lineup", "set up my team", "set up the team"],
     "also": [["youth", "kids", "u8", "u9", "u10", "u11", "u12", "7v7", "9v9", "7 v 7", "9 v 9", "7 a side",
               "9 a side", "year olds", "under 8", "under 9", "under 10", "under 11", "under 12", "rec team",
               "little kids"],
              _SOCCER],
     "not": ["counter*", "corner*", "basketball", "hockey", "volleyball", "american football", "flag football"],
     "weight": 0.2,
     "answers": ["Most youth leagues play 7v7 at ages 9 and 10, where a 2-3-1 (two defenders, three midfielders, one "
                 "striker) or a 3-2-1 keeps the shape simple, and 9v9 at 11 and 12, where a 3-2-3 or 3-3-2 works well. Spacing "
                 "matters more than the formation, so teach players to spread out, rotate them through positions, "
                 "and use small-sided games in practice."]},
    {"id": "sports.kids.cut_from_team",
     "any": ["got cut", "was cut", "been cut", "get cut", "getting cut", "cut from", "did not make the team",
             "did not make the cut", "not make the team", "does not make the team", "did not get picked"],
     "also": [["team", "squad", "varsity", "jv", "roster", "tryout", "tryouts", "try out", "try outs", "club"]],
     "not": ["hair", "haircut", "finger", "budget", "funding", "pay", "salary", "hours", "job", "layoff", "bleed*",
             "stitches", "blood", "skate", "knife", "glass", "wound"],
     "answers": ["Let them be upset first: listen, don't criticize the coach, and tell them you're proud they tried "
                 "out. Once things cool down, encourage them to ask the coach what to work on, then plan a way to "
                 "keep playing, like a club, rec or travel team, or a different sport, and try out again next "
                 "season. Even Michael Jordan didn't make his high school varsity team as a sophomore."],
     "ask": ""},
    {"id": "sports.kids.sports_physical",
     "any": ["sports physical", "sports physicals", "sport physical", "physical exam", "physical form",
             "physical forms", "preparticipation", "pre participation"],
     "also": [["sport", "sports", "team", "tryout", "tryouts", "try out", "season", "league", "athlete", "athletes",
               "athletic", "athletics", "play", "playing", "school", "practice", "coach"]],
     "not": ["therapy", "therapist", "physical education", "job", "employment", "dot physical", "army", "military"],
     "weight": 0.2,
     "answers": ["Most US schools and many leagues require a sports physical, a pre-participation exam, before tryouts "
                 "or the first practice, usually once a year. A doctor or nurse practitioner checks height, weight, "
                 "blood pressure, heart, lungs, joints and vision and asks about past injuries, fainting and family "
                 "heart problems. Your pediatrician can do it at a yearly checkup, and urgent care clinics often do "
                 "them for under $100."],
     "ask": ""},
    {"id": "sports.kids.sideline_parent",
     "any": ["sideline", "sidelines", "sports parent", "sports parents", "sport parent", "from the stands",
             "in the stands", "yelling at the ref", "yell at the ref", "yell at the referee",
             "yelling at the referee", "embarrass my kid", "embarrass my son", "embarrass my daughter",
             "coach from the", "coaching from the"],
     "also": [["kid", "kids", "son", "daughter", "child", "children", "my kid's", "son's", "daughter's"],
              ["game", "games", "match", "matches", "sport", "sports", "team", "field", "practice", "league",
               "season"]],
     "not": ["coach yells", "coach is yelling", "coach yelled", "other parents", "another parent", "a parent",
             "where should", "where to sit", "seat", "seats", "sit", "bleacher*", "cushion", "blanket", "umbrella",
             "bring"],
     "answers": ["Cheer for effort and good plays from both teams, and leave the instructions to the coach, since "
                 "shouted advice mid-play just confuses kids. Never yell at the referee, and afterward skip the "
                 "replay of mistakes: ask 'Did you have fun?' and tell them 'I love watching you play.'"]},

    # -- playing ------------------------------------------------------------------------------------
    {"id": "sports.tennis.double_faults",
     "any": ["double fault", "double faults", "double faulting", "double faulted", "second serve", "second serves"],
     "also": [["stop", "fix", "avoid", "prevent", "fewer", "less", "keep", "how", "tips", "help", "reduce",
               "nervous", "better", "improve", "consistent"]],
     "not": ["pickleball", "badminton", "volleyball", "what is a", "what does", "mean"],
     "answers": ["Hit a slower, safer second serve with more spin instead of a second flat one: a slice or kick serve, "
                 "brushed up the back of the ball, clears the net with margin and still drops in. Aim a meter or two "
                 "inside the lines, keep the same relaxed toss and routine every time, and practice second serves on "
                 "their own so you trust them under pressure."]},
    {"id": "sports.tennis.backhand",
     "any": ["backhand", "backhands", "back hand"],
     "also": [["how", "improve", "better", "weak", "tips", "fix", "learn", "consistent", "stronger", "power",
               "hit", "technique", "help", "one handed", "two handed"]],
     "not": ["pickleball", "badminton", "squash", "table tennis", "ping pong", "hockey", "pain", "elbow", "hurt",
             "hurts", "injur*", "slap", "compliment"],
     "answers": ["Turn your shoulders early so your back almost faces the net, swing low to high and meet the ball out "
                 "in front of your front hip, then finish with the racket up over your shoulder. A two-handed "
                 "backhand is easier to learn and steadier on high balls; with either grip, step into the shot and "
                 "keep your head still through contact."]},
    {"id": "sports.soccer.defend_corners",
     "any": ["corner kick", "corner kicks", "corners", "corner"],
     "also": [["defend", "defending", "defense", "defence", "marking", "mark", "concede", "conceding", "conceded",
               "stop", "against"],
              _SOCCER + ["goal", "goals", "keeper", "goalkeeper", "team", "players", "header", "headers"]],
     "not": ["counter*", "breakaway*", "fast break*", "room", "store", "shop", "street", "basketball", "boxing"],
     "weight": 0.1,
     "answers": ["Most teams mix zonal and man marking: two or three players guard the six-yard box and the near post, "
                 "the rest mark the best headers tightly, staying goal-side. Put a tall player at the near post to "
                 "clear in-swinging balls, make the keeper call and claim anything in the six-yard box, and keep one "
                 "forward upfield so a clearance can start a break."]},
    {"id": "sports.baseball.hardest_position",
     "any": ["hardest position", "most difficult position", "toughest position", "hardest positions",
             "easiest position", "easiest positions"],
     "also": [["baseball", "softball", "little league", "mlb", "t ball", "tee ball"]],
     "answers": ["Catcher is usually called the hardest: you squat for every pitch, block balls in the dirt, call the "
                 "game and throw out base stealers. Shortstop is the toughest fielding spot, with the most ground to "
                 "cover and long throws, and pitcher is the most demanding mentally. For a beginner, right field and "
                 "first base are usually the easiest places to start."]},

    # -- watching -----------------------------------------------------------------------------------
    {"id": "sports.bar.ask_for_game",
     "any": ["put my game on", "put the game on", "put our game on", "put on my game", "put on the game",
             "put on our game", "turn on the game", "change the channel", "change the tv", "switch the channel",
             "switch the tv", "one of the tvs", "one of their tvs",
             "put my team on", "put on my team"],
     "also": [["bar", "bars", "sports bar", "pub", "restaurant", "bartender", "server", "waiter", "waitress",
               "brewery", "wings"],
              ["ask", "asking", "request", "rude", "okay", "ok", "can i", "can we", "will they", "would they",
               "allowed", "mind"]],
     "answers": ["Go ahead and ask: sports bars get that request all the time. Ask your server or the bartender "
                 "politely, ideally when you sit down or before the game starts, and they'll usually put it on a free screen. If every TV is taken "
                 "by a bigger game, ask for a smaller one with the sound off, and order something and tip well as "
                 "thanks."],
     "ask": ""},
    {"id": "sports.olympics.dream_team_1992",
     "any": ["dream team"],
     "also": [["1992", "olympic", "olympics", "barcelona", "usa", "basketball", "jordan", "magic", "bird",
               "nba", "team usa"]],
     "not": ["fantasy", "work", "job", "office", "project", "dreamed", "dreamt", "last night", "boss", "coworker*",
             "colleague*"],
     "answers": ["The 1992 Dream Team was the first US Olympic basketball team allowed to use NBA stars: Michael Jordan, "
                 "Magic Johnson, Larry Bird, Charles Barkley, Scottie Pippen, Karl Malone, Patrick Ewing, David "
                 "Robinson, John Stockton, Chris Mullin, Clyde Drexler and college star Christian Laettner. They won "
                 "all eight games in Barcelona by an average of about 44 points, rivals asked for autographs, and "
                 "they set off basketball's boom around the world."],
     "ask": ""},
    {"id": "sports.rugby.vs_football_risk",
     "any": ["rugby"],
     "also": [["american football", "football", "nfl", "gridiron"],
              ["dangerous", "safer", "safe", "danger", "injury", "injuries", "concussion", "concussions", "rough",
               "violent", "brutal", "harder hits", "pads", "padding", "helmet", "helmets", "risky", "risk"]],
     "answers": ["They're risky in different ways. Rugby has more injuries overall, since players wear no pads and play "
                 "rarely stops, while football's helmets and pads let players hit harder and faster. Rugby tackles "
                 "must stay below the shoulders with the arms wrapping, which is why rugby-style tackling is now "
                 "taught in football, and both sports carry a real concussion risk."],
     "ask": ""},
]
