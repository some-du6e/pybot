"""Glossary: learning apps, sites and classroom tools, and study, reading and note-taking methods.
School life, teaching methods and admissions live in education_school.py. Format in docs/glossary.md."""

LEARN = ["app", "apps", "website", "site", "online", "platform", "course", "courses", "class", "classes", "lesson",
         "lessons", "learn", "learning", "study", "studying", "student", "students", "school", "teacher", "kid",
         "kids", "child", "children", "son", "daughter", "practice", "homework"]

TERMS = [
    # ---- Learning platforms and apps ----
    {"term": "codecademy", "aka": ["code academy"],
     "def": "Codecademy is a website for learning to code through interactive lessons right in your browser, covering "
            "Python, JavaScript, HTML and CSS, SQL and more. The basic courses are free, and a paid Pro plan adds "
            "projects, quizzes and career paths."},
    {"term": "brilliant", "aka": ["brilliant org"], "sense": LEARN + ["math", "maths", "science", "puzzles", "logic"],
     "def": "Brilliant is an app and website that teaches math, science, logic and computer science through short "
            "interactive puzzles and visual problems instead of lectures. It has some free lessons and a paid "
            "subscription for the full library."},
    {"term": "memrise",
     "def": "Memrise is a language-learning app that teaches vocabulary and everyday phrases with spaced-repetition "
            "review and short videos of native speakers saying them. It has a free version and a paid Pro plan."},
    {"term": "busuu",
     "def": "Busuu is a language-learning app with short lessons in 14 languages, known for letting native speakers in "
            "its community correct your written and spoken exercises. It has a free tier and a paid Premium plan."},
    {"term": "pimsleur", "aka": ["pimsleur method"],
     "def": "Pimsleur is an audio language course of 30-minute daily lessons that get you speaking from day one by "
            "listening, repeating and recalling phrases at spaced intervals. It covers more than 50 languages and "
            "suits a commute or a walk."},
    {"term": "italki", "aka": ["i talki"],
     "def": "italki is an online marketplace where you book one-on-one video lessons with language teachers and "
            "tutors in more than 150 languages, often from about $10 an hour, and pick a tutor by price, reviews and "
            "schedule."},
    {"term": "duolingo abc",
     "def": "Duolingo ABC is a free learn-to-read app for children of about 3 to 6, with short phonics and sight-word "
            "lessons, games and stories, and no ads."},
    {"term": "photomath", "aka": ["photo math"],
     "def": "Photomath is a free app, now owned by Google, that solves a math problem when you point your phone's "
            "camera at it, printed or handwritten, and shows each step of the solution. It's best for checking your "
            "work and seeing where you went wrong."},
    {"term": "grammarly",
     "def": "Grammarly is a writing assistant that checks spelling, grammar, punctuation and clarity as you type in "
            "email, documents and your browser. The free version fixes errors, and Premium suggests rewrites, tone "
            "changes and word choices."},
    {"term": "google classroom",
     "def": "Google Classroom is a free tool where teachers post assignments, materials and announcements, students "
            "hand in work, and teachers grade it and leave feedback, all linked to Google Docs, Drive and Meet."},
    {"term": "kahoot", "aka": ["kahoots", "kahoot it"],
     "def": "Kahoot! is a game-based quiz platform: the teacher shows multiple-choice questions on a big screen and "
            "players answer on their phones or laptops, scoring points for speed and accuracy on a live leaderboard. "
            "The basic version is free."},
    {"term": "prodigy", "aka": ["prodigy math", "prodigy game"],
     "sense": LEARN + ["math", "maths", "game", "games", "play", "playing"],
     "def": "Prodigy is a free math game for grades 1 to 8 where kids battle monsters in a fantasy world by answering "
            "math questions matched to their level and school curriculum. A paid membership adds extra game items, "
            "not extra learning."},
    {"term": "ixl", "aka": ["ixl learning", "ixl math"],
     "def": "IXL is an online practice site for math, language arts, science, social studies and Spanish from pre-K "
            "to 12th grade, with questions that adapt to your level and an explanation every time you get one wrong. "
            "It's paid, though many schools provide accounts."},
    {"term": "brainpop", "aka": ["brain pop", "brainpop jr"],
     "def": "BrainPOP is an educational site of short animated videos, starring the characters Tim and Moby, that "
            "explain topics in science, math, history, English and more, followed by quizzes and games. Many schools "
            "subscribe."},
    {"term": "scratch", "aka": ["scratch coding", "scratch programming", "mit scratch"],
     "sense": ["code", "coding", "program", "programming", "kid", "kids", "child", "children", "son", "daughter",
               "mit", "game", "games", "animation", "animations", "computer", "computers", "website", "platform"],
     "def": "Scratch is a free coding language and website from MIT where kids of about 8 to 16 snap together "
            "colorful code blocks to make games, animations and stories, then share them online. ScratchJr is a "
            "simpler version for ages 5 to 7."},
    {"term": "scratchjr", "aka": ["scratch jr", "scratch junior"],
     "def": "ScratchJr is a free tablet app for children of about 5 to 7 that teaches coding with picture blocks: "
            "kids snap them together to make characters move, jump, talk and sing in their own stories and games."},
    {"term": "code org", "aka": ["code dot org", "hour of code"],
     "def": "Code.org is a nonprofit with free coding courses for students from kindergarten through high school, "
            "best known for its Hour of Code, short game-like tutorials with themes like Minecraft and Star Wars "
            "that teach programming basics."},
    {"term": "abcmouse", "aka": ["abc mouse", "abcmouse com"],
     "def": "ABCmouse is a paid learning app and website for kids of 2 to 8 with thousands of games, songs, books and "
            "puzzles in reading, math, science and art, arranged as a step-by-step learning path."},
    {"term": "epic", "aka": ["epic app", "epic books", "get epic", "epic reading app", "epic kids"],
     "sense": ["app", "apps", "kid", "kids", "child", "children", "son", "daughter", "library", "audiobooks",
               "classroom", "teacher", "teachers", "students", "subscription"],
     "def": "Epic is a digital library app for kids 12 and under, with tens of thousands of books, audiobooks and "
            "read-to-me titles. It's free for teachers to use in class, and families can subscribe for home."},
    {"term": "epic", "aka": ["epic poem", "epic poems", "epic poetry"],
     "def": "An epic is a long narrative poem about a hero's adventures and great deeds, often involving gods or "
            "fate, like Homer's Iliad and Odyssey or Beowulf. Today 'epic' also describes any grand, sweeping "
            "story."},
    {"term": "ted ed", "aka": ["teded", "ted ed lessons"],
     "def": "TED-Ed is TED's education channel, with free animated video lessons of about five minutes on science, "
            "history, literature, psychology and riddles, plus tools that let teachers build a lesson around any "
            "video."},
    {"term": "crash course", "aka": ["crashcourse", "crash course videos"],
     "sense": ["youtube", "channel", "videos", "video", "study", "studying", "learn", "learning", "history",
               "biology", "chemistry", "science", "psychology", "economics", "school", "student", "students",
               "exam", "exams", "test", "review"],
     "def": "Crash Course is a free YouTube channel, started by John and Hank Green in 2012, with fast, lively "
            "10 to 15-minute videos on world history, biology, chemistry, psychology, economics and more. It's a "
            "favorite for exam review."},
    {"term": "linkedin learning", "aka": ["lynda", "lynda com"],
     "def": "LinkedIn Learning (formerly Lynda.com) is a subscription library of video courses on business, "
            "software, creative and tech skills taught by industry experts, with certificates you can add to your "
            "LinkedIn profile. Many public libraries give free access."},
    {"term": "masterclass",
     "def": "MasterClass is a subscription site of polished video classes taught by famous experts, like Gordon "
            "Ramsay on cooking, Serena Williams on tennis and Martin Scorsese on filmmaking. It's more inspiration "
            "and insight than step-by-step training."},
    {"term": "udacity",
     "def": "Udacity is an online learning platform for tech careers, best known for its paid Nanodegree programs in "
            "programming, data science, AI and cloud computing, built with companies like Google and Amazon."},
    {"term": "freecodecamp", "aka": ["free code camp"],
     "def": "freeCodeCamp is a free nonprofit coding curriculum you work through in your browser, from HTML and CSS "
            "to JavaScript, Python and data analysis, with hands-on projects and free certifications, plus a big "
            "YouTube channel of full-length courses."},
    {"term": "cs50", "aka": ["cs 50", "harvard cs50"],
     "def": "CS50 is Harvard's introduction to computer science, taught by David Malan and free online through edX "
            "and YouTube. It starts with Scratch and moves through C, Python, SQL and web programming, with "
            "problem sets and a final project."},
    {"term": "odin project", "aka": ["the odin project"],
     "def": "The Odin Project is a free, open-source web development curriculum that takes you from HTML and CSS "
            "through JavaScript to full-stack Ruby on Rails or Node.js, by building real projects and a portfolio."},
    {"term": "outschool",
     "def": "Outschool is an online marketplace of small live video classes for kids of 3 to 18, taught by "
            "independent teachers on everything from math, reading and coding to Minecraft, art and Harry Potter. "
            "You pay per class or per course."},
    {"term": "chegg",
     "def": "Chegg is a paid study service with textbook solutions, step-by-step homework help, expert Q&A and "
            "textbook rentals. It's most useful for checking your own work, since copying answers can break school "
            "honesty rules."},
    {"term": "brainly",
     "def": "Brainly is a homework-help community where students post questions in math, science, English and other "
            "subjects and other students or experts answer them. Answers vary in quality, so check the working."},
    {"term": "wolfram alpha", "aka": ["wolframalpha", "wolfram"],
     "def": "Wolfram Alpha is a computational knowledge engine that answers math, science and data questions "
            "directly: it solves equations, plots graphs and converts units. Step-by-step solutions need the paid "
            "Pro plan."},
    {"term": "desmos", "aka": ["desmos calculator", "desmos graphing calculator"],
     "def": "Desmos is a free online graphing calculator where you type an equation and instantly see its graph, with "
            "sliders to explore how changing a number changes the curve. It's built into many digital tests, "
            "including the SAT."},
    {"term": "khan academy kids",
     "def": "Khan Academy Kids is a free app for children of 2 to 8 with games, books and videos covering early "
            "reading, writing, math and social-emotional skills, with no ads or subscriptions."},
    {"term": "pbs kids", "aka": ["pbs kids games"],
     "def": "PBS Kids is the free children's channel and app from US public television, with shows like Daniel "
            "Tiger's Neighborhood, Wild Kratts and Odd Squad, plus hundreds of free learning games on its website "
            "and apps."},
    {"term": "starfall", "aka": ["starfall com"],
     "def": "Starfall is an early-learning website and app for pre-K to 3rd grade, best known for phonics games and "
            "stories that teach kids to read. Part of it is free, with a low-cost membership for the rest."},
    {"term": "hooked on phonics",
     "def": "Hooked on Phonics is a learn-to-read program and app for children of about 3 to 8 that teaches letter "
            "sounds step by step with short lessons, songs and matching storybooks."},
    {"term": "bbc bitesize", "aka": ["bitesize"],
     "def": "BBC Bitesize is the BBC's free study website for UK students from primary school to GCSE and beyond, "
            "with short videos, guides and quizzes for every subject. It's especially popular for GCSE revision."},
    {"term": "sparknotes", "aka": ["spark notes"],
     "def": "SparkNotes is a free study-guide site with chapter-by-chapter summaries and analysis of novels, plays "
            "and poems, plus guides for subjects like history and biology. It's best for review after reading the "
            "book, not instead of it."},
    {"term": "cliffsnotes", "aka": ["cliffs notes", "cliff notes", "cliffnotes"],
     "def": "CliffsNotes are study guides, in print and online, that summarize and explain literature, from "
            "Shakespeare to modern novels, along with test prep and subject guides. The name has become shorthand for "
            "any quick summary."},
    {"term": "nearpod",
     "def": "Nearpod is an interactive lesson tool where the teacher sends slides, polls, quizzes, drawing tasks and "
            "videos to every student's device in real time, or assigns them to work through at their own pace."},
    {"term": "padlet",
     "def": "Padlet is an online bulletin board where a class can post notes, pictures, links and videos on a shared "
            "wall, used for brainstorming, exit tickets and group projects."},
    {"term": "seesaw", "aka": ["seesaw app"],
     "sense": ["app", "class", "classroom", "teacher", "teachers", "school", "students", "portfolio", "portfolios",
               "parents", "kindergarten", "elementary"],
     "def": "Seesaw is a learning app used mostly in elementary schools, where students post photos, drawings, videos "
            "and voice recordings of their work to a digital portfolio that the teacher comments on and parents can "
            "see."},
    {"term": "classdojo", "aka": ["class dojo"],
     "def": "ClassDojo is a free classroom app where teachers give points for behaviors like teamwork and kindness, "
            "share photos and updates with families, and message parents directly."},
    {"term": "turnitin",
     "def": "Turnitin is a plagiarism checker schools use: it compares a submitted paper with billions of web pages, "
            "published works and past student papers and gives a similarity report highlighting matching text."},
    {"term": "zotero",
     "def": "Zotero is a free tool that saves and organizes your research sources and creates citations and "
            "bibliographies in MLA, APA, Chicago and thousands of other styles, right inside Word or Google Docs."},
    {"term": "easybib", "aka": ["easy bib"],
     "def": "EasyBib is a citation generator: paste a website, book title or ISBN and it formats the citation in MLA, "
            "APA or Chicago style. The basic version is free, though it's worth checking each entry."},

    # ---- Study and memory methods ----
    {"term": "leitner system", "aka": ["leitner box", "leitner method", "leitner boxes"],
     "def": "The Leitner system is a flashcard method with several boxes: cards you get right move up a box and come "
            "back less often, and cards you miss go back to box one for daily review, so your time goes to what you "
            "don't know yet."},
    {"term": "pq4r", "aka": ["pq4r method", "pq4r technique"],
     "def": "PQ4R is a six-step reading method: Preview the chapter, turn headings into Questions, Read to answer "
            "them, Reflect by linking it to what you already know, Recite the main points aloud, and Review it all at "
            "the end."},
    {"term": "sq4r", "aka": ["sq4r method"],
     "def": "SQ4R is a study-reading method: Survey the chapter, write Questions from the headings, Read to answer "
            "them, Recite the answers, Relate them to what you know, and Review. It adds the 'relate' step to "
            "SQ3R."},
    {"term": "smart", "sense": ["goal", "goals", "objective", "objectives", "acronym", "stand", "target", "targets"],
     "def": "SMART is a checklist for setting goals: Specific, Measurable, Achievable, Relevant and Time-bound. So "
            "'get better at math' becomes 'raise my math grade from a C to a B by the end of term with 20 practice "
            "problems a week.'"},
    {"term": "dual coding", "aka": ["dual coding theory"],
     "def": "Dual coding means pairing words with visuals when you study, like diagrams, timelines, comic strips or "
            "labeled sketches, so an idea is stored two ways and is easier to recall."},
    {"term": "blurting", "aka": ["blurting method", "blurting technique"],
     "def": "Blurting is a revision method: read a topic, close your notes and write down everything you remember as "
            "fast as you can, then check your notes and fill in what you missed in a different color. The gaps show "
            "what to study next."},
    {"term": "forgetting curve", "aka": ["ebbinghaus forgetting curve", "the forgetting curve"],
     "def": "The forgetting curve, found by Hermann Ebbinghaus in the 1880s, shows that we forget much of what we "
            "learn within a day or two unless we review it. Each spaced review flattens the curve, which is why "
            "spaced repetition works."},
    {"term": "spacing effect", "aka": ["spaced practice", "distributed practice"],
     "def": "The spacing effect is the finding that we remember far more when study is spread over several sessions, "
            "like 30 minutes on three different days, than when the same time is crammed into one sitting."},
    {"term": "testing effect", "aka": ["retrieval effect"],
     "def": "The testing effect is the finding that quizzing yourself, with flashcards, practice questions or past "
            "papers, makes memories stronger than rereading the same material for the same amount of time."},
    {"term": "kwl chart", "aka": ["kwl", "k w l chart", "kwl charts"],
     "def": "A KWL chart is a three-column organizer: what I Know, what I Want to know and what I Learned. Students "
            "fill in the first two before a topic and the last one after, which connects new learning to what they "
            "already knew."},
    {"term": "graphic organizer", "aka": ["graphic organizers", "graphic organiser"],
     "def": "A graphic organizer is a visual chart that lays out ideas and how they connect, like a Venn diagram for "
            "comparing, a timeline for events, a flowchart for steps or a story map for a plot."},
    {"term": "study guide", "aka": ["study guides"],
     "def": "A study guide is a condensed summary of what a test will cover, with key terms, formulas, main ideas and "
            "practice questions. Making your own is good review in itself."},
    {"term": "time blocking", "aka": ["time block", "time boxing", "timeboxing"],
     "def": "Time blocking means planning your day as blocks on a calendar, each for one task, like 4 to 5 pm for "
            "math homework and 5 to 5:30 for reading, instead of working from an open-ended to-do list."},
    {"term": "eisenhower matrix", "aka": ["eisenhower box", "eisenhower method", "urgent important matrix"],
     "def": "The Eisenhower matrix sorts tasks into four boxes by urgency and importance: do urgent, important tasks "
            "now, schedule important ones that aren't urgent, hand off urgent but unimportant ones, and drop the "
            "rest."},
    {"term": "pareto principle", "aka": ["80 20 rule", "the 80 20 rule", "80 20 principle"],
     "def": "The Pareto principle, or 80/20 rule, says that roughly 80% of results come from 20% of the causes. In "
            "studying, that means finding the few topics and question types that come up most and mastering those "
            "first."},

    # ---- Reading and note-taking ----
    {"term": "outline method", "aka": ["outlining method", "outline notes", "outline note taking"],
     "def": "The outline method organizes notes in a hierarchy: main topics at the left margin, with supporting "
            "points and details indented underneath using bullets or numbers. It suits lectures that follow a clear "
            "structure."},
    {"term": "charting method", "aka": ["chart method"],
     "def": "The charting method of note-taking uses a table with a column for each category, like date, event, "
            "people and importance, and fills in a row for each item, which makes it easy to compare facts."},
    {"term": "mapping method", "aka": ["mapping note taking"],
     "def": "The mapping method of note-taking puts the main topic in the middle of the page and branches subtopics "
            "and details off it, like a mind map, so you can see how ideas connect."},
    {"term": "sentence method", "aka": ["sentence note taking"],
     "def": "The sentence method of note-taking writes each new fact or idea on its own numbered line as the lecture "
            "goes, which keeps up with fast or unstructured talks; you organize the notes afterward."},
    {"term": "annotation", "aka": ["annotate", "annotating", "annotations", "annotating a book", "annotating a text"],
     "def": "Annotating a text means marking it up as you read: underlining key ideas, circling unfamiliar words and "
            "writing short questions, reactions and summaries in the margins, so you think while you read and can "
            "find the main points later."},
    {"term": "close reading",
     "def": "Close reading means reading a short passage slowly and more than once, paying attention to word choice, "
            "details and structure, to work out what it means and how the author creates that effect."},
    {"term": "skimming", "aka": ["skimming and scanning", "skim reading"],
     "sense": ["read", "reading", "text", "texts", "book", "books", "article", "chapter", "chapters", "textbook",
               "scanning", "page", "pages", "words", "study", "studying"],
     "def": "Skimming is reading fast for the main idea, through the title, headings, first sentences and bold words. "
            "Scanning is searching a text for one specific detail, like a date or a name."},
    {"term": "speed reading",
     "def": "Speed reading covers techniques for reading faster, like previewing headings, pacing your eyes with a "
            "finger or pen and cutting down on rereading. Most adults read 200 to 300 words a minute, and going much "
            "faster usually costs understanding."},
    {"term": "phonics",
     "def": "Phonics teaches reading by linking letters and letter groups to their sounds, like 'sh' or 'ck', so "
            "children can sound out new words, c-a-t to cat. It's the core of how most kids learn to read."},
    {"term": "sight words", "aka": ["sight word", "high frequency words"],
     "def": "Sight words are common words, like the, said, was and you, that children learn to recognize instantly, "
            "since many don't follow regular phonics rules. The Dolch and Fry lists are the standard sets."},
    {"term": "lexile", "aka": ["lexile level", "lexile score", "lexile measure"],
     "def": "A Lexile measure is a number that rates reading level, from below 200L for beginning readers to above "
            "1600L for advanced texts, so readers can be matched with books of the right difficulty."},
]
