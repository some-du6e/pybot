"""Narrow lifting asks that the broad gym entries answer too generally: setting up a machine,
spotting, sets and reps for muscle growth, how often to do full-body sessions, rest between
sessions for the same muscles, training while sore, and progress the scale does not show.

Each entry needs the specific ask (seat height, a spotter's hands, the same muscle group), not
just the context sentence ("I'm new to the gym"), which gym.py's broad entries keep."""

from ._shared import EXERCISE

_MACHINE = ["machine", "machines", "chest press", "leg press", "lat pulldown", "lat pull down", "leg extension*",
            "leg curl*", "shoulder press", "seated row", "pec deck", "cable machine", "smith machine", "hack squat",
            "hamstring curl*", "pulldown"]
_NOT_MACHINE = ["washing machine*", "coffee machine*", "sewing machine*", "slot machine*", "vending machine*",
                "time machine", "machine learning", "bread machine*", "ice machine*", "answering machine*",
                "espresso machine*", "car seat", "bike seat", "toilet seat", "office chair", "desk chair", "treadmill"]

_SETUP = {
    "chest press": ("Sit with your back flat on the pad and move the seat until the handles are level with "
                    "mid-chest, around nipple height. If your elbows end up above your shoulders, drop the seat a "
                    "notch; if you're pushing from your belly, raise it. Start with the handles just in front of "
                    "your chest so you feel a light stretch there, not in your shoulders."),
    "leg press": ("Set the backrest so your knees bend to about 90 degrees at the bottom with your feet hip-width "
                  "in the middle of the platform. Keep your lower back and hips flat on the pad, and stop just "
                  "short of locking your knees at the top."),
    "leg extension": ("Move the back pad until your knees line up with the machine's pivot point, often marked with "
                      "a colored dot, and set the ankle pad on your lower shins just above your feet. Lift with a "
                      "smooth 2-second rise and lower slowly."),
    "leg curl": ("Line your knees up with the machine's pivot point and set the ankle pad just above your heels, "
                 "not on your calves. Keep your hips pressed down and curl smoothly without jerking the weight."),
    "lat pulldown": ("Set the thigh pad so it holds your legs snugly with your feet flat on the floor, then grip the "
                     "bar a little wider than your shoulders and pull it to your upper chest, leaning back only "
                     "slightly."),
    "shoulder press": ("Adjust the seat until the handles start at about shoulder height, with your elbows just below "
                       "your shoulders. Keep your back against the pad and press up without locking your elbows."),
    "seated row": ("Set the seat or chest pad so the handles are level with your lower chest when your arms are "
                   "straight. Sit tall, pull your elbows back past your ribs and squeeze your shoulder blades "
                   "together."),
}
_SETUP_ALIASES = [("chest press", "chest press"), ("leg press", "leg press"), ("leg extension", "leg extension"),
                  ("leg curl", "leg curl"), ("hamstring curl", "leg curl"), ("lat pulldown", "lat pulldown"),
                  ("lat pull down", "lat pulldown"), ("pulldown", "lat pulldown"), ("shoulder press", "shoulder press"),
                  ("seated row", "seated row")]


def _machine_setup(turn, ctx):
    text = turn.text
    for name, key in _SETUP_ALIASES:
        if name in text:
            return _SETUP[key]
    return ("Most machines follow one rule: line up the joint that moves with the machine's pivot point, often "
            "marked with a colored dot, then raise or lower the seat until the handles or pads meet you at mid-range, like chest "
            "height for a press. There's usually a diagram on the machine, and staff are happy to show you.")


def _spotting(turn, ctx):
    words = turn.wordset
    if words & {"ask", "asking", "stranger", "strangers", "someone", "somebody"} and not words & {"he", "she", "my"}:
        return ("Just ask someone resting between sets: Could you give me a spot? Five reps, help only if it stalls. "
                "Most regulars are glad to. Tell them how many reps you're going for and whether you want a lift-off, "
                "and offer to return the favor.")
    if words & {"squat", "squats", "squatting"}:
        return ("For a squat, the spotter stands close behind you and follows you down and up with their arms under "
                "yours, ready to hug your torso and help you stand if you stall. Safety bars set just below your "
                "lowest point are the safer backup when you lift alone.")
    if words & {"dumbbell", "dumbbells"}:
        return ("For dumbbell presses, the spotter kneels or stands behind your head and helps at your wrists, not "
                "your elbows, so the weights can't tip toward your face. Agree on a signal first, and they should only "
                "help enough to keep the weights moving.")
    return ("Your spotter stands behind the bench at your head with feet planted and holds both hands a couple of "
            "inches below the bar, between yours, one palm up and one down so it can't roll away. Agree on a cue "
            "like 'take it' first. If the bar stalls, they lift just enough to keep it moving and guide it back "
            "into the rack.")


def _beyond_scale(turn, ctx):
    words = turn.wordset
    body = ("The scale often stalls for a few weeks when you start training, because you add muscle and your "
            "muscles hold extra water while you lose fat. Better signs are your lifts going up, a tape measure "
            "around your waist and hips every few weeks, how your clothes fit, and monthly photos in the same "
            "light.")
    if words & {"normal", "usual", "common"}:
        body = "Yes, that's normal. " + body
    elif words & {"wrong", "worried", "worry", "failing", "mistake"}:
        body = "Probably not. " + body
    if words & {"eating", "eat", "diet", "dieting", "calories", "food", "meals", "portions"}:
        body += (" If it still hasn't moved after another month, log your food for a week: drinks, oils and "
                 "snacks often hide a few hundred calories a day.")
    return body

def _need_spotter(turn, ctx):
    words = turn.wordset
    if words & {"dumbbell", "dumbbells"}:
        return ("Usually not: with dumbbells you can lower them to your chest and drop them to the sides if a rep "
                "fails, so most people press them alone. A spotter helps when you go really heavy, and they should "
                "help at your wrists, not your elbows.")
    if words & {"squat", "squats", "squatting"}:
        return ("Not if you squat inside a rack or cage with its safety pins an inch or two under the bottom of "
                "your squat: a failed rep then means sitting down and resting the bar on the pins. With no safeties, "
                "get a spotter, or keep every set a couple of reps shy of failure.")
    return ("For a barbell bench press, have a spotter or safety arms whenever you push near failure. On your "
            "own, bench inside a rack with the arms an inch or two under your lowest point, leave the collars off "
            "so you can tip the plates off, and stop a rep or two before failure. Dumbbell presses are a safe solo "
            "option.")


ENTRIES = [
    {"id": "fitness.lift.machine_setup",
     "any": ["adjust the seat", "adjusting the seat", "adjust the machine", "adjusting the machine", "seat height",
             "seat position", "seat setting*", "set the seat", "setting the seat", "adjust the pad", "the right height",
             "right setting*", "set up the machine", "setting up the machine", "set up a machine", "pivot point",
             "how high should the seat", "where should the seat", "seat be", "adjust it", "adjust them", "set it up"],
     "also": [_MACHINE],
     "not": _NOT_MACHINE,
     "answers": [_machine_setup],
     "ask": ""},

    {"id": "fitness.lift.spotting",
     "any": ["spot me", "spotting me", "spotter", "spotters", "spot someone", "spotting someone", "spot him",
             "spot her", "spot you", "spot them", "give me a spot", "for a spot", "spotting", "spot my",
             "how to spot", "how do i spot", "how do you spot", "spot for me", "spot for him", "spot for her",
             "spot for someone", "spot each other", "spot for each other"],
     "also": [["bench", "bench press", "benching", "squat", "squats", "lift", "lifting", "bar", "barbell",
               "dumbbell", "dumbbells", "weights", "weight", "gym", "press", "reps", "rep", "set", "sets"]],
     "not": ["period", "periods", "pregnan*", "bleeding", "blood", "bird*", "trainspotting", "train spotting",
             "spot on", "spot the difference", "parking spot", "blind spot", "sweet spot", "hot spot", "spot clean*",
             "spotting a lie", "noticed spotting", "light spotting", "acne", "pimple*", "skin", "rash", "dog", "dogs", "what is spotting",
             "what does spotting mean", "what is a spotter", "meaning"],
     "answers": [_spotting],
     "ask": ""},

    {"id": "fitness.muscle.sets_reps_growth",
     "any": ["how many sets", "how many reps", "how many repetitions", "sets and reps", "reps and sets",
             "number of sets", "number of reps", "rep range", "how much volume", "sets per week"],
     "also": [["build muscle", "building muscle", "gain muscle", "grow", "growing", "growth", "bigger", "size",
               "hypertrophy", "mass", "muscle", "muscles", "bulk", "toned", "arms", "biceps", "chest", "legs"]],
     "not": ["tennis", "volleyball", "badminton", "dishes", "lego", "concert", "band", "dj", "kids", "child",
             "children", "piano", "guitar"],
     "answers": ["Do 3 sets per exercise with a weight you can lift 6 to 15 times, stopping a rep or two short of "
                 "failure, and hit each muscle in two or three sessions a week for about 10 to 20 hard sets in total. "
                 "If nothing is changing, add a little weight or a rep each week and eat about 1.6 g of protein per "
                 "kg of body weight daily."],
     "ask": ""},

    {"id": "fitness.lift.full_body_often",
     "any": ["full body", "total body", "whole body", "full body workout*", "full body session*",
             "full body routine*", "full body training", "full body day*", "total body workout*"],
     "also": [["how often", "how many times", "how many days", "how many sessions", "times a week", "days a week",
               "times per week", "days per week", "every day", "everyday", "daily", "back to back", "in a row",
               "each week", "a week", "per week"],
              EXERCISE + ["routine", "routines", "session", "sessions", "circuit", "circuits", "lifting"]],
     "not": ["massage", "scan", "lotion", "moisturi*", "wash", "sunscreen", "swimsuit", "costume", "photo",
             "pillow", "shave", "waxing", "check up", "checkup", "mri"],
     "answers": ["Two or three full-body workouts a week is plenty, on non-consecutive days like Monday, Wednesday and "
                 "Friday, so each muscle gets about two days to recover. In 20 to 30 minutes, do 2 or 3 rounds of 4 "
                 "or 5 compound moves such as squats, push-ups, rows, lunges and a plank, and make it a little harder "
                 "each week."],
     "ask": ""},

    {"id": "fitness.recovery.same_muscle",
     "any": ["same muscle", "same muscles", "same muscle group*", "same body part*", "between workouts",
             "between sessions", "between lifting sessions", "between strength sessions", "how long should i rest",
             "how long to rest", "how long do i need to rest", "how many rest days", "how much rest", "rest days",
             "rest day", "how long to recover", "recover between", "two days in a row", "consecutive days",
             "back to back days", "48 hours", "train legs again", "every other day"],
     "also": [["lift", "lifting", "lifts", "weights", "weight training", "strength", "strength training", "gym",
               "muscle", "muscles", "legs", "arms", "chest", "leg day", "workout", "workouts", "work out",
               "train", "training", "exercise", "exercises"]],
     "not": ["between sets", "rest between sets", "run", "runs", "running", "runner", "marathon", "dog", "dogs",
             "puppy", "cat", "baby", "work week", "school", "injur*", "surgery", "sick", "cold", "flu", "pregnan*",
             "what is a rest day", "what are rest days"],
     "answers": ["Leave each muscle group one to two days between hard sessions, so legs on Monday and Thursday works "
                 "well. You can still train on the days between by switching to upper body or core, and if your legs "
                 "are very sore, make that day easy walking or cycling instead."],
     "ask": ""},

    {"id": "fitness.recovery.sore_train_or_rest",
     "any": ["work out or rest", "workout or rest", "work out or take", "train or rest", "exercise or rest",
             "rest or work out", "rest or train", "still work out", "still workout", "still exercise", "still train",
             "still go to the gym", "still lift", "work out while sore", "work out when sore", "workout while sore",
             "exercise while sore", "train while sore", "lift while sore", "train through", "work through",
             "skip the gym", "skip my workout", "take a rest day", "take a day off", "push through",
             "should i rest", "keep working out", "keep training", "keep lifting", "keep exercising"],
     "also": [["sore", "soreness", "doms", "aching", "ache", "achy", "stiff"]],
     "not": ["throat", "sore throat", "cold", "flu", "sick", "fever", "tooth", "teeth", "back pain", "knee", "knees",
             "ankle", "ankles", "shin", "shins", "injur*", "sprain*", "sharp pain", "eyes", "ear", "ears",
             "dog", "dogs", "horse", "baby", "period", "cramps"],
     "answers": ["If it's the usual next-day ache, keep moving: work a different body part, or do 20 to 30 minutes of "
                 "walking or easy cycling, which often loosens you up. Rest instead if you can barely move, it lasts "
                 "more than three or four days, or you feel sharp or joint pain. It eases as your body adapts, usually "
                 "within a few weeks."],
     "ask": ""},

    {"id": "fitness.progress.beyond_scale",
     "any": ["scale has not budged", "scale has not moved", "scale is not moving", "scale will not budge",
             "scale does not move", "scale is stuck", "scale has not changed", "scale is not changing",
             "scale is the same", "scale has not gone down", "scale is not going down", "scale barely moved",
             "scale has barely", "same on the scale", "number on the scale", "making progress", "making any progress",
             "any progress", "seeing progress", "see progress", "besides the scale", "other than the scale",
             "without a scale", "without the scale", "instead of the scale", "non scale", "measure progress",
             "track progress", "tell if i am", "know if i am", "know if it is working", "tell if it is working"],
     "also": [["scale", "scales", "weigh", "weighing", "weighed", "weigh in", "weigh ins", "my weight", "lost weight",
               "lose weight", "losing weight", "lost any weight", "weight loss"],
              EXERCISE + ["lifting", "lift", "eating better", "eating healthier", "diet", "dieting", "cardio",
                          "running", "progress"]],
     "not": ["dog", "dogs", "cat", "cats", "baby", "kitchen scale", "luggage", "suitcase", "fish", "piano", "music",
             "scale model", "pay scale", "richter"],
     "answers": [_beyond_scale],
     "ask": ""},

    {"id": "fitness.lift.need_spotter",
     "any": ["need a spotter", "need a spot", "need someone to spot", "spotter necessary", "without a spotter",
             "without a spot", "no spotter", "bench alone", "bench press alone", "lift alone", "lifting alone",
             "squat alone", "bench by myself", "lift by myself", "lifting by myself", "squat by myself",
             "bench on my own", "lift on my own", "lifting on my own", "squat on my own", "safe to bench",
             "safely bench", "bench safely", "train alone", "training alone"],
     "also": [["bench", "bench press", "benching", "squat", "squats", "squatting", "dumbbell", "dumbbells", "barbell",
               "press", "lift", "lifting", "heavy", "weights"]],
     "not": ["motivat*", "lonely", "friends", "boring", "period", "pregnan*"],
     "weight": 0.05,
     "answers": [_need_spotter],
     "ask": ""},
]
