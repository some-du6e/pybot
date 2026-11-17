"""Health: breathing exercises for stress and anxiety. A guided exercise to try now, whether
breathing exercises help, 4-7-8 breathing, box breathing and belly (diaphragmatic) breathing.

"What are some breathing exercises?" is a list ask for the examples row health.breathing, and
"what is box breathing?" a definition for the glossary, so the guided answer steps aside for
list asks. Breathing as a symptom ("short of breath") and breathing in swimming, running or
singing are kept out."""

from ._shared import PETS, SLEEP, has, is_yesno

# Breathing as a symptom or as a sports or singing skill: another topic.
NOT_CALM = PETS + ["swim*", "running", "runner*", "jog*", "singing", "sing", "singer*", "choir", "asthma", "copd",
                   "short of breath", "shortness of breath", "trouble breathing", "difficulty breathing",
                   "hard to breathe", "can not breathe", "breathing problem*", "wheez*", "chest pain", "snor*",
                   "sleep apnea", "baby", "babies", "newborn", "infant", "toddler", "cpr", "pranayama", "lifting",
                   "squat*", "deadlift*", "plank*"]


_WORKS = frozenset(("help", "helps", "helped", "work", "works", "effective", "really", "actually", "true", "good",
                    "reduce", "relieve", "lower", "calm", "heard", "read", "told", "worth"))


def _guided(turn, ctx):
    if turn.qtype == "list":
        return ""  # "What are some breathing exercises?": the examples list answers it
    if has(turn, *SLEEP):
        return ("For sleep, try 4-7-8 breathing in bed: breathe in through your nose for 4 counts, hold for 7, then "
                "breathe out slowly through your mouth for 8. Do four rounds. The long, slow exhale slows your heart "
                "rate and tells your body it's safe to switch off.")
    # "Can breathing exercises help with stress?" gets a verdict; "Can you guide me through one?" the exercise.
    if (is_yesno(turn) or turn.qtype == "statement") and turn.wordset & _WORKS:
        return ("Yes, slow breathing is one of the quickest ways to calm down: a longer out-breath switches on the "
                "body's relaxation response and slows your heart rate within a few minutes. Try breathing in through "
                "your nose for 4 counts and out through your mouth for 6, for 2 to 5 minutes, or box breathing: in, "
                "hold, out and hold for 4 counts each.")
    return ("Try this one: breathe in gently through your nose for a count of 4, letting your belly rise, then breathe "
            "out slowly through your mouth for a count of 6. Keep going for 2 to 5 minutes. The longer out-breath "
            "tells your nervous system to relax. Box breathing (in 4, hold 4, out 4, hold 4) is a good one to try "
            "next.")


ENTRIES = [
    {"id": "health.breathing.exercise",
     "any": ["breathing exercise*", "breathing technique*", "breathing method*", "breathing practice*",
             "breathing routine*", "breathwork", "breath work", "deep breathing", "deep breaths", "deep breath",
             "breathe deeply", "slow breathing", "calm breathing", "breathing to calm", "breathing for anxiety",
             "breathing for stress", "breathing helps", "breathing help", "how to breathe", "how should i breathe",
             "breathe to calm", "breathe to relax"],
     "not": NOT_CALM + ["4 7 8", "478", "box breathing", "square breathing", "belly breathing", "diaphragm*",
                        "what is breathwork", "what is deep breathing", "yoga", "meditat*", "at work", "my desk",
                        "at my desk", "workday"],
     "answers": [_guided],
     "weight": 0.05,  # above a topic verdict (0.50) that would answer "can breathing exercises help?" about meditation
     "ask": ""},

    {"id": "health.breathing.478",
     "any": ["4 7 8", "478 breathing", "478 technique", "478 method", "four seven eight"],
     "not": ["sequence", "pattern", "number*", "next", "add", "plus", "sum", "multiply", "divide"],
     "answers": ["Breathe in quietly through your nose for 4 counts, hold your breath for 7, then breathe out "
                 "completely through your mouth with a soft whoosh for 8. That's one round; do 4 rounds, once or "
                 "twice a day. Dr. Andrew Weil popularized it, and the long exhale slows your heart rate, which is "
                 "why many people use it to fall asleep."],
     "weight": 0.05,
     "ask": ""},

    {"id": "health.breathing.box",
     "any": ["box breathing", "square breathing", "4 4 4 4", "box breath", "box breaths"],
     "not": ["what is box breathing", "what is square breathing"],
     "answers": ["Breathe in through your nose for 4 seconds, hold for 4, breathe out slowly for 4, then hold empty "
                 "for 4, like tracing the sides of a square. Repeat for 4 to 5 minutes, sitting upright with your "
                 "shoulders relaxed. Navy SEALs use it to stay calm under pressure, and it works anywhere, even in "
                 "a meeting."],
     "weight": 0.05,
     "ask": ""},

    {"id": "health.breathing.belly",
     "any": ["belly breathing", "diaphragmatic breathing", "breathe from my diaphragm", "breathe with my diaphragm",
             "breathing from the diaphragm", "breathe from the diaphragm", "abdominal breathing",
             "breathe into my belly", "breathe into my stomach", "stomach breathing"],
     "not": NOT_CALM,
     "answers": ["Sit or lie down with one hand on your chest and one on your belly. Breathe in slowly through your "
                 "nose so the hand on your belly rises while the one on your chest stays still, then breathe out "
                 "through pursed lips as your belly falls. Practice for 5 to 10 minutes a day, and once it feels "
                 "natural, use it whenever stress builds."],
     "weight": 0.05,
     "ask": ""},
]
