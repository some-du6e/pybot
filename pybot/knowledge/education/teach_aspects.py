"""Teaching methods asked from a new angle, plus two learner asks that fit beside them.

The glossary defines flipped classrooms and peer teaching ("what is a flipped classroom?"); these rows
take the practical asks about running them: students who skip the videos, making the videos, whether
it works, pairs that drift off task, grading group work fairly, differentiating one reading for
several levels, tutoring a child who shuts down, finding free scholarly articles, and picking a
training seminar worth the money."""


def _has(turn, phrases):
    padded = " %s " % turn.text
    return any(" %s " % p in padded for p in phrases)


def _flipped(turn, ctx):
    if _has(turn, ("not watch", "not watching", "do not watch", "never watch", "skip", "skipping", "skips",
                   "without watching", "unprepared", "accountability", "accountable", "actually watch",
                   "actually do", "make sure", "get them to", "do the pre class", "do not do", "not doing")):
        return ("Keep each video under 10 minutes and give it a job: three questions in Edpuzzle or a Google "
                "Form, or guided notes they bring as their ticket in. Then make the class activity depend on it, "
                "so skipping it means falling behind on the fun part, and set up a corner where anyone who "
                "missed it watches first, which also covers students without internet at home.")
    if _has(turn, ("make", "making", "record", "recording", "create", "creating", "how long", "length", "tool",
                   "tools", "software", "app")):
        return ("Record one idea per video and keep it short, about 5 to 10 minutes, with your face or voice so it "
                "feels like you. Loom, Screencastify or the camera app with your slides all work, and Edpuzzle "
                "lets you add questions inside it. You don't have to make everything: a good Khan Academy or "
                "YouTube clip with your own questions attached counts.")
    if _has(turn, ("class time", "in class", "during class", "what do i do", "what should i do", "activities")):
        return ("Use class for the hard part the video can't do: practice problems in pairs, labs, discussions, "
                "projects and one-on-one help while you circulate. Start with a two-minute check on the video "
                "so you know who needs you first.")
    return ("Students watch a short lesson at home and spend class time practicing, so you're there for the hard "
            "part instead of at the board. It works best with older students, short videos, a quick check that "
            "they watched, and a plan for kids without devices; many teachers flip one unit first to test it.")


def _peer(turn, ctx):
    focus = _has(turn, ("focus", "focused", "on task", "off task", "off topic", "chat", "chatting", "talk",
                        "talking", "distracted", "goof off", "goofing off", "mess around", "messing around"))
    if not focus and _has(turn, ("pair", "pairs", "pairing", "partner", "partners", "who to put", "groups",
                                 "match")):
        return ("Pair students who are close in level but not equal, like a strong student with a middle one, "
                "rather than the top with the bottom, so both have something to explain. Swap the tutor role "
                "halfway, and change pairs every few weeks so nobody is always the helper.")
    return ("Give each pair one clear job with a short time limit and something to hand in, like a solved "
            "problem, a two-sentence summary or a quiz question for another pair. Assign roles (explainer and "
            "questioner) and switch them, post sentence starters such as 'Show me how you got...', and walk the "
            "room so every pair knows you'll stop by.")


def _group_grade(turn, ctx):
    return ("Split the grade: part for the group product and part for each student's own piece, such as a short "
            "individual reflection, a quiz on the content or their named section. Add a confidential peer "
            "rating where members score each other's effort, and have groups keep a task log with names and "
            "dates so you can see who did what.")


def _tutor(turn, ctx):
    if _has(turn, ("sister", "daughter", "niece", "she", "her", "girl")):
        he, him, his = "she", "her", "her"
    elif _has(turn, ("brother", "son", "nephew", "he", "him", "boy")):
        he, him, his = "he", "him", "his"
    else:
        he, him, his = "they", "them", "their"
    return ("Keep sessions to 15 or 20 minutes and start with a problem %s can already do, so the session opens "
            "with a win. Show one small step at a time and let %s try each before moving on, use real things like "
            "coins, Lego or pizza slices, and praise %s effort and thinking more than right answers. When "
            "frustration shows, stop on something %s got right and come back later." % (he, him, his, he))


ENTRIES = [
    {"id": "education.teach.flipped_aspects",
     "any": ["flipped classroom", "flipped classrooms", "flipped class", "flipped lesson", "flipped lessons",
             "flipped learning", "flipped video", "flipped videos", "flipped model", "flip my classroom",
             "flipping my classroom", "flip my class", "flipping my class", "flip the classroom",
             "pre class videos", "pre class video", "pre class work"],
     "also": [["students", "kids", "class", "classes", "teach", "teacher", "lesson", "lessons", "video", "videos",
               "homework", "work", "start", "make", "record", "does it work", "worth", "how", "tips", "watch"]],
     "answers": [_flipped],
     "ask": "",
     "weight": 0.1},
    {"id": "education.teach.peer_teaching_aspects",
     "any": ["peer teaching", "peer tutoring", "peer tutor", "peer tutors", "teach each other", "teaching each other",
             "peer instruction", "peer learning", "students teach", "students teaching", "teach one another"],
     "also": [["students", "kids", "class", "pairs", "pair", "pairing", "partner", "partners", "groups",
               "classroom", "focused", "focus", "off topic", "off task", "chat", "chatting", "talking", "how",
               "tips"]],
     "not": ["what is peer", "what does peer", "what are the benefits"],
     "answers": [_peer],
     "ask": "",
     "weight": 0.1},
    {"id": "education.teach.group_grading",
     "any": ["group grade", "group grades", "grade group", "grading group", "grade a group", "grade the group",
             "grade groups", "group project grade", "group project grades", "grading group work",
             "grade group work", "grade group projects", "slack off", "slacks off", "slacking off", "slacking",
             "free rider", "free riders", "freeloader", "freeloaders", "do all the work", "does all the work",
             "doing all the work", "do nothing", "do not contribute", "does not contribute",
             "individual accountability", "peer evaluation", "peer evaluations", "peer assessment",
             "peer assessments", "fairly"],
     "also": [["group", "groups", "group project", "group projects", "group work", "team", "teams"],
              ["i teach", "teacher", "teaching", "my students", "my class", "students", "grade", "grading", "grades"]],
     "not": ["my group", "our group", "my teammates", "my groupmates", "my partner", "my coworker*", "at work",
             "my boss", "my team"],
     "answers": [_group_grade],
     "ask": "",
     "weight": 0.1},
    {"id": "education.teach.group_forming",
     "any": ["form groups", "forming groups", "make groups", "making groups", "put students in groups",
             "put my students in groups", "group students", "grouping students", "group my students",
             "assign groups", "assigning groups", "choose groups", "choosing groups", "pick groups", "picking groups",
             "pick their own groups", "choose their own groups", "pick their own partners", "choose their own partners",
             "pick partners", "choose partners", "assign partners", "assigning partners", "seating chart",
             "seating charts", "split the class", "split my class", "choosing their own groups",
             "picking their own groups", "choosing their own partners", "picking their own partners",
             "choose their groups", "pick their groups", "always pair up", "work with their friends",
             "working with their friends", "end up together", "always together"],
     "also": [["students", "kids", "class", "classroom", "teacher", "i teach", "friends", "cliques", "project",
               "projects", "group work"]],
     "not": ["my friends and i", "friend group", "our group", "at work", "coworker*"],
     "answers": ["Choose most groups yourself, balancing skill and personality, with one reliable student in each "
                 "and the friends who distract each other apart. For quick tasks, random methods such as numbered "
                 "cards, a name-picker app or matching puzzle pieces feel fair to everyone. Now and then let "
                 "students write down two classmates they'd like to work with and grant one, which gives them a say "
                 "without cliques."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.teach.tiered_reading",
     "any": ["differentiate", "differentiating", "differentiated", "differentiation", "reading levels",
             "different reading levels", "above level", "below level", "above grade level", "below grade level",
             "way above", "way below", "different levels", "mixed levels", "mixed ability"],
     "also": [["reading", "read", "readers", "book", "books", "text", "texts", "novel", "article", "passage"],
              ["i teach", "teacher", "teaching", "my students", "my class", "students", "kids", "lesson",
               "assignment", "grade"]],
     "answers": ["Pick one topic and find the same content at two or three reading levels, through Newsela, "
                 "ReadWorks, CommonLit or leveled library books, so everyone reads about the same thing at a level "
                 "they can manage. Give the same discussion questions, with sentence starters or audio for those who "
                 "need them and a harder extension for fast readers, then pull the class together to talk. One "
                 "plan, flexible texts."],
     "ask": "",
     "weight": 0.15},
    {"id": "education.learn.tutor_frustrated",
     "any": ["tutor", "tutoring", "teaching", "teach", "helping", "help", "explain", "explaining", "show"],
     "also": [["brother", "little brother", "younger brother", "sister", "little sister", "younger sister", "son",
               "daughter", "kid", "child", "cousin", "nephew", "niece", "sibling"],
              ["frustrated", "frustration", "shuts down", "shut down", "gives up", "give up", "cries", "crying",
               "overwhelm", "overwhelmed", "overwhelming", "upset", "angry", "melts down", "meltdown",
               "meltdowns", "gets mad", "loses interest"],
              ["math", "maths", "homework", "reading", "fractions", "multiplication", "division", "algebra",
               "spelling", "subject", "problem", "problems", "things"]],
     "not": ["baby", "toddler", "potty", "dog", "cat", "puppy"],
     "answers": [_tutor],
     "ask": "",
     "weight": 0.0},
    {"id": "education.learn.online_vs_inperson_tutor",
     "any": ["online tutoring", "online tutor", "online tutors", "virtual tutoring", "virtual tutor",
             "tutoring online", "tutor online", "zoom tutoring"],
     "also": [["in person", "face to face", "as good", "better", "worse", "vs", "versus", "or", "work", "works",
               "effective", "worth"]],
     "answers": ["For most kids it works about as well, as long as the tutor is good and the child can stay focused "
                 "on a screen. Online gives you more tutors to choose from, often cheaper, and no driving, with "
                 "shared whiteboards for math. In person suits younger children, kids with attention struggles, "
                 "and hands-on subjects. A trial session of each is the easiest way to tell."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.learn.scholarly_sources",
     "any": ["peer reviewed", "scholarly", "academic articles", "academic article", "academic sources",
             "academic papers", "journal articles", "journal article", "research articles", "research papers",
             "scientific articles", "scientific papers", "academic journals", "scholarly articles",
             "credible sources", "reliable sources", "sources for my"],
     "also": [["find", "where", "free", "search", "get", "access", "online", "best", "sites", "websites",
               "database", "databases", "look"]],
     "not": ["publish", "publishing", "submit", "submitting", "cite", "citing",
             "citation*", "news"],
     "answers": ["Start with Google Scholar, and click the PDF link on the right or 'All versions' for a free copy. "
                 "PubMed and PubMed Central cover health and life sciences, DOAJ lists open-access journals in "
                 "every field, and the free Unpaywall browser extension finds legal free versions of paywalled "
                 "papers. Your school library login usually opens JSTOR, EBSCO and subject databases too, and the "
                 "librarians will help you search."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.learn.pick_seminar",
     "any": ["seminar", "seminars", "conference", "conferences", "workshop", "workshops", "professional development",
             "training course", "training courses", "webinar", "webinars", "summit"],
     "also": [["pick", "choose", "choosing", "which one", "which", "worth", "worth it", "worth the", "good one",
               "best", "decide", "deciding", "find"],
              ["boss", "work", "job", "career", "professional", "company", "company's", "employer", "employer's",
               "manager", "industry", "field", "training budget", "leadership"]],
     "not": ["host", "hosting", "organize", "organizing", "organise", "run a", "running a", "present at",
             "presenting", "speaker", "speak at", "speaking at", "give a talk", "plan a", "planning a", "network",
             "networking", "what to wear", "wear"],
     "answers": ["Start from one skill you'd like to use at work in the next few months, then judge each option by "
                 "its agenda: speakers who actually do the work, hands-on sessions rather than all keynotes, and "
                 "time to meet people. Reviews or a chat with past attendees beat the marketing, and ask whether "
                 "recordings or slides are included. Pick the one you can sum up for your boss in a sentence."],
     "ask": "",
     "weight": 0.05},
]
