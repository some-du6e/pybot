"""Training asks with one narrow aspect that broader entries miss or answer with the wrong
aspect: which muscles a move works, breathing while lifting, whether a weight is too heavy or
too light, comparing yourself with others at the gym, heat or ice for workout soreness, shoes
for lifting, working out every day, and coming back after being sick (recovery.py's when_sick
keeps exercising while sick)."""

from ._shared import EXERCISE

# (phrases naming the move, muscles it works); the first row whose phrase is in the message wins,
# so longer names come before the shorter ones they contain.
_MUSCLES = [
    (("kettlebell swing",), "Kettlebell swings work your posterior chain, mostly glutes and hamstrings, with your lower "
                            "back, core and shoulders holding position, and done for time they're solid cardio too."),
    (("bench press", "chest press"), "The bench press works your chest most, plus the front of your shoulders and your "
                                     "triceps; a narrower grip shifts more of the work to your triceps."),
    (("overhead press", "shoulder press", "military press"),
     "The overhead press works your shoulders, mostly the front and side delts, plus your triceps and upper chest, "
     "with your core bracing hard when you press standing."),
    (("hip thrust", "glute bridge"), "Hip thrusts and glute bridges target your glutes more directly than almost any "
                                     "other move, with your hamstrings and core assisting."),
    (("mountain climber",), "Mountain climbers work your core and shoulders, which hold the plank, while your hip "
                            "flexors and quads drive your knees, so they're cardio and core in one."),
    (("jumping jack",), "Jumping jacks are mostly cardio, but they also work your calves, quads, glutes, outer hips and "
                        "shoulders as you jump and raise your arms."),
    (("rowing machine", "rower", "erg"), "A rowing machine works most of your body: your legs drive about 60% of each "
                                         "stroke, then your back, core, shoulders and arms finish the pull."),
    (("wall sit",), "Wall sits work your quads hardest, with your glutes, hamstrings and calves holding the position."),
    (("step up",), "Step-ups work your quads and glutes one leg at a time, with your hamstrings and calves helping and "
                   "your hip muscles keeping you steady."),
    (("pull up", "pullup", "chin up", "chinup"), "Pull-ups mainly work your lats, the wide muscles of your back, plus "
                                                 "your biceps, rear shoulders and the muscles between your shoulder "
                                                 "blades; chin-ups, palms facing you, use more biceps."),
    (("push up", "pushup"), "Push-ups work your chest, the front of your shoulders and your triceps, while your core "
                            "and glutes hold your body in a straight plank."),
    (("deadlift",), "Deadlifts work your whole back side: glutes, hamstrings and the muscles along your spine, plus your "
                    "lats, traps and grip, with your quads helping the bar off the floor."),
    (("squat", "squatting"), "Squats mainly work your quads and glutes, with your hamstrings, inner thighs and calves helping and "
                 "your core and lower back bracing to keep you upright."),
    (("lunge",), "Lunges work your quads and glutes most, with your hamstrings, calves and hip stabilizers working hard "
                 "to keep you balanced on one leg."),
    (("burpee",), "Burpees work nearly everything: legs and glutes on the jump, chest, shoulders and triceps on the "
                  "push-up and your core throughout, which is why they spike your heart rate."),
    (("plank",), "Planks work your deep core muscles and your six-pack muscle, plus your obliques, glutes and shoulders, "
                 "which all brace to keep you in a straight line."),
    (("crunch", "sit up", "situp"), "Crunches mainly work your rectus abdominis, the six-pack muscle, with your obliques "
                                    "helping; full sit-ups add your hip flexors."),
    (("row",), "Rows work your upper back, lats and rear shoulders and the muscles between your shoulder blades, with "
               "your biceps and forearms pulling and your core holding you steady."),
    (("cycling", "biking", "spin class", "spinning"), "Cycling mainly works your quads, glutes, hamstrings and calves, "
                                                      "plus your core for stability, with very little impact on your "
                                                      "joints."),
    (("swimming",), "Swimming works almost your whole body: shoulders, lats and arms pull, your core keeps you level and "
                    "your legs kick, with freestyle leaning most on your shoulders and back."),
    (("running", "jogging"), "Running works your quads, hamstrings, glutes, calves and hip flexors, with your core "
                             "keeping your trunk steady."),
]
_MOVES = sorted({p + s for names, _ in _MUSCLES for p in names for s in ("", "s", "es")})


def _muscles(turn, ctx):
    text = " %s " % turn.text
    for names, line in _MUSCLES:
        for n in names:
            if " %s " % n in text or " %ss " % n in text or " %ses " % n in text or " %sing " % n in text:
                return line
    return _MUSCLES[-1][1]


def _too_heavy(turn, ctx):
    if turn.wordset & {"light", "enough"}:
        return ("It's too light if you could easily do five or more extra reps at the end of a set. The last two or "
                "three reps should take real effort while your form stays clean, so when you finish your target "
                "with plenty left, go up about 5 to 10%.")
    return ("It's too heavy if your form breaks down: your back rounds, your knees cave in, you swing or bounce the "
            "weight, or you can't control it on the way down. Pick a load you can lift for your target reps with one "
            "or two left in the tank, and if you can't get 6 clean reps, drop it by 10 to 20%.")


_LIFT = ["lift", "lifting", "lifts", "weights", "weight training", "strength training", "weightlifting", "squat",
         "squats", "squatting", "deadlift", "deadlifts", "bench", "bench press", "press", "reps", "rep", "sets",
         "powerlifting"]

ENTRIES = [
    {"id": "fitness.moves.muscles_worked",
     "any": ["what muscles", "which muscles", "muscles does", "muscles do", "what muscle", "which muscle",
             "muscle groups", "muscles worked", "muscles used", "what does it work", "what do they work",
             "what part of the body", "what body parts", "which body parts", "target which", "what do squats work"],
     "also": [_MOVES],
     "not": ["dog", "dogs", "cat", "cats", "horse", "horses", "heart", "brain", "sore", "soreness", "pain", "hurt",
             "hurts", "cramp*", "pulled", "strain*", "tear", "torn", "anatomy class"],
     "answers": [_muscles],
     "ask": ""},

    {"id": "fitness.lift.breathing",
     "any": ["breathe", "breathing", "breath", "exhale", "inhale"],
     "also": [_LIFT],
     "not": ["run", "running", "swim*", "yoga", "meditat*", "asthma", "short of breath", "shortness", "chest pain",
             "dizzy", "heart", "sleep", "anxiety", "panic", "stress", "smoke", "smoking", "bad breath", "breath test",
             "dog", "cat", "baby"],
     "weight": 0.1,
     "answers": ["Breathe out as you push or pull the weight, the hard part, and in as you lower it, keeping a steady "
                 "rhythm instead of holding your breath through a set. For heavy squats and deadlifts, take a big "
                 "belly breath and brace your core before each rep, then breathe out near the top; skip the hold if "
                 "you have high blood pressure."],
     "ask": ""},

    {"id": "fitness.lift.too_heavy",
     "any": ["too heavy", "too much weight", "lifting too much", "too light", "heavy enough", "lifting enough",
             "light enough", "weight is too"],
     "also": [_LIFT + ["weight", "dumbbell", "dumbbells", "barbell", "kettlebell", "machine", "gym"],
              ["know", "tell", "sign", "signs", "how", "am i", "is it", "should i", "what"]],
     "not": ["backpack", "bag", "bags", "luggage", "suitcase", "baby", "carry", "carrying", "groceries", "dog", "cat",
             "pregnan*", "bmi", "body weight", "overweight", "lose weight", "losing weight", "weigh", "gained", "gain",
             "gaining", "blanket", "comforter", "duvet", "bike", "stroller"],
     "answers": [_too_heavy],
     "ask": ""},

    {"id": "fitness.gym.comparing",
     "any": ["comparing myself", "compare myself", "comparing me", "comparison", "everyone else is stronger",
             "everyone is stronger", "everyone is fitter", "everyone else is fitter", "others are stronger",
             "jealous", "envious", "not as strong as", "everyone else looks", "everyone looks"],
     "also": [["gym", "gyms", "weight room", "fitness class", "workout", "workouts", "working out", "lifting", "yoga",
               "running", "exercise", "exercising", "fitness"]],
     "not": ["school", "at work", "job", "kids", "child", "son", "daughter", "dating", "sibling*", "salary"],
     "answers": ["Most people at the gym are focused on their own sets, and everyone there started as a beginner. "
                 "Compare yourself only with your own log: write down your weights, reps or times and watch them "
                 "climb from week to week. Headphones, a written plan and quieter hours, like mid-morning or after "
                 "8 pm, make it feel much less exposed."],
     "ask": ""},

    {"id": "fitness.recovery.heat_or_ice",
     "any": ["ice", "icing", "heat", "heating pad", "hot bath", "warm bath", "ice bath*", "cold plunge*",
             "cold or hot", "hot or cold", "cold water"],
     "also": [["sore", "soreness", "doms", "aching", "achy", "stiff"],
              EXERCISE + ["run", "running", "lifting", "leg day", "after", "hike", "hiking"]],
     "not": ["injur*", "sprain*", "swollen", "swelling", "bruise*", "twisted", "rolled", "fell", "fall", "broke*",
             "fracture*", "sharp", "throat", "tooth", "teeth", "ear", "head", "headache", "period", "cramps", "baby",
             "dog", "dogs", "cat", "cats", "knee", "ankle", "wrist", "heat rash", "hot weather", "heat wave",
             "in the heat", "summer"],
     "weight": 0.05,
     "answers": ["For ordinary post-workout soreness, warmth works better: a warm bath, shower or heating pad for 15 to "
                 "20 minutes relaxes tight muscles and eases the ache. Save ice for a fresh injury with swelling. Ice "
                 "baths can dull soreness after a hard session, but taken regularly right after lifting they can "
                 "slow your muscle gains."],
     "ask": ""},

    {"id": "fitness.gear.lifting_shoes",
     "any": ["shoes", "shoe", "sneakers", "footwear", "barefoot", "lifting shoes", "weightlifting shoes",
             "squat shoes", "lifters"],
     "also": [_LIFT + ["weight lifting", "gym"]],
     "not": ["treadmill", "jogging", "marathon", "5k", "10k", "trail", "hiking", "walking", "tennis", "basketball",
             "court", "dance", "dancing", "zumba", "spin", "cycling", "running club", "dress shoes", "heels",
             "work shoes", "school shoes", "dog", "cat", "baby", "kids"],
     "weight": 0.1,
     "answers": ["You don't need special shoes to start: flat, firm-soled shoes like Converse or Vans, or socks where "
                 "the gym allows, give a stable base for squats and deadlifts. Avoid squishy running shoes for heavy "
                 "lifts, since the cushioning makes you wobble. Weightlifting shoes with a raised heel help if you "
                 "squat a lot or have stiff ankles."],
     "ask": ""},

    {"id": "fitness.gym.every_day",
     "any": ["every day", "everyday", "daily", "7 days a week", "seven days a week", "each day", "every single day"],
     "also": [EXERCISE + ["lift", "lifting", "train"],
              ["okay", "ok", "safe", "bad", "fine", "healthy", "good", "too much", "should i", "can i", "is it"]],
     "not": ["abs", "stretch*", "walk", "walking", "yoga", "steps", "dog", "dogs", "cat", "baby", "kids", "child",
             "vitamin*", "protein", "creatine", "supplement*", "eat", "eating", "coffee", "weigh", "weighing",
             "scale", "shower", "plank*", "push up*", "pushup*", "squats", "sauna", "run", "running", "routine",
             "routines", "plan", "ideas", "what is a good", "what are some", "suggest*", "recommend*", "minutes",
             "foam roll*", "massage"],
     "answers": ["Yes, if you vary it: moving every day is healthy, but working the same muscles hard every day leaves "
                 "no time to recover. Alternate hard and easy days, like strength one day and a walk, swim or yoga "
                 "the next, and give each muscle group about two days between tough sessions. Take an easier day "
                 "when you feel run down or your lifts start dropping."],
     "ask": ""},

    {"id": "fitness.return.after_illness",
     "any": ["after being sick", "after being ill", "after an illness", "after illness", "after a cold",
             "after the flu", "after flu", "after covid", "after having covid", "after a virus", "after a bug",
             "after a stomach bug", "after getting sick", "after i was sick", "since i was sick", "after i got sick",
             "recovering from a cold", "recovering from the flu", "recovering from covid", "now that i am better",
             "now that i feel better", "back after being sick"],
     "also": [EXERCISE + ["run", "running", "lift", "lifting", "train"]],
     "not": ["dog", "dogs", "cat", "cats", "baby", "kid", "kids", "child", "son", "daughter", "pregnan*", "surgery",
             "heart attack", "stroke", "cancer", "chemo*", "school", "at work", "call in"],
     "weight": 0.1,
     "answers": ["Wait until you've been fever-free for a day or two, then come back at about half your usual time "
                 "and intensity for the first few sessions, adding more as long as you feel fine the next day. Expect "
                 "a week or two to get back to normal, and after a fever or COVID, stop and see a doctor if you get "
                 "chest pain, a racing heart or unusual breathlessness."],
     "ask": ""},
]
