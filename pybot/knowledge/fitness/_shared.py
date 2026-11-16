"""Word lists shared by the fitness knowledge files (no ENTRIES here, so the knowledge module skips it).

EXERCISE is an `also` group: the message is about working out. It leaves out bare "fit" ("clothes
that fit"), "train" (the railway kind) and "routine" (skincare, bedtime), which mean other things.

PAIN is a `not` list: "my legs hurt after the gym" is an injury or health question, not a request
for a leg workout.

Running, motivation, weight loss, muscle gain and team sports have their own task (see
docs/fitness.md), so these files leave them alone.
"""

EXERCISE = ["exercise", "exercises", "exercising", "workout", "workouts", "work out", "working out",
            "works out", "training", "strength training", "fitness", "gym", "gyms", "get fit", "getting fit",
            "stay fit", "keep fit", "fitter", "in shape", "get in shape", "lift weights", "lifting weights",
            "weight training", "strengthen", "strengthening", "tone up", "toning", "build strength"]

PAIN = ["pain", "painful", "hurt", "hurts", "hurting", "injury", "injuries", "injured", "sprain", "sprained",
        "strain", "strained", "pulled", "broken", "fracture", "swollen", "swelling", "numb", "numbness",
        "tingling", "cramp", "cramps", "surgery", "doctor", "physio", "physical therapy", "arthritis", "broke",
        "fractured", "torn", "dislocated", "bruised", "chest pain", "dizzy", "faint", "short of breath",
        "breathless", "asthma", "wheezing"]

# Messages about the motivation, weight-loss and muscle-gain topics of the sibling fitness task.
OTHER_TASK = ["motivated", "motivation", "motivate", "unmotivated", "lose weight", "losing weight",
              "weight loss", "lose fat", "burn fat", "belly fat", "gain weight", "gain muscle", "build muscle",
              "muscle gain", "bulk up", "bulking", "protein", "what should i eat", "what to eat"]


def is_yesno(turn):
    """True for a yes/no ask ("is yoga good for stress?"), so an answer can open with "Yes,"."""
    return turn.qtype == "yesno"


def has(turn, words):
    """True when any of the single words appears in the message."""
    return bool(turn.wordset & frozenset(words))
