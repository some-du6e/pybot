"""Stretching and flexibility: getting more flexible, stretches before and after a workout, and
stretches and movement for people who sit at a desk all day."""

from ._shared import PAIN


def _routine(turn, ctx):
    words = turn.wordset
    if words & {"morning", "mornings", "wake", "waking"}:
        return ("A 5 to 10-minute morning routine wakes your body up: 5 slow cat-cows, a child's pose, a standing "
                "forward fold, a low lunge for each hip, a doorway chest stretch and slow neck and shoulder rolls, "
                "holding each for 20 to 30 seconds and breathing deeply. Doing it before you check your phone "
                "makes it easy to remember.")
    if "before" in words and "after" not in words:
        return ("Before a workout, skip long static holds and do 5 minutes of dynamic stretches instead: leg "
                "swings, arm circles, hip circles, walking lunges and torso twists, 10 each, which warm up your "
                "muscles and joints. Save the 20 to 30-second holds for afterwards, when your muscles are warm and "
                "stretch more easily.")
    return ("After a workout, while your muscles are warm, hold each of these for 20 to 30 seconds per side: a "
            "standing quad stretch, a hamstring stretch, a calf stretch against the wall, a kneeling hip flexor "
            "stretch and a doorway chest stretch. Before a workout, do dynamic moves like leg swings, arm circles "
            "and walking lunges instead. Breathe slowly and never bounce.")


ENTRIES = [
    {"id": "fitness.stretch.flexibility",
     "any": ["flexibility", "inflexible", "touch my toes", "touch your toes", "the splits", "limber",
             "tight hamstrings", "tight hips", "flexible", "mobility"],
     "also": [["flexibility", "inflexible", "touch my toes", "touch your toes", "the splits", "limber",
               "tight hamstrings", "tight hips", "stretch", "stretches", "stretching", "exercise", "exercises",
               "workout", "workouts", "yoga", "pilates", "muscle", "muscles", "body", "toes", "hamstring",
               "hamstrings", "hip", "hips", "legs", "splits", "joints", "stiff", "physically", "gymnast*",
               "dancer", "dancing", "martial arts", "fitness"]],
     "not": ["at work", "work life", "work from home", "remote", "hours", "team", "company", "partner",
             "relationship", "parenting", "kids", "children", "bedtime", "social mobility", "upward mobility",
             "economic mobility", "flexible hours", "flexible schedule*", "flexible time", "flexible working", "flexible job*",
             "flexible work", "flexible with", "flexible dates", "flexible budget", "flexible plan*",
             "flexible ticket*", "flexible booking", "flexible rate", "schedule", "job", "boss", "employer",
             "career", "budget", "flight", "flights", "ticket", "tickets", "spending", "diet", "dog", "dogs",
             "cat", "cats", "scooter", "wheelchair", "mobility aid*", "mobility scooter*", "deadline",
             "deadlines", "neck"] + PAIN,
     "answers": ["Stretch for 10 minutes most days, ideally after exercise or a warm shower when your muscles are "
                 "warm, and hold each stretch for 20 to 30 seconds without bouncing. Good ones to start with are a "
                 "seated hamstring stretch, a kneeling hip flexor stretch, a standing quad stretch, a calf stretch "
                 "against the wall and the butterfly stretch. Yoga or Pilates twice a week speeds things up, and "
                 "most people see progress in 4 to 6 weeks."]},

    {"id": "fitness.stretch.routine",
     "any": ["stretch", "stretches", "stretching", "stretch routine"],
     "also": [["before", "after", "workout", "workouts", "work out", "working out", "exercise", "exercises",
               "exercising", "run", "running", "gym", "lifting", "training", "routine", "good", "best", "beginner",
               "beginners", "muscles", "legs", "hamstring", "hamstrings", "hip", "hips", "body", "should i",
               "which", "what are some", "morning", "every day", "daily"]],
     "not": ["flexibility", "flexible", "the truth", "stretch marks", "stretchy", "stretch my budget",
             "stretch money", "stretch my money", "stretch the", "a stretch", "home stretch", "stretch of",
             "this stretch", "that stretch", "final stretch", "jeans", "fabric",
             "shoes", "leather", "sweater", "pregnant", "pregnancy", "back pain", "lower back", "desk", "office",
             "sitting all day", "sit all day", "yoga", "dog", "dogs", "cat", "cats", "canvas", "dough",
             "neck"] + PAIN,
     "answers": [_routine]},

    {"id": "fitness.stretch.cool_down",
     "any": ["cool down", "cooldown", "cooling down", "cool off after", "wind down after"],
     "also": [["workout", "workouts", "work out", "working out", "exercise", "exercising", "run", "running",
               "gym", "training", "lifting", "hiit", "after", "best way", "how", "should i", "routine"]],
     "not": ["warm up and", "and warm up", "difference", "dog", "dogs", "car", "engine", "room", "house",
             "laptop", "computer", "argument", "angry"],
     "answers": ["Spend 5 to 10 minutes winding down: walk or pedal easily until your breathing and heart rate "
                 "settle, then hold static stretches for 20 to 30 seconds each for the muscles you worked, like "
                 "your quads, hamstrings, calves, hips and chest. Finish with a few slow, deep breaths and a drink "
                 "of water."]},

    {"id": "fitness.stretch.desk",
     "any": ["desk", "desk job", "sitting all day", "sit all day", "sitting for long", "sit for long",
             "sitting for hours", "sit for hours", "office job", "at my computer", "in front of a computer",
             "sedentary", "sitting at work", "chair all day", "sitting down all day"],
     "also": [["stretch", "stretches", "stretching", "exercise", "exercises", "exercising", "workout",
               "workouts", "work out", "active", "move", "moving", "movement", "stiff", "fitness", "in shape",
               "healthy", "healthier"]],
     "not": ["standing desk*", "desk chair*", "buy", "organize", "organise", "organized", "clean", "cleaning",
             "decor", "decorate", "decorating", "setup", "lamp", "dog", "dogs", "cat", "cats", "snack", "snacks",
             "lunch", "eat", "eating"],
     "answers": ["Get up every 30 to 60 minutes for a 2-minute walk, a few squats or a trip for water. At your desk, "
                 "try neck rolls, shoulder rolls and shrugs, a seated spinal twist, a chest opener with your hands "
                 "clasped behind your back, and a seated figure-four stretch for your hips, holding each for 20 "
                 "seconds. Taking calls on your feet and walking at lunch add up quickly."]},
]
