"""Getting started: becoming more active from scratch, starting later in life, and working out
alone or in a group. A first gym routine is in gym.py; staying motivated has its own task."""

from ._shared import OTHER_TASK, PAIN

ENTRIES = [
    {"id": "fitness.start.get_started",
     "any": ["get more active", "be more active", "become more active", "start exercising", "start working out",
             "start to exercise", "begin exercising", "get in shape", "getting in shape", "get into shape",
             "get back in shape", "out of shape", "get fit", "getting fit", "never exercised", "never worked out",
             "new to exercise", "new to exercising", "new to working out", "start a fitness routine",
             "start an exercise routine", "exercise more", "move more", "couch potato", "not very active",
             "inactive", "sedentary lifestyle"],
     "not": OTHER_TASK + PAIN + ["gym", "gyms", "weights", "lifting", "kids", "children", "my son", "my daughter",
                                 "dog", "dogs", "puppy", "cat", "cats", "too old", "too late", "at my age",
                                 "run", "running", "runner", "yoga", "pilates", "swim", "swimming", "home",
                                 "app", "apps", "video", "videos", "class", "classes", "desk", "office",
                                 "pregnant", "pregnancy", "cardio", "busy", "no time", "partner", "buddy"],
     "answers": ["Start small and build: walk briskly for 20 to 30 minutes most days, and twice a week do a simple "
                 "circuit of squats, wall or knee push-ups, lunges, glute bridges and a plank, 2 sets of 10 each. "
                 "Keep the first two weeks easy enough that you want to come back, then add 5 minutes or a few reps "
                 "each week. Putting workouts in your calendar like appointments helps them stick."]},

    {"id": "fitness.start.age",
     "any": ["too old", "too late", "at my age", "never too late", "is it late"],
     "also": [["exercise", "exercising", "work out", "working out", "workout", "workouts", "lift weights",
               "lifting weights", "strength training", "weight training", "gym", "get fit", "get in shape",
               "fitness", "yoga", "pilates", "start lifting"],
              ["start", "starting", "begin", "beginning", "too old", "too late", "never", "new to", "first time",
               "is it", "can i", "should i"]],
     "not": ["dog", "dogs", "cat", "cats", "baby", "pregnan*", "career", "job", "school", "college", "degree",
             "learn to play", "piano", "language"] + PAIN,
     "answers": ["It's never too late: people who start strength training in their 50s, 60s and beyond gain real "
                 "strength, and it protects bones, joints and balance as you age. Begin with 2 or 3 full-body "
                 "sessions a week using machines, light dumbbells or bands, 10 to 15 slow reps per move, plus "
                 "brisk walking on other days. A few sessions with a trainer to learn good form is money well "
                 "spent."]},

    {"id": "fitness.start.alone_or_group",
     "any": ["alone or", "by myself or", "on my own or", "solo or", "or alone", "or by myself", "or on my own",
             "or with a group", "or in a group", "group class or", "group classes or", "with a friend or",
             "with friends or", "or with a friend", "or with friends"],
     "also": [["work out", "working out", "workout", "workouts", "exercise", "exercising", "train", "training",
               "gym", "class", "classes", "run", "running", "lift", "lifting", "fitness"]],
     "not": ["travel", "trip", "vacation", "study", "studying", "homework", "live alone", "live with"],
     "answers": ["Both work, so choose by personality and goal. Group classes add structure, energy and "
                 "accountability, and an instructor watches your form, which helps beginners and anyone who tends "
                 "to skip workouts. Training alone lets you follow your own plan and pace, which suits focused "
                 "strength goals. Many people mix them: a class or two a week and solo sessions the rest."]},
]
