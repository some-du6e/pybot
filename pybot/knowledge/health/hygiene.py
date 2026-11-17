"""Health: hand hygiene. How long to scrub and when to wash, whether the water temperature or
antibacterial soap matters, and whether hand sanitizer is as good as soap and how to use it.

The how-long and when entries match "hands" with a washing word and the kind of ask, so they catch
wordings the school phrase list misses ("rushes through washing his hands"). Why handwashing matters
belongs to school.health.why_wash_hands and dry, cracked hands to school.health.dry_hands.
"""

from ._shared import PETS

HANDS = ["hands", "handwashing", "hand washing", "hand hygiene"]
WASH = ["wash", "washes", "washing", "washed", "scrub", "scrubs", "scrubbing", "lather*", "soap", "soapy"]
# Washing something else by hand, or skin care, which have entries of their own.
NOT_HANDS = PETS + ["dishes", "laundry", "clothes", "sweater*", "delicates", "machine", "car", "dry skin", "eczema",
                    "cracked", "chapped", "lotion", "dryer", "sanitizer*", "sanitiser*"]

ENTRIES = [
    {"id": "health.hands.how_long",
     "any": HANDS,
     "also": [WASH, ["how long", "seconds", "long enough", "rush*", "too fast", "too quick*", "properly",
                     "the right way", "correct way", "correctly", "get them clean", "get clean", "steps",
                     "thoroughly"]],
     "not": NOT_HANDS,
     "answers": ["Twenty seconds of lathering is the target, roughly two rounds of the \"Happy Birthday\" song, and "
                 "most people stop well short of it. Rub the palms, backs, thumbs, the spaces between the fingers "
                 "and the fingertips and nails, then rinse and dry on a clean towel; a sand timer or a favorite song "
                 "by the sink keeps kids going."],
     "ask": ""},
    {"id": "health.hands.when",
     "any": HANDS,
     "also": [WASH, ["how often", "how many times", "when should", "when do i", "when to", "a day"]],
     "not": NOT_HANDS + ["too often", "too much", "how long", "seconds"],
     "answers": ["Wash before eating, cooking or touching your face, and after the toilet, changing a diaper, blowing "
                 "your nose, coughing or sneezing, handling raw meat, rubbish or pets, and coming home from public "
                 "places. In cold and flu season that's often 8 to 10 times a day, so keep hand cream by the sink."],
     "ask": ""},
    # A hygiene id: senses masks "cold" for health.* ids, where it would mean the illness.
    {"id": "hygiene.hands.water_temperature",
     "any": ["hot water", "warm water", "cold water", "water temperature", "temperature of the water", "how hot"],
     "also": [HANDS, WASH],
     "not": NOT_HANDS + ["drink*", "shower*", "bath", "baths", "face", "hair"],
     "answers": ["It barely matters: studies find cold water cleans hands about as well as hot, because the soap and "
                 "20 seconds of scrubbing are what lift germs off. Use whatever's comfortable; very hot water mostly "
                 "just dries out your skin."],
     "ask": ""},
    {"id": "health.hands.antibacterial",
     "any": ["antibacterial", "anti bacterial", "antimicrobial", "regular soap", "plain soap", "normal soap",
             "bar soap", "liquid soap", "triclosan"],
     "also": [HANDS + ["germs", "hand soap"]],
     "not": NOT_HANDS + ["body wash", "face", "acne", "dish soap"],
     "answers": ["Plain soap works just as well: the FDA found antibacterial soaps don't prevent illness better than "
                 "ordinary soap and water, and it banned triclosan and similar ingredients from them in 2016. Bar or "
                 "liquid doesn't matter either; scrubbing for 20 seconds is what counts."],
     "ask": ""},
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
