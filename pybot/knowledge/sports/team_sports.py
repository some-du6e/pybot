"""Team sports: soccer, basketball, American football, baseball, hockey, volleyball, rugby, cricket
and smaller team games. Format in pybot/modules/sports.py."""

SPORTS = [
    {"id": "soccer",
     "names": ["soccer", "premier league", "champions league", "la liga", "serie a", "bundesliga", "mls",
               "major league soccer", "futbol", "fútbol", "footballer", "footballers", "uefa", "fifa", "goalkeeper",
               "goalkeepers", "midfielder", "midfielders", "striker", "strikers", "penalty kick", "penalty kicks",
               "free kick", "free kicks", "corner kick", "corner kicks"],
     "overview": "Soccer, called football outside North America, is the world's most popular sport: two teams of 11 try "
                 "to get the ball into the other team's goal using any part of the body except the hands and arms, "
                 "which only the goalkeepers may use in their own penalty area. A match is two 45-minute halves.",
     "size": "Soccer balls come in size 3 for kids under about 8, size 4 for roughly 8 to 12 and size 5 for 13 and up, "
                 "including adults, so an 8-year-old usually plays with a size 3 or 4 depending on their league's age group. "
                 "Shin guards are sized by height.",
     "equipment": "For soccer you need cleats with the right studs for your surface, shin guards (required in games), long "
                 "socks to cover them, a ball sized for your age (size 5 from about 13) and comfortable athletic clothes. "
                 "Goalkeepers add gloves.",
     "safety": "Soccer is fairly safe: most injuries are sprains, strains and bruises, while concussions from head clashes "
                 "and heading are the main worry. Shin guards, a good warm-up and limits on heading for kids, which US "
                 "Soccer bans under age 11, keep risks low.",
     "controversy": "Soccer's biggest controversies include Maradona's Hand of God goal in 1986, Italy's 2006 Calciopoli "
                 "match-fixing scandal, the 2015 FIFA corruption case that brought down Sepp Blatter, and the award of the "
                 "2022 World Cup to Qatar.",
     "olympic": "Yes, soccer has been an Olympic sport since 1900 and women's soccer since 1996. Men's Olympic teams are "
                 "mostly under-23 players, so the World Cup matters far more.",
     "players": "Each soccer team has 11 players on the field: a goalkeeper and 10 outfield players, usually split into "
                "defenders, midfielders and forwards. Most leagues allow five substitutes a match, and youth games "
                "often use smaller sides like 7 v 7 or 9 v 9.",
     "format": "A professional soccer match is two 45-minute halves with a 15-minute halftime, plus stoppage time the "
               "referee adds for delays, so it lasts just under two hours. Knockout games still tied after 90 minutes "
               "go to 30 minutes of extra time and then a penalty shootout.",
     "scoring": "A goal counts when the whole ball crosses the goal line between the posts and under the crossbar, and "
                "every goal is worth one. The team with more goals wins, and in league tables a win earns 3 points, a "
                "draw 1 and a loss 0.",
     "rules": "Only the goalkeeper may handle the ball, inside the penalty area, and a player is offside if they're "
              "nearer the goal line than both the ball and the second-to-last defender when it's passed to them. Fouls "
              "give the other team a free kick, or a penalty kick inside the box, and a yellow card is a caution, a "
              "red a sending-off.",
     "origin": "Kicking games go back thousands of years, like China's cuju, but modern soccer was born in England, "
               "where the Football Association wrote the first standard rules in 1863. FIFA was founded in 1904, and "
               "the first World Cup was held in Uruguay in 1930.",
     "popular": "Yes, soccer is the most popular sport in the world, with an estimated 3.5 billion fans and more than "
                "250 million players in over 200 countries. It's the top sport in Europe, South America, Africa and "
                "much of Asia, and the World Cup final draws over a billion viewers.",
     "goat": "Lionel Messi, Pele and Diego Maradona are the usual answers. Messi won a record eight Ballon d'Or awards "
             "and the 2022 World Cup, Pele won three World Cups with Brazil, and Maradona carried Argentina to the "
             "1986 title; Cristiano Ronaldo, the top scorer in men's international soccer, is in the debate too.",
     "records": "Cristiano Ronaldo has scored the most goals in men's international soccer, over 130 for Portugal, "
                "Lionel Messi has the most Ballon d'Or awards (eight), and Brazil has won the most World Cups (five). "
                "Germany's Miroslav Klose holds the World Cup scoring record with 16 goals.",
     "teams": "Real Madrid is the most successful club in the world, with a record 15 European Cup and Champions League "
              "titles, ahead of AC Milan's seven. Brazil has won the most World Cups (five), and in England Manchester "
              "United and Liverpool share the record of 20 league titles.",
     "events": "The biggest event is the FIFA World Cup, held every four years, followed by the UEFA Champions League "
               "for Europe's top clubs, the European Championship and the Copa America. The top leagues are England's "
               "Premier League, Spain's La Liga, Italy's Serie A and Germany's Bundesliga.",
     "made_of": "Modern soccer balls have a synthetic leather (polyurethane) outer skin over layers of fabric lining and "
                "a latex or butyl rubber bladder that holds the air. Top match balls have thermally bonded panels "
                "instead of stitching, so they stay round and absorb little water.",
     "dimensions": "A full-size soccer field is 100 to 110 m long and 64 to 75 m wide (FIFA recommends 105 by 68 m), "
                   "and the goal is 7.32 m wide and 2.44 m high (8 yards by 8 feet). A size 5 ball, used from about "
                   "age 12, is 68 to 70 cm around.",
     "beginner": "Start with the basics: control the ball with both feet, pass with the inside of your foot and dribble "
                 "with small touches. Juggling and passing against a wall at home build touch fast, and a casual league "
                 "or pickup game teaches positioning and confidence.",
     "improve": "Get more touches on the ball: 15 to 20 minutes a day of juggling, wall passes with both feet and "
                "dribbling through cones will help more than anything else. Work on your weaker foot, play small-sided "
                "games, and watch how pros in your position move when they don't have the ball.",
     "benefits": "Soccer is a great workout: players run 7 to 11 km a game mixing jogging and sprints, which builds "
                 "heart fitness, endurance, speed and leg strength, and an hour burns about 500 to 600 calories. It "
                 "also builds teamwork, coordination and quick decision-making.",
     "injuries": "Common soccer injuries are ankle sprains, knee injuries such as ACL and meniscus tears, hamstring and "
                 "groin strains, bruised shins and concussions from head collisions. A proper warm-up like FIFA 11+, "
                 "shin guards and strength work for the hamstrings and hips prevent many of them.",
     "age": "Kids can start soccer at 3 to 5 with fun, small-sided play, and most organized leagues begin at 5 or 6. At "
            "that age the goal is lots of touches and fun, not positions or winning.",
     "training": "Soccer fitness mixes endurance with repeated sprints: do interval runs (30 seconds hard, 30 easy), "
                 "shuttle sprints and small-sided games, plus squats, lunges, Nordic hamstring curls and core work twice "
                 "a week. Build up over 4 to 6 weeks before the season so your legs are ready.",
     "coaching": "Plan practices around one focus, like passing or defending, taught through game-like drills such as "
                 "rondos and small-sided games so everyone gets lots of touches, plus short sprint work for fitness, "
                 "then finish with a scrimmage. Keep explanations short and praise effort and teamwork.",
     "season": "Most European leagues, including the Premier League, run from August to May, while Major League Soccer "
               "runs from late February to October, with the playoffs ending in December.",
     "skills": [
         ([r"(fake|faking|feign\w*|exaggerat\w*) (\w+ )?(injur\w*|fouls?|contact)", r"flop\w*", r"simulation",
           r"why do (\w+ )?(players|they|footballers) (dive|go down|fall over)", r"div(e|es|ing) so much"],
          "Players dive or exaggerate contact to win free kicks and penalties, get opponents booked, or waste time "
          "when they're ahead. It's called simulation, referees can show a yellow card for it, and VAR has made it "
          "riskier to get away with."),
         ([r"weak(er)? foot", r"other foot", r"non ?dominant foot", r"left foot", r"both feet"],
          "To improve your weaker foot, use it for everything for a few weeks: wall passes, juggling, dribbling and "
          "shooting, 10 to 15 minutes a day. Start slowly with clean technique before adding power, and play "
          "small-sided games where you're only allowed to use that foot."),
         ([r"dribbl\w*", r"ball control", r"close control", r"beat (a|the) defender", r"skill moves?", r"step ?overs?"],
          "Keep the ball close with small touches using the inside and outside of both feet, stay on your toes and "
          "look up between touches. Practice slaloms through cones, then simple moves like the step-over, body feint "
          "and drag-back, and use a sudden change of pace to get past defenders."),
         ([r"sav(e|es|ing) (penalties|shots|more|the ball|balls)", r"goal ?keeping", r"(i am|as) a (goal ?keeper|goalie|keeper)",
           r"(better|good|great) (goal ?keeper|goalie|keeper)", r"play(ing)? in goal", r"diving saves?"],
          "As a goalkeeper, stay on your toes in a ready stance, set your feet before each shot, and catch high balls "
          "with your hands in a W shape, getting your body behind low ones. Work on footwork, diving to both sides and "
          "commanding your defense out loud."),
         ([r"shoot\w*", r"shots?", r"finishing", r"scor(e|ing) (more )?goals", r"strike the ball", r"kick harder"],
          "Plant your non-kicking foot beside the ball pointing at the target, keep your head down and your body over "
          "the ball, and strike through it with your laces for power or the inside of your foot for placement. Aim low "
          "and for the corners, and practice with both feet."),
         ([r"pass(ing|es)?", r"crossing", r"crosses"],
          "For a firm, accurate pass, plant your standing foot beside the ball, open your hips and strike through the "
          "middle of it with the inside of your foot, following through toward your target. Practice wall passes with "
          "both feet, and check over your shoulder before the ball arrives."),
         ([r"first touch", r"receiv\w*", r"trap(ping)? the ball", r"control (the|a) ball"],
          "A good first touch starts before the ball arrives: check your shoulder, get side-on, and cushion the ball "
          "with a relaxed foot, pushing it into space away from pressure rather than stopping it dead. Wall passes "
          "with both feet, receiving with the inside, outside and sole, build it fast."),
         ([r"penalt(y|ies)", r"spot kicks?", r"penalty kicks?"],
          "For a penalty, pick your corner before you start your run-up and don't change your mind, then strike the "
          "ball firmly and low with the inside of your foot. Placement beats power: low shots close to the post are "
          "the hardest to save."),
         ([r"free kicks?", r"curl the ball", r"bend the ball", r"curve the ball"],
          "To curl a free kick, approach at an angle, strike the lower outside half of the ball with the inside of your "
          "foot and wrap your foot around it, following through across your body. Aim over the wall toward the far "
          "corner, and practice from 20 to 25 yards."),
         ([r"juggl\w*", r"keepy ?uppy", r"keep ?ups"],
          "Start by dropping the ball onto your foot, kicking it up once and catching it, then build to two touches "
          "and start alternating feet. Keep your ankle locked and toes slightly up, and kick the ball softly to about "
          "waist height. Ten minutes a day gets most people to 50 within a few weeks."),
         ([r"head(ers?|ing the ball)", r"head the ball"],
          "To head the ball, keep your eyes open and your mouth closed, meet the ball with your forehead at the "
          "hairline, and power it by snapping your upper body forward rather than just your neck. Young players should "
          "practice with soft balls, and many leagues ban heading for under-11s."),
         ([r"defend\w*", r"tackl\w*", r"defen[cs]e", r"mark(ing)? (a|my|the) (player|man|opponent)"],
          "Stay on your toes, side-on and about an arm's length from the attacker, and show them toward the sideline "
          "or onto their weaker foot. Be patient, tackle only when the ball is a little too far from their feet, and "
          "use the inside of your foot through the middle of the ball."),
     ]},

    {"id": "basketball",
     "names": ["basketball", "nba", "wnba", "march madness", "ncaa basketball", "college basketball", "hoops",
               "free throw", "free throws", "jump shot", "jump shots", "layup", "layups"],
     "not": ["basketball shorts", "basketball wives"],
     "overview": "Basketball is played five against five on a court with a hoop 10 feet high at each end: a basket is "
                 "worth 2 points inside the arc, 3 from beyond it and 1 per free throw. Invented in 1891, it's one of "
                 "the world's most popular sports, with the NBA as its top league.",
     "draft": "The NBA Draft is held each June: two rounds, about 60 picks, and the 14 teams that missed the playoffs "
                 "enter a lottery for the top picks, with the worst records getting the best odds. Players must be at least "
                 "19 and a year out of high school, so most come from college or overseas.",
     "controversy": "Big NBA controversies include the 2004 Malice at the Palace brawl between Pacers players and Pistons fans, "
                 "referee Tim Donaghy's 2007 betting scandal, and the 1972 Olympic final, when the US lost to the Soviet Union "
                 "after the last three seconds were replayed.",
     "olympic": "Yes, basketball has been an Olympic sport since 1936, and 3x3 basketball was added in 2021. The US men have "
                 "won 17 golds, including the 1992 Dream Team with Jordan, Magic and Bird.",
     "players": "A basketball team has five players on the court: usually a point guard, a shooting guard, a small "
                "forward, a power forward and a center. NBA teams carry up to 15 players, and substitutions are "
                "unlimited whenever play stops.",
     "format": "An NBA game is four 12-minute quarters, 48 minutes in all, while college games are two 20-minute halves "
               "and FIBA and WNBA games four 10-minute quarters. With timeouts and breaks an NBA game takes about two "
               "and a half hours, and ties go to 5-minute overtimes.",
     "scoring": "A basket from inside the three-point arc is worth 2 points, one from beyond it 3, and each free throw "
                "1. Free throws come after a shooting foul or once a team is over its foul limit, and the team with more "
                "points at the end wins.",
     "rules": "Two teams of five try to shoot the ball through the other team's hoop, 10 feet up, for 2 points, or 3 "
              "from beyond the arc. You move the ball by dribbling or passing, since running with it is traveling, "
              "pushing, holding or hitting an arm are fouls, and the NBA gives a team 24 seconds to shoot.",
     "origin": "Basketball was invented in December 1891 by James Naismith, a Canadian PE teacher at the YMCA training "
               "school in Springfield, Massachusetts, who nailed two peach baskets to a gym balcony to give his class "
               "an indoor winter game. The NBA was founded in 1946.",
     "popular": "Yes, basketball is one of the world's most popular sports, with hundreds of millions of players. It's "
                "huge in the US, China and the Philippines, strong across Europe in places like Spain, Serbia, "
                "Lithuania and Greece, and the NBA has fans in almost every country.",
     "goat": "Michael Jordan is most often called the greatest basketball player of all time, for his six NBA titles "
             "and six Finals MVPs with the Chicago Bulls. LeBron James, the all-time leading scorer with four titles, "
             "is his main rival, and Kareem Abdul-Jabbar and Bill Russell come up too.",
     "records": "LeBron James is the NBA's all-time leading scorer, having passed Kareem Abdul-Jabbar's 38,387 points in "
                "2023. Wilt Chamberlain scored a record 100 points in one game in 1962, Bill Russell won the most titles "
                "as a player (11), and the Boston Celtics have the most championships, 18.",
     "teams": "The Boston Celtics have won the most NBA championships, 18, just ahead of the Los Angeles Lakers with "
              "17, and the Golden State Warriors and Chicago Bulls come next. The NBA has 30 teams split into the "
              "Eastern and Western Conferences.",
     "events": "The biggest events are the NBA Finals each June, the All-Star Game in February, March Madness (the NCAA "
               "college tournament), the FIBA Basketball World Cup and the Olympic tournament, which the US men have "
               "won 17 times.",
     "equipment": "You need a basketball (size 7 for men and teen boys, 6 for women and girls 12 and up, 5 for younger "
                  "kids), court shoes with good grip and ankle support, and comfortable athletic clothes. A mouthguard "
                  "and ankle braces are worth adding if you've had sprains.",
     "made_of": "Indoor game balls are covered in genuine or composite leather, while outdoor balls use tougher rubber; "
                "inside is an inflated rubber bladder wound with nylon. The hoop is a steel rim with a nylon net, and "
                "backboards are tempered glass in the pros and acrylic or polycarbonate at home.",
     "dimensions": "The hoop is 10 feet (3.05 m) high and 18 inches across. An NBA court is 94 by 50 feet, the "
                   "three-point line is 23 feet 9 inches from the basket at the top of the arc (22 feet in the "
                   "corners), and the free-throw line is 15 feet from the backboard.",
     "beginner": "Start with the basics: dribbling with both hands without looking at the ball, a simple shooting form "
                 "close to the hoop (elbow under the ball, follow through), and layups from both sides. Then play "
                 "pickup games or join a rec league, and practice 20 minutes a day.",
     "improve": "Practice with a purpose: 15 minutes of ball handling with both hands, form shooting close in before "
                "moving back, and game-speed moves like layups off the dribble. Work on your weak hand, play pickup "
                "against better players, and add conditioning and defensive slides.",
     "benefits": "Basketball is a great workout: constant running, jumping and quick changes of direction build heart "
                 "fitness, leg power, agility and coordination, and an hour of play burns roughly 500 to 700 calories. "
                 "As a team sport it also builds communication and friendships.",
     "injuries": "Common basketball injuries are ankle sprains (the most frequent), knee injuries such as ACL tears and "
                 "jumper's knee, jammed or dislocated fingers, and thigh bruises. Warm up well, wear supportive shoes, "
                 "strengthen your ankles and ease back in gradually after a break.",
     "age": "Kids can start dribbling and shooting on a lowered hoop with a small ball at 5 or 6, and organized leagues "
            "usually begin around 7 or 8. Keep it fun, with lots of touches and small-sided games.",
     "training": "Basketball fitness is about repeated bursts: do sprints, defensive slides, jump rope and box jumps, "
                 "plus squats, lunges and core work two or three times a week. For a higher vertical, add plyometrics "
                 "like box jumps and depth jumps with full rest between sets.",
     "coaching": "Structure practice as a dynamic warm-up, ball-handling and shooting stations, one team concept like "
                 "spacing or help defense taught with 3-on-3 and 4-on-4 drills, conditioning built into the drills, and "
                 "a scrimmage. Keep lines short, everyone moving, and teach one thing at a time.",
     "season": "The NBA regular season runs from late October to mid-April, 82 games per team, followed by the "
               "play-in, the playoffs and the NBA Finals in June. College basketball runs from November to March "
               "Madness in March and early April.",
     "watch": "In the US, national NBA games air on ESPN and ABC, NBC and Peacock, and Prime Video, while most other "
              "games are on regional sports networks; NBA League Pass streams out-of-market games. The NBA app lists "
              "each night's channels.",
     "skills": [
         ([r"flop\w*", r"(fake|faking|sell|selling) (a |the )?(foul|fouls|contact)"],
          "Flopping is exaggerating contact to draw a foul, like falling backward when barely touched. Players do it "
          "to win calls and draw charges, but since 2023 NBA referees can call a technical foul for flopping during "
          "games."),
         ([r"outdoor (ball|basketball|courts?)", r"indoor or outdoor (ball|basketball)"],
          "For outdoor courts, get a rubber or composite ball labeled indoor/outdoor or outdoor, which handles rough "
          "asphalt; genuine leather balls are for indoor wood floors and wear out fast outside. Wilson, Spalding and "
          "Molten all make good ones."),
         ([r"free throws?", r"foul shots?"],
          "Use the same routine for every free throw: feet shoulder-width apart and square to the hoop, a couple of "
          "dribbles, elbow under the ball, bend your knees, then push up through your legs into a smooth follow-through, "
          "fingers pointing at the rim. Aim just over the front of the rim."),
         ([r"shoot\w*", r"jump shots?", r"jumpers?", r"three pointers?", r"3 pointers?", r"threes", r"my shot", r"shots?"],
          "Good shooting form is BEEF: Balance (feet shoulder-width), Eyes on the rim, Elbow under the ball and Follow "
          "through, holding your wrist flexed like reaching into a cookie jar. Start close to the hoop, and only move "
          "back once your form is consistent."),
         ([r"dribbl\w*", r"ball handling", r"handle the ball", r"handles", r"crossovers?"],
          "Dribble with your fingertips, not your palm, keep the ball below your waist, and keep your eyes up instead of "
          "on the ball. Do 10 to 15 minutes of drills a day with both hands: pound dribbles, crossovers, between the "
          "legs and behind the back, first standing and then on the move."),
         ([r"lay ?ups?"],
          "For a right-handed layup, take off from your left foot and lift your right knee, then lay the ball off the "
          "top corner of the square on the backboard with your right hand; mirror it on the left. Walk through the "
          "two-step footwork slowly first, then speed up."),
         ([r"defen[cs]e", r"defend\w*", r"guard(ing)? (someone|people|my man|better|a player|players)"],
          "Good defense is stance and effort: stay low with your knees bent and feet wider than your shoulders, slide "
          "your feet instead of crossing them, and keep yourself between your player and the basket. Keep your hands "
          "active, talk to teammates and box out on every shot."),
         ([r"rebound\w*", r"box(ing)? out"],
          "Rebounding is mostly position and timing: when a shot goes up, find your opponent, turn and put your back "
          "into them to box out, then go up for the ball with both hands at its highest point. Most misses bounce to the "
          "opposite side of the rim, so read the shot's angle."),
         ([r"dunk\w*"],
          "To dunk you need roughly 6 to 12 inches of reach above the rim, so build your vertical with squats, lunges "
          "and plyometrics like box jumps and depth jumps two or three times a week. Practice a quick one-foot takeoff "
          "after a few steps, and start by grabbing the rim with a small ball."),
         ([r"pass(ing|es)?"],
          "Pass with two hands from your chest, stepping toward your target and snapping your thumbs down so the ball "
          "arrives at chest height. Use bounce passes against tall defenders, look one way and pass the other, and "
          "lead moving teammates rather than passing to where they are."),
     ]},

    {"id": "american_football",
     "names": ["american football", "nfl", "super bowl", "college football", "high school football", "flag football",
               "tackle football", "quarterback", "quarterbacks", "touchdown", "touchdowns", "running back",
               "running backs", "wide receiver", "wide receivers", "linebacker", "linebackers", "tight end",
               "tight ends", "cornerback", "cornerbacks", "lineman", "linemen", "field goal", "field goals", "football"],
     "not": ["fantasy football"],
     "overview": "American football is played 11 against 11: the offense gets four downs, or plays, to move the ball 10 "
                 "yards by running or passing, and teams score with touchdowns and field goals. The NFL is the top "
                 "league, and its Super Bowl is the biggest TV event in the US every year.",
     "draft": "The NFL Draft is held each April over three days: seven rounds and about 257 picks, with teams picking in "
                 "reverse order of their records, so the worst team picks first and the Super Bowl champion last. Players "
                 "must be at least three years out of high school, so nearly all come from college.",
     "controversy": "Famous NFL controversies include the Patriots' Spygate (2007) and Deflategate (2015) scandals, the long "
                 "fight over concussions and CTE that led to a settlement of about $1 billion with former players, and debates "
                 "over players kneeling during the national anthem.",
     "players": "Each team has 11 players on the field at a time, but NFL teams carry 53-man rosters because they use "
                "separate offense, defense and special teams units. The offense must have seven players on the line of "
                "scrimmage, including the five offensive linemen.",
     "format": "An NFL game is four 15-minute quarters, 60 minutes of game time, but with stoppages, timeouts and a "
               "halftime show it usually takes about three hours. High school games use 12-minute quarters, and ties go "
               "to overtime.",
     "scoring": "A touchdown is worth 6 points, followed by a kick for 1 extra point or a play from close range for 2. "
                "A field goal is worth 3, and a safety, tackling the ball carrier in his own end zone, gives the "
                "defense 2.",
     "rules": "The offense has four downs to gain 10 yards; if it does, it gets a new set of downs, and if not it usually "
              "punts on fourth down. Each play starts at the line of scrimmage, only one forward pass is allowed per "
              "play, and penalties like holding, offside and pass interference cost yards.",
     "origin": "American football grew out of rugby and soccer at US colleges: Rutgers and Princeton played the first "
               "game in 1869, and Walter Camp, the father of American football, added downs and the line of scrimmage "
               "in the 1880s. The NFL was founded in 1920.",
     "popular": "Yes, American football is the most popular sport in the United States: the NFL is the most-watched "
                "league in the country and the Super Bowl draws well over 100 million viewers. It's far smaller "
                "elsewhere, though the NFL now plays regular-season games in places like London, Germany and Mexico City.",
     "goat": "Tom Brady is widely seen as the greatest NFL player ever: he won seven Super Bowls, more than any single "
             "franchise, and five Super Bowl MVPs over 23 seasons with the Patriots and Buccaneers. Jerry Rice, the "
             "career receiving leader, and running back Jim Brown are the other usual picks.",
     "records": "Tom Brady holds most career passing records, including 89,214 yards and 649 touchdown passes, and won "
                "seven Super Bowls. Jerry Rice has the most receiving yards (22,895) and touchdowns, and Emmitt Smith "
                "the most rushing yards (18,355).",
     "teams": "The New England Patriots and Pittsburgh Steelers have won the most Super Bowls, six each, followed by "
              "the San Francisco 49ers and Dallas Cowboys with five. The Green Bay Packers have the most NFL "
              "championships overall, 13, counting titles from before the Super Bowl era.",
     "events": "The biggest event is the Super Bowl, the NFL's championship game each February, along with the NFL "
               "playoffs and the Draft. In college football the highlights are the College Football Playoff, bowl games "
               "like the Rose Bowl, and rivalry games.",
     "equipment": "Tackle football needs a helmet with a face mask, shoulder pads, a mouthguard, cleats, and football "
                  "pants with hip, thigh and knee pads, plus a protective cup for boys. Most leagues provide helmets and "
                  "pads; flag football needs only cleats, a mouthguard and a flag belt.",
     "made_of": "NFL footballs are made of cowhide leather, which is why they're nicknamed pigskins (early balls used "
                "pig bladders), stitched over a polyurethane bladder with eight white laces. Youth and recreational "
                "balls are often rubber or composite.",
     "dimensions": "An American football field is 100 yards between the goal lines, plus a 10-yard end zone at each "
                   "end, so 120 yards long, and 53 1/3 yards wide. NFL goalposts are 18 feet 6 inches apart with the "
                   "crossbar 10 feet high.",
     "beginner": "Start with flag football or a youth league to learn the basics: the four downs, how scoring works and "
                 "what each position does. Build general athleticism with sprints, agility drills and lots of throwing "
                 "and catching, and watch games with someone who can explain each play.",
     "improve": "Pick the skills your position needs and drill them: footwork and agility ladders for everyone, routes "
                "and catching for receivers, reads and throwing for quarterbacks, tackling form for defenders. Add "
                "sprint work and lifting in the off-season, and watch film of your own games.",
     "benefits": "Football builds speed, strength, power and agility, and it teaches teamwork, discipline and how to "
                 "handle pressure. Flag football gives most of the fitness and fun with far less contact.",
     "injuries": "The most common football injuries are knee sprains such as ACL and MCL tears, ankle sprains, shoulder "
                 "injuries, hamstring strains and concussions. Good tackling technique with the head up, well-fitted "
                 "helmets and pads, and strength work for the neck and legs lower the risk.",
     "safety": "Tackle football carries real injury risk, especially concussions, so many doctors suggest flag "
               "football until about age 12 or later. Well-fitted helmets, coaches trained in heads-up tackling, limits "
               "on full-contact practice and strict concussion rules make it much safer.",
     "age": "Kids can start flag football at 5 or 6, and many experts suggest waiting until about 12 or later for tackle "
            "football, because repeated hits to the head worry doctors for young brains. Flag teaches the same skills "
            "with far less risk.",
     "season": "The NFL regular season runs from early September to early January, 17 games per team, and the playoffs "
               "end with the Super Bowl in early to mid February. College football runs from late August to the "
               "playoff final in January.",
     "watch": "NFL games air on CBS, Fox, NBC and ESPN/ABC, with Thursday Night Football on Prime Video, and local "
              "games are on your regional CBS or Fox station. NFL+ streams games on phones, and YouTube TV's Sunday "
              "Ticket carries out-of-market Sunday games.",
     "skills": [
         ([r"throw\w*", r"spirals?", r"pass(ing|es)?"],
          "Grip the ball with your fingertips across the laces, ring and pinky fingers on them, leaving a small gap "
          "between the ball and your palm. Step toward the target, bring the ball up by your ear, and release with a "
          "snap of the wrist, finishing with your index finger pointing at the target for a tight spiral."),
         ([r"catch\w*"],
          "Catch with your hands, not your body: make a diamond with your thumbs and index fingers for balls above "
          "your chest and put your pinkies together for low balls. Watch the ball all the way into your hands, then "
          "tuck it away immediately."),
         ([r"tackl\w*"],
          "Tackle with your head up and to the side of the ball carrier, never leading with the crown of the helmet: "
          "break down into an athletic stance, drive your shoulder into the thigh area, wrap your arms and keep your "
          "legs moving. Practice the form slowly before going full speed."),
         ([r"kick\w*", r"punt\w*", r"field goals?"],
          "For a field goal, line up two steps back and two to the side, keep your eyes on the ball, plant your foot "
          "beside it and strike just below the middle with the top of your foot, swinging through toward the target. "
          "Smooth, repeatable form beats power."),
         ([r"routes?", r"get open"],
          "To get open, sell every route the same way: explode off the line, run hard at the defender to make him "
          "commit, then break sharply by sinking your hips and planting on the outside foot. Snap your head around fast "
          "to find the ball, and drill your footwork until the cuts are automatic."),
     ]},

    {"id": "baseball",
     "names": ["baseball", "mlb", "major league baseball", "world series", "little league", "home run", "home runs",
               "t ball", "tee ball", "curveball", "curveballs", "curve ball", "knuckleball", "shortstop", "outfielder",
               "outfielders", "infielder", "infielders", "batting cage", "batting practice", "home plate", "dugout"],
     "weak": ["pitcher", "pitchers", "pitching", "catcher", "catchers"],
     "not": ["threw me a curveball", "thrown a curveball", "throws a curveball", "throw a curveball at", "baseball cap", "baseball caps", "baseball hat", "baseball hats", "baseball jacket", "baseball jackets",
             "baseball tee", "baseball shirt"],
     "overview": "Baseball is played nine against nine: the pitcher throws to batters, who try to hit the ball and run "
                 "around four bases to score runs. A game has nine innings, each team bats until it makes three outs per "
                 "inning, and Major League Baseball's season ends with the World Series.",
     "size": "Bat length goes by height and age: about 24 to 26 inches for ages 5 to 7, 26 to 29 for 8 to 10, 28 to 31 "
                 "for 11 and 12, and 30 to 34 for teens and adults; if your child can't hold it straight out for 20 seconds, "
                 "it's too heavy. Youth gloves run about 9 to 11 inches and adult gloves 11.5 to 12.75.",
     "draft": "The MLB Draft is held each July during All-Star week: 20 rounds of high school, college and junior college "
                 "players, with a lottery deciding the first six picks among non-playoff teams. Most picks spend years in "
                 "the minor leagues before reaching the majors.",
     "controversy": "Baseball's biggest scandals are the 1919 Black Sox, when eight Chicago White Sox players were banned for "
                 "throwing the World Series, Pete Rose's lifetime ban for betting, the steroid era of the late 1990s and "
                 "2000s, and the Houston Astros' 2017 sign-stealing scheme.",
     "olympic": "Baseball has been in and out of the Olympics: a medal sport from 1992 to 2008, back for Tokyo 2020, dropped "
                 "for Paris 2024, and returning at Los Angeles 2028 alongside softball.",
     "players": "A baseball team has nine players on the field: a pitcher, a catcher, four infielders (first base, "
                "second base, third base and shortstop) and three outfielders. MLB teams have 26 players on the active "
                "roster.",
     "format": "A baseball game has nine innings, and in each one both teams bat until they make three outs. There's no "
               "game clock, but MLB's pitch clock cut the average game to about 2 hours 40 minutes, and ties go to "
               "extra innings.",
     "scoring": "A team scores a run each time a player touches first, second, third and home plate in order. Hits, "
                "walks and errors put runners on base, and a home run scores the batter plus everyone on base, so a "
                "grand slam with the bases loaded is worth four runs.",
     "rules": "The pitcher throws to the batter: three strikes is a strikeout and four balls is a walk. A batter who hits "
              "the ball into fair territory runs, and outs come from strikeouts, catches in the air, and tagging or "
              "forcing out runners. After three outs the teams switch, and after nine innings the team with more runs "
              "wins.",
     "origin": "Baseball grew in the US in the 1800s from English bat-and-ball games like rounders and cricket. "
               "Alexander Cartwright's New York Knickerbockers wrote early rules in 1845, the first professional team "
               "was the 1869 Cincinnati Red Stockings, and the first World Series was played in 1903.",
     "popular": "Yes, baseball is known as America's pastime, and MLB draws around 70 million fans to ballparks each "
                "season. It's also hugely popular in Japan, South Korea, Taiwan, Cuba, the Dominican Republic, Venezuela "
                "and Mexico.",
     "goat": "Babe Ruth is most often named the greatest baseball player ever: he hit 714 home runs, won seven World "
             "Series and was also a fine pitcher. Willie Mays, Hank Aaron and Ted Williams come up a lot, and Shohei "
             "Ohtani's two-way seasons have put him in the conversation today.",
     "records": "Barry Bonds holds the career home run record with 762 and the single-season record of 73, from 2001. "
                "Pete Rose has the most hits (4,256), Nolan Ryan the most strikeouts (5,714) and no-hitters (seven), and "
                "Cal Ripken Jr. played a record 2,632 games in a row.",
     "teams": "The New York Yankees have won by far the most World Series titles, 27, followed by the St. Louis "
              "Cardinals with 11. MLB has 30 teams split between the American League and the National League.",
     "events": "The biggest event is the World Series each October, between the American League and National League "
               "champions, along with the All-Star Game and Home Run Derby in July and the World Baseball Classic, "
               "the sport's international tournament.",
     "made_of": "Pro baseball bats must be solid wood, usually maple, ash or birch, while youth, high school and college "
                "players mostly use aluminum alloy or composite bats, which are lighter with a bigger sweet spot. The "
                "ball has a cork and rubber center wound with yarn inside a stitched cowhide cover.",
     "dimensions": "The bases are 90 feet apart around the diamond, and the pitcher's rubber is 60 feet 6 inches from "
                   "home plate on a mound 10 inches high. Outfield fences vary by ballpark, usually about 330 feet down "
                   "the lines and around 400 feet to center field.",
     "beginner": "Start by learning to play catch well, then hit off a tee and from soft toss, since good fundamentals "
                 "matter more than power. A glove that fits, a light bat you can swing quickly, a batting cage and a "
                 "local rec or adult league are all you need to begin.",
     "improve": "Get more quality reps: tee work and soft toss to groove your swing, a daily throwing routine, and "
                "ground balls and fly balls with a partner. Film your swing, work on hitting the ball where it's "
                "pitched, and play catch with a purpose, aiming at your partner's chest.",
     "benefits": "Baseball builds hand-eye coordination, quick reactions, throwing and sprinting power, and teamwork. "
                 "It's less of a cardio workout than soccer or basketball, so players add running and strength work.",
     "injuries": "Common baseball injuries are shoulder and elbow problems from throwing, such as rotator cuff strains "
                 "and UCL tears that can need Tommy John surgery, plus hamstring pulls, ankle sprains and getting hit by "
                 "pitches. Pitch counts, rest and arm-care exercises protect young arms.",
     "age": "Kids usually start with T-ball at 4 to 6, move to coach-pitch around 7 and to kid-pitch around 9. Little "
            "League limits pitch counts for young arms, and playing other sports helps too.",
     "season": "The MLB regular season runs from late March to late September, 162 games per team, and the playoffs "
               "and World Series run through October, sometimes into early November.",
     "skills": [
         ([r"curve ?balls?", r"breaking balls?", r"sliders?"],
          "Grip the ball with your middle finger along the inside of a seam and your thumb on the back seam, then throw "
          "with the same arm speed as your fastball and turn your wrist so your hand comes over the top of the ball, "
          "giving it forward spin. Most coaches advise waiting until about 13 or 14 to protect young elbows."),
         ([r"pitch(ing|er|es)?", r"fastballs?", r"throw strikes"],
          "Good pitching starts with a repeatable delivery: balance at the top of your leg kick, stride straight toward "
          "home, and let your hips rotate before your arm comes through, finishing over your front leg. Master fastball "
          "command first, then add a changeup."),
         ([r"hit(ting)?", r"batting", r"swing\w*", r"hitters?", r"bat speed", r"contact"],
          "Start in an athletic stance with your weight on the balls of your feet and hands near your back shoulder, keep "
          "your head still and eyes on the ball, then take a short stride and let your hips turn before your hands, "
          "swinging level through the zone. Tee work and soft toss groove it."),
         ([r"catch(ing)? (fly balls|pop ups|the ball)", r"fly balls?", r"ground balls?", r"grounders?", r"field(ing)?"],
          "For ground balls, get in front of the ball, stay low with your glove on the ground and fingers down, and "
          "use two hands; for fly balls, get under the ball fast and catch it above your head on your throwing side. "
          "A partner hitting you 50 grounders a day builds it fast."),
         ([r"throw\w*", r"arm strength"],
          "Grip the ball across the seams with your first two fingers, step toward your target, turn your hips and "
          "shoulders, and bring your arm over the top with the elbow at shoulder height, following through across your "
          "body. Long toss a few times a week builds arm strength safely."),
         ([r"steal\w*", r"base running", r"run(ning)? the bases"],
          "To steal, take a lead of about 10 to 12 feet, study the pitcher's first move toward home, and go on that "
          "first move with a crossover step, staying low for the first few strides. Slide into the bag, and practice "
          "quick reads more than raw speed."),
     ]},

    {"id": "hockey",
     "names": ["hockey", "ice hockey", "nhl", "stanley cup"],
     "not": ["air hockey", "table hockey", "field hockey", "street hockey"],
     "overview": "Ice hockey is played six a side, five skaters and a goalie, on an ice rink: players use sticks to shoot "
                 "a hard rubber puck into the other team's net. Games are three 20-minute periods, and the NHL's Stanley "
                 "Cup is the sport's top prize.",
     "size": "A hockey stick should reach about your chin while you stand in shoes, or your nose on skates, and kids' "
                 "sticks come in youth, junior and intermediate sizes. Skates should fit snugly, usually a size or so "
                 "smaller than your shoes.",
     "draft": "The NHL Draft is held each June: seven rounds of players aged 18 to 20, with a lottery among the "
                 "non-playoff teams for the top picks. Many picks play junior, college or European hockey for a few more "
                 "years before joining the NHL.",
     "safety": "Hockey is a contact sport with risks of concussions, cuts and broken bones, but full gear, a cage or "
                 "visor, a mouthguard and good coaching keep most injuries minor. Body checking isn't allowed in most youth "
                 "leagues until age 13 or 14, which cuts injuries a lot.",
     "players": "Each hockey team has six players on the ice: a center, two wingers, two defensemen and a goaltender. "
                "Teams dress about 20 players and change lines every 40 to 60 seconds, often on the fly.",
     "format": "An NHL game is three 20-minute periods with two intermissions and takes about two and a half hours. Tied "
               "regular-season games go to a five-minute, three-on-three overtime and then a shootout, while playoff "
               "games play full 20-minute overtimes until someone scores.",
     "scoring": "A goal counts when the whole puck crosses the goal line into the net, and each goal is worth one. In "
                "the NHL standings a win earns 2 points and an overtime or shootout loss earns 1.",
     "rules": "An attacker can't cross the blue line into the offensive zone before the puck (offside), and a team can't "
              "shoot the puck from its own half past the other team's goal line (icing). Penalties like tripping or "
              "high-sticking send a player to the box for two minutes, giving the other side a power play.",
     "origin": "Modern ice hockey developed in Canada: the first organized indoor game was played in Montreal in 1875, "
               "the Stanley Cup was first awarded in 1893, and the NHL was founded in 1917.",
     "popular": "Ice hockey is hugely popular in Canada, where it's the national winter sport, and in the northern US, "
                "Sweden, Finland, Russia, the Czech Republic and Switzerland. The NHL is the top league, and Olympic "
                "hockey draws big audiences.",
     "goat": "Wayne Gretzky, The Great One, is usually named the greatest hockey player ever: he holds the NHL records "
             "for points (2,857) and assists (1,963). Mario Lemieux, Bobby Orr and Gordie Howe are also in the "
             "conversation, and Alex Ovechkin passed Gretzky's 894-goal record in 2025.",
     "records": "Wayne Gretzky holds most NHL scoring records, including 2,857 career points, 1,963 assists and 92 goals "
                "in a season. Alex Ovechkin broke Gretzky's career goals record of 894 in April 2025, and the Montreal "
                "Canadiens have won the most Stanley Cups, 24.",
     "teams": "The Montreal Canadiens have won the most Stanley Cups, 24, followed by the Toronto Maple Leafs with 13 "
              "and the Detroit Red Wings with 11. The NHL has 32 teams across the US and Canada.",
     "events": "The biggest prize is the Stanley Cup, won in the NHL playoffs each spring, with the Final in June. The "
               "Olympic tournament, the IIHF World Championship and the World Junior Championship are the top "
               "international events.",
     "equipment": "Players need skates, a helmet with a cage or visor, shoulder pads, elbow pads, gloves, padded hockey "
                  "pants, shin guards, a protective cup, a neck guard and a mouthguard, plus a stick that reaches about "
                  "your chin on skates. Goalies wear bigger pads and a blocker and glove.",
     "made_of": "Most hockey sticks today are carbon fiber composite, light and springy, though wooden and fiberglass "
                "sticks are still made, and blades are often wrapped in tape for grip. The puck is vulcanized rubber, 1 "
                "inch thick, 3 inches across and about 6 ounces, frozen before games so it bounces less.",
     "dimensions": "An NHL rink is 200 feet long and 85 feet wide with rounded corners, and international rinks are "
                   "wider, about 60 by 30 m. The goal is 6 feet wide and 4 feet high.",
     "beginner": "Learn to skate first, with public skating sessions or a learn-to-skate class, since everything in "
                 "hockey depends on it. Then join a learn-to-play program, which often lends gear, and practice "
                 "stickhandling at home with a ball.",
     "improve": "Skating is the foundation, so work on edges, crossovers and quick stops in both directions, ideally in "
                "a power-skating class. Stickhandle with a ball for 15 minutes a day, shoot pucks off a shooting pad, "
                "and play with your head up.",
     "injuries": "Common hockey injuries are concussions, shoulder separations, knee (MCL) sprains, groin and hip "
                 "strains, and cuts or broken bones from pucks and sticks. Well-fitted gear, a mouthguard, keeping your "
                 "head up and strengthening hips and core lower the risk.",
     "age": "Kids can start learn-to-skate classes at 3 or 4 and join learn-to-play hockey at 5 or 6. Many programs "
            "lend gear at first, which helps, since equipment is costly.",
     "cost": "Hockey is one of the pricier youth sports: gear costs about $300 to $1,000 to start, and ice time and "
             "league fees can reach thousands a year for travel teams. Used gear and a local house league keep costs "
             "down.",
     "season": "The NHL regular season runs from early October to mid-April, 82 games per team, and the Stanley Cup "
               "playoffs run from April into June.",
     "skills": [
         ([r"skat(e|ing|er|ers)", r"stride", r"crossovers?", r"stop(ping)? on (the )?ice", r"hockey stop"],   # not "skates", the gear
          "Bend your knees deeply, keep your back straight and push each stride out to the side, fully extending your "
          "leg before bringing it back under you. Practice edges, crossovers and stops on both sides, and take "
          "power-skating classes if you can."),
         ([r"shoot\w*", r"shots?", r"slap ?shots?", r"wrist ?shots?", r"snap ?shots?"],
          "For a wrist shot, start with the puck near the heel of your blade beside your back foot, shift your weight "
          "forward as you sweep it to the toe, then snap your wrists and follow through toward your target. Shoot "
          "quickly and aim for the corners."),
         ([r"stick ?handl\w*", r"puck handl\w*", r"dangl\w*", r"handle the puck"],
          "Keep your top hand loose and do the work with it, cup the puck with a slightly closed blade, and keep it "
          "out in front of you with your head up. Stickhandle with a ball or puck on a smooth surface for 15 minutes "
          "a day, adding toe drags and moves through cones."),
         ([r"goal(ie|ies|tend\w*)"],
          "Stay square to the puck in a balanced butterfly-ready stance, with your knees bent, stick on the ice and "
          "glove up. Move with short shuffles and T-pushes, track the puck all the way into your body, and control "
          "rebounds by angling them to the corners."),
     ]},

    {"id": "volleyball",
     "names": ["volleyball", "beach volleyball", "volley ball"],
     "overview": "Volleyball is six a side on a court divided by a high net: each team gets up to three touches to "
                 "return the ball, usually a pass, a set and an attack, and wins a point when the ball lands on the "
                 "other side or the opponents make an error. Matches are best of five sets to 25.",
     "players": "Indoor volleyball has six players per side: usually a setter, two outside hitters, two middle "
                "blockers and an opposite, with a libero coming in for defense. Beach volleyball is two against two.",
     "format": "Indoor matches are best of five sets: the first four go to 25 points and the fifth to 15, each won by "
               "two, so a match usually takes 1 to 2 hours. Beach volleyball is best of three sets to 21, with a third "
               "set to 15.",
     "scoring": "Volleyball uses rally scoring: every rally earns a point for one side, whoever served. Sets go to 25 "
                "(15 in a deciding fifth set) and must be won by two points, and the team that wins the rally serves "
                "next.",
     "rules": "Each team gets three touches to return the ball, and no player may touch it twice in a row, though a "
              "block doesn't count as a touch. You can't catch or carry the ball, touch the net or cross the center "
              "line, and players rotate clockwise each time their team wins back the serve.",
     "origin": "Volleyball was invented in 1895 by William G. Morgan, a YMCA instructor in Holyoke, Massachusetts, as a "
               "gentler indoor game than basketball; he first called it mintonette. It became an Olympic sport in "
               "1964, and beach volleyball joined in 1996.",
     "popular": "Yes, volleyball is one of the world's most played sports, with an estimated 800 million players, and "
                "it's especially popular in Brazil, Italy, Poland, Japan, the US, China, Serbia and Turkey. Beach "
                "volleyball is a summer favorite and a big Olympic draw.",
     "goat": "Karch Kiraly is often named the greatest volleyball player ever: he's the only player to win Olympic gold "
             "in both indoor (1984 and 1988) and beach volleyball (1996). Brazil's Giba and China's Lang Ping are also "
             "legends.",
     "equipment": "You need a volleyball (indoor balls are heavier and smoother, beach balls lighter and softer), court "
                  "shoes with good grip, and knee pads for diving. Some players add ankle braces, and a net and poles "
                  "if you play at home.",
     "dimensions": "An indoor court is 18 by 9 m (about 59 by 29.5 feet), and the net is 2.43 m (7 feet 11 5/8 inches) "
                   "high for men and 2.24 m (7 feet 4 1/8 inches) for women. A beach court is 16 by 8 m.",
     "beginner": "Start by learning the forearm pass (the bump), the overhead set and an underhand serve, then move to an "
                 "overhand float serve. Join a recreational league or open gym, stay low with your knees bent, and call "
                 "for the ball.",
     "improve": "Passing wins matches, so do lots of reps against a wall and with a partner, keeping your platform "
                "steady and moving your feet to the ball. Practice serving to targets, film your approach and arm swing, "
                "and play with people a bit better than you.",
     "benefits": "Volleyball builds jumping power, agility, hand-eye coordination and upper-body strength, and an hour "
                 "burns roughly 300 to 600 calories, more on sand. It's also very social.",
     "injuries": "Common volleyball injuries are ankle sprains, often from landing on someone's foot at the net, "
                 "jumper's knee, shoulder strains from spiking and serving, and jammed fingers. Strengthen your ankles "
                 "and shoulders, land softly with bent knees and tape fingers when needed.",
     "training": "Volleyball fitness is about explosive jumps and quick movement: do squats, lunges and plyometrics like "
                 "box jumps and approach jumps two or three times a week, plus core and shoulder strength work and short "
                 "lateral shuffles and sprints.",
     "skills": [
         ([r"serv(e|es|ing)", r"float serve", r"jump serve"],
          "Start with an underhand serve, then learn the overhand float: stand with your opposite foot forward, toss "
          "the ball just in front of your hitting shoulder and hit the center of it with a firm, open palm and a short "
          "follow-through, so it floats with no spin."),
         ([r"spik\w*", r"attack\w*", r"hit(ting)? (harder|the ball)", r"approach"],
          "For a spike, use a four-step approach (left, right, left for right-handers), swing both arms back and up as "
          "you jump, draw your hitting arm back like a bow and snap your wrist over the top of the ball at the highest "
          "point you can reach."),
         ([r"setting", r"setter", r"set the ball", r"sets"],
          "To set, get under the ball early with your hands above your forehead, fingers spread in a triangle shape, "
          "and contact it with your finger pads, not your palms. Extend your arms and legs together to push the ball "
          "high toward your hitter, and face where you want it to go."),
         ([r"pass(ing)?", r"bump\w*", r"dig(ging)?", r"serve receive"],
          "To pass, or bump, make a flat platform by putting one hand inside the other with your thumbs together and "
          "arms straight, get your body behind the ball and bend your knees. Use your legs, not an arm swing, and angle "
          "your platform toward your setter."),
         ([r"block\w*"],
          "To block, stand close to the net with your hands up at shoulder height, watch the hitter rather than the "
          "ball, and jump just after they do. Press your hands over the net, fingers spread and wrists firm, and "
          "angle them down into the court."),
     ]},

    {"id": "rugby",
     "names": ["rugby", "rugby union", "rugby league", "rugby sevens", "all blacks", "six nations", "rugby world cup"],
     "overview": "Rugby is played with an oval ball that players carry, kick or pass backward, never forward, and teams "
                 "score by grounding the ball over the other team's try line. Rugby union has 15 players a side and "
                 "rugby league 13, and the Rugby World Cup is one of the biggest events in sport.",
     "safety": "Rugby has a real injury rate as a full-contact sport, mostly sprains, shoulder injuries and concussions, "
                 "but good coaching in safe tackling, neck and shoulder strength, a mouthguard and strict concussion rules "
                 "lower the risk a lot. Touch and tag rugby give you the game without tackling.",
     "olympic": "Rugby sevens has been an Olympic sport since Rio 2016, with Fiji winning the first two men's golds. "
                 "Fifteen-a-side rugby was played at four early Olympics, last in 1924.",
     "players": "Rugby union has 15 players a side, eight forwards and seven backs, rugby league has 13, and rugby "
                "sevens 7. Union teams can use eight substitutes.",
     "format": "A rugby union or league match is two 40-minute halves with a break of up to 15 minutes, so about 1 hour "
               "40 minutes in all. Sevens halves are just 7 minutes.",
     "scoring": "In rugby union a try, grounding the ball over the try line, is worth 5 points, the conversion kick after "
                "it 2, and a penalty kick or drop goal 3. In rugby league a try is 4, a conversion 2, a penalty 2 and a "
                "drop goal 1.",
     "rules": "You can run with the ball, kick it or pass it, but passes must go backward or sideways. Only the ball "
              "carrier can be tackled, below the shoulders, and after a tackle players contest the ball in a ruck; minor "
              "infringements like a knock-on restart with a scrum.",
     "origin": "Rugby is named after Rugby School in England, where legend says William Webb Ellis picked up the ball "
               "and ran with it during a football game in 1823. The Rugby Football Union was founded in 1871, and the "
               "sport split into union and league in 1895.",
     "popular": "Yes, rugby is very popular in New Zealand, South Africa, Wales, England, Ireland, Scotland, France, "
                "Australia, Argentina, Fiji, Samoa, Tonga and Japan. Rugby union is the national sport of New Zealand "
                "and Wales, and the Rugby World Cup draws hundreds of millions of viewers.",
     "goat": "Richie McCaw, who captained New Zealand's All Blacks to the 2011 and 2015 World Cups, is most often named "
             "the greatest rugby player, along with Dan Carter and the late Jonah Lomu.",
     "records": "South Africa has won the most Rugby World Cups, four (1995, 2007, 2019 and 2023), ahead of New Zealand's "
                "three. New Zealand's Dan Carter scored the most points in Test rugby, 1,598, and Richie McCaw "
                "captained the All Blacks in a record 110 Tests.",
     "teams": "South Africa has won the most Rugby World Cups, four, ahead of New Zealand with three and Australia with "
              "two, and England won in 2003. New Zealand's All Blacks have the best winning record in international "
              "rugby.",
     "events": "The Rugby World Cup, held every four years, is the biggest event, followed by the Six Nations in Europe "
               "each spring, the Rugby Championship in the Southern Hemisphere, and British and Irish Lions tours.",
     "equipment": "Rugby needs little gear: boots with studs, a mouthguard, a rugby shirt and shorts, and long socks. "
                  "Many players add a padded scrum cap and light shoulder padding, both allowed in matches.",
     "beginner": "Join a club's beginner or social sessions, or try touch or tag rugby first to learn passing, running "
                 "lines and the basic rules without contact. Coaches will teach safe tackling before you play full "
                 "contact.",
     "injuries": "Common rugby injuries are concussions, shoulder dislocations, knee and ankle ligament sprains, hamstring "
                 "strains and cuts. Good tackling technique, a mouthguard, neck and shoulder strength work and strict "
                 "return-to-play rules after a head knock are key.",
     "skills": [
         ([r"tackl\w*"],
          "Tackle low and safely: get close, drop your hips, put your cheek to the ball carrier's cheek so your head is "
          "to the side, hit with your shoulder around the thighs, wrap your arms tight and drive with your legs."),
         ([r"pass(ing|es)?", r"spin pass"],
          "Hold the ball in two hands with your fingers spread along the seams, swing it across your body from hip to "
          "hip and follow through toward your target's chest. Pass slightly ahead of a running teammate, and practice "
          "both directions."),
     ]},

    {"id": "cricket",
     "names": ["cricket", "ipl", "test cricket", "t20", "odi", "the ashes", "cricket world cup", "cricketer",
               "cricketers"],
     "not": ["chirp", "chirping", "chirps", "insect", "insects", "bug", "bugs", "lizard", "lizards", "gecko", "geckos",
             "bearded dragon", "reptile", "reptiles", "frog", "frogs", "pest", "pests", "jiminy", "cricket wireless",
             "cricket phone", "cricket in my", "crickets"],
     "overview": "Cricket is a bat-and-ball game between two teams of 11: bowlers deliver the ball at a wicket of three "
                 "stumps, and batters defend it and score runs by running between the wickets or hitting boundaries. "
                 "Formats range from five-day Test matches to three-hour T20 games.",
     "olympic": "Cricket was played at the Olympics only once, in Paris in 1900, but it returns at Los Angeles 2028 in the "
                 "T20 format, for men and women.",
     "controversy": "Cricket's biggest scandals include the 2000 match-fixing affair involving South Africa captain Hansie "
                 "Cronje, Pakistan's 2010 spot-fixing case, and Australia's 2018 ball-tampering scandal with sandpaper.",
     "players": "Each cricket team has 11 players. Two batters from the batting side are on the field at a time, while "
                "the fielding side has a bowler, a wicketkeeper and nine fielders.",
     "format": "Cricket has three main formats: Test matches last up to five days with two innings per team, one-day "
               "internationals give each side 50 overs and take about eight hours, and T20 games give each side 20 "
               "overs and take about three hours. An over is six balls.",
     "scoring": "Batters score runs by running between the wickets after hitting the ball, and a shot that reaches the "
                "boundary scores 4, or 6 if it clears it without bouncing. A batter is out if bowled, caught, LBW (leg "
                "before wicket), run out or stumped, and the side with more runs wins.",
     "rules": "The bowler delivers six-ball overs with a straight arm, trying to hit the stumps or get the batter out, "
              "and the batter defends the wicket and scores runs. Ten wickets, or the overs running out, end an "
              "innings, and then the teams swap.",
     "origin": "Cricket began in southeast England, probably in the 1500s. The first Laws of Cricket were written in "
               "1744, the Marylebone Cricket Club took them over in 1788, and the first Test match, England against "
               "Australia, was played in Melbourne in 1877.",
     "popular": "Yes, cricket is the world's second most-followed sport after soccer, with over 2 billion fans, most of "
                "them in India, Pakistan, Bangladesh and Sri Lanka. It's also big in England, Australia, New Zealand, "
                "South Africa and the Caribbean.",
     "goat": "Sir Don Bradman of Australia is usually named the greatest cricketer: his Test batting average of 99.94 is "
             "far above anyone else's. Sachin Tendulkar, with 100 international centuries, and all-rounder Garfield "
             "Sobers are the other common picks.",
     "records": "Sachin Tendulkar holds the records for most runs in Test cricket (15,921) and in international cricket "
                "overall (34,357), with 100 international centuries. Muttiah Muralitharan took the most Test wickets "
                "(800), and Brian Lara's 400 not out is the highest Test innings.",
     "teams": "Australia has won the most men's Cricket World Cups, six (1987, 1999, 2003, 2007, 2015 and 2023), while "
              "India and the West Indies have won two each.",
     "events": "The biggest events are the ICC Cricket World Cup, a one-day tournament every four years, the T20 World "
               "Cup, the Ashes series between England and Australia, and the Indian Premier League (IPL), the richest "
               "T20 league.",
     "equipment": "To bat you need a willow bat sized to your height, pads, batting gloves, a helmet and an abdominal "
                  "guard, plus a hard leather ball, whites or team clothing and spiked shoes. Wicketkeepers add special "
                  "gloves and pads.",
     "made_of": "Cricket bats are made of willow, usually English willow (the best) or cheaper Kashmir willow, with a "
                "cane handle covered in a rubber grip. The ball has a cork core wound with string inside a stitched "
                "leather case, red for Tests and white or pink for limited-overs and day-night games.",
     "dimensions": "The pitch is 22 yards (20.12 m) between the two wickets, each made of three stumps 28 inches high "
                   "with two bails on top. The field is a large oval, usually 130 to 150 m across, edged by a boundary "
                   "rope.",
     "beginner": "Join a local club's junior or adult beginner sessions, which lend kit, and start with soft-ball or "
                 "tape-ball games to learn batting and bowling actions safely. Practice a straight bat in the nets and "
                 "a smooth bowling action before adding pace or spin.",
     "skills": [
         ([r"bat(ting)?", r"batsman", r"batter"],
          "Stand side-on with your feet shoulder-width apart, head still and eyes level, and pick the bat up straight "
          "behind you. Watch the ball out of the bowler's hand, move your front foot to the pitch of the ball and play "
          "with a straight bat close to your pad."),
         ([r"bowl(ing|er)?", r"spin bowling", r"fast bowling", r"leg spin", r"off spin"],
          "Run in smoothly, turn side-on at the crease, keep your bowling arm straight as it comes over, and release at "
          "the top with a firm wrist behind the ball. Aim for a good length on or just outside off stump; accuracy "
          "wins more wickets than pace."),
     ]},

    {"id": "softball",
     "names": ["softball", "fastpitch", "slowpitch"],
     "overview": "Softball is a cousin of baseball played on a smaller field with a larger ball pitched underhand. Games "
                 "are seven innings, fastpitch is the competitive version played by women and girls in college and the "
                 "Olympics, and slowpitch is a popular recreational league game.",
     "format": "A softball game is seven innings, and each team bats until it makes three outs per inning. Most games "
               "take about 90 minutes to two hours, and many leagues have a time limit or a run rule.",
     "dimensions": "Softball bases are 60 feet apart, and in women's fastpitch the pitcher throws from 43 feet. Outfield "
                   "fences are usually about 200 to 220 feet away, and the ball is 11 or 12 inches around.",
     "origin": "Softball was invented in Chicago in 1887, when George Hancock tied a boxing glove into a ball at a "
               "Thanksgiving Day gathering and players used a broom handle as a bat. It was an Olympic sport from 1996 "
               "to 2008, returned in 2020 and will be played at Los Angeles 2028.",
     "equipment": "You need a softball glove (larger than a baseball glove), a bat sized for your height and weight, a "
                  "batting helmet with a face mask, cleats and a mouthguard. Catchers add a mask, chest protector and "
                  "shin guards.",
     "skills": [
         ([r"pitch(ing|er|es)?", r"windmill"],
          "In a fastpitch windmill, push off the rubber with your pitching-side foot, swing your arm in a full circle "
          "past your ear, and stride toward the plate. Brush your wrist past your hip as you release with a snap. Work "
          "on accuracy first, then speed and spin."),
         ([r"hit(ting)?", r"batting", r"swing\w*"],
          "Get in an athletic stance with your hands near your back shoulder, keep your head still, take a short stride "
          "and rotate your hips before your hands so the bat comes through level. Hit off a tee and from soft toss to "
          "build a quick, short swing."),
     ]},

    {"id": "lacrosse",
     "names": ["lacrosse"],
     "overview": "Lacrosse is played with a long stick that has a net pocket for catching, carrying and throwing a hard "
                 "rubber ball into the other team's goal. Men's field lacrosse is 10 a side with physical contact, while "
                 "women's is 12 a side with less contact, and a six-a-side version will debut at the 2028 Olympics.",
     "origin": "Lacrosse was created by Native American peoples, including the Haudenosaunee (Iroquois), who still call "
               "it the Creator's game, centuries before Europeans arrived. French missionaries named it in the 1600s, "
               "and it is Canada's national summer sport.",
     "popular": "Lacrosse is popular in the US, especially the Northeast and Mid-Atlantic, and in Canada, and it's one of "
                "the fastest-growing high school and college sports in the US. The Premier Lacrosse League is the main "
                "pro league.",
     "equipment": "Field players need a stick, a helmet with a face mask (men's and boys'), gloves, shoulder and arm "
                  "pads, cleats and a mouthguard; women's players wear goggles and a mouthguard. Goalies use a wider "
                  "stick, a chest protector and throat guard.",
     "players": "Men's field lacrosse has 10 players a side (three attackers, three midfielders, three defenders and a "
                "goalie), women's has 12, and box lacrosse, played indoors, has six.",
     "rules": "Players catch, carry and pass the ball with their sticks and may not touch it with their hands, except the "
              "goalie inside the crease. In men's lacrosse each team must keep four players in its defensive half and "
              "three in its attacking half, and body checks are allowed, while women's lacrosse bans them. Fouls send "
              "a player to the penalty box for 30 seconds to 3 minutes.",
     "scoring": "A goal is worth one point when the whole ball crosses the goal line, and the team with the most goals "
                "wins; the Premier Lacrosse League also counts shots from beyond a 15-yard arc as two points.",
     "format": "College and international men's games are four 15-minute quarters, high school games four 12-minute "
               "quarters, and tied games go to sudden-death overtime. With stoppages a game takes about two hours.",
    },

    {"id": "field_hockey",
     "names": ["field hockey"],
     "overview": "Field hockey is played 11 a side on grass or turf with hooked sticks and a hard ball, and only the flat "
                 "side of the stick may touch the ball. Games are four 15-minute quarters, and it's hugely popular in "
                 "India, Pakistan, the Netherlands, Belgium, Australia and Argentina.",
     "equipment": "You need a field hockey stick sized to your height, shin guards, a mouthguard, and turf shoes or "
                  "cleats; goalkeepers wear full padding and a helmet.",
     "players": "Field hockey is 11 a side, ten field players and a goalkeeper, with unlimited rolling substitutions.",
    },

    {"id": "water_polo",
     "names": ["water polo"],
     "overview": "Water polo is played in a deep pool by two teams of seven, six field players and a goalie, who swim, "
                 "pass and shoot a ball into the opponents' goal. Players can't touch the bottom or hold the ball under "
                 "water, and only goalies may use two hands. Games are four 8-minute quarters.",
     "players": "Each water polo team has seven players in the water: six field players and a goalkeeper, with "
                "substitutes rotating in.",
    },
]
