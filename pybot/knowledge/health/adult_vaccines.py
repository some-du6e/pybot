"""Which vaccines an adult needs: the asks that name no single vaccine ("I'm due for a check-up, what
vaccinations do I need?", "Which shots should adults get?"). Flu shots (health.flu.shot), shingles
and the over-50 list (health.aging.*), travel vaccines (travel.health.vaccines) and how vaccines work
(school.health.vaccines_how) have their own entries. Before this, the pets.vet_visit fallback row took
these asks, since "check up" and "vaccin*" needed no pet word (dev 0.02)."""

from ._shared import CHILDREN, PETS

ENTRIES = [
    {"id": "health.vaccines.adults_need",
     "any": ["vaccine", "vaccines", "vaccination", "vaccinations", "immunization", "immunizations", "immunisation",
             "immunisations", "shots", "jabs", "boosters"],
     "also": [["need", "needs", "should i get", "should i have", "should adults", "do adults", "do i get", "due",
               "up to date", "recommended", "required", "adult", "adults", "grown up", "grown ups", "grownup",
               "grownups", "check up", "checkup", "physical"]],
     "not": PETS + CHILDREN + ["baby", "babies", "infant*", "toddler*", "teen*", "school", "college", "flu shot*",
                               "flu vaccine*", "shingles", "covid", "tetanus", "travel*", "trip", "abroad",
                               "country", "rabies", "vet", "older", "over 50", "over 60", "over 65", "senior*",
                               "elderly", "pregnan*", "side effect*", "how do vaccines", "how vaccines",
                               "history", "invented", "espresso", "tequila", "vodka", "whiskey", "drink*", "bar",
                               "basketball", "golf", "hockey", "soccer", "photo*", "camera", "pool", "shots of",
                               "screenshot*", "cost", "insurance", "near me", "where can"],
     "answers": ["Most adults need a flu shot every year, a tetanus booster (Td or Tdap) every 10 years, and an "
                 "updated COVID-19 vaccine when one is recommended. Depending on your age and health, your doctor "
                 "may add shingles and pneumococcal vaccines from age 50, hepatitis B up to 59 and HPV up to 26. "
                 "Bring your vaccine record to the check-up so they can fill any gaps."],
     "ask": ""},
]
