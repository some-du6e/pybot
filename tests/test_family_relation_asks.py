"""Everyday family asks by relation (pybot/knowledge/family/relation_asks.py) and the wider triggers of
teen distance, step-siblings, teen siblings who clash and rainy days for the whole family. All messages
are invented, not eval prompts."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=4).respond(msg).note or ""


class FamilyRelationAsksTest(unittest.TestCase):
    def test_routes(self):
        cases = [
            ("My in-laws keep dropping by on Saturday mornings without warning. How do I handle it?",
             "family.visits.drop_ins"),
            ("My dad pops over unannounced at least three times a week.", "family.visits.drop_ins"),
            ("Our grown son moved back home after losing his job. What rules should we set?",
             "family.adult_child.moved_back"),
            ("I just graduated and I'm moving back in with my mom. How do I make it work?",
             "family.adult_child.moving_back_in"),
            ("My best friend asked me to be her matron of honor. What are my duties?",
             "family.wedding.maid_of_honor"),
            ("My brother asked me to be his best man. What are my responsibilities?", "family.wedding.best_man"),
            ("I lost my temper with my daughter over homework. Should I apologize?",
             "family.parenting.saying_sorry"),
            ("How often should I check in on my mom now that she lives alone?", "family.parents.how_often_contact"),
            ("My kids are glued to their phones during family meals. Any ideas?", "family.meals.phones_at_table"),
            ("Can I bring my girlfriend to our family Christmas this year?", "family.gathering.new_partner"),
            ("Does positive parenting actually work for strong-willed kids?", "family.parenting.gentle"),
            ("My grandpa is 91 and has had two fender benders. How do we get him to give up the keys?",
             "family.aging_parent.driving"),
            ("My 15 year old daughter barely talks to me at dinner. How do I reconnect with her?",
             "family.parenting.teen_distance"),
            ("I don't really get along with my new stepbrother. What can I do?", "family.step.child_side"),
            ("Our two teens can't stand each other right now. Is that normal?", "family.siblings.fighting"),
            ("It's going to rain all day Saturday. Any indoor games the whole family can play?",
             "family.kids.indoor_day"),
        ]
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        cases = [
            ("My dad and I both noticed a drop in blood pressure in the mornings. Is it genetic?",
             "family.visits.drop_ins"),
            ("Can I drop by the passport office without an appointment?", "family.visits.drop_ins"),
            ("Who's the best man for the job, a plumber or an electrician?", "family.wedding.best_man"),
            ("What should the best man wear to a summer wedding?", "family.wedding.best_man"),
            ("How do I write a funny maid of honor speech?", "family.wedding.maid_of_honor"),
            ("How do I teach my kids to apologize to each other?", "family.parenting.saying_sorry"),
            ("How often should I take my cat to the vet?", "family.parents.how_often_contact"),
            ("Can you recommend an app for planning family dinners on my tablet?", "family.meals.phones_at_table"),
            ("Should I bring my boyfriend to my cousin's wedding?", "family.gathering.new_partner"),
            ("My teen is learning to drive. How many hours of practice does she need?",
             "family.aging_parent.driving"),
            ("How do I get my dad to stop driving so fast?", "family.aging_parent.driving"),
            ("I want to move back home to Ireland after ten years abroad. What should I plan?",
             "family.adult_child.moving_back_in"),
            ("My son wants to move back in with his dad. What should I do?", "family.adult_child.moved_back"),
            ("My dog gets bored on rainy days. How do I keep him busy?", "family.kids.indoor_day"),
        ]
        for msg, avoid in cases:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), avoid)


if __name__ == "__main__":
    unittest.main()
