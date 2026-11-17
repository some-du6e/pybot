"""More team and outdoor activities: handball, netball, ultimate, dodgeball, kickball, polo, Gaelic
football, hurling, Australian rules, horse riding, mountain biking, BMX, roller skating, parkour,
trampolining, pool and disc golf. Format in pybot/modules/sports.py; how to add a row in
docs/activities.md."""

_SKATE_START = ("Start on a smooth, flat surface like a rink or an empty tennis court, in a helmet and wrist, knee "
                "and elbow pads. Bend your knees, take small duck-walk steps with your toes turned out before you "
                "glide, keep your weight over your feet and learn to fall forward onto your knee pads.")

_RIDE_START = ("Book lessons at a riding school with qualified instructors and calm school horses: you'll learn to "
               "mount, balance, steer and stop at a walk before trotting. Most schools lend helmets, and a weekly "
               "lesson gets most beginners trotting confidently within a couple of months.")

_MTB_START = ("Start on easy, well-marked trails rated green at a trail center or bike park, on a rented or demo "
              "mountain bike. Keep your pedals level and stand up a little on descents, look ahead instead of at your "
              "front wheel, and brake before corners rather than in them. A skills clinic speeds things up a lot.")

SPORTS = [
    {"id": "handball",
     "names": ["handball", "team handball", "handball team", "handball player", "handball players", "handball match"],
     # In soccer a handball is a foul: "What counts as a handball?"
     "not": ["soccer", "football", "world cup", "premier league", "var", "fifa", "offside", "penalty kick", "foul"],
     "rules": "Handball is a fast indoor team sport: two teams of seven, six court players and a goalkeeper, pass and "
              "bounce the ball by hand and try to throw it into the other team's goal. You may take three steps or "
              "hold the ball for three seconds, and only the goalkeeper may enter the 6-meter goal area.",
     "players": "A handball team has seven players on court, six outfield players and a goalkeeper, and substitutes "
                "can come on at any time without stopping play, from a squad of up to 14 to 16 players.",
     "positions": "Handball has a goalkeeper and six court players: two wings on the sidelines, two backs (left and "
                  "right) and a center back who runs the attack, and a pivot who works among the defenders at the "
                  "6-meter line. On defense, most teams line up flat along their own 6-meter line.",
     "popular": "Yes, handball is hugely popular in Europe, especially in Germany, France, Denmark, Spain, Norway and "
                "the Balkans, where top leagues fill big arenas, and it has been an Olympic sport since 1972 for men "
                "and 1976 for women. It's much less known in the US.",
     "scoring": "Each goal is worth one point, thrown past the goalkeeper from outside the 6-meter area, and pro "
                "matches often end with 25 to 35 goals per team. A foul that stops a clear scoring chance earns a "
                "7-meter penalty throw.",
     "format": "A handball match is two 30-minute halves with a break of 10 to 15 minutes, and the clock stops for "
               "timeouts. Knockout games that end level go to two 5-minute periods of extra time and then a penalty "
               "shootout.",
     "origin": "Modern handball was developed in Denmark, Germany and Sweden around 1900, and the Dane Holger Nielsen "
               "wrote early rules in 1898. An outdoor eleven-a-side version was played at the 1936 Olympics, and the "
               "indoor seven-a-side game joined in 1972.",
     "famous": "Famous handball players include France's Nikola Karabatić, often called the greatest ever, Denmark's "
               "Mikkel Hansen, Croatia's Ivano Balić and Norway's Sander Sagosen. France and Denmark have dominated "
               "the men's game, and Norway the women's.",
     },

    {"id": "netball",
     "names": ["netball", "netball team", "netball player", "netball players", "netball club", "netball match"],
     "rules": "Netball is played seven a side on a court divided into thirds. You can't run or dribble with the "
              "ball: you must pass within three seconds and may pivot on one foot, and each position, like Goal "
              "Shooter or Wing Defence, may go only in certain thirds. Only the Goal Shooter and Goal Attack can "
              "score, from inside the shooting circle.",
     "players": "A netball team has seven players on court: Goal Shooter, Goal Attack, Wing Attack, Centre, Wing "
                "Defence, Goal Defence and Goal Keeper, each allowed only in certain areas, plus up to five "
                "substitutes.",
     "positions": "Netball has seven positions: Goal Shooter and Goal Attack score, Wing Attack and Centre feed the "
                  "ball forward, and Wing Defence, Goal Defence and Goal Keeper defend. Each wears a bib with its "
                  "initials, like GS or WD, and may only play in certain thirds of the court.",
     "popular": "Netball is most popular in Commonwealth countries, especially Australia, New Zealand, England, "
                "Jamaica and South Africa, and it's one of the most played women's team sports in the world, with "
                "about 20 million players. Australia has won the most World Cups.",
     "scoring": "A goal is worth one point and only the Goal Shooter or Goal Attack can score it, from inside the "
                "shooting circle, through a ring 3.05 m (10 feet) high with no backboard. After each goal, play "
                "restarts with a centre pass, taken by the two teams in turn.",
     "format": "A netball match is four 15-minute quarters, with short breaks between quarters and a longer one at "
               "halftime, so a game lasts about an hour.",
     "origin": "Netball grew out of an early version of women's basketball brought to England in the 1890s, with "
               "rules adapted for the small courts and long skirts of the time. The first international was played "
               "in 1938 and the first World Cup in 1963.",
     },

    {"id": "ultimate",
     "names": ["ultimate frisbee", "ultimate frisbee team", "playing ultimate", "play ultimate", "ultimate league",
               "ultimate disc"],
     "rules": "Ultimate is played seven a side with a flying disc on a field with end zones. You can't run with the "
              "disc: you pass it within ten seconds, and a team scores by catching a pass in the end zone. A dropped "
              "or intercepted pass turns it over, and players call their own fouls under the Spirit of the Game.",
     "scoring": "A team scores one point by catching a pass in the end zone it's attacking, and games are usually "
                "played to 15 points, with time caps at tournaments. After each point, the scoring team throws off, "
                "called the pull, to the other team.",
     "beginner": "Find a pickup game or a beginner league through your local ultimate organization, like USA "
                 "Ultimate's club finder; most welcome newcomers and teach you as you play. Learn the backhand throw "
                 "first, then the forehand (flick), wear cleats and bring a light and a dark shirt.",
     "equipment": "You need a 175-gram ultimate disc, like the Discraft UltraStar, cleats for grass, and a light and a "
                  "dark shirt so teams can tell each other apart. That's about it, which makes ultimate one of the "
                  "cheapest team sports.",
     "origin": "Ultimate was invented in 1968 by students at Columbia High School in Maplewood, New Jersey, and spread "
               "through US colleges in the 1970s. It's now played in more than 80 countries and is recognized by the "
               "International Olympic Committee.",
     },

    {"id": "dodgeball",
     "names": ["dodgeball", "dodge ball", "dodgeball team", "dodgeball league", "dodgeball game"],
     "rules": "Two teams on either side of a center line throw soft balls at each other: a player hit below the "
              "shoulders is out, and if someone catches your throw, you're out and one of their players comes back "
              "in. You can't cross the center line, and the team that gets everyone on the other side out wins.",
     "safety": "Dodgeball is safe with foam or soft rubber balls, no head shots and teams matched by age and size. "
               "Many schools use rules that let out players return quickly, so nobody sits out for long.",
     },

    {"id": "kickball",
     "names": ["kickball", "kick ball", "kickball league", "kickball team", "kickball game"],
     "rules": "Kickball is played like baseball, but the pitcher rolls a big rubber ball and the kicker kicks it. "
              "Runners round four bases, and you're out on three strikes, a caught fly ball, a force out or being "
              "hit by the ball below the shoulders; teams switch after three outs, and most games are six innings.",
     },

    {"id": "polo",
     "names": ["polo match", "polo matches", "polo player", "polo players", "polo pony", "polo ponies", "horse polo",
               "playing polo", "play polo", "polo club", "polo season", "polo team", "polo lessons"],
     "weak": ["polo"],
     "cues": ["horse", "horses", "pony", "ponies", "mallet", "mallets", "chukka", "chukkas", "chukker", "chukkers",
              "riders", "riding"],
     "not": ["polo shirt", "polo shirts", "water polo", "ralph lauren", "polo neck", "vw polo", "volkswagen polo",
             "marco polo", "canoe polo"],
     "rules": "In polo, two teams of four riders use long-handled mallets to hit a small ball into the other team's "
              "goal. A match has four to eight periods of about seven minutes called chukkas, riders change ponies "
              "between them, and teams switch ends after every goal. The key safety rule is the line of the ball, "
              "which you may not cross in front of a rider following it.",
     "origin": "Polo is one of the oldest team sports, played in Persia more than 2,000 years ago and later across "
               "Asia. British officers learned it in Manipur, India, in the mid-1800s and spread it to England, the "
               "US and Argentina, which is now the powerhouse.",
     "popular": "Polo is most popular in Argentina, home of the best players and the Argentine Open, and in England, "
                "the US (especially Wellington, Florida), India and the UAE. It's a niche sport, but big matches draw "
                "crowds during their summer social seasons.",
     "cost": "Polo is famously expensive because each player needs several ponies for a match, plus stabling, grooms "
             "and transport, which often runs to tens of thousands of dollars a year. Lessons or arena polo at a "
             "club, which provides the horses, are a much cheaper way to try it.",
     },

    {"id": "gaelic_football",
     "names": ["gaelic football", "gaelic games", "gaa", "gaelic football match", "gaelic footballer"],
     "overview": "Gaelic football is Ireland's most popular sport, a mix of soccer and rugby played 15 a side with a "
                 "round ball that you can kick or hand-pass. A ball over the crossbar scores a point and into the net a "
                 "goal worth three, and the All-Ireland final at Croke Park is the biggest game of the year.",
     "rules": "Gaelic football is played 15 a side with a round ball that you can kick or hand-pass, bouncing it or "
              "toe-tapping it back into your hands every four steps. A ball over the crossbar between the posts is a "
              "point and one into the net is a goal worth three, and the All-Ireland final at Croke Park is the year's "
              "biggest game.",
     "scoring": "A ball kicked or fisted over the crossbar between the posts scores a point, and one under the bar "
                "into the net is a goal worth three; since 2025, kicks over the bar from outside the 40-meter arc "
                "score two. Scores are written as goals and points, so 2-14 means 20 points.",
     "popular": "Gaelic football is Ireland's most popular sport by attendance and players, run by the amateur Gaelic "
                "Athletic Association, which has a club in nearly every parish. Kerry and Dublin are the most "
                "successful counties, and GAA clubs exist worldwide wherever Irish emigrants settled.",
     "origin": "Gaelic football's rules were written in the 1880s after the Gaelic Athletic Association was founded in "
               "Thurles in 1884 to promote Irish sports, though similar games go back centuries. The players are "
               "amateurs who play for their home county.",
     },

    {"id": "hurling",
     "names": ["hurling", "hurler", "hurlers", "camogie", "sliotar", "hurling match", "hurley stick"],
     "not": ["hurling insults", "hurling abuse", "hurling accusations", "hurling rocks", "hurling stones"],
     "overview": "Hurling is an ancient Irish field sport, often called the fastest game on grass: 15 players a side use "
                 "a wooden stick called a hurley to hit, carry and balance a small leather ball, the sliotar. Over the "
                 "bar scores a point and into the net a goal worth three, and camogie is the women's game.",
     "rules": "Hurling is played 15 a side with a hurley stick and a small ball, the sliotar, which you can hit along "
              "the ground or in the air, catch, or carry on the stick for as long as you like, but in your hand for "
              "only four steps. Over the crossbar is a point and into the net a goal worth three.",
     "origin": "Hurling is one of the world's oldest field games, played in Ireland for at least 3,000 years and part "
               "of early Irish legends like those of Cú Chulainn. The GAA standardized its rules in 1884, and "
               "Kilkenny and Cork are the most successful counties.",
     },

    {"id": "australian_rules",
     "names": ["australian rules football", "australian rules", "aussie rules", "aussie rules football", "afl",
               "australian football", "afl grand final"],
     "not": ["afl cio"],
     "rules": "Australian rules is played 18 a side on an oval field with an oval ball. You move the ball by kicking "
              "it or handballing it off one fist, must bounce it every 15 meters when running, and a clean catch of a "
              "kick that travels 15 meters, called a mark, earns a free kick. There's no offside, and tackling is "
              "allowed.",
     "scoring": "Kicking the ball between the two tall middle posts scores a goal, worth 6 points; if it passes between "
                "a middle post and a shorter outer post, or is touched on the way, it's a behind, worth 1. Scores are "
                "written like 12.8 (80): 12 goals and 8 behinds make 80 points.",
     "popular": "Australian rules is the most-watched sport in Australia, especially in Victoria, South Australia and "
                "Western Australia, and the AFL Grand Final at the Melbourne Cricket Ground draws about 100,000 fans. "
                "It's rarely played elsewhere, though the women's league, AFLW, has grown fast.",
     "format": "An AFL match is four 20-minute quarters, but the clock stops whenever the ball is dead, so each quarter "
               "runs about 30 minutes and a game takes close to three hours with breaks.",
     },

    {"id": "horse_riding",
     "names": ["horse riding", "horseback riding", "riding lessons", "riding lesson", "horse riding lessons",
               "horseback riding lessons", "equestrian", "equestrian sport", "equestrian sports", "dressage",
               "show jumping", "eventing", "horse rider", "horse riders", "learn to ride a horse", "ride a horse",
               "riding a horse", "riding horses", "ride horses", "riding school", "riding stable"],
     "beginner": _RIDE_START,
     "first_time": _RIDE_START,
     "wear": "Wear a properly fitted riding helmet (schools lend them), long, snug trousers or jodhpurs that won't rub, "
             "and boots with a small heel so your foot can't slip through the stirrup; sneakers aren't safe. Add "
             "gloves for grip, and skip loose scarves and jewelry.",
     "cost": "Riding lessons usually cost about $40 to $100 an hour, depending on group or private, and they're the "
             "cheapest way to ride. Owning a horse is the big expense: board, feed, farrier and vet bills often run "
             "$5,000 to $10,000 or more a year, and leasing is a middle ground.",
     "safety": "Riding has real risks, mostly from falls, so always wear a certified helmet and proper boots, learn on "
               "calm school horses with an instructor, and approach a horse from the side where it can see you. Never "
               "walk directly behind a horse, and wear a body protector for jumping.",
     "benefits": "Horse riding works your core, legs and back for balance and posture, improves coordination, and an "
                 "hour burns about 200 to 400 calories, more at a trot. Being around horses is calming too, which is "
                 "why therapeutic riding programs are popular.",
     "age": "Most riding schools start children at about 5 to 7 in short lessons on ponies. Adults can start at any "
            "age, and plenty of people take up riding in their 40s, 50s and later.",
     "olympic": "Equestrian sport has been at every Olympics since 1912 in three disciplines, dressage, show jumping "
                "and eventing, and it's one of the few Olympic sports where men and women compete against each other.",
     },

    {"id": "mountain_biking",
     "names": ["mountain biking", "mountain bike", "mountain bikes", "mountain biker", "mountain bikers", "mtb",
               "downhill mountain biking", "singletrack", "bike park", "bike parks"],
     "beginner": _MTB_START,
     "first_time": _MTB_START,
     "skills": [
         ([r"(kind|type|sort) of (mountain )?bike", r"(which|what) (mountain )?bike", r"hardtail", r"full suspension"],
          "For most trails a hardtail, with front suspension only and 29 or 27.5-inch wheels, is the best first bike, "
          "from about $600 to $1,500; full suspension is comfier on rough, rocky trails but costs more. Rent or demo "
          "both at a trail center before you buy, and add a helmet, gloves and glasses."),
     ],
     "equipment": "For most trails a hardtail, with front suspension only and 29 or 27.5-inch wheels, is the best first "
                  "bike, from about $600 to $1,500; full suspension is comfier on rough trails but costs more. Add a "
                  "helmet, gloves and glasses, and many riders wear knee pads and a hydration pack.",
     "safety": "Mountain biking is safe if you ride within your skills: always wear a helmet, choose trails rated for "
               "your level, check your brakes and tire pressure before you go, and ride with a friend or tell someone "
               "your route. Walk tricky sections until you've built the skills.",
     },

    {"id": "bmx",
     "names": ["bmx", "bmx bike", "bmx bikes", "bmx racing", "bmx freestyle", "bmx track", "bmx tracks", "bmx rider"],
     "safety": "BMX is safe enough with the right gear and a gradual start: a certified helmet (full-face for racing), "
               "gloves, long pants and sleeves, and knee and elbow pads. Kids should start with a local BMX track's "
               "beginner sessions, where coaches teach control before jumps.",
     "beginner": "The best start is a local BMX track, since many run free or cheap beginner days with loaner bikes and "
                 "helmets. Learn to pump the rollers and to corner before you try jumps, and race in your own age and "
                 "skill class.",
     "olympic": "BMX racing joined the Olympics in 2008 and BMX freestyle at Tokyo 2020. Races are sprints of about 40 "
                "seconds over jumps and banked turns, while freestyle riders are scored on tricks in a park.",
     },

    {"id": "roller_skating",
     "names": ["roller skating", "roller skate", "roller skates", "roller skater", "roller skaters", "rollerblading",
               "rollerblade", "rollerblades", "inline skating", "inline skates", "roller rink", "quad skates"],
     "beginner": _SKATE_START,
     "first_time": _SKATE_START,
     "equipment": "Quad skates, with two pairs of wheels side by side, are the most stable for beginners, while inline "
                  "skates are faster outdoors; pick softer wheels (78A to 85A) for outdoor surfaces and harder ones for "
                  "rinks. Add a helmet and wrist guards, which prevent the most common injury, plus knee and elbow pads.",
     "benefits": "Roller skating is a fun, low-impact cardio workout that burns about 300 to 600 calories an hour and "
                 "strengthens your legs, glutes and core while improving balance. It's gentler on your joints than "
                 "running.",
     },

    {"id": "parkour",
     "names": ["parkour", "free running", "freerunning", "traceur", "traceurs"],
     "overview": "Parkour is moving through a space as efficiently as possible by running, jumping, vaulting, climbing "
                 "and rolling over obstacles like walls and rails. It began in France in the late 1980s and 90s with "
                 "David Belle and the Yamakasi group, and free running adds flips and style.",
     "beginner": "Find a parkour gym or a class with a qualified coach, who'll teach landings and rolls first. Build "
                 "strength with squats, push-ups and pull-ups, practice precision jumps and vaults low to the ground, "
                 "and progress slowly rather than trying big jumps early.",
     "safety": "Parkour is safe enough when you progress gradually with a coach: most injuries come from trying big jumps "
               "too soon. Learn to land softly and roll, check that surfaces are dry and solid, stay low until your "
               "technique is good, and respect private property.",
     },

    {"id": "trampolining",
     "names": ["trampolining", "trampoline", "trampolines", "trampoline park", "trampoline parks",
               "trampoline gymnastics", "rebounder", "rebounding"],
     "benefits": "Yes, trampolining is a fun, low-impact workout: bouncing raises your heart rate, works your legs, "
                 "glutes and core, and improves balance and coordination, while being easier on your joints than "
                 "running. A mini-trampoline, or rebounder, is popular for cardio at home.",
     "safety": "Most trampoline injuries happen when several people bounce at once, so allow one jumper at a time, use "
               "a safety net and padded springs, and skip flips without coaching. Pediatricians advise against home "
               "trampolines for young children, and under-6s are most at risk.",
     "olympic": "Trampoline gymnastics has been an Olympic sport since Sydney 2000, with men's and women's individual "
                "events in which athletes perform ten-skill routines of twists and somersaults.",
     },

    {"id": "pool",
     "names": ["billiards", "pool table", "pool tables", "pool cue", "pool cues", "play pool", "playing pool",
               "game of pool", "8 ball", "eight ball", "9 ball", "nine ball", "pool player", "pool players",
               "pool hall", "cue sports"],
     "weak": ["pool"],
     "cues": ["cue", "cues", "billiards", "chalk"],
     "not": ["swimming pool", "pool party", "car pool", "carpool", "pool cleaning", "pool water", "pool chlorine",
             "magic 8 ball", "magic eight ball"],
     "rules": "In eight-ball, one player takes the solids (1 to 7) and the other the stripes (9 to 15), set by the first "
              "ball legally pocketed after the break. You keep shooting while you pot your own balls, and once your "
              "group is cleared you win by sinking the 8 in a pocket you call; potting the 8 early or scratching on "
              "it loses the game.",
     "beginner": "Use a solid bridge hand, a relaxed grip toward the back of the cue and a level, straight stroke that "
                 "follows through, keeping your head still and low. Practice straight-in shots and stopping the cue "
                 "ball, aim at the contact point rather than the whole ball, and play slower, controlled shots.",
     "equipment": "Pool halls and bars have house cues, but your own cue, about 57 to 58 inches and 18 to 21 oz, plays "
                  "more consistently and starts around $100. Add chalk, and for a home table allow room for the cue on "
                  "every side: about 13 by 16 feet for a 7-foot table.",
     },

    {"id": "disc_golf",
     "names": ["disc golf", "frisbee golf", "disc golfer", "disc golfers", "disc golf course", "disc golf courses",
               "disc golf discs", "frolf"],
     "skills": [
         ([r"discs?", r"drivers?", r"putters?"],
          "Start with two or three discs, a putter, a midrange and a fairway driver, which are easier to control than "
          "distance drivers, ideally lightweight at 150 to 170 g. Beginner sets from Innova, Discraft or Dynamic Discs "
          "cost about $25 to $40, and most courses are free to play."),
     ],
     "equipment": "Start with two or three discs, a putter, a midrange and a fairway driver, which are easier to control "
                  "than distance drivers, ideally lightweight at 150 to 170 g. Beginner sets from Innova, Discraft or "
                  "Dynamic Discs cost about $25 to $40, and most courses are free to play.",
     "rules": "Disc golf works like golf: you throw from a tee pad, then from where your disc lands, counting every "
              "throw until it drops into the chain basket. The lowest total over 9 or 18 holes wins, and most holes "
              "are par 3.",
     "beginner": "Find a free local course on the UDisc app, bring a putter and a midrange, and focus on smooth, "
                 "controlled backhand throws rather than distance. Play with a friend or a league's beginner day, and "
                 "watch where your disc lands so you don't lose it in the rough.",
     },
]
