"""Speaking habits people want to fix (task #134): filler words, interrupting, what tone of voice is
and why it matters, speaking louder, rambling, stuttering when nervous, and explaining things clearly.
These are the other aspects of the dev "verbal communication" topic (mumbling and talking too fast
are `school.communication.speak_clearly`). Asks about someone else's habit (a coworker who
interrupts, a child who stutters) are left to the work and family entries."""

_OTHERS = ["my boss", "my coworker", "my coworkers", "my colleague", "my colleagues", "my manager", "my kid",
           "my kids", "my child", "my son", "my daughter", "my toddler", "my students", "my husband", "my wife",
           "my partner", "my mom", "my dad", "my friend"]
_KIDS = ["my kid", "my kids", "my child", "my children", "my son", "my daughter", "my toddler", "my students",
         "kid", "kids", "child", "children", "toddler", "toddlers", "preschooler"]

ENTRIES = [
    {"id": "school.communication.filler_words",
     "any": ["filler word", "filler words", "filler", "fillers", "verbal filler*", "verbal tic", "verbal tics",
             "verbal crutch*", "say um", "saying um", "says um", "said um", "say umm", "saying umm", "say uh",
             "saying uh", "um and uh", "uh and um", "um and like", "like and um", "ums and ahs", "ums and uhs",
             "say like", "saying like", "says like", "the word like", "saying you know", "say you know",
             "saying basically", "say basically"],
     "also": [["stop", "quit", "less", "fewer", "reduce", "cut down", "cut out", "avoid", "too much", "so much",
               "too many", "so many", "all the time", "a lot", "habit", "keep saying", "get rid", "break",
               "without", "constantly", "always", "how can i", "how do i", "tips", "help"]],
     "not": ["dog", "dogs", "puppy", "cat", "cats", "baby", "babies", "toddler", "filler food", "filler foods",
             "wall filler", "wood filler", "crack filler", "dermal filler*", "lip filler*", "filler episode*",
             "fillers in", "pillow", "pillows", "cushion*"],
     "answers": ["Fillers like 'um' and 'like' cover the silence while your brain finds the next words, so the fix "
                 "is getting comfortable with a pause: when you feel one coming, close your mouth and take a short "
                 "breath instead. Record yourself talking for a minute to hear how often they slip in, slow down "
                 "a little, and practice your main points out loud beforehand. A short pause sounds calm and "
                 "confident to listeners, not awkward."],
     "ask": ""},
    {"id": "school.communication.stop_interrupting",
     "any": ["interrupt people", "interrupting people", "interrupt others", "interrupting others", "interrupt someone",
             "interrupting someone", "interrupt my friends", "interrupt my partner", "i interrupt",
             "i always interrupt", "i keep interrupting", "i tend to interrupt", "i often interrupt",
             "i constantly interrupt", "stop interrupting", "stop myself from interrupting", "cut people off",
             "cutting people off", "cut others off", "talk over people", "talking over people", "talk over others",
             "talking over others", "finish people's sentences", "finish other people's sentences",
             "finishing people's sentences", "finish their sentences", "finishing their sentences"],
     "not": _KIDS + ["politely", "polite way", "nicely", "how do i interrupt", "how to interrupt",
                       "how can i interrupt", "when to interrupt", "okay to interrupt", "ok to interrupt",
                       "interrupting me", "interrupts me", "interrupted me", "interrupt me", "student", "students",
                       "dog", "dogs", "traffic", "driving", "driver", "sleep", "wifi", "internet"],
     "answers": ["Interrupting usually comes from excitement or worry that you'll lose your thought, so park the "
                 "thought instead: keep one word in mind or jot a quick note, and let the other person finish. "
                 "Wait a beat after they stop, ask a question about what they said before adding your own story, "
                 "and if you do cut in, a quick 'sorry, go ahead' fixes it. Asking a close friend to flag it "
                 "helps you notice the habit."],
     "ask": ""},
    {"id": "school.communication.tone_of_voice",
     "any": ["tone of voice", "voice tone", "tone of my voice", "tone in my voice", "tone of your voice",
             "vocal tone", "tone of someone's voice", "tone of a voice"],
     "also": [["what is", "what does", "what do", "matter", "matters", "important", "importance", "why", "mean",
               "means", "meaning", "affect", "affects", "impact", "role", "how much", "convey", "conveys",
               "communicat*", "say about", "tell about", "tells"]],
     "not": ["email", "emails", "text message*", "texting", "texts", "dog", "dogs", "puppy", "cat", "cats", "baby",
             "babies", "parrot"],
     "answers": ["Tone of voice is how you say something rather than what you say: your pitch, volume, speed and "
                 "the feeling behind it. It matters because listeners read your mood from it first, so 'that's "
                 "fine' can sound cheerful, annoyed or hurt depending on tone, and when words and tone clash, "
                 "people believe the tone. A warm, steady and slightly slower voice comes across as calm and "
                 "confident."],
     "ask": ""},
    {"id": "school.communication.speak_louder",
     "any": ["speak louder", "talk louder", "speaking louder", "talking louder", "project my voice",
             "projecting my voice", "project your voice", "voice projection", "soft spoken", "quiet voice",
             "voice is too quiet", "voice is quiet", "voice is so quiet", "voice is soft", "voice is too soft",
             "voice is so soft", "people can not hear me", "nobody can hear me", "no one can hear me",
             "louder voice", "more volume", "stronger voice", "voice carry"],
     "not": _OTHERS + ["tv", "television", "speaker", "speakers", "phone volume", "microphone", "mic", "headphones",
                       "earbuds", "bluetooth", "alexa", "siri", "dog", "dogs", "baby", "babies", "music",
                       "guitar", "piano", "singing", "sing", "choir"],
     "answers": ["Volume comes from your breath, not your throat: sit or stand tall, breathe low into your belly, "
                 "and push the words out on the exhale as if you're talking to someone across the room. Open your "
                 "mouth a little wider, slow down, and aim your voice at the farthest person; practice by reading "
                 "aloud to a friend at the other end of a room until they catch every word. Humming for a minute "
                 "beforehand warms your voice up."],
     "ask": ""},
    {"id": "school.communication.stop_rambling",
     "any": ["ramble", "rambling", "rambler", "get to the point", "getting to the point", "get straight to the point",
             "go off on tangents", "go off on a tangent", "going off on tangents", "go on tangents",
             "go on and on", "long winded", "more concise", "be concise", "over explain", "overexplain",
             "over explaining", "overexplaining", "talk too much", "talking too much", "talk so much",
             "say less", "too wordy", "less wordy"],
     "not": _OTHERS + ["essay", "essays", "writing", "write", "paper", "report", "resume", "cover letter", "email",
                       "emails", "dog", "dogs", "parrot", "bird", "birds", "baby", "toddler", "date", "dates",
                       "first date"],
     "answers": ["Lead with your point in one sentence, add one or two reasons or examples, then stop and let the "
                 "other person respond. Before you speak, decide the one thing you want them to take away, and "
                 "watch for cues like glancing away or nodding along fast, which mean it's time to wrap up. For "
                 "updates at work, opening with 'the short version is...' keeps you on track."],
     "ask": ""},
    {"id": "school.communication.stutter_nerves",
     "any": ["stutter", "stutters", "stuttering", "stuttered", "stammer", "stammers", "stammering"],
     "not": _OTHERS + ["engine", "car", "video", "game", "games", "stream", "streaming", "computer", "laptop",
                       "wifi", "lag", "lagging", "audio", "screen", "netflix", "tv", "mouse", "kid", "kids",
                       "child", "children", "toddler", "preschooler", "year old", "years old"],
     "answers": ["Nerves make almost everyone's speech catch, so calm the body first: breathe out slowly before "
                 "you start, begin sentences gently with a soft first sound, and talk a little slower than feels "
                 "natural. Pausing is fine and listeners rarely mind. If stuttering happens even when you're "
                 "relaxed or it's holding you back, a speech-language therapist can teach adults techniques like "
                 "easy onsets that really help."],
     "ask": ""},
    {"id": "school.communication.explain_clearly",
     "any": ["explain things", "explain things more clearly", "explain things clearly", "explain clearly",
             "explain myself", "explaining things", "explaining myself", "explain ideas", "explain my ideas",
             "explain my thoughts", "express myself", "expressing myself", "express my thoughts", "articulate",
             "more articulate", "articulate my thoughts", "get my point across", "getting my point across",
             "put my thoughts into words", "putting my thoughts into words"],
     "also": [["how", "better", "clearly", "clearer", "struggle", "struggling", "hard", "trouble", "tips", "improve",
               "can i", "never", "always"]],
     "not": _OTHERS + ["to my kid", "to my kids", "to my son", "to my daughter", "to a child", "to children",
                       "to kids", "divorce", "death", "died", "art", "painting", "paint", "draw", "drawing",
                       "dance", "dancing", "fashion", "style", "clothes", "outfit*", "writing", "write", "essay"],
     "answers": ["Start with the point, then explain it: say the conclusion in one sentence, give the reason, and "
                 "add one concrete example or comparison ('it works like a...'). Use short sentences and everyday "
                 "words, check in with 'does that make sense?', and if you lose people, try the simpler version "
                 "you'd give a ten-year-old. Practicing out loud, even alone, makes the words come easier when it "
                 "counts."],
     "ask": ""},
]
