"""Body language signals: what crossed arms, eye contact, nodding, fidgeting and other gestures
usually mean. The fallback primer (school.communication) covers verbal versus non-verbal in general."""

_CUE = ["mean", "means", "meaning", "say", "says", "show", "shows", "signal", "signals", "tell", "tells", "indicate",
        "indicates", "suggest", "suggests", "communicate", "communicates", "sign of", "a sign"]

ENTRIES = [
    {"id": "school.communication.crossed_arms",
     "any": ["crossed arms", "crossing arms", "crossing their arms", "crosses their arms", "cross their arms",
             "arms crossed", "folded arms", "arms folded", "crosses his arms", "crosses her arms", "cross your arms",
             "crossing your arms"],
     "also": [_CUE + ["why", "what"]],
     "answers": ["Crossed arms often signal that someone feels defensive, closed off or unconvinced, especially with a "
                 "frown or leaning back. But context matters: people also cross their arms when they're cold, tired, "
                 "concentrating or simply comfortable, so look at their face and the situation too."]},
    {"id": "school.communication.eye_contact",
     "any": ["eye contact", "look you in the eye", "looks you in the eye", "look me in the eye", "avoid eye contact",
             "avoids eye contact", "avoiding eye contact", "avoid looking", "will not look at me", "won't look at me",
             "does not look at me", "looking away"],
     "also": [_CUE + ["why", "important", "importance", "what"]],
     "not": ["autism", "autistic", "dog", "dogs", "cat", "cats", "baby", "toddler", "camera", "zoom", "video call",
             "interview tips", "how to make", "how do i make", "how much", "too much"],
     "answers": ["Steady eye contact usually shows interest, confidence and honesty, and it tells the speaker you're "
                 "listening. Avoiding it can mean someone is shy, nervous, upset or hiding something, though it's often "
                 "just discomfort, and norms differ: in some cultures, looking down shows respect."]},
    {"id": "school.communication.gestures",
     "any": ["nodding", "nods", "nod", "fidgeting", "fidgets", "fidget", "shrug", "shrugs", "shrugging", "leaning in",
             "leans in", "lean in", "hands on hips", "raised eyebrows", "raises eyebrows", "eye rolling", "rolls their eyes",
             "roll their eyes", "eye roll", "tapping their foot", "taps their foot", "smiling", "thumbs up",
             "hands in pockets"],
     "also": [_CUE + ["body language"]],
     "not": ["baby", "toddler", "dog", "cat", "adhd", "fidget spinner*", "fidget toy*"],
     "answers": ["Common body language signals: nodding means agreement or that someone is listening, leaning in shows "
                 "interest, and a genuine smile reaches the eyes. Fidgeting or foot tapping often means nervousness or "
                 "impatience, a shrug means \"I don't know\" or \"I don't care,\" hands on hips can show confidence or "
                 "frustration, and an eye roll shows annoyance or disbelief."]},
]
