"""Health: hand hygiene beyond "when and how long to wash". Whether hand sanitizer is as good as
soap and how to use it.

How long and how often to wash belongs to school.health.how_wash_hands and the topic fallback
(health.handwashing), and why handwashing matters to school.health.why_wash_hands.
"""

from ._shared import PETS

ENTRIES = [
    {"id": "health.hands.sanitizer",
     "any": ["hand sanitizer*", "sanitizer", "sanitizers", "sanitiser*", "hand gel", "alcohol gel", "purell"],
     "also": [["as good as", "better than", "instead of", "vs", "versus", "or soap", "or washing", "effective",
               "work", "works", "enough", "kill", "kills", "replace", "same as", "does it", "is it", "how much",
               "right way", "how do i use", "how to use", "how should i use", "germs", "soap"]],
     "not": PETS + ["make", "making", "homemade", "diy", "recipe*", "stain*", "phone", "screen", "surfaces",
                    "furniture", "car", "swallow*", "drank", "ate", "fire", "flammable", "baby", "babies"],
     "answers": ["Soap and water is better when you can get to a sink: it washes off all germs, including ones "
                 "sanitizer handles poorly like norovirus, and it works on dirty or greasy hands. Sanitizer with at "
                 "least 60% alcohol is a good backup: use enough to cover every part of your hands and rub until "
                 "they're dry, about 20 seconds."],
     "ask": ""},
]
