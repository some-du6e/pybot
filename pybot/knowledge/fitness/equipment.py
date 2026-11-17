"""Workout equipment: starting a home gym, which dumbbells and what weight, dumbbell, kettlebell and
resistance band workouts, jump ropes, cardio machines, and foam rollers and massage guns for sore
muscles. "What is a kettlebell?" belongs to the glossary and "dumbbells vs barbells" to the
compare module."""

import re

from ._shared import is_yesno

_COMPARE = ["difference", "differences", "vs", "versus", "compare", "compared", "comparison", "better than"]
_SPORTS = ["football", "soccer", "basketball", "baseball", "hockey", "tennis", "golf", "climbing", "camping",
           "hiking", "skiing", "snowboarding", "fishing", "cycling gear", "skateboard*", "surf*", "swimming",
           "baby", "kitchen", "cooking", "office", "studio", "camera", "photography", "music"]


_BODY = ["arm", "arms", "biceps", "triceps", "shoulders", "chest", "back muscles", "upper body", "leg", "legs",
         "lower body", "glutes", "butt", "abs", "core"]
_MACHINES = ["treadmill", "treadmills", "elliptical", "ellipticals", "exercise bike*", "stationary bike*",
             "spin bike*", "indoor bike*", "rowing machine*", "rower", "peloton", "pelotons"]


def _soreness(turn, ctx):
    tools = ("Get a foam roller first: roll each sore muscle slowly for 30 to 60 seconds, pausing on tender spots, "
             "to ease tightness and get blood moving. A massage gun like the Theragun Mini does the same with less "
             "effort, and a lacrosse ball digs into knots in your glutes and shoulders.")
    if is_yesno(turn) or turn.wordset & {"normal", "usual", "supposed"}:
        return ("Yes, that's normal: it's called DOMS (delayed onset muscle soreness), and it peaks 24 to 72 hours "
                "after a new or harder workout, then fades as your body adapts over a couple of weeks. Keep moving "
                "gently, with a walk or easy bike ride, drink water and sleep well; a foam roller helps too. Sharp "
                "or one-sided pain is different and worth getting checked.")
    return tools + " Light movement such as a 20-minute walk, water and sleep help the soreness fade in 2 or 3 days."


def _jump_rope(turn, ctx):
    head = "Yes, jumping rope is one of the most efficient cardio workouts: " if is_yesno(turn) else \
        "Jumping rope is one of the most efficient cardio workouts: "
    return (head + "10 minutes burns about 100 to 150 calories and builds coordination and calf strength. Size the "
            "rope so the handles reach your armpits when you stand on the middle, stay on the balls of your feet "
            "and jump just an inch off the ground. Start with 30 seconds on, 30 seconds off for 10 minutes.")


_BALL_SIZE = re.compile(r"\b(size|sizes|sized|how big|what diameter|how tall|my height|cm|inch|inches)\b")


def _stability_ball(turn, ctx):
    """A size ask leads with the size chart; other asks lead with the moves."""
    moves = ("Try ball crunches, forearm planks on the ball, hamstring curls (lie on your back with your heels on "
             "the ball and roll it toward you), wall squats with the ball behind your back, and back extensions "
             "over the ball.")
    if _BALL_SIZE.search(turn.text):
        return ("Go by your height, so your knees sit at about 90 degrees when you sit on it: a 55 cm ball if "
                "you're under about 5 ft 4 (163 cm), 65 cm from 5 ft 4 to 5 ft 11 (163 to 180 cm), and 75 cm if "
                "you're 6 ft (183 cm) or taller. Pick an anti-burst ball and pump it until it's firm but gives a "
                "little when you sit.")
    return (moves + " Choose a size that puts your knees at about 90 degrees when you sit on it: 55 cm under "
            "about 5 ft 4 (163 cm), 65 cm up to 5 ft 11 (180 cm) and 75 cm above that.")


ENTRIES = [
    {"id": "fitness.equip.home_gym",
     "any": ["home gym", "gym at home", "garage gym", "basement gym", "equipment", "gear"],
     "also": [["home", "house", "garage", "basement", "apartment", "spare room", "living room", "set up",
               "start", "starting", "build", "buy", "get", "need", "first"],
              ["gym", "workout", "workouts", "work out", "working out", "exercise", "exercises", "fitness",
               "training", "weights", "strength"]],
     "not": _COMPARE + _SPORTS + ["sore", "soreness", "recovery", "recover", "foam roller*", "massage gun*",
                                  "yoga", "pilates", "kids", "children", "or join a gym", "or a gym",
                                  # "a workout at home without equipment" wants bodyweight moves (fitness.home)
                                  "without equipment", "no equipment", "without any equipment", "bodyweight",
                                  "body weight", "does not require", "do not require", "does not need",
                                  "do not need", "without much", "without a lot of", "not much equipment",
                                  "not a lot of equipment", "little equipment", "minimal equipment",
                                  "little or no equipment", "less equipment", "without weights", "no weights"],
     "answers": ["Start small: a pair of adjustable dumbbells, a few resistance bands, a yoga mat and a jump rope "
                 "cover almost every exercise for a few hundred dollars. Add a doorway pull-up bar and an "
                 "adjustable bench next, and a kettlebell for swings. A squat rack and barbell only make sense once "
                 "you're lifting heavy, and a treadmill or bike only if you'll really use it."]},

    {"id": "fitness.equip.dumbbells",
     "any": ["dumbbell", "dumbbells", "hand weights", "free weights", "weights"],
     "also": [["what weight", "which weight", "how heavy", "how much weight", "weight to start", "starting weight",
               "kg", "lb", "lbs", "pound", "pounds", "buy", "get", "which", "best", "good", "brand", "brands",
               "recommend", "adjustable", "set of"]],
     "not": _COMPARE + _BODY + ["workout", "workouts", "exercise", "exercises", "routine", "barbell", "barbells",
                                "kettlebell", "kettlebells", "machine", "machines", "lose",
                        "losing", "weight loss", "gain", "cardio", "baby", "luggage", "suitcase", "parcel", "package",
                        "scale", "scales", "fishing", "blanket", "curtain", "curtains", "tire", "tires", "wheel"],
     "answers": ["Adjustable dumbbells save the most space and money: the Bowflex SelectTech 552 (5 to 52.5 lb, about "
                 "2 to 24 kg) and PowerBlock are popular picks, and cheaper spin-lock sets work fine. Most beginners "
                 "start with about 2 to 5 kg (5 to 12 lb) for arm moves like curls and presses and 5 to 10 kg (10 to "
                 "25 lb) for squats, lunges and rows: a weight where the last two of 10 to 12 reps feel hard."]},

    {"id": "fitness.equip.dumbbell_workout",
     "any": ["dumbbell", "dumbbells", "hand weights", "pair of weights", "set of weights"],
     "also": [["exercise", "exercises", "workout", "workouts", "routine", "moves", "do with", "use them",
               "what can i do", "full body", "train"]],
     "not": _COMPARE + _BODY + ["barbell", "barbells", "kettlebell", "kettlebells", "machine", "machines", "what weight",
                        "which weight", "how heavy", "how much weight", "buy", "brand", "brands"],
     "answers": ["With a pair of dumbbells you can train your whole body: goblet squats, lunges and Romanian "
                 "deadlifts for your legs, bent-over rows for your back, floor presses and shoulder presses for "
                 "your chest and shoulders, and bicep curls and tricep extensions for your arms. Pick 5 or 6 of "
                 "these and do 3 sets of 10 to 12 reps, two or three times a week."]},

    {"id": "fitness.equip.kettlebell",
     "any": ["kettlebell", "kettlebells", "kettle bell", "kettle bells"],
     "also": [["exercise", "exercises", "workout", "workouts", "moves", "routine", "use", "using", "weight",
               "start", "beginner", "beginners", "size", "heavy", "kg", "pound", "pounds", "lb", "swing",
               "swings", "train", "training"]],
     "not": ["dumbbell", "dumbbells", "barbell", "barbells"],
     "answers": ["Master the kettlebell swing first: hinge at the hips and snap them forward so the bell floats to "
                 "chest height, with your arms just guiding it. Then add goblet squats, single-arm rows, presses "
                 "and Turkish get-ups. Most beginners start with 8 to 12 kg (18 to 26 lb) and stronger lifters 12 "
                 "to 16 kg; a good session is 5 rounds of 15 swings, 10 squats and 8 rows per arm."]},

    {"id": "fitness.equip.resistance_bands",
     "any": ["resistance band*", "exercise band*", "workout band*", "loop band*", "mini band*", "therabands",
             "theraband", "elastic band*"],
     "also": [["exercise", "exercises", "workout", "workouts", "work out", "use", "using", "moves", "good",
               "worth", "effective", "strength", "train", "training", "routine", "fitness", "resistance"]],
     "not": ["music", "concert", "wedding", "rubber bands for", "hair", "watch", "tracker", "fitbit", "garmin",
             "wedding band", "boy band", "rock band", "playlist", "songs", "braces", "orthodont*", "teeth", "office",
             "craft", "crafts"],
     "answers": ["Bands work your whole body: banded squats, glute bridges and side steps for your legs, rows and "
                 "pull-aparts for your back, chest presses with the band behind you, and bicep curls and overhead "
                 "presses for your arms. Do 3 sets of 12 to 15 slow reps. A set of 3 to 5 bands of different "
                 "strengths costs about $20 to $30 and fits in a drawer, so they're great for home and travel."]},

    {"id": "fitness.equip.jump_rope",
     "any": ["jump rope", "jump ropes", "jumping rope", "skipping rope", "skip rope"],
     "also": [["exercise", "workout", "workouts", "cardio", "good", "fitness", "how long", "how to", "start",
               "beginner", "calories", "worth", "effective", "routine"]],
     "not": ["school", "class", "classes", "meal", "meals", "breakfast", "skipping work"],
     "answers": [_jump_rope]},

    {"id": "fitness.equip.cardio_machines",
     "any": _MACHINES + ["cardio machine*"],
     "also": [["buy", "get", "which", "best", "better", "or", "vs", "versus", "worth", "home", "should i",
               "recommend", "good", "choose", "pick", "difference"]],
     "not": ["workout", "workouts", "routine", "session", "sessions", "intervals", "how long should i", "how to use",
             "use it", "use my", "get the most", "app", "apps", "repair", "fix", "broken", "noise", "noisy",
             "squeak*", "belt", "clean", "crew",
             "boat", "regatta", "olympic", "olympics"],
     "answers": ["A treadmill suits walkers and runners and burns the most calories, but it's big, loud and pricey. "
                 "An exercise bike is quieter, smaller and easier on your knees, and a rowing machine works your "
                 "legs, back and arms at once and often folds away. Ellipticals are the most joint-friendly. Pick "
                 "the one you'll enjoy using, since that's the one you'll keep using."]},

    {"id": "fitness.equip.machine_workouts",
     "any": _MACHINES,
     "also": [["workout", "workouts", "routine", "session", "sessions", "intervals", "how long should i",
               "how to use", "use it", "use my", "using my", "get the most", "plan", "program", "more often"]],
     "not": ["buy", "buying", "worth", "which", "repair", "fix", "broken", "noise", "app", "apps", "crew", "boat"],
     "answers": ["Warm up for 5 minutes at an easy pace, then try intervals: 1 minute hard, where talking is tough, "
                 "and 2 minutes easy, repeated 6 to 8 times, before a 5-minute cool-down. On other days go steady for "
                 "30 to 45 minutes at a pace where you can still chat. Raise the resistance or incline, not just the "
                 "speed, to make your legs work harder, and aim for three sessions a week."]},

    {"id": "fitness.equip.stability_ball",
     "any": ["stability ball*", "exercise ball*", "swiss ball*", "yoga ball*", "balance ball*", "fitness ball*",
             "on an exercise ball", "on a stability ball", "with an exercise ball", "with a stability ball",
             "on a yoga ball", "on a swiss ball"],
     "also": [["exercise", "exercises", "workout", "workouts", "use", "using", "moves", "do with", "do on",
               "routine", "core", "abs", "size", "what size", "sit on", "sitting on"]],
     "not": ["dog", "dogs", "cat", "cats", "pregnan*", "labor", "birth", "desk chair", "office chair"],
     "answers": [_stability_ball]},

    {"id": "fitness.equip.soreness",
     "any": ["sore", "soreness", "doms", "aching muscles", "achy muscles", "muscle ache*", "muscles ache",
             "muscles are aching", "tight muscles", "muscle knots", "foam roller", "foam rollers",
             "foam rolling", "massage gun", "massage guns", "theragun", "percussion massager"],
     "also": [["workout", "workouts", "work out", "working out", "exercise", "exercising", "gym", "training",
               "lifting", "leg day", "muscle", "muscles", "legs", "arms", "recover", "recovery", "relieve",
               "equipment", "tool", "tools", "gadget", "device", "use", "buy", "worth", "help", "helps"]],
     "not": ["throat", "sore throat", "cold", "flu", "sick", "fever", "tooth", "teeth", "gums", "eyes", "ear",
             "ears", "knee", "knees", "ankle", "ankles", "wrist", "wrists", "joint", "joints", "shin", "shins",
             "foot", "feet", "heel", "heels", "chest", "back pain", "lower back", "neck", "head", "headache",
             "stomach", "breast", "nipple", "sore loser", "dog", "dogs", "cat", "cats", "horse", "baby"],
     "answers": [_soreness]},
]
