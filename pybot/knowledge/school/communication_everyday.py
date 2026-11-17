"""Everyday communication and culture asks (task #14): how much eye contact to make, eye contact in
other cultures, body language on a video call, emails that sound rude, speaking clearly, respecting
coworkers' cultural differences, coping with culture shock, how speech recognition works and keeping
track of a book's plot. Each entry triggers on the ask itself, so a context sentence ("I have a job
interview next week") does not pull in the general interview or first-day answers."""

# Cultures and places where eye contact norms differ from the US and Western Europe.
_CULTURES = ["japan", "japanese", "korea", "korean", "china", "chinese", "east asia*", "asia", "asian",
             "middle east*", "arab*", "saudi", "india", "indian", "africa", "african", "culture", "cultures",
             "cultural", "culturally", "another country", "other countries", "different countries", "abroad",
             "overseas", "international", "foreign", "vietnam*", "thai", "thailand", "indigenous"]
_VIDEO = ["video", "zoom", "webcam", "camera", "virtual", "online", "facetime", "skype", "microsoft teams",
          "google meet", "on screen", "on video"]

ENTRIES = [
    {"id": "school.communication.eye_contact_amount",
     "any": ["eye contact", "how much eye contact", "too much eye contact", "too little eye contact",
             "make eye contact", "making eye contact", "hold eye contact", "holding eye contact",
             "maintain eye contact", "maintaining eye contact", "keep eye contact", "keeping eye contact"],
     "also": [["how much", "how long", "how often", "too much", "too little", "weird", "awkward", "creepy", "intense",
               "staring", "stare", "natural", "normal", "right amount", "without", "comfortable", "uncomfortable",
               "better at", "hard", "struggle", "struggling"]],
     "not": _CULTURES + ["dog", "dogs", "cat", "cats", "baby", "babies", "toddler", "autism", "autistic"],
     "answers": ["Aim for eye contact about half the time while you're talking and a bit more, around 70%, while "
                 "you're listening, holding it for 3 to 5 seconds before glancing to the side, not down. Looking at "
                 "the triangle of the eyes and mouth feels natural, and nodding and smiling soften it so it never "
                 "turns into a stare."],
     "ask": ""},
    {"id": "school.communication.eye_contact_cultures",
     "any": ["eye contact", "looking people in the eye", "look people in the eye", "look someone in the eye",
             "looking someone in the eye"],
     "also": [_CULTURES],
     "not": ["dog", "dogs", "cat", "cats", "baby", "toddler"],
     "answers": ["Eye contact norms vary a lot. In the US and much of Europe, steady eye contact shows confidence "
                 "and honesty, but in Japan, Korea and China a long direct gaze can feel intense or rude, especially "
                 "toward senior people, so people look at the neck or tie area and meet eyes only now and then. "
                 "Follow your hosts' lead, nod to show you're listening, and let the most senior person set the "
                 "tone."],
     "ask": ""},
    {"id": "school.communication.video_body_language",
     "any": ["body language", "posture", "facial expression*", "hand gesture*", "gestures", "eye contact",
             "over video", "on video", "video interview*", "video call*", "video meeting*", "zoom call*",
             "zoom meeting*", "zoom interview*", "virtual interview*", "online interview*", "on camera"],
     "also": [_VIDEO,
              ["body language", "posture", "facial expression*", "gesture*", "eye contact", "hands", "sit",
               "sitting", "smile", "smiling", "look at", "looking at", "lean", "nod", "nodding", "face"]],
     "not": ["dog", "dogs", "cat", "cats", "baby", "toddler"],
     "answers": ["It matters a lot, because your face and posture are most of what they see. Sit up straight and "
                 "lean in a little, put the camera at eye level and look into it when you speak, smile and nod "
                 "while they talk, and keep your hands in frame for natural gestures instead of fidgeting. A light "
                 "in front of you and a quick test call beforehand help too."],
     "ask": ""},
    {"id": "school.communication.friendlier_emails",
     "any": ["sound rude", "sounds rude", "seem rude", "seems rude", "come across as rude", "comes across as rude",
             "come off as rude", "comes off as rude", "come across rude", "comes across rude", "come off rude",
             "sound friendlier", "sound more friendly", "sound friendly", "sound nicer", "sound warmer",
             "sound less harsh", "sound less blunt", "sound less rude", "too blunt", "too harsh", "too curt",
             "come across as harsh", "come across as cold", "come across as blunt", "sound cold", "sounds cold",
             "sound harsh", "sounds harsh", "sound blunt", "sounds blunt", "sound passive aggressive",
             "sounds passive aggressive", "friendlier emails", "friendlier messages", "more polite emails"],
     "also": [["email", "emails", "e mail", "e mails", "message", "messages", "text", "texts", "slack", "chat",
               "writing", "messaging", "reply", "replies"]],
     "answers": ["Start with a short greeting and the person's name, then soften requests: 'Could you send the "
                 "report by Friday?' instead of 'Send the report by Friday.' Add a quick thanks, swap one-word "
                 "replies like 'Fine.' or 'Noted.' for a full sentence, and close warmly, like 'Thanks so much!' "
                 "Read it aloud before you send it; if it would sound curt spoken, add a softener."],
     "ask": ""},
    {"id": "school.communication.speak_clearly",
     "any": ["speak more clearly", "speak clearly", "talk more clearly", "talk clearly", "speaking clearly",
             "speak more clear", "stop mumbling", "mumble", "mumbles", "mumbling", "enunciate", "enunciation",
             "articulate better", "talk too fast", "speak too fast", "talking too fast", "speaking too fast",
             "talk too quietly", "speak too quietly"],
     "also": [["how", "tips", "help", "stop", "improve", "better", "nervous", "advice", "ways", "can i"]],
     "not": ["language", "english", "spanish", "french", "accent", "baby", "babies", "toddler", "child", "kid",
             "kids", "son", "daughter", "dog", "stroke"],
     "answers": ["Slow down first: pause at commas and between points, and breathe from your belly so you have air "
                 "to finish each sentence. Open your mouth a little wider, say the ends of words fully, and practice "
                 "by reading aloud or recording yourself for a minute a day. Before an interview or talk, a few slow "
                 "breaths and a deliberately slow first sentence calm the nerves that cause mumbling."],
     "ask": ""},
    {"id": "school.culture.respect_differences",
     "any": ["cultural differences", "cultural difference", "different cultures", "other cultures",
             "different backgrounds", "from different countries", "from lots of different countries",
             "from many countries", "from other countries", "multicultural", "diverse team", "diverse workplace",
             "different religions", "cultural sensitivity", "culturally sensitive", "culturally aware"],
     "also": [["respect", "respectful", "respecting", "sensitive", "offend", "offending", "get along", "work with",
               "working with", "inclusive", "polite", "handle", "navigate", "be aware", "mindful", "considerate"]],
     "not": ["travel", "traveling", "travelling", "trip", "vacation", "holiday abroad", "visiting"],
     "answers": ["Start with curiosity: learn to say everyone's name correctly, ask about their customs and "
                 "holidays, and don't assume anything from where someone is from. Notice differences in "
                 "directness, eye contact and personal space and adjust, keep your language plain without slang or "
                 "idioms, and check dietary needs like halal, kosher or vegetarian when you share food."],
     "ask": ""},
    {"id": "school.culture.culture_shock_cope",
     "any": ["culture shock", "reverse culture shock"],
     "also": [["cope", "coping", "deal", "dealing", "handle", "handling", "get over", "getting over", "overcome",
               "adjust", "adjusting", "tips", "help", "helps", "survive", "how do people", "how can i",
               "what can i do", "feel better", "ease", "manage", "go away", "last", "normal"]],
     "answers": ["Culture shock is normal and usually eases within a few months. Keep a few routines from home, "
                 "like a weekly video call or your usual breakfast, but say yes to local life too: take a language "
                 "class, join a club, sports team or expat meetup, and explore one new place each weekend. Making "
                 "even one local friend helps most, and low days along the way are part of it."],
     "ask": ""},
    {"id": "school.language.speech_recognition_how",
     "any": ["speech recognition", "voice recognition", "speech to text", "voice to text", "voice typing",
             "dictation", "dictation software", "dictation app*", "speech recognition software",
             "voice recognition software", "transcription app*", "transcription software"],
     "also": [["how", "turn", "turns", "convert", "converts", "understand", "understands", "recognize",
               "recognizes", "transcribe", "transcribes", "figure out", "know what i"]],
     "not": ["turn on", "turn off", "turn it on", "switch on", "switch off", "set up", "enable", "disable",
             "activate", "deactivate", "settings", "where is", "where do i find", "best app", "best apps"],
     "answers": ["Your phone records your voice as a sound wave and slices it into tiny pieces, each turned into a "
                 "pattern of frequencies. A model trained on thousands of hours of recorded speech matches those "
                 "patterns to speech sounds and likely words, and a language model then picks the most sensible "
                 "sentence from the context, which is how it tells 'their' from 'there'."],
     "ask": ""},
    {"id": "school.language.remember_plot",
     "any": ["remember the plot", "remembering the plot", "keep track of the plot", "keeping track of the plot",
             "lose track of the plot", "losing track of the plot", "lose track of what", "losing track of what",
             "forget what i read", "forget what happened", "remember what i read", "remember what happened",
             "retain what i read", "remember more of what i read", "keep track of the characters",
             "keep track of characters", "remember the characters", "follow the plot", "following the plot"],
     "also": [["read", "reading", "book", "books", "chapter", "chapters", "novel", "novels", "story", "plot"]],
     "not": ["movie", "movies", "show", "series", "tv", "game"],
     "answers": ["After each chapter, take a minute to jot two or three lines on what happened and who was involved, "
                 "or keep a list of characters on your bookmark. Before you start reading again, skim the last page "
                 "or two, read in longer sittings when you can, and tell someone about the story; explaining it out "
                 "loud makes it stick."],
     "ask": ""},
    {"id": "school.culture.italian_pizza",
     "any": ["traditional", "authentic", "in italy", "italians", "real italian", "italian style", "in naples",
             "neapolitan"],
     "also": [["pizza", "pizzas"], ["topping", "toppings", "pineapple", "put on", "eat", "order", "kinds",
                                    "types", "what goes"]],
     "not": ["recipe", "dough", "make", "bake", "oven", "near me", "delivery"],
     "answers": ["In Italy pizza toppings stay simple: the Neapolitan classics are the Margherita (tomato, mozzarella "
                 "and basil) and the marinara (tomato, garlic, oregano and olive oil, no cheese). Other favorites are "
                 "prosciutto, mushrooms, artichokes, olives, anchovies, spicy salami and quattro formaggi. Pineapple "
                 "is almost never on the menu; Hawaiian pizza was invented in Canada in 1962."],
     "ask": ""},
]
