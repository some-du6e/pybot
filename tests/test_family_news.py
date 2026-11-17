import unittest

from pybot import Bot


def respond(msg):
    return Bot(seed=3).respond(msg)


class FamilyNewsTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(respond(msg).note, want)

    def test_news_kinds(self):
        self.check([
            ("My brother and his wife just had a little boy!", "family_news.birth"),
            ("My mother passed away in March.", "family_news.loss"),
            ("My grandpa had a stroke on Sunday.", "family_news.illness"),
            ("Guess what, I'm going to be an uncle!", "family_news.aunt"),
            ("My niece got engaged over the weekend.", "family_news.engaged"),
            ("My daughter graduated from nursing school today.", "family_news.graduation"),
            ("My mom finally retired after 30 years of teaching.", "family_news.retirement"),
            ("My in-laws are coming to stay for two weeks.", "family_news.visit"),
            ("We're moving to Denver in the spring.", "family_news.moving"),
            ("I come from a huge family, I have six brothers.", "family_news.big_family"),
            ("My baby said her first word today!", "family_news.milestone"),
        ])

    def test_reply_names_the_relative(self):
        self.assertIn("your aunt", respond("My aunt died last night.").text)
        self.assertIn("about her", respond("My aunt died last night.").text)
        self.assertIn("he gets", respond("My father is in the hospital.").text)
        self.assertIn("you both", respond("My fiance and I got engaged!").text)

    def test_asks_and_problems_are_left_alone(self):
        for msg in ["My parents are visiting this weekend. What should we do?",
                    "My parents are visiting and I'm dreading it.",
                    "My sister is getting married and I need a dress.",
                    "My grandma passed away and I need to write a eulogy.",
                    "My cat died this morning.",
                    "My kids are visiting their grandparents this weekend.",
                    "I have a brother and a sister, and we always fight."]:
            with self.subTest(msg=msg):
                self.assertNotEqual(respond(msg).module, "family_news")


if __name__ == "__main__":
    unittest.main()
