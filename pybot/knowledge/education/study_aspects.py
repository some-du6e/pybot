"""Study skills asked from a new angle: one step of a named method (a step of SQ3R, the cue column
of Cornell notes), how elaborative rehearsal differs from rote memorizing, what to highlight,
skimming, summaries that run too long, study breaks that turn into scrolling, putting off essays,
memorizing long lists, handwriting versus typing notes, a study spot without a desk, reading
connections, language vocab that fades before a quiz, and run-on sentences.

The glossary defines the named methods ("what is SQ3R?"); these rows answer the asks about using
them, so each needs the method name plus an aspect word."""

_LANGS = ["spanish", "french", "german", "italian", "portuguese", "japanese", "chinese", "mandarin", "korean",
          "russian", "arabic", "latin", "greek", "hindi", "dutch", "swedish", "turkish", "polish", "hebrew",
          "vietnamese", "asl", "language class", "foreign language", "new language"]

_READING = ["textbook", "textbooks", "book", "books", "reading", "readings", "chapter", "chapters", "article",
            "articles", "page", "pages", "notes", "text", "texts", "passage", "passages", "assigned reading",
            "pdf", "pdfs", "novel"]


def _has(turn, phrases):
    padded = " %s " % turn.text
    return any(" %s " % p in padded for p in phrases)


_SQ3R_STEPS = (
    (("survey", "surveying", "skim step", "preview step"),
     "Survey is a quick flip through the whole chapter first, about two to five minutes: the title, every "
     "heading, anything in bold, the pictures and captions, and the review questions at the end. You aren't "
     "learning it yet, just building a rough map so the details have somewhere to land when you read properly."),
    (("question step", "questions step", "questioning", "the q step", "the question part"),
     "For Question, rewrite each heading as something you want answered before starting that section, so "
     "'The Water Cycle' becomes 'What are the stages of the water cycle?' Reading to find an answer keeps you "
     "alert instead of drifting down the page."),
    (("recite", "reciting", "recitation", "recall step"),
     "Recite means stopping after each section, looking away from the page and answering your question aloud "
     "or in a few scribbled words. If nothing comes out, go back over that section only. It's the step that "
     "turns reading into remembering, so keep it even when you're short on time."),
    (("review step", "reviewing step", "the review", "last step", "final step"),
     "Review comes after the last section: cover everything and answer all of your questions from memory, "
     "then repeat that five-minute self-quiz the next day and again before the test."),
)


def _sq3r(turn, ctx):
    for names, text in _SQ3R_STEPS:
        if _has(turn, names):
            return text
    if _has(turn, ("worth", "slow", "too long", "time", "effective", "work", "works")):
        return ("It feels slower than a single read-through, but most students save time overall because they "
                "barely need to reread before the exam. It pays off on dense textbook chapters you'll be tested "
                "on; for light reading or problem-based subjects like math, a fast preview plus practice "
                "problems does more.")
    return ("Five steps per chapter: Survey (a few minutes flipping through headings, bold terms and pictures), "
            "Question (turn each heading into a question), Read (one section at a time, hunting for the "
            "answer), Recite (look away and answer in your own words) and Review (quiz yourself on every "
            "question at the end, and again the next day).")


def _cornell(turn, ctx):
    if _has(turn, ("cue", "cues", "left", "keywords", "key words", "questions")):
        return ("Fill the cue column after class, not during it. Next to each block of notes, jot the prompt "
                "that block answers: a question like 'Why did Rome split in two?', a key term or a formula name. "
                "When you study, fold the page so only the cues show and answer each one aloud before you peek.")
    if _has(turn, ("summary", "summaries", "summarize", "bottom")):
        return ("The bottom strip holds a short wrap-up you write after class: two to four sentences on what the "
                "whole page was about, in plain language. Doing it the same day takes a few minutes, and the "
                "summaries double as a quick review sheet before tests.")
    return ("Rule a vertical line about a third of the way in from the left and leave a strip at the bottom. "
            "During class, write notes in the wide right section; afterward, add matching questions or key "
            "words on the left and a few sentences of summary at the bottom. Study by folding the page and "
            "answering the left-side prompts.")


_CONNECTIONS = (
    (("text to self",),
     "It's when the reading reminds you of your own life, like a character's first day at a new school "
     "echoing yours. Write down what happened to you, then how it helps you understand the character's "
     "feelings or choices; teachers are looking for that second part, not just the memory."),
    (("text to world",),
     "It's when the reading reminds you of something in the wider world, like a news story, a period of "
     "history or a problem real people face. Name the event, then explain what it adds to your understanding "
     "of the story's message."),
    (("text to text",),
     "It's when something in your reading reminds you of another work you know, such as a novel, poem, film "
     "or article, because the characters face a similar struggle or the two share a theme. Name the other "
     "work, say what's alike ('Both main characters...'), then add what the comparison helps you notice."),
)


def _connections(turn, ctx):
    for names, text in _CONNECTIONS:
        if _has(turn, names):
            return text
    return ("Teachers mean three kinds: text-to-self (it reminds you of your own life), text-to-text (of another "
            "book or film) and text-to-world (of real events). Name the connection, then explain how it helps "
            "you understand the reading, since that explanation is what earns the credit.")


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
     "answers": ["Rote memorizing is pure repetition: you go over the fact until it seems to stay, which works for "
                 "a phone number but fades fast for ideas. Elaborative rehearsal has you work with the fact: "
                 "explain why it's true, tie it to something you already understand, or invent an example. "
                 "Comparing photosynthesis to a solar panel turning sunlight into power, say, gives your brain "
                 "several routes back to it, so it lasts."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.highlighting",
     "any": ["highlight*", "highlighter*", "underlin*"],
     "also": [_READING + ["study", "studying", "class", "lecture", "lectures", "worth marking", "marking"]],
     "not": ["hair", "highlight reel", "highlights of", "game highlights", "match highlights", "trip", "travel",
             "resume", "makeup", "contour*", "cheekbone*", "sports", "photo", "photos", "video", "videos",
             "text message", "text messages", "excel", "spreadsheet", "cells", "word document"],
     "answers": ["A page full of yellow tells you nothing, so hold the pen until you've finished a paragraph, then "
                 "mark only the sentence that carries its point, plus a name or number you'll need. Even better, "
                 "write a two or three word note beside it, like 'cause #2', because putting it in your own words "
                 "is what helps you remember. Highlighting on its own does surprisingly little."],
     "ask": ""},
    {"id": "education.aspect.skimming",
     "any": ["skim", "skims", "skimming", "skimmed"],
     "also": [_READING + ["class", "remember", "retain", "study", "studying", "homework", "assignment",
                          "assignments", "save time"]],
     "not": ["milk", "pool", "fat", "cream", "stone", "stones", "rock", "rocks", "skimboard*", "card", "cards",
             "skimmer*", "fees", "money", "soup", "stock", "broth", "foam", "scum", "atm"],
     "answers": ["Skimming is fine for a first pass, but on its own it leaves little behind. Use it to spot the "
                 "headings and key terms, then slow down on the sections your class will discuss, and after each "
                 "one close the book and tell yourself in a sentence or two what it said. That quick recall is "
                 "what turns a skim into something you can talk about in class."],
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
     "answers": ["Pick a break that rests your eyes and gets you moving: a lap around the house, a few stretches, "
                 "a glass of water and a piece of fruit, or one song you dance to. Decide how long it lasts before "
                 "you stop, 5 to 10 minutes after each 25 to 50 minute block, set a timer, and leave the phone "
                 "charging in another room so scrolling isn't the easy option."],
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
     "answers": ["Find the main points first from the headings and each paragraph's opening line, then write with "
                 "the book shut, so you can't copy and have to use your own words. Give each section a line at "
                 "most: what the author claims and why it matters, dropping the examples, numbers and side "
                 "stories. A point you can't put down without looking is the one to go back and reread."],
     "ask": "",
     "weight": 0.05},
    {"id": "education.aspect.start_early",
     "any": ["procrastinat*", "put it off", "putting it off", "put off", "putting off", "keep delaying",
             "night before", "last minute", "start earlier", "starting earlier", "start early", "start sooner",
             "begin earlier", "make myself start", "get myself to start", "wait until", "leave it until",
             "leave everything until", "smaller steps", "small steps", "split it", "break it up", "break it down",
             "chunk it"],
     "also": [["essay", "essays", "paper", "papers", "research paper", "assignment", "assignments", "project",
               "projects", "report", "reports", "coursework", "thesis", "dissertation", "lab report",
               "book report"]],
     "not": ["work project", "work projects", "at work", "for work", "my boss", "job", "my team", "colleague*",
             "tax*", "bills", "workout", "exercise", "chores", "cleaning",
             "laundry", "dentist", "doctor", "client*", "manager", "coworker*", "toilet paper", "paper towel*",
             "wallpaper", "paper plane*", "my son", "my daughter", "my child", "my kid", "my kids"],
     "answers": ["Turn one far-off deadline into several close ones: put each step on a calendar with its own "
                 "date, like topic chosen, sources found, outline done, rough draft done and final edit. Then make "
                 "the first step small enough to finish tonight, such as finding three sources, since getting "
                 "going is where most people stall. Telling a friend your mini-deadlines makes them harder to "
                 "skip."],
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
     "answers": ["Group the list into chunks of four to six, by region or first letter say, and learn one chunk "
                 "at a time. A silly sentence made from the first letters helps, and so does a memory palace: "
                 "park each item at a spot along a route you know well, like your walk to school, then replay "
                 "the route in your head. Each day, write the whole list out from memory instead of rereading it."],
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
     "answers": ["Probably, yes. Writing by hand is too slow to catch every word, so you end up choosing what "
                 "matters and rephrasing it, and that extra thinking is what builds memory; studies comparing the "
                 "two find handwriters understand lectures better. If you stay with the laptop, type short "
                 "summaries instead of transcripts, and look over your notes the same evening."],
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
     "answers": ["You can make one without a desk. A bed tray or lap desk gives you a firm surface, an over-the-door "
                 "organizer or a bin under the bed keeps books and pens in one place so setting up takes seconds, "
                 "and a clip-on lamp plus headphones make your corner feel like your own. Agree on quiet times "
                 "with the person you share with, and use the library or kitchen table for long sessions."],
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
     "answers": ["That next-day drop is just how memory works, so time your reviews to catch words right before "
                 "they slip: once on the day you learn them, again the next day, then two or three days later. "
                 "Anki or Quizlet will schedule that for you. Quiz yourself from English into the language, not "
                 "only the other way, and use each word in a sentence you invent about your own week."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.run_on",
     "any": ["run on sentence", "run on sentences", "run on", "run ons", "comma splice", "comma splices",
             "fused sentence", "fused sentences"],
     "also": [["sentence", "sentences", "essay", "essays", "writing", "grammar", "teacher", "paper", "papers",
               "comma", "commas", "punctuation", "english"]],
     "not": ["battery", "gas", "fuel", "car", "engine", "generator", "solar", "electricity", "treadmill"],
     "answers": ["A run-on is two full sentences jammed together with no punctuation, or only a comma, between "
                 "them: 'The bus was late we missed the start.' Test it by asking whether each half could stand "
                 "alone as a sentence. If both can, use a period, a semicolon, or a comma plus a joining word like "
                 "because, but or so; a comma on its own there is called a comma splice."],
     "ask": ""},
]
