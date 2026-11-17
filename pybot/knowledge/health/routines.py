"""Health: keeping a self-care or wellness routine going, and guided imagery (visualization) as a
relaxation method.

Ideas for what to put in a self-care routine belong to the health.self_care fallback topic and
work.balance.self_care; other relaxation methods to health.relax.* (relaxation.py).
"""

from ._shared import PETS

ROUTINE = ["self care", "self-care", "selfcare", "routine", "routines", "wellness routine", "morning routine",
           "evening routine", "night routine", "skincare routine", "meditation habit", "journaling habit",
           "healthy habit*", "new habit*", "habit", "habits"]

ENTRIES = [
    {"id": "health.routine.stick",
     "any": ["stick to", "stick with", "stick", "keep up", "keep it up", "consistent", "consistency", "quit after",
             "give up after", "stop after", "fall off", "falls apart", "keep going", "last more than", "make it last",
             "always quit", "always give up", "drop it", "lose motivation", "stay motivated"],
     "also": [ROUTINE],
     "not": PETS + ["kid*", "child*", "toddler*", "baby", "bedtime routine for", "workout*", "gym", "diet",
                    "exercise*", "running", "smoking", "drinking", "bad habit*", "nail biting", "stick vacuum",
                    "chopstick*", "lipstick", "glue stick"],
     "weight": 0.05,
     "answers": ["Shrink it until it's almost too easy, like five minutes, and tie it to something you already do "
                 "every day, such as right after your morning coffee or brushing your teeth. Pick one or two habits "
                 "rather than a whole new routine, mark each day you do it on a calendar, and if you miss a day, just "
                 "start again the next one; the streak matters less than coming back."],
     "ask": ""},
    {"id": "health.relax.guided_imagery",
     "any": ["guided imagery", "visualization", "visualisation", "visualize", "visualise", "visualizing",
             "imagery", "happy place", "calm place", "peaceful place", "safe place exercise"],
     "not": PETS + ["sports", "athlete*", "golf", "basketball", "data", "chart*", "graph*", "dashboard*", "python",
                    "software", "goals", "vision board*", "manifest*", "dream board", "satellite", "art",
                    "drawing", "painting"],
     "weight": 0.1,
     "answers": ["Pick a scene that feels safe and calm to you, like a beach, a cabin or a garden, then get "
                 "comfortable, shut your eyes and slow your breathing for a minute. Walk yourself through it in "
                 "detail, noticing what you'd see, hear, smell and feel underfoot, and linger for about 10 minutes; "
                 "when worries pop up, let them pass and step back into the scene."],
     "ask": ""},
]
