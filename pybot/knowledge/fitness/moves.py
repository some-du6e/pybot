"""Basic moves and body parts: squat, push-up, plank and lunge form, and exercises for the core,
glutes and back. "What is a squat?" belongs to the glossary (pybot/glossary/fitness_sports.py)."""

from ._shared import EXERCISE, PAIN

_FORM = ["form", "proper", "properly", "correct", "correctly", "technique", "how to", "how do i", "how do you",
         "how should", "right way", "the right", "safely", "tips", "mistakes", "wrong"]
_SHAPE = ["stronger", "strong", "strength", "tone", "toned", "toning", "build", "firm", "firmer", "muscle",
          "muscles", "routine", "train my", "work my", "target"]

ENTRIES = [
    {"id": "fitness.moves.squat",
     "any": ["squat", "squats", "squatting"],
     "also": [_FORM + ["knees", "deep", "depth", "heels", "lower back"]],
     "not": ["squat rack", "squat racks", "squatter", "squatters", "squatting in", "property", "house",
             "building", "toilet"],
     "answers": ["Stand with your feet shoulder-width apart and your toes turned slightly out. Push your hips back "
                 "and bend your knees as if sitting into a chair, keeping your chest up, your weight in your heels "
                 "and your knees tracking over your toes. Go down until your thighs are about parallel to the floor, "
                 "then drive back up through your heels. Practice with a chair behind you at first."]},

    {"id": "fitness.moves.push_up",
     "any": ["push up", "push ups", "press up", "press ups"],
     "also": [_FORM + ["can not", "unable", "even one", "a single", "more", "better", "improve", "increase",
                       "build up", "beginner", "beginners", "knees", "first", "how many", "struggle",
                       "struggling", "hard", "difficult", "get better", "weak"]],
     "not": ["bra", "bras", "price", "prices", "rates", "push up the"],
     "answers": ["Place your hands a little wider than your shoulders, keep your body in a straight line from head "
                 "to heels by squeezing your glutes and abs, and lower until your chest is a fist's height from the "
                 "floor with your elbows at about 45 degrees. If that's too hard, start with your hands on a counter "
                 "or bench, or on your knees, and do 3 sets of as many good reps as you can every other day."]},

    {"id": "fitness.moves.plank",
     "any": ["plank", "planks", "planking"],
     "also": [_FORM + ["how long", "hold", "holding", "longer", "seconds", "minutes", "hips", "back", "shaking",
                       "shake", "improve", "better", "every day", "daily", "benefits", "good for"]],
     "not": ["wood", "wooden", "floor", "floors", "flooring", "walk the plank", "pirate", "pirates", "deck",
             "laminate", "boards", "lumber"],
     "answers": ["Rest on your forearms with your elbows under your shoulders and your legs straight behind you, then "
                 "hold a straight line from head to heels: squeeze your glutes, brace your abs and don't let your "
                 "hips sag or pike up. Start with 3 holds of 20 to 30 seconds and add 5 to 10 seconds each week. A "
                 "solid 60-second plank with good form beats a sloppy 3-minute one."]},

    {"id": "fitness.moves.lunge",
     "any": ["lunge", "lunges", "lunging"],
     "also": [_FORM + ["knees", "knee", "balance", "wobbly"]],
     "not": ["lunch"],
     "answers": ["Stand tall, take a long step forward and lower your back knee toward the floor until both knees "
                 "are bent at about 90 degrees, with your front knee over your ankle, not past your toes. Keep "
                 "your chest up and your weight in your front heel, then push back to standing. If your balance "
                 "wobbles, try reverse lunges or hold a wall, and start with 2 or 3 sets of 8 to 10 per leg."]},

    {"id": "fitness.moves.core",
     "any": ["abs", "core", "six pack", "6 pack", "stomach", "belly", "tummy", "midsection", "abdominal",
             "abdominals", "obliques", "love handles"],
     "also": [EXERCISE + _SHAPE + ["flat", "flatter", "defined", "crunches", "sit ups"]],
     "not": ["fat", "lose", "losing", "weight", "bloat", "bloated", "bloating", "upset", "sick", "core values",
             "core subjects", "apple core", "core memory", "core memories", "processor", "cpu", "cores", "hardcore",
             "core curriculum", "core skills", "core strength of", "team", "company", "business", "brand",
             "principles", "stomach bug", "stomach flu", "acid", "food", "eat", "eating", "full stomach",
             "empty stomach", "belly button", "pregnant", "pregnancy", "dog", "dogs", "cat", "cats", "ache",
             "aches", "nausea", "nauseous", "throw up", "vomit*"] + PAIN,
     "answers": ["Planks, dead bugs, bird dogs and side planks build a strong core safely, and glute bridges support "
                 "it from below. Once those feel easy, add bicycle crunches, leg raises, mountain climbers and "
                 "Russian twists. Do 3 rounds of 3 or 4 moves, 30 to 45 seconds each, two or three times a week. "
                 "Visible abs depend mostly on body fat, so diet and overall exercise matter as much as crunches."]},

    {"id": "fitness.moves.glutes",
     "any": ["glutes", "glute", "butt", "booty", "bum", "buttocks", "backside", "hip thrust", "hip thrusts"],
     "also": [EXERCISE + _SHAPE + ["grow", "bigger", "lift", "lifted", "round", "rounder", "shape", "perky"]],
     "not": ["pain in the butt", "kick butt", "bum bag", "cigarette", "sciatica", "jeans", "leggings", "pants",
             "shorts", "dog", "dogs", "baby", "diaper", "rash", "fat", "lose", "losing"] + PAIN,
     "answers": ["Glute bridges and hip thrusts are the top glute builders, followed by squats, Romanian deadlifts, "
                 "reverse lunges, step-ups and banded side steps or clamshells. Do 3 sets of 10 to 15 reps two or "
                 "three times a week, squeeze hard at the top of every rep, and add weight or a resistance band as "
                 "they get easier. Expect visible changes over 2 to 3 months."]},

    {"id": "fitness.moves.back",
     "any": ["back exercise*", "exercises for my back", "exercises for the back", "exercises for your back",
             "back workout*", "back muscles", "back strength", "strengthen my back", "strengthen your back",
             "strengthening my back", "stronger back", "strong back", "upper back", "back day", "posture",
             "lats"],
     "also": [EXERCISE + _SHAPE + ["improve", "better", "fix", "correct"]],
     "not": ["yoga", "pose", "poses", "sleep", "sleeping", "dog", "dogs", "cat", "cats", "horse", "chair",
             "desk", "office", "sit all day", "sitting all day", "lower back"] + PAIN,
     "answers": ["Rows are the heart of back training: dumbbell rows, seated cable rows or band rows, plus the lat "
                 "pulldown or assisted pull-ups at the gym. At home, add supermans, bird dogs, reverse flys and band "
                 "pull-aparts. Do 3 sets of 10 to 15 reps two or three times a week, pulling with your shoulder "
                 "blades rather than your arms. A stronger upper back helps your posture too."]},

    {"id": "fitness.moves.back_pain",
     "any": ["back pain", "lower back", "sore back", "backache", "back ache", "stiff back", "bad back",
             "my back hurts", "my back aches"],
     "also": [["exercise", "exercises", "exercising", "stretch", "stretches", "stretching", "workout",
               "workouts", "work out", "strengthen", "yoga", "pilates", "moves", "movement"]],
     "not": ["dog", "dogs", "cat", "cats", "horse", "pregnant", "pregnancy", "fell", "fall", "accident",
             "car crash", "numb", "numbness", "tingling", "kidney"],
     "answers": ["Gentle movement usually helps more than rest. Try cat-cow, knee-to-chest and child's pose "
                 "stretches, pelvic tilts, bird dogs and glute bridges, 10 slow reps or 20 to 30-second holds "
                 "each, plus a daily walk. Strengthening your core and glutes takes load off your lower back. See a "
                 "doctor if the pain is severe, runs down your leg or lasts more than a few weeks."]},
]
