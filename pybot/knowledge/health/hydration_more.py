"""Health: more hydration asks. Whether you need as much water in cold weather, on the slopes or
at altitude, and whether flavored water drops, powders and other water enhancers are healthy.

Water during a workout belongs to fitness.recovery.hydration and the daily amount to
school.nutrition.water_per_day. The cold-weather entry has a weather id because senses masks
"cold" for health.* ids, where it would mean the illness.
"""

from ._shared import PETS

DRINK = ["water", "hydrat*", "dehydrat*", "drink", "drinking", "fluids", "thirsty", "thirst"]

ENTRIES = [
    {"id": "weather.cold.hydration",
     "any": ["cold weather", "in the cold", "cold out", "the cold", "winter", "skiing", "ski", "ski trip",
             "snowboard*", "altitude", "mountains", "freezing", "snow", "chilly", "below zero"],
     "also": [DRINK, ["as much", "still need", "need to drink", "do i need", "really need", "should i drink",
                      "how much", "less", "more", "enough", "dehydrat*"]],
     "not": PETS + ["plant*", "garden*", "pipes", "pipe", "car", "radiator", "hose", "pool", "hot water", "heater",
                    "boil*", "cold water", "ice water", "shower*", "bath*", "swim*", "face", "hair", "skin"],
     "weight": 0.1,
     "answers": ["Yes, about as much: cold, dry air pulls moisture out with every breath, altitude makes you breathe "
                 "faster, and the cold dulls your thirst, so you can get dehydrated without noticing. Sip water "
                 "through the day even when you're not thirsty, carry a bottle inside your jacket so it doesn't "
                 "freeze, and go easy on alcohol at altitude."],
     "ask": ""},
    {"id": "health.hydration.enhancers",
     "any": ["water drops", "flavor drops", "flavored drops", "flavoured drops", "flavor drop", "water enhancer*",
             "water flavoring*", "water flavouring*", "mio", "crystal light", "drink mix", "drink mixes",
             "flavor packets", "flavour packets", "powder packets", "drink powder*", "liquid iv", "liquid i v",
             "drops in my water", "drops to my water", "drops for my water", "drops for my bottle"],
     "not": PETS,
     "weight": 0.1,
     "answers": ["They're fine in moderation: most are sugar-free, sweetened with sucralose, acesulfame or stevia, and "
                 "if they help you drink more water, that's a win. Some add dyes, caffeine or a lot of sodium, so check "
                 "the label; for a cleaner option, try sparkling water, a squeeze of lemon or lime, or a splash of 100% "
                 "juice."],
     "ask": ""},
]
