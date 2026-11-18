"""Coaching and game-head asks that broad sports answers miss: a player stuck on a mistake, a team
that won't talk on defense, young kids who all chase the ball, how blind athletes compete and how
Paralympic classes work.

These lose to broad answers (game nerves 0.76, a defense technique cell 0.82, the adaptive sports
list 0.89) unless they outrank them, so each needs its thing, its trouble and a sport word, and
carries a weight for that narrow match.
"""

_SPORT = ["game", "games", "match", "matches", "penalty", "shot", "shots", "kick", "free throw", "free throws", "goal",
          "goals", "team", "teammates", "coach", "race", "meet", "tournament", "season", "soccer", "basketball",
          "baseball", "softball", "football", "hockey", "tennis", "golf", "volleyball", "field", "court", "pitch",
          "inning", "at bat", "swing", "serve", "routine"]

ENTRIES = [
    {"id": "sports.mental.dwell_on_mistake",
     "any": ["mistake", "mistakes", "missed", "miss", "misses", "choked", "blew it", "messed up", "screwed up",
             "bad game", "bad games", "bad match", "bad race", "error", "errors", "fumble", "fumbled", "own goal",
             "struck out", "strike out", "dropped the ball", "lost us the game", "cost us the game", "cost us"],
     "also": [["dwell", "dwelling", "replay", "replaying", "keep thinking", "can not stop thinking",
               "cannot stop thinking", "stop thinking", "get over", "move on", "moving on", "let go", "letting go",
               "confidence", "confident", "beat myself up", "beating myself up", "in my head", "haunt*",
               "obsess*", "embarrass*", "ashamed"], _SPORT],
     "not": ["at work", "my job", "my boss", "exam", "relationship", "girlfriend", "boyfriend", "choking on",
             "choked on", "heimlich", "video game*"],
     "weight": 0.1,
     "answers": ["Every player replays their misses; the trick is to give a mistake about a minute. Name what went "
                 "wrong, pick the one thing you'd do differently, then drop it. Rebuild trust in that skill by "
                 "repeating it in practice until it feels automatic again, picture the times you got it right before "
                 "the next game, and use a quick reset during play, like a breath and the word 'next'."]},

    {"id": "sports.coaching.defense_communication",
     "any": ["communicat*", "talk", "talking", "call out", "calling out", "quiet", "silent", "loud", "louder",
             "voice", "voices"],
     "also": [["defense", "defence", "defensive", "defending", "on defense", "back line", "backline"],
              ["team", "players", "kids", "girls", "boys", "practice", "practices", "drill", "drills", "coach",
               "coaching", "basketball", "soccer", "volleyball", "hockey", "lacrosse"]],
     "not": ["self defense", "self defence", "lawyer", "court case", "defense attorney", "military", "relationship",
             "argument", "partner", "dissertation", "thesis"],
     "weight": 0.2,
     "answers": ["Teach four or five one-word calls (ball, help, screen, switch, shot) so nobody has to think about "
                 "what to say, then build them into every drill: in a shell drill or small-sided game, a stop only "
                 "counts if every defender was calling out. Praise the loudest talker after practice and have the "
                 "bench shout out screens during games, and it soon becomes automatic."]},

    {"id": "sports.coaching.keep_possession",
     "any": ["possession", "keep the ball", "keeping the ball", "hold the ball", "holding the ball", "hold onto the ball",
             "hold on to the ball", "lose the ball", "losing the ball", "keep giving the ball away", "give the ball away",
             "giving the ball away", "turnovers", "turn the ball over", "turning the ball over"],
     "also": [["team", "players", "kids", "midfield", "midfielders", "soccer", "football", "futsal", "basketball",
               "hockey", "lacrosse", "4 3 3", "4 4 2", "formation", "practice", "drill", "drills", "coach",
               "coaching", "how do", "how can", "tips", "advice"]],
     "not": ["drug*", "illegal", "weed", "marijuana", "arrest*", "law", "legal", "possessions", "possessive",
             "jealous*", "property", "estate", "inherit*", "dog", "dogs", "puppy", "toy", "toys"],
     "weight": 0.1,
     "answers": ["Keep the passes short and make sure the player on the ball always has two or three options: "
                 "teammates move into triangles and open space instead of standing still, check their shoulder "
                 "before the ball arrives, and play the simple pass rather than the risky one. Rondos (4v1 or 5v2 "
                 "keep-away) and small-sided games where a team scores by completing 6 to 8 passes in a row build "
                 "that habit fast."]},

    {"id": "sports.coaching.kids_bunch_up",
     "any": ["bunch", "bunches", "bunching", "bunched", "beehive", "swarm", "swarms", "swarming", "clump", "clumps",
             "clumping", "chase the ball", "chasing the ball", "chases the ball", "all chase", "spread out",
             "spreading out", "stay in position", "stay in their position*", "hold their position*",
             "keep their position*", "magnet ball"],
     "also": [["kids", "players", "team", "children", "girls", "boys", "u6", "u7", "u8", "u9", "u10", "u11", "u12",
               "everyone", "they"],
              ["soccer", "football", "basketball", "hockey", "game", "games", "practice", "field", "ball", "coach",
               "coaching"]],
     "not": ["bees", "beekeep*", "honey", "insect*", "crowd", "concert", "hair", "fabric", "rice", "pasta", "dough",
             "cats", "dogs", "seating", "chairs", "desks"],
     "answers": ["That's completely normal at that age: young kids chase the ball in a swarm because that's where the "
                 "fun is. Play small-sided games like 3v3 or 4v4 so everyone gets touches, use a wide field or four "
                 "small goals to reward switching play, and try a 'pass before you score' rule. Give simple jobs "
                 "instead of positions ('you guard our goal'), and praise anyone who finds open space."]},

    {"id": "sports.paralympics.blind_athletes",
     "any": ["blind", "visually impaired", "vision impaired", "partially sighted", "low vision", "sight impaired",
             "guide runner", "guide runners", "sighted guide", "tether", "tethered"],
     "also": [["athlete", "athletes", "runner", "runners", "run", "running", "race", "races", "racing", "track",
               "marathon", "marathons", "sprint", "sprints", "sprinter", "sprinters", "swim", "swimmer",
               "swimmers", "swimming", "ski", "skier", "skiers", "skiing", "paralympian", "paralympians"],
              ["how", "compete", "competes", "competing", "race", "races", "racing", "paralympic", "paralympics",
               "guide", "guides", "event", "events", "rules"]],
     "not": ["blind date*", "blind spot*", "color blind", "colour blind", "snow blind", "blind taste", "window",
             "soccer", "football", "goalball", "basketball", "baseball", "tennis", "cricket", "judo", "golf",
             "bowling"],
     "weight": 0.2,
     "answers": ["Blind runners compete in classes by how much they can see, and in the T11 class (little or no "
                 "sight) they wear blackout glasses and run beside a sighted guide, joined by a short tether; the "
                 "guide steers and calls out the bends but can't pull them or finish ahead of them. Blind swimmers "
                 "have a 'tapper' who taps them with a pole before each wall, and blind skiers follow a guide "
                 "calling directions over a radio."]},

    {"id": "sports.paralympics.classification",
     "any": ["classified", "classification", "classifications", "classify", "classes", "class", "categories",
             "category", "grouped", "t11", "t12", "t13", "t54"],
     "also": [["paralympic", "paralympics", "paralympian", "paralympians", "para athlete", "para athletes",
               "para sport", "para sports", "parasport", "parasports", "para swimming", "para athletics"]],
     "answers": ["Athletes are grouped into classes so each race pits people whose impairment affects the sport in a "
                 "similar way against each other. A class is a letter for the sport (T for track, F for field, S for "
                 "swimming) plus a number: 11 to 13 are vision impairments, 20 intellectual impairment, the 50s "
                 "wheelchair racing, and within each group a lower number means a more severe impairment. Trained "
                 "classifiers assess every athlete before they compete."]},
]
