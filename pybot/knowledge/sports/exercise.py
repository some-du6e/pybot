"""Exercise activities: running, hiking, tai chi, Pilates, powerlifting and Zumba. Format in
pybot/modules/sports.py; how to add a row in docs/activities.md.

Cells the fitness knowledge files or the examples lists already answer well are left out
(benefits and injuries of running and hiking, "what are some benefits of Pilates" lists,
weightlifting for beginners), so those asks stay with them."""

_RUN_START = ("Start with walk-run intervals, such as 1 minute of running and 2 of walking for 20 to 30 minutes, "
              "three times a week, slow enough that you can still talk. Add about 10% more each week, or follow a "
              "plan like Couch to 5K, which gets most beginners running 30 minutes nonstop in about nine weeks.")

_HIKE_START = ("Pick a well-marked trail of 2 to 5 miles (3 to 8 km) with little climbing, check the weather and "
               "the trail on an app like AllTrails, and tell someone your route. Wear comfortable shoes with good "
               "grip, bring water, snacks, a warm layer and sunscreen, and add distance and climbing gradually.")

SPORTS = [
    {"id": "running",
     "names": ["runner", "runners", "jogging", "jogger", "joggers", "running shoes", "running shoe", "running form",
               "running injuries", "running injury", "trail running", "trail runner", "trail runners", "road running",
               "distance running", "long distance running", "running club", "running clubs", "running group",
               "running plan", "running routine", "running schedule", "running pace", "running technique",
               "running gait", "treadmill running", "barefoot running", "go running", "going running", "went running",
               "started running", "start running", "starting running", "begin running", "beginning running",
               "into running", "taking up running", "take up running", "took up running", "new to running",
               "go for a run", "going for a run", "went for a run", "go for a jog", "going for a jog", "couch to 5k",
               "c25k", "running outside", "running outdoors", "running in the rain", "running in the heat",
               "running in the cold", "running in winter", "running in the summer", "running every day",
               "running for exercise", "running for fitness", "my morning run", "my long run"],
     "weak": ["running", "jog", "jogs"],
     "cues": ["exercise", "exercising", "workout", "workouts", "fitness", "cardio", "miles", "mile", "km",
              "kilometers", "kilometres", "pace", "treadmill", "5k", "10k", "marathon", "stamina", "endurance",
              "shoes", "sneakers", "knees", "shins", "calves", "stride", "breathe", "breathing", "calories",
              "trail", "trails", "track", "outdoors", "muscles", "muscle"],
     "not": ["running a business", "running a company", "running a shop", "running a store", "running a restaurant",
             "running a meeting", "running a team", "running a club", "running a league", "running a practice",
             "running a session", "running a program", "running a camp", "running a clinic", "running a tournament",
             "running an event", "running late", "running out", "running low", "running behind", "running errands",
             "running slow", "running slowly", "running hot", "running water", "running nose", "nose is running",
             "running for office", "running for president", "running mate", "running costs", "running total",
             "running joke", "running commentary", "running back", "running backs", "running game", "running play",
             "running plays", "running away", "running around", "running into", "running on empty", "up and running",
             "running the show", "running windows", "running software", "running an app", "dog running"],
     "overview": "Running is one of the simplest ways to get fit, since all you really need is a good pair of shoes. "
                 "Most people start with walk-run intervals three times a week and build up to races like a 5K "
                 "(3.1 miles), a 10K, a half marathon or a full marathon (26.2 miles).",
     "beginner": _RUN_START,
     "first_time": _RUN_START,
     "equipment": "The one thing worth spending on is running shoes fitted at a running store, where staff watch "
                  "your stride; replace them every 300 to 500 miles (500 to 800 km). Add moisture-wicking socks and "
                  "clothes instead of cotton, and a free app like Strava or Nike Run Club to log your runs.",
     "wear": "Wear running shoes that suit your stride, moisture-wicking shorts or leggings and a technical tee, and "
             "skip cotton, which stays wet and chafes. Add a light jacket or layers in the cold, a cap and "
             "sunglasses in the sun, and something reflective when you run in the dark.",
     "muscles": "Running mainly works your legs and hips: the quadriceps, hamstrings, glutes and calves, with your "
                "core and hip flexors keeping you stable and your arms helping drive you forward. It also "
                "strengthens your heart, lungs and bones.",
     "nutrition": "For runs under an hour, a light snack like a banana or toast with peanut butter 30 to 60 minutes "
                  "before is plenty, or a full meal two to three hours before. Drink water through the day, and "
                  "afterward have carbs and protein together, like yogurt with fruit or a glass of chocolate milk.",
     "warmup": "Start with 5 minutes of brisk walking or very easy jogging, then do dynamic moves like leg swings, "
               "walking lunges, high knees and butt kicks. Save static stretches, holding calf, hamstring and quad "
               "stretches for 20 to 30 seconds, for after your run.",
     "frequency_train": "Three or four runs a week, with a rest or cross-training day between them, is the sweet "
                        "spot for most beginners. Keep about 80% of your running at an easy, chatty pace, make one "
                        "run a week a little longer, and take at least one full rest day.",
     "age": "It's never too late to start running: people take it up in their 50s, 60s and beyond, and many race "
            "into their 80s. Start with walk-run intervals, build up more gradually than a younger runner would, "
            "and add strength work twice a week to protect your joints. Kids can join fun runs from about age 5.",
     "late_start": "It's never too late to start running: people take it up in their 50s, 60s and beyond, and many race "
            "into their 80s. Start with walk-run intervals, build up more gradually than a younger runner would, "
            "and add strength work twice a week to protect your joints.",
     "safety": "Running is safe for most people if you build up gradually: add no more than about 10% a week, "
               "replace worn-out shoes and take rest days. Run facing traffic where there's no sidewalk, wear "
               "something bright or reflective, and check with a doctor first if you have heart or joint problems.",
     "skills": [
         ([r"side (stitch|stitches|cramp|cramps|ache|pain)", r"stitch(es)?", r"cramps? in my side"],
          "A side stitch usually comes from starting too fast or eating too close to a run. Slow to a walk, breathe "
          "out slowly as your opposite foot lands and press your fingers into the sore spot until it eases. To "
          "prevent it, eat at least two hours before you run and start with a few minutes of easy jogging."),
         ([r"breath\w*"],
          "Breathe through both your mouth and nose, deep into your belly rather than your chest, and settle into a "
          "rhythm such as in for three steps and out for two. If you can't say a short sentence, slow down: most of "
          "your runs should be at an easy, conversational pace."),
         ([r"knees? (pain|hurt|hurts|ache|aches|sore)", r"(pain|hurt|hurts|sore|aching|bad) (in )?(my )?knees?",
           r"bad for (your|my|the) (knees|joints)", r"knees? (from )?(hurting|aching)", r"knees? (are|is|get|gets) (\w+ )?(sore|painful|achy)"],
          "Running isn't bad for healthy knees: studies find recreational runners actually get less knee arthritis "
          "than people who don't run. Pain usually comes from doing too much too soon, worn-out shoes or weak hips, "
          "so cut back for a while, run on softer surfaces and add squats, lunges and glute bridges twice a week."),
         ([r"shoes?", r"sneakers?", r"trainers", r"footwear"],
          "Get fitted at a specialist running store, where staff watch you run and suggest neutral or stability shoes "
          "for your stride. Choose the pair that feels comfortable right away, with a thumb's width of room at the "
          "toes; Brooks, Asics, Hoka, Saucony and New Balance all make good beginner shoes. Replace them every 300 "
          "to 500 miles."),
         ([r"\bform\b", r"posture", r"technique", r"stride", r"(land|landing) on (my|your) (heels?|toes|forefoot)",
           r"heel strik\w*", r"(running|run|jog) (correctly|properly|the right way|right)"],
          "Run tall: head up with your eyes on the path ahead, shoulders relaxed and low, and a slight forward lean "
          "from your ankles. Take short, quick steps that land under your hips rather than out in front, and swing "
          "your arms forward and back at about 90 degrees, not across your body."),
         ([r"(most important|first) (thing|things|step|steps) (to do|i should do|i need to do|to take) first",
           r"what (is|are) the first (thing|things|step|steps)", r"what should i do first"],
          "First, get a quick checkup if you have a health condition or haven't exercised in years, and buy a pair of "
          "running shoes fitted at a running store. Then start with walk-run intervals, about 1 minute running and 2 "
          "walking for 20 to 30 minutes, three times a week, slow enough to talk, adding a little each week."),
         ([r"\bpace\b", r"how (fast|slow|quickly) should (i|you|a beginner|beginners) (run|jog|go)"],
          "A good beginner pace is one where you can still talk in full sentences, which for most new runners is "
          "about 10 to 13 minutes per mile (6 to 8 minutes per km). Slow is fine: time on your feet matters far "
          "more than speed for the first few months."),
         ([r"how (far|long|many miles|many kilometers|many km|many minutes) should (i|you|a beginner|beginners) (run|jog|go)",
           r"how (far|long|much) (to|should i) run"],
          "Beginners do best with 20 to 30 minutes of walk-run intervals three times a week rather than a set "
          "distance. Once you can run 30 minutes nonstop, about 3 miles or 5 km for most people, add a few minutes "
          "to one run each week."),
         ([r"(lose|losing) weight", r"weight loss", r"burn (fat|calories)", r"calories"],
          "Running burns roughly 100 calories per mile (about 60 per km), more if you're heavier, so it's one of "
          "the quickest ways to burn calories. For weight loss, pair three or four runs a week with a modest "
          "calorie cut, since it's easy to eat back what you burn."),
         ([r"(run|running|jog|jogging) (faster|quicker)", r"(get|getting|become|got) (any |much |a lot |a bit |a little )?faster",
           r"speed( work)?", r"improve my (time|times|pace)", r"plateau\w*", r"(not|stopped) improving"],
          "To get faster, keep most runs easy and add one speed session a week, such as 6 to 8 repeats of 400 "
          "meters at a hard effort with slow jogs between, or a 20-minute tempo run at a comfortably hard pace. "
          "Hill repeats and strength work like squats and lunges help too."),
         ([r"(run|running|jog|jogging) (longer|further|farther)", r"(build|improve|increase|boost) (my |your )?(stamina|endurance)",
           r"(out of breath|tired|exhausted) (so )?(quickly|fast|easily)", r"get tired"],
          "To run longer, slow down: do most runs at an easy, conversational pace and add about 10% more distance "
          "a week, with one longer run at the weekend. Walk breaks are fine, and running three or four times a "
          "week builds stamina faster than occasional hard efforts."),
         ([r"treadmill"],
          "A treadmill is easier on your joints and great in bad weather, and setting a 1% incline makes it feel "
          "closer to running outside. Running outdoors builds more balance and stability and is usually more "
          "interesting, so many runners do both."),
         ([r"(in|during) (the )?(heat|summer|humidity|hot weather)", r"hot (weather|days|day|summer)", r"when it is (hot|humid)",
           r"heat", r"it is (\w+ )?(hot|humid|boiling|sweltering)( outside| out)?",
           r"what (should|do|to|can|would) (i |you |we )?(wear|dress in|put on) (\w+ ){0,5}(heat|hot|summer|humid\w*)"],
          "In hot weather run early in the morning or in the evening, slow your pace by 30 seconds a mile or more, "
          "wear light, loose clothes and a cap, and drink before you feel thirsty. Stop and cool down if you feel "
          "dizzy, sick or stop sweating."),
         ([r"(in|during) (the )?(cold|winter|snow)", r"cold (weather|days|day|mornings|temperatures)",
           r"when it is (cold|freezing|snowing)", r"winter running", r"below freezing",
           r"it is (\w+ )?(cold|freezing|chilly|snowing|icy)( outside| out)?", r"(cold|chilly|freezing) (outside|out there)",
           r"chilly", r"frosty", r"icy", r"snowy",
           r"what (should|do|to|can|would) (i |you |we )?(wear|dress in|put on) (\w+ ){0,5}(cold|winter|snow|freezing|chilly)"],
          "In the cold, dress as if it's about 15 °F (8 °C) warmer than it is, in thin moisture-wicking layers, "
          "with gloves, a hat and a windproof top. Warm up indoors for a few minutes, watch for ice, and change "
          "out of damp clothes as soon as you finish."),
     ]},

    {"id": "hiking",
     "names": ["hiking", "hike", "hikes", "hiker", "hikers", "hiking trail", "hiking trails", "day hike", "day hikes",
               "hiking boots", "hiking shoes", "go hiking", "going hiking", "hillwalking", "hill walking", "trekking"],
     "not": ["price hike", "price hikes", "rate hike", "rate hikes", "tax hike", "fare hike", "rent hike",
             "hike in prices", "hike in rent", "take a hike", "pay hike", "salary hike"],
     "overview": "Hiking is walking on trails through nature, from easy hour-long loops to multi-day treks. It's one "
                 "of the most popular outdoor activities, with close to 60 million Americans hiking each year, and "
                 "famous long routes include the Appalachian Trail, the Pacific Crest Trail and the Camino de Santiago.",
     "beginner": _HIKE_START,
     "first_time": _HIKE_START,
     "equipment": "You need less than you'd think: comfortable hiking shoes or trail runners, a daypack of 20 to 30 "
                  "liters, moisture-wicking layers and a rain jacket, and a water bottle or bladder. Trekking poles "
                  "help on steep descents, and AllTrails shows routes and lets you download maps for offline use.",
     "wear": "Dress in layers of moisture-wicking synthetic or merino wool, never cotton: a breathable base layer, a "
             "fleece and a waterproof jacket. Add hiking shoes with good grip, wool socks, a hat and sunglasses, and "
             "pack an extra warm layer even in summer, since it gets colder higher up.",
     "muscles": "Hiking works your legs and glutes hardest, especially the quads, hamstrings and calves on climbs, "
                "while your core keeps you balanced on uneven ground. A backpack and trekking poles add work for "
                "your back, shoulders and arms.",
     "hydration": "Plan on about half a liter (16 oz) of water per hour of hiking in mild weather and up to a liter an "
                  "hour in heat or on steep climbs, so a 4-hour hike needs about 2 to 4 liters. Drink before you're "
                  "thirsty, add electrolytes or salty snacks on long or hot hikes, and if the trail has streams, carry "
                  "a filter so you can refill instead of hauling it all.",
     "safety": "Tell someone your route and return time, check the forecast and turn back if the weather turns, and "
               "carry a map or offline app, a headlamp and more water than you think you need. Stay on marked "
               "trails, give wildlife plenty of space, and hike with a friend on remote routes.",
     "training": "Walk briskly or hike most days, add stair climbing or incline treadmill sessions with a light "
                 "backpack, and do squats, lunges and step-ups twice a week. Build your hiking distance about a mile "
                 "at a time, and practice with the pack you'll carry.",
     "age": "Kids can hike from babyhood in a carrier, and most 4 to 6 year olds manage 1 to 3 miles on easy trails. "
            "Pick short loops with a reward like a waterfall or a lake, bring plenty of snacks and let them set the "
            "pace. Hiking also suits older adults well, with poles for balance.",
     "skills": [
         ([r"(bring|pack|carry)", r"take (with|along|on)", r"essentials", r"what to (bring|pack|take)",
           r"in (my|your|a) (back)?pack"],
          "For a day hike bring the ten essentials: a map or offline app, a headlamp, sun protection, a first-aid "
          "kit, a knife or multitool, a lighter, an emergency blanket, extra food, extra water (about half a liter "
          "per hour) and an extra layer. A rain jacket and a charged phone round it out."),
         ([r"blisters?"],
          "To prevent blisters, wear wool or synthetic socks (never cotton), make sure your shoes are broken in and "
          "laced snugly, and cover any hot spot with tape or a blister plaster as soon as you feel it rubbing."),
         ([r"boots?", r"shoes?", r"footwear"],
          "For most day hikes, trail runners or light hiking shoes are plenty; choose mid-height waterproof boots for "
          "rocky, muddy or snowy trails or a heavy pack. Try them on in the afternoon with hiking socks, leave a "
          "thumb's width at the toes and break them in on short walks; Merrell, Salomon and Keen are popular brands."),
     ]},

    {"id": "tai_chi",
     "names": ["tai chi", "taichi", "tai chi chuan", "t'ai chi"],
     "overview": "Tai chi is a Chinese martial art practiced today mostly as slow, flowing exercise: you move through a "
                 "sequence of postures, called a form, while breathing deeply and staying relaxed. It's often called "
                 "meditation in motion, and the Yang style 24-step short form is the one most classes teach.",
     "benefits": "Tai chi improves balance, leg strength and flexibility, and studies show it reduces falls in older "
                 "adults. It also lowers stress and blood pressure, can ease arthritis pain and stiffness, and is "
                 "gentle enough for almost any age or fitness level.",
     "beginner": "Look for a beginner class at a community center, YMCA or martial arts school, since a teacher can "
                 "correct your posture early; many teach the Yang style short form. Practice 15 to 20 minutes most "
                 "days, and expect a few months to learn a full form. Online classes work too if there's none nearby.",
     "age": "Tai chi suits any age, and it's especially popular with older adults because it's low impact and "
            "builds balance. Many classes are designed for seniors or people with arthritis, and most moves can be "
            "done seated if needed.",
     "late_start": "Tai chi suits any age, and it's especially popular with older adults because it's low impact and "
            "builds balance. Many classes are designed for seniors or people with arthritis, and most moves can be "
            "done seated if needed.",
     "learn_time": "The basic moves take a few weeks, and most people learn a short form like the Yang 24 in about "
                   "three to six months of weekly classes plus practice at home. Getting the flow and relaxation "
                   "right takes years, which is part of the appeal.",
     "origin": "Tai chi began in China, traditionally traced to the Chen family village in Henan in the 1600s, and "
               "grew into the Yang, Wu and Sun styles. It started as a martial art and is now practiced by millions "
               "for health, often in parks early in the morning.",
     "wear": "Wear loose, comfortable clothes you can bend and step in, and flat, flexible shoes with thin soles, like "
             "canvas shoes or martial arts slippers, or go barefoot indoors. You don't need any equipment.",
     "popular": "Yes, tai chi is practiced by millions of people worldwide, especially in China, where groups gather "
                "in parks every morning, and classes are common in community centers and senior programs in the US "
                "and Europe.",
     },

    {"id": "pilates",
     "names": ["pilates", "reformer pilates", "mat pilates", "pilates class", "pilates classes", "pilates reformer"],
     "origin": "Pilates was created by Joseph Pilates, a German fitness trainer, who developed it in the 1910s and "
               "1920s, partly while interned in Britain during World War I, and opened a New York studio in 1926. He "
               "called it Contrology, and dancers were his first big following.",
     "muscles": "Pilates targets your core above all, the deep abdominals, obliques, lower back and pelvic floor, "
                "along with your glutes and inner thighs. It also builds shoulder and hip stability and flexibility, "
                "which is why it helps posture and back pain.",
     "wear": "Wear fitted, stretchy clothes like leggings and a close-fitting top, so the instructor can see your "
             "alignment and nothing catches in the reformer springs. Go barefoot or wear grip socks, which many "
             "studios require on the reformer.",
     "cost": "Mat classes at a gym or community center often cost $10 to $25, while studio reformer classes usually "
             "run $30 to $60 each, less with a class pack or membership. Free mat workouts on YouTube let you try it "
             "at home first.",
     "skills": [
         ([r"reformer", r"\bmat\b"],
          "Mat Pilates uses your body weight on a thick mat, so it's cheap, portable and great for learning the "
          "basics. Reformer Pilates uses a sliding carriage with springs for adjustable resistance, which adds "
          "intensity and support but usually means studio classes. Most beginners start with mat or an intro "
          "reformer class."),
     ]},

    {"id": "powerlifting",
     "names": ["powerlifting", "power lifting", "powerlifter", "powerlifters", "powerlifting meet", "powerlifting meets"],
     "overview": "Powerlifting is a strength sport with three lifts: the squat, the bench press and the deadlift. "
                 "Lifters get three attempts at each, and their best lifts add up to a total that is compared "
                 "within weight and age classes.",
     "rules": "Each lifter gets three attempts at the squat, bench press and deadlift, and three referees judge every "
              "lift with white or red lights; two whites make it good. Your best good lift in each adds up to your "
              "total, and the highest total in your weight class wins.",
     "beginner": "Start with a simple program like Starting Strength or StrongLifts 5x5, three days a week, adding a "
                 "little weight each session while your form stays solid. Learn the squat, bench and deadlift from a "
                 "coach or at a powerlifting gym, film your sets, and enter a local novice meet when you're ready.",
     "skills": [
         ([r"lifts"],
          "Powerlifting has three lifts: the squat, where you sit down below parallel with the bar on your back; the "
          "bench press, lowering the bar to your chest and pressing it up; and the deadlift, lifting the bar from "
          "the floor until you stand tall. Your best of three attempts at each adds up to your total."),
     ],
     "equipment": "To start you only need flat shoes and chalk. Most lifters add a lifting belt, wrist wraps and knee "
                  "sleeves once the weights get heavy, and some squat in shoes with a raised heel; meets also require "
                  "a singlet and approved gear.",
     "safety": "Powerlifting is safer than its reputation, with fewer injuries per hour than most team sports. The "
               "keys are good form, warming up with lighter sets, adding weight gradually, using safety bars or "
               "spotters on squats and bench, and not maxing out often.",
     },

    {"id": "zumba",
     "names": ["zumba", "zumba class", "zumba classes", "zumba gold"],
     "overview": "Zumba is a dance workout set to Latin and world music like salsa, merengue, cumbia and reggaeton, "
                 "created by Colombian fitness instructor Beto Pérez in the 1990s. A class is about an hour of "
                 "easy-to-follow routines, and it's taught in gyms in more than 180 countries.",
     "benefits": "Yes, Zumba is a fun cardio workout: an hour-long class burns roughly 400 to 600 calories, improves "
                 "heart fitness and coordination, and works your legs, glutes and core. Because it feels like a "
                 "dance party, people tend to stick with it longer than with gym routines.",
     "beginner": "Pick a beginner or Zumba Gold class, stand where you can see the instructor clearly, and follow just "
                 "the footwork at first, adding the arm moves later. Bring water, and don't worry about getting every "
                 "step: most people feel at home after three or four classes.",
     "wear": "Wear light, breathable workout clothes and supportive cross-training or dance sneakers with smooth "
             "soles that let you pivot; running shoes grip too much for the turns. Bring water and a small towel.",
     },
]
