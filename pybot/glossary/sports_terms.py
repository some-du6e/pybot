"""Sports terms: positions, plays, scoring words and jargon from basketball, American football,
soccer, baseball, tennis, golf, hockey, cricket, rugby, cycling, boxing and motor racing. Terms
that are also ordinary words carry a "sense" list. Format in pybot/modules/glossary.py."""

_BASKETBALL = ["basketball", "nba", "wnba", "court", "hoop", "hoops"]
_FOOTBALL = ["football", "nfl", "quarterback", "touchdown", "super bowl", "gridiron"]
_SOCCER = ["soccer", "football", "premier league", "goal", "match", "fifa", "world cup"]
_BASEBALL = ["baseball", "mlb", "softball", "inning", "innings", "pitcher", "batter"]
_TENNIS = ["tennis", "wimbledon", "serve", "racket", "racquet"]
_GOLF = ["golf", "golfer", "golfers", "course", "hole", "holes", "par"]
_HOCKEY = ["hockey", "nhl", "puck", "ice"]
_CRICKET = ["cricket", "batsman", "batter", "bowler", "wicket", "test match", "t20"]
_RUGBY = ["rugby"]
_SPORT = ["sport", "sports", "game", "games", "team", "teams", "player", "players", "league", "match", "season"]

TERMS = [
    # ---- Basketball ----
    {"term": "point guard",
     "def": "The point guard runs a basketball team's offense: usually the best ball-handler and passer, they bring the "
            "ball up the court, call plays and set up teammates. Magic Johnson, Stephen Curry and Chris Paul are famous "
            "point guards."},
    {"term": "shooting guard",
     "def": "The shooting guard is a basketball team's main outside scorer, playing beside the point guard and shooting "
            "from midrange and three-point range. Michael Jordan and Kobe Bryant were shooting guards."},
    {"term": "small forward",
     "def": "The small forward is basketball's most versatile position, a wing who scores, rebounds and defends on both "
            "the perimeter and inside. LeBron James and Larry Bird are famous small forwards."},
    {"term": "power forward",
     "def": "The power forward plays close to the basket in basketball, rebounding, defending big players and scoring "
            "inside, though modern ones also shoot threes. Tim Duncan and Dirk Nowitzki were great power forwards."},
    {"term": "center", "aka": ["centre"], "sense": _BASKETBALL + _HOCKEY + _FOOTBALL,
     "def": "In basketball the center is usually the tallest player, who protects the rim, rebounds and scores near the "
            "basket, like Shaquille O'Neal or Nikola Jokic. In hockey the center takes face-offs, and in American "
            "football he snaps the ball to the quarterback."},
    {"term": "triple double", "aka": ["triple-double"],
     "def": "A triple-double is when a basketball player reaches double figures in three stat categories in one game, "
            "usually points, rebounds and assists, like 20 points, 11 rebounds and 10 assists. Russell Westbrook has "
            "the most in NBA history."},
    {"term": "double double", "aka": ["double-double"],
     "def": "A double-double is when a basketball player reaches 10 or more in two stat categories in one game, most "
            "often points and rebounds, like 18 points and 12 rebounds."},
    {"term": "alley oop", "aka": ["alley-oop"],
     "def": "An alley-oop is a basketball play where one player lobs the ball near the rim and a teammate leaps, catches "
            "it in the air and dunks or lays it in before landing."},
    {"term": "shot clock",
     "def": "The shot clock is the timer that limits how long a basketball team can hold the ball before shooting: 24 "
            "seconds in the NBA and FIBA, 30 in NCAA men's and women's games. If no shot hits the rim in time, the other "
            "team gets the ball."},
    {"term": "traveling", "aka": ["travelling", "travel violation"], "sense": _BASKETBALL,
     "def": "Traveling is a basketball violation where a player holding the ball takes too many steps, usually more than "
            "two, without dribbling, or moves their pivot foot. The other team gets the ball."},
    {"term": "double dribble",
     "def": "A double dribble is a basketball violation for dribbling with both hands at once, or for stopping your "
            "dribble and then starting to dribble again. The other team gets the ball."},
    {"term": "technical foul",
     "def": "A technical foul in basketball punishes unsportsmanlike conduct, like arguing with referees, taunting or "
            "hanging on the rim, rather than physical contact during play. The other team gets a free throw, and two "
            "technicals get a player ejected."},
    {"term": "buzzer beater", "aka": ["buzzer-beater"],
     "def": "A buzzer beater is a shot released just before the game clock or shot clock runs out that goes in after the "
            "buzzer sounds, often winning the game at the last second."},
    {"term": "air ball", "aka": ["airball"],
     "def": "An air ball is a basketball shot that misses everything, the rim, the net and the backboard, often greeted "
            "by the crowd chanting 'air ball'."},

    # ---- American football ----
    {"term": "quarterback",
     "def": "The quarterback is the leader of an American football offense: he takes the snap, calls plays, and throws "
            "passes or hands off to running backs. Tom Brady, Peyton Manning and Patrick Mahomes are famous "
            "quarterbacks."},
    {"term": "linebacker",
     "def": "A linebacker is a defensive player in American football who lines up behind the defensive linemen and "
            "tackles runners, covers receivers and rushes the quarterback. Lawrence Taylor and Ray Lewis were "
            "legendary linebackers."},
    {"term": "wide receiver",
     "def": "A wide receiver is an American football player who lines up near the sideline and runs routes to catch "
            "passes from the quarterback. Jerry Rice is the greatest receiver in NFL history."},
    {"term": "running back",
     "def": "A running back lines up behind the quarterback in American football and mainly carries the ball on running "
            "plays, while also catching short passes and blocking. Walter Payton, Barry Sanders and Emmitt Smith were "
            "famous running backs."},
    {"term": "tight end",
     "def": "A tight end lines up at the end of the offensive line in American football, both blocking like a lineman "
            "and catching passes like a receiver. Travis Kelce and Rob Gronkowski are famous tight ends."},
    {"term": "first down",
     "def": "A first down is the first of four tries the offense gets to gain 10 yards in American football. Gaining the "
            "10 yards earns a new first down, and failing usually means punting the ball away on fourth down."},
    {"term": "field goal", "sense": _FOOTBALL + ["kicker", "kick"],
     "def": "A field goal in American football is worth 3 points: the kicker boots the ball between the upright goalposts "
            "and over the crossbar, usually on fourth down when a touchdown is unlikely."},
    {"term": "extra point", "aka": ["point after touchdown", "pat"],
     "def": "The extra point is the 1-point kick a team tries after scoring a touchdown in American football, from the "
            "15-yard line in the NFL. Teams can instead go for a 2-point conversion from the 2-yard line."},
    {"term": "two point conversion", "aka": ["2 point conversion", "two-point conversion"],
     "def": "A two-point conversion is a play after a touchdown in American football where the team runs or passes the "
            "ball into the end zone from the 2-yard line for 2 points, instead of kicking for 1."},
    {"term": "interception", "sense": _FOOTBALL + ["pass", "throw", "threw", "basketball"],
     "def": "An interception is when a defensive player catches a pass meant for the other team, instantly winning the "
            "ball for their team, in American football and other sports."},
    {"term": "fumble", "sense": _FOOTBALL + ["ball"],
     "def": "A fumble in American football is when a player carrying the ball loses hold of it before being tackled or "
            "going out of bounds, and either team can recover it."},
    {"term": "sack", "sense": _FOOTBALL + ["quarterback"],
     "def": "A sack is when a defender tackles the quarterback behind the line of scrimmage before he can throw a pass, "
            "losing the offense yards."},
    {"term": "punt", "sense": _FOOTBALL + ["kick", "fourth down", "rugby"],
     "def": "A punt is a kick in American football where the punter drops the ball and kicks it before it hits the ground, "
            "usually on fourth down, to push the other team back as far as possible."},
    {"term": "hail mary", "sense": _FOOTBALL + ["pass", "throw"],
     "def": "A Hail Mary is a long, desperate pass thrown toward the end zone at the end of a half or game in American "
            "football, hoping a receiver catches it for a touchdown."},
    {"term": "red zone", "sense": _FOOTBALL,
     "def": "The red zone is the area inside the opponent's 20-yard line in American football, where the offense is close "
            "to scoring and the defense stiffens."},
    {"term": "onside kick",
     "def": "An onside kick is a short kickoff in American football that the kicking team tries to recover itself after "
            "it travels 10 yards, usually when trailing late in a game."},

    # ---- Soccer ----
    {"term": "var", "aka": ["video assistant referee"],
     "def": "VAR, the video assistant referee, is a team of officials who review video of key moments in soccer, goals, "
            "penalties, red cards and mistaken identity, and advise the referee, who can check a pitchside monitor. "
            "It has been used at the World Cup since 2018."},
    {"term": "striker", "sense": _SOCCER,
     "def": "A striker is a soccer team's most advanced forward, whose main job is scoring goals. Erling Haaland, Harry "
            "Kane and Robert Lewandowski are famous strikers."},
    {"term": "midfielder",
     "def": "A midfielder plays in the middle of a soccer field, linking defense and attack: defensive midfielders win "
            "the ball back, central ones control passing, and attacking ones create chances."},
    {"term": "winger", "sense": _SOCCER + _HOCKEY + _RUGBY,
     "def": "A winger is an attacking player who plays near the sideline, using speed and dribbling to beat defenders "
            "and cross or cut inside to shoot, in soccer, hockey and rugby."},
    {"term": "goalkeeper", "aka": ["goalie", "keeper"], "sense": _SOCCER + _HOCKEY + ["goal", "goals", "net"],
     "def": "The goalkeeper guards the goal and is the only soccer player allowed to handle the ball, within their own "
            "penalty area. In hockey the goalie wears heavy pads and blocks shots with the stick, pads and glove."},
    {"term": "clean sheet", "aka": ["shutout"], "sense": _SOCCER + _HOCKEY + _BASEBALL + ["goalkeeper", "goalie"],
     "def": "A clean sheet, or shutout, is when a team doesn't concede a single goal or run in a game, a stat credited to "
            "the goalkeeper and defense in soccer and the goalie in hockey."},
    {"term": "stoppage time", "aka": ["injury time", "added time"],
     "def": "Stoppage time is the extra time a soccer referee adds at the end of each half to make up for time lost to "
            "injuries, substitutions, goal celebrations and VAR checks, usually a few minutes."},
    {"term": "extra time", "sense": _SOCCER + _RUGBY + ["knockout", "final", "tie", "tied", "draw"],
     "def": "Extra time is two 15-minute periods played when a knockout soccer match is tied after 90 minutes; if it's "
            "still level, a penalty shootout decides the winner."},
    {"term": "penalty shootout", "aka": ["shootout"], "sense": _SOCCER + _HOCKEY + ["penalty", "penalties", "tied", "tie"],
     "def": "A penalty shootout decides a tied soccer knockout match: each team takes five penalty kicks in turn, and if "
            "they're still level it goes to sudden death. Hockey uses a similar shootout after overtime."},
    {"term": "own goal",
     "def": "An own goal is when a player accidentally puts the ball into their own team's net, giving the goal to the "
            "other side."},
    {"term": "nutmeg",  "sense": _SOCCER + ["legs", "ball", "defender"],
     "def": "A nutmeg is a soccer trick where a player plays the ball between an opponent's legs and collects it on the "
            "other side, a classic way to embarrass a defender."},
    {"term": "bicycle kick", "aka": ["overhead kick", "scissor kick"],
     "def": "A bicycle kick is an acrobatic soccer shot where a player throws their body into the air backward and kicks "
            "the ball over their own head, often in a pedaling motion."},
    {"term": "relegation",
     "def": "Relegation is when the teams that finish at the bottom of a soccer league drop down to the division below, "
            "while the top teams there are promoted. In the Premier League the bottom three go down each season."},
    {"term": "derby", "sense": _SOCCER + ["rivals", "rivalry", "local", "match"],
     "def": "A derby is a match between two local rival teams, usually from the same city, like the Manchester derby or "
            "Real Madrid against Atletico Madrid."},
    {"term": "throw in", "aka": ["throw-in"],
     "def": "A throw-in restarts a soccer match after the ball crosses the sideline: a player from the team that didn't "
            "touch it last throws it in with both hands from behind the head, keeping both feet on the ground."},

    # ---- Baseball ----
    {"term": "shortstop",
     "def": "The shortstop plays between second and third base in baseball, usually the most athletic infielder, who "
            "covers the most ground and makes long throws to first. Derek Jeter and Cal Ripken Jr. were famous "
            "shortstops."},
    {"term": "catcher", "sense": _BASEBALL,
     "def": "The catcher crouches behind home plate in baseball, catching pitches, calling which pitch to throw, and "
            "throwing out runners trying to steal, in a mask, chest protector and shin guards."},
    {"term": "designated hitter", "aka": ["dh"],
     "def": "The designated hitter is a player who bats in place of the pitcher but doesn't play in the field. Both MLB "
            "leagues have used the DH since 2022."},
    {"term": "strikeout",
     "def": "A strikeout is when a pitcher gets three strikes on a batter, putting them out, by swings and misses, called "
            "strikes in the zone, or foul balls before the third strike."},
    {"term": "rbi", "aka": ["run batted in", "runs batted in"],
     "def": "An RBI, or run batted in, is credited to a batter for each run that scores because of their hit, walk, "
            "sacrifice or other play at the plate. Hank Aaron holds the career record with 2,297."},
    {"term": "era", "aka": ["earned run average"], "sense": _BASEBALL + ["pitcher", "pitchers", "pitching"],
     "def": "ERA, earned run average, measures a baseball pitcher by the earned runs they allow per nine innings, so an "
            "ERA under 3.00 is excellent. Runs that score because of errors don't count."},
    {"term": "bunt", "sense": _BASEBALL + ["bat", "batter", "hit"],
     "def": "A bunt is when a baseball batter holds the bat out and taps the ball softly into the infield instead of "
            "swinging, usually to move a runner up a base or to beat the throw to first."},
    {"term": "double play",
     "def": "A double play is when the defense gets two outs on one play, most often by throwing to second base and then "
            "on to first after a ground ball."},
    {"term": "no hitter", "aka": ["no-hitter"],
     "def": "A no-hitter is a baseball game in which a pitcher or pitchers allow no hits for at least nine innings, though "
            "batters may reach base on walks or errors. Nolan Ryan threw a record seven."},
    {"term": "perfect game",
     "def": "A perfect game in baseball is when no batter on the other team reaches base at all for nine innings, no "
            "hits, walks or errors, 27 up and 27 down. It has happened only 24 times in MLB history."},
    {"term": "bullpen", "sense": _BASEBALL + ["pitcher", "pitchers", "reliever", "relievers"],
     "def": "The bullpen is a baseball team's relief pitchers, and the area where they warm up during the game, beyond "
            "the outfield fence or along the foul lines."},
    {"term": "walk off", "aka": ["walk-off", "walkoff"],
     "def": "A walk-off is a hit or play that wins the game for the home team in its last turn at bat, so the players "
            "walk off the field right away. A walk-off home run is the most dramatic kind."},
    {"term": "inning", "aka": ["innings"], "sense": _BASEBALL + _CRICKET,
     "def": "An inning is a division of a baseball game in which each team bats once until it makes three outs; games "
            "have nine. In cricket, an innings is one team's turn to bat, ending after 10 wickets or the allotted "
            "overs."},

    # ---- Tennis ----
    {"term": "deuce", "sense": _TENNIS,
     "def": "Deuce is the score of 40-40 in a tennis game. From deuce a player must win two points in a row to take the "
            "game: the next point gives them advantage, and losing it goes back to deuce."},
    {"term": "love", "sense": _TENNIS + ["score", "15", "30", "40"],
     "def": "In tennis, love means zero, so 15-love means the server has 15 and the receiver none. One theory traces it "
            "to the French l'oeuf, egg, for the zero-like shape."},
    {"term": "double fault",
     "def": "A double fault in tennis is when the server misses both serves, hitting into the net or outside the service "
            "box, which loses the point."},
    {"term": "tiebreak", "aka": ["tie break", "tiebreaker", "tie breaker"], "sense": _TENNIS + ["set", "volleyball"],
     "def": "A tiebreak decides a tennis set tied at 6-6: players race to seven points with a two-point lead, switching "
            "serve every two points, and the winner takes the set 7-6. Grand Slams play a 10-point tiebreak at 6-6 in "
            "the final set."},
    {"term": "let", "sense": _TENNIS + ["serve", "net"],
     "def": "In tennis, a let is a serve that clips the net and still lands in the correct box. It's replayed with no "
            "penalty."},
    {"term": "volley", "sense": _TENNIS + ["net", "racket", "soccer"],
     "def": "A volley is a shot hit before the ball bounces, most often by a tennis player at the net. In soccer, a volley "
            "is kicking the ball out of the air before it touches the ground."},
    {"term": "drop shot",
     "def": "A drop shot is a soft shot that barely clears the net and lands short, used in tennis, badminton and squash "
            "to catch an opponent standing far behind the baseline."},

    # ---- Golf ----
    {"term": "bogey", "sense": _GOLF,
     "def": "In golf, a bogey is a score of one over par on a hole, like a 5 on a par 4; two over is a double bogey."},
    {"term": "eagle", "sense": _GOLF,
     "def": "In golf, an eagle is a score of two under par on a hole, like a 3 on a par 5 or a hole in one on a par 3. "
            "Three under is an albatross, or double eagle."},
    {"term": "albatross", "aka": ["double eagle"], "sense": _GOLF,
     "def": "An albatross, or double eagle, is a score of three under par on a golf hole, like a 2 on a par 5, one of the "
            "rarest shots in golf."},
    {"term": "hole in one", "aka": ["hole-in-one", "ace in golf"],
     "def": "A hole in one is hitting the ball from the tee straight into the cup with a single stroke, almost always on a "
            "par 3. The odds for an average golfer are about 12,500 to 1."},
    {"term": "mulligan",
     "def": "A mulligan is an unofficial do-over in casual golf, a second try at a bad shot, usually off the first tee, "
            "without counting the first one. It isn't allowed in competition."},
    {"term": "fairway", "sense": _GOLF + ["tee", "drive"],
     "def": "The fairway is the closely mowed strip of grass between a golf hole's tee and green, where you want your tee "
            "shot to land, as opposed to the longer grass of the rough."},
    {"term": "caddie", "aka": ["caddy"], "sense": _GOLF + ["clubs", "pga"],
     "def": "A caddie carries a golfer's bag and clubs and, at higher levels, advises on distances, club choice, wind and "
            "how putts will break."},

    # ---- Hockey ----
    {"term": "power play", "sense": _HOCKEY + ["penalty"],
     "def": "A power play in hockey is when one team has more skaters on the ice because an opponent is serving a "
            "penalty, usually five against four for two minutes, giving it a strong chance to score."},
    {"term": "icing", "sense": _HOCKEY + ["puck"],
     "def": "Icing in hockey is when a player shoots the puck from their own half all the way past the opponent's goal "
            "line without it being touched. Play stops and the face-off moves back to the offending team's end."},
    {"term": "face off", "aka": ["faceoff", "face-off"], "sense": _HOCKEY + ["puck", "lacrosse"],
     "def": "A face-off restarts play in hockey: the referee drops the puck between two opposing centers, who battle to "
            "win it back to a teammate."},
    {"term": "penalty box", "aka": ["sin bin"], "sense": _HOCKEY + _RUGBY + ["penalty", "penalties"],
     "def": "The penalty box is where a hockey player sits out a penalty, usually two minutes, while their team plays a "
            "man short. Rugby's version is the sin bin, used for 10 minutes after a yellow card."},

    # ---- Cricket and rugby ----
    {"term": "over", "sense": _CRICKET,
     "def": "In cricket, an over is a set of six legal balls bowled by one bowler from one end of the pitch. Then another "
            "bowler bowls the next over from the other end. One-day games have 50 overs per side and T20 games 20."},
    {"term": "wicket", "sense": _CRICKET,
     "def": "In cricket, the wicket is the set of three stumps topped by two bails that the bowler aims at, and taking a "
            "wicket means getting a batter out. The pitch itself is also sometimes called the wicket."},
    {"term": "lbw", "aka": ["leg before wicket"],
     "def": "LBW, leg before wicket, is a way of getting out in cricket when the ball hits the batter's leg or body and "
            "the umpire judges it would otherwise have gone on to hit the stumps."},
    {"term": "duck", "sense": _CRICKET,
     "def": "In cricket, a duck is when a batter gets out without scoring a run; out first ball is a golden duck."},
    {"term": "yorker",
     "def": "A yorker is a cricket delivery aimed to pitch right at the batter's feet, under the bat, one of the hardest "
            "balls to hit and a favorite at the end of limited-overs innings."},
    {"term": "googly",
     "def": "A googly is a deceptive cricket delivery from a leg-spinner that spins the opposite way to their normal "
            "leg-break, turning into a right-handed batter instead of away."},
    {"term": "try", "sense": _RUGBY,
     "def": "In rugby, a try is scored by grounding the ball over the opponents' try line, worth 5 points in rugby union "
            "and 4 in rugby league, followed by a conversion kick for 2."},
    {"term": "lineout", "aka": ["line out"], "sense": _RUGBY,
     "def": "A lineout restarts a rugby game after the ball goes into touch: forwards from both teams line up and players "
            "are lifted to catch the ball thrown in straight down the middle."},
    {"term": "ruck", "sense": _RUGBY,
     "def": "A ruck forms in rugby when the ball is on the ground after a tackle and players from each side bind and push "
            "over it, trying to win the ball with their feet; hands aren't allowed."},
    {"term": "knock on", "aka": ["knock-on"], "sense": _RUGBY,
     "def": "A knock-on in rugby is when a player drops the ball or knocks it forward with their hand or arm. Play "
            "restarts with a scrum to the other team."},

    # ---- Cycling, boxing and motor racing ----
    {"term": "yellow jersey", "aka": ["maillot jaune"],
     "def": "The yellow jersey is worn by the overall leader of the Tour de France, the rider with the lowest total time, "
            "and whoever wears it after the last stage in Paris wins the race."},
    {"term": "domestique",
     "def": "A domestique is a team cyclist who works for the leader, fetching water bottles, sheltering them from the "
            "wind and setting the pace on climbs, rather than riding for their own result."},
    {"term": "time trial",
     "def": "A time trial is a cycling race against the clock, where riders start one at a time and the fastest time "
            "wins, with no drafting allowed."},
    {"term": "knockout", "aka": ["ko"], "sense": ["boxing", "boxer", "fight", "punch", "mma", "ufc", "round"],
     "def": "A knockout in boxing or MMA is when a fighter is knocked down and can't get up before the referee counts to "
            "10, ending the fight. A technical knockout, or TKO, is when the referee or a doctor stops it instead."},
    {"term": "technical knockout", "aka": ["tko"],
     "def": "A technical knockout, or TKO, is when a boxing or MMA referee stops a fight because a fighter can't defend "
            "themselves, or a doctor or corner stops it, even though they weren't counted out."},
    {"term": "southpaw",
     "def": "A southpaw is a left-handed boxer who stands with the right foot and hand forward, the mirror of an orthodox "
            "stance; the word is also used for left-handed pitchers in baseball."},
    {"term": "pound for pound", "aka": ["pound-for-pound", "p4p"],
     "def": "Pound for pound ranks fighters as if they were all the same weight, so it compares skill rather than size. "
            "Sugar Ray Robinson is often called the greatest pound-for-pound boxer."},
    {"term": "pole position", "sense": ["f1", "formula 1", "race", "racing", "grand prix", "nascar", "qualifying"],
     "def": "Pole position is the first place on the starting grid of a motor race, earned by the fastest driver in "
            "qualifying. Lewis Hamilton has the most in Formula 1."},
    {"term": "pit stop", "sense": ["f1", "formula 1", "race", "racing", "grand prix", "nascar", "car", "tires", "tyres"],
     "def": "A pit stop is when a racing car pulls into the pit lane for new tires, repairs or, in NASCAR, fuel. A Formula "
            "1 crew can change all four tires in about two seconds."},
    {"term": "safety car", "aka": ["pace car"],
     "def": "A safety car, or pace car in NASCAR and IndyCar, leads the field at reduced speed after a crash or debris on "
            "the track, so marshals can clear it safely. Overtaking isn't allowed behind it."},
    {"term": "yokozuna",
     "def": "Yokozuna is the highest rank in sumo wrestling, given only to wrestlers who win consistently at the top level "
            "and show dignity. Fewer than 80 wrestlers have reached it in about 300 years."},
    {"term": "sumo", "aka": ["sumo wrestling"],
     "def": "Sumo is Japan's national sport, a form of wrestling where two large wrestlers try to push each other out of "
            "a circular ring or make them touch the ground with anything but their feet. Bouts often last only seconds, "
            "and six major tournaments are held each year."},
    # ---- Leagues and events ----
    {"term": "champions league", "aka": ["uefa champions league"],
     "def": "The UEFA Champions League is Europe's top club soccer competition, played each season from September to a "
            "final in late May or early June between the best teams from Europe's leagues. Real Madrid has won it a "
            "record 15 times."},
    {"term": "premier league", "aka": ["english premier league", "epl"],
     "def": "The Premier League is England's top soccer division, 20 clubs playing 38 matches from August to May, with the "
            "bottom three relegated. Founded in 1992, it's the most-watched league in the world, and Manchester United "
            "has won it the most times."},
    {"term": "la liga",
     "def": "La Liga is Spain's top soccer league, with 20 clubs, long dominated by Real Madrid and FC Barcelona, which "
            "between them have won most of its titles."},
    {"term": "ryder cup",
     "def": "The Ryder Cup is golf's biggest team event, a three-day match every two years between 12 of the best players "
            "from Europe and the United States, played as foursomes, four-balls and singles matches. It began in 1927."},
    {"term": "the masters", "aka": ["masters tournament"], "sense": ["golf", "golfer", "golfers", "augusta", "green jacket"],
     "def": "The Masters is the first of golf's four men's majors each year, played every April at Augusta National in "
            "Georgia, where the winner gets a green jacket. Jack Nicklaus won it a record six times."},
    {"term": "nba finals",
     "def": "The NBA Finals is the best-of-seven championship series played each June between the winners of the Eastern "
            "and Western Conferences, and the winning team gets the Larry O'Brien Trophy."},
    {"term": "kentucky derby",
     "def": "The Kentucky Derby is America's most famous horse race, run for three-year-old thoroughbreds over 1 1/4 miles "
            "at Churchill Downs in Louisville on the first Saturday in May, every year since 1875. Called the most "
            "exciting two minutes in sports, it's the first leg of the Triple Crown."},
    {"term": "triple crown", "sense": ["horse", "horses", "racing", "derby", "preakness", "belmont", "thoroughbred"],
     "def": "The Triple Crown of horse racing is winning the Kentucky Derby, the Preakness Stakes and the Belmont Stakes in "
            "one year, all within about five weeks. Only 13 horses have done it, including Secretariat in 1973 and Justify "
            "in 2018."},
    {"term": "boston marathon",
     "def": "The Boston Marathon, first run in 1897, is the world's oldest annual marathon, held on Patriots' Day in April. "
            "Most runners need a qualifying time to enter, which makes it a goal for many amateur runners."},
    {"term": "ironman", "aka": ["ironman triathlon"], "sense": ["triathlon", "race", "swim", "bike", "run", "marathon",
                                                               "training", "train", "miles"],
     "def": "An Ironman is a long-distance triathlon: a 2.4-mile (3.8 km) swim, a 112-mile (180 km) bike ride and a full "
            "26.2-mile marathon, raced back to back within 17 hours. The world championship began in Hawaii in 1978."},
    {"term": "daytona 500",
     "def": "The Daytona 500 is NASCAR's biggest race, 500 miles (200 laps) at Daytona International Speedway in Florida, "
            "held each February to open the season since 1959. Richard Petty won it a record seven times."},
    {"term": "indy 500", "aka": ["indianapolis 500"],
     "def": "The Indianapolis 500 is a 500-mile IndyCar race at the Indianapolis Motor Speedway, held on Memorial Day "
            "weekend since 1911, with open-wheel cars reaching about 240 mph. The winner traditionally drinks a bottle "
            "of milk."},
    {"term": "six nations",
     "def": "The Six Nations is rugby union's annual championship between England, France, Ireland, Italy, Scotland and "
            "Wales, played each February and March. It dates back to 1883 as the Home Nations."},
    {"term": "copa america",
     "def": "The Copa America is South America's national-team soccer championship, first played in 1916, making it the "
            "oldest international soccer tournament. Argentina and Uruguay have won it the most."},
    {"term": "world baseball classic",
     "def": "The World Baseball Classic is baseball's international tournament, first held in 2006, where MLB stars play "
            "for their countries. Japan has won it the most times."},
    {"term": "the ashes", "aka": ["ashes series"], "sense": ["cricket", "england", "australia", "test", "tests"],
     "def": "The Ashes is the Test cricket series between England and Australia, played roughly every two years since 1882, "
            "named after a mock obituary that said English cricket had died and its ashes would be taken to Australia."},
    {"term": "x games",
     "def": "The X Games are an annual extreme sports competition that began in 1995, with summer events like "
            "skateboarding and BMX and winter events like snowboarding and freestyle skiing."},
]
