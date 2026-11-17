"""Everyday communication asks outside work: being a better listener, communicating more
clearly, public speaking nerves, what a smile says, and how people communicated before phones.

Work-gated versions live in pybot/knowledge/work/relationships.py and soft_skills.py; crossed
arms, eye contact and gestures are in communication_basics.py; verbal, nonverbal and written
communication are glossary terms."""

_PERSONAL = ["partner", "husband", "wife", "boyfriend", "girlfriend", "spouse", "relationship", "marriage", "teen",
             "teens", "teenager*", "my kid", "my child", "my son", "my daughter", "toddler", "baby", "dog", "puppy",
             "cat", "boss", "manager", "coworker*", "co worker*", "colleague*", "my team", "remote", "client*",
             "customer*"]

ENTRIES = [
    {"id": "school.communication.better_listener",
     "any": ["better listener", "good listener", "listen better", "listening skills", "improve my listening",
             "improve listening", "listen more", "listen properly", "be a listener", "better at listening",
             "good at listening"],
     "not": _PERSONAL + ["music", "podcast*", "audiobook*", "speaker*", "headphone*", "earbud*", "hearing aid*",
                         "hearing loss", "language", "spanish", "french", "english listening", "toeic", "ielts",
                         "toefl", "will not listen", "does not listen", "never listens", "do not listen"],
     "answers": ["To be a better listener, give the person your full attention: put your phone away, look at them and "
                 "let them finish without interrupting or planning your reply. Show you're following with nods and "
                 "short responses, ask a question about what they said, and sum it up in your own words to check "
                 "you understood."]},
    {"id": "school.communication.improve_skills",
     "any": ["communication skills", "communicate better", "better communicator", "communicate more clearly",
             "communicate clearly", "communicate effectively", "effective communication", "communicate well",
             "good communicator", "improve my communication", "improve communication", "better at communicating",
             "communication better", "communicating better"],
     "not": _PERSONAL + ["email*", "resume", "cv", "interview", "job", "jobs", "career", "work", "office"],
     "answers": ["Good communication starts with listening: let people finish, then ask a question to show you "
                 "followed. When you talk, get to your main point in the first sentence, use plain words and an "
                 "example, and check you were understood. Watch your body language too, with eye contact and an "
                 "open posture, and practice in low-stakes chats, like ordering food or talking to a neighbor."]},
    {"id": "school.communication.public_speaking",
     "any": ["public speaking", "speaking in public", "speak in public", "giving a speech", "give a speech",
             "giving speeches", "stage fright", "speak in front of", "speaking in front of", "talk in front of",
             "talking in front of", "present in front of", "presenting in front of", "fear of speaking"],
     "also": [["nervous", "scared", "afraid", "fear", "anxious", "anxiety", "shy", "better", "improve", "tips",
               "get over", "overcome", "confident", "confidence", "calm", "how can i", "how do i", "help",
               "shaking", "panic", "terrified", "good at"]],
     "not": ["wedding", "best man", "maid of honor", "eulogy", "funeral", "toast", "kid", "child", "son", "daughter"],
     "answers": ["Practice is the best cure for public speaking nerves: rehearse out loud several times, ideally in "
                 "front of a friend or your phone camera, and know your first two sentences by heart so you start "
                 "strong. Right before, take a few slow breaths, then speak a little slower than feels natural and "
                 "look at friendly faces. Some nervousness is normal, and the audience rarely notices it."]},
    {"id": "school.communication.smile",
     "any": ["smile mean", "smiling mean", "smile communicate", "smile show", "smiling show", "smile tell",
             "smile say", "smiles mean", "smile signal", "meaning of a smile", "fake smile", "real smile",
             "genuine smile", "smile communicates", "smile shows", "smile tells", "smile says", "smiling say"],
     "not": ["baby", "babies", "newborn", "infant", "dog", "cat", "teeth", "whiten*", "braces", "dentist", "photo*",
             "picture*", "emoji", "text", "selfie"],
     "answers": ["A smile usually signals friendliness, happiness and that you're open and approachable, and it's "
                 "understood all over the world. A genuine smile, called a Duchenne smile, crinkles the eyes as well "
                 "as lifting the mouth, while a polite or nervous smile stays on the lips; people also smile to ease "
                 "tension or hide embarrassment."]},
    {"id": "school.communication.before_phones",
     "any": ["before phones", "before telephones", "before the telephone", "before the phone", "before cell phones",
             "before mobile phones", "before the internet", "before email", "communicate in the past",
             "communicate long ago", "communicate in the old days", "communicate in ancient times",
             "communication in the past", "communication long ago", "history of communication",
             "ancient communication", "communicate a long time ago", "send messages long ago",
             "send messages in the past", "communicate over long distances"],
     "also": [["communicate", "communicated", "communication", "talk", "talked", "messages", "message", "contact",
               "keep in touch", "send", "sent", "letters", "news"]],
     "not": ["date", "dating", "play", "entertain*", "fun", "bored", "games", "music", "navigate", "directions",
             "map", "maps", "photo*", "camera*", "pay", "money", "bank*", "shop*"],
     "answers": ["Before phones, people sent letters by messenger, horse rider and ship, and later through the postal "
                 "service, which could take days or months. Over distance they also used smoke signals, drums, beacon "
                 "fires, flags and carrier pigeons, and from the 1840s the telegraph sent messages in Morse code "
                 "along wires almost instantly, until the telephone arrived in 1876."]},
]
