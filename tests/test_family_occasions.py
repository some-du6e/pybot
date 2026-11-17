"""Family occasions, pet grief and the other task #148 groups. Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def respond(msg):
    return Bot(seed=3).respond(msg)


class FamilyOccasionsTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(respond(msg).note, want)

    def test_ways_to_celebrate(self):
        self.check([
            ("My daughter-in-law is pregnant! How do families usually celebrate?", "family.occasion.baby_coming"),
            ("Our granddaughter gets christened next month. How should we celebrate it?",
             "family.occasion.baptism"),
            ("My twins have their First Holy Communion in May. Any ideas to make it special?",
             "family.occasion.communion"),
            ("My godson is getting confirmed on Sunday. How can we celebrate?", "family.occasion.confirmation"),
            ("My little sister has her sweet sixteen coming up. How do people celebrate?",
             "family.occasion.sweet_16"),
            ("My grandson's bat mitzvah is in June. What are some common traditions?", "family.occasion.mitzvah"),
            ("My cousin's quinceañera is next month. How do families celebrate?", "family.occasion.quinceanera"),
            ("My aunt and uncle want to renew their vows. How could they celebrate?",
             "family.occasion.vow_renewal"),
            ("My parents finally bought their first home. How can we celebrate?", "family.occasion.new_home"),
            ("My grandma is cancer free after a year of treatment. How should we celebrate?",
             "family.occasion.recovery"),
            ("My husband gets back from deployment next week. How can we welcome him home?",
             "family.occasion.homecoming"),
            ("My dad passed his citizenship test and becomes a citizen in March. How do people celebrate?",
             "family.occasion.citizenship"),
            ("My son passed his driving test! Any fun ways to celebrate?", "family.occasion.license"),
            ("My niece got accepted to her dream university. How can we celebrate?",
             "family.occasion.college_acceptance"),
            ("How do families celebrate Diwali at home?", "family.occasion.diwali"),
            ("We're hosting my in-laws for Chanukah. What are some traditions?", "family.occasion.hanukkah"),
            ("We're having a gender reveal party. Any fun ideas?", "family.occasion.gender_reveal"),
            ("The adoption of our son was finalized today. How should we celebrate?", "family.occasion.adoption"),
            ("My best friend is moving abroad. How can we give her a good send off party?",
             "family.occasion.going_away"),
            ("My kid lost a tooth today. What do you do for the tooth fairy?", "family.occasion.lost_tooth"),
            ("My cousin is getting married in June. What are some ways to celebrate with her?",
             "family.occasion.before_wedding"),
            ("My brother turns 21 next week. How should we celebrate?", "family.occasion.twenty_first"),
        ])

    def test_occasion_near_misses(self):
        for msg in ["What should I wear to a baptism?",
                    "I got my booking confirmation for the party venue. Is that enough?",
                    "How do I make quince jam?",
                    "How do I get my fishing license?",
                    "My son got into trouble at school. How should we handle it?",
                    "We want to adopt a dog. How do we celebrate the first day home?",
                    "My baby is teething. How can I help?",
                    "I'm moving to a new home next month. Any tips for packing?",
                    "My daughter is going to her high school homecoming dance. What should she wear?"]:
            with self.subTest(msg=msg):
                self.assertFalse((respond(msg).note or "").startswith("family.occasion."), respond(msg).note)

    def test_pet_grief(self):
        self.check([
            ("Our rabbit died this morning and my kids are devastated. How do we get through this?",
             "pets.loss.grief"),
            ("We had our dog put to sleep last week and I miss him so much.", "pets.loss.grief"),
            ("How do I cope with losing a cat I had for fifteen years?", "pets.loss.grief"),
        ])
        for msg, note in [("How do I know when it's time to put my old dog down?", "pets.dogs.end_of_life"),
                          ("My old dog is slowing down a lot. What should I expect?", "pets.dogs.getting_old")]:
            with self.subTest(msg=msg):
                self.assertEqual(respond(msg).note, note)
        self.assertNotEqual(respond("My best friend passed away and I'm so sad.").note, "pets.loss.grief")

    def test_family_groups(self):
        self.check([
            ("How can my dad help me get ready for my finals? He wants to help me study.",
             "family.parents.help_studies"),
            ("Are there ways my mom could help me with my schoolwork?", "family.parents.help_studies"),
            ("We're having all the relatives over for Christmas. What are some fun activities?",
             "family.celebrate.holiday_gathering_ideas"),
            ("I'm hosting a New Year's Eve get-together with my extended family. Any party ideas?",
             "family.celebrate.holiday_gathering_ideas"),
            ("I want more quality time with my dad but we're both busy.", "family.parents.closer"),
            ("What's family?", "glossary.def:family"),
            ("My older sister just moved out and the house is so quiet. How do I get used to it?",
             "family.siblings.moved_out"),
            ("Our daughter left for college last week and I can't stop crying. How do I cope?",
             "family.parents.empty_nest"),
            ("My brothers and I need to split the care for our dad after his fall. Where do we start?",
             "family.parents.share_care"),
            ("I live far away from my family and I feel so homesick. Any advice?", "family.missing_family"),
            ("Can we spend more quality time together, my sister and I? We're always busy.",
             "family.siblings.bond"),
            ("What does a ring bearer do?", "glossary.does:ring bearer"),
        ])
        self.assertEqual(respond("I just moved out and my new apartment feels so empty. How do I furnish it?").note,
                         "home.moving.empty_place")
        self.assertEqual(respond("We're going on a family picnic. Any meal ideas?").note, "food.picnic")
        self.assertIn("Thanksgiving", respond("Our whole family gets together for Thanksgiving. What are some "
                                              "fun things to do?").text)
        self.assertNotEqual(respond("How can I help my son with his homework?").note, "family.parents.help_studies")

    def test_kids_classes(self):
        self.check([
            ("Where can my 6 year old take violin lessons? Any good programs?", "family.kids.music_classes"),
            ("We want to sign our kids up for a pottery class. What are the options?", "family.kids.art_classes"),
            ("Are there robotics or programming clubs for teens?", "family.kids.coding_classes"),
            ("Can you suggest a day camp for my daughter this July?", "family.kids.summer_camps"),
            ("My toddler needs swimming lessons. What should I look for in a swim school?",
             "family.kids.swim_lessons"),
            ("Is taekwondo a good class for my shy son?", "family.kids.martial_arts"),
        ])
        for msg in ["My daughter hates her piano lessons. Should I let her quit?",
                    "How do I get my kids to practice their instruments?",
                    "We're going camping with the kids this weekend. What should we pack?",
                    "What age should kids start swimming lessons? Is two too young?"]:
            with self.subTest(msg=msg):
                self.assertFalse((respond(msg).note or "").startswith("family.kids."), respond(msg).note)


if __name__ == "__main__":
    unittest.main()
