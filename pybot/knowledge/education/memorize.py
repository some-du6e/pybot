"""Memorizing particular things: lines for a play, a speech, the periodic table and a poem.
Formulas and vocabulary are in study_habits.py and exams.py; general memory techniques are the
fallback topic edu.memory and glossary entries (memory palace, mnemonic, chunking)."""

_MEMORIZE = ["memorize", "memorizing", "memorise", "memorising", "remember", "remembering", "learn", "learning",
             "forget", "forgetting", "memory"]

ENTRIES = [
    {"id": "education.memorize.lines",
     "any": ["my lines", "lines for a play", "lines for the play", "lines for my play", "script", "lines for a show",
             "lines for the musical", "lines in a play", "lines for drama"],
     "also": [_MEMORIZE],
     "not": ["write a script", "writing a script", "python", "code", "coding", "javascript", "bash"],
     "answers": ["Read the whole play first so you know why your character says each line. Then learn a few lines at "
                 "a time: cover your lines with a card, read the cue, say your line out loud and slide the card down "
                 "to check. Record the other parts' cues on your phone to rehearse with, practice with the "
                 "movements, and run your lines just before sleep."]},
    {"id": "education.memorize.speech",
     "any": ["speech", "speeches", "presentation", "toast", "monologue"],
     "also": [["memorize", "memorizing", "memorise", "memorising", "remember", "remembering", "by heart", "forget",
               "forgetting", "learn it", "without notes"]],
     "not": ["my son", "my daughter", "my child", "parts of speech", "part of speech", "freedom of speech",
             "free speech", "speech therapy", "speech therapist", "speech delay", "talk to", "talking to",
             "talk about", "names", "birthday"],
     "answers": ["Don't memorize it word for word, which makes you freeze if you lose one line. Learn your opening and "
                 "closing sentences by heart, then memorize the order of your main points, picturing each one in a "
                 "different room of your house. Practice out loud five or six times and keep a note card with one "
                 "keyword per point."]},
    {"id": "education.memorize.periodic_table",
     "any": ["periodic table", "elements", "element symbols", "chemical symbols"],
     "also": [_MEMORIZE + ["tricks", "trick", "mnemonic", "mnemonics", "song"]],
     "not": ["what is the periodic table", "who made", "who invented", "how many elements", "elements of art",
             "elements of design", "elements of a story", "elements of music", "elements of fiction",
             "elements of nature"],
     "answers": ["Learn it in chunks, starting with the first 20 elements, using a mnemonic like 'Happy Henry Lives "
                 "Beside Boron Cottage, Near Our Friend Nelly' for H, He, Li, Be, B, C, N, O, F, Ne. Songs help too, "
                 "like Tom Lehrer's 'The Elements' or AsapSCIENCE's periodic table song, and flashcards for symbols "
                 "with spaced review lock them in. Learning the groups, like the noble gases, gives it structure."]},
    {"id": "education.memorize.poem",
     "any": ["memorize a poem", "memorize the poem", "memorizing a poem", "memorise a poem", "memorize poems",
             "remember a poem", "learn a poem by heart", "poem by heart", "recite a poem", "poetry recitation"],
     "answers": ["Learn one line or stanza at a time and add a new piece each day, always starting from the top. Read "
                 "it aloud, since rhyme and rhythm carry it, picture each image as you say it, and write it out from "
                 "memory to check. Saying it to someone else a few times makes it stick for good."]},
]
