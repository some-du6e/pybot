"""Family friction from the user's side (knowledge/family/friction.py): arguing parents, a partner or a
career the parents disapprove of, a critical relative, a busy parent, a sibling who takes your things,
moving out, hosting in-laws, a letter to a grandparent and attention for each child; plus the wider
triggers for telling kids about a divorce and for a teenage son who won't talk."""

import unittest

from pybot import Bot


class FamilyFrictionTest(unittest.TestCase):
    def respond(self, msg):
        return Bot(seed=4).respond(msg)

    def test_routes(self):
        for msg, entry in [
            ("My mom and dad keep yelling at each other every night. What can I do?", "family.parents_arguing"),
            ("My dad hates my girlfriend. How do I handle this?", "family.parents_disapprove_partner"),
            ("My aunt is always so critical of me at family dinners.", "family.critical_relative"),
            ("My father is too busy to hang out with me. Any ideas?", "family.parent_too_busy"),
            ("My older sister keeps taking my makeup without permission.", "family.sibling_takes_things"),
            ("I'm 19 and want to get my own apartment. How should I tell my mom?",
             "family.moving_out_tell_parents"),
            ("My parents don't support my dream of being a musician.", "family.career_disapproval"),
            ("My in-laws are visiting us next month and I'm nervous.", "family.inlaws.hosting"),
            ("I want to send my nana a letter but I don't know what to write.", "family.letter_to_grandparent"),
            ("With four kids I feel stretched thin. How do I give them individual attention?",
             "family.attention_each_child"),
            ("What's the best way to tell my son we're getting a divorce?", "family.divorce.tell_kids"),
            ("My teenage daughter shuts me out. What should I do?", "family.parenting.teen_distance"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(self.respond(msg).note, entry)

    def test_sibling_loneliness_verdicts(self):
        self.assertTrue(self.respond("Would having a little sister make me feel less lonely?").text.startswith("Often, yes"))
        self.assertTrue(self.respond("Is it true only children are lonelier?").text.startswith("Not really"))
        self.assertNotEqual(self.respond("My brother feels lonely at college. How can I help him?").note,
                            "family.siblings.lonely")

    def test_pronouns_follow_the_relative(self):
        self.assertIn("with him", self.respond("My dad is always working. How can I see him more?").text)
        self.assertIn("Talk to her", self.respond("My sister keeps borrowing my clothes.").text)

    def test_near_misses(self):
        for msg, wrong in [
            ("My parents and I argue about chores all the time.", "family.parents_arguing"),
            ("My brother keeps borrowing money and never pays me back.", "family.sibling_takes_things"),
            ("My parents want me to study engineering. Is that a good major?", "family.career_disapproval"),
            ("Can you explain divorce law in my state?", "family.divorce.tell_kids"),
            ("My mother-in-law criticizes everything I do.", "family.critical_relative"),
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.respond(msg).note, wrong)


if __name__ == "__main__":
    unittest.main()
