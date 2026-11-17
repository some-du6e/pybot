"""Education: knowledge entries for study, exam, school, college, teaching and writing asks, and the
glossary terms for named methods, platforms and school terms (pybot/knowledge/education/,
pybot/glossary/education_*.py). Messages are written fresh, not taken from the eval sets."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=3).respond(msg).note or ""


class EducationKnowledgeTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def check_not_prefix(self, cases, prefix):
        for msg in cases:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith(prefix), note(msg))

    def test_exams(self):
        self.check([
            ("My mind always goes blank during exams. How do I stop panicking?", "education.exams.test_anxiety"),
            ("I have my chemistry final on Friday and I'm so nervous about it. Help!",
             "education.exams.test_anxiety"),
            ("Is it a bad idea to pull an all-nighter before my biology exam?", "education.exams.cramming"),
            ("I'm in 9th grade. What's the best way to prepare for an algebra test?", "education.exams.math_test"),
            ("Any advice on how to review for a US history exam?", "education.exams.history_test"),
            ("How should I get ready for a physics exam next week?", "education.exams.science_test"),
            ("My teacher gives us a vocabulary quiz every Friday. How do I learn the words faster?",
             "education.exams.vocab_test"),
            ("Do you have any strategies for multiple choice tests?", "education.exams.multiple_choice"),
            ("My professor is giving an open-book exam. Do I still need to study?", "education.exams.open_book"),
            ("I'm taking the SAT in March. What are the best free resources to prep?", "education.exams.sat_act"),
            ("I want to raise my ACT score before applying. Where do I start?", "education.exams.sat_act"),
            ("I'm applying to law school. How should I study for the LSAT?", "education.exams.admission_tests"),
            ("What books should I use to prep for the MCAT?", "education.exams.admission_tests"),
        ])

    def test_sat_and_act_get_their_own_advice(self):
        self.assertIn("Bluebook", Bot(seed=3).respond("I'm taking the SAT in March. How should I prepare?").text)
        self.assertIn("act.org", Bot(seed=3).respond("How do I prepare for the ACT test?").text)

    def test_study_habits(self):
        self.check([
            ("How much time should I spend studying each day in college?", "education.study.how_long"),
            ("Do you think it's better to study late at night or early in the morning?",
             "education.study.best_time"),
            ("Is lo-fi music good to listen to while studying?", "education.study.music"),
            ("I keep getting distracted by my phone when I'm trying to study. What should I do?",
             "education.study.focus"),
            ("I always put off my assignments until the last day. How do I stop procrastinating?",
             "education.study.motivation"),
            ("I'm thinking about starting a study group with classmates. How do we make it work?",
             "education.study.study_group"),
            ("Where can I find a good tutor for college statistics?", "education.study.tutor"),
            ("What's the most effective way to use flashcards for biology?", "education.study.flashcards"),
            ("How do I create a mind map for my history notes?", "education.study.mind_map"),
            ("I keep forgetting physics equations. How can I memorize them?", "education.study.formulas"),
            ("I'm a sophomore and I really want to bring my grades up this semester. Any advice?",
             "education.study.grades"),
            ("I'm taking four AP classes and working weekends. How do I manage my time?",
             "education.study.balance"),
        ])

    def test_school_life(self):
        self.check([
            ("Starting 7th grade soon. What supplies do I need for school?", "education.school.supplies"),
            ("Tomorrow is my first day of middle school and I'm scared. Any advice?", "education.school.first_day"),
            ("Our parent-teacher conference is on Thursday. What questions should I ask?",
             "education.school.parent_teacher_conference"),
            ("What should I expect at curriculum night at my daughter's school?",
             "education.school.back_to_school_night"),
            ("My son needs an idea for a science fair project. Can you suggest some?",
             "education.school.science_fair"),
            ("We're planning field day for our elementary school. What games work well?",
             "education.school.field_day"),
            ("We need ideas for themed days for our school's spirit week.", "education.school.spirit_week"),
            ("Where should I take my 4th graders on a field trip this spring? Any ideas?",
             "education.school.field_trip"),
            ("As a parent, how can I get more involved at my son's school?", "education.school.volunteer"),
            ("Should students have to wear uniforms at school? What are the pros and cons?",
             "education.school.uniforms"),
        ])

    def test_conference_answer_fits_who_is_asking(self):
        teacher = Bot(seed=3).respond("I'm a teacher and I have parent-teacher conferences next week. Any tips?")
        parent = Bot(seed=3).respond("I have a parent-teacher conference for my son next week. Any tips?")
        self.assertIn("parents", teacher.text)
        self.assertIn("my child", parent.text)

    def test_college(self):
        self.check([
            ("I'm a junior. When should I start applying to colleges and what do I need?",
             "education.college.apply"),
            ("I have no idea what to write my personal statement about. Any tips?", "education.college.essay"),
            ("How can I find scholarships to help pay for college?", "education.college.scholarships"),
            ("When is the deadline to fill out the FAFSA?", "education.college.fafsa"),
            ("I got into three schools. How do I decide between colleges?", "education.college.choose"),
            ("We're going on campus tours next month. What should I ask?", "education.college.visit"),
            ("Can you give me a packing list for my college dorm?", "education.college.dorm"),
            ("Is a gap year worth it before university?", "education.college.gap_year"),
            ("Is starting at a community college a good idea if I want to save money?",
             "education.college.community_college"),
            ("I'm undecided and I don't know how to pick a major. Help!", "education.college.major"),
            ("I'm starting college in the fall. Any advice for freshman year?", "education.college.first_year"),
            ("Are AP classes worth taking if I want to get into a good college?", "education.college.ap_classes"),
            ("What GPA do I need to get into a competitive university?", "education.college.gpa"),
        ])

    def test_gpa_calculation_gets_the_method(self):
        self.assertIn("A = 4", Bot(seed=3).respond("How do you calculate a weighted GPA?").text)

    def test_teaching(self):
        self.check([
            ("I'm a first-year teacher and my class is out of control. How do I manage them?",
             "education.teach.classroom_management"),
            ("What are some good digital tools for teaching middle school science?", "education.teach.technology"),
            ("I teach a mixed ability class. How do I challenge my advanced students?",
             "education.teach.differentiation"),
            ("Do you know any fun getting-to-know-you activities for my students?", "education.teach.icebreakers"),
            ("We're considering homeschooling our daughter next year. Where do we begin?",
             "education.teach.homeschool"),
            ("I'm a student teacher. How do I write a good lesson plan?", "education.teach.lesson_plan"),
        ])

    def test_writing(self):
        self.check([
            ("Can you help me come up with a strong thesis for my essay on climate change?",
             "education.write.thesis"),
            ("I have to do a book report on Charlotte's Web. How should I structure it?",
             "education.write.book_report"),
            ("What sections go in a chemistry lab report?", "education.write.lab_report"),
            ("How do I cite a website in APA style?", "education.write.cite"),
            ("One person in my group project isn't doing anything. How do I handle it?",
             "education.write.group_project"),
            ("My handwriting is so messy that my teacher can't read it. How do I fix it?",
             "education.write.handwriting"),
            ("What are some ways to build a bigger vocabulary for essays?", "education.write.vocabulary"),
            ("I'm terrible at spelling. How can I get better?", "education.write.spelling"),
            ("My English teacher wants us to annotate our novels. How do I do it well?",
             "education.write.annotate"),
        ])

    def test_careers_and_parents(self):
        self.check([
            ("I want to become a nurse. What classes should I take in high school?", "education.careers.subjects"),
            ("Which subjects matter most if I want a career in business?", "education.careers.subjects"),
            ("I'm a mom and my son is falling behind in school. What should I do?",
             "education.parents.struggling"),
            ("How do I motivate my teenager to study for his exams?", "education.parents.motivate"),
            ("We just moved. How do we go about choosing a school for our kids?",
             "education.parents.choose_school"),
            ("How can I keep my kids learning over the summer?", "education.parents.summer_learning"),
        ])
        self.assertIn("calculus", Bot(seed=3).respond(
            "I want to be an engineer. What subjects should I focus on?").text)

    def test_graduation_memorizing_planning_reading(self):
        self.check([
            ("Where does the tradition of wearing caps and gowns at graduation come from?",
             "education.graduation.cap_and_gown"),
            ("How did the tradition of tossing caps at graduation start?", "education.graduation.throw_caps"),
            ("I'm finishing my PhD. What does the hood mean at commencement?", "education.graduation.hood"),
            ("Why is Pomp and Circumstance always played at graduations?", "education.graduation.pomp"),
            ("I was chosen to give the commencement speech. How do I write a good one?",
             "education.graduation.speech"),
            ("We're hosting a graduation party for our son in June. Any fun ideas?", "education.graduation.party"),
            ("I got a lead role in the musical and can't remember my lines. Help!", "education.memorize.lines"),
            ("How do I memorize a five-minute presentation for class?", "education.memorize.speech"),
            ("Any tricks for learning the elements of the periodic table?", "education.memorize.periodic_table"),
            ("I have to recite a poem in front of the class. How do I learn it by heart?",
             "education.memorize.poem"),
            ("Finals week is coming and I have four exams. How should I plan my studying?",
             "education.plan.study_plan"),
            ("My history research project is due next month. How do I plan it out?", "education.plan.project_steps"),
            ("My locker is always a mess of papers. How do I keep it organized for school?",
             "education.plan.backpack"),
            ("We're reading Macbeth in English class and I don't understand it. Any tips?",
             "education.reading.shakespeare"),
            ("Our summer reading list has three long novels and I can't finish them. Any advice?",
             "education.reading.long_novel"),
            ("How do I analyze a poem for my English homework?", "education.reading.poetry"),
            ("I always get stuck on story problems in math. How do I solve them?",
             "education.reading.word_problems"),
            ("My professor goes so fast that I can't keep up with taking notes. What should I do?",
             "education.reading.fast_lectures"),
            ("I'm a slow reader and it takes me forever to finish my assignments. How can I read faster?",
             "education.reading.speed"),
        ])

    def test_student_life_and_events(self):
        self.check([
            ("I want to start a chess club at my high school. Where do I begin?", "education.student.start_club"),
            ("I'm running for class president. Do you have any campaign ideas?",
             "education.student.student_council"),
            ("Some kids at school keep making fun of me. What should I do?", "education.student.bullied"),
            ("I'm thinking about doing a semester abroad in Japan. How do I plan it?",
             "education.student.study_abroad"),
            ("What are some good summer programs for high school students interested in science?",
             "education.student.summer_programs"),
            ("Can you recommend a good STEM kit for a 9-year-old?", "education.student.science_kits"),
            ("What's a nice gift for my daughter's teacher at the end of the year?",
             "education.school.teacher_appreciation"),
            ("We're planning prom. Do you have any theme ideas?", "education.school.dance_theme"),
            ("Our PTA is running a school carnival. What booths should we have?", "education.school.carnival"),
            ("How can my class celebrate the 100th day of school?", "education.school.hundredth_day"),
            ("What fun things can I do with my class on the last day of school?", "education.school.last_day"),
        ])

    def test_statement_asks_get_a_definition(self):
        self.check([
            ("I'm a teacher and I'm interested in learning more about universal design for learning.",
             "glossary.about:universal design for learning"),
            ("I'm curious about the Socratic method.", "glossary.about:socratic method"),
        ])
        # A statement followed by its own question is answered as that question.
        self.assertNotEqual(note("I'm interested in learning more about the Socratic method. Where can I take a "
                                 "course on it?"), "glossary.about:socratic method")

    def test_more_near_misses(self):
        self.check_not_prefix([
            "I can't remember anything my doctor said at my appointment. Any tips?",
            "We're going to Carnival in Rio next year. Any tips?",
            "I'm writing a poem for my wife's birthday. Any ideas?",
            "My work project is way behind schedule. How do I break it into smaller tasks?",
            "What are some good books about Shakespeare's life?",
            "How do I organize the files on my laptop?",
            "My boss is mean to me. What should I do?",
            "I'm interested in learning Spanish.",
        ], "education.")

    def test_classroom_and_parent_asks(self):
        self.check([
            ("When do you move your tassel at graduation?", "education.graduation.tassel"),
            ("I teach second grade. Do you know a good class reward system?", "education.teach.rewards"),
            ("How can I get my students excited about reading?", "education.teach.encourage_reading"),
            ("I spend every weekend grading essays. How can I grade papers faster?", "education.teach.grading"),
            ("My students never participate in class discussions. How can I change that?",
             "education.teach.participation"),
            ("What's a fun way to teach fractions to my third grade class?", "education.teach.fractions"),
            ("My daughter is struggling with her multiplication facts. Any tricks to learn them?",
             "education.teach.times_tables"),
            ("I want to set up a reading corner in my classroom on a budget. Any tips?",
             "education.teach.class_library"),
            ("I'm too shy to ask questions in class. How do I get more confident?", "education.class.raise_hand"),
            ("I was sick all week. How do I ask my professor for more time on my paper?",
             "education.class.extension"),
            ("What's the right way to email my professor about a grade?", "education.class.email_professor"),
            ("I bombed my chemistry test. How do I recover?", "education.class.failed_test"),
            ("Where can I find free or cheaper textbooks for college?", "education.class.textbooks"),
            ("Which foreign language should I take in high school?", "education.class.which_language"),
            ("Where can I find reliable sources for my history paper?", "education.write.sources"),
            ("How do I end my essay with a strong conclusion?", "education.write.conclusion"),
            ("I can't start my essay, it's due tomorrow and I have writer's block!", "education.write.writers_block"),
            ("My son has ADHD and homework takes hours. What can I do?", "education.parents.adhd"),
            ("My daughter is bored in school because the work is too easy. What should we do?",
             "education.parents.gifted"),
            ("What's the best way to talk to the teacher about a problem my son is having?",
             "education.parents.talk_to_teacher"),
            ("At what age do kids usually learn to read? My son is 4.", "education.parents.learn_to_read"),
        ])
        self.check_not_prefix([
            "I need to catch up on work after my vacation. Any tips?",
            "My son wants to add a class at school. How does that work?",
            "I want to buy hair extensions. Any tips?",
            "How do I make a tassel keychain?",
            "I'm planning a trip to Latin America. Any tips?",
            "My boss gives rewards to the best employees. Is that fair?",
        ], "education.")

    def test_glossary_terms(self):
        self.check([
            ("I'm a teacher. Can you explain what Bloom's taxonomy is?", "glossary.def:bloom's taxonomy"),
            ("I read about the jigsaw method for group work. What is it?", "glossary.it:jigsaw method"),
            ("What does summative assessment mean?", "glossary.def:summative assessment"),
            ("Have you heard of Kahoot? My teacher uses it.", "glossary.heard:kahoot"),
            ("My kids' school uses ClassDojo. What is it?", "glossary.it:classdojo"),
            ("Have you heard of Khan Academy Kids?", "glossary.heard:khan academy kids"),
            ("What is the Leitner system?", "glossary.def:leitner system"),
            ("What is a Pell Grant?", "glossary.def:pell grant"),
            ("What does magna cum laude mean?", "glossary.def:latin honors"),
            ("I keep hearing about homecoming. What is it?", "glossary.it:homecoming"),
            ("What's an annotated bibliography?", "glossary.def:annotated bibliography"),
            ("My teacher asked us to write an argumentative essay. What is that?",
             "glossary.it:argumentative essay"),
            ("I want to try the blurting method for revision. How does it work?", "glossary.it:blurting"),
        ])

    def test_glossary_senses(self):
        # The school sense needs school words; the plain sense answers otherwise.
        self.assertIn("for sale", Bot(seed=3).respond("What is an open house when you're selling a home?").text)
        self.assertIn("classrooms", Bot(seed=3).respond("My son's school is having an open house. What is an open house?").text)
        self.assertIn("poem", Bot(seed=3).respond("What is an epic in literature?").text)
        self.assertIn("library app", Bot(seed=3).respond("Have you heard of Epic? My kids read on it.").text)
        # "taking notes" is not music
        self.assertEqual(note("I heard about the charting method for taking notes. What is it?"),
                         "glossary.it:charting method")
        # A one-word name with only school senses stays quiet without school words.
        self.assertFalse(note("We put up scaffolding to paint the house. What is scaffolding?").startswith(
            "glossary.def:scaffolding"))

    def test_near_misses_stay_out(self):
        self.check_not_prefix([
            "I can't focus at work because my coworkers are loud. Any tips?",
            "I need to cram all my clothes into one carry-on. Any tips?",
            "I'm nervous about my driving test tomorrow. Any advice?",
            "How do I balance my bank account?",
            "I'm looking for music to listen to while running.",
            "My boss won't stop talking during meetings. How do I handle it?",
            "What is the best formula for my newborn?",
            "I'm taking a year off work to travel. Is that a good idea?",
            "I'm a nurse looking for comfortable work uniforms.",
            "What's the best time to work out, morning or night?",
            "How many hours a week should I exercise?",
            "My toddler won't listen to me. What should I do?",
            "Can a tailor take in my dress before the wedding?",
            "I want to learn to make bread from scratch. Where do I start?",
        ], "education.")
        self.check_not_prefix(["I'm a student thinking about computer science. Which classes should I take in "
                               "high school?"], "fashion.")


if __name__ == "__main__":
    unittest.main()
