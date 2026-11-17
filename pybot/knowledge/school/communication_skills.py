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

    {"id": "school.communication.why_important",
     "any": ["communication important", "communication is important", "importance of communication",
             "communication matter", "communication matters", "why is it important to communicate",
             "why do we communicate", "why do people communicate", "communication so important",
             "purpose of communication", "benefits of communication", "benefits of good communication",
             "importance of good communication", "good communication important"],
     "not": _PERSONAL + ["workplace", "work", "job", "team", "business", "nursing", "healthcare"],
     "answers": ["Communication is how we share ideas, needs and feelings, so it underpins almost everything: making "
                 "friends, learning, working in a team and solving problems together. Good communication prevents "
                 "misunderstandings and arguments, builds trust, and helps people get the help or information they "
                 "need, and listening well is a big part of it."]},
    {"id": "school.communication.start_conversation",
     "any": ["start a conversation", "starting a conversation", "start conversations", "conversation starter*",
             "begin a conversation", "strike up a conversation", "talk to someone new", "talk to new people",
             "talk to strangers", "talking to strangers", "break the ice", "icebreaker*", "make conversation",
             "keep a conversation going", "things to talk about", "conversation with someone new"],
     "not": _PERSONAL + ["date", "dating", "crush", "tinder", "match", "app", "kid", "child", "toddler", "interview",
                         "sales", "email", "text", "texting", "game", "team building", "meeting", "work", "office",
                         "stranger danger"],
     "answers": ["Start with something you share in the moment: a comment or question about the place, the event or what "
                 "they're doing (\"Have you been to one of these before?\"). Ask open questions that need more than a "
                 "yes or no, listen for something to follow up on, and share a little about yourself in return. A "
                 "friendly smile and your name go a long way."]},
    {"id": "school.communication.small_talk",
     "any": ["small talk", "smalltalk", "making conversation", "chit chat", "chitchat"],
     "also": [["better", "improve", "good at", "how", "tips", "hate", "awkward", "bad at", "learn", "make"]],
     "not": _PERSONAL + ["date", "dating", "kid", "child", "toddler", "interview", "work", "office", "networking"],
     "answers": ["Good small talk is mostly easy, open questions and follow-ups: \"How do you know the host?\" then "
                 "\"Oh, what's that like?\" Keep a few safe topics ready, like local events, food, travel, weekend "
                 "plans or shows, pick up on details they mention, and share a bit about yourself so it feels like a "
                 "swap, not an interview. It gets easier with practice."]},
    {"id": "school.communication.formal_letter",
     "any": ["formal letter", "formal letters", "business letter", "letter of complaint", "complaint letter",
             "official letter", "how to write a letter", "how do i write a letter", "letter format", "format a letter",
             "write a formal", "how do you write a letter"],
     "not": ["cover letter", "resignation", "recommendation", "love letter", "santa", "thank you", "condolence",
             "sympathy", "reference", "motivation letter"],
     "answers": ["Put your address and the date at the top, then the recipient's name and address. Open with \"Dear "
                 "Mr./Ms. [last name]\" (or \"Dear Sir or Madam\"), state your purpose in the first sentence, keep each "
                 "paragraph to one point, and end with what you'd like to happen next. Close with \"Sincerely\" (or "
                 "\"Yours faithfully\" in the UK for an unnamed reader), sign, and print your name below."]},
    {"id": "school.communication.language_barrier",
     "any": ["communicate with someone who speaks another language", "communicate with someone who speaks a different language",
             "talk to someone who speaks another language", "talk to someone who does not speak",
             "communicate with someone who does not speak", "communicate without speaking the language",
             "do not speak the language", "language barrier", "language barriers", "speaks a different language",
             "speak a different language", "speaks another language", "communicate across languages"],
     "not": ["toddler", "baby", "dog", "cat", "sign language", "learn", "learning", "fluent", "bilingual"],
     "answers": ["Speak slowly and clearly in simple words and short sentences, without raising your voice. Use gestures, "
                 "pointing, pictures and smiles, write down key words or numbers, and learn a few basics like hello, "
                 "please and thank you. A translation app like Google Translate, with its conversation and camera "
                 "modes, bridges most gaps, and patience on both sides does the rest."]},
]
