"""What each side is trying to do: "What's the main objective of basketball?", "What's the point of
curling?", "What are you supposed to do in lacrosse?". Extension rows (no "names") that add the
"objective" cell to sports defined elsewhere; sports without one answer with their rules cell."""

SPORTS = [
    {"id": "basketball",
     "objective": "Basketball is won by outscoring the other side: you shoot the ball through their hoop, 10 feet up, for 2 "
                  "points, 3 from beyond the arc, or 1 for each free throw."},
    {"id": "soccer",
     "objective": "In soccer, each side tries to put the ball in the other team's net more often than they manage it at "
                  "their end, using anything but hands and arms. Only goalkeepers may handle it, inside their own box."},
    {"id": "american_football",
     "objective": "In American football, each side tries to outscore the other, mostly with touchdowns (6 points), carrying "
                  "or catching the ball in the end zone, and field goals (3). The offense has four downs to gain 10 yards "
                  "and keep the ball."},
    {"id": "baseball",
     "objective": "Baseball is won by the team with more runs. Batters hit the pitch and run the four bases, and reaching "
                  "home plate scores a run, while the fielders try to get three outs to end the inning."},
    {"id": "softball",
     "objective": "Softball works like baseball: you score runs by hitting and circling the four bases to home plate, the "
                  "fielders try for three outs an inning, and the team with more runs wins. The ball is bigger and pitched "
                  "underhand."},
    {"id": "hockey",
     "objective": "In ice hockey, each team tries to shoot the puck into the other's net with their sticks, and whoever has "
                  "more goals after three 20-minute periods wins. Each side has five skaters and a goalie on the ice."},
    {"id": "field_hockey",
     "objective": "In field hockey, two teams of 11 try to hit the ball into each other's goal with the flat face of the "
                  "stick, and a goal only counts from inside the shooting circle. More goals wins."},
    {"id": "tennis",
     "objective": "In tennis, you try to hit the ball over the net into your opponent's court in a way they can't send "
                  "back. Four points with a two-point lead take a game, and six games with a two-game lead take a set."},
    {"id": "golf",
     "objective": "Golf is about getting the ball into each hole in as few strokes as you can. You add up every stroke over "
                  "the round, usually 18 holes, and the lowest total wins."},
    {"id": "volleyball",
     "objective": "In volleyball, you try to make the ball hit the floor on the other side of the net, or force a mistake, "
                  "while keeping it off your own floor. Each side gets three touches, and a set goes to 25."},
    {"id": "rugby",
     "objective": "Rugby is won on points, mostly from tries: grounding the ball over the other team's goal line, worth 5 "
                  "in rugby union, then kicked conversions and penalties. You may run with or kick the ball, but every pass "
                  "must go backward."},
    {"id": "cricket",
     "objective": "Cricket is won by the side that makes more runs. Batters run between the wickets or hit boundaries worth "
                  "4 or 6, while the bowling side tries to take 10 wickets to end the innings."},
    {"id": "lacrosse",
     "objective": "In lacrosse, you try to fire the ball into the other team's net using a stick with a mesh pocket, and "
                  "more goals wins. You catch, cradle and pass with the stick, never your hands."},
    {"id": "badminton",
     "objective": "In badminton, you try to land the shuttlecock in your opponent's court before they can hit it back. Each "
                  "rally gives someone a point, games go to 21, and matches are usually best of three."},
    {"id": "table_tennis",
     "objective": "In table tennis, you hit the ball over the net so it bounces on your opponent's half and they can't "
                  "return it. A game goes to 11 with a two-point lead, and a match is best of five or seven games."},
    {"id": "pickleball",
     "objective": "In pickleball, you try to hit shots your opponents can't return, playing to 11 points with a two-point "
                  "lead. Only the serving side scores."},
    {"id": "squash",
     "objective": "In squash, you hit the ball off the front wall so your opponent can't get to it before its second "
                  "bounce. Games go to 11 and matches are usually best of five."},
    {"id": "bowling",
     "objective": "Ten-pin bowling is about knocking down as many pins as you can over ten frames. Strikes (all ten with "
                  "the first ball) and spares (all ten with two) earn bonus pins, and a perfect game is 300."},
    {"id": "curling",
     "objective": "In curling, you slide stones toward the house, the target at the far end, trying to finish nearer its "
                  "center than any of the other team's stones. Only one team scores in an end, a point per stone closer "
                  "than the opponent's best."},
    {"id": "chess",
     "objective": "Chess is won by checkmating the other king: attacking it so it has no escape. Games can also be drawn, "
                  "for example by stalemate or agreement."},
    {"id": "handball",
     "objective": "Handball is won by throwing the ball into the other team's goal more often, passing and bouncing it with "
                  "your hands. Sides have seven players, and only the goalkeeper may stand in the goal area."},
    {"id": "netball",
     "objective": "Netball is won by shooting the ball through the other team's ring more often. Only the goal shooter and "
                  "goal attack can score, from inside the circle, and nobody may run or dribble with the ball."},
    {"id": "water_polo",
     "objective": "Water polo is won by throwing the ball into the other team's net more often. Each side has six swimmers "
                  "and a goalkeeper, and players can't touch the bottom or push the ball under water."},
    {"id": "ultimate",
     "objective": "In ultimate, your team scores by catching the disc in the end zone it's attacking. Nobody can run with "
                  "the disc, so you move it by passing, and a drop or interception gives it to the other side."},
    {"id": "dodgeball",
     "objective": "Dodgeball is about knocking out the other team by hitting them with thrown balls while dodging theirs. "
                  "Catch a ball thrown at you and the thrower is out, and the last team with players standing wins."},
    {"id": "kickball",
     "objective": "Kickball is played like baseball: kick the rolled ball, run the bases and cross home plate to score, and "
                  "more runs wins."},
    {"id": "polo",
     "objective": "Polo is won by driving the ball between the other team's goal posts more often, hitting it with a long "
                  "mallet from horseback."},
    {"id": "boxing",
     "objective": "Boxing is won by knocking your opponent out or stopping them, or else by landing the cleaner, harder "
                  "punches over the rounds, which the judges score."},
    {"id": "wrestling",
     "objective": "Wrestling is won by pinning both of your opponent's shoulders to the mat, or else by outscoring them "
                  "with takedowns, escapes, reversals and near falls before time runs out."},
    {"id": "mma",
     "objective": "An MMA fight is won by knockout, submission or the judges' decision, with fighters free to strike and "
                  "grapple both standing and on the ground."},
    {"id": "sumo",
     "objective": "A sumo bout is won by pushing your opponent out of the ring, or making any part of them but the soles of "
                  "their feet touch the ground."},
    {"id": "fencing",
     "objective": "Fencing is won on touches: you hit your opponent's target area before they hit you, with the tip in foil "
                  "and epee and the tip or edge in sabre. Elimination bouts go to 15."},
    {"id": "archery",
     "objective": "Archery is about putting your arrows as close to the target's center as you can. Rings score 1 on the "
                  "outside up to 10 in the middle, and the best total wins."},
    {"id": "darts",
     "objective": "In the standard game of darts, 501, you race to bring your score down to exactly zero, and the last dart "
                  "has to land in a double or the bullseye."},
    {"id": "pool",
     "objective": "In eight-ball pool, you pocket every ball in your group, solids or stripes, then sink the 8 ball in a "
                  "pocket you call. Pot the 8 too soon and you lose."},
    {"id": "disc_golf",
     "objective": "Disc golf works like golf: get your disc into each basket in as few throws as you can, and the lowest "
                  "total wins."},
    {"id": "australian_rules",
     "objective": "Australian rules football is won on points from kicks through the posts: between the two tall middle "
                  "posts is a goal, worth 6, and through the side posts is a behind, worth 1."},
    {"id": "formula1",
     "objective": "Formula 1 drivers race to finish as high as they can for points, 25 for a win down to 1 for tenth, and "
                  "the season totals decide the drivers' and constructors' titles."},
]
