"""Gym and training jargon: spotting, one-rep max, set styles (drop sets, AMRAP, EMOM, pyramids),
compound and isolation exercises, failure, RPE and reps in reserve, deloads, splits, hypertrophy,
LISS and fasted cardio. Mobility, macros, bulking and cutting, TDEE and BMR are in wellbeing.py, and
personal bests in sports_olympics.py. "Spotting" has an everyday sense too, so it answers only with
a lifting or training word."""

_LIFT = ["weightlifting", "weight lifting", "lifting", "lift", "lifts", "lifter", "lifters", "weights", "gym",
         "gyms", "bench", "bench press", "squat", "squats", "deadlift", "deadlifts", "barbell", "bar",
         "workout", "workouts", "strength training", "powerlifting", "training", "exercise", "fitness"]
TERMS = [
    {"term": "spotting", "aka": ["spotter", "spotters"], "sense": _LIFT,
     "def": "Spotting is when a partner, the spotter, stands by during a lift such as the bench press or squat, "
            "ready to help you finish a rep or take the bar if you fail, so you can push hard safely. Agree on a "
            "signal first, and a good spotter keeps their hands close but helps only as much as you need."},
    {"term": "one rep max", "aka": ["1rm", "1 rm", "1 rep max", "one repetition max", "one repetition maximum",
                                    "one rep maximum", "rep max"],
     "def": "Your one-rep max (1RM) is the heaviest weight you can lift once with good form on an exercise, like "
            "the squat or bench press. Programs often set training weights as a share of it, such as 70 to 80% "
            "for sets of 8 to 12, and you can estimate it from a hard set of 5 instead of testing a true max."},
    {"term": "drop set", "aka": ["dropset"],
     "def": "A drop set is a set where you lift until you can't do another rep, then right away cut the weight by "
            "about 20 to 30% and keep going, often two or three times in a row. It packs a lot of muscle-building "
            "work into a short time, so save it for the last set of an exercise."},
    {"term": "amrap", "aka": ["as many reps as possible", "as many rounds as possible"],
     "def": "AMRAP means 'as many reps (or rounds) as possible': you do an exercise or circuit for a set time, "
            "like 10 minutes, and count how many you complete. It's common in CrossFit and HIIT, and beating "
            "your score next time shows your progress."},
    {"term": "emom", "aka": ["every minute on the minute"],
     "def": "EMOM means 'every minute on the minute': at the start of each minute you do a set number of reps, "
            "like 10 kettlebell swings, then rest for whatever is left of that minute. It keeps a steady pace and "
            "is popular in CrossFit and HIIT workouts."},
    {"term": "pyramid set", "aka": ["pyramid sets", "pyramid training"], "no_plural": True,
     "def": "Pyramid sets change the weight every set: an ascending pyramid adds weight and drops reps, such as "
            "12, 10, 8 and 6, and a descending pyramid does the reverse. It mixes strength and muscle-building "
            "work in one exercise."},
    {"term": "compound exercise", "aka": ["compound movement", "compound lift", "compound move",
                                          "multi joint exercise"],
     "def": "A compound exercise works several joints and muscle groups at once, like squats, deadlifts, bench "
            "presses, rows, pull-ups and lunges. They build strength fastest and save time, so most programs "
            "start with them and add isolation moves like bicep curls afterwards."},
    {"term": "isolation exercise", "aka": ["isolation movement", "isolation move", "single joint exercise"],
     "def": "An isolation exercise moves one joint to target a single muscle, like bicep curls, tricep "
            "extensions, leg extensions, calf raises or lateral raises. They're useful for bringing up a weak "
            "muscle or adding size after your compound lifts."},
    {"term": "accessory exercise", "aka": ["accessory work", "accessory lift", "accessory movement"],
     "def": "Accessory exercises are the smaller moves you do after your main lifts to strengthen weak spots and "
            "build muscle, like lunges, rows, face pulls, curls and planks after squats or bench presses, usually "
            "with lighter weights for 8 to 15 reps."},
    {"term": "training to failure", "aka": ["muscle failure", "muscular failure", "lifting to failure",
                                            "going to failure", "failure training"], "no_plural": True,
     "def": "Training to failure means doing reps until you can't complete another one with good form. It's a "
            "strong growth signal but tiring and riskier, so most lifters stop 1 to 3 reps short on most sets and "
            "save true failure for the last set of safer moves like curls or machines."},
    {"term": "rpe", "aka": ["rate of perceived exertion", "rating of perceived exertion", "perceived exertion"],
     "def": "RPE (rate of perceived exertion) is a 1 to 10 scale of how hard a set or workout feels. In lifting, "
            "an RPE of 8 means you could have done about 2 more reps; in cardio, 3 or 4 is an easy chatting pace "
            "and 9 or 10 is all-out."},
    {"term": "reps in reserve", "aka": ["rir"], "no_plural": True,
     "def": "Reps in reserve (RIR) is how many more reps you could have done when you end a set: 2 RIR means you "
            "stopped two reps short of failure. Training at 1 to 3 RIR builds muscle almost as well as going to "
            "failure, with less fatigue."},
    {"term": "negative reps", "aka": ["negatives", "eccentric reps", "eccentric training", "eccentrics"],
     "no_plural": True,
     "def": "Negative reps focus on the lowering, or eccentric, part of a lift, like jumping to the top of a "
            "pull-up and lowering yourself slowly over 3 to 5 seconds. Muscles are strongest when lowering, so "
            "negatives help you build up to moves you can't do yet."},
    {"term": "time under tension", "aka": ["tut"], "no_plural": True, "sense": _LIFT + ["reps", "sets", "tempo"],
     "def": "Time under tension is how long a muscle works during a set, counting both the lifting and the "
            "lowering. Slowing the lowering to about 3 seconds raises it, which helps muscle growth even with "
            "lighter weights."},
    {"term": "warm up set", "aka": ["warmup set", "ramp up set"],
     "def": "Warm-up sets are lighter sets before your working sets, like the empty bar and then about 50% and "
            "75% of your working weight for a few reps each. They prime your muscles and joints and let you "
            "practice the movement before the heavy sets."},
    {"term": "deload", "aka": ["deload week", "deloading"],
     "def": "A deload is a planned easy week, usually every 4 to 8 weeks of hard training, where you cut your "
            "weights or volume by about 40 to 50% so your joints, muscles and nervous system can recover. You come "
            "back fresher and often stronger."},
    {"term": "hypertrophy", "aka": ["muscle hypertrophy", "muscular hypertrophy"], "no_plural": True,
     "def": "Hypertrophy is the growth of muscle fibers, which makes muscles bigger. Lifters train for it with "
            "moderate weights for about 6 to 12 reps a set and 10 to 20 hard sets per muscle a week, plus enough "
            "protein and sleep."},
    {"term": "push pull legs", "aka": ["ppl", "push pull legs split", "push pull leg split", "push pull legs routine"],
     "no_plural": True,
     "def": "Push/pull/legs (PPL) is a training split: push days work chest, shoulders and triceps (bench press, "
            "overhead press, dips), pull days work back and biceps (rows, pull-ups, curls), and leg days work "
            "quads, hamstrings, glutes and calves. Run it 3 days a week, or twice through for 6."},
    {"term": "split routine", "aka": ["workout split", "training split", "bro split", "upper lower split",
                                      "body part split"],
     "def": "A split routine trains different muscle groups on different days instead of your whole body each "
            "session, like an upper/lower split over 4 days, push/pull/legs, or a 'bro split' with one muscle "
            "group a day. Splits allow more work per muscle, while 3 full-body sessions a week suit beginners "
            "better."},
    {"term": "liss", "aka": ["low intensity steady state", "steady state cardio", "low intensity cardio",
                             "liss cardio"], "no_plural": True,
     "def": "LISS (low-intensity steady-state) cardio is easy, continuous exercise you can keep up for 30 to 60 "
            "minutes while still chatting, like brisk walking, easy cycling or swimming. It burns fat, helps "
            "recovery and is gentle on your joints, and it pairs well with harder HIIT days."},
    {"term": "fasted cardio", "aka": ["fasted workout", "fasted training", "fasted exercise"], "no_plural": True,
     "def": "Fasted cardio is cardio on an empty stomach, usually first thing in the morning before breakfast. It "
            "burns a little more fat during the session, but studies find no extra fat loss over time compared "
            "with eating first, so do whichever feels better."},
]
