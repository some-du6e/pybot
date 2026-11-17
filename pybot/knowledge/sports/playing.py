"""Playing-side extensions to the sport tables (see docs/sports.md, extension files).

Positions and shots that name their sport ("I'm a point guard. How do I improve my dribbling?",
"I play libero."), and how teams line up: a `formations` cell per sport, plus soccer's
`formation_codes`, one answer per named formation ("What is a 4-2-3-1?"). Normalizing turns
"4-2-3-1" into "4 2 3 1", the same words as "4 + 2 / 3 - 1", so the codes are weak names: they
name soccer only beside a sport word or one of soccer's `cues`.
"""

_CODES = ["4 4 2", "4 3 3", "4 2 3 1", "3 5 2", "3 4 3", "5 3 2", "4 1 4 1", "4 5 1", "5 4 1", "4 4 1 1", "4 3 2 1",
          "4 1 2 1 2", "3 4 2 1", "2 3 1", "3 2 3"]

SPORTS = [
    {"id": "soccer",
     "aka": ["center back", "center backs", "centre back", "centre backs", "centre half", "wingback", "wingbacks",
             "wing back", "wing backs", "left back", "right back", "full back", "penalty shootout", "penalty shootouts",
             "goal kick", "goal kicks"],
     "weak": _CODES + ["keeper", "keepers"],
     "cues": ["formation", "formations", "tactics", "tactical", "midfield", "midfielders", "striker", "strikers",
              "defenders", "wingers", "wingbacks", "lineup", "coach", "coaching", "pitch"],
     "formations": "The most common formations are the 4-3-3 (a striker and two wingers in front of three central "
                   "midfielders), the 4-2-3-1 (two holding midfielders behind three attacking midfielders and one "
                   "striker, the most used in the pro game), the 4-4-2 (two strikers and two banks of four, simple "
                   "and solid) and the 3-5-2 (three center backs and wingbacks). For a youth team, pick a simple "
                   "shape that suits your players, like a 2-3-1 in 7-a-side, and stick with it.",
     "formation_codes": {
         "4 4 2": "A 4-4-2 has four defenders, four midfielders in a flat line and two strikers. It's simple, "
                  "balanced and easy to teach, with two compact banks of four that are hard to break down, but a "
                  "team with three central midfielders can outnumber it in the middle.",
         "4 3 3": "A 4-3-3 has four defenders, three central midfielders and a front three of a center forward and "
                  "two wingers. It's built for pressing high, keeping the ball and stretching the field, but it needs "
                  "fit midfielders and wingers who track back.",
         "4 2 3 1": "A 4-2-3-1 has a back four, two holding midfielders who shield the defense, a line of three "
                    "attacking midfielders (two wide and a number 10 in the middle) and one striker. It's the most "
                    "common formation in the modern pro game because it's solid in defense and flexible in attack.",
         "3 5 2": "A 3-5-2 has three center backs, five midfielders including wingbacks who cover the whole flank, "
                  "and two strikers. It packs the middle and keeps two players up front, but it relies on very fit "
                  "wingbacks and leaves space out wide when they're caught upfield.",
         "3 4 3": "A 3-4-3 has three center backs, four midfielders across the middle with wingbacks on the flanks, "
                  "and a front three. It's an attacking shape that presses high with lots of players forward, but "
                  "the three defenders can be exposed on the counter.",
         "5 3 2": "A 5-3-2 is a defensive shape with three center backs and two wingbacks, three central "
                  "midfielders and two strikers. It's hard to break down and good for counterattacks, and it turns "
                  "into a 3-5-2 when the wingbacks push forward.",
         "4 1 4 1": "A 4-1-4-1 has a back four, one holding midfielder, a line of four midfielders and a lone "
                    "striker. It's compact and controls the middle, often used against stronger teams, but the "
                    "striker can get isolated.",
         "4 5 1": "A 4-5-1 has a back four, five midfielders and one striker: a compact, defensive shape that "
                  "crowds the midfield and is hard to play through. It becomes a 4-3-3 in attack when the wide "
                  "midfielders push up.",
         "5 4 1": "A 5-4-1 is a very defensive shape with five defenders, four midfielders and one striker, used to "
                  "protect a lead or frustrate a stronger team, with counterattacks as the main way to score.",
         "4 4 1 1": "A 4-4-1-1 is a 4-4-2 in which the second striker drops into the space between midfield and "
                    "attack, linking play like a number 10 while still supporting the main striker.",
         "4 3 2 1": "A 4-3-2-1, the Christmas tree, has a back four, three central midfielders and two attacking "
                    "midfielders just behind a lone striker. It's strong through the middle but narrow, so the "
                    "full-backs must provide the width.",
         "4 1 2 1 2": "A 4-1-2-1-2, the midfield diamond, has a back four, a holding midfielder at the base, two "
                      "shuttling midfielders, a number 10 at the tip and two strikers. It dominates the center but "
                      "is narrow, so the full-backs have to supply the width.",
         "3 4 2 1": "A 3-4-2-1 has three center backs, two wingbacks and two central midfielders, and two attacking "
                    "midfielders behind one striker. It gives lots of passing options between the lines, and the "
                    "wingbacks drop in to make a back five when defending.",
         "2 3 1": "In 7-a-side youth soccer, a 2-3-1 (two defenders, three midfielders and a striker, plus the "
                  "goalkeeper) is the most popular shape: balanced, simple, and it gives every player width and "
                  "support.",
         "3 2 3": "In 9-a-side youth soccer, a 3-2-3 (three defenders, two central midfielders and a front three) "
                  "is a popular, balanced shape that keeps width and teaches kids a back line, a midfield and "
                  "wingers."}},

    {"id": "basketball",
     "aka": ["point guard", "point guards", "shooting guard", "shooting guards", "power forward", "power forwards",
             "small forward", "small forwards", "three pointer", "three pointers", "3 pointer", "3 pointers",
             "slam dunk", "slam dunks", "crossover dribble"],
     "formations": "Most teams play either man-to-man defense, where each player guards one opponent, or a zone "
                   "like the 2-3, where players guard areas of the court, with the 1-3-1 and 3-2 zones as other "
                   "options. Common offenses are the motion offense, the pick and roll and the 1-4 high set. For "
                   "youth teams, teach man-to-man first, since it builds the basics."},

    {"id": "american_football",
     "aka": ["offensive line", "defensive line", "offensive lineman", "defensive lineman", "punter", "punters",
             "defensive end", "defensive ends", "nose tackle", "free safety", "strong safety"],
     "formations": "Common offensive formations are the shotgun, with the quarterback about five yards behind the "
                   "center (the most used today), the I-formation and pistol for running plays, and spread sets "
                   "with four or five receivers. On defense the 4-3 (four linemen, three linebackers) and the 3-4 "
                   "are the base fronts, with nickel and dime packages adding defensive backs against the pass."},

    {"id": "volleyball",
     "aka": ["libero", "liberos", "outside hitter", "outside hitters", "middle blocker", "middle blockers",
             "opposite hitter", "opposite hitters"],
     "weak": ["setter", "setters", "spiking"],
     "skills": [([r"rotations?", r"(5 1|6 2|4 2) (rotation|system|offense|formation)"],
                 "Most teams run a 5-1, with one setter who sets in all six rotations, which keeps the offense "
                 "simple and consistent; a 6-2 uses two setters who set from the back row, so three hitters are "
                 "always in the front row, and a 4-2 has two setters setting from the front row, which suits "
                 "beginners. Players rotate clockwise each time their team wins back the serve.")],
     "formations": "Volleyball teams use rotation systems named for their hitters and setters: the 5-1 (one setter "
                   "who sets in all six rotations, the most common at higher levels), the 6-2 (two setters who set "
                   "from the back row, so there are always three front-row hitters) and the 4-2 (two setters who "
                   "set from the front row, simple for beginners). Players rotate clockwise each time their team "
                   "wins back the serve."},

    {"id": "hockey",
     "aka": ["goaltender", "goaltenders", "defenseman", "defensemen", "slap shot", "slap shots", "slapshot",
             "slapshots", "zamboni"],
     "weak": ["puck", "pucks", "power play"],
     "formations": "Hockey teams skate five players plus a goalie, in lines of three forwards (a center and two "
                   "wingers) and pairs of defensemen. Common systems are the 1-2-2 forecheck, where one forward "
                   "pressures and the rest hold their lanes, the more aggressive 2-1-2, and defensive structures "
                   "like the left wing lock and the box on the penalty kill."},

    {"id": "rugby",
     "aka": ["scrum half", "scrum halves", "fly half", "fly halves", "lineout", "lineouts", "prop forward"],
     "weak": ["scrum", "scrums"]},

    {"id": "cricket",
     "aka": ["wicketkeeper", "wicketkeepers", "wicket keeper", "wicket keepers", "batsman", "batsmen", "leg spin",
             "leg spinner", "off spin", "off spinner", "googly", "fast bowler", "fast bowlers", "spin bowler",
             "spin bowling", "lbw"]},

    {"id": "golf",
     "aka": ["putt", "putts", "chip shot", "chip shots", "bunker shot", "bunker shots", "tee shot", "tee shots",
             "fairway", "fairways"]},

    {"id": "swimming",
     "aka": ["breaststroke", "backstroke", "butterfly stroke", "front crawl", "flip turn", "flip turns",
             "freestyle stroke"]},
]

# "How do I avoid hitting the wall?": endurance sports share one answer.
_WALL = ([r"hit(ting|s)? the wall", r"bonk\w*", r"run(ning)? out of (energy|gas|steam) (at|around|in|near|late|during)"],
         "Hitting the wall, or bonking, means your muscles have run out of stored carbohydrate, usually after 90 "
         "minutes to two hours of hard effort. Avoid it by eating extra carbs for two or three days before, starting "
         "at a pace you can hold, and taking a gel or sports drink with 30 to 60 grams of carbs every 30 to 45 "
         "minutes from early on. Practice that fueling on your long training sessions.")
SPORTS += [{"id": sid, "skills": [_WALL]} for sid in ("marathon", "half_marathon", "running", "cycling", "triathlon")]

SPORTS += [
    {"id": "chess",
     "rules": "Each player starts with 16 pieces: a king, a queen, two rooks, two bishops, two knights and eight pawns, "
              "and white moves first. The goal is checkmate, attacking the other king so it can't escape. Learn how "
              "each piece moves, then castling, en passant and promotion, and practice on Chess.com or Lichess, whose "
              "free lessons and puzzles teach you fast.",
     "beginner": "Learn how the pieces move and three opening rules: control the center, bring out your knights and "
                 "bishops, and castle early. Then play lots of games and solve tactics puzzles on Chess.com or Lichess, "
                 "which are free, and look back at your losses to see where you dropped pieces."},
    {"id": "running",
     "aka": ["running route", "running routes", "running trail", "running trails", "running path", "running paths",
             "jogging route", "jogging routes", "place to run", "places to run"],
     "skills": [([r"(running|jogging|run) (routes?|trails?|paths?|loops?)", r"(routes?|trails?|places) (to|for) (run|jog)"],
                 "Strava and MapMyRun show popular routes near you and let you plan a loop of a set distance, and "
                 "AllTrails lists trails. Parks, riverside paths and school tracks make easy, traffic-free options, and "
                 "local running clubs and running stores often host free group runs.")]},
    {"id": "american_football",
     "skills_first": [([r"what time (does|is|do|will) (the )?super bowl", r"when (does|is|do|will) (the )?super bowl (start|kick off|begin|on)",
                  r"super bowl (start|kickoff|kick off) time"],
                 "The Super Bowl kicks off at about 6:30 p.m. Eastern (3:30 p.m. Pacific) on the second Sunday in "
                 "February, with the pregame show starting hours earlier and the halftime show at around 8 p.m. "
                 "Eastern.")]},
]

