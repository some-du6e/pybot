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
     "answers": ["Yes, about the same amount: every breath of dry winter air carries moisture away, altitude speeds "
                 "up your breathing, and in the cold you simply feel less thirsty, so it's easy to fall behind. "
                 "Drink on a schedule, like a few gulps every lift ride or hour, keep the bottle inside your jacket "
                 "so it won't freeze, and take it easy on alcohol up high."],
     "ask": ""},
    {"id": "health.hydration.enhancers",
     "any": ["water drops", "flavor drops", "flavored drops", "flavoured drops", "flavor drop", "water enhancer*",
             "water flavoring*", "water flavouring*", "mio", "crystal light", "drink mix", "drink mixes",
             "flavor packets", "flavour packets", "powder packets", "drink powder*", "liquid iv", "liquid i v",
             "drops in my water", "drops to my water", "drops for my water", "drops for my bottle"],
     "not": PETS,
     "weight": 0.1,
     "answers": ["In moderation they're okay. Most are sugar-free, sweetened with sucralose, acesulfame potassium or "
                 "stevia, which are considered safe, and anything that gets you drinking more water helps. Some also "
                 "add dyes, caffeine or a lot of sodium, so read the label, and for a simpler swap try sparkling "
                 "water, sliced citrus or cucumber, or a little 100% fruit juice."],
     "ask": ""},
]
