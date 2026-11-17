"""Family glossary terms (glossary/family_kin.py, family_law.py, family_life.py): relatives one by one,
legal and care words, ages and occasions answer "What is X?" in the pool's framings, and asks that only
mention such a word (gifts, tips, a twin bed, a basketball timeout) stay with their own answers."""

import unittest

from pybot import Bot


class FamilyTermsTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=1).respond(msg)

    def test_definitions(self):
        for msg, term, words in [
            ("I'm thinking about my family. What is a half-sibling?", "half sibling", "one parent"),
            ("My brother just got married. What exactly is a sister-in-law?", "sister in law", "brother's wife"),
            ("What does father-in-law mean?", "father in law", "spouse's father"),
            ("I'm doing our family tree. What is a great-grandparent?", "great grandparent", "eight"),
            ("What are twins?", "twin", "fraternal"),
            ("I'm thinking about my family. What's a single-parent family?", "single parent family", "one parent"),
            ("I'm looking for information about custody. What is custody?", "custody", "legal custody"),
            ("My grandpa died and I'm going to the funeral home. What is a visitation?", "visitation", "funeral"),
            ("What is a prenuptial agreement?", "prenup", "divorced"),
            ("We're writing our wills. What is a will?", "will", "after you die"),
            ("What is a common-law marriage?", "common law marriage", "ceremony"),
            ("I'm looking for information about elder care. What is assisted living?", "assisted living",
             "nursing home"),
            ("What is a stay-at-home dad?", "stay at home parent", "full time"),
            ("Can you tell me what an au pair is?", "au pair", "host family"),
            ("What's a tween?", "tween", "9 to 12"),
            ("What is Father's Day?", "father's day", "third sunday in june"),
            ("My parents have been married 50 years. What is a golden anniversary?", "golden anniversary", "50"),
            ("What is a maiden name?", "maiden name", "before marriage"),
            ("I'm thinking about my family history. What are ancestors?", "ancestor", "descended"),
        ]:
            with self.subTest(msg=msg):
                c = self.reply(msg)
                self.assertEqual(c.module, "glossary")
                self.assertTrue(c.note.endswith(":" + term), c.note)
                self.assertIn(words, c.text.lower())

    def test_mentions_are_not_definition_asks(self):
        for msg in [
            "What's a good Mother's Day gift for my wife?",
            "What is a good gift for my sister-in-law?",
            "What is a twin bed?",
            "What is a timeout in basketball?",
            "What is willpower?",
            "What are some fun things to do with my grandparents this weekend?",
            "What are some tips for a new babysitter?",
            "What is the separation of church and state?",
        ]:
            with self.subTest(msg=msg):
                c = self.reply(msg)
                self.assertFalse(c.module == "glossary" and any(
                    c.note.endswith(":" + t) for t in ("mother's day", "sister in law", "twin", "time out", "will",
                                                       "grandparent", "babysitter", "separation")), c.note)


if __name__ == "__main__":
    unittest.main()
