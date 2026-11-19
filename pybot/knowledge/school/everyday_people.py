"""Everyday asks the sets file under people-centred school subjects (community, communication,
time, language, health and hygiene): donating, finding a doctor, apologizing, planning a day,
learning a language, acne and ear care (task #267).

Answer first, two to four sentences. Help requests that need the user's material ("Can you
help me make a schedule?") say yes, give the core method and ask for the material."""

_PETS = ["dog", "dogs", "dog's", "puppy", "puppies", "puppy's", "cat", "cats", "cat's", "kitten", "kittens",
         "kitten's", "pet", "pets", "pet's"]
_KIDS = ["my son", "my daughter", "my kid", "my kids", "my child", "my children", "toddler", "toddlers",
         "baby", "babies", "teach my", "teach kids", "teach children"]

ENTRIES = [
    # ---- community ----
    {"id": "school.community.food_bank_donate",
     "any": ["food bank", "food banks", "food pantry", "food pantries", "food drive", "donate food",
             "donating food", "food donation*", "donate canned food", "donate canned goods", "canned food drive",
             "donate groceries"],
     "also": [["donate", "donating", "donation*", "give", "giving", "contribute", "drop off", "what do they need",
               "what should i bring", "what can i bring"]],
     "not": ["volunteer*", "need food", "get food", "use a food bank", "using a food bank", "qualify"],
     "answers": ["Check your local food bank's website or call them, since most post a list of what they need: "
                 "canned protein like tuna and beans, peanut butter, rice, pasta, cereal, canned fruit and baby food. "
                 "Many supermarkets have a donation bin by the door, and money goes furthest, because food banks buy "
                 "in bulk at a discount. Skip anything opened, homemade or past its date."],
     "ask": ""},
    {"id": "school.community.donate_clothes",
     "any": ["donate", "donating", "donation", "donations", "give away", "giving away", "get rid of", "drop off",
             "do with old", "do with my old", "recycle", "recycling"],
     "also": [["clothes", "clothing", "old jeans", "old shoes", "coats", "jackets", "sweaters", "outgrown"]],
     "not": ["moth*", "smell*", "stain*", "wrinkle*", "lint", "pilling", "static", "mold", "mildew", "sell",
             "selling", "consign*", "money", "dry clean*"],
     "answers": ["Goodwill, the Salvation Army and local charity or thrift shops take clean, wearable clothes, and "
                 "many towns have donation bins in supermarket or church parking lots. Homeless and women's shelters "
                 "often need coats, socks and work clothes most. Worn-out or stained items can go in a textile "
                 "recycling bin, and stores like H&M collect old clothes in any condition."],
     "ask": ""},
    {"id": "school.community.community_garden",
     "any": ["community garden", "community gardens", "neighborhood garden", "shared garden"],
     "also": [["start", "starting", "set up", "create", "begin", "organize", "how", "join", "find", "get involved"]],
     "answers": ["First check whether your city's parks department or a garden club already runs one with plots to "
                 "rent. To start your own, gather a few neighbors, find a sunny spot with water nearby (unused city "
                 "land, or space at a church, school or library) and get permission in writing. Agree on simple rules "
                 "for plots, fees and shared chores, and begin with a handful of raised beds; garden centers often "
                 "donate soil and tools."],
     "ask": ""},
    {"id": "school.community.library_card",
     "any": ["library card", "library cards", "library membership", "join the library", "join my local library",
             "join a library", "sign up for the library", "join the public library"],
     "answers": ["Yes, public library cards are free for anyone who lives, works or studies in the area. Bring a "
                 "photo ID and something with your address, like a utility bill or lease, to the front desk, and many "
                 "libraries let you sign up online. A card gets you books, e-books and audiobooks through apps like "
                 "Libby, free Wi-Fi and computers, and often museum passes and classes."],
     "ask": ""},
    {"id": "school.community.contact_council",
     "any": ["city council", "town council", "local council", "council member", "councilmember", "councilman",
             "councilwoman", "councillor", "councilor", "my mayor", "the mayor", "local government",
             "local representative", "alderman", "the council"],
     "also": [["contact", "email", "reach", "write to", "call", "talk to", "get in touch", "complain", "speak to",
               "message", "speak at", "raise an issue", "bring up"]],
     "answers": ["Find your council member on your city's website (search your address to see who represents your "
                 "district), then email or call their office with a short, specific message: who you are, where you "
                 "live, the problem and what you'd like done. For bigger issues you can speak during public comment "
                 "at a council meeting; the agenda and sign-up rules are posted online. For quick fixes like potholes "
                 "or broken streetlights, the city's 311 line or app is faster."],
     "ask": ""},
    {"id": "school.community.find_doctor",
     "any": ["find a good doctor", "find a new doctor", "find a doctor", "find a family doctor",
             "find a primary care doctor", "find a primary care physician", "find a gp", "find a good gp",
             "choose a doctor", "pick a doctor", "find a good dentist", "find a new dentist", "find a dentist",
             "find a pediatrician", "find a good pediatrician", "choose a new doctor", "choose a new dentist",
             "choose a dentist", "pick a new doctor", "new family doctor", "new primary care doctor"],
     "not": _PETS + ["vet", "veterinarian"],
     "answers": ["Start with your health insurance's online directory, which lists in-network doctors near you who "
                 "take new patients, then check reviews on Google, Healthgrades or Zocdoc. Ask neighbors or coworkers "
                 "who they see, and call the office to ask how soon a new patient can get a first appointment. Book a "
                 "check-up early, since new patients often wait weeks, and have your old doctor send your records."],
     "ask": ""},
    {"id": "school.community.help_homeless",
     "any": ["help homeless people", "help the homeless", "help homeless", "helping the homeless",
             "helping homeless people", "help someone who is homeless", "help a homeless person",
             "help people experiencing homelessness", "homeless people in my", "support the homeless",
             "homeless shelter", "homeless shelters", "do for the homeless", "give to the homeless"],
     "also": [["help", "helping", "support", "volunteer", "donate", "how", "what can i do", "give", "ways"]],
     "answers": ["Volunteer at or donate to a local shelter, food bank or soup kitchen, since they know what's needed "
                 "most: socks, underwear, coats, toiletries and money. When you meet someone on the street, a friendly "
                 "hello, a bottle of water or a snack goes a long way, and some people keep small care packs with "
                 "socks, granola bars and wipes in their bag. In the US, calling 211 connects people to local "
                 "shelters and services."],
     "ask": ""},

    # ---- communication ----
    {"id": "school.communication.express_feelings",
     "any": ["expressing my feelings", "express my feelings", "express my emotions", "expressing my emotions",
             "talk about my feelings", "talking about my feelings", "share my feelings", "sharing my feelings",
             "open up about my feelings", "put my feelings into words", "communicate my feelings",
             "communicating my feelings", "express how i feel", "expressing how i feel", "say how i feel",
             "saying how i feel", "explain how i feel"],
     "not": ["crush", "confess", "ask her out", "ask him out"],
     "answers": ["Of course. Try \"I\" statements that name the feeling and what caused it: \"I felt left out when "
                 "you made plans without me\" lands better than \"You always...\". Writing it down first, or saying it "
                 "out loud to yourself, helps you find the words, and it's fine to start with one person you trust. "
                 "Is there a particular situation or person you're finding it hard to talk to?"]},
    {"id": "school.communication.tell_hurt_feelings",
     "any": ["hurt my feelings", "hurt my feeling", "upset me", "made me upset", "made me feel bad",
             "made me sad", "hurts my feelings"],
     "also": [["tell", "say", "talk", "bring up", "bring it up", "let them know", "let him know", "let her know",
               "confront", "how do i"],
              ["friend", "friends", "best friend", "roommate", "partner", "boyfriend", "girlfriend", "husband",
               "wife", "sister", "brother", "coworker", "mom", "dad", "mother", "father", "someone", "somebody",
               "people", "classmate", "teammate"]],
     "not": _PETS,
     "answers": ["Pick a calm, private moment and keep it about how you felt, not what kind of person they are: "
                 "\"When you canceled on me at the last minute, I felt let down.\" Then give them a chance to explain, "
                 "since they may not have realized. A good friend will usually apologize, and saying something early "
                 "keeps resentment from building up."]},
    {"id": "school.communication.apologize",
     "any": ["apologize", "apologise", "apologizing", "apologising", "apology", "say sorry", "saying sorry",
             "make amends"],
     "also": [["how", "good way", "best way", "right way", "what should i say", "what do i say", "tips",
               "properly", "sincere", "sincerely"]],
     "not": _KIDS + _PETS + ["interview", "customer", "customers", "client", "clients", "boss", "manager",
                            "email", "letter"],
     "answers": ["A good apology is short and specific: say what you did, that you're sorry, and how it affected "
                 "them (\"I'm sorry I snapped at you yesterday; that wasn't fair to you\"), then say what you'll do "
                 "differently. Skip the \"but\" and the excuses, and give them time if they aren't ready to forgive "
                 "right away."],
     "ask": ""},
    {"id": "school.communication.shy",
     "any": ["i am shy", "i am really shy", "i am very shy", "i am so shy", "i am a shy", "too shy", "shyness",
             "overcome shyness", "less shy", "stop being shy", "being shy", "socially awkward", "i am an introvert",
             "i am introverted"],
     "also": [["talk", "talking", "speak", "people", "conversation*", "make friends", "social", "socialize",
               "open up", "how can i", "how do i", "tips", "easier", "meet", "friends", "what should i do",
               "what can i do", "advice", "help"]],
     "not": _PETS + ["my son", "my daughter", "my kid", "my child", "toddler", "baby"],
     "answers": ["Start small and low-stakes: say hi to a neighbor or ask a cashier how their day is going, since a "
                 "little practice each day makes it easier. Asking questions takes the pressure off you, because most "
                 "people enjoy talking about themselves, and a club or class built around something you like gives "
                 "you a ready topic. It's fine to listen more than you talk."]},
    {"id": "school.communication.ask_teacher",
     "any": ["ask my teacher for help", "ask the teacher for help", "ask a teacher for help",
             "ask my professor for help", "ask my teacher a question", "ask my teacher questions",
             "talk to my teacher", "approach my teacher", "email my teacher", "ask for help in class",
             "ask questions in class", "ask my teacher", "talk to my professor", "email my professor"],
     "not": ["my son", "my daughter", "my kid", "my child", "my kids", "child's teacher", "kid's teacher",
             "son's teacher", "daughter's teacher", "parent", "extension", "recommendation"],
     "answers": ["Teachers expect questions, and most are glad when a student asks. Catch them after class or in "
                 "office hours, or send a short email: say which topic you're stuck on and what you've already tried, "
                 "like \"I followed the steps for problem 4 but got a different answer.\" Being specific makes it "
                 "quick for them to help and shows you're putting in the effort."],
     "ask": ""},

    # ---- time ----
    {"id": "school.time.daily_schedule",
     "any": ["daily schedule", "make a schedule", "making a schedule", "create a schedule", "creating a schedule",
             "plan my day", "planning my day", "plan out my day", "organize my day", "structure my day",
             "schedule my day", "weekly schedule", "set up a schedule", "a schedule that works",
             "stick to a schedule", "make a routine", "daily routine"],
     "not": _KIDS + _PETS + ["bedtime", "sleep schedule", "feeding", "nap*", "workout", "exercise", "gym",
                            "training", "skincare", "skin care", "study schedule", "medication"],
     "answers": ["Sure. Block in what's fixed first, like school or work, meals and sleep, then give your most "
                 "important task your best hours, often the morning. Plan tomorrow the night before with just three "
                 "priorities, work in 25 to 50 minute blocks with short breaks, and leave some open time for "
                 "surprises. What does a typical day look like for you right now?"]},
    {"id": "school.time.not_enough_time",
     "any": ["enough time in the day", "never have enough time", "never seem to have enough time",
             "not enough hours in the day", "no time for anything", "never have time for anything",
             "never have time for myself", "find more time", "always running out of time", "run out of time",
             "do not have time for anything", "too much to do", "never enough time", "not enough time in my day"],
     "not": _KIDS + ["cook", "cooking", "exercise", "workout", "gym", "read", "reading", "exam", "test"],
     "answers": ["Track how you spend your time for two or three days; most people find an hour or two lost to the "
                 "phone, email or small errands. Then pick your top three tasks each morning, do the hardest one "
                 "first, batch small chores together, and say no to things that don't fit your priorities. Keep some "
                 "downtime too, since rest is what keeps you productive."]},
    {"id": "school.time.planner",
     "any": ["use a planner", "using a planner", "use my planner", "planner effectively", "keep a planner",
             "start a planner", "planner work", "use a bullet journal", "bullet journal", "use a calendar to",
             "time blocking", "time block"],
     "not": ["wedding", "event planner", "party", "trip", "travel", "financial planner", "meal", "app"],
     "answers": ["Write in it at the same time every day, like each evening for the next day: deadlines and "
                 "appointments first, then your two or three top tasks. Break big assignments into small steps with "
                 "their own dates, color-code by class or area of life, and check it each morning. Carry over "
                 "anything you didn't finish so nothing gets lost."],
     "ask": ""},
    {"id": "school.time.study_breaks",
     "any": ["breaks when studying", "breaks when i am studying", "break when studying", "study breaks",
             "study break", "breaks while studying", "breaks while i study", "break while studying",
             "breaks between study", "breaks should i take", "how long should my breaks be",
             "how long should a break be", "how often should i take a break", "how often should i take breaks"],
     "not": ["work", "job", "workout", "exercise", "lunch break", "coffee break", "relationship"],
     "answers": ["Take a 5 to 10 minute break after every 25 to 50 minutes of focused study, and a longer 20 to 30 "
                 "minute break every couple of hours. Get up, stretch, grab water or a snack or step outside, and "
                 "skip your phone, since scrolling makes it harder to get back into the work."],
     "ask": ""},
    {"id": "school.time.morning_routine",
     "any": ["mornings", "morning rush", "in the morning", "every morning"],
     "also": [["rush", "rushing", "rushed", "chaotic", "chaos", "hectic", "stressful", "frantic", "crazy", "a mess",
               "easier", "smoother", "calmer", "less stressful", "more organized", "get ready faster",
               "out the door"]],
     "not": _KIDS + _PETS + ["skincare", "skin care", "workout", "exercise", "bus", "train", "commute", "traffic",
                            "sleep", "wake up", "waking up", "headache", "stomach", "sick", "nausea", "pain",
                            "anxiety", "anxious", "panic", "coffee", "breakfast", "run", "running", "jog*", "yoga",
                            "meditat*", "pray*"],
     "answers": ["Move the decisions to the night before: lay out your clothes, pack your bag and lunch, and set up "
                 "the coffee maker, so the morning is just doing. Set your alarm 15 minutes earlier and skip the "
                 "snooze button, keep your keys and wallet in one spot by the door, and leave your phone until you're "
                 "ready."]},

    {"id": "school.time.first_calendars",
     "any": ["first calendar", "first calendars", "start using calendars", "started using calendars",
             "calendars invented", "invented the calendar", "calendar invented", "history of the calendar",
             "oldest calendar", "first people to use a calendar", "where did the calendar come from",
             "where does our calendar come from", "calendar come from"],
     "answers": ["People have kept calendars for at least 5,000 years: the Sumerians and Babylonians counted lunar "
                 "months, and the ancient Egyptians made a 365-day calendar tied to the Sun and the yearly Nile flood. "
                 "Julius Caesar's Julian calendar of 46 BC added leap years, and the Gregorian calendar most of the "
                 "world uses today replaced it in 1582."],
     "ask": ""},
    # ---- language ----
    {"id": "school.language.pronunciation",
     "any": ["pronunciation", "my accent", "reduce my accent", "improve my accent", "speak more clearly",
             "pronounce words better", "pronounce english", "sound more like a native", "sound more natural"],
     "also": [["english", "spanish", "french", "german", "italian", "language", "accent", "improve", "better",
               "how", "tips", "practice", "worried", "work on"]],
     "not": ["how do you pronounce", "how to pronounce", "pronounce the word", "pronounce this", "pronounced",
             "my baby", "toddler", "speech therapy", "siri", "alexa", "voice assistant", "voice assistants",
             "google assistant", "smart speaker", "speech recognition", "voice recognition", "dictation",
             "voice typing", "speech to text", "voice to text"],
     "answers": ["Listen and copy: pick short clips of native speakers, like podcasts or YouTube videos, and repeat "
                 "each sentence right after them (called shadowing), matching the rhythm and stress as well as the "
                 "sounds. Record yourself and compare, focus on the few sounds that trip you up most, like \"th\" or "
                 "\"r\", and play a dictionary app's audio for words you're unsure of. Ten minutes a day beats an hour "
                 "once a week."]},
    {"id": "school.language.start_learning",
     "any": ["learning spanish", "learn spanish", "learning french", "learn french", "learning german",
             "learn german", "learning italian", "learn italian", "learning japanese", "learn japanese",
             "learning chinese", "learn chinese", "learn mandarin", "learning mandarin", "learning korean",
             "learn korean", "learning portuguese", "learn portuguese", "learn a new language",
             "learning a new language", "learn a language", "learning a language", "learn a foreign language",
             "learning a foreign language", "learn another language", "learning another language"],
     "also": [["start", "starting", "begin", "beginning", "best way", "where should i", "how do i", "how can i",
               "how should i", "tips", "get started", "beginner", "beginners", "advice"]],
     "not": ["how long", "easiest", "hardest", "practice speaking", "my child", "my son", "my daughter", "kids",
             "toddler", "baby", "programming", "coding", "sign language", "asl", "which language",
             "what language", "vocabulary", "grammar"],
     "answers": ["Start with 15 minutes a day on a free app like Duolingo to learn the basics and the most common "
                 "words, and pair it with a beginner course or textbook for the grammar. Listen every day, with "
                 "podcasts for learners or shows with subtitles, and start speaking early with a tutor on italki or "
                 "a language exchange partner. Daily practice matters more than long sessions."]},
    {"id": "school.language.unknown_words",
     "any": ["word i do not know", "words i do not know", "do not know what a word means",
             "understanding some words", "understanding the words", "understand some words",
             "understand the words", "understand a word", "words in a book", "words in the book",
             "unfamiliar words", "unfamiliar word", "figure out what it means", "figure out what a word means",
             "figure out what words mean", "words i do not understand", "word i do not understand",
             "hard words", "difficult words", "big words", "new words when i read", "new words in"],
     "not": ["vocabulary", "spell*", "my son", "my daughter", "my kid", "my child", "toddler", "baby",
             "pronounc*", "programming", "code"],
     "answers": ["Sure, tell me the words, ideally with the sentence they're in, and I'll explain what they mean "
                 "there. While you read, use the sentences around a word to guess its meaning, look at its parts "
                 "(\"un-\" means not, \"-ful\" means full of), and check a dictionary app when you're still unsure. "
                 "Jotting new words in a notebook helps them stick."]},

    {"id": "school.language.hardest_to_learn",
     "any": ["hardest language", "hardest languages", "most difficult language", "most difficult languages",
             "toughest language", "hardest language to learn", "most difficult language to learn",
             "most complicated language", "most complex language", "hardest to learn language"],
     "not": ["programming", "coding", "code", "computer"],
     "answers": ["For English speakers the hardest are usually Mandarin, Cantonese, Japanese, Korean and Arabic, which "
                 "the US Foreign Service Institute puts at about 2,200 class hours to reach working fluency, compared "
                 "with about 600 to 750 for Spanish or French. Tones, new writing systems and very different grammar "
                 "are what slow learners down."],
     "ask": ""},
    {"id": "school.language.english_word_count",
     "any": ["words in the english language", "words are in english", "words does english have", "words in english",
             "english have the most words", "how many english words", "words in the dictionary",
             "words are there in english", "words in the english dictionary", "words are in the english language",
             "words are in the english", "words exist in english", "words are in the dictionary"],
     "also": [["how many", "number of", "most"]],
     "answers": ["There's no exact count, but the Oxford English Dictionary lists more than 500,000 words and phrases, "
                 "and counting technical and slang terms there are well over a million. A typical adult native "
                 "speaker knows about 20,000 to 35,000 words, and about 3,000 common ones cover most everyday "
                 "conversation."],
     "ask": ""},
    {"id": "school.language.accents_why",
     "any": ["accents", "an accent", "accent"],
     "also": [["why", "how come", "where do", "what causes", "how do people", "how do accents"]],
     "not": ["fake", "lose my accent", "reduce my accent", "improve my accent", "get rid of my accent",
             "pronunciation", "my accent", "punctuation", "accent wall", "accent color", "accent chair", "accent piece",
             "accent pillow*", "accent mark*", "accent marks", "siri", "alexa", "voice assistant",
             "voice assistants", "google assistant", "smart speaker", "speech recognition", "voice recognition",
             "dictation", "voice typing"],
     "answers": ["Everyone has an accent: as children we pick up the sounds, rhythm and stress of the people around us, "
                 "and groups that live apart drift into their own ways of speaking over generations. When you learn a "
                 "language later in life you carry over sounds from your first one, which is why a French or Spanish "
                 "speaker sounds different in English, and after about the early teens a new accent is much harder "
                 "to pick up completely."],
     "ask": ""},
    {"id": "school.language.babies_talk",
     "any": ["babies learn to talk", "babies learn to speak", "children learn to talk", "kids learn to talk",
             "children learn language", "babies learn language", "toddlers learn to talk", "learn their first words",
             "kids learn language", "children learn to speak", "how do babies learn", "babies learn words",
             "humans learn language", "people learn language"],
     "answers": ["Babies learn by listening: from birth they tune in to the sounds of the language around them, start "
                 "babbling around 6 months, say first words near their first birthday and put two words together "
                 "around age 2. Talking, reading and singing to them a lot, and answering their babbles as if it's a "
                 "conversation, is what helps most."],
     "ask": ""},
    # ---- health and hygiene ----
    {"id": "school.health.acne",
     "any": ["acne", "pimples", "pimple", "breakouts", "breaking out", "zits", "blackheads", "whiteheads",
             "spots on my face"],
     "also": [["get rid", "clear", "stop", "prevent", "treat", "help", "how", "what can i do", "what should i do",
               "best way", "routine", "tips", "worried", "fix", "reduce", "cure", "products"]],
     "not": _PETS + ["newborn", "infant", "baby acne", "food", "foods", "diet", "chocolate", "dairy", "sugar",
                     "stress", "makeup", "scar", "scars"],
     "answers": ["Wash your face twice a day with a gentle cleanser and add an over-the-counter treatment: benzoyl "
                 "peroxide (2.5 to 5%) for red, swollen spots, or salicylic acid or adapalene (Differin) for "
                 "blackheads and clogged pores. Use an oil-free moisturizer, don't pick or squeeze, and give it 6 to 8 "
                 "weeks to work. If it's painful, scarring or not improving, a doctor or dermatologist can prescribe "
                 "something stronger."]},
    {"id": "school.health.clean_ears",
     "any": ["clean my ears", "clean your ears", "cleaning my ears", "clean ears", "earwax", "ear wax",
             "q-tips", "q tips", "cotton swabs", "cotton buds", "wax in my ears", "ears clean", "clean out my ears",
             "wax build up", "wax buildup", "wax"],
     "also": [["ear", "ears", "earwax", "ear wax", "q tips", "cotton swab*", "cotton bud*"]],
     "not": _PETS,
     "answers": ["Ears mostly clean themselves: wax slowly works its way out, so just wipe the outer ear with a "
                 "washcloth after a shower. Skip cotton swabs, which push wax deeper and can hurt the eardrum. If an "
                 "ear feels blocked, a few drops of over-the-counter ear drops or mineral oil for a few days soften the "
                 "wax, and a doctor can safely remove stubborn buildup."],
     "ask": ""},
    {"id": "school.health.wash_face",
     "any": ["wash my face", "wash your face", "washing my face", "wash face", "face washing", "cleanse my face",
             "wash my face every", "washing your face"],
     "also": [["how often", "how many times", "should i", "twice", "every day", "at night", "in the morning",
               "too much", "too often"]],
     "not": _PETS + ["baby", "newborn", "makeup remover", "acne"],
     "answers": ["Twice a day suits most people, morning and night, with lukewarm water and a gentle cleanser, plus a "
                 "rinse after you sweat. Washing more often, or with hot water and harsh scrubs, strips your skin's "
                 "oils and can leave it drier or oilier. Pat it dry and follow with a moisturizer, and sunscreen in the "
                 "morning."],
     "ask": ""},
    {"id": "school.health.nail_biting",
     "any": ["bite my nails", "biting my nails", "nail biting", "nail-biting", "bite your nails", "biting your nails",
             "chew my nails", "chewing my nails", "bites her nails", "bites his nails", "bite their nails"],
     "not": _PETS,
     "answers": ["It's not dangerous, but it isn't great: it moves germs from your hands into your mouth, damages the "
                 "nails and the skin around them, which can get infected, and wears on your teeth. To stop, keep nails "
                 "short and filed, try a bitter-tasting polish, notice your triggers like stress or boredom, and keep "
                 "your hands busy with a stress ball or fidget instead."]},
    {"id": "school.health.cavities_why",
     "any": ["cavities", "cavity", "tooth decay", "teeth decay", "tooth rot"],
     "also": [["why", "what causes", "how do", "cause", "causes", "happen", "get", "form"]],
     "not": _PETS + ["fill", "filling", "fillings", "cost", "insurance", "chest cavity", "nasal", "sinus", "fix",
                     "treat", "treatment", "dentist", "hurt", "hurts", "pain", "toothache", "baby teeth"],
     "answers": ["Bacteria in the plaque on your teeth feed on sugar and starch from food and drinks and make acid, "
                 "which slowly dissolves the hard enamel until a hole forms. Snacking and sipping sweet drinks all day "
                 "keep that acid attack going. Brushing twice a day with fluoride toothpaste, flossing, and keeping "
                 "sweets to mealtimes prevent most cavities."],
     "ask": ""},
    {"id": "school.health.germs_on_surfaces",
     "any": ["germs live on surfaces", "germs live", "germs survive", "viruses live on surfaces",
             "bacteria live on surfaces", "germs last", "viruses survive", "how long do germs", "how long do viruses",
             "how long can germs", "how long can viruses", "germs stay alive", "cold virus live", "flu virus live",
             "viruses last", "bacteria survive", "germs on surfaces", "germs on doorknobs"],
     "not": _PETS,
     "answers": ["It depends on the germ and the surface: cold and flu viruses usually survive a few hours to a day or "
                 "two on hard surfaces like doorknobs, phones and counters, and less on fabric and paper, while some "
                 "bacteria and stomach bugs like norovirus can last days to weeks. Cleaning often-touched surfaces "
                 "with soap or a disinfectant and washing your hands are what break the chain."],
     "ask": ""},
    {"id": "school.health.foot_odor",
     "any": ["feet smell", "smelly feet", "foot odor", "foot odour", "feet stink", "stinky feet", "sweaty feet",
             "my feet sweat", "feet sweat", "feet smelling"],
     "not": _PETS + ["paw", "paws"],
     "answers": ["Wash your feet every day with soap, scrub between the toes and dry them completely, then use an "
                 "antiperspirant or foot powder on the soles. Wear moisture-wicking or wool socks, change them daily, "
                 "and rotate your shoes so each pair dries out for a day, with baking soda sprinkled inside overnight. "
                 "If there's itching or peeling skin too, it may be athlete's foot, which an antifungal cream treats."],
     "ask": ""},
]
