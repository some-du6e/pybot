"""Stretches for one tight or stiff body part ("What's a good stretch for tight hips?"), which
stretching.py's flexibility entry answers with a general routine. The first part named in the
message picks the answer, so "hip flexors" comes before "hips"."""

# (phrases naming the part, answer); longer names first.
_PARTS = [
    (("hip flexor", "hip flexors"),
     "For tight hip flexors, do a kneeling lunge stretch: back knee on a cushion, tuck your pelvis under and squeeze "
     "that side's glute until the front of the hip opens. Hold 30 to 60 seconds per side once or twice a day, and get "
     "up from your chair every half hour, since long sitting is what tightens them."),
    (("it band", "itb", "outer thigh", "outer thighs"),
     "The IT band itself barely stretches, so work the muscles around it: foam roll your outer thigh and glutes, and "
     "do a standing cross-legged side bend and a figure-four stretch. Strengthening your hips with side-lying leg "
     "raises and clamshells is what fixes most IT band tightness."),
    (("lower back", "low back"),
     "For a stiff lower back, move gently: cat-cow for a minute, then child's pose, knees-to-chest and a lying twist "
     "to each side, about 30 to 60 seconds each. Tight hamstrings and hip flexors pull on your lower back, so stretch "
     "those too, and see a doctor if pain shoots down a leg."),
    (("upper back", "shoulder", "shoulders", "traps"),
     "For tight shoulders and upper back, do a doorway chest stretch, a cross-body arm stretch, thread-the-needle on "
     "all fours and slow arm circles, holding stretches about 30 seconds. Rows and band pull-aparts a few times a "
     "week fix the hunched posture behind most shoulder tightness."),
    (("hips", "hip"),
     "For tight hips, rotate through three stretches: a kneeling hip flexor lunge for the front, pigeon pose or a "
     "figure-four on your back for the outside, and a wide butterfly for the inner hip. Hold each 30 to 60 seconds "
     "per side most days, and a few minutes in a deep squat helps too."),
    (("hamstring", "hamstrings", "back of my legs", "back of my thighs"),
     "For tight hamstrings, lie on your back with a towel or strap around one foot and raise the straight leg until "
     "you feel a stretch, then try a standing hinge with soft knees and a flat back. Hold 30 seconds or longer, 2 or "
     "3 times per leg, keeping your back long rather than rounding to reach further."),
    (("neck",),
     "For a stiff neck, sit tall and gently tilt one ear toward your shoulder, turn your chin toward each shoulder, "
     "then tuck your chin straight back, holding each 15 to 30 seconds without forcing. Shoulder rolls and raising "
     "your screen to eye level help keep it from coming back."),
    (("calf", "calves"),
     "For tight calves, lean into a wall with one leg straight behind you and the heel down, then bend that knee "
     "slightly to reach the lower calf. Hold each 30 seconds, two or three times a day, and add slow heel drops off "
     "a step."),
    (("quad", "quads", "quadriceps", "thigh", "thighs"),
     "For tight quads, stand holding one ankle behind you with your knees together and hips pushed slightly forward, "
     "or kneel with your back foot up against a wall or couch for a deeper stretch. Hold 30 to 60 seconds per side, "
     "squeezing your glute to deepen it."),
    (("glute", "glutes", "butt", "piriformis"),
     "For tight glutes, lie on your back, cross one ankle over the opposite knee and pull that thigh toward you, or "
     "do pigeon pose. A seated twist with one leg crossed over hits them too; hold each 30 to 60 seconds per side."),
    (("chest", "pecs"),
     "For a tight chest, put your forearms on a doorframe at shoulder height and step through until you feel it "
     "across your chest, holding 30 seconds. Lying lengthwise on a foam roller with your arms open wide works well "
     "too."),
    (("wrist", "wrists", "forearm", "forearms"),
     "For stiff wrists, stand at a table with your palms down and fingers pointing toward you and gently lean back, "
     "then repeat on the backs of your hands. Hold 15 to 30 seconds each and add slow wrist circles, especially if "
     "you type a lot."),
    (("ankle", "ankles"),
     "For stiff ankles, do knee-to-wall reps: foot about a hand's width from a wall, push your knee forward to touch "
     "it without lifting your heel, 10 slow reps per side. Slow calf raises and ankle circles help, and looser ankles "
     "make squats much easier."),
]
_NAMES = [n for names, _ in _PARTS for n in names]


def _stretch(turn, ctx):
    text = " %s " % turn.text
    for names, line in _PARTS:
        if any(" %s " % n in text for n in names):
            return line
    return _PARTS[4][1]


ENTRIES = [
    {"id": "fitness.stretch.body_part",
     "any": ["stretch", "stretches", "stretching", "loosen", "loosen up", "tight", "tightness", "stiff", "stiffness",
             "mobility"],
     "also": [_NAMES,
              ["good", "best", "what", "which", "how", "help", "helps", "relieve", "loosen", "fix", "any", "ease",
               "release", "should i", "can i"]],
     "not": ["injur*", "sprain*", "surgery", "numb*", "tingl*", "pregnan*", "dog", "dogs", "cat", "cats", "horse",
             "jeans", "pants", "trousers", "shoes", "boots", "clothes", "shirt", "dress", "bra", "waistband",
             "budget", "schedule", "money", "deadline", "too tight", "baby", "toddler", "chicken", "turkey", "meat",
             "steak", "recipe", "brisket", "stiff drink", "broke*", "fracture*", "swollen", "swelling", "after a fall",
             "car accident", "whiplash", "arthritis", "chest pain", "heart", "tight chest", "chest feels tight",
             "chest is tight", "chest tightness", "drawers", "screw*", "bolt*", "lid", "lids", "jar", "jars", "nut",
             "nuts", "knot", "knots", "treasure chest", "toy chest", "ice chest"],
     "answers": [_stretch],
     "ask": ""},
]
