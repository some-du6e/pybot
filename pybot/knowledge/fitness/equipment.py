"""Workout equipment: starting a home gym, dumbbells vs barbells or kettlebells, which dumbbells and
what weight, kettlebell and resistance band workouts, jump ropes, cardio machines, and foam rollers
and massage guns for sore muscles. "What is a kettlebell?" belongs to the glossary."""

from ._shared import is_yesno

_COMPARE = ["difference", "differences", "vs", "versus", "compare", "compared", "comparison", "better than"]
_SPORTS = ["football", "soccer", "basketball", "baseball", "hockey", "tennis", "golf", "climbing", "camping",
           "hiking", "skiing", "snowboarding", "fishing", "cycling gear", "skateboard*", "surf*", "swimming",
           "baby", "kitchen", "cooking", "office", "studio", "camera", "photography", "music"]


def _jump_rope(turn, ctx):
    head = "Yes, jumping rope is one of the most efficient cardio workouts: " if is_yesno(turn) else \
        "Jumping rope is one of the most efficient cardio workouts: "
    return (head + "10 minutes burns about 100 to 150 calories and builds coordination and calf strength. Size the "
            "rope so the handles reach your armpits when you stand on the middle, stay on the balls of your feet "
            "and jump just an inch off the ground. Start with 30 seconds on, 30 seconds off for 10 minutes.")


ENTRIES = [
    {"id": "fitness.equip.home_gym",
     "any": ["home gym", "gym at home", "garage gym", "basement gym", "equipment", "gear"],
     "also": [["home", "house", "garage", "basement", "apartment", "spare room", "living room", "set up",
               "start", "starting", "build", "buy", "get", "need", "first"],
              ["gym", "workout", "workouts", "work out", "working out", "exercise", "exercises", "fitness",
               "training", "weights", "strength"]],
     "not": _COMPARE + _SPORTS + ["sore", "soreness", "recovery", "recover", "foam roller*", "massage gun*",
                                  "yoga", "pilates", "kids", "children", "or join a gym", "or a gym"],
     "answers": ["Start small: a pair of adjustable dumbbells, a few resistance bands, a yoga mat and a jump rope "
                 "cover almost every exercise for a few hundred dollars. Add a doorway pull-up bar and an "
                 "adjustable bench next, and a kettlebell for swings. A squat rack and barbell only make sense once "
                 "you're lifting heavy, and a treadmill or bike only if you'll really use it."]},

    {"id": "fitness.equip.dumbbell_vs_barbell",
     "any": ["barbell", "barbells"],
     "also": [["dumbbell", "dumbbells"]],
     "answers": ["Dumbbells are short handles you hold one in each hand, so each side works on its own; they're "
                 "easy to store, safe to use alone and great for beginners. Barbells are long bars, usually 20 kg "
                 "(45 lb), loaded with plates on both ends, so you can lift much heavier on squats, deadlifts and "
                 "bench presses, but you need a rack. For a first home gym, dumbbells are the more versatile buy."]},

    {"id": "fitness.equip.dumbbell_vs_kettlebell",
     "any": ["kettlebell", "kettlebells", "kettle bell", "kettle bells"],
     "also": [["dumbbell", "dumbbells"]],
     "not": ["barbell", "barbells"],
     "answers": ["Dumbbells are better for classic strength moves like presses, curls, rows and lunges, and they're "
                 "easier to learn. A kettlebell's weight hangs below the handle, which makes it ideal for swings, "
                 "cleans and snatches that build power and cardio fitness at the same time. If you buy one thing, "
                 "get adjustable dumbbells, then add a single kettlebell for swings."]},

    {"id": "fitness.equip.dumbbells",
     "any": ["dumbbell", "dumbbells", "hand weights", "free weights", "weights"],
     "also": [["what weight", "which weight", "how heavy", "how much weight", "weight to start", "starting weight",
               "kg", "lb", "lbs", "pound", "pounds", "buy", "get", "which", "best", "good", "brand", "brands",
               "recommend", "adjustable", "set of"]],
     "not": _COMPARE + ["barbell", "barbells", "kettlebell", "kettlebells", "machine", "machines", "lose",
                        "losing", "weight loss", "gain", "cardio", "baby", "luggage", "suitcase", "parcel", "package",
                        "scale", "scales"],
     "answers": ["Adjustable dumbbells save the most space and money: the Bowflex SelectTech 552 (5 to 52.5 lb, about "
                 "2 to 24 kg) and PowerBlock are popular picks, and cheaper spin-lock sets work fine. Most beginners "
                 "start with about 2 to 5 kg (5 to 12 lb) for arm moves like curls and presses and 5 to 10 kg (10 to "
                 "25 lb) for squats, lunges and rows: a weight where the last two of 10 to 12 reps feel hard."]},

    {"id": "fitness.equip.dumbbell_workout",
     "any": ["dumbbell", "dumbbells", "hand weights", "pair of weights", "set of weights"],
     "also": [["exercise", "exercises", "workout", "workouts", "routine", "moves", "do with", "use them",
               "what can i do", "full body", "train"]],
     "not": _COMPARE + ["barbell", "barbells", "kettlebell", "kettlebells", "machine", "machines", "what weight",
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
             "wedding band", "boy band", "rock band", "playlist", "songs"],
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
     "any": ["treadmill", "treadmills", "elliptical", "ellipticals", "exercise bike*", "stationary bike*",
             "spin bike*", "indoor bike*", "rowing machine*", "rower", "cardio machine*", "peloton", "pelotons"],
     "also": [["buy", "get", "which", "best", "better", "or", "vs", "versus", "worth", "home", "should i",
               "recommend", "good", "choose", "pick", "difference"]],
     "not": ["app", "apps", "repair", "fix", "broken", "noise", "noisy", "squeak*", "belt", "clean"],
     "answers": ["A treadmill suits walkers and runners and burns the most calories, but it's big, loud and pricey. "
                 "An exercise bike is quieter, smaller and easier on your knees, and a rowing machine works your "
                 "legs, back and arms at once and often folds away. Ellipticals are the most joint-friendly. Pick "
                 "the one you'll enjoy using, since that's the one you'll keep using."]},

    {"id": "fitness.equip.soreness",
     "any": ["sore", "soreness", "doms", "aching muscles", "achy muscles", "muscle ache*", "muscles ache",
             "muscles are aching", "tight muscles", "muscle knots", "knots", "foam roller", "foam rollers",
             "foam rolling", "massage gun", "massage guns", "theragun", "percussion massager"],
     "also": [["workout", "workouts", "work out", "working out", "exercise", "exercising", "gym", "training",
               "lifting", "leg day", "muscle", "muscles", "legs", "arms", "recover", "recovery", "relieve",
               "equipment", "tool", "tools", "gadget", "device", "use", "buy", "worth", "help", "helps"]],
     "not": ["throat", "sore throat", "cold", "flu", "sick", "fever", "tooth", "teeth", "gums", "eyes", "ear",
             "ears", "knee", "knees", "ankle", "ankles", "wrist", "wrists", "joint", "joints", "shin", "shins",
             "foot", "feet", "heel", "heels", "chest", "back pain", "lower back", "neck", "head", "headache",
             "stomach", "breast", "nipple", "sore loser", "dog", "dogs", "cat", "cats", "horse", "baby"],
     "answers": ["A foam roller is the best-value tool: roll each sore muscle slowly for 30 to 60 seconds, pausing "
                 "on tender spots, which eases tightness and boosts blood flow. A massage gun like the Theragun Mini "
                 "does the same with less effort, and a lacrosse ball gets into knots in your glutes and shoulders. "
                 "Light movement such as a 20-minute walk, water and sleep help the soreness fade in 2 or 3 days."]},
]
