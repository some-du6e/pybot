"""Worries before starting: "I want to start surfing, but I'm not a strong swimmer. Is that okay?",
"I'm scared of falling", "I'm short, can I still be good?", "What position should I try?", "Is it
expensive?", "Do I need to spar?". Each entry extends the sport with the same id (no "names": see
pybot/modules/sports.py) with `fear`, `swim_skill`, `height`, `position_choice`, `cost` or `join_league` cells and
extra skill rows; GENERIC in the module answers fear, swim_skill, height and fitness_level for
sports without a cell."""

_SPAR = [r"spar\w*", r"(get|getting) (hit|punched)", r"(do|will|would) (i|you) (have|need) to (fight|get hit)"]

SPORTS = [
    {"id": "swimming",
     "fear": "Start in the shallow end where you can stand, and take adult beginner lessons: instructors begin with "
             "breathing out underwater, floating and pushing off the wall, then move to deeper water once that feels "
             "easy. Most adults lose the fear within a few lessons.",
     "cost": "Pool entry is often $3 to $10 a visit or $30 to $80 a month, group lessons about $15 to $30 each, and you "
             "only need a swimsuit and goggles."},
    {"id": "skateboarding",
     "fear": "Everyone falls, so learn to fall well: wear a helmet, wrist guards and knee pads, practice on grass or "
             "carpet first, and when you fall, step off or roll instead of catching yourself on straight arms. Start "
             "on flat, smooth ground and add speed slowly."},
    {"id": "climbing",
     "fear": "Start top-roping, where the rope catches you right away, or bouldering low, and practice a few falls on "
             "purpose with an instructor so you trust the gear. The fear of heights usually fades as your technique "
             "and trust in the system grow.",
     "cost": "A gym day pass is usually $20 to $30 and a monthly membership $70 to $100, with shoe and harness rental a "
             "few dollars more. Your own shoes cost $80 to $150, and bouldering is the cheapest start since it needs "
             "only shoes and chalk."},
    {"id": "surfing",
     "fear": "Learn at a gentle beach break with a surf school, staying in waist-deep white water on a big soft-top board "
             "with a leash. Pick small days, surf with others, and learn to fall flat and away from your board.",
     "swim_skill": "You don't need to be a great swimmer to start, since lessons stay in waist-deep water and your "
                   "leashed board floats you. You should be able to swim about 100 meters and float calmly, though, so "
                   "build that in a pool before surfing on your own.",
     "cost": "Group lessons usually cost $50 to $100 with the board and wetsuit included, board rental is about $20 to "
             "$40 a day, and a used beginner foam board runs $150 to $400."},
    {"id": "skiing",
     "fear": "Take lessons on the gentlest beginner slope and learn the snowplow, or pizza, to control your speed and "
             "stop before anything else. Falling at low speed rarely hurts; fall to the side and uphill, and move up "
             "only when you can stop easily."},
    {"id": "snowboarding",
     "fear": "Wear a helmet, wrist guards and padded shorts, take a lesson on a gentle slope, and learn to stop on your "
             "heel edge first. Falling is part of the first few days: tuck your arms in and land on your forearms or "
             "backside, not your hands.",
     "cost": "Lift tickets run from about $50 at small hills to over $200 at big resorts, and rentals add $40 to $60 a "
             "day, so a beginner package with a lesson, rental and a learning-area pass is the best deal."},
    {"id": "figure_skating",
     "fear": "Wear a helmet and gloves, bend your knees and keep your weight slightly forward, and practice falling on "
             "purpose: bend your knees, drop to the side, then get up on one knee. A learn-to-skate class teaches "
             "this in the first lesson.",
     "equipment": "Wear warm layers you can move in, like leggings or track pants and a fleece, thin socks (thick ones "
                  "make skates fit badly) and gloves to protect your hands in a fall; a helmet is smart at first. Rinks "
                  "rent skates, which should fit snugly with your heel locked in."},
    {"id": "baseball",
     "fear": "Being scared of the ball is common: start with softer balls, keep your glove up and your eyes on the ball, "
             "wear a helmet when batting, and learn to turn away from inside pitches. Confidence comes quickly with "
             "lots of easy catches.",
     "position_choice": "Try a few in practice: quick hands and feet suit second base or shortstop, a strong arm third "
                        "base or pitcher, speed center field, and a tall player with sure hands first base. Most youth "
                        "coaches rotate positions, so you'll find what suits you."},
    {"id": "gymnastics",
     "fear": "Coaches build up every skill with mats, spotting and drills, so you only try something like a back "
             "handspring once the steps before it feel easy. Saying when you're scared is normal and helps the coach "
             "slow down.",
     "height": "Being short is an advantage in gymnastics, since a compact body rotates and balances more easily; "
               "Simone Biles is 4 feet 8 inches.",
     "cost": "Recreational classes usually cost $60 to $150 a month, while competitive team training costs far more."},
    {"id": "boxing",
     "fear": "Getting hit is optional at first: beginner and fitness classes work on bags and pads, and sparring comes "
             "later, light and controlled, with headgear, gloves and a mouthguard.",
     "cost": "Boxing gyms usually charge about $50 to $150 a month, with drop-in classes $15 to $25, and you'll need "
             "gloves ($30 to $80) and hand wraps, plus a mouthguard and headgear if you spar.",
     "skills": [
         (_SPAR,
          "No, you don't have to spar: most boxing gyms and fitness classes stick to bag work, pads, skipping and drills, "
          "and sparring is optional, usually after a few months of technique and always with headgear and a "
          "mouthguard."),
     ]},
    {"id": "martial_arts",
     "cost": "Most dojos charge about $80 to $200 a month, often after a free trial class, plus a uniform for $30 to $60 "
             "and belt-test fees in some styles.",
     "skills": [
         (_SPAR,
          "Sparring is usually optional for beginners and comes after you've learned the basics, with gloves, "
          "mouthguards and pads. Styles like tai chi, aikido and many karate classes focus on forms and partner drills "
          "rather than full contact."),
     ]},
    {"id": "basketball",
     "height": "Yes, plenty of short players thrive by being quick and skilled: Muggsy Bogues was 5'3\", Spud Webb won a "
               "dunk contest at 5'7\", and Chris Paul is about 6 feet. Ball handling, shooting, passing and defense "
               "suit guards, and they're what make you good at any height.",
     "position_choice": "Guards are usually the best ball-handlers and shooters, forwards versatile scorers and "
                        "rebounders, and centers the tallest players near the basket. As a beginner, learn guard skills "
                        "like dribbling and passing, since every position needs them."},
    {"id": "volleyball",
     "height": "Yes: shorter players make great liberos and setters, where passing, quick feet and court sense matter "
               "more than height, and a good vertical jump helps at any size.",
     "position_choice": "Tall players with a good jump often play middle blocker or outside hitter, quick, sure passers "
                        "suit libero, and players with soft hands and good decisions make setters. Learn passing and "
                        "serving first, since every position needs them."},
    {"id": "soccer",
     "height": "Height matters little in soccer: Lionel Messi is 5'7\", and speed, balance and close control often favor "
               "smaller players; only goalkeepers and center backs tend to be tall.",
     "position_choice": "Try a few: fast players often suit the wings, fit all-rounders central midfield, good tacklers "
                        "and talkers defense, and natural finishers up front. If you're unsure, start in defense or "
                        "midfield, where you learn the whole game.",
     "join_league": "For kids, AYSO and US Youth Soccer clubs run recreational leagues by age, with travel and club teams "
                    "for more serious players, and your city's parks department often has a cheaper rec league. Adults "
                    "can find coed rec, small-sided and indoor leagues through local clubs or Meetup.",
     "cost": "Soccer is one of the cheapest sports: a ball, shin guards and cleats cost under $100, and adult rec "
             "leagues usually charge $50 to $150 a season."},
    {"id": "tennis",
     "height": "Height helps the serve, but footwork, consistency and tactics matter more, and many top players are "
               "average size; Diego Schwartzman reached the top 10 at 5'7\".",
     "cost": "Public courts are often free or a few dollars an hour, a beginner racket costs $50 to $150, and group "
             "lessons run about $20 to $40 each; club memberships cost much more."},
    {"id": "american_football",
     "height": "Smaller players succeed as running backs, receivers and defensive backs, where speed and agility count "
               "most; Barry Sanders was 5'8\".",
     "position_choice": "Big, strong players usually play the lines, fast ones receiver, running back or defensive back, "
                        "and quick decision-makers with a strong arm quarterback. Most youth coaches try you in a few "
                        "spots."},
    {"id": "hockey",
     "height": "Smaller skaters do well on speed and skill: Martin St. Louis was 5'8\" and won an MVP, and today's game "
               "rewards skating more than size.",
     "position_choice": "Beginners often start at forward, center or wing, to learn skating and puck handling; strong "
                        "backward skaters and good passers suit defense, and goalie is a specialist role with extra gear "
                        "and coaching."},
    {"id": "rowing",
     "swim_skill": "Clubs usually ask you to swim about 50 to 100 meters in light clothes and tread water, since boats "
                   "can tip, so take a few swimming lessons first."},
    {"id": "triathlon",
     "swim_skill": "The swim is the hardest leg for most beginners: pick a sprint race with a pool swim, take a few "
                   "lessons on freestyle breathing, and know that you may switch to breaststroke or rest on a lane rope "
                   "or a safety kayak."},
    {"id": "bowling",
     "join_league": "Bowling leagues usually meet once a week for a season of 10 to 35 weeks, with teams of three to five "
                    "and handicaps so mixed levels compete fairly. Ask your local alley about beginner, social or short "
                    "summer leagues, which welcome new bowlers.",
     "cost": "A game usually costs about $4 to $8 a person plus $3 to $6 for shoe rental, and many alleys have cheaper "
             "hourly lane rates or weekday deals."},
    {"id": "cycling",
     "cost": "A decent new hybrid or entry-level road bike costs about $500 to $1,000, a good used one less, and you'll "
             "need a helmet and lights; after that, cycling costs very little."},
    {"id": "pickleball",
     "cost": "Pickleball is cheap to start: a paddle costs $20 to $100, balls a few dollars, and many parks have free "
             "courts."},
    {"id": "fencing",
     "cost": "Beginner courses usually cost $100 to $250 for six to ten classes with gear included, and club membership "
             "after that is about $50 to $150 a month."},
    {"id": "marathon",
     "cost": "Running costs little beyond good shoes, about $100 to $150 every 300 to 500 miles, and race entries range "
             "from about $25 for a local 5K to $200 or more for a big-city marathon."},
]
