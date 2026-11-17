"""Motivation and coming back. "How do I stay motivated?" and "I'm getting back into working out
after a break" are answered by the fitness.motivation topic tip (pybot/topics/food_health.py:
small goals, kit ready, a streak, a buddy): a restart plan here ("half your old load") lost to
it on val, because these asks want encouragement and habits. Running comebacks are in
running.py, injuries in injuries.py, tired after work in recovery.py, boredom in cardio.py's fun
entry and mornings in gym.py. This file holds getting back in shape after having a baby.
"""

from ._shared import EXERCISE

ENTRIES = [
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
