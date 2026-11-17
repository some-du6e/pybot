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
    {"id": "music.brain.effects",
     "any": ["music"],
     "also": [["affect the brain", "affects the brain", "affect your brain", "affects your brain", "affect our brain",
               "affect the mind", "effect on the brain", "effects on the brain", "do to the brain", "does to the brain",
               "does to your brain", "do to your brain", "do to our brain", "do to our brains", "do to the mind", "in the brain", "brain react", "brain respond", "affect your mood",
               "affects your mood", "affect our mood", "affect mood", "affect people"]],
     "not": ["study*", "studying", "homework", "sleep*", "anxiety", "anxious", "smarter", "iq"],
     "ask": "",
     "answers": ["Music lights up nearly the whole brain: rhythm engages the motor areas, melody and harmony the "
                 "auditory cortex, lyrics the language areas, and a favorite song releases dopamine, the reward "
                 "chemical behind good food. That's why it can lift your mood, ease stress, cue memories and even help "
                 "stroke patients relearn speech."]},
    {"id": "music.brain.why_we_like",
     "any": ["why do we like music", "why do people like music", "why do we love music", "why do people love music",
             "why do humans like music", "why do humans love music", "why do we enjoy music", "why do people enjoy music",
             "why do i love music", "why do i like music", "why do we listen to music", "why do people listen to music",
             "why is music important", "why music is important", "why does music feel good", "why is music so powerful",
             "why is music so important", "why does music matter", "why music matters", "importance of music",
             "why is music such", "why is music so special", "why do we need music",
             "why do humans make music", "why do we make music"],
     "ask": "",
     "answers": ["Music hooks into the brain's reward system: when a song builds a pattern and then pays it off, the "
                 "brain releases dopamine, the chemical behind other pleasures. It also stirs memories, syncs us with "
                 "other people when we sing or dance together and lets us feel emotions safely, which is probably why "
                 "every culture on Earth makes music."]},
    {"id": "music.brain.taste_genres",
     "any": ["heavy metal", "metal music", "classical music", "classical", "jazz", "rap", "hip hop", "country music",
             "pop music", "opera", "punk", "techno", "edm", "reggae", "k pop", "rock music"],
     "also": [["why do some people", "why do people like", "why do people love", "why do people hate", "some people like",
               "some people love", "others like", "others love", "why do i like", "why do i love", "why do i hate",
               "why does everyone like", "why does everyone love", "why do so many people"]],
     "ask": "",
     "answers": ["Music taste comes mostly from familiarity: we tend to love what we heard in our teens and early "
                 "twenties and what our family, friends and culture played. Personality plays a part too, since "
                 "thrill-seekers lean toward intense styles like rock and metal, and repeated listening makes almost "
                 "any song grow on you."]},
    {"id": "music.brain.taste",
     "any": ["music taste", "taste in music", "different kinds of music", "different types of music",
             "different music", "musical taste", "musical tastes", "music tastes", "kinds of music", "types of music",
             "certain music", "certain kinds of music", "certain genres"],
     "also": [["why do people", "why do we", "why does everyone", "why do some people", "why do i", "where does",
               "what decides", "what determines", "how do we develop", "how does"]],
     "ask": "",
     "answers": ["Music taste comes mostly from familiarity: we tend to love what we heard in our teens and early "
                 "twenties and what our family, friends and culture played. Personality plays a part too, since "
                 "thrill-seekers lean toward intense styles like rock and metal, and repeated listening makes almost "
                 "any song grow on you."]},
]
