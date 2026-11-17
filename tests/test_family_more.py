import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


class FamilyMoreTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg).note or "", want)

    def check_not(self, cases):
        for msg, unwanted in cases:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note or "", unwanted)

    def test_birth_order(self):
        self.check([
            ("I'm the second of three kids. Is it true that middle children get ignored?", "family.birth_order.middle"),
            ("What are oldest siblings usually like?", "family.birth_order.oldest"),
            ("Is it true that firstborns are smarter?", "family.birth_order.oldest"),
            ("Do youngest children get away with more?", "family.birth_order.youngest"),
            ("How does birth order shape who we become?", "family.birth_order.effects"),
            ("My middle daughter feels overlooked. What can I do?", "family.birth_order.middle"),
        ])
        self.assertIn("Eldest daughter syndrome", reply("Is eldest daughter syndrome a real thing?").text)
        self.assertTrue(reply("Are middle children really the peacemakers?").text.startswith("Not as a real"))

    def test_birth_order_near_misses(self):
        self.check([
            ("How can I teach my oldest child to be more responsible?", "family.parenting.responsibility"),
        ])
        self.check_not([
            ("My oldest son is starting kindergarten next week. How can I prepare him?", "family.birth_order.oldest"),
            ("My youngest won't go to bed on time. Any tips?", "family.birth_order.youngest"),
        ])

    def test_communication(self):
        self.check([
            ("Our family keeps misunderstanding each other. How can we communicate better?",
             "family.communication.home"),
            ("What can we do to talk more openly as a family?", "family.communication.home"),
            ("How do I get my son to talk to me about his day?", "family.communication.kids"),
            ("How can I be a better listener for my daughter?", "family.communication.kids"),
        ])
        self.check_not([
            ("How can I communicate better with my team at work?", "family.communication.home"),
            ("My dog doesn't listen to me. What can I do?", "family.communication.kids"),
        ])

    def test_grandparents(self):
        self.check([
            ("Do grandparents have any legal rights to see their grandchildren?", "family.grandparents.rights"),
            ("My daughter-in-law is keeping me from my grandson. What can I do?", "family.grandparents.kept_away"),
            ("My parents keep spoiling my kids with candy. How do I handle grandparents who ignore my rules?",
             "family.grandparents.boundaries"),
            ("We're raising our grandkids. Is there any help for grandparents like us?", "family.grandparents.raising"),
            ("My grandparents moved overseas. How can I keep in touch with them?", "family.grandparents.stay_in_touch"),
            ("My grandma wants to help out more with my kids. How could she help?", "family.grandparents.childcare"),
        ])
        safe = reply("My grandpa lives alone and I worry he might fall. How can we keep him safe?")
        self.assertEqual(safe.note, "family.grandparents.living_alone")
        self.assertIn("his home", safe.text)
        self.check_not([
            ("My grandma loves fall. What can we do together this weekend?", "family.grandparents.living_alone"),
            ("What gift should I get my grandparents for their anniversary?", "family.grandparents.boundaries"),
            ("My grandma and I are estranged. How can we fix things?", "family.grandparents.kept_away"),
        ])

    def test_relatives(self):
        self.check([
            ("What do aunts and uncles do for a family?", "family.relatives.role"),
            ("How can I bond with my cousins?", "family.cousins.close"),
        ])
        thanks = reply("I want to thank my uncle for helping me through college. Any ideas?")
        self.assertEqual(thanks.note, "family.relatives.appreciation")
        self.assertIn("him", thanks.text)
        self.assertIn("grown-up friend", reply("What is the role of an aunt?").text)
        self.check_not([
            ("Is it legal to marry your cousin?", "family.cousins.close"),
            ("What's a second cousin?", "family.cousins.close"),
        ])


if __name__ == "__main__":
    unittest.main()
