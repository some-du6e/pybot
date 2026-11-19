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
    if _has(turn, ("math", "maths", "algebra", "calculus", "physics", "chemistry", "science", "statistics",
                   "problems", "formulas", "equations")):
        return ("Yes, with a small change: put worked examples step by step in the right column, the rule, formula "
                "or problem type beside them in the cue column ('when to use the chain rule'), and a short list "
                "of the steps and common mistakes in the bottom summary. Cover the right side and redo the "
                "examples from the cues to study.")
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
               "what do i write", "what to write", "what should i write", "what do i put", "what to put",
               "use", "using", "work for", "works for", "math", "maths", "science", "physics", "chemistry",
               "algebra", "calculus"]],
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
    {"id": "education.aspect.memory_palace",
     "any": ["memory palace", "memory palaces", "mind palace", "method of loci", "loci method", "memory journey"],
     "also": [["work", "works", "really", "how", "use", "using", "exam", "exams", "test", "tests", "study",
               "studying", "remember", "memorize", "memorise", "learn", "example", "set up", "build", "make",
               "worth", "effective"]],
     "not": ["sherlock", "tv show", "episode"],
     "answers": ["It really works for things in an order or a list, like dates, steps, bones or a speech: memory "
                 "champions rely on it. Pick a route you know cold, like the rooms of your home, and leave a vivid, "
                 "silly image of each item at a spot along the way, then walk the route in your head to pull them "
                 "back out. It does less for understanding ideas, so pair it with practice questions."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.read_before_lecture",
     "any": ["before or after the lecture", "before or after lecture", "before or after class",
             "before or after the class", "before the lecture", "after the lecture", "before lectures",
             "after lectures", "ahead of the lecture", "ahead of class", "pre read", "pre reading",
             "before class or after", "before the lecture or after"],
     "also": [["read", "reading", "readings", "textbook", "textbooks", "chapter", "chapters", "assigned reading",
               "the book"]],
     "answers": ["Both, in two passes. Before the lecture, spend ten minutes skimming the headings, figures and bold "
                 "terms so you know what to listen for and the lecture makes sense. Afterward, read closely, "
                 "focusing on the parts the professor stressed, and finish by answering the chapter questions or "
                 "explaining the main ideas in your notes."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.annotate",
     "any": ["annotat*"],
     "also": [_READING + ["poem", "poems", "story", "stories", "english", "class", "margins", "margin",
                          "literature", "play", "shakespeare"]],
     "not": ["image", "images", "photo", "photos", "pdf editor", "data", "dataset", "machine learning", "code",
             "screenshot*", "video", "videos", "map", "maps"],
     "answers": ["Keep a short code so it stays quick: underline key lines, box new words, star anything that hints "
                 "at a theme and put a question mark where you're confused. Next to each mark, write a few words on "
                 "why it matters, like 'foreshadowing' or 'he's lying', and add a one-line summary at the end of "
                 "each chapter. Sticky notes work if you can't write in the book."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.planner_or_app",
     "any": ["planner", "planners", "paper planner", "agenda book", "bullet journal", "homework app",
             "homework apps", "school planner", "student planner"],
     "also": [["app", "apps", "phone", "digital", "paper", "notebook", "google calendar", "calendar", "online",
               "which", "better", "or"],
              ["homework", "assignments", "school", "schoolwork", "classes", "deadlines", "due dates", "student",
               "college", "tests", "exams"]],
     "not": ["wedding planner", "party planner", "event planner", "meal planner", "financial planner", "trip planner",
             "work", "job", "meetings"],
     "answers": ["Use whichever you'll actually open every day. Paper is quick and writing tasks down helps you "
                 "remember them, while apps like myHomework, Google Calendar or Todoist send reminders and live on "
                 "your phone. Many students do best with both: due dates in an app with alerts, and a paper list of "
                 "tonight's tasks to tick off."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.homework_timing",
     "any": ["right after school", "straight after school", "after school or", "do homework after school",
             "do my homework after school", "do his homework after school", "do her homework after school",
             "when to do homework", "when to do my homework", "when should i do my homework",
             "best time to do homework", "best time to do my homework", "best time of day", "homework first",
             "do homework first", "after dinner or", "before dinner or", "in the morning or", "at night or",
             "or after a break"],
     "also": [["homework", "schoolwork", "assignments"]],
     "not": ["snack", "snacks", "activities", "club", "clubs", "sports", "job", "pick up", "pickup", "care",
             "daycare", "nanny", "babysit*"],
     "answers": ["Take a short break first, 20 to 30 minutes for a snack and some movement, then start before your "
                 "energy dips and before screens pull you in. Doing it at the same time each day turns it into a "
                 "habit, and starting with the hardest subject while you're freshest makes the rest go faster."],
     "ask": "",
     "weight": 0.15},
    {"id": "education.aspect.rewrite_notes",
     "any": ["rewrite my notes", "rewriting my notes", "rewrite notes", "rewriting notes", "recopy my notes",
             "copy my notes", "copying my notes", "type up my notes", "typing up my notes", "redo my notes",
             "rewrite them", "neaten my notes"],
     "also": [["class", "lecture", "lectures", "after", "worth", "should i", "does it help", "help", "study",
               "studying", "waste of time", "exam", "exams", "test"]],
     "answers": ["Only if you change them as you go. Copying word for word mostly practices neat handwriting, but "
                 "condensing a page into a few key points, turning facts into questions or a quick diagram, and "
                 "filling gaps from the textbook makes you think, which is what builds memory. Do it within a day "
                 "of class, then test yourself on the short version."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.video_lecture_notes",
     "any": ["video lecture", "video lectures", "recorded lecture", "recorded lectures", "online lecture",
             "online lectures", "lecture videos", "lecture video", "youtube videos", "youtube lectures",
             "zoom lecture", "zoom lectures", "watching videos", "videos for class", "pre recorded"],
     "also": [["notes", "note", "note taking", "notetaking", "take notes", "taking notes", "remember", "focus",
               "study", "learn", "learning", "retain"]],
     "not": ["make a video", "making videos", "record a lecture", "recording lectures", "teacher", "i teach"],
     "answers": ["Use the pause button the way you can't in class: watch a few minutes, pause, and write the main "
                 "point in your own words instead of transcribing. Note timestamps next to tricky parts so you can "
                 "jump back, play at 1.25x for easy stretches and normal speed for hard ones, and close other tabs. "
                 "At the end, write a three-line summary from memory."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.homework_triage",
     "any": ["which homework", "which assignment", "which assignments", "what to do first", "which to do first",
             "do first", "prioritize", "prioritise", "prioritizing", "prioritising", "all due", "everything is due",
             "all due tomorrow", "due at once", "due the same"],
     "also": [["homework", "assignment", "assignments", "schoolwork", "essays", "essay", "worksheets", "projects",
               "classes", "tests", "test", "exams"]],
     "not": ["chores", "work project*", "my boss", "at work", "job", "clients", "emails", "laundry"],
     "answers": ["List everything with its due date and how much it counts, then start with what's due first and "
                 "worth the most. Knock out one quick task first for momentum, give each item a time limit, and aim "
                 "for done rather than perfect on small assignments. If something truly can't fit, email the "
                 "teacher before the deadline; asking early often gets an extension."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.aspect.formula_sheet",
     "any": ["formula sheet", "formula sheets", "cheat sheet", "cheat sheets", "cheatsheet", "reference sheet",
             "crib sheet", "equation sheet", "note card", "index card", "one page of notes"],
     "also": [["formula", "formulas", "formulae", "equations", "equation", "math", "maths", "physics", "chemistry",
               "statistics", "calculus", "algebra", "exam", "exams", "test", "tests", "study", "studying"]],
     "not": ["keyboard", "excel", "shortcuts", "coding", "python", "spreadsheet", "cheat on", "cheating"],
     "answers": ["Yes, making one is great study even if you can't bring it in, because choosing what goes on it "
                 "forces you to sort the formulas. Group them by topic, write a one-line note on when to use each "
                 "and a tiny example, and add the mistakes you keep making. Then practice problems with the sheet, "
                 "and gradually without it."],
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
     "not": ["grocery", "groceries", "supermarket*", "shopping", "the store", "errand*", "to do list", "todo list", "password*", "birthday*", "names of people",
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
