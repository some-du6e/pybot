"""Health: exercise for the heart. How hard to work for a cardio benefit (the talk test, moderate
and vigorous effort, a rough target heart rate).

Which cardio to do belongs to fitness.cardio.* and how much a week to fitness.gym.*.
"""

from ._shared import PETS

ENTRIES = [
    {"id": "health.heart.exercise_intensity",
     "any": ["hard enough", "working hard enough", "work hard enough", "intensity", "how hard", "heart rate zone*",
             "target heart rate", "talk test", "moderate intensity", "vigorous intensity", "pushing myself enough",
             "pushing hard enough", "push myself", "out of breath enough", "how fast should my heart",
             "what heart rate", "fat burning zone", "zone 2"],
     "also": [["heart", "cardio", "jog", "jogging", "run", "running", "workout*", "exercis*", "walk", "walking",
               "cycling", "bike", "swim*", "benefit*", "aerobic", "fitness"]],
     "not": PETS + ["lift*", "weights", "reps", "sets", "squat*", "bench", "deadlift*", "study", "studying", "work on",
                    "job", "my boss", "pregnan*"],
     "weight": 0.05,
     "answers": ["Use the talk test: at a moderate pace you can speak in short sentences but couldn't sing, and that's "
                 "the level that builds heart health, aiming for 150 minutes a week. If you can only get out a few "
                 "words, that's vigorous, where 75 minutes a week counts the same; a rough heart rate for moderate "
                 "effort is 50 to 70% of 220 minus your age."],
     "ask": ""},
]
