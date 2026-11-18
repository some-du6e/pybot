"""Why the body does what it does during exercise: "Why do we sweat when we exercise?", "Why do
we breathe faster when we run?", "Why do my muscles get sore?", "Why is it important to warm up?".
These are the grade-school sports and exercise questions; the how-to asks (how to warm up, how
to ease soreness) live in the other fitness files, so every entry here needs a why-word."""

_WHY = ["why", "how come", "what makes", "what causes", "what is the reason", "reason", "reasons", "explain why"]
_ACTIVE = ["exercise", "exercises", "exercising", "work out", "working out", "workout", "workouts", "run", "running",
           "runs", "jog", "jogging", "sport", "sports", "train", "training", "swim", "swimming", "climb", "climbing",
           "cycle", "cycling", "active", "physical activity", "practice", "gym"]

ENTRIES = [
    {"id": "fitness.science.sweat",
     "any": ["sweat", "sweating", "sweats", "sweaty", "perspire", "perspiring", "perspiration"],
     "also": [_WHY],
     "not": ["sweater*", "sweatshirt*", "sweatpants", "sweat stain*", "no sweat", "night sweat*", "cold sweat*",
             "dog", "dogs", "cat", "cats", "hot flash*", "menopause", "anxiety", "nervous", "at night", "in bed",
             "while sleeping", "in my sleep", "when i sleep"],
     "answers": ["Sweating is how your body cools down. Working muscles make a lot of heat, so your brain tells sweat "
                 "glands in your skin to release water, and as it evaporates it carries heat away. That's why you sweat "
                 "more on hot, humid days and need to drink water when you exercise."]},
    {"id": "fitness.science.breathing",
     "any": ["breathe faster", "breathing faster", "breathe harder", "breathing harder", "breathe heavily",
             "breathing heavily", "breathe hard", "breathing hard", "out of breath", "pant", "panting", "short of breath",
             "breathe more", "breathing rate"],
     "also": [_WHY, _ACTIVE],
     "not": ["asthma", "dog", "dogs", "cat", "cats", "chest pain", "anxiety", "panic"],
     "answers": ["When you exercise, your muscles burn more fuel, so they need much more oxygen and make more carbon "
                 "dioxide to get rid of. Your brain speeds up your breathing to bring in oxygen and breathe out carbon "
                 "dioxide faster, while your heart pumps harder to carry it around your body."]},
    {"id": "fitness.science.heart_rate",
     "any": ["heart beat* faster", "heart beat* fast", "heart beat* harder", "heartbeat* faster", "heart rate go* up",
             "heart rate increase*", "heart rate rise*", "heart pound*", "heart race*", "heart racing", "heart pump* faster",
             "heart speed* up"],
     "also": [_WHY, _ACTIVE],
     "not": ["anxiety", "panic", "caffeine", "coffee", "chest pain", "palpitation*", "dog", "dogs", "cat", "cats"],
     "answers": ["Working muscles need more oxygen and fuel, so your heart beats faster and harder to pump more blood "
                 "to them, rising from about 60 to 100 beats a minute at rest to 150 or more in hard exercise. Regular "
                 "exercise makes your heart stronger, so it pumps more blood with each beat and your resting heart rate "
                 "drops."]},
    {"id": "fitness.science.tired",
     "any": ["get tired", "gets tired", "feel tired", "getting tired", "get exhausted", "get worn out", "run out of energy",
             "tire out", "tired out", "muscle fatigue", "muscles fatigue", "fatigue"],
     "also": [_WHY, _ACTIVE],
     # "tired and run down" is worn out, not a run
     "not": ["all the time", "every day", "always tired", "after eating", "after lunch", "in the afternoon", "sleep",
             "dog", "dogs", "cat", "cats", "baby", "pregnan*", "work", "job", "run down", "winter"],
     "answers": ["Muscles tire when they use up their quick energy stores and build up waste faster than your blood "
                 "can clear it, and in hard efforts they also run short of oxygen. Rest, water and food refill the "
                 "energy, and regular training lets your heart and muscles work longer before you tire."]},
    {"id": "fitness.science.sore_why",
     "any": ["sore", "soreness", "achy", "aching", "ache", "doms"],
     "also": [_WHY, ["muscle", "muscles", "exercise", "exercising", "workout", "work out", "working out", "after the gym",
                     "lifting", "running", "after running", "training"]],
     "not": ["throat", "sore throat", "eyes", "tooth", "teeth", "stomach", "head", "headache", "dog", "dogs", "cat", "cats",
             "how do i", "how can i", "how to", "what can i do", "get rid", "relieve", "ease", "help with", "treat",
             "speed up", "prevent"],
     "weight": 0.1,
     "answers": ["Muscles get sore a day or two after hard or new exercise, called DOMS, because the effort causes tiny "
                 "tears in the muscle fibers, and repairing them causes swelling and stiffness. It's normal and fades in "
                 "a few days, and the rebuilt muscle is stronger, so the same workout hurts less next time."]},
    {"id": "fitness.science.warm_up_why",
     "any": ["warm up", "warming up", "warm ups", "warmup", "warmups", "warm-up"],
     "also": [["why", "important", "importance", "point of", "purpose", "need to", "reason", "reasons", "necessary",
               "really need", "matter", "benefit", "benefits", "how come"]],
     "not": ["car", "engine", "food", "oven", "leftovers", "soup", "pizza", "milk", "house", "room", "voice", "singing",
             "sing", "how do i", "how to", "how should i", "how long", "what should", "what are some", "best warm",
             "good warm", "examples", "routine", "exercises for"],
     "answers": ["Warming up gets your body ready for harder work: it raises your heart rate and breathing and sends "
                 "more blood to your muscles, making them warmer and more flexible, so they work better and are less "
                 "likely to strain or tear. Five to ten minutes of light jogging plus moves like leg swings and arm "
                 "circles is enough."]},
    {"id": "fitness.science.stretch_why",
     "any": ["stretch", "stretching", "stretches"],
     "also": [["why", "important", "importance", "point of", "purpose", "reason", "reasons", "necessary", "benefit",
               "benefits", "good for you", "how come", "really need"]],
     "not": ["fabric", "jeans", "shoes", "canvas", "pants", "shirt", "sweater", "dough", "budget", "money", "stretch marks",
             "pregnan*", "how do i", "how to", "how long", "what are some", "best stretch*", "good stretch*",
             "examples", "routine", "dog", "dogs", "cat", "cats"],
     "answers": ["Stretching keeps your muscles and joints flexible, so you can move through your full range of motion "
                 "and are less likely to pull a muscle, and it helps you cool down and relax after exercise. Gentle "
                 "moving stretches suit a warm-up, and stretches held for 20 to 30 seconds work best afterward."]},
    {"id": "fitness.science.stronger",
     "any": ["get stronger", "make you stronger", "makes you stronger", "make your muscles stronger", "muscles stronger",
             "build muscle", "builds muscle", "muscles grow", "muscle grow*", "make muscles bigger", "muscles bigger",
             "get strong"],
     "also": [["how", "why", "what happens", "how come"],
              ["exercise", "exercising", "workout", "lifting", "weights", "weight training", "training", "work out",
               "working out", "push ups", "strength"]],
     "not": ["what exercises", "which exercises", "best exercises", "how do i", "how can i", "how should i", "routine",
             "plan", "dog", "dogs", "cat", "cats"],
     "answers": ["Hard exercise, especially lifting weights or your body weight, puts stress on your muscles that "
                 "causes tiny bits of damage. Your body repairs the fibers and makes them thicker and stronger, using "
                 "protein from your food and rest, so the muscle can handle more next time; your bones and heart get "
                 "stronger with exercise too."]},
    {"id": "fitness.science.body_effects",
     "any": ["what happens to your body", "what happens to my body", "what happens to our body", "what happens to the body",
             "what happens in your body", "what does exercise do to", "how does exercise affect", "effects of exercise",
             "effect of exercise", "exercise affect the body", "exercise affects the body"],
     "also": [["exercise", "exercising", "work out", "working out", "workout", "run", "running", "physical activity"]],
     "not": ["stop exercising", "quit", "skip", "smoking", "drinking", "alcohol", "fasting"],
     "answers": ["When you exercise, your heart beats faster and you breathe harder to get more oxygen to your muscles, "
                 "your temperature rises so you sweat to cool down, and your muscles burn stored sugar and fat for "
                 "energy. Your brain also releases endorphins that lift your mood, and over time exercise strengthens "
                 "your heart, lungs, muscles and bones."]},
    {"id": "fitness.science.cramps",
     "any": ["cramp", "cramps", "cramping", "charley horse"],
     "also": [_WHY + ["what are", "what is a", "what is"]],
     "not": ["period", "periods", "menstrual", "stomach", "pregnan*", "dog", "dogs", "cat", "cats", "how do i", "how to",
             "how can i", "stop", "prevent", "get rid", "at night", "in bed", "while sleeping", "in my sleep"],
     "answers": ["A cramp is a muscle suddenly and painfully tightening, most often in the calf or foot, usually because "
                 "the muscle is tired, you've lost water and salts through sweat, or you didn't warm up. Gently "
                 "stretching and rubbing the muscle eases it, and drinking water and warming up help prevent them; in "
                 "water, float on your back and stretch the leg until it passes."]},
    {"id": "fitness.science.running_shoes",
     "any": ["running shoes", "runners wear", "special shoes", "athletic shoes", "sports shoes"],
     "also": [_WHY + ["do i need", "do you need", "need special", "matter"]],
     "not": ["which", "best", "brand", "brands", "buy", "recommend", "how often", "replace", "how long", "clean"],
     "answers": ["Running shoes are cushioned to absorb the impact of each step, which is two to three times your body "
                 "weight, and they support your foot and grip the ground, helping prevent sore knees, shins and feet. "
                 "Getting them fitted and replacing them every 300 to 500 miles keeps that protection."]},
    {"id": "fitness.science.team_sports_why",
     "any": ["team sport*", "playing on a team", "being on a team", "playing in a team", "being part of a team"],
     "also": [["benefit", "benefits", "good for", "why", "important", "importance", "advantages", "teach", "learn",
               "what do kids get"]],
     # "What are some team sports?" is a list ask, but "what are some benefits of team sports?" is this one.
     "not": ["what are some team sport*", "what are some good team sport*", "what are some fun team sport*",
             "which", "list", "examples", "popular", "best team sports", "work", "office", "job"],
     "answers": ["Team sports build fitness and coordination, and they teach teamwork, communication, leadership and "
                 "how to handle winning and losing. Kids who play them tend to gain confidence, make friends and stay "
                 "more active as they grow up."]},
    {"id": "fitness.science.muscles_running",
     "any": ["muscles"],
     "also": [["run", "running", "jog", "jogging", "sprint", "sprinting"], ["what", "which", "use", "used", "work", "works"]],
     "not": ["sore", "pull*", "strain*", "stretch*", "hurt*", "pain", "cramp*", "build", "strengthen", "exercises for"],
     "answers": ["Running mainly uses your leg muscles: the quadriceps on the front of your thighs, the hamstrings on the "
                 "back, your glutes and your calves, with your hip flexors lifting each leg. Your core keeps you upright "
                 "and your arms and shoulders help you balance, while your heart and lungs work hard too."]},
]
