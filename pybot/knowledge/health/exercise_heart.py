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
     "answers": ["A simple check is whether you can still chat: if you can manage a few sentences but couldn't sing "
                 "along to music, you're at moderate effort, which is what strengthens your heart; aim for 150 "
                 "minutes of it a week. If you can only gasp out a word or two, that's vigorous, and 75 minutes a "
                 "week counts the same. As a rough number, moderate effort is 50 to 70% of 220 minus your age, in "
                 "beats per minute."],
     "ask": ""},
]
