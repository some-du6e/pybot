"""Fitness and sports terms: equipment, workout styles, exercises, training ideas, sports
events and rules, and sports science."""

_GYM = ["workout", "workouts", "exercise", "exercises", "gym", "fitness", "training", "train", "muscles", "muscle",
        "strength", "abs", "strengthen", "fit", "body", "pilates", "yoga", "plank", "planks", "crunches"]

TERMS = [
    # equipment
    {"term": "kettlebell", "aka": ["kettle bell"],
     "def": "A kettlebell is a cast-iron ball-shaped weight with a flat base and a thick handle on top, like a "
            "cannonball with a handle. Because the weight hangs below your grip, it's ideal for swings, goblet squats, "
            "presses and get-ups that work your whole body, and a single 8 to 16 kg bell covers a lot of home "
            "workouts."},
    {"term": "dumbbell", "aka": ["dumbbells", "dumb bell", "hand weights", "free weights"],
     "def": "A dumbbell is a short bar with a weight on each end, held in one hand, used for exercises like curls, "
            "presses, rows and lunges. Adjustable dumbbells let you change the weight in seconds, which saves space "
            "at home."},
    {"term": "barbell",
     "def": "A barbell is a long steel bar, usually 2.2 meters and 20 kg for the standard men's version, that you load "
            "with weight plates on each end. It's the main tool for big lifts like squats, deadlifts and bench "
            "presses."},
    {"term": "resistance band", "aka": ["resistance bands", "exercise band", "exercise bands", "workout band",
                                        "loop band", "loop bands"], "no_plural": True,
     "def": "A resistance band is a stretchy rubber band or loop you pull against to build strength, with colors for "
            "different tension levels. They're cheap, light and travel-friendly, and great for glute work, shoulder "
            "rehab and assisted pull-ups."},
    {"term": "foam roller",
     "def": "A foam roller is a firm foam cylinder you lie on and roll your muscles over, a kind of self-massage. "
            "Rolling slowly over tight spots like the calves, quads and upper back for 30 to 60 seconds each can ease "
            "soreness and improve mobility after workouts."},
    {"term": "massage gun", "aka": ["percussion massager", "theragun"],
     "def": "A massage gun is a handheld device with a padded head that rapidly pounds your muscles, a quick way to "
            "loosen tight spots and ease soreness after training. Use it for 1 to 2 minutes per muscle and keep it "
            "off bones and joints."},
    {"term": "yoga mat",
     "def": "A yoga mat is a thin, cushioned, non-slip mat for yoga, Pilates and floor exercises. A 4 to 6 mm mat suits "
            "most people, and thicker ones are kinder to the knees."},
    {"term": "treadmill",
     "def": "A treadmill is an exercise machine with a moving belt so you can walk or run in place, with settings for "
            "speed and incline. Setting a 1% incline better mimics running outdoors."},
    {"term": "elliptical", "aka": ["elliptical machine", "elliptical trainer", "cross trainer"],
     "def": "An elliptical is a cardio machine where your feet glide on pedals in an oval path while your arms push and "
            "pull handles. It gives a full-body workout like running, but with almost no impact on your joints."},
    {"term": "rowing machine", "aka": ["rowing machines", "erg", "ergometer", "indoor rower"],
     "def": "A rowing machine imitates rowing a boat: you push with your legs, lean back and pull a handle to your "
            "chest. It works about 85% of your muscles with low impact, and good form is legs, then body, then arms."},
    {"term": "stationary bike", "aka": ["exercise bike", "spin bike", "indoor bike", "peloton"],
     "def": "A stationary bike is an exercise bike that stays in one place, great for low-impact cardio at home or the "
            "gym. Spin bikes have a heavy flywheel for intense classes, and smart bikes like Peloton stream live "
            "workouts."},
    {"term": "jump rope", "aka": ["skipping rope"],
     "def": "A jump rope is a rope with handles that you swing over your head and jump as it passes under your feet. "
            "It's a cheap, portable cardio workout: 10 minutes of skipping burns about as many calories as a "
            "moderate 20-minute jog."},
    {"term": "medicine ball", "aka": ["med ball"],
     "def": "A medicine ball is a weighted ball, usually 1 to 10 kg, used for throws, slams, twists and squats that "
            "build power and core strength."},
    {"term": "stability ball", "aka": ["exercise ball", "swiss ball", "yoga ball", "balance ball"],
     "def": "A stability ball is a large inflatable ball, about 55 to 75 cm across, used for core exercises, "
            "stretching and balance work. Sitting or doing crunches on it makes your core work harder to keep you "
            "steady."},
    {"term": "pull up bar", "aka": ["pull-up bar", "chin up bar", "doorway pull up bar"],
     "def": "A pull-up bar is a sturdy bar, often fitted in a doorway, that you hang from to do pull-ups, chin-ups and "
            "hanging knee raises. It's one of the cheapest ways to build back and arm strength at home."},
    {"term": "weight bench", "aka": ["workout bench", "exercise bench"],
     "def": "A weight bench is a padded bench, often adjustable from flat to inclined, for exercises like bench press, "
            "dumbbell rows and step-ups."},
    {"term": "squat rack", "aka": ["power rack", "squat cage"],
     "def": "A squat rack is a steel frame that holds a barbell at shoulder height, with safety bars to catch it, so "
            "you can squat and press heavy weights safely without a spotter."},
    {"term": "heart rate monitor",
     "def": "A heart rate monitor tracks your pulse during exercise, either with a chest strap (most accurate) or an "
            "optical sensor in a watch. It shows whether you're training in an easy, moderate or hard zone."},
    # workout styles
    {"term": "hiit", "aka": ["high intensity interval training", "high-intensity interval training"],
     "def": "HIIT (high-intensity interval training) alternates short bursts of all-out effort, like 30 seconds of "
            "sprints or burpees, with brief rest. A 15 to 20 minute session raises your fitness fast and keeps "
            "burning calories afterward; two or three a week is plenty."},
    {"term": "tabata",
     "def": "Tabata is a type of HIIT: 20 seconds of all-out effort followed by 10 seconds of rest, repeated eight "
            "times for a 4-minute round. It was named after Japanese scientist Izumi Tabata, who studied it in the "
            "1990s."},
    {"term": "interval training",
     "def": "Interval training alternates harder and easier efforts within one workout, like 1 minute of fast running "
            "then 2 minutes of walking, repeated. It builds fitness faster than steady exercise and keeps workouts "
            "interesting."},
    {"term": "circuit training",
     "def": "Circuit training means moving through a series of exercises, like squats, push-ups, lunges and rows, one "
            "after another with little rest, then repeating the circuit. It builds strength and cardio fitness at "
            "the same time."},
    {"term": "crossfit",
     "def": "CrossFit is a branded fitness program of constantly varied, high-intensity workouts mixing weightlifting, "
            "gymnastics and cardio, usually done in group classes at gyms called boxes. Each day has a set workout, "
            "the WOD (workout of the day)."},
    {"term": "pilates",
     "def": "Pilates is a low-impact exercise method of slow, controlled movements focused on core strength, posture, "
            "balance and flexibility, done on a mat or a machine called a reformer. Joseph Pilates created it in the "
            "1920s."},
    {"term": "yoga",
     "def": "Yoga is a practice from ancient India that combines physical poses, breathing techniques and meditation. "
            "It builds flexibility, strength and balance and reduces stress; Hatha and Vinyasa are popular styles for "
            "beginners."},
    {"term": "hot yoga", "aka": ["bikram yoga", "bikram"],
     "def": "Hot yoga is yoga done in a heated room, usually 32 to 40 °C (90 to 105 °F). The heat helps muscles loosen, "
            "but it's intense, so drink plenty of water and ease into it."},
    {"term": "vinyasa", "aka": ["vinyasa yoga", "vinyasa flow"],
     "def": "Vinyasa is a flowing style of yoga where you move smoothly from pose to pose in time with your breath, "
            "like a sequence of sun salutations. It's more dynamic than slower styles like Hatha."},
    {"term": "zumba",
     "def": "Zumba is a dance fitness class set to Latin and world music like salsa, merengue and reggaeton. It's "
            "energetic cardio that doesn't feel like exercise, and no dance experience is needed."},
    {"term": "spinning", "aka": ["spin class", "spin classes", "indoor cycling", "spin"],
     "sense": ["class", "classes", "bike", "bikes", "cycling", "gym", "workout", "exercise", "fitness", "cardio"],
     "def": "Spinning, or indoor cycling, is a group workout on stationary bikes, where an instructor leads you through "
            "hills, sprints and intervals to music. A 45-minute class can burn 400 to 600 calories."},
    {"term": "barre", "aka": ["barre class", "barre workout"],
     "def": "Barre is a workout inspired by ballet, using a ballet bar for balance while doing small, repeated "
            "movements that strengthen the legs, glutes and core. It's low-impact but builds a serious burn."},
    {"term": "cardio", "aka": ["cardiovascular exercise", "aerobic exercise", "cardio exercise", "aerobics"],
     "def": "Cardio is any exercise that raises your heart rate and breathing for a sustained time, like brisk "
            "walking, running, cycling, swimming or dancing. It strengthens your heart and lungs, and adults should "
            "aim for about 150 minutes of moderate cardio a week."},
    {"term": "anaerobic exercise",
     "def": "Anaerobic exercise is short, intense activity, like sprinting or heavy lifting, where your body makes "
            "energy faster than oxygen can supply it. It builds power, speed and muscle."},
    {"term": "strength training", "aka": ["weight training", "resistance training", "weightlifting",
                                          "weight lifting", "lifting weights"],
     "def": "Strength training means working your muscles against resistance, like weights, resistance bands or your "
            "own body weight, to make them stronger. Two or three sessions a week covering legs, push, pull and core "
            "build muscle, protect bones and boost metabolism."},
    {"term": "calisthenics", "aka": ["bodyweight training", "bodyweight exercises", "bodyweight exercise"],
     "def": "Calisthenics is strength training using only your body weight, like push-ups, pull-ups, squats, dips and "
            "planks. It needs little or no equipment, so you can do it anywhere."},
    {"term": "functional training", "aka": ["functional fitness"],
     "def": "Functional training uses exercises that mimic everyday movements, like squatting, lifting, carrying, "
            "pushing and twisting, so daily life gets easier and you're less likely to get hurt."},
    {"term": "cross training", "aka": ["cross-training"],
     "def": "Cross-training means mixing different kinds of exercise, like a runner adding cycling, swimming or "
            "strength work. It builds all-round fitness, keeps you motivated and lowers the risk of overuse injuries."},
    {"term": "nordic walking",
     "def": "Nordic walking is fitness walking with two specially designed poles, a bit like ski poles, that you plant "
            "behind you with each stride. Pushing off with the poles works your arms, shoulders and core too, so you "
            "burn up to about 20% more calories than normal walking, with less strain on your knees."},
    {"term": "power walking", "aka": ["speed walking", "race walking", "brisk walking"],
     "def": "Power walking is walking at a fast pace, about 6 to 8 km/h, with a quick stride and pumping arms. It "
            "raises your heart rate enough to count as cardio while staying gentle on your joints."},
    {"term": "jogging",
     "def": "Jogging is running at a slow, steady pace, slow enough to hold a conversation, usually around 6 to 9 "
            "km/h. It's a simple way to build endurance and heart health."},
    {"term": "trail running",
     "def": "Trail running is running on natural paths through forests, hills and mountains instead of roads. Uneven "
            "ground works your balance and stabilizing muscles, and trail shoes with grippy soles help."},
    {"term": "parkour",
     "def": "Parkour is the practice of moving through a space as efficiently as possible by running, jumping, "
            "climbing and vaulting over obstacles like walls and railings. It started in France in the 1980s."},
    {"term": "tai chi",
     "def": "Tai chi is a Chinese martial art practiced as slow, flowing movements with deep breathing. It improves "
            "balance, flexibility and calm, and it's gentle enough for almost any age."},
    # exercises
    {"term": "plank",
     "def": "A plank is a core exercise where you hold your body in a straight line from head to heels, resting on "
            "your forearms and toes. Keep your hips level and belly tight; start with 20 to 30 seconds and build up."},
    {"term": "burpee",
     "def": "A burpee is a full-body exercise: squat down, kick your feet back into a plank, do a push-up if you like, "
            "jump your feet back in and leap up with your arms overhead. It builds strength and cardio at once."},
    {"term": "squat", "sense": _GYM + ["legs", "leg", "glutes", "knees", "squats", "form", "barbell", "lift"],
     "def": "A squat is a lower-body exercise where you bend your hips and knees as if sitting into a chair, keep your "
            "chest up and heels down, then stand back up. It works your thighs, glutes and core."},
    {"term": "deadlift",
     "def": "A deadlift is a strength exercise where you lift a loaded barbell or weights from the floor to hip height "
            "by driving through your legs and hips with a flat back. It works your back, glutes and hamstrings."},
    {"term": "lunge", "sense": _GYM + ["legs", "leg", "glutes", "knees", "lunges", "form"],
     "def": "A lunge is a leg exercise where you step one foot forward and lower until both knees are bent about 90 "
            "degrees, then push back up. It strengthens your thighs and glutes and improves balance."},
    {"term": "push up", "aka": ["push-up", "pushup", "press up"],
     "def": "A push-up is an exercise where you lower your body to the floor and push back up with your arms, keeping "
            "a straight line from head to heels. It works your chest, shoulders, triceps and core; do them on your "
            "knees or against a wall to start."},
    {"term": "pull up", "aka": ["pull-up", "pullup", "chin up", "chin-up"],
     "def": "A pull-up is an exercise where you hang from a bar with your palms facing away and pull your chin above "
            "it. It builds back and arm strength; resistance bands or slow lowering help beginners work up to one."},
    {"term": "sit up", "aka": ["sit-up", "situp"],
     "def": "A sit-up is an ab exercise where you lie on your back with knees bent and curl your upper body all the way "
            "up toward your knees, then lower back down."},
    {"term": "crunch", "sense": _GYM + ["ab", "crunches", "situps"],
     "def": "A crunch is an ab exercise where you lie on your back with knees bent and curl your shoulders off the "
            "floor toward your hips, then lower slowly. It's a smaller movement than a sit-up."},
    {"term": "mountain climber", "aka": ["mountain climbers"],
     "def": "Mountain climbers are a cardio and core exercise: start in a high plank and drive your knees toward your "
            "chest one at a time, quickly, as if running in place."},
    {"term": "jumping jack", "aka": ["jumping jacks", "star jumps"],
     "def": "A jumping jack is a warm-up exercise where you jump your feet apart while raising your arms overhead, then "
            "jump back to standing with arms at your sides."},
    {"term": "bench press",
     "def": "The bench press is a strength exercise where you lie on a bench and press a barbell or dumbbells up from "
            "your chest until your arms are straight. It mainly works the chest, shoulders and triceps; use a spotter "
            "for heavy sets."},
    {"term": "bicep curl", "aka": ["biceps curl", "bicep curls", "biceps curls"],
     "def": "A bicep curl is an exercise where you hold a weight with your palm facing up and bend your elbow to lift "
            "it toward your shoulder, working the biceps at the front of your upper arm."},
    {"term": "kettlebell swing", "aka": ["kettlebell swings"],
     "def": "A kettlebell swing is an explosive move where you hinge at the hips and drive them forward to swing a "
            "kettlebell up to chest height. The power comes from your glutes and hamstrings, not your arms."},
    {"term": "sun salutation", "aka": ["sun salutations", "surya namaskar"],
     "def": "A sun salutation is a flowing yoga sequence of about 12 poses, including forward fold, plank, upward dog "
            "and downward dog, linked with your breath. It's a classic warm-up."},
    {"term": "downward dog", "aka": ["downward facing dog", "down dog"],
     "def": "Downward dog is a yoga pose where your hands and feet are on the mat and your hips lift high, making an "
            "upside-down V. It stretches the hamstrings, calves and shoulders."},
    {"term": "child's pose", "aka": ["childs pose", "balasana"],
     "def": "Child's pose is a resting yoga pose: kneel, sit back on your heels and fold forward with your arms "
            "stretched out or by your sides and your forehead on the mat. It gently stretches the back and hips."},
    # training ideas
    {"term": "rep", "aka": ["reps", "repetition", "repetitions"], "no_plural": True,
     "sense": _GYM + ["sets", "set", "weight", "weights", "lifting"],
     "def": "A rep (repetition) is one complete movement of an exercise, like one squat. A set is a group of reps done "
            "in a row, so \"3 sets of 10\" means 10 squats, rest, and repeat three times."},
    {"term": "set", "sense": _GYM + ["reps", "rep", "weight", "weights", "lifting", "sets"],
     "def": "In strength training, a set is a group of repetitions done back to back before you rest. \"3 sets of 12\" "
            "means 12 reps, a short rest, and repeat two more times."},
    {"term": "superset",
     "def": "A superset is two exercises done back to back with no rest in between, often working opposite muscles, "
            "like bicep curls followed by tricep dips. It saves time and keeps your heart rate up."},
    {"term": "warm up", "aka": ["warm-up", "warmup"],
     "def": "A warm-up is 5 to 10 minutes of light activity before exercise, like easy jogging, arm circles and leg "
            "swings, that raises your heart rate and loosens your muscles so you perform better and are less likely "
            "to get hurt."},
    {"term": "cool down", "aka": ["cool-down", "cooldown"],
     "def": "A cool-down is 5 to 10 minutes of easy movement and stretching after exercise, like walking and gentle "
            "stretches, that lets your heart rate and breathing settle gradually."},
    {"term": "stretching",
     "def": "Stretching is lengthening your muscles to improve flexibility and range of motion. Dynamic stretches like "
            "leg swings suit warm-ups, while holding static stretches for 20 to 30 seconds works best after "
            "exercise."},
    {"term": "dynamic stretching", "aka": ["dynamic stretches", "dynamic stretch"],
     "def": "Dynamic stretching means moving your muscles through their full range in a controlled way, like leg "
            "swings, arm circles and walking lunges. It's the best kind of stretching before exercise."},
    {"term": "static stretching", "aka": ["static stretches", "static stretch"],
     "def": "Static stretching means holding a stretch in one position, usually for 20 to 30 seconds, like touching "
            "your toes. It's best after exercise, when muscles are warm."},
    {"term": "rest day", "aka": ["rest days", "recovery day"],
     "def": "A rest day is a day off from hard training so your muscles can repair and grow stronger. One or two a "
            "week is a good rule, and light activity like walking or stretching (active recovery) is fine."},
    {"term": "progressive overload",
     "def": "Progressive overload means gradually making workouts harder, adding weight, reps, sets or distance over "
            "time, so your body keeps adapting and getting stronger. Small steps, like adding 2.5 kg or one more rep "
            "a week, work best."},
    {"term": "doms", "aka": ["delayed onset muscle soreness"],
     "def": "DOMS (delayed onset muscle soreness) is the stiffness and aching you feel 24 to 72 hours after a new or "
            "hard workout. It's normal; gentle movement, sleep, protein and time help it pass."},
    {"term": "muscle memory",
     "def": "Muscle memory is the way repeated practice makes movements automatic, like riding a bike or typing. In "
            "fitness it also means muscles regain lost strength faster after a break."},
    {"term": "core", "sense": _GYM,
     "def": "Your core is the group of muscles around your middle, your abs, obliques, lower back, glutes and "
            "diaphragm, that keep your spine stable and transfer power between your upper and lower body. Planks, "
            "dead bugs and bird dogs strengthen it."},
    {"term": "glutes", "aka": ["glute", "gluteus maximus"], "no_plural": True,
     "def": "The glutes are the three muscles of your buttocks, including the gluteus maximus, the body's largest "
            "muscle. They power walking, running, climbing and lifting; squats, lunges and hip thrusts strengthen "
            "them."},
    {"term": "personal trainer",
     "def": "A personal trainer is a certified fitness professional who designs workouts for your goals, teaches safe "
            "technique and keeps you motivated, usually in one-on-one sessions."},
    {"term": "vo2 max",
     "def": "VO2 max is the maximum amount of oxygen your body can use during intense exercise, measured in milliliters "
            "per kilogram per minute. It's a key measure of aerobic fitness, and many smartwatches estimate it."},
    {"term": "heart rate zones", "aka": ["heart rate zone", "target heart rate"], "no_plural": True,
     "def": "Heart rate zones are ranges based on your maximum heart rate (roughly 220 minus your age) that show how "
            "hard you're working. Zone 2, about 60 to 70% of max, builds endurance, while 80 to 90% is hard interval "
            "territory."},
    {"term": "resting heart rate",
     "def": "Your resting heart rate is how many times your heart beats per minute when you're completely at rest, "
            "best measured right after waking. For adults it's usually 60 to 100, and fitter people often have "
            "lower rates."},
    {"term": "protein shake", "aka": ["protein powder"],
     "def": "A protein shake is a drink made by mixing protein powder, usually whey or plant protein, with water or "
            "milk. It's a convenient way to get 20 to 30 grams of protein after a workout, though regular food works "
            "just as well."},
    {"term": "pre workout", "aka": ["pre-workout", "preworkout"],
     "def": "Pre-workout is a supplement drink taken before exercise for energy and focus, usually containing caffeine "
            "plus ingredients like beta-alanine and citrulline. Check the caffeine content, as some have as much as "
            "three cups of coffee."},
    {"term": "creatine",
     "def": "Creatine is a natural compound, found in meat and fish and sold as a supplement, that helps muscles make "
            "quick energy. Taking about 3 to 5 grams a day is one of the best-studied ways to boost strength and "
            "power."},
    {"term": "electrolytes", "aka": ["electrolyte"], "no_plural": True,
     "def": "Electrolytes are minerals like sodium, potassium and magnesium that help your nerves and muscles work and "
            "keep your fluids balanced. You lose them in sweat, so long or hot workouts call for a sports drink or "
            "electrolyte tablets."},
    # sports events, rules and science
    {"term": "sports psychology", "aka": ["sport psychology"],
     "def": "Sports psychology is the study of how the mind affects athletic performance, and how sport affects "
            "mental health. Sports psychologists help athletes with confidence, focus, nerves and motivation, using "
            "tools like visualization, goal setting and pre-performance routines."},
    {"term": "sports science", "aka": ["sport science", "exercise science"],
     "def": "Sports science studies how the body works during exercise, combining physiology, biomechanics, nutrition "
            "and psychology to help athletes train smarter, perform better and avoid injuries."},
    {"term": "olympics", "aka": ["olympic games", "the olympics", "summer olympics", "winter olympics"],
     "def": "The Olympic Games are the world's biggest multi-sport event, held every four years in summer and winter "
            "editions, with athletes from over 200 countries. They began in ancient Greece and were revived in 1896; "
            "gold, silver and bronze medals go to the top three."},
    {"term": "paralympic games", "aka": ["paralympics", "the paralympics", "paralympic"],
     "def": "The Paralympic Games are the major international multi-sport event for athletes with physical, visual or "
            "intellectual disabilities, held right after the Olympics in the same host city. Sports include "
            "wheelchair basketball, para swimming and goalball, and they began in 1960 in Rome."},
    {"term": "special olympics",
     "def": "The Special Olympics is a worldwide sports organization for children and adults with intellectual "
            "disabilities, offering year-round training and competitions in over 30 sports. Eunice Kennedy Shriver "
            "founded it in 1968."},
    {"term": "world cup", "aka": ["fifa world cup"],
     "def": "The FIFA World Cup is the world's biggest soccer tournament, held every four years, where national teams "
            "compete for the trophy. Brazil has won it the most times, five."},
    {"term": "super bowl",
     "def": "The Super Bowl is the championship game of the NFL, American football's top league, played each February. "
            "It's the most-watched TV event in the US, famous for its halftime show and expensive commercials."},
    {"term": "marathon",
     "def": "A marathon is a long-distance running race of 42.195 km (26.2 miles). It's named after the legend of a "
            "Greek messenger who ran from Marathon to Athens; a half marathon is 21.1 km (13.1 miles)."},
    {"term": "half marathon",
     "def": "A half marathon is a running race of 21.1 km (13.1 miles), half the length of a full marathon. Most "
            "beginners train for about 10 to 14 weeks."},
    {"term": "triathlon",
     "def": "A triathlon is a race combining swimming, cycling and running, one after the other. A sprint triathlon is "
            "750 m swim, 20 km bike and 5 km run, while an Ironman is 3.8 km, 180 km and a full marathon."},
    {"term": "decathlon",
     "def": "The decathlon is a track and field contest of ten events over two days: the 100 m, long jump, shot put, "
            "high jump, 400 m, 110 m hurdles, discus, pole vault, javelin and 1500 m."},
    {"term": "5k", "aka": ["5k race", "5k run"],
     "def": "A 5K is a running race of 5 kilometers, about 3.1 miles. It's a popular first race, and programs like "
            "Couch to 5K take beginners from walking to running it in about nine weeks."},
    {"term": "couch to 5k", "aka": ["c25k"],
     "def": "Couch to 5K is a beginner running plan that takes you from no running to running 5 km in about nine "
            "weeks, with three sessions a week mixing walking and running intervals that gradually lengthen."},
    {"term": "offside", "aka": ["offside rule"],
     "def": "In soccer, a player is offside if they're in the opponents' half and closer to the goal line than both "
            "the ball and the second-to-last defender when a teammate passes to them. It stops players from just "
            "waiting by the goal."},
    {"term": "hat trick", "aka": ["hat-trick"],
     "def": "A hat trick is when one player scores three goals in a single game, in soccer, hockey and other sports. In "
            "cricket it means a bowler taking three wickets with three balls in a row."},
    {"term": "home run",
     "def": "A home run is a hit in baseball where the batter rounds all four bases and scores, usually by hitting the "
            "ball over the outfield fence."},
    {"term": "touchdown",
     "def": "A touchdown is the main way to score in American football, worth six points: a team carries or catches "
            "the ball in the opponent's end zone. The team then tries for one or two extra points."},
    {"term": "slam dunk", "aka": ["dunk"],
     "def": "A slam dunk is a basketball shot where a player jumps and forces the ball down through the hoop from "
            "above, often hanging on the rim. It's worth two points."},
    {"term": "free throw", "aka": ["free throws"],
     "def": "A free throw is an unguarded shot in basketball taken from the line 4.6 m (15 ft) from the basket, "
            "awarded after a foul. Each one made is worth one point."},
    {"term": "penalty kick", "aka": ["penalty"],
     "sense": ["soccer", "football", "goal", "goalkeeper", "foul", "box", "referee", "shootout"],
     "def": "A penalty kick in soccer is a free shot at goal from 11 meters (12 yards), with only the goalkeeper to "
            "beat, given when a defender fouls inside their own penalty area. Penalty shootouts also decide tied "
            "knockout games."},
    {"term": "ace", "sense": ["tennis", "serve", "volleyball", "badminton", "golf", "pickleball"],
     "def": "In tennis and volleyball, an ace is a serve that wins the point outright because the opponent can't touch "
            "it. In golf, an ace is a hole-in-one."},
    {"term": "birdie", "sense": ["golf", "par", "hole", "eagle", "bogey"],
     "def": "In golf, a birdie is finishing a hole in one stroke fewer than par, like a 3 on a par-4. Two under is an "
            "eagle, and one over is a bogey."},
    {"term": "par", "sense": ["golf", "hole", "holes", "course", "birdie", "bogey", "strokes"],
     "def": "In golf, par is the number of strokes a skilled player is expected to need for a hole or a whole course, "
            "usually 3, 4 or 5 per hole and about 72 for a full course."},
    {"term": "pickleball",
     "def": "Pickleball is a paddle sport mixing tennis, badminton and ping-pong, played with solid paddles and a "
            "plastic ball with holes on a badminton-sized court. It's easy to learn, social and gentle on the "
            "joints, which is why it's booming."},
    {"term": "esports", "aka": ["e sports", "e-sports", "competitive gaming"],
     "def": "Esports is competitive video gaming, where professional players and teams compete in games like League of "
            "Legends, Counter-Strike and Fortnite, often in big arenas and streamed to millions online."},
    {"term": "fantasy football", "aka": ["fantasy sports", "fantasy league"],
     "def": "Fantasy football is a game where you draft a virtual team of real NFL players and score points based on "
            "their actual stats each week, competing against friends in a league."},
    {"term": "mma", "aka": ["mixed martial arts"],
     "def": "MMA (mixed martial arts) is a full-contact combat sport that combines striking from boxing and kickboxing "
            "with wrestling and grappling from judo and jiu-jitsu. The UFC is the biggest organization."},
    {"term": "martial arts", "aka": ["martial art"], "no_plural": True,
     "def": "Martial arts are systems of combat and self-defense, many of them centuries old, like karate, judo, "
            "taekwondo, kung fu and Brazilian jiu-jitsu. They build fitness, discipline, confidence and coordination."},
    {"term": "karate",
     "def": "Karate is a Japanese martial art of punches, kicks, knee and elbow strikes and blocks. Students progress "
            "through colored belts up to black belt by learning forms called kata and sparring."},
    {"term": "judo",
     "def": "Judo is a Japanese martial art and Olympic sport focused on throws, pins and holds, using an opponent's "
            "strength and balance against them. Its name means \"the gentle way.\""},
    {"term": "taekwondo", "aka": ["tae kwon do"],
     "def": "Taekwondo is a Korean martial art and Olympic sport known for its high, fast and spinning kicks."},

    {"term": "grand slam", "sense": ["tennis", "golf", "baseball", "wimbledon", "open", "tournament",
                                      "tournaments", "player"],
     "def": "In tennis, a Grand Slam is one of the four biggest tournaments, the Australian Open, French Open, "
            "Wimbledon and US Open, or winning all four. In baseball, a grand slam is a home run hit with the bases "
            "loaded, worth four runs."},
    {"term": "wimbledon",
     "def": "Wimbledon is the oldest tennis tournament in the world, played on grass in London every summer since 1877. "
            "It's one of the four Grand Slams, famous for its all-white dress code and strawberries and cream."},
    {"term": "tour de france",
     "def": "The Tour de France is the world's most famous bike race, held each July over about three weeks and 3,500 "
            "km around France, ending in Paris. The overall leader wears the yellow jersey."},
    {"term": "world series",
     "def": "The World Series is the championship of Major League Baseball, a best-of-seven series played each October "
            "between the American League and National League champions."},
    {"term": "stanley cup",
     "def": "The Stanley Cup is the trophy awarded to the National Hockey League champion each June, after a best-of-"
            "seven final. It's the oldest trophy in North American pro sports, from 1893."},
    {"term": "march madness",
     "def": "March Madness is the US college basketball tournament held each March and April, where 68 teams play "
            "single-elimination games until a champion is crowned. Filling out a bracket is a national pastime."},
    {"term": "cricket", "sense": ["sport", "sports", "bat", "ball", "game", "play", "playing", "wicket", "match",
                                  "team", "india", "england", "rules", "bowler", "batsman"],
     "def": "Cricket is a bat-and-ball sport played by two teams of 11 on an oval field. A bowler throws the ball at "
            "the wicket and the batter tries to hit it and score runs; it's hugely popular in India, England, "
            "Australia and Pakistan."},
    {"term": "rugby",
     "def": "Rugby is a full-contact team sport played with an oval ball, where players run with it, pass it backward "
            "and kick it to score tries by grounding it over the opponent's goal line. Rugby union has 15 players a "
            "side and rugby league 13."},
    {"term": "lacrosse",
     "def": "Lacrosse is a fast team sport where players use sticks with a net pocket to catch, carry and throw a "
            "rubber ball into the opponent's goal. It was first played by Indigenous peoples of North America."},
    {"term": "curling",
     "def": "Curling is a winter sport where teams slide heavy granite stones across ice toward a target called the "
            "house, while teammates sweep the ice to steer them. It's nicknamed chess on ice."},
    {"term": "badminton",
     "def": "Badminton is a racket sport played over a high net with a feathered shuttlecock, which can be smashed at "
            "over 400 km/h, the fastest of any racket sport."},
    {"term": "table tennis", "aka": ["ping pong", "ping-pong"],
     "def": "Table tennis (ping-pong) is a racket sport where players hit a light plastic ball back and forth across a "
            "net on a table. Games go to 11 points, and it's great for reflexes and hand-eye coordination."},
    {"term": "squash", "sense": ["sport", "racket", "court", "play", "playing", "game", "ball", "racquet"],
     "def": "Squash is a fast racket sport played by two players in a four-walled court, hitting a small rubber ball "
            "against the front wall. It's one of the most intense workouts of any sport."},
    {"term": "water polo",
     "def": "Water polo is a team sport played in a pool, where two teams of seven swim, pass and throw a ball into the "
            "opponent's goal, without touching the bottom."},
    {"term": "bouldering",
     "def": "Bouldering is rock climbing on short walls or boulders, usually under about 4.5 meters, without ropes, "
            "with thick crash pads below. It's a great full-body workout and climbing gyms make it easy to start."},
    {"term": "rock climbing", "aka": ["climbing", "indoor climbing", "sport climbing"],
     "def": "Rock climbing is climbing natural rock or indoor walls using your hands and feet, usually with a rope, "
            "harness and a partner who belays (manages the rope). Indoor gyms are the best place for beginners to "
            "learn."},
    {"term": "stand up paddleboarding", "aka": ["paddleboarding", "paddle boarding", "paddleboard", "stand up paddle boarding"],
     "def": "Stand-up paddleboarding (SUP) is standing on a large board and paddling with a long paddle across calm "
            "water. It's easy to learn and works your balance and core."},
    {"term": "snorkeling", "aka": ["snorkelling", "snorkel"],
     "def": "Snorkeling is swimming at the surface wearing a mask and a breathing tube (snorkel), often with fins, to "
            "watch fish and coral below. It needs no training, unlike scuba diving."},
    {"term": "scuba diving", "aka": ["scuba"],
     "def": "Scuba diving is swimming underwater while breathing from an air tank on your back. You need a "
            "certification course, like PADI Open Water, which teaches you to dive safely to about 18 meters."},
    {"term": "cross country skiing", "aka": ["cross-country skiing", "nordic skiing"],
     "def": "Cross-country skiing is gliding across snowy, mostly flat or rolling terrain using your own power, with "
            "long, narrow skis and poles. It's one of the best full-body endurance workouts there is."},
    {"term": "ultramarathon", "aka": ["ultra marathon", "ultra"],
     "def": "An ultramarathon is any running race longer than a marathon's 42.2 km, commonly 50 km, 100 km or 100 "
            "miles, often on trails."},
    {"term": "ironman", "aka": ["ironman triathlon"],
     "def": "An Ironman is a long-distance triathlon: a 3.8 km swim, 180 km bike ride and full 42.2 km marathon run, "
            "done back to back, usually within 17 hours."},
    {"term": "yellow card", "aka": ["red card", "yellow and red cards"],
     "def": "In soccer, a referee shows a yellow card as a warning for a foul or bad conduct; two yellows, or one red "
            "card for a serious offense, send the player off, and the team plays a player short."},
    {"term": "free kick", "aka": ["corner kick"],
     "def": "A free kick in soccer is an unopposed kick awarded to a team after a foul, taken from where the foul "
            "happened, with defenders 9.15 meters away. A corner kick is taken from the corner when defenders put "
            "the ball over their own goal line."},
    {"term": "mvp", "aka": ["most valuable player"],
     "def": "MVP stands for most valuable player, the award for the best player of a game, season or tournament."},
    {"term": "playoffs", "aka": ["playoff", "postseason"],
     "def": "Playoffs are the knockout games after a regular season that decide a league's champion, usually as series "
            "between the top teams."},
    {"term": "relay race", "aka": ["relay"],
     "def": "A relay race is a team race where each runner (or swimmer) covers one leg and then hands off, in "
            "running by passing a baton, like the 4 × 100 meter relay."},
    {"term": "hurdles",
     "def": "Hurdles is a track race where runners jump a series of barriers spaced along the course, like the 110 m "
            "hurdles for men and 100 m hurdles for women."},
    {"term": "pole vault",
     "def": "The pole vault is a track and field event where athletes sprint, plant a long flexible pole and swing "
            "themselves up over a high bar. The world record is over 6 meters."},
    {"term": "heptathlon",
     "def": "The heptathlon is a seven-event track and field contest, usually for women, over two days: 100 m hurdles, "
            "high jump, shot put, 200 m, long jump, javelin and 800 m."},
    {"term": "sports nutrition",
     "def": "Sports nutrition is eating and drinking to fuel exercise and recovery: carbs for energy before and during "
            "long sessions, protein afterward to repair muscle, and enough fluids and electrolytes."},
    {"term": "carb loading", "aka": ["carbohydrate loading"],
     "def": "Carb loading means eating more carbohydrates than usual for one to three days before an endurance event "
            "like a marathon, so your muscles store extra fuel."},
    {"term": "active recovery",
     "def": "Active recovery is light, easy movement on rest days or after hard workouts, like walking, gentle cycling, "
            "swimming or yoga, to boost blood flow and ease soreness."},
    {"term": "mobility", "aka": ["mobility training", "mobility exercises"],
     "sense": ["exercise", "exercises", "stretching", "joints", "flexibility", "workout", "training", "fitness",
               "hips", "range"],
     "def": "Mobility is how freely your joints move through their full range of motion with control. Mobility work, "
            "like hip circles, deep squats and thoracic rotations, keeps you moving well and lowers injury risk."},
    {"term": "flexibility", "sense": ["stretch", "stretching", "yoga", "muscles", "exercise", "fitness", "body",
                                      "joints", "workout", "improve"],
     "def": "Flexibility is how far your muscles and joints can stretch, like reaching your toes. Regular stretching, "
            "yoga and Pilates improve it, which helps posture and everyday movement."},
    {"term": "endurance", "aka": ["stamina"],
     "def": "Endurance (stamina) is your ability to keep going over time, whether running, cycling or climbing stairs. "
            "Steady cardio a few times a week, gradually lengthened, builds it."},
    {"term": "fitness assessment", "aka": ["fitness test"],
     "def": "A fitness assessment is a set of simple tests, like a timed run, push-ups, sit-and-reach and resting heart "
            "rate, that measures your starting fitness so you can set goals and track progress."},
]
