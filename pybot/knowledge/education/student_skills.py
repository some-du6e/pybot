"""Student life and skills the study and school files didn't cover: studying as a visual, auditory or
hands-on learner, finding the main idea, a child starting middle or high school,
making friends at school, staying organized, packing for a field trip, learning apps for teens, keeping
up with online classes, debate teams, spelling bees, why there's a summer break, the best age to learn a
language, going back to school as an adult, a teacher you clash with, learning over a short school
break, learning art history or graphic design online, a child who struggles with reading, dorms or off
campus, and becoming a better writer."""

from .words import HOWTO, MY_KID, TEACHER

_PARENT = MY_KID + ["parent", "parents", "mom", "dad", "mother", "father"]
_SCHOOLISH = ["school", "class", "classes", "classmates", "teacher", "professor", "college", "university",
              "high school", "middle school", "campus", "course", "seminar", "lecture"]


def _by_kid(kid, me):
    def answer(turn, ctx):
        return kid if any(turn.has(w) for w in _PARENT) else me
    return answer


_AGE_KIDS = ("Earlier is better for accent: children who start before about age 10 most often end up sounding "
             "native, and babies can learn two languages at once without getting confused. But it's never too "
             "late, since teens and adults learn grammar and vocabulary faster at first, so start whenever you "
             "can practice regularly.")
_AGE_ADULT = ("No, it's never too late: adults often learn grammar and vocabulary faster than children at first, "
              "and plenty of people reach fluency starting in their 40s, 50s or later. You may keep a slight accent, "
              "which matters far less than steady practice: 15 to 30 minutes a day, plus shows, music and "
              "conversation, adds up quickly.")


def _language_age(turn, ctx):
    """A "too old / too late" ask about the user gets the verdict first; "the best age" for a child keeps the
    earlier-is-better answer."""
    if any(turn.has(w) for w in ("too old", "too late", "at my age", "as an adult", "as an older")):
        return _AGE_ADULT
    return _AGE_KIDS


_STYLE_VISUAL = ("Turn notes into pictures: mind maps, diagrams, timelines, flowcharts and color-coded notes, and "
                 "watch a short video like Khan Academy or Crash Course before you read. Everyone remembers more with "
                 "words plus pictures, but still test yourself with flashcards or practice questions, since that's "
                 "what makes it stick.")
_STYLE_AUDIO = ("Read your notes aloud, explain each topic to a friend or record yourself and play it back, join a "
                "study group and use podcasts or lecture recordings. Pair it with practice questions, since testing "
                "yourself works for every kind of learner.")
_STYLE_HANDS = ("Learn by doing: sort flashcards into piles by hand, build models, act out processes, write practice "
                "problems on a whiteboard and walk while you recite. Short movement breaks every 25 minutes help you "
                "refocus, and doing practice problems beats rereading for everyone.")


def _style(turn, ctx):
    if any(turn.has(w) for w in ("auditory", "audio learner", "listening learner", "learn by listening",
                                 "learn better by listening", "aural")):
        return _STYLE_AUDIO
    if any(turn.has(w) for w in ("kinesthetic", "hands on learner", "learn by doing", "tactile", "hands on")):
        return _STYLE_HANDS
    return _STYLE_VISUAL


_CONFLICT_ME = ("Ask to talk with the teacher after class, calmly and privately: say what's been hard and ask what "
                "they'd like to see from you, since many clashes are misunderstandings. Keep doing your best work and "
                "stay respectful in class. If it still feels unfair, like grades that don't match the rubric, talk "
                "to your school counselor or a parent and bring examples.")
_CONFLICT_KID = ("Start with a calm meeting or email with the teacher to hear their side and share what your child is "
                 "experiencing, with specific examples. Agree on one or two steps and check back in a couple of "
                 "weeks; if nothing changes or it's serious, bring in the counselor or principal.")

ENTRIES = [
    {"id": "education.study.learning_style",
     "any": ["visual learner", "visual learning", "auditory learner", "kinesthetic learner", "hands on learner",
             "learn visually", "learn better visually", "learn by doing", "learn by listening", "tactile learner",
             "audio learner", "visual person", "learn best by seeing"],
     "also": [HOWTO + ["study", "studying", "learn", "notes", "remember", "school", "exam", "test"]],
     "not": ["what is a", "what are", "what does", "types of", "kinds of"],
     "answers": [_style],
     "ask": "What subject are you studying?"},
    {"id": "education.reading.main_idea",
     "any": ["main idea", "main ideas", "central idea", "main point of a", "theme of a story", "theme of the story",
             "theme of a book", "theme of the book", "find the theme", "identify the theme"],
     "also": [["find", "finding", "figure out", "identify", "identifying", "determine", "how", "what is", "tips",
               "help", "trouble", "struggle", "struggling"]],
     "answers": ["Ask yourself 'What is this mostly about?' and answer in one sentence. Check the title, the first and "
                 "last paragraphs and the sentence the details keep pointing back to; the main idea is the big point "
                 "all the details support, not one interesting fact. For a story's theme, ask what lesson the main "
                 "character learns."],
     "ask": "What are you reading?"},
    {"id": "education.parents.new_school_level",
     "any": ["starting middle school", "start middle school", "starts middle school", "going to middle school",
             "starting high school", "start high school", "starts high school", "going to high school",
             "middle school next year", "high school next year", "into middle school", "into high school",
             "transition to middle school", "transition to high school", "first day of high school",
             "first day of middle school", "first week of high school", "first week of middle school",
             "nervous about high school", "nervous about middle school", "scared of high school",
             "scared of middle school", "worried about high school", "worried about middle school",
             "anxious about high school", "anxious about middle school", "freshman year of high school",
             "new to high school", "new to middle school"],
     "also": [_PARENT],
     "not": TEACHER + ["what to wear", "outfit", "clothes"],
     "answers": ["Practice the new routine before school starts: walk the building or bus route, try a locker "
                 "combination and read the schedule together. Expect a bumpy first month with more teachers and "
                 "homework, so set up a planner and a regular homework time, check the school portal together each "
                 "week, and encourage one club or sport, the fastest way to make friends."],
     "ask": "How is your child feeling about it?"},
    {"id": "education.student.make_friends",
     "any": ["make friends", "making friends", "find friends", "meet people", "fit in", "lonely", "no friends",
             "do not have any friends", "have no friends", "do not have friends", "make new friends"],
     "also": [["school", "new school", "class", "classes", "college", "university", "campus", "classmates",
               "middle school", "high school", "dorm", "freshman", "semester"]],
     "not": _PARENT + ["kids", "child", "toddler", "son", "daughter", "work", "coworker*"],
     "answers": ["Join one club, team or activity right away, since seeing the same people every week is how "
                 "friendships form. Say hi to the people you sit near, ask about a class or a show you both like, "
                 "and suggest something small like eating lunch together or studying for a test. It usually takes a "
                 "few weeks, so keep showing up."],
     "ask": "What are you into outside class?"},
    {"id": "education.study.organized",
     "any": ["stay organized", "staying organized", "get organized", "getting organized", "be more organized",
             "more organized", "organization skills", "organizational skills", "keep organized", "disorganized",
             "unorganized", "stay on top of", "keep track of everything"],
     "also": [["school year", "semester", "school", "schoolwork", "classes", "college", "student", "binder",
               "planner", "assignments", "deadlines", "studies", "studying"]],
     "not": ["homework", "my desk at work", "my job", "my office", "closet", "kitchen", "garage", "house",
             "my room", "backpack", "locker", "binder", "binders"],
     "answers": ["Use one planner or app for everything: write each assignment and test down the day you hear about "
                 "it and check it every evening. Give each class its own color-coded folder or notebook, clean out "
                 "your bag every Friday, and spend ten minutes on Sunday looking at the week ahead, which stops most "
                 "surprises."],
     "ask": "Do you prefer paper or apps?"},
    {"id": "education.school.field_trip_pack",
     "any": ["field trip", "field trips", "school trip", "class trip"],
     "also": [["bring", "pack", "packing", "wear", "need", "lunch", "what to take", "take with", "send with"]],
     "not": ["fundrais*", "raise money", "chaperon*", "permission slip"],
     "answers": ["Pack a labeled lunch in a throwaway bag (there's often no fridge), a refillable water bottle, a "
                 "light jacket or rain layer, comfortable closed-toe shoes and any medicine, handed to the teacher. "
                 "Leave valuables at home, bring a little cash only if the slip says so, and check for a dress code "
                 "like the school T-shirt."],
     "ask": ""},
    {"id": "education.school.first_day_pack",
     "any": ["backpack", "back pack", "school bag", "bookbag", "book bag"],
     "also": [["pack", "packing", "put in", "bring", "need", "what to", "should go in", "goes in"],
              ["first day", "first day of school", "school starts", "start of school", "back to school",
               "kindergarten", "preschool"]],
     "not": ["best backpack", "which backpack", "buy", "brand*", "organize", "organizing", "heavy", "weight",
             "hiking", "travel", "camping"],
     "answers": ["Most kids need a labeled backpack with a folder for papers going home, a lunch box and water "
                 "bottle, a snack, whatever is on the class supply list, and a change of clothes for younger kids. "
                 "Put their name on everything, tuck in a family photo or a short note for a nervous child, and "
                 "leave toys at home."],
     "ask": "What grade are they starting?"},
    {"id": "education.apps.teens",
     "any": ["educational app*", "learning app*", "educational website*", "learning website*", "apps", "websites",
             "study apps", "app for studying", "apps for studying"],
     "also": [["teen", "teens", "teenager", "teenagers", "high schooler", "high schoolers", "middle schooler",
               "13 year old", "14 year old", "15 year old", "16 year old", "17 year old", "my teen", "my teenager"],
              ["educational", "learning", "learn", "study", "studying", "school", "homework"]],
     "not": ["screen time", "social media", "too much time", "addicted", "monitor", "parental controls", "dating"],
     "answers": ["Good learning apps for teens are Khan Academy (free, every school subject plus SAT prep), Duolingo "
                 "for languages, Quizlet or Anki for studying, Brilliant for math and logic puzzles, Photomath for "
                 "checking math steps, and Coursera or edX for free college courses in things they love. Libby gets "
                 "them free e-books and audiobooks from the library."],
     "ask": "What subjects are they into?"},
    {"id": "education.online.flexible",
     "any": ["flexible", "flexibility", "self paced", "own pace", "busy schedule", "busy mom", "busy parent",
             "working parent", "working mom", "full time job", "around my schedule", "fit around", "on my own time",
             "in my spare time", "little time", "not much time", "busy adults", "working adults"],
     "also": [["online class*", "online course*", "classes online", "courses online", "online learning",
               "learn online", "online degree", "online program*", "learning platform*", "platform", "platforms"]],
     "not": ["teach an online", "teaching online", "my students", "create an online", "sell"],
     "answers": ["For a busy schedule, self-paced platforms work best: Coursera and edX let you audit university "
                 "courses free and pause anytime, LinkedIn Learning (often free through your library) has short "
                 "videos on work skills, and Udemy courses are cheap and yours to keep. For a full degree, look at "
                 "online programs built for working adults, like Western Governors University or Southern New "
                 "Hampshire University."],
     "ask": "What would you like to study?"},
    {"id": "education.study.online_classes",
     "any": ["online class*", "online course*", "online school", "online college", "online degree", "virtual class*",
             "remote learning", "distance learning", "zoom class*", "online classroom"],
     "also": [["keep up", "keeping up", "falling behind", "fall behind", "behind", "motivated", "motivation",
               "focus", "focused", "stay on track", "procrastinat*", "succeed", "struggling", "manage", "managing",
               "discipline", "self paced"]],
     "not": ["which platform", "best platform", "where can i", "free online", "teach an online", "teaching online",
             "create an online", "sell", "my students"],
     "answers": ["Treat it like an in-person class: block fixed times in your calendar for each course, log in daily "
                 "for announcements and due dates, and work somewhere other than your bed with your phone in another "
                 "room. Break each week into small tasks, find a study buddy, and email the instructor early if you "
                 "fall behind, since online teachers are often flexible when you ask."],
     "ask": "How many classes are you taking?"},
    {"id": "education.student.debate",
     "any": ["debate team", "debate club", "speech and debate", "debate tournament*", "competitive debate",
             "join debate", "joining debate", "debate class"],
     "answers": ["Debate teams meet a few afternoons a week to research topics, write arguments and rebuttals and "
                 "practice speeches, then compete at weekend tournaments against other schools. Common formats are "
                 "policy, Lincoln-Douglas (one on one, about values) and public forum (pairs, current events). It "
                 "builds confidence, research skills and quick thinking, and colleges like it."],
     "ask": ""},
    {"id": "education.student.spelling_bee",
     "any": ["spelling bee", "spelling bees", "spelling competition", "spelling contest"],
     "also": [HOWTO + ["prepare", "preparing", "practice", "study", "studying", "win", "get ready", "train"]],
     "answers": ["Start with your school's official word list (Scripps publishes one for school bees), and practice a "
                 "little every day by saying, writing and spelling words aloud. Learn common roots and patterns, like "
                 "Greek 'ph' and Latin '-tion', and during the bee always ask for the definition, language of origin "
                 "and a sentence before you spell."],
     "ask": "When is the bee?"},
    {"id": "education.school.summer_break_why",
     "any": ["summer vacation", "summer break", "summers off", "summer off", "summer holiday", "summer holidays"],
     "also": [["why", "reason", "how did", "history", "origin", "start", "started", "begin"]],
     "not": ["what should", "what can", "ideas", "activities", "camp", "my kids", "my son", "my daughter", "plan",
             "planning", "when does", "when do", "start date"],
     "answers": ["The long US summer break took shape in the late 1800s: city schools had run almost all year, but "
                 "unair-conditioned classrooms were sweltering, wealthier families left town in summer, and reformers "
                 "thought kids needed rest, so districts settled on a shared calendar with summers off. The farm "
                 "story is mostly a myth, since farms needed kids most at spring planting and fall harvest."],
     "ask": ""},
    {"id": "education.languages.best_age",
     "any": ["best age", "what age", "how early", "too old", "too late", "young age", "early age", "how old",
             "right age", "ideal age"],
     "also": [["language", "languages", "second language", "bilingual", "spanish", "french", "foreign language",
               "mandarin", "chinese", "german", "japanese"],
              ["learn", "learning", "start", "begin", "teach", "introduce", "speak", "pick up"]],
     "answers": [_language_age],
     "ask": ""},
    {"id": "education.student.adult_learner",
     "any": ["back to school", "going back to school", "go back to school", "return to school", "returning to school",
             "adult student", "adult learner", "mature student", "older student", "back to college",
             "go back to college", "going back to college", "finish my degree", "finishing my degree",
             "returning student", "college as an adult"],
     "also": [["adult", "as an adult", "at 30", "at 35", "at 40", "at 45", "at 50", "in my 30s", "in my 40s",
               "in my 50s", "years", "decade", "decades", "older", "mature", "while working", "full time job",
               "too old", "career change", "after having kids", "since high school", "returning student",
               "i am 30", "i am 35", "i am 40", "i am 45", "i am 50", "i am 55", "i am in my"]],
     "not": _PARENT + ["shopping", "supplies", "back to school night", "back to school sale", "outfit*", "clothes",
                       "kids are going back", "kids go back"],
     "answers": ["Start with one or two classes to rebuild study habits, and ask what your past credits, work "
                 "experience or tests like CLEP can count for. Ask your employer about tuition help, fill out the "
                 "FAFSA (there's no age limit), and look at online or evening programs built for working adults. "
                 "Book study time like appointments, and use tutoring and the writing center early."],
     "ask": "What are you planning to study?"},
    {"id": "education.student.teacher_conflict",
     "any": ["my teacher", "a teacher", "the teacher", "my professor", "a professor", "teacher", "professor"],
     "also": [["do not get along", "does not like me", "hates me", "unfair", "mean to me", "picks on me", "is rude",
               "is so mean", "is mean", "mean to her", "mean to him", "really mean", "so mean", "conflict with",
               "problem with my", "problem with the", "problems with my",
               "issue with my", "issues with my", "not getting along", "yelled at me",
               "too strict", "singles me out", "embarrassed me", "does not like my", "does not like him",
               "does not like her", "picks on him", "picks on her", "is unfair"],
              ["what should i do", "what do i do", "what can i do", "how do i", "how should i", "how can i", "help",
               "advice", "handle", "deal with", "talk to", "should i", "do not know what to do"]],
     "not": TEACHER + ["coworker*", "my boss"],
     "answers": [_by_kid(_CONFLICT_KID, _CONFLICT_ME)],
     "ask": ""},
    {"id": "education.parents.break_learning",
     "any": ["spring break", "winter break", "holiday break", "mid term break", "half term", "fall break",
             "christmas break", "easter break"],
     "also": [["learn", "learning", "educational", "academic", "reading", "skills", "math", "keep learning",
               "brain", "school"],
              ["kid", "kids", "child", "children", "son", "daughter", "my students", "students"] + MY_KID],
     "not": ["travel", "trip", "vacation", "where to go", "flights", "beach"],
     "answers": ["Keep it light: 20 minutes of reading a day, a few rounds of a math game like Prodigy, and one "
                 "hands-on outing, like a museum, a library program, a nature walk or cooking together where they "
                 "measure and read the steps. Breaks are short, so fun, low-pressure learning beats worksheets."],
     "ask": "How old are your kids?"},
    {"id": "education.resources.design",
     "any": ["graphic design", "illustration", "digital art", "ui design", "ux design", "web design", "logo design",
             "adobe illustrator", "photoshop", "figma"],
     "also": [["learn", "learning", "course", "courses", "class", "classes", "platform", "platforms", "website",
               "websites", "resources", "online", "teach myself", "tutorials", "get started", "start"],
              ["where", "what", "best", "good", "recommend*", "suggest*", "how", "any", "which"]],
     "not": ["major", "degree", "college", "career", "job", "jobs", "hire", "hiring", "freelance", "price",
             "logo for my", "for my business", "skillshare", "domestika", "udemy", "coursera", "masterclass",
             "linkedin learning"],
     "answers": ["For graphic design, Skillshare and Domestika have project-based classes from working designers, "
                 "Coursera has CalArts' Graphic Design Specialization (free to audit), and YouTube channels like "
                 "The Futur and Satori Graphics teach a lot for free. Start with Canva or the free Figma, then learn "
                 "Adobe Illustrator and Photoshop, and build a portfolio of real projects as you go."],
     "ask": "What kind of design do you want to do?"},
    {"id": "education.parents.reading_struggles",
     "any": ["struggling with reading", "struggles with reading", "struggling to read", "struggles to read",
             "trouble reading", "trouble with reading", "behind in reading", "below grade level in reading",
             "reading below grade level", "hard time reading", "reading problems", "difficulty reading",
             "slow reader", "struggling reader", "reading difficulties", "not reading at grade level"],
     "also": [_PARENT + ["kid", "kids", "child", "son", "daughter", "student", "students", "grader", "graders",
                         "first grader", "second grader", "third grader", "kindergartener", "kindergartner",
                         "preschooler", "little one"]],
     "not": ["i am struggling", "i have trouble reading", "eyes", "glasses", "vision", "music", "sheet music",
             "map", "maps"],
     "answers": ["Read together every day for 15 to 20 minutes with books a little below their level so it feels "
                 "easy, taking turns page by page. Ask the teacher which skill is the problem, sounding out words, "
                 "fluency or understanding, and what reading help the school offers; if they're well behind or mix "
                 "up letters a lot, ask about a dyslexia screening. Audiobooks and graphic novels keep the love of "
                 "stories alive."],
     "ask": "How old is your child?"},
    {"id": "education.college.housing",
     "any": ["on campus", "off campus", "dorm or apartment", "dorms or an apartment", "dorm or an apartment",
             "live in the dorms", "living in the dorms", "college housing", "student housing", "live in a dorm",
             "living in a dorm"],
     "also": [["or", "vs", "versus", "better", "should i", "decide", "deciding", "pros and cons", "which",
               "worth it", "cheaper"]],
     "not": ["parking", "job", "jobs", "work study", "dining hall", "meal plan", "safety", "crime"],
     "answers": ["Living on campus is usually best for freshman year: you're close to classes, meals are included and "
                 "it's the easiest way to make friends, though it costs more and you share a room. Off campus gives "
                 "you more space, privacy and often cheaper rent with roommates, but adds bills, a lease and a "
                 "commute. Many students do a year or two in the dorms, then move off campus."],
     "ask": "Is this your first year?"},
    {"id": "education.write.better_writer",
     "any": ["writing skills", "improve my writing", "better writer", "write better", "writing better",
             "improve my essays", "improve my essay writing", "become a better writer", "my writing is bad",
             "writing is weak"],
     "not": ["handwriting", "cursive", "resume", "cover letter", "emails at work", "business writing", "novel",
             "fiction", "poetry", "songwriting", "screenplay"],
     "answers": ["Read a lot of good writing in the style you want, and write a little every day, even a journal "
                 "entry. When you revise, cut extra words, use active verbs and keep one idea per paragraph, then "
                 "read it aloud to catch clunky sentences. Feedback speeds things up most: a teacher, your school's "
                 "writing center or a tool like Grammarly shows the mistakes you repeat."],
     "ask": "What kind of writing is it for?"},
    {"id": "education.resources.art_history",
     "any": ["art history", "history of art"],
     "also": [["online", "resources", "resource", "websites", "website", "site", "sites", "courses", "course",
               "recommend*", "suggest*", "books", "book", "podcast*", "videos", "youtube", "apps", "where", "ways"],
              ["learn", "learning", "study", "studying", "teach myself", "understand", "get into", "know more",
               "interested in", "curious about", "into"]],
     "not": ["major", "career", "job", "jobs"],
     "answers": ["Smarthistory (free, used by Khan Academy) is the best place to start, with short videos and essays "
                 "from cave art to contemporary. Add the Met's Heilbrunn Timeline of Art History, Google Arts & "
                 "Culture for close-up views of museum collections, and free courses from MoMA on Coursera. E.H. "
                 "Gombrich's 'The Story of Art' is the classic book."],
     "ask": "Is there a period or style you love?"},
]
