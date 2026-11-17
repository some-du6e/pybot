"""Health: first aid for exposures that first_aid.py does not cover. Breathing in fumes from mixed
cleaners or pool chemicals, and how to use an epinephrine auto-injector (EpiPen).

Swallowed products belong to health.first_aid.swallowed_product, which mixing warnings
(home.safety.mixing_cleaners) do not replace: these entries answer someone already exposed.
"""

from ._shared import PETS

CHEMICAL = ["bleach", "ammonia", "chlorine", "cleaner", "cleaners", "cleaning product*", "cleaning spray*",
            "chemical", "chemicals", "pool chemical*", "drain cleaner", "oven cleaner", "toilet bowl cleaner",
            "mixed", "mixing", "fumes", "spray paint", "paint thinner", "solvent*"]

ENTRIES = [
    {"id": "health.first_aid.fumes",
     "any": ["coughing", "cough", "coughs", "breathed in", "breathe in", "inhaled", "inhaling", "breathing in",
             "throat burns", "throat is burning", "burning throat", "eyes burn*", "eyes are burning", "can not breathe",
             "hard to breathe", "short of breath", "chest hurts", "chest feels tight", "wheez*", "dizzy",
             "lightheaded", "headache from the", "got a whiff", "sniffed"],
     "also": [CHEMICAL],
     "not": PETS + ["swallowed", "drank", "ate some", "allerg*", "asthma attack", "smoke", "smoking", "cigarette*",
                    "vape", "vaping", "cold", "flu", "covid", "carbon monoxide", "gas leak", "mold"],
     "weight": 0.1,
     "answers": ["Leave the room and get to fresh air now, opening windows on the way only if it's quick, and keep "
                 "everyone out until it airs out. Call Poison Control at 1-800-222-1222 for advice, and call 911 if "
                 "anyone is wheezing, struggling to breathe or has chest pain, or the coughing won't stop. Rinse any "
                 "splashes off skin or eyes under running water for 15 minutes."],
     "ask": ""},
    {"id": "health.first_aid.epipen_use",
     "any": ["epipen", "epipens", "epi pen", "epi pens", "auto injector*", "autoinjector*", "epinephrine pen*",
             "auvi q", "adrenaline pen*", "adrenaline auto injector*"],
     "also": [["how do i use", "how to use", "how do you use", "how would i use", "use one", "use it", "use her",
               "use his", "how does", "inject", "give it", "give her", "give him", "where do", "steps", "administer",
               "what do i do", "how do i give"]],
     "not": PETS + ["expired", "expire*", "cost", "price", "insurance", "prescription", "carry", "store", "travel",
                    "flight", "school nurse"],
     "weight": 0.1,
     "answers": ["Pull off the blue safety cap, hold the pen in your fist with the orange tip down, and push it hard "
                 "into the outer thigh, through clothes if needed, until it clicks; hold it there for 3 seconds. Then "
                 "call 911 even if they feel better, and use a second pen if symptoms aren't easing after 5 to 15 "
                 "minutes. Remember: blue to the sky, orange to the thigh."],
     "ask": ""},
]
