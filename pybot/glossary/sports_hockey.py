"""Hockey terms beyond sports_terms.py: shots, rink lines and zones, penalties, special teams,
trophies, leagues, famous games and other kinds of hockey. Words with other meanings (crease,
slot, boarding, checking, screen) carry a "sense" list. Format in pybot/modules/glossary.py."""

_HOCKEY = ["hockey", "nhl", "puck", "pucks", "ice", "goalie", "goalies", "goaltender", "rink", "skate", "skates",
           "skating", "stick", "sticks", "stanley cup", "ahl", "khl", "iihf", "defenseman", "defensemen"]
_SOCCER = ["soccer", "football", "goalkeeper", "keeper", "striker", "premier league", "fifa"]
_SPORT = ["sport", "sports", "game", "games", "team", "teams", "player", "players", "league", "match", "season",
          "basketball", "nba", "soccer", "football", "goal", "goals", "point", "points", "score", "scored"]

TERMS = [
    # ---- Shots and moves ----
    {"term": "slap shot", "aka": ["slapshot", "slapper"],
     "def": "A slap shot is hockey's hardest shot: the player winds the stick up high and slams it into the ice just "
            "behind the puck, so the shaft bends and whips the puck forward at 100 mph or more. It's powerful but slower "
            "to release than a wrist shot."},
    {"term": "wrist shot", "aka": ["wrister"],
     "def": "A wrist shot is the most common shot in hockey: the player sweeps the puck from the heel to the toe of "
            "the blade and snaps the wrists to release it. It's less powerful than a slap shot but quicker and more "
            "accurate."},
    {"term": "snap shot", "sense": _HOCKEY,
     "def": "A snap shot is a quick hockey shot between a wrist shot and a slap shot: a short backswing and a hard "
            "snap of the wrists fire the puck before the goalie can get set."},
    {"term": "one timer", "aka": ["one-timer", "one timers"],
     "def": "A one-timer is a hockey shot hit straight off a pass, without stopping the puck first, usually a slap "
            "shot from the faceoff circle. Goalies struggle with it because they have to slide across with the pass, "
            "and Alex Ovechkin's is the most famous."},
    {"term": "breakaway", "sense": _HOCKEY + _SOCCER,
     "def": "A breakaway is when a player with the puck or ball gets behind every defender and goes in alone on the "
            "goalie, one of the best scoring chances in the game. In hockey, a foul from behind on a breakaway earns a "
            "penalty shot."},
    {"term": "deke", "aka": ["dekes", "deking"],
     "def": "A deke is a hockey fake: the player shows one move with the puck or body to pull a defender or the "
            "goalie out of position, then goes the other way. The word is short for decoy."},
    {"term": "toe drag", "sense": _HOCKEY,
     "def": "A toe drag is a hockey stickhandling move: the player pulls the puck back toward the body with the toe "
            "of the blade to slip it around a defender's stick, then shoots or skates past."},
    {"term": "wraparound", "aka": ["wrap around"], "sense": _HOCKEY + ["net", "post"],
     "def": "A wraparound is a hockey scoring try where a player carries the puck behind the net and tucks it in at "
            "the near post before the goalie can get across."},
    {"term": "top shelf", "sense": _HOCKEY + _SOCCER + ["shot", "shoot", "net"],
     "def": "Top shelf is hockey slang for the top of the net, just under the crossbar. Shots there are hard for "
            "goalies to stop because their pads cover the bottom of the net."},
    {"term": "five hole", "aka": ["five-hole", "5 hole"],
     "def": "The five-hole is the gap between a hockey goalie's legs, one of the five spots shooters aim for along "
            "with the four corners of the net. Goalies close it by dropping their pads into the butterfly."},
    {"term": "butterfly", "aka": ["butterfly style"], "sense": _HOCKEY + ["goaltending", "save", "saves"],
     "def": "The butterfly is the main hockey goaltending style: the goalie drops to the knees and flares the leg pads "
            "out to the sides, sealing the bottom of the net. Patrick Roy made it popular in the 1980s and 1990s."},
    {"term": "screen", "sense": _HOCKEY,
     "def": "In hockey a screen is a player standing in front of the goalie to block the view of a shot from the "
            "point. Screened shots are hard to stop because the goalie sees the puck late."},
    {"term": "body check", "aka": ["bodycheck", "body checking", "bodychecking", "checking", "body-check"],
     "sense": _HOCKEY + ["contact"],
     "def": "A body check is when a hockey player uses a hip or shoulder to hit an opponent who has the puck, "
            "knocking them off it. It's legal in the NHL and older youth leagues, but checks from behind or to the "
            "head are penalties."},
    {"term": "line change", "aka": ["line changes", "changing lines", "change lines"],
     "def": "A line change is when a hockey team swaps tired forwards or defensemen for fresh ones, often on the fly "
            "while play goes on. Shifts last only about 40 to 60 seconds because skating flat out is exhausting."},
    {"term": "forecheck", "aka": ["forechecking", "fore check", "fore checking"],
     "def": "Forechecking is chasing and pressuring the other team in its own end to win the puck back before it can "
            "break out. Backchecking is the opposite: skating back hard to defend."},
    {"term": "backcheck", "aka": ["backchecking", "back check", "back checking"],
     "def": "Backchecking is skating back hard toward your own goal when the other team attacks, picking up an "
            "opponent or the puck carrier. It's the opposite of forechecking."},
    # ---- The rink ----
    {"term": "blue line", "aka": ["blue lines"], "sense": _HOCKEY,
     "def": "The blue lines split a hockey rink into three zones: defensive, neutral and attacking. Attackers can't "
            "cross the other team's blue line ahead of the puck, which is offside, and defensemen often play just "
            "inside it, at the point."},
    {"term": "red line", "aka": ["center line", "centre line", "center red line"], "sense": _HOCKEY,
     "def": "The red line is the center line that splits a hockey rink in half. It matters for icing: shooting the "
            "puck from your own side of it past the other team's goal line, untouched, is icing."},
    {"term": "neutral zone", "sense": _HOCKEY,
     "def": "The neutral zone is the middle of a hockey rink, between the two blue lines. Teams try to move the puck "
            "through it fast, and the neutral zone trap is a defense that clogs it to slow them down."},
    {"term": "crease", "aka": ["goal crease"], "sense": _HOCKEY,
     "def": "The crease is the blue painted area in front of a hockey goal, the goalie's space. Attackers can skate "
            "through it, but a goal is disallowed if one of them interferes with the goalie there."},
    {"term": "slot", "aka": ["high slot"], "sense": _HOCKEY,
     "def": "The slot is the area right in front of a hockey goal, between the faceoff circles, where most goals are "
            "scored. The high slot is farther out, near the top of the circles."},
    {"term": "puck", "aka": ["hockey puck"],
     "def": "A hockey puck is a hard disc of vulcanized rubber, 3 inches across, 1 inch thick and about 6 ounces. "
            "Pucks are frozen before NHL games so they slide faster and bounce less.",
     "use": "The puck is what hockey players pass and shoot instead of a ball: the hard rubber disc slides fast on "
            "the ice, and getting it into the other team's net scores a goal."},
    {"term": "hockey stick", "aka": ["hockey sticks"],
     "def": "A hockey stick is a long shaft with a flat, angled blade used to carry, pass and shoot the puck. Most "
            "are carbon composite now, and players choose a left or right curve and a flex to suit them.",
     "use": "A hockey stick is used to carry, pass and shoot the puck, and to block passes and poke the puck away "
            "on defense."},
    {"term": "hockey skates", "aka": ["hockey skate", "ice hockey skates"],
     "def": "Hockey skates have a stiff, protective boot and a short, curved steel blade that lets players turn, stop "
            "and speed up quickly, unlike figure skates, which have longer blades with toe picks."},
    {"term": "penalty", "aka": ["penalties"], "sense": _HOCKEY,
     "def": "In hockey a penalty sends a player to the penalty box, usually for two minutes for a minor like tripping "
            "or hooking, or five for a major like fighting, and the other team gets a power play while they're "
            "short-handed."},
    {"term": "goal", "aka": ["goals"], "sense": ["hockey", "nhl", "puck", "pucks", "rink"],
     "def": "In hockey a goal counts when the whole puck crosses the goal line between the posts and under the "
            "crossbar. Each goal is worth one, and a player who scores three in a game has a hat trick."},
    {"term": "iihf world championship", "aka": ["world championship", "world championships", "hockey worlds",
                                                "ice hockey world championship"],
     "sense": _HOCKEY,
     "def": "The IIHF World Championship is the top yearly international men's hockey tournament, played each May by "
            "16 nations while the NHL playoffs go on. Canada has won it the most."},
    {"term": "zamboni", "aka": ["ice resurfacer", "ice resurfacing machine"],
     "def": "A Zamboni is the machine that resurfaces the ice between periods: it shaves off the rough top layer, "
            "collects the snow and spreads a thin film of warm water that freezes smooth. Frank Zamboni invented it "
            "in California in 1949."},
    # ---- Penalties and special teams ----
    {"term": "minor penalty", "aka": ["minor penalties", "double minor"],
     "def": "A minor penalty in hockey sends a player to the penalty box for two minutes, leaving the team "
            "short-handed, and it ends early if the other team scores on the power play. Tripping, hooking and "
            "slashing are typical minors; a double minor is four minutes."},
    {"term": "major penalty", "aka": ["major penalties", "five minute major", "fighting major"],
     "def": "A major penalty in hockey is five minutes in the box, usually for fighting or a dangerous hit, and unlike "
            "a minor it doesn't end if the other team scores. A major that injures someone often brings a game "
            "misconduct too."},
    {"term": "misconduct", "aka": ["game misconduct", "misconduct penalty", "ten minute misconduct"], "sense": _HOCKEY,
     "def": "A misconduct is a hockey penalty that takes a player off for 10 minutes while the team stays at full "
            "strength; a game misconduct ejects the player for the rest of the game."},
    {"term": "high sticking", "aka": ["high-sticking", "high stick", "high sticks"],
     "def": "High-sticking is a hockey penalty for hitting an opponent with your stick above the shoulders: two "
            "minutes, or a four-minute double minor if it draws blood. Playing the puck with a stick above the "
            "crossbar also stops play."},
    {"term": "cross checking", "aka": ["cross-checking", "cross check", "cross-check"],
     "def": "Cross-checking is a hockey penalty for hitting an opponent with the shaft of your stick held in both "
            "hands, off the ice. It's usually a two-minute minor, and a major if it injures someone."},
    {"term": "slashing", "sense": _HOCKEY,
     "def": "Slashing is a hockey penalty for swinging your stick at an opponent's body or stick, usually two minutes "
            "in the penalty box, and more if it causes an injury."},
    {"term": "hooking", "sense": _HOCKEY,
     "def": "Hooking is a hockey penalty for catching an opponent with the blade of your stick, around the body, arm "
            "or stick, to hold them up, often just after they've skated past you. It's a two-minute minor, and the "
            "other team gets a power play while you're in the box."},
    {"term": "tripping", "sense": _HOCKEY,
     "def": "Tripping is a hockey penalty for using your stick, knee or foot to knock an opponent off their feet. It's "
            "a two-minute minor, and a penalty shot if it stops a clear breakaway."},
    {"term": "boarding", "sense": _HOCKEY,
     "def": "Boarding is a hockey penalty for checking a defenseless opponent violently into the boards. It's two "
            "minutes or a five-minute major, depending on how dangerous the hit was."},
    {"term": "charging", "sense": _HOCKEY,
     "def": "Charging is a hockey penalty for taking several strides or jumping to slam into an opponent. It's "
            "usually two minutes, and a major if someone is hurt."},
    {"term": "interference", "aka": ["goalie interference"], "sense": _HOCKEY,
     "def": "Interference in hockey is blocking or hitting an opponent who doesn't have the puck, a two-minute minor. "
            "Goalie interference, bumping the goalie in the crease, can wipe out a goal."},
    {"term": "roughing", "sense": _HOCKEY,
     "def": "Roughing is a hockey penalty for a shove, punch or scrum after the whistle that stops short of a real "
            "fight, two minutes in the box."},
    {"term": "penalty shot", "sense": _HOCKEY + ["breakaway"],
     "def": "A penalty shot in hockey is a free one-on-one chance: a player fouled from behind on a clear breakaway "
            "skates in alone from center ice and gets one shot at the goalie, with no one else allowed to "
            "interfere."},
    {"term": "penalty kill", "aka": ["penalty killing", "penalty killers"], "sense": _HOCKEY + ["power play"],
     "def": "The penalty kill is when a hockey team plays a player down while a teammate serves a penalty. The "
            "penalty killers defend in a tight box, block shots and clear the puck, since icing is allowed while "
            "short-handed."},
    {"term": "short handed goal", "aka": ["shorthanded goal", "short-handed goal", "shorthanded", "short handed",
                                          "short-handed", "shorty"],
     "sense": _HOCKEY + ["goal", "penalty", "power play"],
     "def": "A short-handed goal is scored by a hockey team while it has a player in the penalty box, so it's "
            "outnumbered on the ice. It's much rarer than a power-play goal and usually comes off a breakaway."},
    {"term": "empty net goal", "aka": ["empty-net goal", "empty netter", "empty-netter", "empty net"],
     "def": "An empty-net goal is scored when the other team has pulled its goalie for an extra skater, usually in "
            "the last minutes of a game it's losing, so the net is unguarded."},
    {"term": "pulling the goalie", "aka": ["pull the goalie", "pulled goalie", "goalie pull", "pulling your goalie",
                                           "extra attacker", "extra skater"],
     "def": "Pulling the goalie means a hockey team that's behind late in a game takes its goalie off for an extra "
            "attacker, six skaters against five. It raises the chance of tying the game but risks an empty-net goal, "
            "and teams also do it during a delayed penalty."},
    {"term": "delayed penalty", "sense": _HOCKEY,
     "def": "A delayed penalty in hockey is when the referee raises an arm for a foul but lets play go on until the "
            "offending team touches the puck. The other team usually pulls its goalie for an extra attacker "
            "meanwhile, since it can't be scored on."},
    {"term": "enforcer", "aka": ["enforcers", "goon", "goons"], "sense": _HOCKEY + ["fight", "fights", "fighting"],
     "def": "An enforcer is a hockey player whose job is to protect teammates by fighting or hitting opponents who "
            "target them. The role has faded in the modern NHL, which values speed and skill."},
    # ---- Stats and hat tricks ----
    {"term": "assist", "aka": ["assists"], "sense": _HOCKEY + _SPORT,
     "def": "An assist is credit for a pass that sets up a teammate's goal or basket. In hockey up to two players "
            "can get one on each goal, while in basketball and soccer only the final pass counts."},
    {"term": "plus minus", "aka": ["plus-minus", "plus/minus", "+/-", "plus minus rating", "plus minus stat"],
     "def": "Plus-minus is a hockey stat: a skater gets +1 for being on the ice when the team scores at even "
            "strength or short-handed, and -1 when the other team does. A high plus-minus suggests the player helps "
            "the team outscore opponents."},
    {"term": "natural hat trick",
     "def": "A natural hat trick is three goals in a row by the same player in one game, with no one else scoring "
            "in between. Hockey fans throw hats onto the ice after any hat trick."},
    {"term": "gordie howe hat trick", "aka": ["gordie howe hattrick"],
     "def": "A Gordie Howe hat trick is a goal, an assist and a fight in the same hockey game, a tongue-in-cheek nod "
            "to the famously tough Detroit Red Wings legend, who only did it twice himself."},
    # ---- Trophies ----
    {"term": "conn smythe trophy", "aka": ["conn smythe"],
     "def": "The Conn Smythe Trophy goes to the most valuable player of the NHL playoffs, chosen by hockey writers. "
            "It can go to a player on the losing team, and Patrick Roy has won it a record three times."},
    {"term": "hart trophy", "aka": ["hart memorial trophy"],
     "def": "The Hart Trophy is the NHL's regular-season MVP award, voted by hockey writers. Wayne Gretzky won it a "
            "record nine times, eight of them in a row."},
    {"term": "vezina trophy", "aka": ["vezina"],
     "def": "The Vezina Trophy goes to the NHL's best goaltender each season, voted by the general managers. Jacques "
            "Plante won it a record seven times, and Dominik Hasek six."},
    {"term": "norris trophy", "aka": ["james norris trophy"],
     "def": "The Norris Trophy goes to the NHL's best defenseman each season. Bobby Orr won it eight years in a row, "
            "from 1968 to 1975, and Nicklas Lidstrom won it seven times."},
    {"term": "art ross trophy", "aka": ["art ross"],
     "def": "The Art Ross Trophy goes to the NHL player with the most points, goals plus assists, in the regular "
            "season. Wayne Gretzky won it a record ten times."},
    {"term": "calder trophy", "aka": ["calder memorial trophy"],
     "def": "The Calder Trophy is the NHL's rookie of the year award, voted by hockey writers. Bobby Orr, Mario "
            "Lemieux and Alex Ovechkin are among its winners."},
    {"term": "presidents trophy", "aka": ["presidents' trophy", "president's trophy", "presidents cup"],
     "sense": _HOCKEY + ["regular season"],
     "def": "The Presidents' Trophy goes to the NHL team with the best regular-season record. It guarantees "
            "home-ice advantage, not much more: its winners often fall short in the playoffs."},
    # ---- Leagues, events and famous games ----
    {"term": "original six",
     "def": "The Original Six are the six teams that made up the NHL from 1942 to 1967: the Boston Bruins, Chicago "
            "Blackhawks, Detroit Red Wings, Montreal Canadiens, New York Rangers and Toronto Maple Leafs. The league "
            "doubled to 12 teams in 1967."},
    {"term": "winter classic", "aka": ["nhl winter classic"],
     "def": "The Winter Classic is the NHL's outdoor game, played on or around New Year's Day in a football or "
            "baseball stadium. The first one, in Buffalo in 2008, drew more than 71,000 fans."},
    {"term": "miracle on ice",
     "def": "The Miracle on Ice was the US men's hockey team's 4-3 upset of the mighty Soviet Union at the 1980 "
            "Winter Olympics in Lake Placid. The team of college players then beat Finland to win the gold medal."},
    {"term": "khl", "aka": ["kontinental hockey league"],
     "def": "The KHL, or Kontinental Hockey League, is the top pro hockey league in Russia, with a few teams from "
            "Belarus, Kazakhstan and China. It's usually rated the strongest league after the NHL, and its champion "
            "wins the Gagarin Cup."},
    {"term": "ahl", "aka": ["american hockey league"],
     "def": "The AHL, or American Hockey League, is the top development league below the NHL: each NHL team has an "
            "AHL affiliate where its prospects and depth players play, and the champion wins the Calder Cup."},
    {"term": "iihf", "aka": ["international ice hockey federation"],
     "def": "The IIHF, the International Ice Hockey Federation, governs hockey worldwide and runs the World "
            "Championship, the World Juniors and the Olympic tournament. It was founded in 1908 and is based in "
            "Zurich."},
    {"term": "world juniors", "aka": ["world junior championship", "world junior championships",
                                      "world junior hockey championship"],
     "def": "The World Juniors, the IIHF World Junior Championship, is the under-20 hockey tournament held every "
            "winter from late December into early January. It's huge in Canada, which has won it the most."},
    {"term": "frozen four",
     "def": "The Frozen Four is the final weekend of the NCAA men's ice hockey tournament, when the last four college "
            "teams play the semifinals and final in one arena each April. There's a women's Frozen Four too."},
    # ---- Other kinds of hockey ----
    {"term": "field hockey",
     "def": "Field hockey is played on grass or turf by two teams of 11 with hooked sticks and a small hard ball, "
            "which may only be hit with the flat side of the stick. It's an Olympic sport, huge in India, the "
            "Netherlands, Australia and Argentina, and in the US played mostly by girls and women."},
    {"term": "sledge hockey", "aka": ["sled hockey", "para ice hockey", "para hockey"],
     "def": "Para ice hockey, also called sledge or sled hockey, is ice hockey for players with lower-body "
            "impairments: they sit on sleds with two blades and use two short sticks with metal picks on the ends to "
            "push themselves. It's been a Paralympic sport since 1994."},
    {"term": "ball hockey", "aka": ["street hockey", "dek hockey", "road hockey"],
     "def": "Ball hockey, or street hockey, is hockey played on foot, on pavement or a dry rink, with a plastic ball "
            "instead of a puck. It's cheap to play and the way many kids learn stickhandling."},
    {"term": "roller hockey", "aka": ["inline hockey", "in-line hockey", "roller blade hockey"],
     "def": "Roller hockey is hockey on roller or inline skates, usually four skaters and a goalie a side on a dry "
            "rink. Most leagues have no body checking and no offside, so the game is fast and open."},
    {"term": "air hockey",
     "def": "Air hockey is a table game where two players use handheld mallets to knock a flat plastic puck into the "
            "other's goal slot, while the puck glides on a cushion of air blown through tiny holes in the table."},
    {"term": "bandy",
     "def": "Bandy is a winter sport like ice hockey but played with a small orange ball, short curved sticks and "
            "11 players a side on an ice field the size of a soccer pitch. It's most popular in Russia, Sweden and "
            "Finland."},
    # ---- More of the game ----
    {"term": "lines on the ice", "aka": ["lines on a hockey rink", "lines on the rink", "lines on a rink",
                                         "hockey rink lines", "rink lines", "lines on the hockey rink",
                                         "different lines on the ice", "different lines on the rink", "hockey lines",
                                         "lines in hockey", "markings on the ice", "markings on a hockey rink"],
     "def": "A hockey rink has five main lines: the red center line splits it in half, two blue lines mark off the "
            "defending, neutral and attacking zones, and a thin red goal line runs between each goal's posts. The "
            "circles and dots are where faceoffs happen."},
    {"term": "boards", "aka": ["the boards", "glass", "the glass", "boards and glass"], "sense": _HOCKEY,
     "def": "The boards are the waist-high walls around a hockey rink, topped with shatterproof glass that protects "
            "the fans. Players battle for the puck along them, and bank passes off them."},
    {"term": "trapezoid", "sense": _HOCKEY + ["net"],
     "def": "The trapezoid is the area marked behind a hockey net where the goalie may play the puck. A goalie who "
            "handles it behind the goal line outside the trapezoid gets a two-minute penalty."},
    {"term": "two line pass", "aka": ["two-line pass", "two line passes"],
     "def": "A two-line pass was a hockey pass from your own end across both your blue line and the red line, which "
            "used to be offside. The NHL dropped the rule in 2005 to open up the game."},
    {"term": "power play goal", "aka": ["power-play goal", "power play goals", "ppg"], "sense": _HOCKEY + ["power play"],
     "def": "A power-play goal is scored while the other team has a player in the penalty box, the payoff of a power "
            "play. Good NHL power plays score on roughly a fifth to a quarter of their chances."},
    {"term": "goal judge", "aka": ["goal light", "goal lamp", "goal horn"], "sense": _HOCKEY + ["goal", "net"],
     "def": "A goal judge sits behind a hockey net and switches on the red light when the puck crosses the goal line. "
            "In the NHL, video review in Toronto has the final say, and the home arena sounds its goal horn."},
    {"term": "save percentage", "aka": ["save %", "sv%"],
     "def": "Save percentage is the share of shots on goal a hockey goalie stops, written like .915, meaning 91.5%. "
            "Good NHL starters usually finish around .910 or better."},
    {"term": "goals against average", "aka": ["gaa", "goals-against average"],
     "def": "Goals against average, GAA, is a hockey goalie stat: the goals allowed per 60 minutes played. Under 2.50 "
            "is excellent in today's NHL."},
    {"term": "penalty minutes", "aka": ["pim", "pims"], "sense": _HOCKEY + ["penalty", "penalties", "stat", "stats"],
     "def": "Penalty minutes, PIM in hockey stats, are the total time a player has been sent to the penalty box. "
            "Tiger Williams holds the NHL career record with 3,966."},
    {"term": "playoff beard", "aka": ["playoff beards"],
     "def": "A playoff beard is the hockey tradition of not shaving from the start of the playoffs until your team is "
            "knocked out or wins the Stanley Cup. The New York Islanders made it famous in the 1980s."},
    {"term": "stanley cup final", "aka": ["stanley cup finals", "the stanley cup final"],
     "def": "The Stanley Cup Final is the NHL's championship series each June: the Eastern and Western Conference "
            "champions play a best-of-seven, and every player on the winning team gets a day with the Cup."},
    {"term": "hockey tape", "aka": ["stick tape", "tape on a hockey stick", "taping a hockey stick"],
     "def": "Hockey players tape the blade of the stick for grip on the puck and to protect the blade, and tape the "
            "top of the handle, the knob, so it's easy to grip and pick up off the ice."},
    {"term": "hockey stop",
     "def": "A hockey stop is the quickest way to stop on skates: you turn both skates sideways to your direction of "
            "travel, bend your knees and dig in the edges, spraying snow."},
    {"term": "trade deadline", "aka": ["the trade deadline"], "sense": _HOCKEY + _SPORT + ["trade", "trades", "mlb",
                                                                                           "nfl", "nhl"],
     "def": "The trade deadline is the last day in a pro season when teams can trade players, early March in the NHL "
            "and February in the NBA. Contenders add veterans for a playoff run while rebuilding teams sell."},
    {"term": "general manager", "aka": ["gm"], "sense": _HOCKEY + _SPORT + ["trade", "trades", "draft", "nfl", "mlb"],
     "def": "In pro sports the general manager builds the roster, signing, trading and drafting players and hiring the "
            "head coach, who then runs practices and games."},
    {"term": "captain", "aka": ["team captain", "alternate captain"], "sense": _HOCKEY,
     "def": "A hockey team's captain wears a C on the jersey and the alternate captains an A. They lead the team on and "
            "off the ice and are the players allowed to talk to the referees about calls."},
    {"term": "referee", "aka": ["referees", "ref", "refs"], "sense": _HOCKEY,
     "def": "An NHL game has two referees, with orange armbands, who call penalties and decide goals, and two "
            "linesmen, who call offside and icing, drop the puck for most faceoffs and break up fights."},
    {"term": "linesman", "aka": ["linesmen"], "sense": _HOCKEY,
     "def": "In hockey the two linesmen call offside and icing, drop the puck for most faceoffs and break up fights, "
            "while the two referees call the penalties."},
    {"term": "penalty corner", "aka": ["short corner"],
     "def": "A penalty corner in field hockey is given for some defending fouls in the shooting circle: the ball is "
            "pushed from the backline to attackers at the top of the circle, while up to five defenders rush out "
            "from the goal."},
    {"term": "4 nations face off", "aka": ["4 nations face-off", "four nations face off", "four nations face-off",
                                           "4 nations"],
     "def": "The 4 Nations Face-Off was a February 2025 NHL tournament between Canada, the United States, Sweden and "
            "Finland. Canada beat the US 3-2 in overtime in the final in Boston."},
    # ---- Levels, leagues and the clock ----
    {"term": "period", "aka": ["periods"], "sense": _HOCKEY,
     "def": "A hockey game has three periods of 20 minutes of playing time each, and since the clock stops whenever "
            "play does, a period takes about 35 to 40 minutes in real time. Teams switch ends after each one."},
    {"term": "intermission", "aka": ["intermissions"], "sense": _HOCKEY,
     "def": "An intermission is the break between hockey periods, about 17 minutes in the NHL, when the ice is "
            "resurfaced and the teams rest in the locker room."},
    {"term": "pwhl", "aka": ["professional women's hockey league", "professional womens hockey league"],
     "def": "The PWHL, the Professional Women's Hockey League, began in January 2024 with six teams in Canada and "
            "the US and grew to eight in 2025. Its champion wins the Walter Cup, which the Minnesota Frost won in "
            "each of the first two seasons."},
    {"term": "junior hockey", "aka": ["major junior hockey", "major junior"],
     "def": "Junior hockey is for players aged about 16 to 20 and the main road to the NHL: the OHL, WHL and QMJHL in "
            "Canada and the USHL in the US are the top levels, and Canada's major junior champion wins the Memorial "
            "Cup."},
    {"term": "chl", "aka": ["canadian hockey league"],
     "def": "The CHL, the Canadian Hockey League, groups Canada's three major junior leagues, the OHL, WHL and QMJHL, "
            "where many future NHL stars play from about 16 to 20. Its champion wins the Memorial Cup."},
    {"term": "ohl", "aka": ["ontario hockey league"],
     "def": "The OHL, the Ontario Hockey League, is one of Canada's three major junior leagues, for players about 16 "
            "to 20, and a top source of NHL players, like Connor McDavid."},
    {"term": "memorial cup",
     "def": "The Memorial Cup is the championship of Canadian major junior hockey, played each spring between the "
            "OHL, WHL and QMJHL champions and a host team."},
    {"term": "echl",
     "def": "The ECHL is the professional hockey league a level below the AHL in North America, where NHL teams send "
            "some prospects to develop."},
    {"term": "pond hockey",
     "def": "Pond hockey is informal outdoor hockey on a frozen pond or lake, usually with small nets, no goalies, no "
            "checking and no slap shots. Many towns hold pond hockey tournaments in winter."},
    {"term": "beer league", "aka": ["beer league hockey", "beer leagues"], "sense": _HOCKEY + ["adult", "league"],
     "def": "Beer league is the nickname for adult recreational hockey, where friends play for fun, often late at "
            "night, with no checking and a drink in the locker room afterward."},
    {"term": "stick and puck", "aka": ["stick and puck session", "stick and pucks", "stick n puck"],
     "def": "Stick and puck is a rink session where players skate with sticks and pucks to practice on their own, "
            "with no games or coaches. Rinks charge a small fee and usually require a helmet."},
    {"term": "travel hockey", "aka": ["aaa hockey", "rep hockey", "travel team hockey", "aa hockey"],
     "def": "Travel hockey is competitive youth hockey: players try out for a team that plays other towns and "
            "tournaments, at levels from A up to AAA, the highest. It costs more and takes more time than house "
            "league."},
    {"term": "house league", "aka": ["house league hockey", "rec hockey", "recreational hockey"],
     "sense": _HOCKEY + ["league", "youth", "kids"],
     "def": "House league is local recreational youth hockey where every player gets a spot and teams play within the "
            "same rink or town, with the focus on fun and development rather than travel."},
    # ---- Slang and stat abbreviations ----
    {"term": "dangle", "aka": ["dangles", "dangling", "dangler"], "sense": _HOCKEY,
     "def": "In hockey slang a dangle is a flashy stickhandling move that leaves a defender or the goalie grabbing "
            "at air, and a player with great hands is a dangler. Dangles and snipes is the classic compliment."},
    {"term": "snipe", "aka": ["snipes", "sniper", "snipers", "sniping"], "sense": _HOCKEY,
     "def": "In hockey a snipe is a perfectly placed shot into a small gap, often the top corner, and a sniper is a "
            "player who scores that way a lot."},
    {"term": "bar down", "aka": ["bar-down", "bardown"],
     "def": "Bar down is hockey slang for a shot that hits the underside of the crossbar and drops straight down "
            "into the net, with that satisfying ping, one of the prettiest goals there is."},
    {"term": "chirp", "aka": ["chirps", "chirping", "chirper"], "sense": _HOCKEY + ["trash talk", "opponent"],
     "def": "In hockey slang a chirp is a bit of trash talk aimed at an opponent, a referee or even a teammate, and "
            "chirping is part of the game's culture from youth leagues to the NHL."},
    {"term": "celly", "aka": ["cellys", "cellies", "goal celebration"], "sense": _HOCKEY + ["goal", "score", "scored"],
     "def": "A celly is hockey slang for a goal celebration, from a fist pump and a slide on one knee to a big group "
            "hug along the boards."},
    {"term": "light the lamp", "aka": ["lit the lamp", "lighting the lamp", "lamp lighter", "lamplighter"],
     "def": "To light the lamp is to score a goal in hockey, named for the red light behind the net that switches on "
            "when the puck goes in."},
    {"term": "saucer pass", "aka": ["sauce", "saucer", "saucer passes"], "sense": _HOCKEY + ["pass", "passing"],
     "def": "A saucer pass is a hockey pass flipped so the puck flies flat through the air, spinning like a flying "
            "saucer, over sticks in the way, and lands flat for the receiver. Hockey players call it sauce."},
    {"term": "grinder", "aka": ["grinders"], "sense": _HOCKEY,
     "def": "A grinder is a hard-working hockey forward known for checking, winning battles along the boards and "
            "blocking shots rather than scoring, usually on the third or fourth line."},
    {"term": "apple", "aka": ["apples"], "sense": _HOCKEY,
     "def": "In hockey slang an apple is an assist, so a player with a goal and two apples had three points."},
    {"term": "biscuit", "sense": _HOCKEY,
     "def": "Biscuit is hockey slang for the puck, as in putting the biscuit in the basket, scoring a goal."},
    {"term": "barn", "sense": _HOCKEY,
     "def": "In hockey slang the barn is the rink or arena, especially an old, loud one."},
    {"term": "tilly", "aka": ["tillies"], "sense": _HOCKEY,
     "def": "A tilly is hockey slang for a fight, from donnybrook, the word for a brawl."},
    {"term": "shots on goal", "aka": ["sog", "shot on goal"], "sense": _HOCKEY + ["shot", "shots", "stat", "stats"],
     "def": "Shots on goal, SOG in hockey stats, count shots that would have gone in if the goalie hadn't stopped "
            "them; shots that miss the net or hit the post don't count."},
    {"term": "pp", "aka": ["ppg", "pk", "shg", "eng"], "sense": _HOCKEY,
     "def": "In hockey stats PP means power play and PPG a power-play goal, PK is the penalty kill, SHG a short-handed "
            "goal and ENG an empty-net goal."},
    # ---- Gear ----
    {"term": "mouthguard", "aka": ["mouth guard", "mouthguards", "mouth guards", "mouthpiece"],
     "def": "A mouthguard is a soft plastic cover for the teeth: athletes wear one in hockey, football, rugby and "
            "boxing to cushion blows and protect the teeth, and dentists fit night guards for teeth grinding.",
     "use": "A mouthguard cushions blows to the mouth and jaw, protecting the teeth and lips in contact sports like "
            "hockey, football, rugby and boxing."},
    {"term": "neck guard", "aka": ["neck guards", "neck protector", "neck protection"],
     "def": "A neck guard is a padded, cut-resistant collar hockey players wear around the throat to protect it from "
            "skate blades and sticks. It's required in most youth hockey and more and more adult and pro leagues.",
     "use": "A neck guard protects a hockey player's throat from cuts by skate blades and sticks."},
    {"term": "shin guards", "aka": ["shin guard", "shin pads", "shin pad"],
     "def": "Shin guards protect the shins: in ice hockey they're hard-shelled pads from the top of the skate up over "
            "the kneecap, and in soccer and field hockey they're thinner guards worn under the socks.",
     "use": "Shin guards protect the shins and, in hockey, the knees from sticks, pucks, balls and kicks."},
    {"term": "elbow pads", "aka": ["elbow pad"], "sense": _HOCKEY,
     "def": "Hockey elbow pads have a hard cap over the elbow and padding down the forearm to protect against falls "
            "on the ice, slashes and hits into the boards.",
     "use": "Elbow pads protect a hockey player's elbows and forearms from falls on the ice, slashes and hits into "
            "the boards."},
    {"term": "shoulder pads", "aka": ["shoulder pad"], "sense": _HOCKEY,
     "def": "Hockey shoulder pads protect the shoulders, collarbone, chest and upper back from checks, pucks and "
            "falls, with lighter versions for rec players.",
     "use": "Shoulder pads protect a hockey player's shoulders, collarbone, chest and upper back from checks, pucks and "
            "falls."},
    {"term": "hockey pants", "aka": ["breezers", "hockey breezers", "hockey shorts"],
     "def": "Hockey pants, also called breezers, are padded shorts that cover the hips, thighs, tailbone and kidneys, "
            "worn over the protective cup and under the socks and jersey."},
    {"term": "jock", "aka": ["cup", "protective cup", "jill", "athletic cup"], "sense": _HOCKEY,
     "def": "In hockey a jock is the athletic support with a hard protective cup that guards the groin, and the "
            "women's version is a jill. It's the first piece of gear to put on."},
    {"term": "cage", "aka": ["helmet cage", "face cage", "full cage", "visor", "face shield", "half visor"],
     "sense": _HOCKEY + ["helmet"],
     "def": "A cage is the wire face mask on a hockey helmet that protects the eyes, nose and teeth from pucks and "
            "sticks. Youth players must wear a full cage or shield, and most pros wear a half visor."},
    {"term": "hockey gloves", "aka": ["hockey glove"],
     "def": "Hockey gloves are padded gauntlets that protect the hands, fingers and wrists from slashes and pucks, "
            "with thin palms so players can still feel the stick."},
    {"term": "blocker", "aka": ["goalie blocker", "catching glove", "trapper", "goalie glove", "goalie gloves"],
     "sense": _HOCKEY,
     "def": "A hockey goalie wears a blocker, a padded rectangular board on the stick hand for deflecting shots, and "
            "a catching glove, or trapper, on the other hand, like a big baseball mitt for snagging pucks."},
    {"term": "goalie stick", "aka": ["goalie sticks"],
     "def": "A goalie stick has a wide paddle above a broad blade, so it covers more of the ice to stop low shots, "
            "and goalies also use it to pass the puck and poke it away from attackers."},
    {"term": "hollow", "aka": ["radius of hollow", "skate hollow"], "sense": ["skate", "skates", "sharpen",
                                                                            "sharpening", "hockey", "blade"],
     "def": "The hollow is the groove ground into the bottom of a skate blade, leaving two sharp edges. A deeper "
            "hollow, like 1/2 inch, bites more for turns and stops, and a shallower one, like 3/4 inch, glides "
            "faster."},
    {"term": "lie", "aka": ["stick lie"], "sense": ["hockey stick", "stick", "blade"],
     "def": "The lie is the angle between a hockey stick's shaft and its blade. The right lie lets the whole blade sit "
            "flat on the ice in your normal stance, and players who skate low use a lower lie."},
    {"term": "curve", "aka": ["blade curve", "stick curve"], "sense": ["hockey stick", "stick", "blade"],
     "def": "The curve is the bend in a hockey stick's blade, which helps you lift and control the puck. Heel curves "
            "suit slap shots, toe curves quick wrist shots and dangles, and the NHL caps it at 3/4 inch."},
    {"term": "hockey sweater", "aka": ["hockey jersey", "sweater"], "sense": _HOCKEY,
     "def": "Hockey players often call their jersey a sweater, from the days when teams really wore wool sweaters. "
            "Captains have a C sewn on the front and alternates an A."},
    # ---- Cousins of hockey ----
    {"term": "shinny",
     "def": "Shinny is informal pickup hockey on a pond or at an open rink, with no referees, no hitting and usually "
            "no lifting the puck, and teams picked on the spot by tossing sticks into a pile."},
    {"term": "ringette",
     "def": "Ringette is a Canadian ice sport like hockey, played mostly by girls and women, where players use "
            "straight sticks to pass and shoot a rubber ring, and nobody may carry the ring over a blue line."},
    {"term": "broomball",
     "def": "Broomball is a hockey-like game played on ice in shoes instead of skates, with broom-shaped sticks and a "
            "small ball, popular in rec leagues in Canada and the northern US."},
    {"term": "floorball", "aka": ["floor hockey", "unihockey"],
     "def": "Floorball, or floor hockey, is played indoors with light plastic sticks and a plastic ball full of holes, "
            "five skaters and a goalie a side, with no body checking. It's big in Sweden, Finland and Switzerland."},
    {"term": "underwater hockey", "aka": ["octopush"],
     "def": "Underwater hockey, or octopush, is played on the bottom of a swimming pool by teams of six with masks, "
            "snorkels and fins, who push a heavy puck along the floor with short sticks into the other team's goal."},
    {"term": "table hockey", "aka": ["bubble hockey", "rod hockey"],
     "def": "Table hockey is a tabletop game where players twist and slide rods to move little hockey players and "
            "shoot a puck. Bubble hockey is a version under a clear dome, a classic in arcades and bars."},
    # ---- Field hockey ----
    {"term": "drag flick", "aka": ["drag flicks", "drag flicker"],
     "def": "A drag flick is field hockey's power shot from a penalty corner: the player drags the ball along the "
            "ground with the stick, then slings it into the air toward goal at around 75 mph."},
    {"term": "shooting circle", "aka": ["striking circle", "the d", "the circle"], "sense": ["field hockey", "hockey",
                                                                                            "goal", "shot", "shoot"],
     "def": "The shooting circle, or D, is the semicircle in front of each field hockey goal. A goal only counts if "
            "an attacker plays the ball from inside it."},
    {"term": "green card", "aka": ["green cards"], "sense": ["field hockey", "hockey", "umpire", "card", "cards"],
     "def": "In field hockey a green card is a warning that also sends the player off for two minutes, while a yellow "
            "card means five or ten minutes off and a red card a permanent send-off."},
    {"term": "long corner", "aka": ["long corners"],
     "def": "A long corner is a field hockey restart given when a defender sends the ball over their own back line by "
            "accident; the attackers restart on the 23 m line, level with where it went out."},
    {"term": "obstruction", "sense": ["field hockey", "hockey", "ball", "stick", "foul"],
     "def": "Obstruction in field hockey is using your body or stick to block an opponent from the ball when you "
            "aren't playing it yourself, like shielding it with your back to them. It's a foul and gives a free "
            "hit."},
    {"term": "reverse stick", "aka": ["reverse stick hit", "reverse hit"],
     "def": "A reverse stick shot or pass in field hockey is played on the left side of the body with the stick turned "
            "over, since only the flat face may touch the ball."},
    {"term": "aerial", "aka": ["aerial pass", "aerials"], "sense": ["field hockey", "hockey", "stick", "pass"],
     "def": "An aerial is a field hockey pass lifted high over the field with a scoop or flick to land far "
            "downfield, and the first player under it must get 5 meters of space to receive it."},
    {"term": "penalty stroke", "aka": ["penalty strokes"],
     "def": "A penalty stroke in field hockey is a one-on-one shot at the goalkeeper from a spot 6.4 m out, given for "
            "a foul that stops a likely goal."},
    {"term": "free hit", "aka": ["free hits"], "sense": ["field hockey", "hockey", "stick", "umpire"],
     "def": "A free hit restarts field hockey after a foul: the ball is hit or pushed from where the foul happened, "
            "and opponents must stand 5 meters away."},
    # ---- More trophies, events and league words ----
    {"term": "lady byng trophy", "aka": ["lady byng"],
     "def": "The Lady Byng Trophy goes to the NHL player who best combines sportsmanship and gentlemanly play with a "
            "high standard of skill, usually a scorer with very few penalty minutes."},
    {"term": "selke trophy", "aka": ["frank j selke trophy", "selke"],
     "def": "The Selke Trophy goes to the NHL's best defensive forward each season, and Patrice Bergeron won it a "
            "record six times."},
    {"term": "rocket richard trophy", "aka": ["maurice rocket richard trophy", "rocket richard"],
     "def": "The Rocket Richard Trophy goes to the NHL's top goal scorer in the regular season, and Alex Ovechkin has "
            "won it a record nine times."},
    {"term": "jack adams award", "aka": ["jack adams"],
     "def": "The Jack Adams Award goes to the NHL's coach of the year, voted by broadcasters."},
    {"term": "ted lindsay award", "aka": ["ted lindsay"],
     "def": "The Ted Lindsay Award goes to the NHL's most outstanding player as voted by the players themselves, a "
            "players' version of the Hart Trophy."},
    {"term": "king clancy trophy", "aka": ["king clancy memorial trophy", "king clancy"],
     "def": "The King Clancy Trophy goes to the NHL player who best shows leadership on and off the ice and gives "
            "back to the community."},
    {"term": "masterton trophy", "aka": ["bill masterton trophy", "bill masterton memorial trophy"],
     "def": "The Bill Masterton Trophy goes to the NHL player who best shows perseverance, sportsmanship and "
            "dedication to hockey, often after coming back from illness or injury."},
    {"term": "prince of wales trophy", "aka": ["wales trophy"],
     "def": "The Prince of Wales Trophy goes to the NHL's Eastern Conference champion, the team that reaches the "
            "Stanley Cup Final from the East, and many captains won't touch it for luck."},
    {"term": "clarence campbell bowl", "aka": ["campbell bowl"],
     "def": "The Clarence Campbell Bowl goes to the NHL's Western Conference champion, the team that reaches the "
            "Stanley Cup Final from the West."},
    {"term": "calder cup",
     "def": "The Calder Cup is the championship trophy of the AHL, the top development league below the NHL, won in "
            "a spring playoff."},
    {"term": "spengler cup",
     "def": "The Spengler Cup is an invitational hockey tournament held in Davos, Switzerland, every year between "
            "Christmas and New Year's since 1923, one of the oldest in the world."},
    {"term": "hobey baker award", "aka": ["hobey baker"],
     "def": "The Hobey Baker Award goes to the top player in US men's college hockey each season, announced during "
            "the Frozen Four."},
    {"term": "summit series",
     "def": "The Summit Series was the 1972 eight-game showdown between Canada's NHL stars and the Soviet Union, won "
            "by Canada when Paul Henderson scored with 34 seconds left in the final game in Moscow."},
    {"term": "canada cup",
     "def": "The Canada Cup was a best-on-best international hockey tournament held five times between 1976 and 1991, "
            "with NHL players, famous for Wayne Gretzky and Mario Lemieux's teamwork in 1987."},
    {"term": "battle of alberta",
     "def": "The Battle of Alberta is the fierce rivalry between the Edmonton Oilers and the Calgary Flames, Alberta's "
            "two NHL teams, at its peak in the 1980s with Wayne Gretzky's Oilers."},
    {"term": "battle of ontario",
     "def": "The Battle of Ontario is the rivalry between the Toronto Maple Leafs and the Ottawa Senators, Ontario's "
            "NHL teams, which met four times in the playoffs from 2000 to 2004."},
    {"term": "heritage classic", "aka": ["nhl heritage classic"],
     "def": "The Heritage Classic is the NHL's outdoor game played in Canada, first held in Edmonton in 2003, where "
            "the cold made it famous."},
    {"term": "stadium series", "aka": ["nhl stadium series"],
     "def": "The Stadium Series is a set of NHL outdoor games played in big football or baseball stadiums, often in "
            "warmer cities, alongside the Winter Classic."},
    {"term": "nhl combine", "aka": ["scouting combine", "nhl scouting combine"],
     "def": "The NHL Scouting Combine is held each spring before the draft, where top prospects do fitness tests and "
            "interviews with teams."},
    {"term": "entry level contract", "aka": ["entry-level contract", "elc"],
     "def": "An entry-level contract is a young player's first NHL deal, capped in salary and usually lasting three "
            "years for players signed at 18 to 21."},
    {"term": "waivers", "aka": ["waiver", "on waivers", "waiver wire"], "sense": _HOCKEY + _SPORT,
     "def": "When an NHL team wants to send certain players to the minors or release them, it must first put them on "
            "waivers, giving every other team 24 hours to claim them, starting with the worst team."},
    {"term": "offer sheet", "aka": ["offer sheets"],
     "def": "An offer sheet is a contract another NHL team offers a restricted free agent; the player's own team can "
            "match it to keep him, or let him go and take draft picks as compensation."},
    {"term": "ltir", "aka": ["long term injured reserve", "long-term injured reserve"],
     "def": "LTIR, long-term injured reserve, lets an NHL team go over the salary cap to replace a player expected to "
            "miss at least 10 games and 24 days."},
    {"term": "hockey night in canada",
     "def": "Hockey Night in Canada is the CBC's Saturday night hockey broadcast, on radio since the 1930s and on TV "
            "since 1952, one of the longest-running sports shows anywhere."},
    {"term": "hockey pool", "aka": ["hockey pools", "fantasy hockey"],
     "def": "A hockey pool is a fantasy game where friends draft NHL players and score points from their real goals "
            "and assists over a season or the playoffs, a big tradition in Canada."},
]
