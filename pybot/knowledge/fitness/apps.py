"""Fitness app asks about one aspect, which technology/apps.py answers with its general list of
picks: whether a paid subscription is worth it, and which app logs sets, reps and weights."""

_FITNESS = ["fitness", "workout", "workouts", "exercise", "training", "running", "peloton", "strava", "fitbod",
            "gym", "yoga", "lifting", "home workout*"]

ENTRIES = [
    {"id": "fitness.apps.paid_worth",
     "any": ["paid app*", "paid fitness app*", "subscription", "subscriptions", "premium", "peloton app",
             "apple fitness", "fitness plus", "worth paying", "pay for", "paying for", "worth the money",
             "free apps", "free version", "free ones"],
     "also": [["app", "apps", "peloton", "apple fitness", "fitness plus", "nike training club", "strava", "fitbod",
               "beachbody", "les mills"],
              _FITNESS],
     "not": ["bike", "bikes", "tread", "treadmill", "rower", "rowing machine", "mirror", "gym membership*",
             "netflix", "spotify", "music", "dating", "vpn", "calorie*", "food", "meal*", "diet", "noom",
             "weight watchers", "ww", "cancel*", "refund*", "unsubscrib*", "charged", "billing", "renew*"],
     "answers": ["Try the free options first: Nike Training Club, Strava's free plan and YouTube cover most people's "
                 "needs. A subscription of about $10 to $16 a month, like the Peloton app, Apple Fitness+ or "
                 "Fitbod, is worth it if its classes or adaptive plans get you training three or more times a week, "
                 "so use the free trial for a couple of weeks before you commit."],
     "ask": ""},

    {"id": "fitness.apps.lifting_log",
     "any": ["log my", "logging", "track my lifts", "track my sets", "tracking my lifts", "track my workouts",
             "tracking my workouts", "track my progress", "lifting app*", "gym app*", "weightlifting app*",
             "strength app*", "workout tracker*", "workout log*", "sets and reps", "progressive overload",
             "record my", "keep track of my"],
     "also": [["app", "apps", "tracker"],
              ["gym", "lifting", "lifts", "weights", "sets", "reps", "strength", "weightlifting", "workout",
               "workouts"]],
     "not": ["food", "calorie*", "diet", "meal*", "macros", "run", "running", "runs", "steps", "sleep", "period",
             "water", "cycling", "bike", "swim*", "habit*", "budget*", "money", "spending"],
     "answers": ["Strong and Hevy are the favorites for logging lifts: you pick exercises, tap in sets, reps and "
                 "weight, and they show last session's numbers and your personal records so you know what to beat. "
                 "Both have free versions, and if you'd like the app to plan the workouts too, Fitbod builds them "
                 "from your history."],
     "ask": ""},
]
