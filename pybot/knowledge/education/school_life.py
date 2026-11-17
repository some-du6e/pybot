"""School life and events: supplies, a student's first day, parent-teacher conferences,
back-to-school night, science fair projects, field day, spirit week, field trips, volunteering at
school and uniforms. Starting kindergarten and kids' homework are family entries."""

from .words import HOWTO, KIDS, MY_KID, TEACHER

_IDEAS = HOWTO + ["idea", "ideas", "theme", "themes", "fun", "good", "easy", "plan", "planning", "organize",
                  "organizing", "organise", "activities", "activity", "games", "game", "what are some"]


def _conference(turn, ctx):
    if any(turn.has(w) for w in TEACHER) and not any(turn.has(w) for w in MY_KID):
        return ("Open with something specific the student does well, then share one or two areas to work on with "
                "examples of their work, and ask the parents what they see at home. Finish with a simple plan for "
                "home and school and how you'll follow up, and keep notes of what you agreed.")
    return ("Good questions to ask are: How is my child doing in each subject and with friends? What are their "
            "strengths, and where do they struggle? How can I help at home? Bring notes on anything you've noticed, "
            "keep to the 15 or 20 minutes scheduled, and agree on one or two next steps and how you'll stay in "
            "touch.")


ENTRIES = [
    {"id": "education.school.supplies",
     "any": ["school supplies", "school supply", "supplies for school", "supply list", "back to school shopping",
             "need for school", "bring to school", "buy for school", "school shopping", "supplies do i need",
             "supplies i need", "supplies should i"],
     "not": TEACHER + ["college", "dorm", "university", "office supplies", "art supplies", "craft supplies",
                       "medical supplies", "pet supplies"],
     "answers": ["The basics are a backpack, a planner, a binder or folder for each subject, notebooks or loose-leaf "
                 "paper, pencils, pens, highlighters, an eraser, a ruler, glue sticks and a pencil case; older "
                 "students add a scientific or graphing calculator and earbuds for a laptop. Check your school's "
                 "supply list first, since teachers often ask for specific items. What grade are you going into?"]},
    {"id": "education.school.first_day",
     "any": ["first day of school", "first day of high school", "first day of middle school", "first day of college",
             "first day at a new school", "first day at my new school", "first day of class", "first day of classes",
             "first week of school", "first day of freshman year", "first college class", "first college classes", "first class in college",
             "first classes in college", "first lecture", "first college lecture", "starting high school", "starting middle school",
             "start high school", "start middle school", "new school", "transferring schools", "changing schools"],
     "also": [["tips", "advice", "prepare", "expect", "nervous", "anxious", "scared", "worried", "how", "what should",
               "should i", "ready", "survive", "make friends", "fit in"]],
     "not": TEACHER + MY_KID + KIDS + ["kindergarten", "preschool", "daycare", "first grade", "pre k"],
     "answers": ["Pack your bag and lay out your clothes the night before, sleep well and get there a little early to "
                 "find your classes and locker. Bring your schedule, introduce yourself to the people sitting near "
                 "you, and join a club or team in the first few weeks, which is the fastest way to make friends. "
                 "Almost everyone else is nervous too. What are you most nervous about?"]},
    {"id": "education.school.parent_teacher_conference",
     "any": ["parent teacher conference", "parent teacher conferences", "parent teacher meeting",
             "parent teacher meetings", "parents evening", "parent conference", "parent conferences",
             "meeting with my child's teacher", "meeting with my son's teacher", "meeting with my daughter's teacher",
             "meet with my child's teacher", "meet with my son's teacher", "meet with my daughter's teacher",
             "meeting with the teacher", "meet with the teacher", "meet my child's teacher"],
     "also": [HOWTO + ["ask", "questions", "prepare", "preparing", "expect", "bring", "say", "talk about",
                       "nervous", "coming up", "next week", "tomorrow"]],
     "answers": [_conference]},
    {"id": "education.school.back_to_school_night",
     "any": ["back to school night", "curriculum night", "meet the teacher night", "meet the teacher", "open house"],
     "also": [HOWTO + ["expect", "prepare", "ask", "questions", "bring", "what happens", "go to", "going to",
                       "attend", "attending"]],
     "not": ["sell", "selling", "house for sale", "realtor", "real estate", "buying a home", "buy a house",
             "home buyer*", "agent", "listing", "college", "university"],
     "answers": ["Expect a short group talk in each classroom, about 10 to 15 minutes, where the teacher covers the "
                 "schedule, curriculum, homework, grading and the best way to reach them. Bring a notebook, sign up "
                 "for volunteer slots or conference times, and save questions about your own child for a one-on-one "
                 "meeting. What grade is your child in?"]},
    {"id": "education.school.science_fair",
     "any": ["science fair", "science fair project", "science fair projects", "science project", "science projects",
             "stem project", "stem fair"],
     "also": [_IDEAS + ["topic", "topics", "experiment", "experiments", "project idea*", "what can", "what should"]],
     "answers": ["Pick a question you can test fairly, changing just one thing at a time: Which paper towel brand "
                 "absorbs the most water? Do plants grow faster with music? Which liquid dissolves an eggshell "
                 "fastest? Does a cup's color change how fast ice melts? Run each trial three times, graph the "
                 "results, and explain what you found on a tri-fold board."]},
    {"id": "education.school.field_day",
     "any": ["field day", "sports day", "field days", "field day games", "field day activities", "field day ideas",
             "field day events", "field day stations", "plan field day", "planning field day", "for field day"],
     "also": [_IDEAS + ["stations", "station", "races", "events", "event"]],
     "not": ["had a field day", "have a field day", "having a field day"],
     "answers": ["Classic field day stations are a sack race, three-legged race, tug of war, egg-and-spoon relay, "
                 "water balloon toss, hula hoop contest, parachute games and an obstacle course. Rotate classes "
                 "every 10 to 15 minutes, mix ages on teams so it's about fun more than winning, and have water and "
                 "shade at every station. What ages will be taking part?"]},
    {"id": "education.school.spirit_week",
     "any": ["spirit week", "spirit day", "spirit days", "dress up day", "dress up days", "theme day", "theme days",
             "themed days", "homecoming week"],
     "also": [_IDEAS],
     "answers": ["Popular spirit week themes are pajama day, twin day, decades day ('70s, '80s or '90s), crazy hair or "
                 "hat day, jersey or sports day, character day, beach day, 'anything but a backpack' day and school "
                 "colors day to finish. Mix easy days with one or two creative ones so everyone can join in."]},
    {"id": "education.school.field_trip",
     "any": ["field trip", "field trips", "school trip", "school trips", "class trip", "class trips",
             "class outing", "school outing"],
     "also": [_IDEAS + ["where", "places", "place", "destination*", "go"]],
     "not": ["near me", "chaperon*", "permission slip", "pack", "packing", "lunch", "bring on",
             "bring", "wear", "what to take"],
     "answers": ["Great field trips include a science museum or planetarium, a zoo or aquarium, a farm or orchard, a "
                 "nature center, a historic site, an art museum, a fire station and a live theater show. Pick one "
                 "tied to what the class is studying, visit or call ahead, and give students a short scavenger hunt "
                 "or question sheet to keep them engaged."]},
    {"id": "education.school.volunteer",
     "any": ["volunteer", "volunteering", "help out", "get involved", "getting involved", "more involved",
             "be involved", "involved in", "pitch in"],
     "also": [MY_KID + ["parent", "parents", "mom", "dad"],
              ["school", "classroom", "pta", "pto", "teacher", "class"]],
     "not": ["community service", "volunteer hours", "service hours"],
     "answers": ["Ask the teacher or front office what they need, or join the PTA. Popular ways to help are reading "
                 "with small groups, chaperoning field trips, helping at book fairs and class parties, running a "
                 "fundraiser, prepping materials at home if you work days, and helping with clubs or teams. Most "
                 "schools need a background check first. Are you hoping to help during the school day or after hours?"]},
    {"id": "education.school.teacher_appreciation",
     "any": ["teacher appreciation", "teacher appreciation week", "thank my teacher", "thank my child's teacher",
             "thank my son's teacher", "thank my daughter's teacher", "thank the teachers", "thank our teachers",
             "appreciate my teacher", "gift for a teacher", "gift for my teacher", "gift for my child's teacher",
             "gift for my son's teacher", "gift for my daughter's teacher", "teacher gift", "teacher gifts",
             "gifts for teachers", "gift for teachers", "end of year teacher gift"],
     "answers": ["Teachers most treasure a handwritten note from the student about something specific they did, plus "
                 "a card from the class. Popular gifts are a coffee or bookstore gift card, items from the classroom "
                 "wish list, a plant, or a group gift from several families. For the whole staff, a breakfast or "
                 "snack table in the staff room goes over well; in the US, Teacher Appreciation Week is the first "
                 "full week of May."]},
    {"id": "education.school.dance_theme",
     "any": ["dance theme", "dance themes", "prom theme", "prom themes", "homecoming theme", "homecoming themes",
             "theme for prom", "theme for the dance", "theme for our dance", "theme for homecoming", "formal theme",
             "school dance", "school dances", "winter formal", "spring formal", "sadie hawkins", "semi formal",
             "prom", "homecoming dance"],
     "also": [["theme", "themes", "idea", "ideas", "decorations", "decorate", "decorating", "plan", "planning",
               "organize", "organizing", "suggest", "suggestions"]],
     "not": ["wear", "outfit", "dress", "suit", "tux", "date", "ask someone", "nervous", "dance moves"],
     "answers": ["Popular school dance themes are a masquerade ball, Hollywood red carpet, under the sea, a neon or "
                 "glow party, a decade night like the Roaring '20s or the '80s, a winter wonderland, a night in "
                 "Paris, an enchanted forest and a starry night. Pick one that's easy to decorate with lights, "
                 "balloons and a photo backdrop, which is what people remember most."]},
    {"id": "education.school.carnival",
     "any": ["school carnival", "school fair", "fun fair", "funfair", "carnival", "school festival", "fall festival",
             "spring fling", "family fun night"],
     "also": [_IDEAS + ["booths", "booth", "stalls", "stall"]],
     "not": ["near me", "tickets", "rides near", "costume", "brazil", "rio", "mardi gras", "cruise"],
     "answers": ["Crowd-pleasing carnival games are a ring toss, duck pond, bean bag toss, cake walk, plinko board, "
                 "a 'guess how many jelly beans' jar, a fishing game for little kids and a dunk tank or pie-a-teacher "
                 "booth. Add face painting, a photo booth and a bake sale, and sell tickets in bundles so lines move "
                 "quickly."]},
    {"id": "education.school.hundredth_day",
     "any": ["100th day of school", "100th day", "hundredth day", "100 days of school", "hundred days of school"],
     "answers": ["Fun 100th-day ideas are having each child bring 100 small things, like buttons or cereal, to sort "
                 "into groups of ten, writing 'when I'm 100' stories with aged-up photos, doing a 100-exercise "
                 "challenge (ten each of ten moves), building with 100 cups and making 100th-day crowns. A trail mix "
                 "with ten pieces each of ten snacks is an easy treat."]},
    {"id": "education.school.last_day",
     "any": ["last day of school", "last week of school", "end of the school year", "end of year", "end-of-year",
             "end of the year activities", "end of the year activity", "end of the year ideas",
             "end of the year celebration", "end of the year games", "end of the year class",
             "last few weeks of school", "final week of school",
             "end of the year party", "end of year party", "last day before summer", "last day before break",
             "last day of class", "last day of the semester"],
     "also": [_IDEAS + ["celebrate", "celebration", "party", "do with my class", "activities", "things to do"]],
     "not": ["teacher gift*", "gift for", "gifts for", "thank", "graduation", "work", "office", "fiscal",
             "taxes", "tax"],
     "answers": ["Good end-of-year ideas are a memory book where students write and draw their favorite moments, "
                 "silly class awards, letters of advice for next year's class, a yearbook-signing party, an outdoor "
                 "picnic or ice cream party and a slideshow of photos from the year. Ending with a game the class "
                 "loved all year makes a nice send-off."]},
    {"id": "education.school.uniforms",
     "any": ["school uniform", "school uniforms", "uniform policy", "wear uniforms", "wear a uniform",
             "wearing uniforms", "uniforms in school", "uniforms at school"],
     "also": [["benefit*", "pros", "cons", "advantage*", "disadvantage*", "good idea", "good or bad", "should",
               "why", "debate", "argument*", "for and against", "opinion", "better", "worth"]],
     "not": ["work uniform*", "nurse", "nurses", "scrubs", "sports uniform*", "team uniform*", "jersey*",
             "military", "police", "soldier*", "wedding", "office dress code", "work dress code", "business casual",
             "restaurant", "party"],
     "answers": ["Supporters say school uniforms cut morning decisions and clothing costs, ease pressure over brands "
                 "and make outsiders easy to spot on campus. Critics say they limit self-expression, and studies show "
                 "little clear effect on grades or behavior. Many schools settle on a simple dress code, like "
                 "solid-color polos and khakis. Is your school thinking of bringing them in?"]},
]
