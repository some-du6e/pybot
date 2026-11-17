"""Hockey facts and the hockey cells team_sports.py lacks (types, Olympic history, controversies,
where to play). Fact rows are (regexes, answer), matched on the ask clause before the broad
cells; the first row that matches wins. Format in pybot/modules/sports.py."""

SPORTS = [
    {"id": "hockey",
     "types": "The main kinds of hockey are ice hockey; field hockey, played on grass or turf with a ball; roller or "
              "inline hockey on skates; ball or street hockey on foot; and sledge hockey for players with lower-body "
              "disabilities. Bandy, floorball and underwater hockey are cousins, and air hockey is a table game.",
     "olympic": "Yes, ice hockey has been an Olympic sport since 1920, first at the Summer Games in Antwerp and at "
                "every Winter Olympics since 1924. Canada has won the most men's golds, and women's hockey joined in "
                "1998.",
     "controversy": "Hockey's big controversies include fighting and the head injuries that come with it, Brett "
                    "Hull's skate-in-the-crease Stanley Cup winner in 1999, the 2004-05 lockout that wiped out a "
                    "whole NHL season, and the Chicago Blackhawks' 2021 scandal over how they handled a player's "
                    "sexual assault report from 2010.",
     "places": "Local ice rinks run learn-to-play programs, adult beginner clinics and drop-in stick-and-puck "
               "sessions, and USA Hockey or Hockey Canada list clubs and leagues near you. Ball hockey and roller "
               "hockey only need a gym, a tennis court or a dry rink.",
     "facts": [
         # "What is X called?": the name for a description.
         ([r"(championship|champions?|winners?|title|playoff) (\w+ ){0,3}(trophy|cup)", r"(trophy|cup) (\w+ ){0,6}called",
           r"(nhl|hockey) (championship|title) (\w+ )?called", r"name of the (\w+ ){0,3}(trophy|cup)"],
          "The NHL's championship trophy is the Stanley Cup, first awarded in 1893 and the oldest trophy in North "
          "American pro sports. Every player on the winning team gets a day with it, and their names are engraved on "
          "it."),
         ([r"(area|zone|space|paint|blue area) (\w+ ){0,2}(in front of|around) the (net|goal|goalie)"],
          "The blue painted area in front of a hockey net is the crease, the goalie's space; just beyond it, between "
          "the faceoff circles, is the slot, where most goals come from."),
         ([r"(box|bench|area|seat) (\w+ ){0,5}(penalt\w+|sit out)"],
          "It's the penalty box, nicknamed the sin bin, where a player sits for two minutes for a minor penalty or five "
          "for a major while the team plays short-handed."),
         ([r"(disc|disk) (\w+ ){0,3}called", r"name of the (hockey )?(ball|disc|disk)", r"hockey ball"],
          "It's called a puck: a hard disc of vulcanized rubber, 3 inches across and 1 inch thick, which hockey "
          "players pass and shoot instead of a ball."),
         ([r"mvp (award|trophy)", r"most valuable player (award|trophy)", r"(award|trophy) for (the )?(mvp|most valuable)"],
          "The NHL's MVP award is the Hart Trophy, voted by hockey writers, and the Ted Lindsay Award goes to the MVP "
          "as voted by the players. Wayne Gretzky won the Hart a record nine times."),
         ([r"(best )?(goalie|goaltender|goalkeeper) (award|trophy)", r"(award|trophy) for (the )?best (goalie|goaltender)"],
          "The Vezina Trophy goes to the NHL's best goaltender each season, voted by the general managers, and the "
          "Jennings Trophy goes to the goalies of the team that allows the fewest goals."),
         ([r"outdoor (game|games)"],
          "The NHL's outdoor games are the Winter Classic, played around New Year's Day since 2008, plus the Stadium "
          "Series and the Heritage Classic in Canada."),
         ([r"(lose|lost|losing|missing|knock\w* out|knocked) (\w+ ){0,3}teeth", r"teeth"],
          "Pucks fly at up to 100 mph and sticks swing near face height, so a stray puck, stick or elbow can knock "
          "teeth out, and for decades most NHL players skipped face protection. Mouthguards and visors have made it "
          "rarer, but many players wear their gap-toothed smiles proudly."),
         ([r"octopus\w*", r"octopi"],
          "It's a Detroit Red Wings tradition from 1952, when two brothers threw an octopus onto the ice during the "
          "playoffs: its eight arms stood for the eight wins then needed to take the Stanley Cup. Fans still toss "
          "them at playoff games."),
         ([r"(throw|throws|threw|toss|tosses|tossing|throwing) (\w+ ){0,3}hats?", r"hats? (on|onto) the ice"],
          "Fans throw hats onto the ice to celebrate a hat trick, three goals by one player in a game. Arena staff "
          "collect them afterward, and some teams give them to charity or keep one for the player."),
         ([r"beards?"],
          "It's the playoff beard: players stop shaving when the playoffs start and don't shave until they're "
          "knocked out or win the Stanley Cup, a superstition the New York Islanders made famous during their 1980s "
          "dynasty."),
         ([r"(goalie|goalies|goaltender|goaltenders) (get |gets |is |are |being )?pulled", r"pull\w* (the |their |a )?"
           r"(goalie|goaltender)"],
          "A team pulls its goalie for an extra skater when it's losing late, usually with a minute or two left, "
          "betting that six attackers will score before the other team hits the empty net. Coaches also pull a goalie "
          "who has let in a few soft goals, to change the momentum."),
         ([r"(puck|pucks) (\w+ ){0,3}(frozen|freeze|froze)", r"(frozen|freeze|freezing) (\w+ ){0,2}pucks?"],
          "Pucks are frozen before games because cold rubber bounces less and slides faster and flatter on the ice. "
          "NHL pucks are kept in a freezer and swapped out during play as they warm up."),
         ([r"change (lines|shifts) so (often|much|quickly)", r"why (do|are) (\w+ ){0,3}(line changes|shifts)",
           r"shifts? (so )?short"],
          "Skating flat out is exhausting, so hockey players go in short bursts: forwards usually stay out 40 to 60 "
          "seconds before changing on the fly with fresh teammates, which keeps the pace of the game high."),
         ([r"overtime", r"\bot\b"],
          "In the NHL regular season a tied game goes to a five-minute, three-on-three sudden-death overtime, then a "
          "shootout; the winner gets 2 points and the loser 1. In the playoffs teams play full 20-minute periods, "
          "five on five, until someone scores."),
         ([r"playoffs? (work|format|system)", r"how (do|does) (the )?(nhl |stanley cup )?playoffs",
           r"how many teams (make|get into|go to|qualify for) the (\w+ )?playoffs",
           r"(qualify|make it|get) (for|to|into) the (\w+ )?playoffs", r"make the (\w+ )?playoffs"],
          "Sixteen NHL teams make the playoffs, eight from each conference: the top three in each division plus two "
          "wild cards. Four best-of-seven rounds follow, ending with the Stanley Cup Final in June."),
         ([r"how many games (\w+ ){0,4}(season|regular season|year)", r"games (are )?in (a |an |the )?(nhl |hockey )?"
           r"(regular )?season"],
          "Each NHL team plays 82 regular-season games, from early October to mid-April, and the playoffs add up to "
          "28 more for a team that goes all the way."),
         ([r"(nhl|league) (was )?(founded|formed|created|started|began)",
           r"(when|how) (was|did) (the )?(nhl|league) (start|begin|form|founded|created|get started)"],
          "The NHL was founded in Montreal on November 26, 1917, with four Canadian teams, and its first US team, the "
          "Boston Bruins, joined in 1924. It has grown from the Original Six to 32 teams."),
         ([r"(how (heavy|much does)|weight of|size of|how big is) (\w+ ){0,2}pucks?", r"pucks? (weigh|weighs|weight|size)"],
          "A regulation hockey puck weighs 5.5 to 6 ounces, about 160 to 170 grams, and is 3 inches across and 1 inch "
          "thick, made of vulcanized rubber."),
         ([r"(goalie|goalies|goaltender|goaltenders) (\w+ ){0,3}masks?", r"masks?"],
          "Jacques Plante made goalie masks standard: after a shot cut his face in 1959 he came back wearing a "
          "fiberglass mask, and by the mid-1970s nearly every goalie wore one. Andy Brown was the last NHL goalie to "
          "play without one, in 1974."),
         ([r"(so many|most|lots of) canadian", r"canadians? (dominate|so good|are so good|good at)"],
          "Hockey is Canada's national winter sport, with frozen ponds, local rinks and huge junior leagues, so more "
          "kids play it there than anywhere. Canadians still make up about 40% of NHL players, ahead of Americans, "
          "Swedes and Finns."),
         ([r"most popular (nhl |hockey )?(team|teams|franchise|franchises|club)", r"most fans",
           r"biggest (fan ?base|following)"],
          "The Montreal Canadiens and Toronto Maple Leafs have the biggest followings, as Canada's most storied "
          "teams, with Original Six clubs like the Detroit Red Wings, Boston Bruins, Chicago Blackhawks and New York "
          "Rangers close behind."),
         ([r"(checking|body ?check\w*|hitting) (\w+ ){0,3}(allowed|legal|banned|permitted)",
           r"(allowed|legal) to (check|hit)", r"when (can|do) (kids|players|you) (start )?(check|hit)"],
          "In most youth hockey, no: USA Hockey and Hockey Canada don't allow body checking until about age 13 or 14, "
          "and many recreational and women's leagues never do. In the NHL and older competitive leagues it's legal, "
          "as long as it isn't from behind or to the head."),
         ([r"(improve|better|harder|faster|stronger|practice|power|hit|take) (\w+ ){0,3}slap ?shots?",
           r"slap ?shots? (harder|better|faster|stronger)"],
          "For a harder slap shot, take a medium backswing, shift your weight from your back foot to your front and "
          "strike the ice an inch or two behind the puck so the stick flexes, then roll your wrists and follow "
          "through low at the target. A lower-flex stick is easier to load."),
         ([r"skat\w* backwards?", r"backwards? skat\w*", r"skat\w* in reverse"],
          "Get low in a sitting stance with your knees bent and back straight, then push out with one skate in a "
          "C-cut, a half circle from heel to toe, alternating legs with your weight on the balls of your feet. "
          "Practice along the boards first, then add backward crossovers."),
         ([r"tape (my |a |the |your )?(hockey )?(stick|blade)", r"taping (my |a |the |your )?(hockey )?(stick|blade)"],
          "Start at the heel of the blade and wrap toward the toe, overlapping each pass by about half, then trim the "
          "tape along the bottom edge and rub on a little wax for grip. Wrap a few layers at the top of the handle to "
          "build a knob that's easy to grip."),
         ([r"flex"],
          "A common rule is a stick flex about half your body weight in pounds, so a 160-pound player starts around "
          "75 to 85. Lower flex is easier to load for wrist shots and younger players, and cutting a stick shorter "
          "makes it stiffer."),
         ([r"(gear|equipment|bag|pads|gloves) (\w+ ){0,3}(smell|smells|smelly|stink|stinks|stinky|odor|odour)",
           r"(smell|stink|odor|odour) (\w+ ){0,3}(gear|equipment|bag|pads|gloves)"],
          "Air everything out after every skate: open the bag, hang the gear on a drying rack or near a fan, and "
          "never leave it zipped up wet. Wash base layers, socks and jerseys after each use, and wash pads and "
          "gloves on a gentle cycle or with a gear spray every few weeks."),
     ]},
]
