"""Choking under pressure in sport: missing penalties, free throws, putts or serves in games after making
them in practice. General game-day nerves are the sports module's. Also what a sports psychologist does."""

_MOMENT = ["penalty", "penalties", "penalty kick*", "spot kick*", "free throw*", "foul shot*", "putt", "putts",
           "putting", "serve", "serves", "serving", "kick", "kicks", "shot", "shots", "field goal*", "pitch",
           "pitching", "at bat", "batting", "shootout*", "big games", "big game", "big match*", "clutch", "finals",
           "tournament*", "competition*", "matches", "games"]

ENTRIES = [
    {"id": "hobbies.sport.choking",
     "any": ["choke", "chokes", "choking", "choked", "clutch", "under pressure", "pressure", "overthink*",
             "over think*", "freeze up", "freezing up", "tense up", "tensing up", "tighten up", "yips", "mental block",
             "crack under", "fall apart", "nail them in practice", "make them in practice", "fine in practice",
             "great in practice", "in practice but", "game is close", "match is close", "close game*",
             "close match*", "tight game*", "tight match*", "when it counts", "when it matters", "big moment*",
             "pressure moment*", "high pressure", "high stakes", "keep missing", "always miss", "start missing",
             "handle the pressure", "deal with pressure", "deal with the pressure", "nervous", "nerves"],
     "also": [_MOMENT,
              ["practice", "practise", "training", "game", "games", "match", "matches", "soccer", "football",
               "basketball", "golf", "tennis", "baseball", "softball", "volleyball", "hockey", "rugby", "pickleball",
               "darts", "pool", "bowling", "sport", "sports"]],
     "not": ["food", "eating", "swallow*", "baby", "toddler", "dog", "cat", "cough*", "blood pressure", "tire pressure",
             "water pressure", "air pressure", "peer pressure", "job", "interview*", "exam*", "test", "presentation*",
             "speech", "work", "my daughter", "my son", "my kid", "my kids", "my child", "my team", "my players",
             "as a coach", "coaching", "coach"],
     "answers": ["Give yourself the same routine before every attempt, in training and in games: choose your exact "
                 "target, breathe slowly once (in for 4, out for 6) and repeat one trigger word like 'smooth' or "
                 "'through'. Then commit and let your practiced technique take over. Rehearse pressure in training "
                 "too, like taking penalties when you're tired or with a small forfeit for misses."],
     "ask": ""},
    {"id": "hobbies.sport.reset",
     "any": ["bad shot", "bad shots", "bad point", "bad points", "one mistake", "a mistake", "my mistakes",
             "mistakes", "an error", "errors", "bad play", "bad hole", "bad round", "bad start", "reset", "let it go",
             "let go of", "move on", "moving on", "bounce back", "dwell*", "spiral*", "on tilt", "lose my cool",
             "losing my cool", "lose my temper", "get angry", "get mad", "frustrat*", "fall apart", "falls apart",
             "mentally", "in my head", "negative thoughts", "beat myself up", "beating myself up"],
     "also": [["tennis", "golf", "basketball", "soccer", "football", "baseball", "softball", "volleyball", "hockey",
               "pickleball", "badminton", "squash", "table tennis", "ping pong", "darts", "snooker", "bowling",
               "rugby", "cricket", "match", "matches", "game", "games", "tournament*", "round", "rounds", "court",
               "sport", "sports", "athlete*"]],
     "not": ["video game*", "gaming", "gamer*", "online", "ranked", "chess", "fortnite", "valorant", "league of",
             "my daughter", "my son", "my kid", "my kids", "my child", "my team", "my players", "coach*", "work",
             "job", "exam*", "test", "relationship*", "breakup", "break up", "injur*", "rules", "who won", "score of"],
     "answers": ["Build a quick reset routine for after a mistake: turn away, take one slow breath, do something "
                 "physical like fixing your grip or wiping your hands, and say a cue word like 'next' as you get "
                 "back in position. Decide what you'll do on the next point, then let the last one go; even pros "
                 "lose plenty of points. Play one point at a time instead of watching the score."],
     "ask": "",
     "weight": 0.1},
    {"id": "hobbies.sport.psychologist",
     "any": ["sports psychologist*", "sport psychologist*", "sports psychology", "performance psychologist*",
             "mental coach*", "mental skills coach*", "mental performance coach*"],
     "also": [["what does", "what do", "do they", "does one", "job", "help with", "help me", "role", "work with",
               "worth", "should i see", "need one", "need a", "find one", "find a"]],
     "not": ["become", "becoming", "degree", "salary", "career", "study", "major", "school"],
     "answers": ["A sports psychologist helps athletes handle the mental side of performance: nerves and pressure, "
                 "confidence, focus, motivation, coming back from injury and slumps. They teach skills like "
                 "pre-performance routines, visualization, breathing and goal setting, and work with individuals "
                 "and whole teams, from school athletes to pros. Many also have a clinical license for issues like "
                 "anxiety or burnout."],
     "ask": ""},
]
