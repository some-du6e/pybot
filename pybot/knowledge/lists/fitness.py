"""Fitness: workouts, exercises, classes, apps and equipment."""

_BENEFIT = ["benefit*", "advantage*", "pros", "reason* to", "good thing*", "why should i", "what is good about"]
_HOME = ["home", "house", "apartment", "indoor*", "inside", "living room", "no equipment", "without equipment"]

LISTS = [
    {"id": "fitness.cardio",
     "any": ["cardio*", "aerobic exercise*", "aerobic activit*", "aerobic workout*"],
     "not": _HOME + ["machine*", "equipment"],
     "answers": ["Great cardio activities are brisk walking, running, cycling, swimming, rowing, dancing, "
                 "jumping rope and hiking. Swimming, cycling and walking are easy on the joints, and the "
                 "usual goal is about 150 minutes a week of moderate cardio."]},
    {"id": "fitness.cardio_home",
     "any": ["cardio*", "aerobic exercise*", "aerobic workout*"],
     "also": [_HOME],
     "answers": ["Good cardio exercises you can do at home are jumping jacks, high knees, burpees, mountain "
                 "climbers, jump rope, shadow boxing, stair climbing and dancing. Try 30 seconds of each with "
                 "short rests for a 15 to 20 minute circuit."]},
    {"id": "fitness.cardio_machines",
     "any": ["cardio machine*", "machine*", "equipment"],
     "also": [["cardio*", "aerobic"]],
     "answers": ["The main cardio machines are the treadmill, stationary or spin bike, elliptical, rowing "
                 "machine, stair climber and air bike. The elliptical and bike are kindest to your joints, "
                 "while the rower works your whole body."]},
    {"id": "fitness.exercise_types",
     "any": ["types of exercise*", "kinds of exercise*", "forms of exercise", "type of exercise",
             "kind of exercise", "types of workout*", "kinds of workout*", "exercise type*", "workout type*"],
     "answers": ["The four main types of exercise are aerobic or cardio (running, cycling, swimming), strength "
                 "training (weights, push-ups, squats), flexibility (stretching, yoga) and balance (tai chi, "
                 "single-leg work). A good weekly mix is about 150 minutes of cardio plus two strength "
                 "sessions."]},
    {"id": "fitness.basic_exercises",
     "any": ["exercise", "exercises", "workout*", "basic move*", "moves"],
     "not": ["app*", "class*", "video*", "equipment", "machine*", "song*", "music", "playlist*", "cardio*",
             "stretch*", "flexib*", "leg*", "abs", "core", "arm*", "back pain", "breath*", "eye*", "brain",
             "kegel*", "pregnan*", "senior*", "older", "elderly", "kids", "children", "dog*", "cat*",
             "team building", "benefit*", "clothes", "outfit*", "shoe*", "arthritis", "joint*", "pain", "injur*",
             "knee*", "back", "hip*", "heart", "condition*", "disab*"],
     "weight": -0.02,
     "answers": ["Good basic exercises are squats, lunges, push-ups, rows, deadlifts (or hip hinges), an "
                 "overhead press and planks. Together they work every major muscle group; start light, focus "
                 "on good form and do two or three full-body sessions a week."]},
    {"id": "fitness.home_workouts",
     "any": ["exercise", "exercises", "workout*", "routine*", "moves"],
     "also": [_HOME],
     "not": ["cardio*", "app*", "video*", "equipment", "machine*", "gym equipment", "family", "kids", "children"],
     "answers": ["Good exercises you can do at home without equipment are squats, lunges, push-ups (on your "
                 "knees to start), glute bridges, planks, mountain climbers, burpees and tricep dips on a "
                 "chair. Three rounds of 10 to 15 reps each makes a solid full-body workout."]},
    {"id": "fitness.family_workouts",
     "any": ["exercise*", "workout*", "fitness activit*", "physical activit*", "ways to stay active",
             "active games"],
     "also": [["family", "kids", "children", "child", "son", "daughter"]],
     "not": ["senior*", "elderly"],
     "answers": ["Fun family workouts at home are a dance party, animal walks (bear crawls, frog jumps, crab "
                 "walks), an obstacle course with cushions and chairs, relay races in the yard, 'Simon says' "
                 "with jumping jacks and squats, and kids' yoga videos like Cosmic Kids Yoga. A family walk or "
                 "bike ride after dinner counts too."]},
    {"id": "fitness.leg_exercises",
     "any": ["exercise*", "workout*", "machine*", "moves"],
     "also": [["leg", "legs", "lower body", "thigh*", "glute*", "quad*", "hamstring*"]],
     "answers": ["Great leg exercises are squats, lunges, deadlifts (especially Romanian deadlifts), step-ups, "
                 "glute bridges and calf raises. At the gym, the leg press, leg extension, hamstring curl and "
                 "hip thrust machines are easy and safe for beginners."]},
    {"id": "fitness.core_exercises",
     "any": ["exercise*", "workout*", "moves"],
     "also": [["abs", "core", "ab", "stomach", "belly", "abdominal*", "six pack"]],
     "answers": ["Effective core exercises are the plank, side plank, dead bug, bird dog, bicycle crunches, "
                 "leg raises, Russian twists and the hollow hold. Planks and dead bugs build strength while "
                 "being gentle on your lower back."]},
    {"id": "fitness.upper_body",
     "any": ["exercise*", "workout*", "moves"],
     "also": [["arm", "arms", "upper body", "chest", "shoulder*", "bicep*", "tricep*", "back muscle*"]],
     "answers": ["Good upper-body exercises are push-ups, dumbbell rows, the bench press, overhead shoulder "
                 "press, pull-ups or lat pulldowns, bicep curls and tricep dips. Pair every pushing move with "
                 "a pulling move to keep your shoulders healthy."]},
    {"id": "fitness.flexibility",
     "any": ["exercise*", "stretch*", "routine*", "moves", "workout*", "pose*"],
     "also": [["flexib*", "mobility", "limber", "stiff*"]],
     "answers": ["Good exercises for flexibility are the hamstring stretch, hip flexor lunge, butterfly "
                 "stretch, pigeon pose, cat-cow, child's pose and a doorway chest stretch, plus yoga or Pilates "
                 "classes. Hold each stretch for 20 to 30 seconds without bouncing, ideally every day."]},
    {"id": "fitness.stretches",
     "any": ["stretch", "stretches", "stretching exercise*", "stretching routine*"],
     "not": ["flexib*", "mobility", "back pain", "neck pain", "desk"],
     "answers": ["Good basic stretches are the standing hamstring stretch, quad stretch, calf stretch, hip "
                 "flexor lunge, butterfly stretch, child's pose, cat-cow and a doorway chest stretch. Hold each "
                 "for 20 to 30 seconds and breathe slowly; never bounce."]},
    {"id": "fitness.senior_exercises",
     "any": ["exercise*", "workout*", "activit*"],
     "also": [["senior*", "older adult*", "elderly", "older people", "retire*", "over 60", "over 65", "grandparent*"]],
     "answers": ["Good exercises for older adults are walking, swimming or water aerobics, stationary cycling, "
                 "tai chi, chair yoga, light strength work with bands or dumbbells, and balance moves like "
                 "standing on one foot near a counter. Strength and balance work helps prevent falls."]},
    {"id": "fitness.team_sports",
     "any": ["team sport*", "team game*", "group sport*", "sports team*", "team activit*", "sports league*"],
     "answers": ["Popular team sports are soccer, basketball, volleyball, baseball and softball, ice hockey, "
                 "rugby, American football, ultimate frisbee and cricket. For adults just starting, "
                 "recreational soccer, volleyball, kickball and ultimate frisbee leagues are welcoming and "
                 "easy to join."]},
    {"id": "fitness.apps",
     "any": ["fitness app*", "workout app*", "exercise app*", "gym app*", "running app*", "training app*",
             "fitness tracker app*", "app", "apps"],
     "also": [["fitness", "workout*", "exercise*", "gym", "running", "training", "track my", "on track", "weight loss"]],
     "not": ["language*", "budget*", "money", "music", "meditat*", "sleep*", "dating"],
     "answers": ["Popular fitness apps are Nike Training Club (free guided workouts), Strava (running and "
                 "cycling), MyFitnessPal (food and calorie tracking), Peloton (classes with or without the "
                 "bike), Fitbod (strength plans that adapt to you) and Couch to 5K for new runners. Apple "
                 "Fitness+ is handy if you have an Apple Watch."],
     "pick": "For a free start, Nike Training Club for workouts and Strava for running and cycling are hard to beat."},
    {"id": "fitness.workout_videos",
     "any": ["workout video*", "fitness video*", "exercise video*", "youtube channel*", "youtube workout*",
             "online workout*", "video*"],
     "also": [["workout*", "fitness", "exercise*", "yoga", "pilates", "gym"]],
     "answers": ["Popular free workout videos on YouTube include Yoga with Adriene, MadFit, Sydney "
                 "Cummings, Fitness Blender, Chloe Ting and Pamela Reif, and the Popsugar Fitness channel. "
                 "Yoga with Adriene and Fitness Blender have whole beginner programs to follow day by day."]},
    {"id": "fitness.classes",
     "any": ["fitness class*", "exercise class*", "workout class*", "gym class*", "group class*", "class",
             "classes"],
     "also": [["fitness", "gym", "workout*", "exercise*", "health club*", "studio", "get fit", "in shape"]],
     "answers": ["Popular fitness classes include spin (indoor cycling), yoga, Pilates, HIIT, Zumba and dance "
                 "cardio, boxing or kickboxing, barre, CrossFit and aqua aerobics. Spin and HIIT are great for "
                 "cardio, while yoga and Pilates build flexibility and core strength."]},
    {"id": "fitness.yoga_styles",
     "any": ["yoga*"],
     "not": ["pose*", "mat*", "pant*", "legging*", "app*", "video*", "flexib*", "back pain"],
     "answers": ["Popular yoga styles are Hatha (gentle, great for beginners), Vinyasa (flowing, linked to "
                 "breath), Yin (slow, long stretches), Ashtanga (a set, vigorous sequence), hot or Bikram "
                 "yoga, restorative and Iyengar (precise, with props). Hatha or a beginner Vinyasa class is the "
                 "best place to start."],
     "pick": "For a first class, choose Hatha or a beginner Vinyasa class."},
    {"id": "fitness.yoga_poses",
     "any": ["pose*", "asana*", "yoga position*"],
     "also": [["yoga", "stretch*", "beginner*", "pose*"]],
     "not": ["photo*", "picture*", "model*"],
     "answers": ["Good beginner yoga poses are Mountain, Downward-Facing Dog, Child's Pose, Cat-Cow, Warrior I "
                 "and II, Tree Pose, Cobra and Bridge. Hold each for five slow breaths and use a block or a "
                 "bent knee whenever you need it."]},
    {"id": "fitness.pilates",
     "any": ["pilates*"],
     "answers": ["The main types of Pilates are mat Pilates (bodyweight on a mat, easy to do at home), reformer "
                 "Pilates (on a sliding machine with springs), classical Pilates, and contemporary styles "
                 "that mix in cardio or props like rings and balls. Mat classes are the cheapest way to start."]},
    {"id": "fitness.martial_arts",
     "any": ["martial art*", "combat sport*", "fighting style*", "self defense class*", "self defense"],
     "answers": ["Popular martial arts include karate, taekwondo, judo, Brazilian jiu-jitsu, boxing, Muay "
                 "Thai, kung fu and Krav Maga. Boxing and Muay Thai are great for fitness, BJJ and Krav Maga "
                 "for self-defense, and karate and taekwondo are classic picks for kids."],
     "pick": "Visit two or three local gyms for a free trial class and pick the one whose coaches you like best."},
    {"id": "fitness.home_gym",
     "any": ["home gym*", "gym equipment", "exercise equipment", "workout equipment", "fitness equipment",
             "equipment", "piece* of equipment", "gear"],
     "also": [["gym", "workout*", "exercise*", "fitness", "training", "strength"]],
     # "a routine that doesn't need much equipment" asks for workouts, not for what to buy
     "not": ["cardio*", "sport*", "soccer", "football", "basketball", "hik*", "camp*", "ski*", "golf*",
             "does not require", "do not require", "does not need", "do not need", "without much",
             "without a lot of", "not much equipment", "not a lot of equipment", "little equipment",
             "minimal equipment", "little or no equipment", "less equipment", "no equipment",
             "without equipment", "without any equipment"],
     "answers": ["Good home gym basics are adjustable dumbbells, resistance bands, a yoga mat, a kettlebell, a "
                 "pull-up bar, a jump rope and a stability ball. Adjustable dumbbells save space and cover "
                 "most strength exercises, and bands are perfect for warm-ups and travel."],
     "pick": "If you only buy one thing, make it a set of adjustable dumbbells."},
    {"id": "fitness.running_injuries",
     "any": ["injur*", "aches", "pains", "problems"],
     "also": [["run", "running", "runner*", "jog*", "marathon*"]],
     "answers": ["Common running injuries are runner's knee (pain around the kneecap), shin splints, Achilles "
                 "tendinitis, plantar fasciitis (heel pain), IT band syndrome and stress fractures. Most come "
                 "from doing too much too soon, so add no more than about 10% distance a week and get fitted "
                 "for proper shoes."]},
    {"id": "fitness.basketball_injuries",
     "any": ["injur*"],
     "also": [["basketball"]],
     "answers": ["Common basketball injuries are ankle sprains (the most frequent), knee injuries like ACL "
                 "tears and jumper's knee (patellar tendinitis), jammed or dislocated fingers, and thigh "
                 "bruises. After a long break, warm up well, wear supportive shoes and build up your playing "
                 "time gradually."]},
    {"id": "fitness.soccer_injuries",
     "any": ["injur*"],
     "also": [["soccer", "football"]],
     "not": ["american football", "nfl"],
     "answers": ["Common soccer injuries are ankle sprains, hamstring and groin strains, knee injuries like ACL "
                 "and meniscus tears, shin bruises and concussions from heading or collisions. A dynamic "
                 "warm-up, strength work for the hips and legs, and shin guards prevent many of them."]},
    {"id": "fitness.sports_injuries",
     "any": ["injur*"],
     "also": [["sport*", "athlete*", "exercise*", "workout*", "gym", "training", "tennis", "weight lifting",
               "lifting", "cycling", "swimming", "golf", "playing"]],
     "weight": -0.02,
     "answers": ["The most common sports injuries are sprains (especially ankles), muscle strains like "
                 "hamstrings and groin, knee injuries, shin splints, tennis or golfer's elbow, shoulder "
                 "injuries and fractures. Warming up, building up gradually and resting when something hurts "
                 "prevent most of them."]},
    {"id": "fitness.workout_clothes",
     "any": ["workout clothes", "gym clothes", "activewear", "athleisure", "sportswear", "workout gear",
             "gym wear", "workout outfit*", "athletic wear", "athletic clothing", "athletic apparel", "clothes",
             "clothing", "outfit*", "leggings", "shorts"],
     "also": [["exercis*", "workout*", "work out", "working out", "gym", "running", "yoga", "fitness", "sport*",
               "activewear", "athleisure", "athletic"]],
     "answers": ["Popular activewear brands are Lululemon, Nike, Adidas, Under Armour, Gymshark, Athleta and "
                 "budget-friendly Old Navy and Uniqlo. Choose moisture-wicking fabrics like polyester blends "
                 "or merino over cotton, plus a supportive sports bra and good shoes."]},
    {"id": "fitness.supplements",
     "any": ["supplement*"],
     "also": [["workout*", "gym", "muscle*", "fitness", "training", "athlete*", "bodybuild*", "lifting"]],
     "answers": ["The best-studied fitness supplements are protein powder (whey or plant-based), creatine "
                 "monohydrate (for strength and power), caffeine before workouts, and electrolytes for long "
                 "sweaty sessions. Most others add little if you eat enough protein and sleep well."]},
    # ---- benefits of an activity ("what are the benefits of swimming?")
    {"id": "fitness.benefits_swimming",
     "any": _BENEFIT,
     "also": [["swim", "swimming", "swims", "laps"]],
     "answers": ["Swimming works your whole body, builds heart and lung fitness, and is very easy on the joints "
                 "because the water supports your weight, so it suits injuries, arthritis or extra weight. It "
                 "also builds endurance and muscle tone, burns plenty of calories and many people find it "
                 "calming."]},
    {"id": "fitness.benefits_cycling",
     "any": _BENEFIT,
     "also": [["cycling", "biking", "bike", "bikes", "bicycle*", "riding a bike"]],
     "not": ["electric car*", "carpool*"],
     "answers": ["Cycling builds heart and lung fitness and leg strength while staying gentle on the knees and "
                 "hips, burns a good number of calories and lifts your mood. Riding to work or for errands also "
                 "saves money on gas and parking and builds exercise into your day."]},
    {"id": "fitness.benefits_running",
     "any": _BENEFIT,
     "also": [["run", "running", "jogging", "jog"]],
     "answers": ["Running strengthens your heart and lungs, burns lots of calories in little time, builds strong "
                 "bones and leg muscles, and gives a real mood boost. It's cheap too: all you need is good "
                 "shoes, and a run-walk plan like Couch to 5K makes starting easy."]},
    {"id": "fitness.benefits_yoga",
     "any": _BENEFIT,
     "also": [["yoga"]],
     "answers": ["Yoga improves flexibility, balance and posture, builds strength, especially in your core, and "
                 "lowers stress through slow breathing. Regular practice can ease back pain and help you sleep "
                 "better, and it's easy to adapt for any age or fitness level."]},
    {"id": "fitness.benefits_strength",
     "any": _BENEFIT,
     "also": [["strength training", "weight lifting", "lifting weights", "weightlifting", "resistance training",
               "weight training", "lifting"]],
     "answers": ["Strength training builds muscle and bone density, speeds up your metabolism, protects your "
                 "joints, improves balance and posture, and lowers the risk of falls and injury as you age. Two "
                 "full-body sessions a week with weights, bands or bodyweight moves are enough to see results."]},
    {"id": "fitness.benefits_hiking",
     "any": _BENEFIT,
     "also": [["hike", "hikes", "hiking"]],
     "answers": ["Hiking builds leg strength and heart fitness, improves balance on uneven ground, and time in "
                 "nature lowers stress and lifts your mood. It's free, sociable if you go with friends, and you "
                 "can pick trails that match your fitness."]},
    {"id": "fitness.benefits_dancing",
     "any": _BENEFIT,
     "also": [["dance", "dancing", "zumba"]],
     "answers": ["Dancing is great cardio, improves balance, coordination and flexibility, and keeps your brain "
                 "sharp as you learn new steps. It's social and fun, which makes it easy to stick with, and it's "
                 "a proven mood booster."]},
    {"id": "fitness.benefits_exercise",
     "any": _BENEFIT,
     "also": [["exercise", "exercising", "physical activity", "working out", "workout*", "being active",
               "staying active", "fitness"]],
     "weight": -0.02,
     "answers": ["Regular exercise strengthens your heart and lungs, helps control weight, builds muscle and bone, "
                 "lowers the risk of diabetes and heart disease, boosts your mood and energy, and helps you sleep "
                 "better. About 150 minutes of moderate activity a week brings most of the benefits."]},
    {"id": "fitness.joint_friendly",
     "any": ["exercise*", "workout*", "activit*", "sport*"],
     "also": [["arthritis", "joint pain", "bad knee*", "knee pain", "low impact", "joints", "hip pain", "sore joints"]],
     "answers": ["Joint-friendly exercises are swimming and water aerobics, walking, stationary cycling, tai chi, "
                 "yoga or chair yoga, and light strength work with resistance bands. Warm water is especially "
                 "soothing for arthritic joints; start slowly and stop if a movement causes sharp pain."]},
    {"id": "fitness.back_pain_stretches",
     "any": ["stretch*", "exercise*", "moves", "pose*"],
     "also": [["back pain", "lower back", "back ache*", "backache*", "sore back", "bad back"]],
     "answers": ["Gentle stretches for lower back pain are knee-to-chest, cat-cow, child's pose, the figure-four "
                 "(piriformis) stretch, pelvic tilts, a lying spinal twist and sphinx pose. Hold each for 20 to "
                 "30 seconds and move slowly; see a doctor if the pain is severe, follows an injury or runs down "
                 "your leg."]},
]
