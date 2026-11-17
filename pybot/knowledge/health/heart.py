"""Health: the numbers from a check-up. Lowering cholesterol and what its levels mean, normal blood
pressure and measuring it at home, and a healthy BMI.

Lowering blood pressure stays with the topic fallback (health.blood_pressure), whether a food is bad
for cholesterol with the food verdicts, and definitions ("what is BMI?") with the glossary.
"""

from ._shared import PETS

_NORMAL = ("normal", "healthy", "good level", "good levels", "good number", "what should my", "numbers", "range",
           "ranges", "levels", "what is high", "what is low", "considered high", "considered low", "too high",
           "too low", "is high", "is low", "mean", "means", "reading", "readings", "ideal")

_MEASURE = ("measure", "measuring", "check my blood pressure", "take my blood pressure", "taking my blood pressure",
            "at home", "home monitor", "monitor", "cuff", "machine")


def _cholesterol(turn, ctx):
    if turn.has_any(_NORMAL) and not turn.has_any(("lower", "lowering", "reduce", "reducing", "bring down",
                                                   "bring it down", "get it down", "naturally")):
        return ("For adults, total cholesterol under 200 mg/dL (about 5.2 mmol/L) is desirable, LDL, the 'bad' kind, "
                "under 100 mg/dL (2.6 mmol/L), HDL, the 'good' kind, at least 40 mg/dL for men and 50 for women, "
                "and triglycerides under 150 mg/dL. Your doctor reads them together with your blood pressure, age "
                "and smoking to judge your heart risk.")
    return ("Eat more soluble fiber from oats, beans, lentils, apples and barley, swap butter, fatty red meat, cheese "
            "and fried or processed foods for olive oil, nuts, avocado and oily fish like salmon, and aim for 150 "
            "minutes of exercise a week. Losing a little weight, quitting smoking and drinking less help too. "
            "Recheck in about three months; if it's still high, your doctor may suggest a statin.")


def _pressure(turn, ctx):
    if turn.has_any(_MEASURE):
        return ("Sit quietly for 5 minutes with your back supported, feet flat and arm resting at heart height, put "
                "the cuff on bare skin above the elbow, and don't talk. Take two readings a minute apart, morning "
                "and evening, before coffee or exercise, and log them for your doctor. An upper-arm cuff from a "
                "brand like Omron is more accurate than a wrist one.")
    return ("Normal is below 120/80 mmHg. A top number of 120 to 129 with a bottom under 80 is elevated, 130/80 or "
            "higher is high blood pressure, and 180/120 or above is an emergency. The top number (systolic) is the "
            "pressure as your heart beats, the bottom (diastolic) the pressure between beats.")


ENTRIES = [
    {"id": "health.heart.cholesterol",
     "any": ["cholesterol", "ldl", "hdl", "triglycerides"],
     "also": [["lower", "lowering", "reduce", "reducing", "bring down", "bring it down", "get it down", "naturally",
               "improve", "high", "worried", "concerned", "borderline", "elevated", "tips", "what can i do",
               "how can i", "how do i"] + list(_NORMAL)],
     "not": PETS + ["egg", "eggs", "shrimp", "coconut oil", "butter", "cheese", "is it bad", "are they bad",
                    "bad for", "good for", "raise", "raises", "what is cholesterol", "what is ldl", "what is hdl",
                    "stand for", "medication*", "statin*", "side effect*"],
     "answers": [_cholesterol],
     "ask": ""},
    {"id": "health.heart.blood_pressure",
     "any": ["blood pressure"],
     "also": [list(_NORMAL) + list(_MEASURE) + ["what is a good", "what is a healthy", "what is normal",
                                                "what does"]],
     "not": PETS + ["lower*", "reduce*", "bring down", "bring it down", "get it down", "naturally", "medication*",
                    "pill*", "salt", "sodium", "diet", "foods", "exercise", "caffeine", "coffee", "stress*",
                    "pregnan*", "kid*", "child*"],
     "answers": [_pressure],
     "ask": ""},
    {"id": "health.heart.bmi",
     "any": ["bmi", "body mass index"],
     "not": PETS + ["what is bmi", "what is a bmi", "what does bmi stand", "stand for", "kid*", "child*",
                    "teen*", "baby", "babies"],
     "answers": ["A healthy BMI for adults is 18.5 to 24.9; 25 to 29.9 counts as overweight and 30 or more as obese. "
                 "BMI is your weight in kilograms divided by your height in meters squared, so 70 kg at 1.75 m is "
                 "about 22.9. It doesn't tell muscle from fat, so a waist under about 35 inches (88 cm) for women "
                 "and 40 inches (102 cm) for men is a useful second check."],
     "ask": ""},
]
