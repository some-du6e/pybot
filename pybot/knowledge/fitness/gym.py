"""The gym: a first routine, which machines to use, leg and upper-body exercises, sets and reps,
how often to train, a first visit, gym nerves, choosing a gym, trainers, and cardio vs weights."""

from ._shared import EXERCISE, PAIN

_GYM = ["gym", "gyms", "weight room", "fitness center", "fitness centre", "health club", "leisure centre"]
_MACHINE = ["machine", "machines", "leg press", "leg curl", "leg extension", "chest press", "lat pulldown",
            "cable machine", "smith machine"]
_NOT_MACHINE = ["washing machine*", "coffee machine*", "sewing machine*", "slot machine*", "vending machine*",
                "time machine", "machine learning", "bread machine*", "ice machine*", "answering machine*"]
_LEGS = ["legs", "leg", "leg day", "lower body", "thighs", "quads", "quadriceps", "hamstring", "hamstrings",
         "calves", "calf muscles", "calf raises"]
_UPPER = ["arms", "arm", "biceps", "bicep", "triceps", "tricep", "upper body", "shoulders", "chest exercise*",
          "chest workout*", "chest muscles", "chest day", "my chest", "pecs"]
_BODY_NOT = ["stretch", "stretches", "stretching", "flexibility", "stiff", "restless", "veins", "varicose",
             "cellulite", "shave", "shaving", "wax", "waxing", "hair", "skin", "tattoo", "tattoos", "leggings",
             "jeans", "pants", "shorts", "sleeve", "sleeves", "dress", "shirt", "chicken", "dog", "dogs", "cat",
             "cats", "puppy", "table", "chair", "fat", "flabby", "slim", "slimmer", "thinner", "lose", "losing",
             "leg room", "legroom", "chest of drawers", "chest freezer", "toy chest", "treasure chest", "cold",
             "cough", "an arm and a leg"]


def _pick(machine_text, other_text):
    """Answer with the machine version when the message is about gym machines."""
    def answer(turn, ctx):
        words = turn.wordset
        if words & {"machine", "machines"}:
            return machine_text
        if words & {"gym", "gyms"} and not words & {"without", "home", "no", "skip", "instead"}:
            return machine_text
        return other_text
    return answer


def _cardio_vs_weights(turn, ctx):
    if turn.wordset & {"lose", "losing", "loss", "fat", "burn", "burns", "slim", "calories"}:
        return ("For fat loss, both help and work best together: cardio burns more calories during the "
                "session, while strength training builds muscle that raises what you burn all day and makes sure "
                "the weight you lose is fat, not muscle. A good week is 2 or 3 strength sessions plus 2 or 3 "
                "cardio sessions, alongside a modest calorie deficit.")
    return ("If you do both in one session, start with whichever matters most to your goal while you're fresh: "
            "lift first for strength or muscle, then finish with 10 to 20 minutes of cardio, or run or bike first "
            "if endurance is the goal. For general fitness, a 5-minute easy warm-up, then weights, then cardio "
            "works well, and splitting them onto different days is fine too.")


ENTRIES = [
    {"id": "fitness.gym.beginner",
     "any": _GYM + ["lifting weights", "lift weights", "lifted weights", "weightlifting", "weight lifting",
                    "weight training",
                    "strength training", "resistance training", "free weights"],
     "also": [["beginner", "beginners", "new to", "i am new", "first time", "for the first time", "just started",
               "just joined", "just signed up", "starting out", "start", "started", "starting", "get started",
               "getting started", "where to begin", "where do i begin", "where do i start", "never been",
               "never lifted", "never done", "basic", "basics", "routine", "plan", "program", "what should i do",
               "what exercises", "which exercises", "good exercise*", "exercises should i"]],
     "not": _LEGS + _UPPER + _MACHINE + ["abs", "core", "glutes", "glute", "back exercise*", "back muscles",
             "etiquette", "nervous", "anxious", "anxiety", "intimidat*", "scared", "afraid", "embarrass*",
             "self conscious", "what to bring", "what should i bring", "what to wear", "what should i wear", "bag",
             "membership", "join a", "joining a", "choose a gym", "choosing a gym", "pick a gym", "trainer",
             "eat", "eating", "food", "diet", "protein", "supplement*", "creatine", "sore", "soreness",
             "motivated", "motivation", "headphones", "earbuds", "music", "playlist", "shoes", "sneakers",
             "clothes", "outfit", "outfits", "how often", "how many days", "how many times", "how many reps",
             "how many sets", "sets and reps", "or at home", "or home", "at home or", "cardio or",
             "or cardio", "near me"] + PAIN,
     "answers": ["Start with three full-body sessions a week on non-consecutive days. Warm up with 5 to 10 minutes "
                 "on the treadmill or bike, then do 3 sets of 10 to 12 reps of a few basics: goblet squats or the "
                 "leg press, chest press or push-ups, lat pulldown or seated row, dumbbell Romanian deadlifts and a "
                 "plank. Choose a weight where the last two reps feel hard, and add a little each week."]},

    {"id": "fitness.gym.legs",
     "any": _LEGS,
     "also": [EXERCISE + _MACHINE + ["stronger", "strength", "tone", "toned", "build", "muscle", "muscles",
                                     "train my", "routine"]],
     "not": _BODY_NOT + _NOT_MACHINE + PAIN + ["sore", "soreness", "ache", "aching", "achy", "tired", "heavy",
                                               "swelling"],
     "answers": [_pick(
         "Start with the leg press, the best all-round machine for your quads and glutes, then the seated leg "
         "curl for your hamstrings, the leg extension for the front of your thighs and the calf raise machine. "
         "Do 2 or 3 sets of 10 to 12 reps on each with a weight that feels hard by the last few reps, and line "
         "the machine's pivot up with your knee before you start.",
         "Squats, lunges and glute bridges are the big three for strong legs, and they need no equipment. Add "
         "step-ups on a stair or bench, wall sits, calf raises on a step and dumbbell Romanian deadlifts for "
         "your hamstrings. Do 3 sets of 10 to 15 reps two or three times a week, and hold dumbbells or a "
         "kettlebell once bodyweight gets easy.")]},

    {"id": "fitness.gym.upper_body",
     "any": _UPPER,
     "also": [EXERCISE + _MACHINE + ["stronger", "strength", "tone", "toned", "build", "muscle", "muscles",
                                     "bigger", "definition", "routine"]],
     "not": _BODY_NOT + _NOT_MACHINE + PAIN + ["sore", "soreness", "ache", "aching", "tired", "heavy",
                                               "pull up", "pull ups", "push up", "push ups", "pushup", "pushups"],
     "answers": [_pick(
         "For your upper body, use the chest press, lat pulldown, seated cable row and shoulder press machines, "
         "plus the cable station for bicep curls and tricep pushdowns. Do 2 or 3 sets of 10 to 12 reps each, set "
         "the seat so the handles start at chest or shoulder height, and pull with your back, not your arms, on "
         "the pulldown and row.",
         "Push-ups and chair dips work your chest, shoulders and triceps anywhere. With dumbbells or a "
         "resistance band, add bicep curls, overhead presses, bent-over rows and lateral raises: 3 sets of 10 to "
         "15 reps, two or three times a week. Pick a weight where the last few reps are hard but your form stays "
         "clean, and add a doorway pull-up bar when you're ready.")]},

    {"id": "fitness.gym.machines",
     "any": ["machine", "machines"],
     "also": [_GYM + ["workout", "workouts", "exercise", "exercises", "weight", "weights", "strength", "fitness"]],
     "not": _LEGS + _UPPER + _NOT_MACHINE + ["treadmill*", "elliptical*", "bike", "bikes", "rowing", "rower",
                                             "cardio", "free weight*", "dumbbell*", "barbell*", "kettlebell*",
                                             "buy", "home gym"],
     "answers": ["Machines are a good place to start because they guide the movement for you. A simple beginner "
                 "circuit is the leg press, seated leg curl, chest press, lat pulldown, seated row and shoulder "
                 "press, 2 or 3 sets of 10 to 12 reps each. Most machines have a diagram on the side: adjust the "
                 "seat first, start light, and ask the staff for the free induction most gyms offer."]},

    {"id": "fitness.gym.free_weights_vs_machines",
     "any": ["machine", "machines"],
     "also": [["free weight", "free weights", "dumbbell", "dumbbells", "barbell", "barbells"]],
     "not": _NOT_MACHINE,
     "answers": ["Machines are easier for beginners: they guide the movement, so you can learn and train safely on "
                 "your own. Free weights like dumbbells and barbells make your stabilizing muscles work too and "
                 "carry over better to everyday lifting and sport, but take more technique. Most people do best "
                 "with a mix: start on machines, then add dumbbell and barbell basics like squats, presses and "
                 "rows as you gain confidence."]},

    {"id": "fitness.gym.sets_reps",
     "any": ["how many reps", "how many sets", "how many repetitions", "sets and reps", "reps and sets",
             "number of reps", "number of sets", "rep range", "rest between sets", "rest in between sets",
             "between sets", "how many times should i lift", "how heavy should i lift", "heavy or light"],
     "not": ["tennis", "volleyball", "badminton", "tv", "television", "dishes", "lego", "sheets"],
     "answers": ["For most goals, do 3 sets of 8 to 12 reps with a weight that makes the last two reps hard, "
                 "resting 60 to 90 seconds between sets. For pure strength, go heavier for 3 to 6 reps with 2 to 3 "
                 "minutes of rest; for endurance, go lighter for 15 to 20 reps with 30 to 60 seconds. Once you can "
                 "do the top of the range with good form, add a little weight."]},

    {"id": "fitness.gym.how_often",
     "any": ["how often should i exercise", "how often should i work out", "how often should i workout",
             "how often should i go to the gym", "how often should i train", "how often should i lift",
             "how often do i need to", "how often should you", "how many days a week", "how many times a week",
             "how many days per week", "how many times per week", "how many workouts", "how much exercise",
             "how much physical activity", "how long should i exercise", "how long should i work out",
             "how long should my workout*", "how long should a workout", "how long should workouts",
             "how long should i spend at the gym", "work out every day", "workout every day", "exercise every day",
             "train every day", "gym every day", "work out everyday", "exercise everyday", "exercise daily",
             "work out daily", "enough exercise"],
     "also": [EXERCISE + ["physical activity", "active", "cardio", "lift", "train"]],
     "not": ["kids", "kid", "children", "child", "my son", "my daughter", "teen", "teens", "teenager",
             "teenagers", "toddler", "year old", "year olds", "dog", "dogs", "puppy", "cat", "cats", "rest day*",
             "eat", "protein",
             "calories", "water", "sleep", "steps", "stretch*", "run", "running", "walk", "walking", "yoga",
             "pilates", "swim", "swimming", "plank", "abs", "core"],
     "answers": ["Aim for at least 150 minutes of moderate cardio a week, like 30 minutes of brisk walking five "
                 "days a week, or 75 minutes of vigorous exercise such as running, plus strength training for all "
                 "major muscles on 2 or more days. As a beginner, 3 or 4 sessions of 30 to 45 minutes is plenty. "
                 "Moving every day is fine, but give a muscle group a rest day after a hard session."]},

    {"id": "fitness.gym.first_visit",
     "any": ["etiquette", "what to bring", "what should i bring", "what do i bring", "what to pack",
             "what should i pack", "what to wear", "what should i wear", "what do i wear", "what do people wear",
             "unwritten rules", "gym rules", "first day", "first visit", "first session"],
     "also": [_GYM],
     "not": ["nervous", "anxious", "intimidat*", "scared", "afraid", "embarrass*", "self conscious",
             "job", "office", "school", "wedding", "interview"],
     "answers": ["Bring a water bottle, a small towel, a padlock for the locker and headphones, and wear "
                 "comfortable, breathable workout clothes with supportive trainers. On the gym floor, wipe down "
                 "equipment after you use it, put weights back on the rack, don't sit on a machine between sets "
                 "while others wait, and keep phone calls off the floor. Ask the staff for a quick tour on your "
                 "first visit."]},

    {"id": "fitness.gym.nervous",
     "any": ["nervous", "intimidated", "intimidating", "intimidates", "anxious about going", "anxious at",
             "gym anxiety", "scared", "afraid", "embarrassed", "embarrassing", "self conscious", "awkward",
             "judged", "judging me", "people staring", "people will stare", "out of place", "uncomfortable"],
     "also": [_GYM + ["fitness class", "fitness classes", "exercise class", "exercise classes", "workout class",
                      "workout classes"]],
     "not": ["help with", "helps with", "for anxiety", "for my anxiety", "depression", "dog", "dogs", "puppy",
             "my child", "my son", "my daughter"] + PAIN,
     "answers": ["Almost everyone feels that way at first, and most people are too focused on their own workout to "
                 "notice yours. Go at a quiet time like mid-morning or early afternoon, bring a written plan so "
                 "you're never wandering, start with the machines and cardio area, and wear headphones. Book the "
                 "free induction most gyms offer, or bring a friend for the first few visits."]},

    {"id": "fitness.gym.choose",
     "any": ["gym membership", "gym memberships", "join a gym", "joining a gym", "choose a gym", "choosing a gym",
             "pick a gym", "picking a gym", "find a gym", "finding a gym", "good gym", "right gym", "which gym",
             "a new gym", "look for in a gym", "sign up for a gym", "signing up for a gym", "best gym"],
     "not": ["near me", "nearby", "around here", "in my area", "open now", "today", "or at home", "or work out at home",
             "or home", "at home or", "home workouts or", "cancel", "cancelling", "canceling"],
     "answers": ["Pick the gym closest to your home or work, since convenience decides whether you'll keep going. "
                 "Visit at the time you'd train to see how crowded it is, and check the opening hours, equipment, "
                 "classes and cleanliness. Ask about joining fees, contract length and how to cancel, and use a free "
                 "day pass first. Budget chains like Planet Fitness or PureGym cover the basics for about $10 to "
                 "$25 a month."]},

    {"id": "fitness.gym.vs_home",
     "any": ["gym or", "or a gym", "or the gym", "or join a gym", "or go to the gym", "or going to the gym",
             "gym vs", "gym versus", "home or", "at home or", "home vs", "home versus"],
     "also": [["home", "at home", "home workout", "home workouts"], ["gym", "gyms"]],
     "answers": ["It comes down to what you'll stick with. Home workouts are free, private and save travel time, "
                 "and a few dumbbells, bands and a mat go a long way. A gym gives you heavy weights, machines, "
                 "classes and a place that puts you in workout mode, which many people find more motivating. Plenty "
                 "of people start at home and join a gym once they want to lift heavier."]},

    {"id": "fitness.gym.personal_trainer",
     "any": ["personal trainer", "personal trainers", "fitness trainer", "fitness trainers", "fitness coach",
             "gym trainer", "pt session", "pt sessions", "personal training"],
     "not": ["dog", "dogs", "puppy", "horse", "become a", "becoming a", "how to become", "career", "certified",
             "certification", "job", "salary", "gift"],
     "answers": ["A personal trainer is most worth it at the start: even 3 to 5 sessions teach you safe form on the "
                 "main lifts and leave you with a plan you can follow alone. Look for a recognized certification "
                 "such as NASM, ACE or ACSM, ask about their experience with beginners and your goals, and book a "
                 "trial session first. Expect roughly $40 to $100 an hour; small-group training costs less."]},

    {"id": "fitness.gym.cardio_vs_weights",
     "any": ["cardio"],
     "also": [["weights", "weight training", "strength training", "lifting", "lift weights", "lifting weights",
               "resistance training", "strength workout*", "weightlifting", "weight lifting", "strength"]],
     "answers": [_cardio_vs_weights]},
]
