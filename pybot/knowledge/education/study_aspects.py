"""Study skills asked from a new angle: one step of a named method (the Survey step of SQ3R, the
cue column of Cornell notes), how elaborative rehearsal differs from rote memorizing, what to
highlight, skimming, summaries that run too long, study breaks that turn into scrolling, putting
off essays, memorizing long lists, handwriting versus typing notes, a study spot without a desk,
text-to-text connections, language vocab that fades before a quiz, and run-on sentences.

The glossary defines the named methods ("what is SQ3R?"); these rows answer the asks about using
them, so each needs the method name plus an aspect word."""

_LANGS = ["spanish", "french", "german", "italian", "portuguese", "japanese", "chinese", "mandarin", "korean",
          "russian", "arabic", "latin", "greek", "hindi", "dutch", "swedish", "turkish", "polish", "hebrew",
          "vietnamese", "asl", "language class", "foreign language", "new language"]

_READING = ["textbook", "textbooks", "book", "books", "reading", "readings", "chapter", "chapters", "article",
            "articles", "page", "pages", "notes", "text", "texts", "passage", "passages", "assigned reading",
            "pdf", "pdfs", "novel"]

_SQ3R_STEPS = (
    (("survey", "surveying", "skim step", "preview step"),
     "In the Survey step you skim the chapter before reading it closely: spend two to five minutes on the "
     "title, headings, bold words, pictures and captions, and the summary or end-of-chapter questions. You're "
     "not trying to learn it yet, just to see what's coming and how it's organized."),
    (("question step", "questions step", "questioning", "the q step", "the question part"),
     "In the Question step you turn each heading into a question before reading that section, so a heading "
     "like 'Causes of the Great Depression' becomes 'What caused the Great Depression?' Then you read looking "
     "for the answer instead of just letting the words go by."),
    (("recite", "reciting", "recitation", "recall step"),
     "In the Recite step you look away after each section and answer your question out loud or in a few "
     "jotted words, in your own words. If you can't, reread just that part. It's the step that does most of "
     "the remembering, so don't skip it."),
    (("review step", "reviewing step", "the review", "last step", "final step"),
     "In the Review step you go back over the whole chapter once you finish it: cover your notes and answer "
     "each of your questions from memory, then repeat that quick quiz a day later and again before the test."),
)


def _sq3r(turn, ctx):
    padded = " %s " % turn.text
    for names, text in _SQ3R_STEPS:
        if any(" %s " % n in padded for n in names):
            return text
    if any(" %s " % w in padded for w in ("worth", "slow", "too long", "time", "effective", "work", "works")):
        return ("It takes longer than one read-through at first, but it usually saves time overall, since you "
                "need far less rereading before the test. Use it for dense textbook chapters you'll be tested "
                "on: skim for a few minutes, turn headings into questions, read to answer them, recite, then "
                "review. For light reading or math problem sets, a quick skim and practice problems do more.")
    return ("SQ3R is five steps for one chapter. Survey: skim the headings, bold words, pictures and summary "
            "for a few minutes. Question: turn each heading into a question. Read: read one section to answer "
            "it. Recite: look away and say the answer in your own words. Review: quiz yourself on all your "
            "questions at the end, and again a day later.")


def _cornell(turn, ctx):
    padded = " %s " % turn.text
    if any(" %s " % w in padded for w in ("cue", "cues", "left", "keywords", "key words", "questions")):
        return ("The cue column is for what you add after class, not during it: beside each chunk of notes, "
                "write a short question, key term or prompt, like 'Three causes of WWI?' To study, cover the "
                "right side and answer the cues out loud; that self-quizzing is where the method pays off.")
    if any(" %s " % w in padded for w in ("summary", "summaries", "summarize", "bottom")):
        return ("The summary goes in the space at the bottom of each page, written after class: two or three "
                "sentences in your own words on that page's main ideas, as if explaining them to a friend who "
                "missed the lesson. If you can't write it, that's the part to review.")
    return ("Draw a line about 2.5 inches from the left edge and leave about 2 inches at the bottom. Take notes "
            "in the big right column during class, add questions and key words in the left cue column after "
            "class, and write a two or three sentence summary at the bottom. To study, cover the right side and "
            "answer the cues from memory.")


_CONNECTIONS = (
    (("text to self",),
     "A text-to-self connection links what you read to your own life: 'This reminds me of when I ___.' Then "
     "say how that experience helps you understand the character's feelings or choices, since that second "
     "part is what your teacher is looking for."),
    (("text to world",),
     "A text-to-world connection links what you read to something in the real world, like the news, history "
     "or how people live: 'This makes me think of ___ because ___.' Then explain what the link shows about "
     "the story's message."),
    (("text to text",),
     "A text-to-text connection links what you're reading to another book, article, movie or show you know: "
     "a similar character, theme, problem or setting. Ask yourself 'Where have I seen this before?', write "
     "'This reminds me of ___ because ___', then say how the two are alike or different."),
)


def _connections(turn, ctx):
    padded = " %s " % turn.text
    for names, text in _CONNECTIONS:
        if any(" %s " % n in padded for n in names):
            return text
    return ("Making connections means linking the reading to something you already know: to your own life "
            "(text-to-self), to another book or movie (text-to-text), or to the real world (text-to-world). "
            "Write 'This reminds me of ___ because ___', then explain how it helps you understand the story.")


ENTRIES = [
    {"id": "education.aspect.sq3r_steps",
     "any": ["sq3r", "sq4r", "sqrrr", "sq3r method", "sq3r technique"],
     "also": [["survey", "surveying", "question step", "questions step", "questioning", "recite", "reciting",
               "review step", "step", "steps", "stage", "stages", "part", "how do i use", "how to use",
               "how do you use", "how does it work", "how long", "supposed to do", "actually do", "example",
               "work for", "use it", "using it", "do i do", "should i do", "get it", "understand", "use",
               "worth", "slow", "effective", "works", "help"]],
     "answers": [_sq3r],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.cornell_parts",
     "any": ["cornell"],
     "also": [["cue", "cues", "cue column", "left column", "left side", "column", "columns", "summary", "bottom",
               "section", "sections", "set up", "setup", "lay out", "layout", "format", "page", "template",
               "study with", "studying with", "review", "how do i use", "how to use", "what goes",
               "what do i write", "what to write", "what should i write", "what do i put", "what to put"]],
     "not": ["cornell university", "ivy league", "admission*", "apply", "applying", "campus", "tuition",
             "acceptance", "dorm", "chris cornell", "soundgarden"],
     "answers": [_cornell],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.elaborative_rehearsal",
     "any": ["elaborative rehearsal", "elaborative encoding", "elaborative interrogation", "elaborative learning",
             "maintenance rehearsal", "elaboration technique", "elaboration method"],
     "also": [["memoriz*", "memoris*", "rereading", "re reading", "reread*", "repeat*", "rote", "different",
               "difference", "vs", "versus", "instead of", "how do i", "how to", "how do you", "example",
               "examples", "use it", "work", "better", "practice", "study", "studying"]],
     "answers": ["Plain memorizing repeats a fact as it is, like rereading a definition five times, and it fades "
                 "within days. Elaborative rehearsal links the fact to what you already know: ask why it's true, "
                 "put it in your own words, and tie it to an example or picture, like imagining mitochondria as "
                 "the cell's power plant. Those extra links give your memory more hooks, so it lasts much longer."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.highlighting",
     "any": ["highlight*", "highlighter*", "underlin*"],
     "also": [_READING + ["study", "studying", "class", "lecture", "lectures", "worth marking", "marking"]],
     "not": ["hair", "highlight reel", "highlights of", "game highlights", "match highlights", "trip", "travel",
             "resume", "makeup", "contour*", "cheekbone*", "sports", "photo", "photos", "video", "videos",
             "text message", "text messages", "excel", "spreadsheet", "cells", "word document"],
     "answers": ["Highlighting alone does little for memory, so make it selective: read a whole paragraph before "
                 "marking anything, then highlight only the main idea and maybe one key term, about a sentence per "
                 "paragraph. A few words in the margin saying why it matters work even better, and turning your "
                 "highlights into questions later is what makes them stick."],
     "ask": ""},
    {"id": "education.aspect.skimming",
     "any": ["skim", "skims", "skimming", "skimmed"],
     "also": [_READING + ["class", "remember", "retain", "study", "studying", "homework", "assignment",
                          "assignments", "save time"]],
     "not": ["milk", "pool", "fat", "cream", "stone", "stones", "rock", "rocks", "skimboard*", "card", "cards",
             "skimmer*", "fees", "money", "soup", "stock", "broth", "foam", "scum", "atm"],
     "answers": ["Skimming works as a preview, not a replacement for reading. Skim first for the headings, bold "
                 "terms and summary, then read the key sections closely, and stop after each one to jot two or "
                 "three main points from memory. Those few minutes of recall are what make the reading stick by "
                 "class."],
     "ask": ""},
    {"id": "education.aspect.study_breaks",
     "any": ["study break", "study breaks", "break from studying", "breaks from studying", "break while studying",
             "breaks while studying", "break when studying", "breaks when studying", "take a break",
             "taking a break", "take breaks", "taking breaks", "during breaks", "during my breaks", "on my breaks",
             "on breaks", "my breaks", "a break", "break time"],
     "also": [["study", "studying", "studies", "homework", "revision", "revising", "exam", "exams", "test",
               "finals", "schoolwork"]],
     "not": ["work", "job", "shift", "shifts", "office", "boss", "spring break", "winter break", "summer break",
             "fall break", "relationship", "boyfriend", "girlfriend", "break up", "lunch break", "gap year",
             "abroad", "travel", "trip", "vacation"],
     "answers": ["Keep breaks off screens so they actually recharge you: stand up and stretch, walk around the "
                 "block, refill your water, grab a snack or tidy your desk. Set a timer for 5 to 10 minutes before "
                 "you start (one break per 25 to 50 minutes of work), and leave your phone in another room so a "
                 "quick check doesn't turn into an hour of scrolling."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.summarizing",
     "any": ["summar*", "summaris*"],
     "also": [_READING + ["lecture", "lectures", "paper", "papers", "story", "stories", "paragraph", "paragraphs",
                          "source", "sources", "research", "essay"],
              ["how", "tips", "shorter", "too long", "as long", "long", "short", "better", "concise", "without",
               "what should", "help", "trick", "keep", "everything", "whole", "copying", "copy", "in my own words",
               "own words", "best way", "properly", "well"]],
     "not": ["summary of", "give me a summary", "can you summarize", "summarize this", "summarise this", "plot",
             "summarize the", "summer", "executive summary", "resume", "cover letter", "linkedin", "meeting",
             "cornell", "sq3r"],
     "answers": ["Read one section, close the book, and write its main idea in one or two sentences in your own "
                 "words; if you can't, reread just that part. Aim for about a quarter of the original length or "
                 "less: keep the main claims and conclusions, and cut examples, details and repeated points. The "
                 "headings and topic sentences give you the skeleton."],
     "ask": "",
     "weight": 0.05},
    {"id": "education.aspect.start_early",
     "any": ["procrastinat*", "put it off", "putting it off", "put off", "putting off", "keep delaying",
             "night before", "last minute", "start earlier", "starting earlier", "start early", "start sooner",
             "begin earlier", "make myself begin", "make myself start", "get myself to start", "wait until",
             "leave it until", "leave everything until", "smaller steps", "small steps", "split it", "break it up",
             "break it down", "chunk it"],
     "also": [["essay", "essays", "paper", "papers", "research paper", "assignment", "assignments", "project",
               "projects", "report", "reports", "coursework", "thesis", "dissertation", "lab report",
               "book report"]],
     "not": ["work project", "work projects", "at work", "for work", "my boss", "job", "my team", "colleague*",
             "tax*", "bills", "workout", "exercise", "chores", "cleaning",
             "laundry", "dentist", "doctor", "client*", "manager", "coworker*", "toilet paper", "paper towel*",
             "wallpaper", "paper plane*", "my son", "my daughter", "my child", "my kid", "my kids"],
     "answers": ["Make the deadline feel close by splitting the work into small steps with their own fake "
                 "deadlines: for a paper due in three weeks, choose the topic and gather sources in week one, "
                 "outline and draft in week two, then revise and cite in week three. Commit to just 15 minutes on "
                 "the first step today, since starting is the hardest part and momentum carries you from there."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.memorize_list",
     "any": ["memoriz*", "memoris*", "remember", "remembering", "learn all", "learning all"],
     "also": [["list", "lists", "countries", "capitals", "states", "presidents", "bones", "planets", "elements",
               "provinces", "rivers", "in order", "sequence", "dates", "kings", "amendments", "muscles"],
              ["trick", "tricks", "easier", "easy way", "fast", "faster", "quickly", "how", "tips", "best way",
               "technique", "techniques", "method", "methods", "help", "stick", "for class", "test", "quiz",
               "exam"]],
     "not": ["grocery", "shopping list", "to do list", "todo list", "password*", "birthday*", "names of people",
             "faces", "dream*", "lines", "script", "speech", "song", "songs", "lyrics", "poem", "periodic table",
             "bucket list", "packing list", "visited", "travel", "trip"],
     "answers": ["Break the list into chunks of four or five, for example by region, and make a silly sentence "
                 "or acronym from the first letters. For a long list, try a memory palace: picture walking through "
                 "your home and leaving one item in each room, then retrace the walk. Practice by recalling it on "
                 "a blank page (or a blank map) a few minutes a day instead of rereading."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.handwrite_or_type",
     "any": ["handwrit*", "hand writing", "by hand", "pen and paper", "on paper", "write them out",
             "writing them out", "write them down", "writing them down"],
     "also": [["notes", "note", "note taking", "notetaking", "lecture", "lectures", "class", "classes"],
              ["type", "types", "typing", "typed", "laptop", "laptops", "computer", "tablet", "ipad", "keyboard",
               "digital", "google docs", "onenote"]],
     "not": ["messy", "neater", "neatly", "cursive", "penmanship", "illegible", "letter", "letters", "card",
             "cards", "thank you", "signature"],
     "answers": ["Often, yes: handwriting is slower, so you can't copy every word and have to sum things up in "
                 "your own words, which is what makes them stick. Studies find students who write by hand "
                 "remember concepts better than those who type. If you keep the laptop, paraphrase instead of "
                 "transcribing, and review your notes within a day."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.study_spot",
     "any": ["study space", "study spot", "study area", "study corner", "study nook", "place to study",
             "spot to study", "space to study", "somewhere to study", "where to study", "where can i study",
             "homework spot", "homework space", "homework area", "homework station", "no desk", "no room for a desk",
             "without a desk", "room for a desk", "space for a desk", "do not have a desk", "a desk"],
     "also": [["small", "tiny", "share", "shared", "sharing", "no room", "no space", "little space", "cramped",
               "bedroom", "apartment", "dorm", "studio", "sister", "brother", "roommate", "sibling", "siblings"],
              ["study", "studying", "homework", "school", "schoolwork", "college", "class", "exam", "exams"]],
     "not": ["work from home", "office", "job", "remote work", "coworker*", "toddler", "baby", "nursery"],
     "answers": ["You don't need a full desk: a lap desk or a fold-down wall desk gives you a flat surface, and a "
                 "small rolling cart or caddy keeps your supplies together so you can wheel them out and back. "
                 "Add a clip-on lamp and noise-canceling headphones to carve out your own space, agree on quiet "
                 "hours with whoever you share with, and use the kitchen table or a library for long sessions."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.text_connections",
     "any": ["text to text", "text to self", "text to world", "text connections", "text connection",
             "making connections", "make connections", "make a connection", "reading connections"],
     "also": [["text", "texts", "read", "reading", "book", "books", "story", "stories", "article", "teacher",
               "class", "english", "language arts", "ela", "novel"]],
     "not": ["network*", "linkedin", "career", "job", "friends", "make friends", "flight", "flights", "wifi",
             "internet", "connection speed", "neural"],
     "answers": [_connections],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.vocab_quiz",
     "any": ["vocab quiz", "vocabulary quiz", "vocab test", "vocabulary test", "vocab words", "vocabulary words",
             "vocab list", "vocabulary list", "new words", "the words"],
     "also": [_LANGS,
              ["forget", "forgetting", "forgot", "stick", "remember", "remembering", "retain", "memoriz*",
               "memoris*", "learn", "learning", "study", "studying", "how", "tips", "best way"]],
     "not": ["my son", "my daughter", "my child", "my kid", "my students", "i teach", "sat", "gre", "spelling"],
     "answers": ["Forgetting new words a day later is normal; the fix is reviewing them right before they fade. "
                 "Use spaced repetition in Anki or Quizlet: go over them the day you learn them, the next day, then "
                 "a few days later. Say each word out loud in a short sentence about your own life, and test "
                 "yourself from English to the new language, not just the other way."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.run_on",
     "any": ["run on sentence", "run on sentences", "run on", "run ons", "comma splice", "comma splices",
             "fused sentence", "fused sentences"],
     "also": [["sentence", "sentences", "essay", "essays", "writing", "grammar", "teacher", "paper", "papers",
               "comma", "commas", "punctuation", "english"]],
     "not": ["battery", "gas", "fuel", "car", "engine", "generator", "solar", "electricity", "treadmill"],
     "answers": ["A run-on joins two complete sentences without the right punctuation, like 'I was tired I went "
                 "to bed.' To spot one, check whether each part could stand alone with its own subject and verb; "
                 "if both can, split them with a period or a semicolon, or join them with a comma plus and, but or "
                 "so. A comma alone, a comma splice, still counts as a run-on."],
     "ask": ""},
]
