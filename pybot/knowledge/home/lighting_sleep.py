"""Lighting chosen for sleep ("What kind of lighting is best for sleep?"). The id is sleep.*, since the
"lighting" sense row blanks the word for home.* ids in sleep asks. Room lighting in general is
home.lighting; night-light colours and red light belong to the Sleep rows (modules/sleep_aspects.py)."""

ENTRIES = [
    {"id": "sleep.lighting.before_bed",
     # bulbs and lamps for reading in bed are the Sleep rows' answer
     "any": ["lighting"],
     "also": [["sleep", "sleeping", "bedtime", "before bed", "fall asleep", "falling asleep", "melatonin",
               "insomnia", "wind down", "winding down"],
              ["best", "what kind", "what type", "which", "good", "better", "ideal", "help", "helps", "right"]],
     "not": ["night light*", "nightlight*", "red light", "red lights", "blue light", "color", "colour", "colored",
             "coloured", "light sleeper", "light sleep", "sleep with the light", "sleep with a light",
             "sleep with lights", "sleep with the lights", "lights on", "therapy", "daylight saving*", "sunrise alarm",
             "sunlight", "morning light", "jet lag", "baby", "babies", "toddler*", "nursery"],
     "answers": ["Keep light dim and warm for the hour or two before bed: lamps instead of overhead lights and bulbs "
                 "around 2700K or lower, since bright, blue-rich light holds back melatonin and makes you feel more "
                 "awake. Then make the bedroom as dark as you can with blackout curtains or an eye mask, and get "
                 "bright daylight soon after you wake to keep your body clock steady."]},
]
