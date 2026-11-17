"""More aspect rows of everyday family topics (pybot/knowledge/family/aspects_more.py) and a
parent who keeps making comments about a career choice (friction.py). All
messages are invented, not eval prompts."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=4).respond(msg).note or ""


class FamilyAspectsMoreTest(unittest.TestCase):
    def test_routes(self):
        cases = [
            ("We're doing a Secret Santa with the whole family this Christmas. What's a good spending limit?",
             "family.holidays.gift_exchange"),
            ("There are 14 of us in my family and buying for everyone at Christmas is getting expensive. "
             "Should we draw names?",
             "family.holidays.gift_exchange"),
            ("I can't cook at all. What can I bring to my in-laws' potluck?", "family.potluck.no_cook"),
            ("My husband and I grew up with different traditions. How do we blend them now that we're married?",
             "family.traditions.blend"),
            ("I have to give a toast at my parents' 40th anniversary party. Any tips?", "family.anniversary.toast"),
            ("My son's lunch comes home untouched almost every day. What should I do?", "family.lunch.uneaten"),
            ("My grandpa doesn't use the internet. How can I send him photos of the kids?",
             "family.grandparents.photos_offline"),
            ("How should we split the cost of a family reunion?", "family.reunion.costs"),
            ("What's a good gift for my grandma who lives in a nursing home?", "family.gifts.care_home"),
            ("My mom is turning 70 but she hates parties. How can we celebrate in a low key way?",
             "family.celebrate.low_key_birthday"),
            ("My best friends feel more like family than my relatives do. Is that weird?", "family.chosen_family"),
            ("How can I thank my mother in law for babysitting every week?", "family.grandparents.thank_childcare"),
            ("My sister made a joke about my weight that really hurt me. How do I bring it up with her?",
             "family.siblings.hurt_feelings"),
            ("My grandma criticizes my career choice every holiday.", "family.career_disapproval"),
        ]
        for msg, want in cases:
            self.assertEqual(note(msg), want, msg)

    def test_near_misses(self):
        cases = [
            ("What's a good Secret Santa gift for a coworker?", "family.holidays.gift_exchange"),
            ("How much food should I make for a family reunion of 50?", "family.reunion.costs"),
            ("How do I scan my grandma's old photos?", "family.grandparents.photos_offline"),
            ("What should I write in my parents' anniversary card?", "family.anniversary.toast"),
            ("My dog feels like family. Is it normal to love a pet this much?", "family.chosen_family"),
            ("My boyfriend's comment really hurt me. How do I tell him?", "family.siblings.hurt_feelings"),
            ("What are fun ideas for my son's 7th birthday that aren't a big party?",
             "family.celebrate.low_key_birthday"),
            ("My boss makes comments about my career path in meetings.", "family.career_disapproval"),
        ]
        for msg, avoid in cases:
            self.assertNotEqual(note(msg), avoid, msg)


if __name__ == "__main__":
    unittest.main()
