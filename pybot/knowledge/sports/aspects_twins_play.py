"""Asks about playing a sport on aspects the sport x aspect cells answer with the wrong thing: why
the pros swing wood, what size bat a kid needs, what a double dribble is, a foul against a
violation, why rugby has no helmets, a swimmer's sore knees, a first flat tire, a parent yelling
from the sideline.

The cells (modules/sports.py) score 0.80 to 0.84 for any ask that names the sport, so each entry
here names the thing and the trouble in two `also` groups and carries a weight that lifts it just
past them, while its `not` list keeps it off the other senses (animal bats, butterflies in the
stomach, car tires).
"""

_KIDS = ["kid", "kids", "kid's", "son", "son's", "daughter", "daughter's", "child", "children", "boy", "girl",
         "youth", "year old", "years old", "little league", "tee ball", "t ball", "coach pitch", "8u", "10u", "12u"]
_SWIM = ["swim", "swims", "swimming", "swimmer", "swimmers", "pool", "laps", "lap swimming", "aqua jogging",
         "water aerobics"]
_BIKE = ["bike", "bikes", "biking", "bicycle", "bicycles", "cycling", "cycle", "cyclist", "cyclists",
         "road bike", "road bikes", "mountain bike", "mountain bikes", "gravel bike", "ride", "riding", "rides"]
# Bats the animal, and the eyelash sense of "bat", are never about baseball.
_NOT_ANIMAL_BAT = ["bat house*", "vampire*", "fruit bat*", "echolocat*", "cave", "caves", "wingspan", "rabies",
                   "attic", "wing", "wings", "nocturnal", "mammal*", "eyelash*", "bat an eye", "cricket"]

ENTRIES = [
    {"id": "sports.baseball.pros_use_wood",
     "any": ["metal bat*", "aluminum bat*", "aluminium bat*", "composite bat*", "wood bat*", "wooden bat*", "metal",
             "aluminum", "aluminium", "wood", "wooden"],
     "also": [["pro", "pros", "professional", "professionals", "mlb", "major league", "major leagues",
               "major leaguer", "major leaguers", "big league", "big leagues", "big leaguers", "the majors"],
              ["bat", "bats", "baseball", "swing", "hitter", "hitters", "batter", "batters", "players"]],
     "not": _NOT_ANIMAL_BAT,
     "weight": 0.15,  # a baseball cell (0.80) answers the sport, not why the pros may not use metal
     "answers": ["Major League Baseball allows only solid wood bats, mostly maple, ash or birch. Aluminum and "
                 "composite bats send the ball off noticeably faster, which would put pitchers and infielders in "
                 "real danger and rewrite the record books, so metal stays in youth, high school and college ball, "
                 "where BBCOR rules keep those bats close to wood."]},

    {"id": "sports.baseball.bat_size_kids",
     "any": ["bat", "bats"],
     "also": [["size", "sizes", "sizing", "how long", "length", "how heavy", "weight", "weigh", "ounce", "ounces",
               "inch", "inches", "drop", "too heavy", "too long", "too big", "too short"],
              _KIDS],
     "not": _NOT_ANIMAL_BAT,
     "weight": 0.15,
     "answers": ["Go by height and strength: most 7- and 8-year-olds swing a 26- to 28-inch bat, 9- and 10-year-olds "
                 "28 to 30 inches, with a drop of -10 to -12 (length minus ounces) to keep it light. To check, the "
                 "knob should reach their palm when the bat stands beside their leg, and they should hold it straight "
                 "out to the side for 10 seconds without it dipping. Check the league's stamp rule too."],
     "ask": "How old is your player?"},

    {"id": "sports.baseball.maple_ash_birch",
     "any": ["maple", "ash", "birch", "hickory", "bamboo"],
     "also": [["bat", "bats"]],
     "not": _NOT_ANIMAL_BAT + ["syrup", "tree", "trees", "leaf", "leaves", "cigarette*", "fireplace", "volcan*"],
     "weight": 0.2,
     "answers": ["Maple is the hardest and densest wood, so it feels solid and the ball jumps off it, but it tends to "
                 "shatter when it breaks. Ash is lighter and flexes more, giving a forgiving, whippy feel, though it "
                 "flakes along the grain as it wears. Birch sits in between: nearly as hard as maple once broken in, "
                 "with some of ash's give. Most pros swing maple now."]},

    {"id": "sports.baseball.right_field",
     "any": ["right field", "right fielder", "outfield", "outfielder"],
     "also": [["worst", "weakest", "bad", "worse", "punishment", "punished", "demoted", "not good", "least",
               "stuck", "stick", "put", "placed", "why", "bench", "benched"],
              ["baseball", "softball", "little league", "coach", "son", "daughter", "kid", "team", "game", "he",
               "she", "him", "her", "my"]],
     "weight": 0.2,  # baseball.skill (0.82) gives fielding tips, not what the spot says about the player
     "answers": ["In youth baseball, right field often goes to newer players because few young batters pull the ball "
                 "that way, so it sees the least action. It isn't a verdict for good, though: coaches rotate "
                 "positions, and at higher levels right field needs the strongest outfield arm to throw out runners "
                 "at third. Staying ready on every pitch and backing up first base on grounders is how players earn "
                 "a new spot."]},

    {"id": "sports.baseball.lefty_positions",
     "any": ["left handed", "lefty", "lefties", "southpaw", "southpaws"],
     "also": [["position", "positions", "play", "where", "field", "spot"], ["baseball", "softball", "little league"]],
     "weight": 0.1,
     "answers": ["Lefties fit best at pitcher, first base and the outfield. First base suits a left-hander because the "
                 "glove is on the right hand, facing the infield, and left-handed pitchers are always in demand. "
                 "Lefties rarely play catcher, second, shortstop or third, since a throw to first means turning the "
                 "long way round, so those spots go to righties."]},

    {"id": "sports.basketball.double_dribble",
     "any": ["double dribbl*"],
     "also": [["basketball", "hoops", "ref", "refs", "referee", "referees", "whistle", "called", "call", "calls",
               "game", "games", "team", "court", "dribble", "dribbling", "ball"],
              ["what", "why", "mean", "means", "meaning", "rule", "rules", "violation", "explain", "allowed",
               "legal", "illegal", "happen", "happens", "is"]],
     "weight": 0.15,  # basketball.skill (0.82) gives dribbling tips, not the rule
     "answers": ["A double dribble is when a player dribbles with both hands at once, or stops dribbling, by catching "
                 "or holding the ball, and then starts dribbling again. Once you pick up your dribble you have to "
                 "pass or shoot, and if you don't, the ref gives the other team the ball out of bounds."]},

    {"id": "sports.basketball.foul_vs_violation",
     "any": ["foul", "fouls", "violation", "violations"],
     "also": [["foul", "fouls"], ["violation", "violations"],
              ["basketball", "hoops", "ref", "refs", "referee", "nba", "court", "game", "games", "kid", "kids", "son",
               "daughter", "difference"]],
     "weight": 0.1,
     "answers": ["A foul is illegal contact with another player, like pushing, holding or hitting a shooter's arm, "
                 "and it counts against the player: five fouls (six in the NBA) and they're out of the game, and "
                 "team fouls lead to free throws. A violation breaks a ball-handling or time rule, like traveling, a "
                 "double dribble or the shot clock running out, and the other team simply gets the ball."]},

    {"id": "sports.basketball.knee_pain",
     "any": ["knee", "knees"],
     "also": [["hurt", "hurts", "hurting", "pain", "painful", "sore", "ache", "aches", "aching", "achy"],
              ["basketball", "hoops", "pickup", "jumping", "jump", "jumps", "court", "volleyball"]],
     "weight": 0.1,
     "answers": ["Sore knees after basketball usually come from all the jumping and cutting, often patellar "
                 "tendinitis, 'jumper's knee', felt just below the kneecap. Ice for 15 minutes after playing, rest a "
                 "few days, and strengthen your quads, hamstrings and glutes with squats, lunges and bridges; "
                 "cushioned shoes help too. See a doctor if it swells, locks, gives way or still hurts after two "
                 "weeks."]},

    {"id": "sports.basketball.ankle_prevention",
     "any": ["shoe", "shoes", "sneaker", "sneakers", "high top", "high tops", "brace", "braces", "tape", "taping",
             "taped"],
     "also": [["ankle", "ankles"],
              ["prevent", "preventing", "protect", "protects", "protection", "support", "supportive", "avoid",
               "stop", "keep from", "roll", "rolling", "rolled", "sprain", "sprains", "twist", "twisting"],
              ["basketball", "hoops", "court", "pickup", "volleyball"]],
     "weight": 0.2,  # ankle_sprain.treat (0.84) treats a sprain that already happened
     "answers": ["Shoes help a little: pick basketball shoes with a snug heel, a wide, grippy sole and firm side "
                 "support, and replace them once the tread wears smooth (high-tops feel safer, but fit matters "
                 "more). Lace-up ankle braces or tape cut sprains by more than half, and balance drills, like "
                 "standing on one leg on a pillow, strengthen the ankle itself."]},

    {"id": "sports.basketball.free_throw_nerves",
     "any": ["free throw", "free throws", "foul line", "foul shot", "foul shots"],
     "also": [["nervous", "nerves", "anxious", "anxiety", "choke", "choking", "pressure", "calm", "tense", "miss",
               "missing", "clutch", "confidence", "scared", "freeze"]],
     "weight": 0.2,
     "answers": ["Build a routine and use it on every free throw, in practice and in games: the same number of "
                 "dribbles, one slow breath out, eyes on the front of the rim, then shoot. It gives your mind "
                 "something to do besides worry. Practice them when you're tired and with friends trying to distract "
                 "you, and think of one cue, like 'elbow in' or 'hold the follow-through', instead of the score."]},

    {"id": "sports.basketball.freshman_varsity",
     "any": ["varsity", "jv", "junior varsity"],
     "also": [["freshman", "freshmen", "ninth grade", "ninth grader", "9th grade", "9th grader", "first year",
               "sophomore", "sophomores", "make", "making", "made"]],
     "weight": 0.15,
     "answers": ["It happens, but it's rare: most freshmen play on the freshman or JV team, and only a standout who's "
                 "already among the best in the area makes varsity in ninth grade. JV isn't a setback, since it means "
                 "more minutes and more touches. To improve the odds, work on skills and conditioning in the "
                 "offseason and go to the coach's summer camps and open gyms, where coaches first see new players."]},

    {"id": "sports.rugby.no_helmets",
     "any": ["helmet", "helmets", "pads", "padding", "padded", "protective gear", "protection", "headgear",
             "head gear", "scrum cap", "scrum caps"],
     "also": [["rugby"], ["why", "do not", "no", "without", "need", "wear", "wearing", "allowed", "safe"]],
     "not": ["clean*", "wash*", "smell*", "stink*"],
     "weight": 0.15,
     "answers": ["Rugby's laws ban hard helmets and shoulder pads, allowing only soft headgear (scrum caps), a "
                 "mouthguard and thin padding, and that shapes how it's played: without armor, players learn to "
                 "tackle low around the waist with the head to one side, so hits are less like football's. Head "
                 "injuries still happen, which is why concussion checks during games are now strict."]},

    {"id": "sports.tennis.serve_toss",
     "any": ["toss", "tosses", "tossing", "ball toss"],
     "also": [["serve", "serves", "serving", "tennis", "service"],
              ["inconsistent", "consistent", "all over", "wobbly", "too high", "too low", "fix", "better", "improve",
               "how", "tips", "keeps", "wrong", "behind", "in front", "practice", "help", "coach", "right"]],
     "not": ["coin", "salad", "pizza", "toss and turn", "tossing and turning", "bean bag", "cornhole", "throw away",
             "throwing away"],
     "weight": 0.2,  # tennis.skill (0.82) covers the whole serve, not the toss
     "answers": ["Hold the ball in your fingertips, not your palm, and lift it with a straight arm, letting go about "
                 "head height so it rises just above where the racket will meet it. Left alone, it should land about "
                 "a foot in front of you and slightly to your hitting side. Practice the toss by itself, aiming to "
                 "drop it onto a racket lying on the court, and catch any bad toss instead of swinging at it."]},

    {"id": "sports.tennis.wimbledon_grass",
     "any": ["wimbledon"],
     "also": [["grass", "lawn", "turf", "surface", "surfaces"]],
     "weight": 0.1,
     "answers": ["Tennis began on grass: it was invented as 'lawn tennis' in 1870s England, and Wimbledon, first "
                 "played in 1877 at the All England Lawn Tennis and Croquet Club, has kept that tradition. Grass is "
                 "fast, and the ball skids and stays low, which rewards big serves and volleys. It's the only Grand "
                 "Slam still on grass; the US and Australian Opens use hard courts and the French Open red clay."]},

    {"id": "sports.tennis.french_open_clay",
     "any": ["french open", "roland garros", "roland-garros", "clay"],
     "also": [["clay", "red clay", "surface", "surfaces", "dirt"], ["why", "how come", "reason", "played on"]],
     "weight": 0.1,
     "answers": ["The French Open has been on clay since it moved to Roland Garros in 1928, because red clay courts "
                 "were the standard in France and much of Europe: the surface is crushed brick over limestone. Clay "
                 "is the slowest surface, with high bounces and long rallies that reward stamina and topspin, which "
                 "is why Rafael Nadal could win it a record 14 times."]},

    {"id": "sports.figure_skating.olympic_age",
     "any": ["how old", "age", "ages", "minimum age", "age limit", "age rule", "age rules", "too young",
             "old enough"],
     "also": [["skater", "skaters", "skating", "figure skate", "figure skater", "figure skaters", "figure skating"],
              ["olympic", "olympics", "compete", "competing", "senior", "seniors", "worlds", "games"]],
     "weight": 0.15,
     "answers": ["Skaters must turn 17 by July 1 before the season to compete in senior events, including the "
                 "Olympics. The ISU raised the limit from 15 in stages after the Kamila Valieva case at Beijing 2022: "
                 "16 for 2023-24, then 17 from 2024-25, so the 2026 Games were the first under the new rule."]},

    {"id": "sports.swimming.calories_by_stroke",
     "any": ["calorie", "calories", "burn", "burns", "burning", "hardest workout", "best workout", "most exercise"],
     "also": [["stroke", "strokes", "butterfly", "freestyle", "breaststroke", "backstroke", "front crawl"]],
     "weight": 0.1,
     "answers": ["Butterfly burns the most, but it's so tiring that few people can keep it up for long. Fast freestyle "
                 "comes next, then breaststroke and backstroke: an hour of steady laps burns roughly 400 to 700 "
                 "calories, depending on your pace and size. For fitness or weight loss, the stroke you can keep "
                 "going longest, usually freestyle, wins."]},

    {"id": "sports.swimming.butterfly_hard",
     "any": ["butterfly"],
     "also": [["hard", "hardest", "difficult", "tough", "struggle", "struggles", "struggling", "tiring",
               "exhausting", "can not", "cannot", "trouble", "help", "tips", "learn", "learning", "improve",
               "better", "technique"]],
     "not": ["garden*", "butterflies", "caterpillar*", "milkweed", "chrysalis", "cocoon*", "knife", "chair",
             "stitch*", "bandage*", "valve", "pea", "kiss*", "stomach", "nervous", "monarch*", "wings", "bush",
             "effect", "drawing", "draw", "tattoo*"],
     "weight": 0.15,
     "answers": ["Butterfly is hard because both arms recover over the water at once and the whole body has to ripple "
                 "in rhythm, so it takes strength and timing. Most of the power comes from the dolphin kick, two per "
                 "stroke: one as the hands enter and one as they push past the hips. Practice the kick alone with a "
                 "board, then one-arm butterfly, and keep the head low when breathing so the hips stay up."]},

    {"id": "sports.swimming.sore_knees",
     "any": ["knee", "knees", "joint", "joints", "arthritis", "hip", "hips"],
     "also": [_SWIM],
     "not": ["baby", "toddler", "dog", "dogs"],
     "weight": 0.1,
     "answers": ["Yes, swimming is one of the best workouts for sore knees, because the water carries most of your "
                 "weight while your legs still work. Freestyle and backstroke are the gentlest; breaststroke's whip "
                 "kick can twist the knee, so swap in a flutter kick, or try water walking and aqua jogging. Ease in "
                 "with 20 to 30 minutes a few times a week."]},

    {"id": "sports.swimming.beginner_laps",
     "any": ["laps", "lap", "lengths", "how far", "how many", "how long", "distance", "yards", "meters"],
     "also": [["swim", "swimming", "pool"],
              ["beginner", "beginners", "start", "starting", "new", "first", "workout", "good workout", "should i",
               "just started"]],
     "not": ["run", "running", "bike", "dog", "dogs", "calorie*", "baby", "toddler", "lessons", "learn to swim",
             "chlorine", "after eating"],
     "weight": 0.1,
     "answers": ["Start with what you can manage in 20 to 30 minutes: for most beginners that's 10 to 20 lengths of a "
                 "25-meter pool, resting 30 seconds to a minute between them. Add a couple of lengths each week and "
                 "swim three times a week; once you can do 40 lengths (1,000 meters) with only short rests, you have "
                 "a solid workout."]},

    {"id": "sports.swimming.weight_loss",
     "any": ["lose weight", "losing weight", "weight loss", "slim down", "burn fat", "lose fat", "tone up"],
     "also": [["swim", "swimming", "laps"]],
     "weight": 0.15,
     "answers": ["Yes: an hour of steady laps burns roughly 400 to 700 calories, and swimming is easy on the joints, "
                 "so you can do it often. It works best with a modest calorie deficit, since a swim can leave you "
                 "hungry, so plan a protein-rich snack afterward. Aim for 30 to 45 minutes three to five times a "
                 "week, and mix in some faster lengths."]},

    {"id": "sports.swimming.vs_running",
     "any": ["running", "run", "jogging", "jog", "runner"],
     "also": [["swim", "swimming"],
              ["better", "vs", "versus", "compared", "compare", "than", "or running", "or swimming", "which is",
               "healthier"]],
     "not": ["triathlon*", "nose", "pool water"],
     "weight": 0.1,
     "answers": ["Both are excellent cardio, so pick the one you'll stick with. Running burns a bit more per hour and "
                 "strengthens bones because it's weight-bearing, but it's harder on knees and hips. Swimming works "
                 "the whole body, upper body included, with almost no impact, which makes it the better pick if "
                 "you're heavy, injured or older; plenty of people do both."]},

    {"id": "sports.cycling.clipless_pedals",
     "any": ["clip in", "clipless", "clip ins", "cleat", "cleats", "spd"],
     "also": [["pedal", "pedals", "bike", "bikes", "cycling", "ride", "riding", "road bike", "spin", "peloton"]],
     "not": ["soccer", "football", "baseball", "golf", "softball", "lacrosse", "rugby"],
     "weight": 0.1,
     "answers": ["You don't need them to start: flat pedals are fine for casual rides and commuting. Clip-in "
                 "(clipless) pedals lock your shoe to the pedal, so you pull up as well as push, which most riders "
                 "notice on longer, faster rides. If you try them, pick SPD-style cleats with shoes you can walk in, "
                 "set the release tension low and practice unclipping next to a wall, since almost everyone tips "
                 "over once at a stop."]},

    {"id": "sports.cycling.fix_flat",
     "any": ["flat", "flats", "flat tire", "flat tyre", "puncture", "punctured", "punctures", "inner tube",
             "inner tubes"],
     "also": [_BIKE, ["fix", "fixing", "repair", "repairing", "change", "changing", "patch", "patching", "replace",
                      "how do i", "how to", "got", "get"]],
     "not": ["car", "cars", "truck", "trucks", "suv", "van", "motorcycle*", "keep getting", "keeps going",
             "keep going", "keeps getting", "flat feet", "flat foot", "flat route*", "flat road*", "flat terrain",
             "hill*"],
     "weight": 0.05,
     "answers": ["Take the wheel off (open the brake first if it's a rim brake), then use tire levers to pop one side "
                 "of the tire off the rim and pull out the tube. Run your fingers carefully around the inside of the "
                 "tire to find and remove what caused it, like glass or a thorn, then fit a new or patched tube with "
                 "a little air in it, tuck the tire back on and pump it to the pressure printed on the sidewall."]},

    {"id": "sports.cycling.long_ride_clothes",
     "any": ["wear", "wearing", "clothes", "clothing", "outfit", "dress", "padded shorts", "bike shorts",
             "cycling shorts", "jersey"],
     "also": [_BIKE, ["long", "distance", "miles", "hours", "all day", "century", "group ride", "charity ride",
                      "50 mile", "100 mile"]],
     "not": ["work", "office", "commut*", "motorcycle*", "helmet*", "rain", "raining", "winter", "cold", "snow"],
     "weight": 0.15,
     "answers": ["Padded cycling shorts, worn without underwear, matter most on a long ride, plus a close-fitting "
                 "jersey that wicks sweat, with back pockets for snacks, and padded gloves to save your hands. Skip "
                 "cotton, which stays wet and chafes. Bring a light wind jacket, sunglasses and sunscreen, and use "
                 "chamois cream if you'll be in the saddle more than a couple of hours."]},

    {"id": "sports.cycling.criterium",
     "any": ["criterium", "criteriums", "crit race", "crit races", "crits"],
     "weight": 0.2,
     "answers": ["A criterium, or crit, is a short, fast road race on a closed loop, usually under a mile, through "
                 "city streets with tight corners. It runs for a set time, often 30 to 90 minutes plus a few laps, "
                 "and some laps carry 'primes', bonus prizes for whoever crosses first. Crits are great to watch, "
                 "since the riders pass every minute or two, and they're how most amateurs start racing."]},

    {"id": "sports.soccer.warmup_drills",
     "any": ["warm up", "warm ups", "warmup", "warmups", "warming up"],
     "also": [["soccer", "futsal"],
              ["drill", "drills", "team", "players", "practice", "game", "games", "match", "kids", "youth", "u10",
               "u12", "squad", "before"]],
     "weight": 0.15,  # generic.warmup (0.76) is a sport-independent jog and stretch
     "answers": ["Start with five minutes of easy jogging and passing in pairs, then dynamic stretches on the move: "
                 "high knees, butt kicks, lunges, side shuffles and leg swings. Follow with a quick rondo (a circle "
                 "keeping the ball from one or two players in the middle), short sprints and a few shots on goal, "
                 "15 to 20 minutes in all, ending at game speed."]},

    {"id": "sports.youth.sideline_parent",
     "any": ["parent", "parents", "dad", "mom", "father", "mother"],
     "also": [["yell", "yells", "yelling", "scream", "screams", "screaming", "shout", "shouts", "shouting",
               "sideline", "sidelines", "heckle", "heckles", "heckling", "abuse", "abusive", "criticize",
               "criticizes", "coaching from", "berate", "berates"],
              ["coach", "coaching", "team", "game", "games", "ref", "referee", "kids", "players", "league", "soccer",
               "basketball", "baseball", "hockey", "practice"]],
     "not": ["my parents", "at me", "my dad yells", "my mom yells"],
     "weight": 0.1,
     "answers": ["Talk to the parent privately, away from the game: stay calm, say you know they care, and explain "
                 "that kids play better with one voice coaching them, so you need them to cheer, not instruct. Set "
                 "the same rule for everyone at a preseason meeting or in a team email (positive cheering only), and "
                 "if it keeps happening, bring in the league director, who can enforce the code of conduct."]},

    {"id": "sports.youth.shy_kid_team_sport",
     "any": ["shy", "introvert", "introverted", "confidence", "self esteem", "social skills", "make friends",
             "making friends", "timid"],
     "also": [["team sport", "team sports", "sport", "sports", "team", "league", "soccer", "basketball", "baseball",
               "swim team", "martial arts", "karate"],
              ["kid", "kids", "son", "daughter", "child", "children", "boy", "girl", "teen", "she", "he"]],
     "not": ["big game", "free throw*", "tryout*"],
     "weight": 0.1,
     "answers": ["It often helps: a team gives a shy child a ready-made group, a shared goal and lots of small wins, "
                 "which build confidence over a season. Start with a low-pressure rec league or a sport a friend "
                 "already plays, tell the coach your child is shy, and give it a full season. Some shy kids do better "
                 "in swimming or martial arts, where they improve at their own pace alongside others."]},

    {"id": "sports.pickleball.why_popular",
     "any": ["pickleball"],
     "also": [["popular", "growing", "grow", "growth", "fast", "craze", "everyone", "everybody", "trend", "trendy",
               "why", "boom", "hype", "so many"]],
     "weight": 0.1,
     "answers": ["Pickleball is easy to pick up: the court is small, the paddle light and the underhand serve simple, "
                 "so most people are rallying in their first hour, whatever their age or fitness. It's also cheap and "
                 "social, mostly doubles with lots of chat between points, and cities have turned old tennis courts "
                 "into pickleball courts. It's been the fastest-growing US sport for several years running."]},
]
