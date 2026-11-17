"""Sports positions the other tables lack: volleyball, soccer defense, cricket, baseball, American
football defense and special teams, hockey, rugby and rowing. Terms that are also ordinary words
carry a "sense" list. Format in pybot/modules/glossary.py."""

_VOLLEYBALL = ["volleyball", "spike", "spiking", "setter", "libero", "net"]
_SOCCER = ["soccer", "football", "defense", "defence", "defender", "defenders", "formation", "back four", "midfield"]
_FOOTBALL = ["football", "nfl", "quarterback", "defense", "punt", "field goal", "touchdown"]
_HOCKEY = ["hockey", "nhl", "puck", "ice", "rink"]
_RUGBY = ["rugby", "scrum", "scrums", "lineout", "forwards", "backs"]

TERMS = [
    # ---- Volleyball ----
    {"term": "libero",
     "def": "The libero is volleyball's back-row defensive specialist: they wear a different-colored shirt, can't attack "
            "the ball above the net or serve in most leagues, and come in for any back-row player to pass and dig. A "
            "great libero is usually the team's best passer."},
    {"term": "setter", "sense": _VOLLEYBALL + ["setters"],
     "def": "The setter is volleyball's playmaker: they take the second touch on almost every rally and set the ball up "
            "for a hitter to spike, choosing who attacks, a bit like a quarterback."},
    {"term": "outside hitter", "aka": ["outside hitters", "left side hitter"],
     "def": "The outside hitter attacks from the left side of the volleyball court, gets the most sets, and also passes "
            "serves and plays back-row defense, so it's the most all-round position."},
    {"term": "middle blocker", "aka": ["middle hitter", "middle blockers"],
     "def": "The middle blocker plays at the center of the net in volleyball, blocking the other team's attacks along "
            "the whole net and hitting fast, short sets from the setter. They're usually the tallest players."},
    {"term": "opposite hitter", "aka": ["opposite", "right side hitter"], "sense": _VOLLEYBALL,
     "def": "The opposite hitter plays on the right side of the volleyball court, opposite the setter in the rotation, "
            "blocks the other team's outside hitter and is often the team's top scorer."},
    # ---- Soccer ----
    {"term": "center back", "aka": ["centre back", "centre half", "center half", "central defender", "center backs",
                                    "centre backs"],
     "def": "A center back is a central defender in soccer who stops the other team's strikers: they win headers, "
            "tackle, block shots, organize the back line and start attacks with simple passes. Virgil van Dijk and "
            "Sergio Ramos are famous center backs."},
    {"term": "full back", "aka": ["fullback", "full backs", "fullbacks", "right back", "left back"], "sense": _SOCCER,
     "def": "A full back plays on the right or left of soccer's back line, marking the opposing winger and, in modern "
            "teams, running forward down the wing to cross the ball. Wing backs push even further forward."},
    {"term": "wing back", "aka": ["wingback", "wing backs", "wingbacks"],
     "def": "A wing back is an attacking full back in soccer, used with three center backs, who covers the whole flank: "
            "defending in their own box and crossing from near the other team's goal line."},
    {"term": "defensive midfielder", "aka": ["holding midfielder", "number 6", "defensive mid"],
     "def": "A defensive midfielder sits just in front of soccer's back line, breaking up the other team's attacks, "
            "winning the ball back and passing it to more attacking teammates. N'Golo Kante and Sergio Busquets are "
            "classic examples."},
    {"term": "sweeper", "sense": _SOCCER,
     "def": "A sweeper is a soccer defender who plays behind the other defenders to clear up any ball that gets "
            "through, a role made famous by Franz Beckenbauer; modern teams rarely use one."},
    # ---- Cricket and baseball ----
    {"term": "wicketkeeper", "aka": ["wicket keeper", "wicket-keeper", "keeper in cricket"],
     "def": "The wicketkeeper is the cricket fielder who stands behind the batter's stumps wearing gloves and pads, "
            "catching balls the batter misses, taking catches off the edge and running batters out or stumping them."},
    {"term": "pitcher", "sense": ["baseball", "softball", "mlb", "mound", "pitch", "pitches", "inning", "innings"],
     "def": "The pitcher throws the ball from the mound to the batter in baseball, trying to get strikes and outs with "
            "fastballs, curveballs, sliders and changeups. Starting pitchers usually go five or six innings before "
            "relievers take over."},
    {"term": "first baseman", "aka": ["first base", "first basemen"], "sense": ["baseball", "softball", "mlb", "infield"],
     "def": "The first baseman covers first base in baseball, catching throws from the other infielders to get runners "
            "out, so they're often tall with a big mitt; many are also power hitters."},
    {"term": "center fielder", "aka": ["centre fielder", "center field", "centerfielder"],
     "def": "The center fielder covers the middle of baseball's outfield, usually the fastest outfielder with the most "
            "ground to cover, and leads the other outfielders on fly balls."},
    # ---- American football ----
    {"term": "cornerback", "aka": ["cornerbacks", "corner back"],
     "def": "A cornerback is a defensive back in American football who covers the other team's wide receivers, trying "
            "to break up or intercept passes and tackle after catches. Deion Sanders is the most famous cornerback."},
    {"term": "safety", "aka": ["free safety", "strong safety", "safeties"], "sense": _FOOTBALL + ["cornerback", "secondary"],
     "def": "A safety is a deep defensive back in American football who guards against long passes and backs up the "
            "run defense. In scoring, a safety is also a 2-point play when the offense is tackled in its own end zone."},
    {"term": "kicker", "aka": ["placekicker", "place kicker"], "sense": _FOOTBALL,
     "def": "The kicker handles field goals, extra points and kickoffs in American football, while the punter kicks the "
            "ball away on fourth down. Adam Vinatieri, a kicker, scored the most points in NFL history."},
    {"term": "offensive lineman", "aka": ["offensive line", "offensive linemen", "o line", "lineman", "linemen"],
     "def": "Offensive linemen are the five big players, a center, two guards and two tackles, who block for the "
            "quarterback and running backs in American football; the left tackle protects a right-handed "
            "quarterback's blind side."},
    # ---- Hockey ----
    {"term": "defenseman", "aka": ["defencemen", "defensemen", "defenceman"],
     "def": "A defenseman is one of the two ice hockey players who guard their own net, blocking shots, clearing the "
            "puck and moving it up to the forwards; Bobby Orr changed the role by also scoring."},
    # ---- Rugby and rowing ----
    {"term": "fly half", "aka": ["fly-half", "flyhalf", "number 10", "stand off"], "sense": _RUGBY,
     "def": "The fly-half is rugby's main playmaker, wearing number 10: they decide whether to pass, run or kick, and "
            "usually take the goal kicks. Dan Carter and Jonny Wilkinson were famous fly-halves."},
    {"term": "scrum half", "aka": ["scrum-half", "scrumhalf", "number 9"], "sense": _RUGBY,
     "def": "The scrum-half links rugby's forwards and backs: wearing number 9, they feed the scrum, pick the ball out "
            "of rucks and pass it quickly to the fly-half."},
    {"term": "hooker", "sense": _RUGBY,
     "def": "In rugby the hooker is the forward in the middle of the scrum's front row, who hooks the ball back with "
            "their foot and throws the ball in at lineouts."},
    {"term": "prop", "aka": ["props", "prop forward"], "sense": _RUGBY,
     "def": "Props are the two strong forwards on either side of the hooker in rugby's front row, who hold up and "
            "push in the scrum and lift jumpers in lineouts."},
    {"term": "coxswain", "aka": ["cox"], "sense": ["rowing", "crew", "boat", "eight", "rower", "rowers"],
     "def": "The coxswain, or cox, steers a rowing boat and calls the rhythm and race tactics to the rowers, usually "
            "sitting at the stern facing them. They're often small and light to keep the boat fast."},
]
