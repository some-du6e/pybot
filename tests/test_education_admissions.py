"""Education: college admissions, senior year and graduation entries
(pybot/knowledge/education/admissions.py, senior_year.py) and the glossary terms in
pybot/glossary/education_more.py. All messages are invented, not eval prompts."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


def note(msg):
    return reply(msg).note or ""


class AdmissionsTest(unittest.TestCase):
    def test_admissions_asks(self):
        cases = [
            ("I'm a junior. What do admissions officers look for in a strong applicant?",
             "education.admissions.what_they_want"),
            ("What matters most in college admissions, grades or essays?", "education.admissions.what_they_want"),
            ("Is applying to 15 colleges too many? How many colleges should a student apply to?",
             "education.admissions.how_many"),
            ("Do colleges care how many clubs you're in?", "education.admissions.activities_matter"),
            ("How much do my grades matter for getting into a good university?", "education.admissions.gpa_matters"),
            ("Is 1250 a good SAT score?", "education.admissions.good_score"),
            ("What ACT score do I need for a state university?", "education.admissions.good_score"),
            ("My SAT score is below average. Should I still send it to test-optional schools?",
             "education.admissions.test_optional"),
            ("Is it a good idea to apply early decision to my top choice?", "education.admissions.early_decision"),
            ("Any tips for the 'why do you want to attend' essay for Michigan?", "education.admissions.why_us_essay"),
            ("I have an alumni interview for Duke next week. How should I prepare?", "education.admissions.interview"),
            ("I was put on the waitlist at my first choice university. Is there anything I can do?",
             "education.admissions.waitlisted"),
            ("My early action application got deferred. What does that mean for me?", "education.admissions.deferred"),
            ("I didn't get into any of my top colleges and I feel like a failure.", "education.admissions.rejected"),
            ("I'm at a community college and want to transfer to a four year school. How do I start?",
             "education.admissions.transfer"),
            ("Do I need a master's degree to be a school counselor, and is it worth it?",
             "education.admissions.grad_school"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_scores_answer_for_the_named_test(self):
        self.assertIn("out of 36", reply("What counts as a good ACT score?").text)
        self.assertIn("out of 1600", reply("What's considered a good SAT score?").text)
        self.assertIn("1520", reply("Are my PSAT scores good if I got a 1100?").text)

    def test_parent_of_a_rejected_student_gets_parent_advice(self):
        self.assertIn("your child", reply("My son got rejected from his dream college. How do I help him?").text)

    def test_near_misses(self):
        for msg in ["We're on a waitlist for a puppy from a breeder. Any advice while we wait?",
                    "I got rejected for a job I really wanted. How do I bounce back?",
                    "I deferred my student loan payments. Was that a mistake?",
                    "How many universities are there in Canada?",
                    "How do I improve my SAT score in two months?",
                    "My daughter is transferring to a new middle school. How can I help?",
                    "How do I transfer money from my bank to my college account?"]:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("education.admissions."), note(msg))


class SeniorYearTest(unittest.TestCase):
    def test_graduation_and_senior_year(self):
        cases = [
            ("I'm walking at graduation next Saturday. What actually happens during the ceremony?",
             "education.graduation.ceremony"),
            ("Is it okay to wear jeans under my graduation gown?", "education.graduation.under_gown"),
            ("What do all the different colors on graduation hoods mean?", "education.graduation.colors"),
            ("What does it mean when a graduate wears a gold cord?", "education.graduation.cords"),
            ("Why do they call graduation commencement?", "education.graduation.commencement_name"),
            ("What are fun senior traditions our class could start?", "education.graduation.senior_traditions"),
            ("What's a nice message to write in my best friend's yearbook?", "education.graduation.yearbook"),
            ("I need a funny senior quote. Any ideas?", "education.graduation.senior_quote"),
            ("What are good locations for senior pictures in a small town?",
             "education.graduation.senior_photo_places"),
            ("Any ideas for decorating my grad cap?", "education.graduation.decorate_cap"),
            ("When do people usually mail graduation invitations?", "education.graduation.announcements"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        for msg in ["What should I wear under my wedding gown?",
                    "How do I decorate my baseball cap?",
                    "What are some good activities for seniors at a nursing home?",
                    "What happens if I fail a class right before graduation?",
                    "What color should my outfit be for senior pictures?",
                    "My laptop charger cord is fraying. Is it safe?"]:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("education.graduation."), note(msg))


class GlossaryTermsTest(unittest.TestCase):
    def test_new_terms(self):
        cases = [
            ("What does test-optional mean for college admissions?", "glossary.def:test optional"),
            ("Have you heard of rolling admission?", "glossary.heard:rolling admission"),
            ("What is a read-a-thon?", "glossary.def:read a thon"),
            ("I'm a teacher. What is backward design?", "glossary.def:backward design"),
            ("My kid's school uses Canvas. What is it?", "glossary.it:canvas"),
            ("Have you heard of Blooket?", "glossary.heard:blooket"),
            ("What is MIT OpenCourseWare?", "glossary.def:mit opencourseware"),
            ("I want to practice my Japanese. Have you heard of HelloTalk?", "glossary.heard:hellotalk"),
            ("My daughter's teacher recommended DreamBox. What is it?", "glossary.it:dreambox"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_other_senses_keep_their_answers(self):
        self.assertIn("cloth", reply("What is a canvas for oil painting?").text)
        self.assertEqual(note("How much is admission to the science museum?"), "shop.admission")


if __name__ == "__main__":
    unittest.main()
