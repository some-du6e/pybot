"""Fitness apps: workout apps, running apps and calorie-tracking apps. Yoga apps are in yoga.py,
workout videos in home.py, and fitness trackers in technology/devices/wearables.py."""

_APP = ["app", "apps", "application", "applications"]
_NOT_APP = ["build an app", "make an app", "making an app", "develop", "developing", "developer", "coding",
            "code", "program an", "dating", "dog", "dogs", "puppy", "budget", "budgeting", "bank", "banking"]

ENTRIES = [
    {"id": "fitness.apps.workout",
     "any": _APP,
     "also": [["fitness", "workout", "workouts", "work out", "working out", "exercise", "exercises", "exercising",
               "gym", "strength", "training", "lifting", "weights", "home workouts", "in shape", "get fit",
               "stay fit", "track my progress", "stay on track"]],
     "not": _NOT_APP + ["yoga", "meditation", "meditate", "calorie", "calories", "diet", "food", "meal", "meals",
                        "nutrition", "run", "running", "runner", "runs", "jog", "jogging", "walk", "walking",
                        "steps", "sleep", "water", "watch", "smartwatch", "tracker", "fitbit", "garmin"],
     "answers": ["Nike Training Club is the best free pick, with hundreds of guided workouts from 5 to 60 minutes "
                 "for any equipment. JEFIT and Strong are great for logging sets and reps at the gym, Fitbod builds "
                 "a strength plan around the equipment you have, and Peloton and Apple Fitness+ offer paid classes "
                 "for every level. Most have free trials, so try two and keep the one you actually open."]},

    {"id": "fitness.apps.running",
     "any": _APP,
     "also": [["run", "running", "runner", "runs", "jog", "jogging", "5k", "10k", "marathon", "couch to 5k"]],
     "not": _NOT_APP + ["run out", "running out", "runs out", "run slow", "running slow", "runs slow",
                        "keeps running", "run in the background", "running in the background", "battery",
                        "store", "phone", "laptop", "computer", "business"],
     "answers": ["Strava is the most popular for tracking runs, routes and pace, with a friendly social side. Nike "
                 "Run Club is free and has excellent audio-guided runs, and if you're just starting, the free NHS "
                 "Couch to 5K app takes you from walking to running 5K in 9 weeks. Runna and Garmin Coach build "
                 "training plans for races."]},

    {"id": "fitness.apps.calories",
     "any": _APP,
     "also": [["calorie", "calories", "food", "diet", "meal", "meals", "nutrition", "macros", "what i eat",
               "track my eating", "food diary"]],
     "not": _NOT_APP + ["delivery", "deliver", "order", "ordering", "takeout", "restaurant", "restaurants",
                        "recipe", "recipes", "grocery", "groceries", "shopping", "plan meals", "meal planning",
                        "meal plan", "meal prep", "dog food", "cat food", "pet food"],
     "answers": ["MyFitnessPal has the biggest food database and a barcode scanner, Lose It! is simpler and great "
                 "for weight-loss goals, and Cronometer is the most accurate for vitamins and minerals. All three "
                 "have solid free versions. Log everything for a week or two, including drinks and cooking oil, "
                 "and you'll quickly see where your calories really come from."]},
]
