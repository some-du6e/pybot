"""Aspect rows of everyday family topics (pybot/knowledge/family/aspects.py). All messages are
invented, not eval prompts."""

import unittest

from pybot import Bot


def respond(msg):
    return Bot(seed=3).respond(msg)


def note(msg):
    return respond(msg).note or ""


class FamilyAspectsTest(unittest.TestCase):
    def test_routes(self):
        cases = [
            ("How do I preserve my grandmother's wedding dress?", "family.history.textile_care"),
            ("My mom left me her old quilts. What's the best way to keep them from yellowing?",
             "family.history.textile_care"),
            ("How do we divide grandma's jewelry between the grandkids fairly?", "family.history.divide_heirlooms"),
            ("How can I find out if my grandmother's ring is worth anything?", "family.history.appraisal"),
            ("My mom passed away and she always made pierogi at Easter. How do I keep that going for my kids?",
             "family.traditions.carry_on"),
            ("How do we start our own holiday traditions as a new family?", "family.traditions.start_new"),
            ("What's a homemade Mother's Day gift my toddler can make?", "family.gifts.kids_make"),
            ("How much food should I bring to a potluck for 30 people?", "family.potluck.how_much"),
            ("How do I keep a casserole warm on the drive to a potluck?", "family.potluck.transport"),
            ("How do I make sure people don't all bring desserts to our potluck?", "family.potluck.organize"),
            ("How do I keep my son's lunch cold until lunchtime?", "family.lunch.keep_temp"),
            ("My son's wraps are always mushy by lunch. Any tricks?", "family.lunch.soggy"),
            ("Is it safe to leave mayo out at a picnic?", "family.picnic.food_safety"),
            ("My 5 year old complains the whole time on hikes. How do I make hiking fun for her?",
             "family.outdoor.nature_walk_kids"),
            ("I'm throwing my husband a surprise 40th. How do I get him to the restaurant without him suspecting?",
             "family.party.keep_secret"),
            ("Our anniversary is next week but we're broke. Any free ideas?", "family.anniversary.budget"),
            ("How can I help my grandpa learn to use FaceTime?", "family.grandparents.video_chat"),
            ("My parents moved across the country. How do I stay close to them?", "family.parents.long_distance"),
            ("My uncle always brings up politics at Thanksgiving. How do I keep the peace?",
             "family.holiday_politics"),
            ("My older brother treats me like a kid. How do I handle it?", "family.siblings.bossy"),
            ("How do I keep my baby safe around our cat?", "family.pets.toddler_safety"),
            ("Is it too soon to get a new cat a week after ours passed away?", "family.pets.new_after_loss"),
            ("What are some ways to remember our dog who passed away?", "family.pets.memorial"),
            ("Should I pay my mom for babysitting my kids?", "family.grandparents.pay_childcare"),
            ("My twins keep squabbling over the glue. Any art projects they can do together?",
             "family.activities.crafts_together"),
            ("When's the best time of year to hold a family reunion?", "family.reunion.pick_date"),
        ]
        for msg, want in cases:
            self.assertEqual(note(msg), want, msg)

    def test_near_misses(self):
        cases = [
            ("My grandma and I want to make her quilt pattern together. How do I start quilting?",
             "family.history.textile_care"),
            ("How much is a new iPhone worth after a year?", "family.history.appraisal"),
            ("What's the value of learning a second language?", "family.history.appraisal"),
            ("How do I walk my dog when I have a toddler with me?", "family.outdoor.nature_walk_kids"),
            ("My cat keeps scratching the couch. How do I stop her?", "family.pets.toddler_safety"),
            ("My boss always tells me what to do in a condescending way.", "family.siblings.bossy"),
            ("How do I keep the conversation going on a first date dinner?", "family.holiday_politics"),
            ("Is it too soon to start dating again after my husband died?", "family.pets.new_after_loss"),
            ("I'm a recent graduate. What should I write in my cover letter?", "family.celebrate.graduation_card"),
            ("How long does a wedding dress fitting usually last?", "family.history.textile_care"),
            ("Any tips for hiking with a baby?", "family.outdoor.nature_walk_kids"),
            ("Should I ask my landlord before adopting a cat?", "family.pets.shelter_questions"),
            ("My brother's girlfriend is really controlling. What should I do?", "family.siblings.bossy"),
        ]
        for msg, avoid in cases:
            self.assertNotEqual(note(msg), avoid, msg)

    def test_pronouns(self):
        text = respond("My grandpa used to take us fishing every summer before he died. How can I carry on that "
                       "tradition?").text
        self.assertIn("his name", text)
        text = respond("My daughter is finishing college soon. What should I write in her card?").text
        self.assertNotIn("they is", text)


if __name__ == "__main__":
    unittest.main()
