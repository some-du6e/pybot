"""Rest and recovery: how many rest days, signs of overtraining, exercising while sore or with a
cold, recovering faster, warming up before lifting, and working out when tired after work.
"Is soreness normal?" and foam rollers are equipment.py's; cool-downs and stretches are
stretching.py's; "Should I work out when I'm sore?" as a bare yes/no is the verdicts module's.
"""

from ._shared import EXERCISE, is_yesno

_TRAIN = EXERCISE + ["run", "running", "runs", "lift", "lifting", "lifts", "train", "workout", "workouts", "muscle",
                     "muscles", "sore", "cardio", "hiit", "yoga", "swim", "swimming", "cycling", "sport", "sports"]

_NOT_PEOPLE = ["dog", "dogs", "puppy", "cat", "cats", "kitten*", "horse", "baby", "toddler"]

_OVERTRAINING = ("Warning signs are tiredness that sleep doesn't fix, workouts getting harder or slower, soreness "
                 "lasting more than three days, a higher resting heart rate, poor sleep, low mood or irritability, and "
                 "catching more colds. If several fit, take 3 to 7 days of rest or very light activity, eat and sleep "
                 "more, then come back with an extra rest day each week.")


def _warmup_lifting(turn, ctx):
    text = ("about 5 to 10 minutes: start with light cardio like the bike or rower to raise your heart rate, then a "
            "few dynamic moves for the joints you'll use, such as arm circles, hip circles and bodyweight squats. "
            "Finish with one or two lighter sets of your first exercise, like the empty bar, before your working "
            "weight.")
    if is_yesno(turn):
        return "Yes, " + text
    return "Spend " + text


ENTRIES = [
    {"id": "fitness.recovery.rest_days",
     "any": ["rest day*", "recovery day*", "rest days a week", "rest between workouts", "day off from the gym",
             "days off from the gym", "day off from working out", "days off from working out", "day off from training",
             "days off from training", "day off from running", "days off from running", "day off from lifting"],
     "not": _NOT_PEOPLE + ["work", "job", "school", "vacation", "holiday", "between sets", "sets", "pregnan*",
                           "what is a rest day", "what are rest days", "injur*", "surgery", "sick", "cold", "flu"],
     "answers": ["Rest days are when your muscles repair and get stronger, so take at least one or two a week and "
                 "avoid training the same muscles hard on back-to-back days; most people do well with three to five "
                 "workouts a week. Light activity like walking, stretching or easy yoga on those days keeps you loose "
                 "without getting in the way of recovery."]},

    {"id": "fitness.recovery.overtraining",
     "any": ["overtrain*", "over train*"],
     "not": _NOT_PEOPLE + ["horse", "horses"],
     "answers": [_OVERTRAINING]},

    {"id": "fitness.recovery.too_much",
     "any": ["training too much", "working out too much", "work out too much",
             "exercising too much", "exercise too much", "too much exercise", "lifting too much", "running too much",
             "train too much", "too many workouts", "doing too much", "burnout", "burned out", "burnt out"],
     "also": [_TRAIN],
     "not": _NOT_PEOPLE + ["work", "job", "school", "college", "study*", "parent*", "kids", "baby"],
     "answers": [_OVERTRAINING]},

    {"id": "fitness.recovery.when_sick",
     "any": ["a cold", "have a cold", "with a cold", "throat", "scratchy throat", "when sick", "when i am sick", "while sick", "if i am sick",
             "when i feel sick", "when ill", "while ill", "if i am ill", "feeling sick", "under the weather",
             "sore throat", "the flu", "flu", "fever", "stuffy nose", "runny nose", "congested", "chest cold"],
     "also": [["work out", "working out", "workout", "exercise", "exercising", "go to the gym", "gym", "go running",
               "run", "running", "lift", "lifting", "train", "training", "go for a run", "jog", "jogging", "yoga",
               "play sports", "playing sports", "play soccer", "play basketball", "play football", "play tennis",
               "play hockey", "play volleyball", "play baseball", "go to practice", "sports practice",
               "play in my game", "play in the game", "play my match", "swim", "swimming"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "my son", "my daughter", "covid", "pregnan*", "heart",
                           "chest pain", "air conditioning", "cold weather", "in the cold", "cold outside"],
     "answers": ["Use the neck check: if your symptoms are above the neck, like a runny nose or a mild sore throat, a "
                 "light workout or an easy walk is usually fine. If they're below the neck, like a fever, chest "
                 "congestion, body aches or an upset stomach, rest until you've been fever-free for a day, then ease "
                 "back in at a lower intensity."]},

    {"id": "fitness.recovery.faster",
     "any": ["recover faster", "recover quicker", "recover quickly", "recover better", "speed up recovery",
             "speed up my recovery", "faster recovery", "better recovery", "help my muscles recover",
             "help muscles recover", "muscle recovery", "post workout recovery", "recovery after",
             "recover after", "recover between", "recovery between", "recovery tips", "recover from my workout",
             "recover from workouts", "recover from a workout"],
     "also": [_TRAIN],
     "not": _NOT_PEOPLE + ["injur*", "surgery", "sprain*", "strain*", "broken", "fracture*", "torn", "illness", "sick",
                           "covid", "flu", "hangover", "jet lag", "birth", "pregnan*"],
     "answers": ["Sleep is the big one, 7 to 9 hours a night. Eat protein and carbs within a couple of hours of "
                 "training, drink enough water, and keep moving gently on rest days with a walk, an easy bike ride or "
                 "some stretching. Foam rolling and a warm bath help sore muscles feel better, and leaving about 48 "
                 "hours before working the same muscles hard again lets them rebuild."]},

    {"id": "fitness.recovery.warmup_lifting",
     "any": ["warm up", "warmup", "warm ups", "warmups", "warming up", "warm my muscles up", "warm-up sets",
             "warm up sets", "warm up before lifting", "warm up for lifting", "warm up before weights",
             "warm up before lifting weights", "warm up before squats", "warm up before squatting",
             "warm up before bench*", "warm up before deadlift*", "warm up before strength training",
             "warm up before weight training", "warm up before leg day"],
     "also": [["lift", "lifting", "lifts", "weights", "weight training", "strength training", "weightlifting",
               "squat", "squats", "bench", "bench press", "deadlift*", "barbell", "dumbbell*", "leg day"]],
     "not": _NOT_PEOPLE + ["run", "running", "game", "match", "car", "engine"],
     "answers": [_warmup_lifting]},

    {"id": "fitness.recovery.tired_after_work",
     "any": ["after work", "after a long day", "too tired", "tired after work", "exhausted after work",
             "no energy after", "no energy to", "drained after", "long day at work", "after my shift", "after school"],
     "also": [["work out", "working out", "workout", "workouts", "exercise", "exercising", "go to the gym", "gym",
               "go running", "run", "running", "train", "training", "lift", "lifting"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "teen*", "after working out", "after my workout",
                           "after a workout", "after exercise", "eat", "eating", "sleep", "sore", "insomnia"],
     "answers": ["Go straight from work, before you get home and sit down: pack your bag in the morning and leave it "
                 "by the door or in the car. On tired days, promise yourself just 10 easy minutes; once you start "
                 "you'll usually keep going, and exercise tends to lift your energy rather than drain it. If evenings "
                 "never work, a short morning or lunchtime session may suit you better."]},

    {"id": "fitness.recovery.hydration",
     "any": ["how much water", "how much should i drink", "how much fluid", "how much to drink", "stay hydrated",
             "staying hydrated", "hydrate", "hydrated", "hydration", "dehydrated", "dehydration", "electrolyte*",
             "sports drink*", "drink water", "drink during", "drink before", "drink after", "extra water",
             "more water", "how much more", "how many ounces", "how many liters", "how many litres", "how many cups",
             "how many bottles", "should i be drinking", "should i drink"],
     "also": [["exercise", "exercising", "workout", "workouts", "working out", "work out", "run", "running", "runs",
               "gym", "training", "lifting", "cycling", "bike ride*", "sweat", "sweating", "sweaty", "hiit", "spin class",
               "cardio", "jog", "jogging"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "marathon", "half marathon", "race", "game", "match",
                           "alcohol", "beer", "coffee", "plant*", "garden*"],
     "answers": ["Drink about 500 ml (two cups) of water in the two hours before, then sip roughly 150 to 250 ml every "
                 "15 to 20 minutes while you train, more in the heat. Afterwards, drink until your urine is pale yellow "
                 "again. Water is plenty for workouts under an hour; for longer or very sweaty sessions, a sports drink "
                 "or an electrolyte tablet replaces the salt you lose."]},

    {"id": "fitness.recovery.evening_sleep",
     "any": ["in the evening", "at night", "before bed", "late at night", "late in the day", "late workout*",
             "evening workout*", "night workout*", "workout at night", "workouts at night", "after dinner",
             "exercise late", "work out late", "too close to bed", "close to bedtime", "before bedtime"],
     "also": [EXERCISE + ["run", "running", "lift", "lifting", "train", "hiit", "cardio"],
              ["sleep", "sleeping", "insomnia", "fall asleep", "bed", "bedtime", "wired", "awake"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "yoga", "stretch*", "eat", "eating", "snack*",
                           "caffeine", "coffee", "pre workout", "sore", "pain", "cramp*"],
     "answers": ["For most people it's fine: evening exercise doesn't hurt sleep and can even help, as long as you "
                 "finish hard sessions an hour or two before bed so your heart rate and body temperature can settle. "
                 "If you feel wired at bedtime, move intense workouts earlier and keep late ones to easy cardio, "
                 "yoga or stretching."]},

    {"id": "fitness.recovery.tired_after_workout",
     "any": ["tired after", "exhausted after", "drained after", "wiped out after", "fatigued after", "sleepy after",
             "no energy after", "wiped after", "knackered after", "tired all day after"],
     "also": [["workout", "workouts", "working out", "exercise", "exercising", "the gym", "gym", "training", "a run",
               "my run", "running", "lifting", "class", "spin", "hiit"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "work", "job", "school", "shift", "eating", "lunch",
                           "dinner", "sore", "pain", "dizzy", "chest"],
     "answers": ["Some tiredness after a hard or new workout is normal, especially in the first few weeks, and it should "
                 "ease within a few hours. If you're wiped out for the rest of the day, you may be pushing too hard or "
                 "running low on food or sleep: eat carbs and protein within a couple of hours, drink water, sleep 7 to "
                 "9 hours and keep some sessions easy."]},
]
