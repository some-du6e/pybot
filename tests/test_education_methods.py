"""Education: teaching-method opinion asks (pybot/knowledge/education/methods.py) and the study
asks in study_asks.py. All messages are invented, not eval prompts."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=5).respond(msg).note or ""


class MethodsTest(unittest.TestCase):
    def test_method_opinions(self):
        cases = [
            ("We're trying something new at my school. Is peer tutoring actually effective?",
             "education.method.peer_teaching"),
            ("How can I get my third graders to teach each other? I've read students teaching each other helps.",
             "education.method.peer_teaching"),
            ("Thoughts on collaborative learning for middle schoolers?", "education.method.cooperative"),
            ("I'm thinking of flipping my classroom next semester. Good idea?", "education.method.flipped"),
            ("Does project based learning work for high school chemistry?", "education.method.project_based"),
            ("How do you feel about problem-based learning in nursing school?", "education.method.problem_based"),
            ("Is inquiry based teaching too hard for young students?", "education.method.inquiry"),
            ("My district wants us to do blended learning. Any advice?", "education.method.blended"),
            ("I want to run a Socratic seminar with my 10th graders. How should I set it up?",
             "education.method.socratic"),
            ("Is experiential learning better than lectures?", "education.method.hands_on"),
            ("I'd love to teach outdoors more this spring. Is it worth it?", "education.method.outdoor"),
        ]
        for msg, want in cases:
            self.assertEqual(note(msg), want, msg)

    def test_teacher_group_work(self):
        for msg in ["As a teacher, how do I stop one kid from doing all the work in group projects?",
                    "My pupils never cooperate when I put them in groups. How can they collaborate better?",
                    "What's the best way to set up group work in my classroom?"]:
            self.assertEqual(note(msg), "education.method.group_work", msg)

    def test_group_work_near_misses(self):
        # A student's own group project, a workplace team and siblings keep their answers.
        self.assertEqual(note("Nobody in my group is doing their share of our group project. Help!"),
                         "education.write.group_project")
        self.assertNotEqual(note("I'm a manager. How do I get my team to work together?"), "education.method.group_work")
        self.assertNotEqual(note("My kids argue constantly. How do I get them to work together?"),
                            "education.method.group_work")


class StudyAsksTest(unittest.TestCase):
    def test_reading_focus(self):
        for msg in ["My mind wanders while reading my history chapters. How do I fix that?",
                    "I keep getting distracted when reading. Any tips?",
                    "What are some active reading strategies for college?",
                    "I never retain what I read in my biology textbook."]:
            self.assertIn(note(msg), ("education.reading.active", "education.reading.textbook_focus"), msg)

    def test_homework_pile(self):
        for msg in ["I've got tons of homework due tomorrow and I'm stressed. Where do I start?",
                    "I have so many assignments due this week and feel overwhelmed. How do I get it all done?"]:
            self.assertEqual(note(msg), "education.homework.pile_tonight", msg)
        # A parent or teacher asking about homework load is not the student's plan for tonight.
        self.assertNotEqual(note("How much homework should I give my 4th graders?"), "education.homework.pile_tonight")
        self.assertNotEqual(note("My son has too much homework and he's overwhelmed. What should I do?"),
                            "education.homework.pile_tonight")


class HomeworkSitesTest(unittest.TestCase):
    def test_by_subject(self):
        # technology.apps.homework answers by subject (pybot/knowledge/technology/apps_study.py _HOMEWORK).
        bot = lambda m: Bot(seed=5).respond(m).text
        self.assertIn("Desmos", bot("Can you suggest some websites for my teenager's algebra homework?"))
        self.assertIn("PhET", bot("What are the best sites for chemistry homework help?"))
        self.assertIn("Purdue OWL", bot("Any good tools to help with essay homework?"))
        self.assertNotIn("Which subject", bot("Do you know any good websites for geometry homework?"))

if __name__ == "__main__":
    unittest.main()
