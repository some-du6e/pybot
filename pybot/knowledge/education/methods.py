"""Teaching methods as opinion and how-to asks: "What do you think about peer teaching?", "Is the
flipped classroom worth trying?", "How do I get my students to work well in groups?".

The glossary defines these methods for "what is X" asks (0.72+); these entries answer every other
ask that names one, verdict first: does it work, what it looks like in class, how to start."""

from .words import MY_KID, TEACHER

_SMALL_KIDS = MY_KID + ["toddler", "toddlers", "preschooler", "preschoolers", "baby"]

ENTRIES = [
    {"id": "education.method.peer_teaching",
     "any": ["peer teaching", "peer tutoring", "peer tutor", "peer tutors", "peer learning", "peer instruction",
             "peer mentoring", "peer led", "students teach each other", "students teaching each other",
             "students to teach each other", "kids teach each other", "kids teaching each other",
             "students teach one another", "students teaching one another"],
     "not": ["find a tutor", "hire a tutor", "pay a tutor", "private tutor"],
     "answers": ["Peer teaching works really well: explaining a topic to a classmate is one of the best ways to "
                 "understand it, and the learner gets help in plain language with less pressure than asking the "
                 "teacher. Both build communication and teamwork skills. Give pairs a clear task, rotate who teaches "
                 "and circulate to catch mistakes."]},
    {"id": "education.method.cooperative",
     "any": ["cooperative learning", "collaborative learning", "cooperative groups", "collaborative groups",
             "cooperative group work", "collaborative group work"],
     "answers": ["Cooperative learning works well when it's structured: small groups of three or four, one shared "
                 "goal and a clear role for each member, like leader, note-taker and presenter, so everyone has to "
                 "contribute. Grade part of the work individually, and start with quick formats like think-pair-share "
                 "or jigsaw before longer projects."]},
    {"id": "education.method.group_work",
     "any": ["group work", "groupwork", "work in groups", "working in groups", "work in a group", "work together",
             "working together", "collaborate", "collaborating", "collaboration", "group projects", "group project",
             "group activities", "group tasks", "small groups", "teamwork", "team work", "work as a team",
             "in groups"],
     "also": [TEACHER + ["teacher", "teachers", "pupils"]],
     "not": ["my teacher", "our teacher", "the teacher said", "the teacher assigned", "classmate", "classmates",
             "my group", "other teachers", "with teachers", "co teacher", "colleague*", "coworker*", "my boss",
             "my team at work", "employees"],
     "answers": ["Keep groups small, three or four students, and give each member a clear role, like leader, "
                 "note-taker, timekeeper and presenter, rotating them each time. Set a specific task with an end "
                 "product and a deadline, and grade part of the work individually so no one coasts. Quick structures "
                 "like think-pair-share and jigsaw build the habit before bigger projects."]},
    {"id": "education.method.flipped",
     "any": ["flipped classroom", "flipped classrooms", "flipped learning", "flipped class", "flipped model",
             "flipped lessons", "flipped instruction", "flip my classroom", "flipping my classroom",
             "flip the classroom", "flipping the classroom", "flip my class"],
     "answers": ["A flipped classroom works well, especially in math and science: students watch a short video "
                 "lesson at home and spend class time on practice, problems and projects with you there to help. "
                 "Keep the videos under 10 minutes with two or three check questions, and give students without "
                 "internet a way to watch at school."]},
    {"id": "education.method.project_based",
     "any": ["project based learning", "project based", "pbl", "project learning", "learning through projects",
             "project based teaching"],
     "answers": ["Project-based learning is great for engagement: students spend a few weeks answering a real "
                 "question or solving a real problem, like designing a school garden or making a local history "
                 "podcast, and learn the content plus research and teamwork along the way. Start with one short "
                 "project, set checkpoints and a rubric, and end with a real audience like parents or another class."]},
    {"id": "education.method.problem_based",
     "any": ["problem based learning", "problem based teaching", "problem based approach"],
     "answers": ["Problem-based learning works well with older students: groups get a messy real-world problem first, "
                 "like a patient case or a traffic jam outside school, and work out what they need to learn to solve "
                 "it, with the teacher as a guide. It builds reasoning and teamwork; keep it on track with clear "
                 "roles, checkpoints and a short debrief."]},
    {"id": "education.method.inquiry",
     "any": ["inquiry based learning", "inquiry based", "inquiry learning", "inquiry based teaching",
             "inquiry approach", "inquiry method", "discovery learning", "discovery based learning"],
     "answers": ["Inquiry-based learning is a strong approach, especially in science: students start with a question, "
                 "investigate it and build their own explanations while you guide rather than lecture. It builds "
                 "curiosity and critical thinking, and it works best with structure, like a clear driving question, "
                 "modeled research steps and regular check-ins."]},
    {"id": "education.method.blended",
     "any": ["blended learning", "hybrid learning", "blended classroom", "blended approach", "blended model",
             "hybrid teaching"],
     "not": ["hybrid work", "work from home", "remote work"],
     "answers": ["Blended learning, mixing online work with face-to-face teaching, works well when each part does what "
                 "it's best at: online tools like Khan Academy or IXL for practice at each student's own pace, and "
                 "class time for discussion, projects and small-group help. A station rotation, with a teacher "
                 "station, an online station and a hands-on one, is an easy way to start."]},
    {"id": "education.method.socratic",
     "any": ["socratic method", "socratic seminar", "socratic seminars", "socratic questioning",
             "socratic discussion*", "socratic circle*", "socratic teaching"],
     "answers": ["The Socratic method is great for critical thinking: instead of giving answers, you ask a chain of "
                 "open questions that push students to explain and test their own reasoning. In a Socratic seminar, "
                 "students read a text beforehand and discuss it in a circle while you mostly listen; set a few norms "
                 "and give sentence starters like 'I agree with ... because' first."]},
    {"id": "education.method.hands_on",
     "any": ["hands on learning", "experiential learning", "learning by doing", "hands on activities",
             "hands on lessons", "hands on teaching", "kinesthetic learning", "active learning"],
     "not": _SMALL_KIDS,
     "answers": ["Hands-on learning sticks: students remember what they build, test and handle far better than what "
                 "they only hear. Use experiments, models, math manipulatives, field trips and real-world tasks, and "
                 "end each activity with a short discussion or written reflection so the doing connects back to the "
                 "idea you're teaching."]},
    {"id": "education.method.outdoor",
     "any": ["outdoor learning", "outdoor classroom", "outdoor education", "forest school", "learning outdoors",
             "learning outside", "teach outside", "teaching outside", "teach outdoors", "teaching outdoors",
             "lessons outside", "lessons outdoors", "class outside", "class outdoors"],
     "answers": ["Outdoor learning is worth it: time outside lifts attention, mood and engagement, and plenty of lessons "
                 "work there, like measuring and graphing in math, nature journaling in writing, and plant or bug "
                 "surveys in science. Set boundaries and routines first, have a wet-weather plan, and keep clipboards "
                 "and pencils in a grab bag."]},
]
