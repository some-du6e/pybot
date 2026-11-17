"""Education: school holidays, talent shows, prom, fundraisers and education pairs
(pybot/knowledge/education/school_holidays.py, fundraisers.py, pybot/compare/education.py), and
the fixes that stop other areas taking school asks. All messages are invented, not eval prompts."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=3).respond(msg).note or ""


class SchoolHolidaysTest(unittest.TestCase):
    def test_each_holiday_gets_its_own_ideas(self):
        cases = [
            ("My second graders are so excited for Halloween. What can we do in class?", "education.holidays.halloween"),
            ("Any ideas for a Halloween party at my son's elementary school?", "education.holidays.halloween"),
            ("I teach fourth grade. Fun Thanksgiving activities for the week before the break?",
             "education.holidays.thanksgiving"),
            ("I'm the room parent for the Christmas party at school. What games should we play?",
             "education.holidays.christmas"),
            ("Our classroom winter party is next Friday. Any ideas for crafts?", "education.holidays.christmas"),
            ("How can I make Valentine's Day fun for my students without leaving anyone out?",
             "education.holidays.valentines"),
            ("My kindergarten class wants to build leprechaun traps. Any other St. Patrick's Day ideas?",
             "education.holidays.st_patricks"),
            ("What are some Easter activities for a preschool classroom?", "education.holidays.easter_spring"),
            ("Our school wants to do something for Earth Day. Any project ideas?", "education.holidays.earth_day"),
            ("I'm a middle school teacher. How can my class celebrate Black History Month?",
             "education.holidays.black_history_month"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_holiday_asks_outside_school_stay_away(self):
        for msg in ["What should I cook for Thanksgiving dinner this year?",
                    "We're having a Halloween party for the kids at home. Any games?",
                    "What should I dress up as for Halloween at school?",
                    "What Christmas gift should I get for my daughter's teacher?",
                    "What's a romantic Valentine's Day idea for my girlfriend?",
                    "When does Thanksgiving break start at my school?",
                    "What are some fun Christmas activities for the whole family?"]:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("education.holidays."), note(msg))

    def test_no_holiday_named_keeps_the_general_list(self):
        self.assertEqual(note("What fun things can a class do at school during the holidays?"),
                         "edu.school_holiday_activities")


class ShowsAndPromTest(unittest.TestCase):
    def test_talent_show(self):
        self.assertEqual(note("I want to enter my school's talent show but I don't know what to do. Ideas?"),
                         "education.show.talent_acts")
        self.assertEqual(note("Our PTA is putting on a talent show in May. How should we organize it?"),
                         "education.show.talent_organize")
        self.assertFalse(note("Who do you think will win the talent show on TV?").startswith("education.show."))

    def test_prom(self):
        self.assertEqual(note("My junior prom is next month. How should I prepare?"), "education.school.prom_tips")
        for msg in ["What kind of dress should I wear to prom?", "How do I ask someone to prom?"]:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), "education.school.prom_tips")


class FundraisersTest(unittest.TestCase):
    def test_fundraiser_kinds(self):
        cases = [
            ("We're having a bake sale at school on Friday. What should I bring?", "education.fund.bake_sale"),
            ("What baked goods sell best at a bake sale?", "education.fund.bake_sale"),
            ("Our robotics club needs to raise money for a competition. Any ideas?", "education.fund.club_team_trip"),
            ("The senior class is fundraising for our trip to Washington. What works best?",
             "education.fund.club_team_trip"),
            ("I'm on the PTO and we want to raise funds for the school library. Suggestions?",
             "education.fund.elementary"),
            ("I'm a teacher. How can I get funding for my classroom?", "education.fund.classroom"),
            ("I'm in charge of the fundraiser for our school this spring. How do I make it go well?",
             "education.fund.organize"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_plain_school_fundraiser_keeps_the_topic_list(self):
        self.assertEqual(note("Do you have any good ideas for a school fundraiser?"), "edu.fundraiser")

    def test_fundraisers_outside_school(self):
        for msg in ["Our team at work wants to run a charity fundraiser. Any ideas?",
                    "How do I raise money for my small business?",
                    "I'm raising money for my neighbor's medical bills. Where do I start?"]:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("education.fund."), note(msg))


class OtherAreasStayOutTest(unittest.TestCase):
    def test_school_asks_no_longer_go_elsewhere(self):
        self.assertEqual(note("As a teacher, what icebreakers work on the first day of school?"),
                         "education.teach.icebreakers")
        self.assertEqual(note("I'm applying to colleges. Who should I ask to write my letters of recommendation?"),
                         "education.class.ask_recommendation")
        self.assertFalse(note("How much does a substitute teacher get paid?").startswith("food."))
        self.assertFalse(note("I didn't get into my dream college. What now?").startswith("sleep."))

    def test_widened_triggers(self):
        self.assertEqual(note("I'm a teacher. How do I differentiate instruction for a mixed class?"),
                         "education.teach.differentiation")
        self.assertEqual(note("I'm stuck in a group project where one guy does nothing. What do I do?"),
                         "education.write.group_project")
        self.assertEqual(note("My daughter is off for the summer. How do I keep her learning?"),
                         "education.parents.summer_learning")


class EducationPairsTest(unittest.TestCase):
    def test_pairs(self):
        cases = [
            ("How is a salutatorian different from a valedictorian?", "edu.valedictorian_salutatorian"),
            ("Which is better for learning Spanish, Duolingo or Babbel?", "edu.duolingo_babbel"),
            ("Should I pay for Rosetta Stone or just use Duolingo?", "edu.duolingo_rosetta"),
            ("What's the difference between Coursera and Udemy?", "edu.coursera_udemy"),
            ("Is edX better than Coursera?", "edu.coursera_edx"),
            ("Quizlet vs Anki: which one is better for studying?", "edu.quizlet_anki"),
            ("How is a Montessori school different from a Waldorf school?", "edu.montessori_waldorf"),
            ("What's the difference between a PTA and a PTO?", "edu.pta_pto"),
            ("Is a flipped classroom the same as blended learning?", "edu.flipped_blended"),
            ("What's the difference between inquiry-based and project-based learning?", "edu.inquiry_project"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_salutatorian_has_its_own_definition(self):
        self.assertEqual(note("What is a salutatorian?"), "glossary.def:salutatorian")
        self.assertIn("second", Bot(seed=3).respond("What is a salutatorian?").text)

    def test_stem_education(self):
        self.assertEqual(note("What does STEM education mean?"), "glossary.def:stem")


if __name__ == "__main__":
    unittest.main()
