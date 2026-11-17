"""Learning music, the asks the playing entries leave open: what age a child can start lessons
(hobbies.music.best_age answers adults and "too late"), tabs or sheet music for guitar (how to
read tabs is hobbies' guitar.tabs), and why some people have perfect pitch or whether adults can
learn it (what perfect pitch is, the glossary)."""

_KIDS = ["kid", "kids", "child", "children", "son", "daughter", "toddler*", "preschooler*", "year old", "years old",
         "grandson", "granddaughter", "little one*", "my boy", "my girl", "youngster*"]
_INSTRUMENTS = ["piano", "keyboard", "violin", "guitar", "cello", "drum*", "ukulele", "flute", "clarinet", "trumpet",
                "saxophone", "recorder", "instrument*", "music lesson*", "music class*", "singing lesson*",
                "voice lesson*", "learning music", "learn music"]
_PITCH = ["perfect pitch", "absolute pitch"]

ENTRIES = [
    {"id": "music.learn.kids_age",
     "any": ["what age", "how old", "best age", "right age", "good age", "ideal age", "at what age", "too young",
             "old enough", "how young", "when should", "when can", "youngest age", "age to start", "age to begin",
             "start at", "start lessons at"],
     "also": [_KIDS, _INSTRUMENTS],
     "not": ["swim*", "potty", "phone*", "dating", "driv*", "too old", "too late", "as an adult"],
     "ask": "",
     "answers": ["Most kids are ready for piano or violin lessons around 5 to 7, once they can focus for about 20 "
                 "minutes and know their letters and numbers; Suzuki violin programs even start 3 and 4 year olds "
                 "on tiny violins. Guitar and drums usually start around 7 or 8, and brass and woodwinds around 9 "
                 "or 10, once adult front teeth are in."]},
    {"id": "music.learn.tabs_or_sheet_music",
     "any": ["tab", "tabs", "tablature", "guitar tab*", "bass tab*"],
     "also": [["sheet music", "notation", "read music", "reading music", "music notes", "notes", "staff",
               "sheet", "scores", "score"]],
     "not": ["browser*", "spreadsheet*", "excel", "chrome"],
     "ask": "",
     "answers": ["Start with tabs if you mainly want to play songs on guitar: they show which string and fret to "
                 "play, so you can learn real songs in your first weeks, and most free lessons online use them. "
                 "Learn standard notation too if you want classical or jazz or to read with other musicians, since "
                 "tabs don't show rhythm; many players pick it up later."]},
    {"id": "music.pitch.perfect_pitch_learn",
     "any": _PITCH,
     "also": [["learn", "learnt", "learned", "develop", "train", "training", "teach", "taught", "acquire",
               "can adults", "as an adult", "too late", "possible to get", "get perfect pitch", "work on"]],
     "not": ["born with", "genetic*"],
     "ask": "",
     "answers": ["Mostly not as an adult: perfect pitch, naming a note with no reference, seems to need training "
                 "in early childhood, usually before about age 6. Adults can train relative pitch instead, hearing "
                 "intervals and chords against a reference note with ear-training apps, and that's what most great "
                 "musicians rely on anyway."]},
    {"id": "music.pitch.perfect_pitch_why",
     "any": _PITCH,
     "also": [["why do some", "why some", "why does", "born with", "genetic*", "inherit*", "how rare", "how common",
               "what causes", "how do people get", "where does", "how many people", "runs in"]],
     "ask": "",
     "answers": ["Perfect pitch seems to come from genes plus early training: nearly everyone who has it started "
                 "music lessons before about age 6, it runs in families, and it's far more common in speakers of "
                 "tonal languages like Mandarin and Vietnamese. Only about 1 in 10,000 people have it, though it's "
                 "much more common among professional musicians."]},
    {"id": "music.learn.play_by_ear",
     "any": ["by ear", "ear training", "train my ear", "train your ear", "my ear for music", "figure out songs",
             "work out songs", "figure songs out", "pick out melodies", "pick out a melody", "relative pitch"],
     "also": [["how", "better", "improve", "learn", "practice", "practise", "get good", "tips", "start", "train",
               "develop"]],
     "not": ["perfect pitch", "absolute pitch", "need to learn", "do i need", "have to learn"],
     "ask": "",
     "answers": ["Start with tunes you know well: hum the melody, find its first note, then move note by note, "
                 "checking each by ear, and work out the bass note of each chord, since most pop songs use the "
                 "same three or four chords. Ten minutes a day with an ear-training app like EarMaster or "
                 "Functional Ear Trainer builds the habit fast."]},
]
