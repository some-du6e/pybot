"""Glossary: named study, memory and note-taking techniques and named teaching, reading, math and
school-support approaches that the other education tables lacked (task #52). Prompts in the sets often
name one ("I heard about the peg system. What is it?", "I'm a teacher and I'm interested in learning
more about Genius Hour."), and the teaching fallback could only guess."""

TEACHING = ["teacher", "teachers", "teaching", "teach", "class", "classroom", "classrooms", "students", "student",
            "school", "schools", "grade", "lesson", "lessons", "kids", "children", "learning", "education"]

TERMS = [
    # ---- Study, memory and note-taking ----
    {"term": "zeigarnik effect", "aka": ["the zeigarnik effect"],
     "def": "The Zeigarnik effect is the tendency to remember unfinished tasks better than finished ones, named "
            "after psychologist Bluma Zeigarnik. Students use it by starting a task for even five minutes, since "
            "the mind keeps coming back to work that's been started."},
    {"term": "peg system", "aka": ["peg method", "pegword method", "peg word method", "peg word system",
                                   "pegword system", "peg memory system"],
     "def": "The peg system is a memory technique where you first learn a fixed list of 'pegs' that rhyme with "
            "numbers, like one-bun, two-shoe, three-tree, then picture each item you need to remember interacting "
            "with its peg, so you can recall a list in order."},
    {"term": "link method", "aka": ["linking method", "chain method", "story method", "link and story method"],
     "def": "The link method is a memory technique where you connect each item in a list to the next with a vivid, "
            "silly image, like a banana wearing your house keys, so the items form a chain or story and recalling "
            "one brings up the next."},
    {"term": "acrostic", "aka": ["acrostics", "acrostic poem", "acrostic poems", "acrostic mnemonic"],
     "def": "An acrostic is a sentence or poem where the first letter of each word or line spells something out, "
            "like 'Every Good Boy Does Fine' for the treble-clef lines E, G, B, D, F, a handy memory trick."},
    {"term": "boxing method", "aka": ["box method", "boxing note taking method", "boxing note-taking method"],
     "def": "The boxing method is a note-taking style where you group related notes into boxes on the page, one box "
            "per topic, so each idea stands apart and is quick to review. It works especially well on a tablet, "
            "where boxes are easy to draw and move."},
    {"term": "zettelkasten", "aka": ["zettelkasten method", "slip box", "slip-box", "slipbox", "slip box method"],
     "def": "Zettelkasten, German for 'slip box', is a note-taking method where you write one idea per note in your "
            "own words, give it an ID and link it to related notes, building a web of ideas you can draw on when "
            "writing. Sociologist Niklas Luhmann made it famous."},
    {"term": "two minute rule", "aka": ["2 minute rule", "2-minute rule", "two-minute rule", "the two minute rule"],
     "def": "The two-minute rule says that if a task takes less than two minutes, do it now. James Clear's habit "
            "version says to start any new habit as a two-minute task, like 'open my notes', so getting started is "
            "easy."},
    # ---- Teaching approaches ----
    {"term": "multiple intelligences", "aka": ["theory of multiple intelligences", "multiple intelligence theory",
                                               "gardner's multiple intelligences", "multiple intelligences theory"],
     "def": "Multiple intelligences is Howard Gardner's 1983 theory that people have several kinds of intelligence, "
            "such as linguistic, logical-mathematical, spatial, musical, bodily-kinesthetic, interpersonal, "
            "intrapersonal and naturalist. Teachers use it to vary activities, though research support is weak."},
    {"term": "genius hour", "aka": ["genius hour project", "genius hour projects", "20 percent time",
                                    "20% time", "passion projects"],
     "def": "Genius Hour is class time, often an hour a week, when students pick their own question or passion "
            "project to research and build, then share what they made. It's based on Google's old '20% time' for "
            "employees' own projects."},
    {"term": "brain breaks", "aka": ["brain break"],
     "def": "Brain breaks are short, planned pauses of one to five minutes during a lesson, like a stretch, a quick "
            "dance, a breathing exercise or a silly game, that help students reset and refocus. GoNoodle is a "
            "popular source of videos for them."},
    {"term": "restorative practices", "aka": ["restorative practice", "restorative justice in schools",
                                              "restorative circles", "restorative discipline"],
     "def": "Restorative practices are a school discipline approach that focuses on repairing harm instead of only "
            "punishing: students talk through what happened in a circle or meeting, hear how it affected others "
            "and agree on how to make it right."},
    {"term": "pbis", "aka": ["positive behavioral interventions and supports",
                             "positive behavior interventions and supports"],
     "def": "PBIS (Positive Behavioral Interventions and Supports) is a schoolwide framework that teaches and "
            "rewards a few clear expectations, like 'be safe, be respectful, be responsible', and adds extra "
            "support in tiers for students who need more."},
    {"term": "rti", "aka": ["response to intervention", "mtss", "multi tiered system of supports",
                            "multi-tiered system of supports"],
     "def": "RTI (Response to Intervention) is a school approach that screens all students and adds help in tiers: "
            "good teaching for everyone, small-group help for some and intensive support for a few, checking "
            "progress to decide who needs more. It's now usually part of MTSS."},
    {"term": "co teaching", "aka": ["co-teaching", "coteaching", "team teaching", "co taught", "co-taught class"],
     "def": "Co-teaching is two teachers, often a general and a special education teacher, sharing one class: they "
            "plan and teach together in models like one teach, one assist, station teaching or parallel teaching, "
            "so students get more support."},
    {"term": "looping", "sense": TEACHING,
     "def": "Looping is when a teacher moves up a grade with the same class and teaches those students for two or "
            "more years in a row, which saves time getting to know them each fall and builds strong "
            "relationships."},
    {"term": "unschooling", "aka": ["unschool", "unschooled"],
     "def": "Unschooling is a form of homeschooling where children learn through their own interests, play, everyday "
            "life and real projects instead of a set curriculum, lessons or tests, with parents acting as guides."},
    {"term": "classical education", "aka": ["classical homeschooling", "classical education model", "trivium"],
     "def": "Classical education follows the trivium, three stages matched to a child's development: grammar "
            "(learning facts), logic (reasoning and argument) and rhetoric (expressing ideas), with a focus on "
            "great books, history and often Latin."},
    {"term": "charlotte mason", "aka": ["charlotte mason method", "charlotte mason homeschooling",
                                        "charlotte mason approach", "charlotte mason education"],
     "def": "The Charlotte Mason method, from a 19th-century British educator, is a homeschooling approach built on "
            "'living books' instead of textbooks, short lessons, narration (children retell what they learned), "
            "nature study and lots of time outdoors."},
    {"term": "makerspace", "aka": ["maker space", "makerspaces", "maker spaces", "maker lab"],
     "def": "A makerspace is a room in a school or library stocked with tools and materials, like 3D printers, Lego, "
            "electronics, cardboard and craft supplies, where students design, build and tinker on hands-on "
            "projects."},
    {"term": "5e model", "aka": ["5e instructional model", "5 e model", "5es", "5 es", "5e lesson plan",
                                 "5e lesson"],
     "def": "The 5E model is a science lesson plan in five steps: Engage (spark curiosity), Explore (hands-on "
            "investigation), Explain (make sense of it together), Elaborate (apply it somewhere new) and Evaluate "
            "(check understanding)."},
    {"term": "learning centers", "aka": ["learning center", "literacy centers", "math centers", "classroom centers",
                                         "learning centres", "learning centre"],
     "def": "Learning centers are spots in a classroom set up for one activity, like a reading nook, math games or a "
            "writing station, where small groups work on their own while the teacher meets with another group."},
    {"term": "guided reading", "aka": ["guided reading groups", "guided reading group"],
     "def": "Guided reading is small-group reading instruction where a teacher works with four to six students at a "
            "similar level on a book that's a little challenging, coaching them in strategies as they read."},
    {"term": "orton gillingham", "aka": ["orton-gillingham", "orton gillingham approach", "orton-gillingham approach",
                                         "orton gillingham method", "orton-gillingham method"],
     "def": "Orton-Gillingham is a structured, multisensory way of teaching reading, designed for students with "
            "dyslexia: they learn letter-sound rules step by step by seeing, saying, hearing and tracing them, like "
            "writing letters in sand."},
    {"term": "singapore math", "aka": ["singapore math method", "singapore maths"],
     "def": "Singapore math is a teaching method from Singapore's schools that builds understanding in three steps, "
            "concrete (objects), pictorial (drawings like bar models) and abstract (numbers), covering fewer topics "
            "in more depth."},
    {"term": "number talks", "aka": ["number talk"],
     "def": "Number talks are short daily math discussions, about 10 to 15 minutes, where students solve a problem in "
            "their heads and share different strategies, building mental math and number sense."},
    {"term": "reading workshop", "aka": ["readers workshop", "readers' workshop", "reader's workshop",
                                         "reading workshop model"],
     "def": "Reading workshop is a way of teaching reading with a short mini-lesson, a long block of independent "
            "reading in books students choose while the teacher meets with individuals, and a quick share at the "
            "end."},
    {"term": "writer's workshop", "aka": ["writers workshop", "writers' workshop", "writing workshop",
                                          "writer's workshop model"],
     "def": "Writer's workshop is a way of teaching writing with a short mini-lesson, a long block where students "
            "work on their own pieces while the teacher confers one on one, and a share time, so students plan, "
            "draft and revise like real writers."},
    {"term": "grit", "sense": ["passion", "perseverance", "persistence", "success", "students", "school", "duckworth",
                               "mindset", "character", "resilience", "kids", "children", "teacher", "teach"],
     "def": "Grit is passion and perseverance for long-term goals, an idea made popular by psychologist Angela "
            "Duckworth, who found it helps predict success in school and life alongside talent."},
    {"term": "4mat system", "aka": ["4mat", "4mat model", "4mat cycle"],
     "def": "The 4MAT system, developed by Bernice McCarthy, plans a lesson as a four-part cycle that answers why, "
            "what, how and what if: connect to students' experience, teach the concept, practice it, then apply it "
            "creatively."},
    {"term": "vark", "aka": ["vark model", "vark learning styles"],
     "def": "VARK, from Neil Fleming, sorts learning preferences into four types: visual, aural, read/write and "
            "kinesthetic. People do have preferences, but research finds teaching to one style doesn't improve "
            "learning, so mixing modes works best."},
]
