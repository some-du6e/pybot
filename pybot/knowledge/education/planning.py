"""Planning schoolwork: a study plan for several tests, breaking a big project into steps, and
keeping a backpack or binder organized. Homework planners and feeling overwhelmed are the
fallback topics edu.homework and edu.overwhelmed."""

from .words import TEST

ENTRIES = [
    {"id": "education.plan.study_plan",
     "any": ["study plan", "study schedule", "study timetable", "revision timetable", "revision plan",
             "revision schedule", "plan my studying", "plan my study", "schedule my studying", "plan for studying",
             "make a schedule for studying", "studying schedule", "exam schedule", "plan for my exams",
             "plan for my tests", "several tests", "three tests", "two tests", "four tests", "multiple tests",
             "several exams", "three exams", "two exams", "four exams", "multiple exams", "all my exams",
             "all my tests", "finals week"],
     "also": [TEST + ["study", "studying", "revise", "revising", "plan", "schedule", "prepare"]],
     "not": ["my son", "my daughter", "my child", "teacher", "my students", "medical", "blood"],
     "answers": ["List each test with its date and the topics it covers, then work backward from each date: give "
                 "every topic a session or two, mix two or three subjects a day, and put the hardest ones at your "
                 "sharpest time. Plan a practice test for each subject, keep the day before each exam for light "
                 "review, and put the plan in your calendar so you only have to follow it."]},
    {"id": "education.plan.project_steps",
     "any": ["break it into smaller steps", "break it into steps", "break it down into steps", "smaller steps",
             "smaller tasks", "smaller pieces", "big project", "large project", "long project", "major project",
             "research project", "final project", "school project", "class project", "plan a project",
             "planning a project", "project plan"],
     "also": [["school", "class", "teacher", "science", "history", "english", "assignment", "due", "grade",
               "college", "professor", "student", "semester", "homework"]],
     "not": ["work project", "at work", "my job", "my boss", "client", "clients", "home project", "diy", "renovat*",
             "kitchen", "garden", "my team", "coworker*", "science fair idea*"],
     "answers": ["Write down exactly what you have to hand in and when, then list every step to get there, like "
                 "research, gathering materials, a draft or experiment, and the final version. Give each step a "
                 "mini-deadline working back from the due date, leave a few spare days at the end, and do the first "
                 "small step today."]},
    {"id": "education.plan.backpack",
     "any": ["backpack", "binder", "binders", "locker", "school bag", "bookbag", "book bag", "folders", "desk"],
     "also": [["organize", "organized", "organizing", "organise", "organised", "organising", "messy", "clean",
               "tidy", "keep track", "system"],
              ["school", "class", "classes", "homework", "student", "papers", "notes", "subjects", "assignments"]],
     "not": ["my son", "my daughter", "my child", "my kids", "travel", "hiking", "camping", "office", "work desk",
             "my desk at work", "standing desk", "home office", "computer", "laptop", "files", "digital",
             "google drive", "email"],
     "answers": ["Give each subject its own color-coded folder or binder section, keep a planner and a pencil pouch "
                 "in the same pocket every day, and use one 'take home' folder for papers that need a parent's "
                 "signature. Empty your bag every Friday, file or recycle loose papers, and pack it the night "
                 "before."]},
]
