"""Lab work asks that had no row of their own: eye strain at the bench or microscope (screen eye strain is
technology.howto.eye_strain)."""

LAB = ["lab", "labs", "laboratory", "laboratories", "bench", "experiment*", "research"]

ENTRIES = [
    {"id": "work.lab.eye_strain",
     "any": ["eye strain", "eyestrain", "strain my eyes", "eyes get tired", "eyes are tired", "tired eyes",
             "eyes hurt", "eyes hurting", "eyes ache", "eyes aching", "eyes feel", "sore eyes", "eye fatigue",
             "eyes burn", "eyes water"],
     "also": [LAB + ["microscope", "microscopes", "microscopy", "pipett*", "lab work", "lab tech*"]],
     "not": ["screen time", "kids", "my child", "computer lab", "language lab"],
     "weight": 0.1,   # above technology.howto.eye_strain, whose screen setup misses microscope work
     "ask": "Do you spend most of that time at a microscope?",
     "answers": ["Look up from the eyepieces every 20 minutes and let your eyes rest on something across the room for "
                 "20 seconds. At the microscope, set the eyepiece spacing to match your eyes, adjust the diopter ring "
                 "so both eyes focus without effort, keep both eyes open, and turn the light down to the lowest level "
                 "that shows the detail. A short break away from the bench every hour helps too."]},
]
