"""Motivation and consistency. "How do I stay motivated to work out?" is answered well by the
fitness.motivation topic tip (pybot/topics/food_health.py: small goals, kit ready, a streak, a
buddy), so messages that say "motivat*" stay there. These entries take the narrower asks around
it: easing back in after time off (running has its own in running.py, injuries in injuries.py).
Tired after work is recovery.py's, boredom is cardio.py's fun entry, and mornings are gym.py's.
"""

from ._shared import EXERCISE, PAIN

ENTRIES = [
    {"id": "fitness.motivation.comeback",
     "any": ["ease back", "ease back in", "ease back into", "ease into", "get back into", "getting back into",
             "get back to", "getting back to", "back into working out", "back into exercise", "back into exercising",
             "back into the gym", "back to the gym", "back to working out", "back to exercising", "back to exercise",
             "back in the gym", "start again", "starting again", "start over", "starting over", "after a break",
             "after a long break", "after time off", "time off", "months off", "years off", "weeks off",
             "taken a break", "took a break", "have not worked out", "have not exercised", "have not been to the gym",
             "fell off", "fallen off", "off the wagon", "restart*", "return to the gym", "returning to the gym",
             "return to exercise", "returning to exercise", "been a while", "it has been years", "long time since"],
     "also": [EXERCISE + ["worked out", "exercised", "trained", "lifted", "been to the gym", "gone to the gym"]],
     "not": PAIN + ["motivat*", "unmotivated", "run", "running", "runner", "jog", "jogging", "pregnan*", "baby",
                    "birth", "postpartum", "c section", "surgery", "covid", "sick", "illness", "dog", "dogs", "kids",
                    "children", "back to work", "return to work", "returning to work", "job", "school", "college",
                    "lose weight", "weight loss", "diet"],
     "answers": ["Restart at about half of what you used to do: shorter sessions, lighter weights and an easier pace, "
                 "three times a week, then build back up over three or four weeks. Expect extra soreness in the first "
                 "week, pick workouts you actually enjoy, and book them into your calendar. Muscle memory is real, so "
                 "strength and fitness come back much faster than they took to build the first time."]},

    {"id": "fitness.motivation.after_baby",
     "any": ["after having a baby", "after having my baby", "after giving birth", "after the baby", "after my baby",
             "after pregnancy", "postpartum", "post partum", "since having a baby", "since having my baby",
             "after childbirth", "new mom", "new mum", "after a c section", "after my c section"],
     "also": [EXERCISE + ["get back in shape", "back in shape", "shape", "lose the baby weight", "baby weight", "run",
                          "running", "abs", "core", "tummy", "stomach"]],
     "not": ["dog", "dogs", "puppy"],
     "answers": ["Get your doctor's okay first, usually at your six-week check, then start with daily walks with the "
                 "stroller and gentle pelvic floor and deep core work like Kegels, glute bridges and heel slides. Build "
                 "up to full-body strength and cardio over the next few months, and see a physio if you notice leaking, "
                 "pain or a gap down the middle of your stomach muscles."]},
]
