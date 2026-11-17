"""Education: platform verdicts, classroom ideas, student skills and majors for a career
(pybot/knowledge/education/platform_verdicts.py, classroom_ideas.py, student_skills.py, majors.py).
All messages are invented, not eval prompts."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


def note(msg):
    return reply(msg).note or ""


class VerdictTest(unittest.TestCase):
    def test_verdicts(self):
        cases = [
            ("My manager suggested Coursera. Is it actually worth paying for?", "education.verdict.coursera"),
            ("Are Udemy courses any good for learning Excel?", "education.verdict.udemy"),
            ("Is edX legit?", "education.verdict.edx"),
            ("Would you recommend Skillshare for learning illustration?", "education.verdict.skillshare"),
            ("Is Duolingo good enough to become fluent in French?", "education.verdict.duolingo"),
            ("How much does Rosetta Stone cost, and is it effective?", "education.verdict.rosetta_stone"),
            ("Is Khan Academy useful for adults relearning algebra?", "education.verdict.khan_academy"),
            ("Is Khan Academy Kids good for a four year old?", "education.verdict.khan_academy_kids"),
            ("My nephew loves Prodigy. Is it a good way to practice math?", "education.verdict.prodigy"),
            ("Is Quizlet Plus worth it for a nursing student?", "education.verdict.quizlet"),
            ("Is a MasterClass subscription worth the money?", "education.verdict.masterclass"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_definitions_and_pairs_keep_their_modules(self):
        self.assertEqual(note("What is Skillshare?"), "glossary.def:skillshare")
        self.assertEqual(note("Is Babbel better than Duolingo?"), "edu.duolingo_babbel")

    def test_everyday_words_are_not_platforms(self):
        for msg in ["My daughter is brilliant at science. Is a tutor worth it?",
                    "Is it worth taking my child prodigy to a music school?",
                    "Is The Prodigy's first album worth buying?"]:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("education.verdict."), note(msg))


class ClassroomIdeasTest(unittest.TestCase):
    def test_teacher_asks(self):
        cases = [
            ("I teach sixth grade science. How could I gamify my lessons?", "education.teach.gamification"),
            ("My fourth graders think math is boring. How do I make it more fun?", "education.teach.math_fun"),
            ("As a teacher, what are some ways to check for understanding besides tests?",
             "education.teach.assessment"),
            ("I'm an ESL teacher. How can I help my students learn new vocabulary?", "education.teach.vocabulary"),
            ("I'm a teacher and two students in my class have ADHD. How do I support them?", "education.teach.adhd"),
            ("What are the requirements to become a substitute teacher?", "education.teach.become_substitute"),
            ("I'm substitute teaching for the first time on Monday. Any tips?", "education.teach.substitute_day"),
            ("I'm a first year teacher and I'm exhausted. How do I keep going?", "education.teach.burnout"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_parent_gets_home_math_ideas(self):
        self.assertIn("board and card games", reply("How can I make math fun for my son at home?").text)

    def test_near_misses(self):
        for msg in ["I hate math. How am I supposed to pass calculus?",
                    "I want to grow my vocabulary for work emails. Any tips?",
                    "My daughter has ADHD and struggles with homework. What can I do?",
                    "How can I gamify my workouts?",
                    "I'm burned out at my accounting job. What should I do?"]:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("education.teach."), note(msg))


class StudentSkillsTest(unittest.TestCase):
    def test_student_asks(self):
        cases = [
            ("I think I'm an auditory learner. What's the best way for me to study for finals?",
             "education.study.learning_style"),
            ("My teacher keeps asking for the main idea of a passage. How do I find it?",
             "education.reading.main_idea"),
            ("My daughter starts high school in the fall. How can I help her get ready?",
             "education.parents.new_school_level"),
            ("I'm a freshman in college and feel lonely. How do I make friends on campus?",
             "education.student.make_friends"),
            ("How do I get more organized with my classes this semester?", "education.study.organized"),
            ("What does my kid need to pack for a field trip to the zoo?", "education.school.field_trip_pack"),
            ("Can you recommend some study apps for a 15 year old?", "education.apps.teens"),
            ("I keep falling behind in my online course. How do I stay motivated?",
             "education.study.online_classes"),
            ("What happens at a speech and debate tournament?", "education.student.debate"),
            ("My son made the school spelling bee. How should he practice?", "education.student.spelling_bee"),
            ("What's the history of summer break? Why do schools have it?", "education.school.summer_break_why"),
            ("Am I too old to learn French at 50?", "education.languages.best_age"),
            ("I'm 45 and want to go back to college to finish my degree. How should I start?",
             "education.student.adult_learner"),
            ("My professor is unfair to me and I don't know what to do.", "education.student.teacher_conflict"),
            ("How can my kids keep learning over winter break without it feeling like school?",
             "education.parents.break_learning"),
            ("What are good websites to learn art history?", "education.resources.art_history"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_learning_styles_get_their_own_advice(self):
        self.assertIn("aloud", reply("I'm an auditory learner. How should I study?").text)
        self.assertIn("mind maps", reply("I'm a visual learner. How should I study?").text)

    def test_parent_of_a_child_with_a_teacher_problem(self):
        self.assertIn("your child", reply("My daughter's teacher is really mean to her. What should I do?").text)

    def test_near_misses(self):
        for msg in ["I have a presentation for a client at work tomorrow. Any tips?",
                    "What is a visual learner?",
                    "I moved to a new city for work and have no friends. How do I meet people?",
                    "How do I organize my kitchen cabinets?",
                    "Where should we go for spring break this year?",
                    "My teacher says I have a problem with commas. How do I fix that?"]:
            with self.subTest(msg=msg):
                got = note(msg)
                self.assertFalse(got.startswith("education.study.learning_style")
                                 or got.startswith("education.student.")
                                 or got.startswith("education.study.organized")
                                 or got.startswith("education.parents.break_learning"), got)


class MoreSchoolAsksTest(unittest.TestCase):
    def test_more_asks(self):
        cases = [
            ("I work full time. What's a good platform for online courses I can do on my own time?",
             "education.online.flexible"),
            ("My son starts kindergarten next week. What should go in his backpack?",
             "education.school.first_day_pack"),
            ("Our school suggested a 504 plan for my daughter. What is it?", "glossary.it:504 plan"),
            ("How is a 504 plan different from an IEP?", "edu.iep_504"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_a_mom_asking_for_herself_is_not_an_elder(self):
        self.assertFalse(note("I'm a working mom and want to learn coding online. Where should I start?")
                         .startswith("technology.howto.helping_elders"))
        self.assertEqual(note("How can I teach my grandma to use her tablet?"), "technology.howto.helping_elders")


class SchoolDaysTest(unittest.TestCase):
    def test_school_days(self):
        cases = [
            ("Picture day is tomorrow. How can my son look his best?", "education.school.picture_day"),
            ("I was invited to speak at my daughter's career day. What should I bring?", "education.school.career_day"),
            ("What happens at a high school awards night? Should I bring flowers?",
             "education.school.awards_ceremony"),
            ("It's my first time going to a band concert at my son's school. What should I expect?",
             "education.school.concert"),
            ("What's a pep rally?", "glossary.def:pep rally"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_more_student_and_teacher_asks(self):
        cases = [
            ("Where can I learn illustration online as a beginner?", "education.resources.design"),
            ("My second grader has trouble reading and is falling behind. How can I help?",
             "education.parents.reading_struggles"),
            ("Should I live on campus or off campus my sophomore year?", "education.college.housing"),
            ("How can I become a better writer for my college essays?", "education.write.better_writer"),
            ("As a teacher, how do I keep parents informed without spending hours on email?",
             "education.teach.parent_communication"),
            ("Tomorrow is my first lecture in college and I'm anxious. Any advice?", "education.school.first_day"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        for msg in ["How much do school pictures cost this year?",
                    "I'm a recruiter heading to a career fair. Any tips?",
                    "I'm struggling with reading sheet music for piano.",
                    "Where can I park on campus for the game?",
                    "How do I hire a designer to make a logo for my business?",
                    "I'm nervous about performing a solo in the school concert."]:
            with self.subTest(msg=msg):
                got = note(msg)
                self.assertFalse(got in ("education.school.picture_day", "education.school.career_day",
                                         "education.parents.reading_struggles", "education.college.housing",
                                         "education.resources.design", "education.school.concert"), got)


class MethodTermsTest(unittest.TestCase):
    def test_named_methods(self):
        cases = [
            ("I read about the peg system for memorizing lists. What is it?", "glossary.it:peg system"),
            ("I keep hearing about Zettelkasten for taking notes. What is it?", "glossary.it:zettelkasten"),
            ("I'm a teacher and I'm interested in learning more about Genius Hour.", "glossary.about:genius hour"),
            ("What is PBIS in schools?", "glossary.def:pbis"),
            ("Our school is starting RTI. What does that mean?", "glossary.it:rti"),
            ("Have you heard of the Orton-Gillingham approach?", "glossary.heard:orton gillingham"),
            ("What is Singapore math?", "glossary.def:singapore math"),
            ("What are number talks in math class?", "glossary.def:number talks"),
            ("Have you heard of the Charlotte Mason method?", "glossary.heard:charlotte mason"),
            ("What is the theory of multiple intelligences?", "glossary.def:multiple intelligences"),
            ("My son's elementary school uses looping. What is it?", "glossary.it:looping"),
            ("Have you heard of word walls?", "education.teach.word_wall"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_boxing_method_is_notes_not_the_sport(self):
        self.assertIn("note-taking", reply("What is the boxing method for taking notes?").text)

    def test_teaching_fallback_does_not_define_the_wrong_method(self):
        self.assertNotIn("In a flipped classroom", reply("I'm a teacher. What is the Tribes method?").text)

    def test_other_senses_of_grit_and_looping(self):
        self.assertNotEqual(note("How do I add grit to sandpaper?"), "glossary.def:grit")
        self.assertNotEqual(note("What does looping mean in music production?"), "glossary.def:looping")


class ResourcesAndPortraitsTest(unittest.TestCase):
    def test_language_resources(self):
        cases = [("Any good books or courses for a beginner learning Python?", "python.org"),
                 ("Where should I start if I want to learn JavaScript?", "javascript.info"),
                 ("I'm looking for tutorials to learn SQL for my job search.", "SQLBolt")]
        for msg, want in cases:
            with self.subTest(msg=msg):
                r = reply(msg)
                self.assertEqual(r.note, "education.resources.coding_language")
                self.assertIn(want, r.text)

    def test_language_near_misses(self):
        for msg in ["Should I learn Python or JavaScript first?", "My Python script throws an error. How do I debug it?",
                    "Where can I buy good java coffee?"]:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), "education.resources.coding_language")

    def test_senior_portrait_attire(self):
        self.assertEqual(note("What do seniors usually wear for their class photos?"),
                         "education.graduation.senior_photo_attire")
        self.assertNotEqual(note("Where should we take my senior portraits?"), "education.graduation.senior_photo_attire")


class MajorsTest(unittest.TestCase):
    def test_major_for_career(self):
        cases = [
            ("I want to go to law school someday. What should I major in?", "Law schools accept any major"),
            ("Which undergrad major is best if I want to be a physician?", "Medical schools accept any major"),
            ("What major do future architects usually pick?", "Bachelor of Architecture"),
            ("What should I major in if I want to become an accountant?", "CPA"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                r = reply(msg)
                self.assertEqual(r.note, "education.college.major_for_career")
                self.assertIn(want, r.text)

    def test_no_career_keeps_the_general_answer(self):
        self.assertEqual(note("How do I pick a college major?"), "education.college.major")


if __name__ == "__main__":
    unittest.main()
