"""Music and the mind: songs stuck in your head, chills, the Mozart effect, music for anxiety
and for focus at work. Studying with music is education.study.music; headphone volume is
school.sound.headphone_volume; what an earworm or frisson is, the glossary."""

_STUCK = ["stuck in my head", "stuck in your head", "stuck in our heads", "stuck in my brain", "earworm*",
          "ear worm*", "song stuck", "songs stuck", "out of my head", "out of your head", "on repeat in my head",
          "playing in my head", "looping in my head", "on a loop in my head"]

ENTRIES = [
    {"id": "music.brain.earworm_stop",
     "any": _STUCK,
     "also": [["stop", "get rid", "get it out", "get a song out", "get the song out", "make it stop", "how do i",
               "how can i", "can not stop", "cannot stop", "can not get", "cannot get", "keeps playing", "help",
               "shake"]],
     "not": ["why do", "why does", "what causes"],
     "ask": "",
     "answers": ["Listen to the song all the way through, since unfinished songs loop the most, or chew gum, which "
                 "keeps busy the same muscles you'd use to sing along. A puzzle, anagram or book that takes real "
                 "focus works too, and most earworms fade within a few hours anyway."]},
    {"id": "music.brain.earworm_why",
     "any": _STUCK,
     "also": [["why", "what causes", "cause*", "reason*", "how come", "what makes"]],
     "ask": "",
     "answers": ["Songs get stuck when your brain keeps replaying a catchy, repetitive bit it never heard to the end, "
                 "usually a chorus you've heard a lot lately. Simple, upbeat melodies with a surprising twist stick "
                 "best, and stress or tiredness make earworms more likely; most fade within a few hours."]},
    {"id": "music.brain.chills",
     "any": ["chills", "goosebumps", "goose bumps", "shivers", "tingles", "tingling", "shiver"],
     "also": [["music", "song*", "listen*", "singing", "concert", "hear*", "melody"]],
     "not": ["fever", "cold", "flu", "sick", "temperature", "virus"],
     "ask": "",
     "answers": ["Those chills, called frisson, come when music surprises you in a good way, at a key change, a big "
                 "crescendo or a voice coming in, and your brain's reward system releases dopamine. More than half of "
                 "people get them, especially people who are open to new experiences."]},
    {"id": "music.brain.mozart_smarter",
     "any": ["mozart", "classical music", "music", "listening to music"],
     "also": [["smarter", "intelligence", "iq", "brain power", "make you smart", "make kids smart", "baby smart",
               "babies smart", "cleverer", "brainier", "brain development"]],
     "not": ["learn* to play", "lessons", "playing an instrument", "play an instrument"],
     "ask": "",
     "answers": ["Not really: the 'Mozart effect' came from a 1993 study that found a small boost on one spatial "
                 "task, lasting about 15 minutes, and later studies found no lasting gain in intelligence. Learning "
                 "to play an instrument has better evidence, with links to memory, attention and language skills in "
                 "children."]},
    {"id": "music.brain.instrument_smarter",
     "any": ["learning an instrument", "learning to play", "playing an instrument", "music lessons",
             "piano lessons", "learning music", "playing music"],
     "also": [["smarter", "intelligence", "iq", "brain", "brains", "cognitive", "memory", "good for kids",
               "good for children", "benefits"]],
     "ask": "",
     "answers": ["Yes, learning an instrument is one of the best workouts for the brain: it trains memory, attention, "
                 "fine motor skills and hearing, and children who take lessons for years tend to do better at "
                 "reading and listening. The gains come from playing regularly, not from listening alone."]},
    {"id": "music.brain.anxiety",
     "any": ["music", "songs", "listening to music"],
     "also": [["anxiety", "anxious", "panic", "nervous", "stress", "stressed", "calm me", "calm down"]],
     "not": ["stage fright", "perform*", "recital", "audition*", "sing in front", "singing in front", "play in front",
             "playing in front", "recommend*", "suggest*", "playlist*", "neighbor*", "neighbour*", "loud", "noise",
             "music exam*", "piano exam*", "grade exam*", "music test*", "coworker*", "roommate*"],
     "ask": "",
     "answers": ["Yes, it can: slow, calm music around 60 to 80 beats per minute lowers heart rate and stress "
                 "hormones, and studies show it eases anxiety before surgery and exams. Instrumental pieces work "
                 "best, like Marconi Union's Weightless, and for ongoing anxiety it helps alongside other care, not "
                 "instead of it."]},
    {"id": "music.brain.focus_work",
     "any": ["music"],
     "also": [["focus", "concentrate", "concentration", "productive", "productivity"],
              ["work", "working", "office", "job", "desk", "coding", "writing"]],
     "not": ["study*", "studies", "homework", "exam*", "school", "student*", "class*", "coworker*", "co worker*",
             "colleague*", "loud", "noise", "neighbor*", "neighbour*", "roommate*"],
     "ask": "",
     "answers": ["It depends on the task: for repetitive work, upbeat music you like lifts mood and pace, but for "
                 "reading, writing or anything with words, lyrics compete for the same attention. Instrumental "
                 "music, lo-fi or video game soundtracks at low volume are the safest picks, and silence still wins "
                 "for the hardest thinking."]},
]
