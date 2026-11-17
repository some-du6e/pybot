"""Basketball terms beyond sports_terms.py: stats, plays and moves, defenses, court areas, fouls
and violations, and league words (draft lottery, salary cap, All-Star Game, Final Four, Dream
Team, 3x3). Words with other meanings (rebound, steal, block, screen, key, charge) carry a
"sense" list. Format in pybot/modules/glossary.py."""

_BASKETBALL = ["basketball", "basketballs", "nba", "wnba", "ncaa", "court", "hoop", "hoops", "dribble", "dribbling",
               "layup", "dunk", "rim", "backboard", "point guard", "center", "march madness", "fiba", "lakers",
               "celtics", "warriors", "bulls", "knicks"]
_SPORT = ["sport", "sports", "game", "games", "team", "teams", "player", "players", "league", "season", "nfl",
          "nhl", "mlb", "football", "baseball", "hockey", "soccer"]

TERMS = [
    # ---- Stats ----
    {"term": "rebound", "aka": ["rebounds", "rebounding", "offensive rebound", "defensive rebound"],
     "sense": _BASKETBALL,
     "def": "A rebound is grabbing the ball after a missed shot: an offensive rebound keeps the ball for the shooting "
            "team and a defensive one wins it back. Wilt Chamberlain holds the NBA career record, 23,924."},
    {"term": "steal", "aka": ["steals"], "sense": _BASKETBALL + ["defender", "defense"],
     "def": "A steal is when a defender takes the ball away from an opponent, by picking off a pass or poking away a "
            "dribble. John Stockton holds the NBA career record with 3,265."},
    {"term": "block", "aka": ["blocks", "blocked shot", "blocked shots"], "sense": _BASKETBALL,
     "def": "A block is when a defender legally deflects an opponent's shot on its way up, before it starts to fall. "
            "Hakeem Olajuwon holds the NBA career record with 3,830."},
    {"term": "turnover", "aka": ["turnovers"], "sense": _BASKETBALL + _SPORT,
     "def": "A turnover is losing the ball to the other team without getting a shot off, through a bad pass, a "
            "steal, a fumble, traveling or stepping out of bounds. Cutting turnovers is one of the surest ways to win "
            "more games."},
    {"term": "field goal percentage", "aka": ["fg%", "shooting percentage"], "sense": _BASKETBALL,
     "def": "Field goal percentage is the share of a basketball player's shots that go in, free throws not counted. "
            "Around 45% is solid for a guard, and big men who shoot near the rim often top 60%."},
    # ---- Shots and moves ----
    {"term": "layup", "aka": ["lay up", "lay-up", "layups"],
     "def": "A layup is a close-range basketball shot where the player jumps off one foot while moving to the basket "
            "and lays the ball in with one hand, often off the backboard. It's the first shot most players learn."},
    {"term": "jump shot", "aka": ["jumpshot", "jumper"], "sense": _BASKETBALL + ["shoot", "shooting", "shot"],
     "def": "A jump shot is a basketball shot released at the top of a straight-up jump, the standard way to score "
            "from midrange and beyond the three-point line."},
    {"term": "hook shot", "aka": ["skyhook", "sky hook"],
     "def": "A hook shot is a basketball shot where the player, side-on to the basket, sweeps the ball up and over "
            "the head with one arm, which makes it hard to block. Kareem Abdul-Jabbar's skyhook is the most famous."},
    {"term": "fadeaway", "aka": ["fadeaway jumper", "fade away", "fadeaway shot"],
     "def": "A fadeaway is a jump shot taken while leaning or jumping backward, away from the defender, to create "
            "space. Michael Jordan, Kobe Bryant and Dirk Nowitzki, with his one-legged version, were masters of it."},
    {"term": "bank shot", "aka": ["bank shots"],
     "def": "A bank shot bounces off the backboard into the basket, usually from an angle, aimed at the top corner "
            "of the small square above the rim. Tim Duncan was famous for it."},
    {"term": "floater", "aka": ["teardrop", "runner"], "sense": _BASKETBALL + ["shot", "shoot"],
     "def": "A floater, or teardrop, is a soft one-handed basketball shot lofted high from a few feet out, over taller "
            "defenders near the rim. Small guards like Tony Parker relied on it."},
    {"term": "and one", "aka": ["and-one", "and 1", "and1", "three point play"],
     "def": "An and-one is when a basketball player is fouled while scoring: the basket counts and they get one free "
            "throw, a chance for a three-point play, or a four-point play on a made three."},
    {"term": "euro step", "aka": ["eurostep", "euro-step"],
     "def": "The euro step is a basketball move where a player driving to the basket steps one way, then quickly the "
            "other way on the second step, to get around the defender for a layup. Manu Ginobili made it famous in "
            "the NBA."},
    {"term": "crossover", "aka": ["crossover dribble", "crossovers"], "sense": _BASKETBALL + ["defender"],
     "def": "A crossover is a dribble move where the player switches the ball quickly from one hand to the other in "
            "front of the body to change direction and shake the defender. Allen Iverson's was legendary."},
    {"term": "box out", "aka": ["boxing out", "box outs", "block out", "blocking out"],
     "def": "Boxing out means getting between your opponent and the basket when a shot goes up and holding them off "
            "with your back and hips, so you're first to the rebound."},
    {"term": "fast break", "aka": ["fastbreak", "fast breaks", "transition offense"],
     "def": "A fast break is a quick basketball attack after a steal or rebound: the team races the ball up the court "
            "before the defense sets up, often for an easy layup or dunk."},
    # ---- Plays and defenses ----
    {"term": "pick and roll", "aka": ["pick-and-roll", "pick n roll", "screen and roll", "pick and rolls"],
     "def": "The pick and roll is basketball's most common play: a teammate sets a screen on the ball handler's "
            "defender, then rolls toward the basket for a pass while the ball handler drives or shoots. John Stockton "
            "and Karl Malone made it famous."},
    {"term": "screen", "aka": ["pick", "screens"], "sense": _BASKETBALL,
     "def": "In basketball a screen, or pick, is when an offensive player stands still in a defender's path to free a "
            "teammate for a shot or drive. Moving while setting it is an offensive foul."},
    {"term": "zone defense", "aka": ["zone defence", "zone", "2 3 zone", "2-3 zone", "zone defenses"],
     "sense": _BASKETBALL + ["defense", "defence", "coach", "coaching"],
     "def": "In a zone defense each basketball defender guards an area rather than one opponent, like the 2-3 zone "
            "with two players up top and three near the basket. It protects the paint but can leave outside "
            "shooters open."},
    {"term": "man to man defense", "aka": ["man-to-man defense", "man to man", "man-to-man", "man defense",
                                           "man to man defence"],
     "sense": _BASKETBALL + ["defense", "defence", "coach", "soccer"],
     "def": "In man-to-man defense each defender guards one opponent wherever they go, the most common defense in "
            "basketball. It makes everyone responsible for a player but can be beaten by screens and quick drives."},
    {"term": "full court press", "aka": ["full-court press", "press defense", "full court pressure"],
     "def": "A full-court press is a basketball defense that pressures the ball handler the whole length of the court, "
            "often trapping with two defenders after the inbound pass, to force turnovers. It's tiring, so teams use "
            "it in bursts."},
    {"term": "triangle offense", "aka": ["triangle offence", "the triangle"],
     "def": "The triangle offense is a basketball system of spacing and reads built on a sideline triangle of three "
            "players. Phil Jackson used it to win 11 NBA titles with Michael Jordan's Bulls and Kobe Bryant's Lakers."},
    # ---- Court areas ----
    {"term": "the paint", "aka": ["paint", "the key", "the lane", "painted area", "key", "lane"],
     "sense": _BASKETBALL,
     "def": "The paint, also called the key or the lane, is the painted rectangle under the basket that runs out to "
            "the free throw line. Offensive players can't stay in it for more than three seconds at a time."},
    {"term": "three point line", "aka": ["three-point line", "3 point line", "3-point line", "three point arc", "arc"],
     "sense": _BASKETBALL + ["three", "threes", "shot", "shoot"],
     "def": "The three-point line is the arc beyond which a made basket counts three points: 23 feet 9 inches from the "
            "hoop at the top in the NBA, 22 feet in the corners, and 6.75 m under FIBA rules. The NBA adopted it in "
            "1979."},
    {"term": "free throw line", "aka": ["foul line", "charity stripe"], "sense": _BASKETBALL + ["free throw"],
     "def": "The free throw line is 15 feet from the backboard, where a fouled player takes unguarded free throws "
            "worth one point each."},
    {"term": "backcourt", "aka": ["back court"], "sense": _BASKETBALL + ["guard", "guards"],
     "def": "In basketball the backcourt is the half of the court a team defends, and also its guards, the point "
            "guard and shooting guard. The frontcourt is the attacking half, and the forwards and center."},
    {"term": "frontcourt", "aka": ["front court"], "sense": _BASKETBALL,
     "def": "In basketball the frontcourt is the half of the court a team attacks, and also its big players, the "
            "forwards and center. The backcourt is the other half, and the guards."},
    # ---- Fouls and violations ----
    {"term": "personal foul", "aka": ["personal fouls", "common foul"],
     "def": "A personal foul is illegal contact with an opponent in basketball, like pushing, holding or hitting a "
            "shooter's arm. A player fouls out after six in the NBA or five in college and FIBA games."},
    {"term": "flagrant foul", "aka": ["flagrant", "flagrant 1", "flagrant 2"],
     "def": "A flagrant foul is unnecessary or excessive contact in basketball, like a swing at the head. The fouled "
            "team gets two free throws and the ball, and a Flagrant 2 also gets the fouler ejected."},
    {"term": "charge", "aka": ["charging", "offensive foul", "charging foul", "take a charge"], "sense": _BASKETBALL,
     "def": "A charge is an offensive foul when a player with the ball runs into a defender who has already set "
            "position in his path. If the defender is still moving it's a blocking foul instead, one of the toughest "
            "calls in the game."},
    {"term": "blocking foul", "aka": ["block foul"],
     "def": "A blocking foul is called on a basketball defender who steps into a driving player's path without "
            "setting position first, or slides under a player in the air. It's the opposite call to a charge."},
    {"term": "goaltending", "aka": ["goal tending", "basket interference"],
     "def": "Goaltending is a basketball violation for blocking a shot on its way down toward the basket, or touching "
            "it while it's directly above the rim. The basket counts anyway."},
    {"term": "jump ball", "aka": ["tip off", "tip-off", "tipoff"],
     "def": "A jump ball starts a basketball game: the referee tosses the ball up between two players at center court "
            "and each tries to tip it to a teammate. It's also used to settle a held ball in the NBA."},
    {"term": "three second rule", "aka": ["three seconds", "3 second rule", "three second violation",
                                          "3 second violation", "three seconds in the key"],
     "def": "The three-second rule says an offensive basketball player can't stay in the paint for more than three "
            "seconds while their team has the ball. The NBA also has a defensive three-second rule against camping "
            "in the lane."},
    {"term": "backcourt violation", "aka": ["over and back", "half court violation"],
     "def": "A backcourt violation is when a basketball team brings the ball over the half-court line and then sends "
            "it back across into its own half. The other team gets the ball, and NBA and FIBA teams also have just 8 "
            "seconds to get the ball across."},
    {"term": "bonus", "aka": ["the bonus", "penalty situation", "in the bonus"], "sense": _BASKETBALL + ["foul", "fouls"],
     "def": "In basketball a team is in the bonus once the other side commits a set number of fouls in a period, five "
            "per quarter in the NBA: from then on every defensive foul sends the fouled player to the line."},
    # ---- People and league words ----
    {"term": "sixth man", "aka": ["sixth man of the year"],
     "def": "The sixth man is a basketball team's best player off the bench, the first substitute in. The NBA's "
            "Sixth Man of the Year award honors the best one each season."},
    {"term": "rookie", "aka": ["rookies", "rookie of the year"], "sense": _BASKETBALL + _SPORT,
     "def": "A rookie is an athlete in their first season in a pro league, like a player just out of the draft. Each "
            "big league names a Rookie of the Year, and LeBron James and Michael Jordan both won the NBA's."},
    {"term": "free agent", "aka": ["free agency", "free agents"], "sense": _BASKETBALL + _SPORT + ["contract", "sign"],
     "def": "A free agent is a player whose contract has run out and who can sign with any team. In the NBA, free "
            "agency opens each summer on June 30, and teams can offer deals within the salary cap rules."},
    {"term": "salary cap", "aka": ["luxury tax", "soft cap", "hard cap"],
     "def": "A salary cap limits how much a team can spend on player salaries in a season, to keep leagues "
            "competitive. The NBA has a soft cap with exceptions and a luxury tax above it, while the NFL and NHL "
            "have hard caps."},
    {"term": "draft lottery", "aka": ["nba draft lottery", "lottery pick", "lottery picks"],
     "def": "The NBA draft lottery decides the order of the top four picks among the 14 teams that missed the "
            "playoffs, with ping pong balls; the three worst teams have the best odds, 14% each, at the first pick."},
    {"term": "all star game", "aka": ["all-star game", "nba all star game", "nba all-star game", "all star weekend",
                                      "all-star weekend", "all stars", "all-stars"],
     "sense": _BASKETBALL + _SPORT + ["mlb", "nhl", "nfl"],
     "def": "An All-Star Game is a midseason exhibition between a league's best players, picked by fans, players and "
            "media. The NBA's, in February, comes with the slam dunk contest and the three-point contest on All-Star "
            "weekend."},
    {"term": "slam dunk contest", "aka": ["dunk contest", "nba dunk contest", "slam dunk competition"],
     "def": "The Slam Dunk Contest is the NBA's All-Star weekend event where players try their most creative dunks, "
            "scored by judges. Michael Jordan's free-throw-line dunk in 1988 and Vince Carter's 2000 show are the "
            "most famous."},
    {"term": "three point contest", "aka": ["three-point contest", "3 point contest", "three point shootout"],
     "def": "The Three-Point Contest is the NBA's All-Star weekend shootout: players race the clock to shoot five racks "
            "of balls from around the arc, with bonus money balls. Larry Bird and Craig Hodges won it three times "
            "each."},
    {"term": "dream team", "aka": ["the dream team", "1992 dream team"], "sense": _BASKETBALL + _SPORT + ["olympics",
                                                                                                         "olympic"],
     "def": "The Dream Team was the 1992 US Olympic men's basketball team, the first with NBA players, including "
            "Michael Jordan, Magic Johnson and Larry Bird. It won every game by an average of 44 points on the way "
            "to gold in Barcelona."},
    {"term": "final four", "aka": ["the final four"],
     "def": "The Final Four is the last four teams in the NCAA college basketball tournament, which play the "
            "semifinals and the championship game in one city in early April, the climax of March Madness."},
    {"term": "3x3 basketball", "aka": ["3x3", "3 on 3 basketball", "three on three basketball", "3 x 3 basketball"],
     "def": "3x3 basketball is a half-court game of three against three with one hoop, a 12-second shot clock and "
            "games to 21 points or 10 minutes. It became an Olympic sport at Tokyo 2020."},
    {"term": "streetball", "aka": ["street ball", "street basketball"],
     "def": "Streetball is basketball played outdoors on playground courts, with looser rules, trash talk and flashy "
            "dribbling. New York's Rucker Park is its most famous court."},
    {"term": "pickup basketball", "aka": ["pickup game", "pickup games", "pick up game", "pick-up game",
                                          "pickup ball", "pick up basketball"],
     "sense": _BASKETBALL + ["park", "gym", "court"],
     "def": "A pickup game is informal basketball at a park or gym: players show up, split into teams on the spot and "
            "usually play to 11 or 21, calling their own fouls, with the winners staying on."},
    {"term": "horse", "aka": ["h o r s e", "game of horse"], "sense": ["basketball", "shot", "shots", "shoot",
                                                                         "shooting", "hoop", "hoops"],
     "def": "HORSE is a basketball shooting game for two or more players: when someone makes a shot, the next player "
            "has to copy it, and each miss earns a letter of H-O-R-S-E. Spell the whole word and you're out."},
]
