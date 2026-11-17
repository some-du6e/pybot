"""Glossary: sound and hearing terms from school science ("what is resonance", "what is a hertz",
"what is the eardrum"). Sound waves, pitch, echo and decibels live in physical_science.py.
Format in docs/glossary.md."""

SOUND = ["sound", "sounds", "music", "musical", "pitch", "note", "notes", "frequency", "hearing", "hear",
         "instrument", "instruments", "voice", "singing", "audio", "speaker", "speakers"]

TERMS = [
    {"term": "noise",
     "def": "Noise is unwanted or unpleasant sound, like traffic, a barking dog or a leaf blower. Noise above about "
            "85 decibels, like a loud concert, can damage hearing over time, which is why earplugs help."},
    {"term": "tone", "sense": SOUND,
     "def": "A tone is a sound with a steady pitch, like one note played on a flute. In music, tone also means the "
            "quality of a sound, which is why a violin and a trumpet sound different on the same note."},
    {"term": "resonance",
     "def": "Resonance is when something vibrates strongly because it's pushed at its own natural frequency, like a "
            "swing going higher when you push in time, or a singer shattering a glass with the right note. A "
            "guitar's hollow body uses it to make the strings louder."},
    {"term": "hertz", "aka": ["hz"], "no_plural": True,
     "def": "A hertz (Hz) is the unit of frequency: one vibration or cycle per second. People hear from about 20 Hz "
            "to 20,000 Hz, and the A above middle C, which orchestras tune to, is 440 Hz."},
    {"term": "infrasound",
     "def": "Infrasound is sound too low for people to hear, below about 20 hertz. Elephants and whales use it to "
            "call to each other over long distances, and earthquakes and volcanoes make it too."},
    {"term": "loudness",
     "def": "Loudness is how strong a sound seems, which depends mostly on how big its vibrations are (the amplitude). "
            "It's measured in decibels: a whisper is about 30 dB and a rock concert about 110 dB."},
    {"term": "eardrum", "aka": ["ear drum", "tympanic membrane"],
     "def": "The eardrum is a thin, tight membrane at the end of the ear canal that vibrates when sound waves hit "
            "it. It passes the vibrations to three tiny bones in the middle ear, which carry them to the inner ear."},
    {"term": "cochlea",
     "def": "The cochlea is a snail-shaped, fluid-filled tube in the inner ear that turns sound vibrations into nerve "
            "signals. Thousands of tiny hair cells inside it pick up different pitches and signal the brain."},
    {"term": "sonar",
     "def": "Sonar finds objects underwater by sending out pulses of sound and timing their echoes, the same trick "
            "bats and dolphins use. Ships use it to map the seafloor and find fish and submarines; the name stands "
            "for sound navigation and ranging."},
    {"term": "soundproofing", "aka": ["sound proofing"],
     "def": "Soundproofing is stopping sound from passing between spaces, using dense or layered materials like "
            "thick drywall, insulation, solid doors and sealed gaps. Soft things like rugs and curtains only cut "
            "echo inside a room."},
]
