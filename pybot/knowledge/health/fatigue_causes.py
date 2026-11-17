"""Health: tiredness put down to diet or water ("I'm tired all the time. Could it be my diet?",
"Can dehydration make you tired?"). Sleep itself is pybot/modules/sleep_aspects.py's, which leaves
tiredness alone on purpose; low iron is health.nutrient.iron.low's, coffee health.habits.tired_coffee's."""

TIRED = ["tired", "tiredness", "exhausted", "exhaustion", "fatigue", "fatigued", "drained", "sluggish", "worn out",
         "no energy", "low energy", "lack of energy", "lethargic"]

# "I'm tired of my diet", "I'm too tired to cook, any dinner ideas?": other asks.
NOT_CAUSE = ["tired of", "sick of", "recipe*", "ideas", "meal plan*", "dog", "dogs", "cat", "cats", "puppy", "kitten*",
             "plant", "plants"]

ENTRIES = [
    {"id": "health.fatigue.diet",
     "any": ["my diet", "the diet", "bad diet", "poor diet", "unhealthy diet", "what i eat", "eating habits",
             "food i eat", "the way i eat", "my eating"],
     "also": [TIRED],
     "not": NOT_CAUSE,
     "answers": ["It could: skipping meals, lots of sugar and refined carbs, and too little protein, iron or water "
                 "can all leave you drained. Regular meals with protein, whole grains, fruit and vegetables keep "
                 "energy steadier; if it lasts for weeks, ask a doctor to check iron, B12, vitamin D and thyroid."]},
    {"id": "health.fatigue.dehydration",
     "any": ["dehydrat*", "enough water", "enough fluids", "more water", "drinking water", "water intake"],
     "also": [TIRED],
     "not": NOT_CAUSE,
     "answers": ["Yes: even mild dehydration can make you tired, foggy and headachy, often before you feel thirsty. "
                 "Keep a water bottle nearby and sip through the day, aiming for pale yellow urine, and have a glass "
                 "when you feel an energy dip."]},
]
