"""Teacher asks that used to get the general engagement tip (task #202): motivating students,
mindfulness and calm corners, English language learners, classroom culture and relationships,
students who are behind, teaching kindness, teaching writing, brain breaks, a teacher's own time,
and lesson ideas on a topic (with free resources for that topic). Methods by name are glossary
terms; the other teacher entries are in teaching.py, classroom_ideas.py and school_life.py."""

import re

from .words import TEACHER

# A teacher speaking about their own class. A bare "teacher" is usually a student's teacher.
_TEACH = TEACHER + ["a teacher", "teacher here", "classroom", "my classes", "homeroom", "preschool teacher",
                    "kindergarten teacher", "first year teacher", "elementary teacher", "high school teacher",
                    "middle school teacher"]
_IDEAS = ["ideas", "idea", "activities", "activity", "ways", "tips", "how", "help", "suggestions", "lesson",
          "lessons", "strategies", "games", "fun", "advice", "start", "teach"]

_TOPIC_RESOURCES = (
    (re.compile(r"\b(?:climate|global warming|environment\w*|recycl\w*|sustainab\w*|pollution|earth day)\b"),
     "NASA Climate Kids, National Geographic Education and PBS LearningMedia"),
    (re.compile(r"\b(?:space|planets?|solar system|moon|stars|astronomy|astronauts?)\b"),
     "NASA STEM, NASA Space Place and PBS LearningMedia"),
    (re.compile(r"\b(?:history|civil rights|black history|holocaust|world war|ancient|native american\w*|"
                r"constitution|government|elections?|voting)\b"),
     "the Smithsonian's learning lab, the Library of Congress, iCivics and PBS LearningMedia"),
    (re.compile(r"\b(?:money|financial literacy|personal finance|budget\w*|saving)\b"),
     "Next Gen Personal Finance, Khan Academy and the FDIC's Money Smart"),
    (re.compile(r"\b(?:coding|programming|computer science|robots?|robotics)\b"),
     "Code.org, Scratch and CS First"),
    (re.compile(r"\b(?:health|nutrition|hygiene|healthy eating|germs|puberty)\b"),
     "KidsHealth in the Classroom, the CDC's healthy schools pages and PBS LearningMedia"),
    (re.compile(r"\b(?:geography|maps?|countries|continents|cultures?|diversity)\b"),
     "National Geographic Education, Google Earth's Voyager stories and PBS LearningMedia"),
    (re.compile(r"\b(?:science|weather|plants?|animals?|ecosystems?|life cycles?|rocks|energy|electricity|"
                r"magnets?|chemistry|physics|biology)\b"),
     "Mystery Science, PBS LearningMedia and Science Buddies"),
    (re.compile(r"\b(?:math|maths|fractions?|geometry|algebra|multiplication)\b"),
     "Desmos, Khan Academy and NRICH"),
)


def _topic_lesson(turn, ctx):
    where = "PBS LearningMedia, National Geographic Education and Khan Academy"
    for rx, names in _TOPIC_RESOURCES:
        if rx.search(turn.text):
            where = names
            break
    return ("Open with a question students care about or a short video or demo, then let them investigate in small "
            "groups and finish with something they make and share, like a poster, model, debate or class "
            "campaign. Tie it to their own town or lives where you can, and use free ready-made lessons from %s."
            % where)


ENTRIES = [
    {"id": "education.teach.motivate_students",
     "any": ["motivate my students", "motivating my students", "motivate students", "motivating students",
             "student motivation", "students motivated", "keep my students motivated", "unmotivated students",
             "students are not motivated", "students are unmotivated", "students do not care", "students who do not care",
             "get my students excited", "get students excited", "keep students interested", "keep my students interested",
             "inspire my students", "inspire students", "students to care", "students to try harder", "apathetic students",
             "students engaged and motivated", "motivate my class", "motivate the class"],
     "also": [_TEACH + ["students"]],
     "not": ["my son", "my daughter", "my child", "my kid", "reading", "read", "books", "writing"],
     "answers": ["Give students real choices, like which book, topic or project format, and connect lessons to their "
                 "lives and goals. Break big tasks into short goals with visible progress, praise effort and specific "
                 "improvement more than grades, and add friendly challenges with tools like Kahoot or Blooket. A quick "
                 "personal check-in with your least engaged students often matters most."],
     "weight": 0.1,
     "ask": "What age and subject do you teach?"},
    {"id": "education.teach.mindfulness",
     "any": ["mindfulness", "mindful", "meditation", "meditate", "breathing exercises", "breathing exercise",
             "calm down corner", "calm corner", "calming corner", "calm down space", "calming strategies",
             "self regulation", "calm my students", "calm the class", "calm classroom"],
     "also": [_TEACH + ["students", "class"]],
     "not": ["my son", "my daughter", "my child", "my kid", "myself", "for me"],
     "answers": ["Start small: one to three minutes at the same time each day, like after recess or before a test, with "
                 "a simple breathing exercise or a short body scan. Free scripts and videos from Mindful Schools, "
                 "GoNoodle's calming videos and the Calm and Headspace classroom programs make it easy. Model it "
                 "yourself, keep it low-pressure, and add a calm-down corner for students who need a reset."],
     "weight": 0.1,
     "ask": "What age do you teach?"},
    {"id": "education.teach.ell",
     "any": ["english language learners", "english language learner", "english learners", "ell students", "ell student",
             "ells", "esl students", "esl student", "esl class", "esl classroom", "non native speakers",
             "students who do not speak english", "students learning english", "student who does not speak english",
             "newcomer students", "newcomers", "multilingual learners", "multilingual students", "emergent bilinguals",
             "emergent bilingual", "language learners", "students who speak little english"],
     "also": [_TEACH + ["support", "help", "teach", "teaching", "students", "class"]],
     "not": ["my son", "my daughter", "my child", "my kid", "what is esl", "what is ell", "vocabulary"],
     "answers": ["Make lessons visual: pictures, gestures, real objects and graphic organizers carry the meaning while "
                 "English catches up. Pre-teach key words with images, give sentence frames like \"I think ___ "
                 "because ___\", pair students with a supportive buddy, and let them think and plan in their first "
                 "language. Speak a little slower, check understanding often, and celebrate their home language and "
                 "culture."],
     "weight": 0.1,
     "ask": "What age and level are your students?"},
    {"id": "education.teach.classroom_culture",
     "any": ["positive classroom culture", "classroom culture", "classroom community", "positive classroom",
             "classroom environment", "positive environment", "class community", "community in my classroom",
             "sense of community", "welcoming classroom", "safe classroom", "classroom climate",
             "relationships with my students", "relationships with students", "relationship with my students",
             "connect with my students", "connecting with my students", "bond with my students", "build rapport",
             "rapport with my students", "rapport with students", "students trust me", "students to respect me",
             "earn respect", "students like me"],
     "also": [_TEACH + ["students", "class"]],
     "not": ["my son", "my daughter", "my child", "my kid"],
     "answers": ["Learn every name fast and greet students at the door, then set up routines and two or three class "
                 "agreements together in the first week. Open with a quick check-in or class meeting, notice effort "
                 "and kindness out loud, and handle problems privately and calmly. Small rituals, like a weekly "
                 "shout-out board or class jobs, make students feel it's their room too."],
     "weight": 0.1,
     "ask": "What age do you teach?"},
    {"id": "education.teach.struggling_students",
     "any": ["struggling students", "students who are struggling", "students who struggle", "struggling learners",
             "students falling behind", "students who are behind", "students who fall behind", "below grade level",
             "low performing students", "students who need extra help", "help students who", "students catch up",
             "student who is struggling", "student who is behind", "struggling student", "students that struggle",
             "students that are struggling", "kids who are struggling", "kids who struggle"],
     "also": [_TEACH + ["students", "class"]],
     "not": ["my son", "my daughter", "my child", "my kid", "reading", "read"],
     "answers": ["Find the exact gap first with a quick check, like an exit ticket or a short one-on-one, since being "
                 "behind often comes down to one missing skill. Then work on it in small groups for 10 to 15 minutes, "
                 "give worked examples and step-by-step checklists, and offer short practice with fast feedback. "
                 "Bring in parents and your school's intervention or special education team early if it continues."],
     "weight": 0.1,
     "ask": "What subject and grade do you teach?"},
    {"id": "education.teach.kindness",
     "any": ["kindness", "empathy", "be kind", "being kind", "compassion", "anti bullying", "bullying prevention",
             "kind to each other", "nice to each other", "treat each other", "acts of kindness"],
     "also": [_TEACH + ["students", "class"], _IDEAS],
     "not": ["my son", "my daughter", "my child", "my kid", "my kids"],
     "answers": ["Try a kindness challenge with one small act a day, a compliment circle, or a \"warm fuzzies\" jar "
                 "where students drop notes about classmates. Read-alouds like Have You Filled a Bucket Today? or "
                 "Wonder spark good talks, and role-playing tricky moments, like a classmate sitting alone, gives "
                 "students words to use. Notice kind acts out loud when you see them; World Kindness Day on November "
                 "13 makes a good kickoff."],
     "weight": 0.1,
     "ask": "What age do you teach?"},
    {"id": "education.teach.writing",
     "any": ["teach writing", "teaching writing", "students to write", "students write", "writing skills",
             "student writing", "students' writing", "writing instruction", "reluctant writers", "reluctant writer",
             "improve their writing", "better writers", "teach my students to write", "writing lessons",
             "teach essay writing", "teaching essay writing", "students hate writing"],
     "also": [_TEACH + ["students", "class"]],
     "not": ["my son", "my daughter", "my child", "my kid", "handwriting"],
     "answers": ["Have students write a little every day, with short quick-writes and journals, so writing becomes a "
                 "habit rather than an event. Model your own thinking on the board, use mentor texts to show what "
                 "good writing looks like, and teach one skill at a time, like a strong opening or vivid details, "
                 "with graphic organizers for planning. Give feedback on one or two points per piece, and let "
                 "students share their work."],
     "weight": 0.1,
     "ask": "What grade do you teach?"},
    {"id": "education.teach.brain_breaks",
     "any": ["brain break", "brain breaks", "movement breaks", "movement break", "energizers", "energizer",
             "quick breaks", "get the wiggles out", "wiggles out", "get up and move", "movement activities",
             "quick activities between lessons", "short breaks"],
     "also": [_TEACH + ["students", "class", "kids"]],
     "not": ["what is a brain break", "what are brain breaks", "my son", "my daughter", "my child"],
     "answers": ["Quick favorites are GoNoodle dance videos, Simon Says, stretches or yoga poses, \"would you rather\" "
                 "with students moving to each side of the room, a 60-second dance party, rock-paper-scissors "
                 "tournaments and silent ball. Keep them two to five minutes, use them between lessons or when energy "
                 "dips, and end with a calming breath so everyone settles back in."],
     "weight": 0.1,
     "ask": "What age do you teach?"},
    {"id": "education.teach.own_time",
     "any": ["manage my time", "time management", "save time", "more time", "get everything done", "stay organized",
             "be more organized", "get organized", "grading takes", "grading time", "too much grading",
             "planning time", "lesson planning takes", "work at home", "work on weekends", "take work home",
             "taking work home", "leave work at school", "leave school on time"],
     "also": [["i am a teacher", "as a teacher", "i teach", "new teacher", "a teacher", "teacher here",
               "first year teacher", "teachers like me", "my students", "my lessons"]],
     "not": ["my students' time", "students manage", "students to manage", "teach time management",
             "teaching time management", "my son", "my daughter", "my child", "burnout", "burned out", "burnt out"],
     "answers": ["Batch similar jobs: plan a week of lessons in one block, grade in set sessions with a timer, and use "
                 "rubrics or quick checks instead of marking everything in detail. Keep a daily list with your top "
                 "three tasks, reuse and share lessons with colleagues, hand routine jobs to students, and pick a time "
                 "to leave school most days."],
     "weight": 0.1,
     "ask": "What grade do you teach?"},
    {"id": "education.teach.topic_lesson",
     "any": ["teach about", "teaching about", "lesson on", "lessons on", "lesson about", "lessons about", "unit on",
             "unit about", "teach my students about", "teach my class about", "teach kids about", "ideas for teaching",
             "ways to teach", "how to teach", "how do i teach", "how can i teach", "activities about",
             "activities on", "lesson plan on", "lesson plan about", "lesson ideas"],
     "also": [_TEACH],
     "not": ["my son", "my daughter", "my child", "my kid", "my kids", "kindness", "empathy", "writing",
             "brain break*", "mindfulness", "time management"],
     "answers": [_topic_lesson],
     "weight": -0.05,
     "ask": "What grade do you teach?"},
]
