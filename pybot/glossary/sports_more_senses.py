"""Sports terms whose plain entry belongs to another sport: offside is soccer's unless the message
says hockey or the NFL. Format in pybot/modules/glossary.py; `sense` decides between entries."""

_HOCKEY = ["hockey", "nhl", "puck", "pucks", "rink", "blue line", "faceoff", "goalie", "skaters"]
_NFL = ["nfl", "american football", "quarterback", "line of scrimmage", "snap", "snapped", "touchdown",
        "super bowl", "lineman", "linemen", "defensive end", "college football"]

TERMS = [
    {"term": "offside", "aka": ["offsides", "offside rule"], "sense": _HOCKEY,
     "def": "In hockey, a player is offside if they cross the other team's blue line into the attacking zone before "
            "the puck does. The linesman stops play and there's a faceoff just outside the zone."},
    {"term": "offside", "aka": ["offsides", "offside penalty", "offsides penalty"], "sense": _NFL,
     "def": "In American football, offside is a 5-yard penalty on a defender who crosses the line of scrimmage before "
            "the ball is snapped. The offense's version of jumping early is a false start."},
    {"term": "three pointer", "aka": ["three pointers", "3 pointer", "3 pointers", "three point shot",
                                      "three point shots", "3 point shot", "trey"],
     "def": "A three-pointer is a basketball shot made from behind the three-point line, worth 3 points instead of 2. "
            "The NBA line is 23 feet 9 inches from the basket, or 22 feet in the corners."},
]
