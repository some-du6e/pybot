"""Running: form, breathing, side stitches, how often and how far, pace, shoes, eating around a
run, warming up and stretching, hot and cold weather, coming back after a break, clubs, hills
and stamina. Injuries are in injuries.py; named races (5K, 10K, half marathon, marathon) are the
sports module's rows in pybot/knowledge/sports/individual_sports.py.

Every entry needs RUN in an `also` group. The senses table blanks "run" in its other senses
(running a business, running late, a running nose) for fitness.* ids, and `not` lists still see
the plain words.
"""

from ._shared import PAIN

RUN = ["run", "runs", "running", "runner", "runners", "jog", "jogs", "jogging", "jogger", "joggers", "go for a run",
       "go running", "couch to 5k", "c25k", "parkrun"]

# Body trouble belongs to injuries.py or a doctor, not to a technique answer.
_HURT = PAIN + ["ache", "aches", "aching", "sore", "shin splint*", "blister*", "knee", "knees", "heel", "achilles"]

ENTRIES = [
    {"id": "fitness.running.form",
     "any": ["running form", "my form", "good form", "proper form", "correct form", "bad form", "right form",
             "technique", "posture", "run properly", "running properly", "run correctly", "running correctly",
             "right way to run", "correct way to run", "proper way to run", "run the right way",
             "stride", "foot strike", "heel strike", "land on my heels", "landing on my heels", "arm swing",
             "cadence", "run efficiently", "running efficiently"],
     "also": [RUN],
     "not": _HURT + ["shoe*", "sneaker*", "trainers", "breath*", "faster", "speed", "swim*", "bike", "cycling",
                     "sign up form", "entry form", "form a"],
     "answers": ["Posture matters most: run tall with your eyes on the path ahead, shoulders low and loose, and a "
                 "slight lean forward from the ankles, not the waist. Take short, quick steps so each foot lands "
                 "under your hips instead of reaching out in front, and swing your arms forward and back, bent at "
                 "about 90 degrees, rather than across your body."]},

    {"id": "fitness.running.breathing",
     "any": ["breath*", "breathe", "winded", "gasping", "panting", "huffing", "inhale", "exhale"],
     "also": [RUN],
     "not": ["asthma", "inhaler", "chest pain", "allerg*", "pollen", "smoke", "smog", "pollution", "covid",
             "stitch", "stitches", "side cramp*", "cramp in my side", "breath away", "bad breath"],
     "answers": ["Breathe through your nose and mouth together, deep into your belly rather than your chest, in a "
                 "steady rhythm such as in for three steps and out for two. If you can't say a short sentence, "
                 "you're running too fast: slowing to a chatty pace, or adding walk breaks, fixes most "
                 "breathlessness, and it gets much easier within a few weeks."]},

    {"id": "fitness.running.side_stitch",
     "any": ["side stitch*", "stitch", "stitches", "cramp in my side", "cramps in my side", "side cramp*",
             "side ache", "pain in my side", "pain in my ribs", "pain under my ribs", "side pain"],
     "also": [RUN + ["exercise", "exercising", "workout", "workouts", "swim", "swimming", "sprint*"]],
     "not": ["sew*", "knit*", "crochet*", "embroider*", "quilt*", "cross stitch", "wound", "cut", "surgery",
             "stitches in", "got stitches", "need stitches", "running stitch"],
     "answers": ["Side stitches usually come from eating or drinking too close to a run, or from quick, shallow "
                 "breathing that irritates your diaphragm. When one hits, slow to a walk, breathe out fully and press "
                 "your fingers into the sore spot until it fades. To prevent them, skip big meals and gulps of water "
                 "in the two hours before, warm up gradually and breathe deeply from your belly."]},

    {"id": "fitness.running.how_often",
     "any": ["how often", "how many times a week", "how many days a week", "how many times per week",
             "how many days per week", "how many runs", "how many days should i", "how many times should i"],
     "also": [RUN],
     "not": _HURT + ["every day", "everyday", "daily", "each day", "lose weight", "weight loss", "shoe*",
                     "sneaker*", "trainers", "replace", "marathon", "5k", "10k", "how many miles",
                     "how many kilometers", "how many km", "how far"],
     "answers": ["Three runs a week on non-consecutive days is the sweet spot for beginners, 20 to 30 minutes each "
                 "at an easy, chatty pace, with rest days or easy cycling or swimming in between. Once that feels "
                 "comfortable for a month, add a fourth run or lengthen one run a week, keeping the weekly "
                 "increase to about 10%."]},

    {"id": "fitness.running.how_far",
     "any": ["how far", "how many miles", "how many kilometers", "how many kilometres", "how many km",
             "how long should i run", "how long should my run*", "how long should a run", "how long should i jog",
             "what distance", "how much should i run", "how much running"],
     "also": [RUN],
     "not": _HURT + ["marathon", "5k", "10k", "lose weight", "weight loss", "shoe*", "sneaker*", "trainers",
                     "replace", "last", "drive", "car", "bike", "away from"],
     "answers": ["Run for time rather than distance at first: 20 to 30 minutes, with walk breaks whenever you need "
                 "them, is plenty for a beginner, which works out to roughly 2 to 3 miles (3 to 5 km). Three runs "
                 "like that make a good first week of 6 to 9 miles; add no more than about 10% a week, and let one "
                 "run each week be a little longer than the others."]},

    {"id": "fitness.running.pace",
     "any": ["pace", "pacing", "how fast should i", "too fast", "too slow", "minutes per mile", "minutes a mile",
             "minute mile", "minutes per km", "minutes per kilometer", "average speed", "what speed"],
     "also": [RUN],
     "not": _HURT + ["faster", "get quicker", "improve my speed", "increase my speed", "speed up",
                     "marathon", "5k", "10k", "heart rate"],
     "answers": ["Most of your running should feel conversational, slow enough to talk in full sentences, which for "
                 "many beginners is about 11 to 14 minutes per mile (7 to 9 minutes per km). Going slower than you "
                 "think builds endurance with fewer injuries; speed comes on its own after a couple of months, and "
                 "then one faster session a week sharpens it."]},

    {"id": "fitness.running.shoes",
     "any": ["running shoe*", "shoes for running", "shoe for running", "running sneaker*", "running trainers",
             "sneakers for running", "trainers for running", "shoes", "shoe", "sneakers", "trainers"],
     "also": [RUN],
     "not": ["wash", "washing", "clean", "cleaning", "smell*", "stink*", "odor", "laces", "lace", "dry", "drying",
             "squeak*", "store them", "stain*", "mud", "muddy", "whiten", "bleach", "repair", "glue", "dye",
             "personal trainer*", "dog", "kids", "toddler", "baby"],
     "answers": ["Choose fit and comfort over looks: about a thumb's width of room past your longest toe, a snug "
                 "heel and cushioning that feels good when you jog a few steps in the store. A running shop can "
                 "watch your stride and suggest neutral or stability shoes; the Brooks Ghost, ASICS Novablast, Hoka "
                 "Clifton and Nike Pegasus are popular all-rounders. Replace them every 300 to 500 miles."]},

    {"id": "fitness.running.eat_before",
     "any": ["eat", "eating", "food", "foods", "snack", "snacks", "breakfast", "meal", "fuel", "fueling",
             "empty stomach", "fasted"],
     "also": [["before a run", "before my run", "before running", "before i run", "before i go running",
               "before a morning run", "before my morning run", "before a jog", "before jogging", "before i jog",
               "pre run", "run on an empty stomach", "running on an empty stomach", "jog on an empty stomach",
               "fasted run*", "fasted cardio"]],
     "not": ["marathon", "race day", "the race", "a race", "5k", "10k", "dog", "dogs", "puppy"],
     "answers": ["If you eat two to three hours before, have a normal carb-based meal like oatmeal, toast with "
                 "peanut butter or rice with eggs. Closer to the run, keep it to a small snack 30 to 60 minutes "
                 "before, such as a banana, toast with honey or a granola bar, and skip heavy, fatty or very "
                 "high-fiber food. For an easy run under an hour, an empty stomach and a glass of water are fine "
                 "too."]},

    {"id": "fitness.running.eat_after",
     "any": ["eat", "eating", "food", "foods", "snack", "snacks", "meal", "refuel", "drink"],
     "also": [["after a run", "after my run", "after running", "after i run", "after a long run",
               "after my long run", "after a jog", "after jogging", "after a morning run", "after my morning run",
               "after my runs", "after runs", "after long runs", "after an evening run", "after my evening run",
               "after i go running", "after i jog", "after my jog", "post run"]],
     "not": ["marathon", "race day", "the race", "a race", "dog", "dogs", "puppy"] + PAIN,
     "answers": ["Within an hour or two, have carbs and protein together to refuel and repair your legs: chocolate "
                 "milk, Greek yogurt with granola and fruit, eggs on toast, a banana with peanut butter, or chicken "
                 "with rice. Drink water too, and a bit more with a pinch of salt or an electrolyte drink after a "
                 "long or very sweaty run."]},

    {"id": "fitness.running.warmup",
     "any": ["warm up", "warmup", "warm ups", "warmups", "warming up", "get warmed up", "loosen up",
             "prepare my body", "dynamic stretch*"],
     "also": [RUN],
     "not": ["marathon", "5k", "10k", "race day", "game", "match", "car", "engine", "lift*", "weights",
             "cool down"],
     "answers": ["Walk briskly or jog very slowly for 5 minutes, then do about 10 each of leg swings (forward and "
                 "back, then side to side), walking lunges, high knees, butt kicks and ankle circles. That takes "
                 "under 10 minutes and gets your muscles warm and your heart rate up; save longer static stretches "
                 "for after the run."]},

    {"id": "fitness.running.stretch",
     "any": ["stretch before or after", "stretching before or after", "stretches before or after",
             "before or after running", "before or after a run", "before or after i run", "before or after my run",
             "should i stretch", "do i need to stretch", "do i stretch", "is it bad to stretch", "should runners stretch",
             "static stretch*"],
     "also": [RUN],
     "not": _HURT + ["dog", "dogs", "cat", "cats"],
     "answers": ["Do both, in different ways: before a run, warm up with 5 minutes of easy jogging and dynamic moves "
                 "like leg swings, walking lunges and high knees. Save static stretches for afterwards, when your "
                 "muscles are warm, holding each for 20 to 30 seconds: calves, hamstrings, quads, hip flexors and "
                 "glutes."]},

    {"id": "fitness.running.heat",
     "any": ["heat", "hot weather", "hot day*", "when it is hot", "it is hot", "so hot", "too hot", "summer heat",
             "in the summer", "in summer", "summer running", "summer runs", "humid*", "heatwave", "heat wave",
             "high temperatures"],
     "also": [RUN],
     "not": ["heater", "heating", "heat rash", "hot water", "hot tub", "hot shower", "car", "engine", "laptop",
             "phone", "camp", "dog", "dogs", "puppy"],
     "answers": ["Run early in the morning or after sunset, slow down by 30 to 60 seconds per mile, and drink water "
                 "before you head out; on runs over 45 minutes, carry water or an electrolyte drink. Wear light, "
                 "loose, sweat-wicking clothes, a cap and sunscreen, and stop in the shade if you feel dizzy, sick "
                 "or get chills."]},

    {"id": "fitness.running.cold",
     "any": ["cold weather", "in the cold", "when it is cold", "it is cold", "so cold", "too cold", "winter",
             "freezing", "below freezing", "below zero", "snow", "snowy", "icy", "chilly", "frosty"],
     "also": [RUN],
     "not": ["a cold", "have a cold", "caught a cold", "with a cold", "cold symptoms", "common cold", "flu",
             "cold shower", "cold water", "ice bath", "car", "engine", "nose", "dog", "dogs", "puppy"],
     "answers": ["Dress as if it's about 10 C (20 F) warmer than it is, because you'll heat up fast: a sweat-wicking "
                 "base layer, a light fleece when it's below freezing and a windproof jacket, plus a hat, gloves and "
                 "a buff for your ears. Warm up indoors for a few minutes, watch for ice, and change out of damp "
                 "clothes as soon as you finish."]},

    {"id": "fitness.running.comeback",
     "any": ["get back into running", "getting back into running", "back into running", "back to running",
             "return to running", "returning to running", "start running again", "running again", "run again",
             "have not run", "have not been running", "stopped running", "break from running", "time off running",
             "time off from running", "months off", "years off", "long break", "after a break"],
     "also": [RUN],
     "not": _HURT + ["motivat*", "unmotivated", "pregnan*", "baby", "surgery", "covid", "marathon", "5k", "10k"],
     "answers": ["Start at about half your old distance and a slower pace, with run-walk intervals if it's been "
                 "more than a couple of months, three times a week. Your heart and lungs bounce back faster than "
                 "your tendons and joints, so build by about 10% a week even when it feels easy; most people are "
                 "near their old level within 6 to 8 weeks."]},

    {"id": "fitness.running.club",
     "any": ["running club*", "running group*", "run club*", "running buddy", "running partner", "people to run with",
             "someone to run with", "others to run with", "group runs", "group run", "run with others"],
     "also": [RUN],
     "not": ["near me", "nearby", "today", "tonight", "this weekend"],
     "answers": ["Ask at a local running shop, since many host free weekly group runs for every pace, and search "
                 "Strava, Meetup or Facebook for running clubs in your area. Parkrun is a free, timed 5K every "
                 "Saturday morning in parks in over 20 countries, and most clubs have a beginner or social group, "
                 "so you won't be left behind."]},

    {"id": "fitness.running.hills",
     "any": ["hill", "hills", "uphill", "up hills", "downhill", "incline", "inclines", "slope", "slopes"],
     "also": [RUN],
     "not": _HURT + ["treadmill", "ski*", "snowboard*", "sled*", "bike", "cycling", "car", "drive"],
     "answers": ["On the way up, shorten your stride, keep the effort steady rather than the pace, lean slightly "
                 "into the hill from your ankles and pump your arms; it's fine to slow down or walk the steepest "
                 "bits. Going down, take quick, light steps and let gravity do the work. Short hill repeats once a "
                 "week, like six 30-second climbs with a walk down, make them much easier."]},

    {"id": "fitness.running.stamina",
     "any": ["stamina", "endurance", "running endurance", "running stamina", "endurance for running",
             "build stamina", "build endurance", "build up stamina", "build up endurance", "build up my stamina",
             "improve my stamina", "improve my endurance", "increase my stamina", "more stamina", "wiped out",
             "out of gas", "getting tired", "keep getting tired", "tired after", "so tired", "exhausted",
             "stamina for running", "endurance when running", "stamina when running", "get tired", "tired quickly", "tire quickly", "tire easily", "gas out",
             "run longer", "run further", "run farther", "run without stopping", "run nonstop", "run non stop",
             "keep running", "longer distances", "heavy legs", "legs feel heavy", "legs feel like lead"],
     "also": [RUN],
     "not": _HURT + ["marathon", "5k", "10k", "game", "match", "soccer", "basketball", "football", "hockey",
                     "tennis", "swim*", "bike", "cycling"],
     "answers": ["Slow down: most new runners tire quickly because they run too fast. Run at a pace where you can "
                 "still talk, take walk breaks before you're exhausted, and make one run a week 5 to 10 minutes "
                 "longer than the rest. Three runs a week, every week, plus sleep and carbs to fuel you, builds "
                 "real stamina within a month or two."]},

    {"id": "fitness.running.treadmill_or_outside",
     "any": ["treadmill or outside", "treadmill or outdoors", "outside or on a treadmill", "outside or on the treadmill",
             "outside or treadmill", "outdoors or treadmill", "outdoors or on a treadmill", "treadmill vs outside",
             "treadmill versus outside", "treadmill vs outdoor*", "indoors or outdoors", "inside or outside",
             "outside or inside", "outdoors or indoors", "treadmill instead of", "instead of a treadmill",
             "treadmill better", "better on a treadmill", "run outside", "running outside", "outdoor running",
             "running outdoors", "run outdoors", "treadmill running", "running on a treadmill",
             "running on the treadmill", "run on a treadmill", "run on the treadmill"],
     "also": [["treadmill", "treadmills", "indoors", "indoor", "inside", "gym"], RUN + ["treadmill"]],
     "not": _HURT + ["dog", "dogs", "cat", "cats", "kids", "speed", "incline workout*", "buy", "buying", "price"],
     "answers": ["Both work, and mixing them is ideal. Running outside trains your legs for real ground, wind and "
                 "hills and feels more interesting, while a treadmill is gentler on your joints, lets you set the "
                 "pace and incline, and is handy in bad weather or the dark. Setting the treadmill to a 1% incline "
                 "makes the effort closer to running outdoors."]},

    {"id": "fitness.running.first_race",
     "any": ["first race", "first 5k", "first 10k", "first half marathon", "first fun run", "first parkrun",
             "first road race", "first running race", "race day", "race morning", "day of the race", "before the race",
             "before a race", "before my race", "the night before", "signed up for a", "entered a", "running a 5k",
             "running a 10k", "running my first", "doing my first", "doing a 5k", "doing a 10k"],
     "also": [["race", "races", "5k", "10k", "half marathon", "marathon", "fun run", "parkrun", "run", "running"]],
     "not": ["movie", "binge", "nascar", "car", "horse", "dog", "dogs", "bike", "cycling", "triathlon", "swim*",
             "eat", "eating", "food", "breakfast", "meal", "nervous", "nerves", "anxious", "anxiety", "pace", "pacing",
             "breath*", "shoes"] + PAIN,
     "answers": ["In the last week, cut your running by about a third and rest or walk the day before. On race morning, "
                 "eat a familiar breakfast two to three hours before, arrive early to collect your number and use the "
                 "restroom, and wear shoes and clothes you've already run in. Start slower than you think, since "
                 "adrenaline pulls everyone out too fast, and save your push for the last stretch."]},

    {"id": "fitness.running.heavy_legs",
     "any": ["heavy", "like lead", "like bricks", "tired legs", "dead legs", "legs feel tired", "legs get tired",
             "legs are tired", "legs give out", "legs give up", "legs burn", "legs are burning"],
     "also": [["legs", "leg", "thighs", "calves"], RUN],
     "not": _HURT + ["heavy weights", "heavy breathing", "heavy rain", "heavy traffic", "heavy bag", "heavy period",
                     "overweight", "weigh"],
     "answers": ["Heavy legs usually mean you're running too fast or too often without enough recovery, or you're low on "
                 "fuel, sleep or water. Slow your easy runs to a chatty pace, take a rest day between runs, eat some "
                 "carbs a few hours before, and swap one run a week for cycling or swimming. In your first few weeks it "
                 "also eases as your legs adapt."]},

    {"id": "fitness.running.every_day",
     "any": ["run every day", "running every day", "run everyday", "running everyday", "run daily", "running daily",
             "run each day", "run 7 days", "run seven days", "jog every day", "jogging every day", "jog daily",
             "jogging daily", "every day running", "daily runs", "daily run", "runs every day"],
     "also": [RUN],
     "not": _HURT + ["dog", "dogs", "puppy", "errand*", "dishwasher", "washing machine"],
     "answers": ["It's fine once your body is used to running, as long as most runs are short and easy, but beginners do "
                 "better with three or four runs a week and a rest or cross-training day in between. Your heart and "
                 "lungs adapt faster than your bones and tendons, so add days gradually and back off if aches linger "
                 "from one day to the next."]},

    {"id": "fitness.running.speed",
     "any": ["run faster", "running faster", "get faster", "faster runner", "improve my speed", "increase my speed",
             "improve my pace", "improve my time", "faster time", "faster times", "faster pace", "beat my time",
             "personal best", "speed work", "speedwork", "speed workout*", "interval run*", "tempo run*",
             "speed up my running", "quicker runner", "run quicker", "shave time", "knock time off"],
     "also": [RUN],
     "not": _HURT + ["marathon", "5k", "10k", "half marathon", "race day", "treadmill speed"],
     "answers": ["Keep most runs easy and add one speed session a week: 6 to 8 repeats of 400 m (one lap of a track) at "
                 "a hard effort with a 2-minute jog between, or a 20-minute tempo run at a comfortably hard pace. Short "
                 "hill sprints and two strength sessions a week for your glutes and calves help too, and you'll "
                 "usually see faster times within 6 to 8 weeks."]},

    {"id": "fitness.running.clothes",
     "any": ["what should i wear", "what to wear", "what do i wear", "what clothes", "which clothes", "clothing",
             "outfit", "gear", "sports bra", "running shorts", "leggings", "socks", "what should i buy",
             "what do i need to buy", "what do i need to start"],
     "also": [RUN],
     "not": ["cold", "winter", "freezing", "snow", "chilly", "rain", "heat", "hot", "summer", "shoe*", "sneaker*",
             "trainers", "watch", "headphones", "app", "marathon", "5k", "10k", "dog", "dogs"] + PAIN,
     "answers": ["Wear sweat-wicking synthetic or merino tops and shorts or leggings, not cotton, which stays wet and "
                 "rubs, plus running socks and properly fitted running shoes; women will want a supportive sports bra. "
                 "Dress as if it's a little warmer than it is, since you heat up fast, and add a cap and sunscreen on "
                 "bright days."]},
]
