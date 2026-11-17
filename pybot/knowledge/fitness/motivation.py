"""Motivation and coming back. "How do I stay motivated?" and "I'm getting back into working out
after a break" are answered by the fitness.motivation topic tip (pybot/topics/food_health.py:
small goals, kit ready, a streak, a buddy): a restart plan here ("half your old load") lost to
it on val, because these asks want encouragement and habits. Running comebacks are in
running.py, injuries in injuries.py, tired after work in recovery.py, boredom in cardio.py's fun
entry and mornings in gym.py. This file holds getting a partner or friend to exercise with you;
pregnancy and after a baby are in pregnancy.py.
"""

from ._shared import EXERCISE

ENTRIES = [
    {"id": "fitness.motivation.partner",
     "any": ["get my husband to", "get my wife to", "get my partner to", "get my boyfriend to", "get my girlfriend to",
             "get my spouse to", "get my friend to", "get my friends to", "get my family to", "get my parents to",
             "get my mom to", "get my dad to", "motivate my husband", "motivate my wife", "motivate my partner",
             "motivate my boyfriend", "motivate my girlfriend", "motivate my friend", "motivate my mom",
             "motivate my dad", "motivate my parents", "convince my husband", "convince my wife",
             "convince my partner", "with my husband", "with my wife", "with my partner", "as a couple",
             "together as a couple", "couples workout*"],
     "also": [EXERCISE + ["active", "move more", "walk", "walking", "run", "running", "gym", "hike", "hiking"]],
     "not": ["kid", "kids", "child", "children", "son", "daughter", "dog", "dogs", "puppy", "diet", "eat", "eating",
             "quit smoking", "doctor", "therapy", "date night", "argument", "fight"],
     "answers": ["Invite them to something fun rather than a workout: a weekend hike, a bike ride, a dance or climbing "
                 "class, or a game of tennis or pickleball. Start with what they already enjoy, keep it short and "
                 "regular, like a 20-minute walk after dinner, and skip the nagging; people stick with exercise that "
                 "feels like time together, not a chore."]},

    {"id": "fitness.motivation.track_progress",
     "any": ["track my progress", "tracking my progress", "track progress", "tracking progress", "measure my progress",
             "measure progress", "see my progress", "keep track of my", "log my workouts", "logging my workouts",
             "track my workouts", "track my fitness", "track my training", "workout log", "workout journal",
             "training log", "training diary"],
     "also": [["fitness", "workout", "workouts", "gym", "training", "exercise", "lifting", "lifts", "strength", "run",
               "running", "progress", "fitter", "stronger"]],
     "not": ["app", "apps", "watch", "tracker", "device", "weight loss", "lose weight", "baby", "kid", "kids", "child",
             "children", "school", "grades", "project", "work", "budget", "habit tracker"],
     "answers": ["Write down every session in a notebook or an app like Strong, Hevy or Strava: the exercises, weights, "
                 "reps, distances and times, so you can see them creep up. Take photos and measurements once a month, "
                 "and retest something simple every 4 to 6 weeks, like how many push-ups you can do or how long a "
                 "mile takes."]},
]
