"""How long to walk each day, or on a work break, asked after a first answer about exercise or breaks
(task #751). Also answers the same ask as a first message."""

import re

_BREAK = re.compile(r"\b(?:break|breaks|lunch|at work|office|desk|workday|work day|shift)\b", re.I)


def _walk_minutes(turn, ctx):
    said = " ".join([turn.raw or ""] + [u for u, _ in (ctx.history or [])[-2:]])
    if _BREAK.search(said):
        return ("Even 5 to 10 minutes helps on a break: a brisk loop around the block or a few flights of stairs "
                "gets your blood moving and clears your head. If you can, take a short one every hour or two, or "
                "a 15 to 20 minute walk at lunch.")
    return ("Aim for about 30 minutes of brisk walking a day, five days a week, which makes the 150 minutes of "
            "moderate exercise a week that health guidelines recommend. If you're just starting, 10 to 15 minutes "
            "is fine; add a few minutes each week, and around 7,000 to 10,000 steps a day is a good target.")


ENTRIES = [
    {"id": "fitness.walking.daily_minutes",
     "any": ["walk", "walks", "walking"],
     "also": [["how long", "how many minutes", "how much time", "how many hours", "how many steps", "minutes a day",
               "minutes each day", "minutes per day", "long enough"],
              ["should", "do i need", "is it enough", "is enough", "is good", "is best", "recommend*", "ideal",
               "each day", "every day", "a day", "per day", "daily"]],
     "not": ["dog", "dogs", "puppy", "puppies", "baby", "babies", "toddler", "learn to walk", "take to walk",
             "takes to walk", "mile", "miles", "km", "kilometer*", "kilometre*", "camino", "hike", "hiking",
             "surgery", "pregnan*", "after eating", "after a meal", "after dinner", "to school", "to work",
             "commute", "walking tour", "sightseeing"],
     "answers": [_walk_minutes]},
]
