"""Dose and timing asks that list entries answer with a set of exercises instead: how much cardio
or exercise a week is enough, and whether to stretch before or after a workout. Running has its
own stretch entry (running.py), so these keep off running asks."""

ENTRIES = [
    {"id": "fitness.dose.weekly_minutes",
     "any": ["how much cardio", "how many minutes of cardio", "how many minutes of exercise", "how much exercise",
             "how many hours of exercise", "how much activity", "how much physical activity", "minutes a week",
             "minutes per week", "hours a week", "enough exercise", "enough cardio", "how much should i exercise",
             "how often should i do cardio", "how many days of cardio"],
     "also": [["need", "should", "do i", "recommended", "enough", "healthy", "each week", "a week", "per week",
               "a day", "per day", "every day", "daily"],
              ["exercise", "exercising", "cardio", "workout", "workouts", "work out", "working out", "active",
               "activity", "fitness", "walk", "walking", "run", "running", "cycling", "gym", "strength", "aerobic"]],
     "not": ["dog", "dogs", "puppy", "cat", "cats", "kid", "kids", "child", "children", "toddler", "baby", "teen",
             "teens", "pregnan*", "too much", "screen", "sleep", "study", "studying", "practice", "piano", "guitar",
             "lose weight", "losing weight", "weight loss", "burn", "calories", "work week", "hours a week at"],
     "answers": ["Aim for at least 150 minutes of moderate cardio a week, like brisk walking or easy cycling, or 75 "
                 "minutes of vigorous cardio such as running, which is about 30 minutes on five days. Add two "
                 "strength sessions a week for all your major muscles, and working up toward 300 minutes of cardio "
                 "brings extra benefits."],
     "ask": ""},

    {"id": "fitness.stretch.before_after",
     "any": ["before or after", "after or before", "stretch before", "stretching before", "stretch first",
             "before i work out", "before working out", "before a workout", "before my workout", "before exercise",
             "before exercising", "before i exercise", "before lifting", "before the gym"],
     "also": [["stretch", "stretches", "stretching"]],
     "not": ["run", "running", "runs", "jog", "jogging", "dog", "dogs", "pregnan*", "eat", "eating", "meal", "meals",
             "food", "protein", "shower", "coffee", "caffeine", "bed", "sleep", "baby"],
     "answers": ["Both, but differently. Before, do 5 to 10 minutes of dynamic moves, like leg swings, arm circles, "
                 "walking lunges and hip openers, since long held stretches right before can sap a little strength. "
                 "Save the 20- to 30-second holds for after, while your muscles are warm and stretch best."],
     "ask": ""},
]
