"""The kinds within a sport, as extension cells (see docs/sports.md): "What are the different events
in gymnastics?", "What are the main types of tennis shots?", "What formats does cricket have?",
"What are some common basketball plays?". types_positions.py holds the rest of the `types` cells."""

SPORTS = [
    {"id": "track",
     "types": "Track and field has running events (sprints from 100 to 400 m, middle distance like the 800 and 1,500 m, "
              "long distance up to 10,000 m, hurdles, the steeplechase and relays), jumps (high jump, pole vault, long "
              "jump and triple jump) and throws (shot put, discus, javelin and hammer), plus the decathlon and "
              "heptathlon, which combine them."},
    {"id": "gymnastics",
     "types": "Artistic gymnastics has six men's events (floor, pommel horse, rings, vault, parallel bars and high bar) "
              "and four women's (vault, uneven bars, balance beam and floor). Rhythmic gymnastics uses a ribbon, hoop, "
              "ball and clubs, and trampoline is the third Olympic discipline."},
    {"id": "tennis",
     # A skill row, not `types`: "the different events in tennis" are its tournaments (the events cell).
     "skills_first": [([r"(different |main |basic |common )?(types|kinds) of (tennis )?shots", r"(different|main|basic|common) (tennis )?shots", r"shots in tennis"],
                       "The main tennis shots are the serve, the forehand and backhand groundstrokes, volleys at the net, "
                       "the overhead smash, the lob, the drop shot and the slice, an underspin shot that stays low.")]},
    {"id": "swimming",
     "types": "Competitive swimming races the four strokes, freestyle, backstroke, breaststroke and butterfly, over 50 "
              "to 1,500 meters in the pool, plus the individual medley, which uses all four, relays, and 10 km "
              "open-water marathon swims."},
    {"id": "cricket",
     "types": "Cricket has three international formats: Test matches, played over up to five days with two innings a "
              "side; One Day Internationals, 50 overs a side in about eight hours; and Twenty20, 20 overs a side in "
              "about three hours, the format of the IPL. The Hundred, 100 balls a side, is a newer English format."},
    {"id": "basketball",
     "skills": [([r"(common|basic|popular|main|good|simple|best|easy) (offensive )?plays", r"set plays", r"plays (to run|for (my|a|our) team)"],
                 "Common basketball plays are the pick and roll, where a teammate sets a screen for the ball handler, "
                 "the give and go, the backdoor cut behind an overplaying defender, the fast break, post-ups for a big "
                 "player near the basket, and screens away from the ball to free up shooters.")]},
    {"id": "climbing",
     # "climbing" alone is also stairs and ladders: it names the sport beside a climbing word.
     "weak": ["climbing"],
     "cues": ["wall", "walls", "gym", "gyms", "rope", "ropes", "harness", "belay", "belaying", "boulder", "route", "routes",
              "crag", "crags", "chalk", "carabiner", "carabiners", "grades", "indoor", "outdoor", "types", "kinds",
              "styles"]},
]
