"""Health: cutting back on caffeine, and the user's own dentist visits (nerves, how often to go).

Without these, "How do I avoid caffeine withdrawal?" got a list of coffee drinks and "I'm nervous
about my dentist appointment" got brushing tips. Caffeine and sleep asks stay with the sleep
module's caffeine row; pets' teeth stay with pets.vet.dental_cleaning; kids' first dental visits
with the family entries.
"""

from ._shared import KIDS, PETS

_DENTIST = ["dentist*", "dental appointment*", "dental visit*", "dental check*", "dental exam*", "dental cleaning*",
            "teeth cleaning*", "teeth cleaned", "orthodontist*", "hygienist*"]

ENTRIES = [
    {"id": "health.caffeine.limit",
     "any": ["caffeine", "coffee", "coffees", "cups of coffee", "espresso*", "energy drink*", "lattes", "cold brew"],
     "also": [["too much", "safe amount", "safe limit", "limit", "how many cups", "how much caffeine", "how much coffee",
               "overdo*", "is that bad", "is that okay", "is that ok", "is that a lot", "bad for me",
               "bad for you", "unhealthy", "healthy amount", "max", "maximum"]],
     "not": PETS + ["grounds", "brew ratio", "ratio", "french press", "beans", "scoop*", "tablespoon*", "grams of coffee",
                    "maker", "machine", "price", "cost", "cut back", "cut down", "quit*", "withdrawal", "pregnan*",
                    "breastfeed*", "kid*", "child*", "teen*", "son", "daughter", "stain*", "teeth", "hydrat*",
                    "dehydrat*", "water", "fluid*", "diuretic", "count toward*"],
     "answers": ["Up to about 400 mg of caffeine a day is fine for most healthy adults, roughly four 8-ounce cups of "
                 "brewed coffee, though a large cafe coffee can hold 300 mg on its own. Jitters, a racing heart, an "
                 "upset stomach or poor sleep mean you're past your own limit, so cut back gradually and stop by early "
                 "afternoon."],
     "ask": ""},
    {"id": "health.caffeine.cut_back",
     "any": ["caffeine withdrawal", "coffee withdrawal", "withdrawal headache*", "caffeine headache*",
             "cut back on coffee", "cut down on coffee", "cutting back on coffee", "cutting down on coffee",
             "drink less coffee", "drinking less coffee", "quit coffee", "quitting coffee", "give up coffee",
             "giving up coffee", "stop drinking coffee", "cut back on caffeine", "cut down on caffeine",
             "cutting back on caffeine", "cutting down on caffeine", "quit caffeine", "quitting caffeine",
             "give up caffeine", "giving up caffeine", "reduce my caffeine", "reducing my caffeine",
             "wean myself off coffee", "wean myself off caffeine", "get off caffeine", "addicted to coffee",
             "addicted to caffeine", "caffeine addiction"],
     "not": PETS + ["pregnan*", "breastfeed*", "my son", "my daughter", "my kid", "my kids", "teen*"],
     "answers": ["Cut back gradually rather than stopping cold turkey: drop about half a cup every few days, mix "
                 "regular with decaf, and swap the afternoon cup for tea or water. Withdrawal headaches and "
                 "tiredness usually peak after a day or two and fade within a week; extra water, a walk in "
                 "daylight and an ordinary pain reliever help in the meantime."]},

    {"id": "health.dentist.nervous",
     "any": ["nervous", "anxious", "scared", "afraid", "frightened", "terrified", "dread*", "phobia", "fear of",
             "anxiety", "calm my nerves", "less nervous", "less anxious", "hate going"],
     "also": [_DENTIST + ["filling", "fillings", "root canal*", "tooth pulled", "wisdom teeth", "wisdom tooth"]],
     "not": PETS + KIDS + ["vet", "vets"],
     "answers": ["You're far from alone, and dentists see nervous patients every day. Tell them when you book and "
                 "again in the chair, and agree on a hand signal to pause. Book a morning slot so you don't stew "
                 "all day, bring headphones with music, and breathe slowly, in for 4 and out for 6. If the fear "
                 "is strong, ask about numbing gel or sedation."],
     "ask": ""},

    {"id": "health.dentist.how_often",
     "any": ["how often", "how frequently", "how many times a year", "how regularly"],
     "also": [_DENTIST],
     "not": PETS + ["vet", "vets", "brush*", "floss*", "toothbrush*", "mouthwash"],
     "answers": ["Most people should see the dentist for a check-up and cleaning every six months. If your teeth "
                 "and gums are healthy, some dentists stretch that to once a year, while gum disease, frequent "
                 "cavities, smoking or diabetes can mean every three to four months."]},
]
