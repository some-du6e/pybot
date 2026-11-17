"""Health: cancer and health screenings for adults. When to start and which options there are for
colon cancer, mammograms, cervical (Pap and HPV) tests, prostate PSA tests, skin checks and how
often to check cholesterol, plus colonoscopy prep and a by-age overview.

Screenings for older adults as a group belong to health.aging.screenings; lowering cholesterol or
reading a blood pressure number to health.heart.*.
"""

from ._shared import PETS

# "Screen" in its other senses: films, tenants, job candidates, phone calls, window screens.
NOT_SCREEN = PETS + ["movie*", "film*", "tenant*", "background", "job", "candidate*", "interview*", "screen time",
                     "screens", "screened in", "porch", "window*", "calls", "call screening", "sunscreen"]

WHEN = ["when", "start*", "age", "how often", "should i", "do i need", "do i have to", "need one", "get one",
        "options", "kinds", "types", "which test", "what test", "how frequently", "every year", "screen*", "turned",
        "turning", "years old", "is that true", "recommend*"]

ENTRIES = [
    {"id": "health.screening.colon",
     "any": ["colon cancer", "colorectal", "colonoscopy", "colonoscopies", "cologuard", "fit test*", "stool test*",
             "colon screening*", "bowel cancer", "bowel screening*"],
     "also": [WHEN],
     "not": NOT_SCREEN + ["prep", "prepare", "preparing", "before my colonoscopy", "before a colonoscopy",
                          "symptom*", "sign*"],
     "weight": 0.05,
     "answers": ["That's right: US guidelines now begin colorectal cancer screening at 45 for anyone at average "
                 "risk. You can choose a colonoscopy once every 10 years, a FIT stool kit you mail in every year, or "
                 "a stool DNA test like Cologuard every 3 years; a positive stool test then needs a colonoscopy. If "
                 "a parent or sibling had colon cancer, start earlier."],
     "ask": ""},
    {"id": "health.screening.colonoscopy_prep",
     "any": ["colonoscopy", "colonoscopies"],
     "also": [["prep", "prepare", "preparing", "the day before", "before my", "before a", "what to eat", "can i eat",
               "clear liquid*", "drink the", "what to expect", "expect", "how long does", "recovery", "afterward*",
               "after my", "after a"]],
     "not": PETS,
     "weight": 0.05,
     "answers": ["The day before, you switch to clear liquids only, like broth, apple juice, clear sports drinks and "
                 "jelly without red or purple dye, and drink the bowel prep your doctor prescribed, usually split "
                 "between the evening and early morning. Stay near a bathroom, and arrange a ride home, since you'll "
                 "be sedated; the test itself takes about 30 minutes."],
     "ask": ""},
    {"id": "health.screening.mammogram",
     "any": ["mammogram", "mammograms", "breast cancer screening*", "breast screening*", "breast exam*"],
     "also": [WHEN + ["first", "hurt", "hurts", "painful", "expect", "prepare", "worried", "nervous", "scared"]],
     "not": NOT_SCREEN,
     "answers": ["Most US guidelines now advise a mammogram every 2 years from age 40 to 74 for women at average risk, "
                 "and some groups say yearly; start earlier or add an MRI with a strong family history or a BRCA gene. "
                 "It takes about 20 minutes and pinches for a few seconds; book it for the week after your period, "
                 "and skip deodorant that day."],
     "ask": ""},
    {"id": "health.screening.cervical",
     "any": ["pap smear*", "pap test*", "cervical screening*", "cervical cancer screening*", "hpv test*",
             "smear test*"],
     "not": NOT_SCREEN,
     "answers": ["Cervical screening usually starts at 21 with a Pap test every 3 years; from 30 to 65 you can switch to "
                 "an HPV test every 5 years or keep the Pap every 3, and most people can stop after 65 if past results "
                 "were normal. It takes a few minutes and feels like pressure more than pain."],
     "ask": ""},
    {"id": "health.screening.prostate",
     "any": ["psa test*", "psa screening*", "prostate cancer screening*", "prostate exam*", "prostate screening*",
             "prostate check*", "screened for prostate", "screening for prostate"],
     "not": NOT_SCREEN,
     "answers": ["Men aged 55 to 69 are advised to talk with their doctor about a PSA blood test, since it can catch "
                 "cancer early but also leads to false alarms and treating slow cancers that would never cause harm. "
                 "Black men and those with a father or brother who had prostate cancer should start that talk at 40 to "
                 "45."],
     "ask": ""},
    {"id": "health.screening.cholesterol",
     "any": ["cholesterol test*", "cholesterol check*", "cholesterol checked", "check my cholesterol",
             "test my cholesterol", "lipid panel*", "lipid test*", "cholesterol screening*"],
     "also": [WHEN + ["fast", "fasting", "eat before"]],
     "not": PETS,
     "answers": ["Healthy adults should get cholesterol checked every 4 to 6 years from about age 20, and every year or "
                 "two after 40 or with risks like diabetes, high blood pressure, smoking or a family history of heart "
                 "disease. It's a simple blood test; many labs no longer need you to fast, but ask, since some still "
                 "want 9 to 12 hours."],
     "ask": ""},
    {"id": "health.screening.skin",
     "any": ["skin check*", "skin cancer screening*", "mole check*", "check my moles", "skin exam*",
             "mole checked", "moles checked"],
     "not": PETS,
     "answers": ["Check your own skin once a month for moles that are new, growing, itchy or bleeding, or have uneven "
                 "edges or several colors, and show any you're unsure of to a doctor. A yearly check with a "
                 "dermatologist makes sense if you've had skin cancer, have many moles, very fair skin or a family "
                 "history."],
     "ask": ""},
    {"id": "health.screening.by_age",
     "any": ["screening", "screenings", "screened", "health checks", "health tests", "tests should i get",
             "tests do i need", "checkups do i need", "check ups do i need"],
     "also": [["age", "years old", "in my 20s", "in my 30s", "in my 40s", "in my 50s", "turned", "turning", "turn",
               "which", "what", "do i need", "should i get", "should i have", "recommend*"]],
     "not": NOT_SCREEN + ["colon", "colorectal", "colonoscop*", "mammogram*", "breast", "cervical", "pap", "prostate",
                          "psa", "cholesterol", "skin", "mole*", "older", "senior*", "elderly", "retire*",
                          "my parents", "my mom", "my dad", "baby", "newborn*", "pregnan*", "dog*", "cat*",
                          "drug*", "std*", "sti", "hearing", "vision", "eye*", "school"],
     "answers": ["The core adult screenings are a blood pressure check every year or two, cholesterol every 4 to 6 "
                 "years, diabetes screening from 35 if you're overweight, cervical screening from 21, mammograms from "
                 "40 and colon cancer screening from 45. Your doctor adjusts the list for your family history at your "
                 "yearly physical."],
     "ask": ""},
]
