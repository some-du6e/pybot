import unittest

from pybot import Bot
from pybot.modules.family_relations import birth_order, relation


def respond(msg):
    return Bot(seed=3).respond(msg)


class BirthOrderTest(unittest.TestCase):
    def test_position_from_the_siblings_named(self):
        self.assertIn("middle child", birth_order("i have an older sister and two younger brothers what is my birth order ?"))
        self.assertIn("youngest", birth_order("i have two older brothers am i the youngest ?"))
        self.assertTrue(birth_order("i have two older brothers am i the youngest ?").startswith("Yes"))
        self.assertTrue(birth_order("i have a younger sister am i the middle child ?").startswith("No"))

    def test_needs_an_ask_and_siblings(self):
        self.assertIsNone(birth_order("my older brother is a doctor what is a good gift for him ?"))
        self.assertIsNone(birth_order("what is the birth order theory ?"))
        self.assertEqual(respond("I have a big sister and a little brother. Where do I fall in the birth order?").note,
                         "family_relations.birth_order")


class RelationTest(unittest.TestCase):
    def check(self, cases):
        for text, want in cases:
            with self.subTest(text=text):
                self.assertIn(want, relation(text) or "")

    def test_blood_relatives(self):
        self.check([
            ("what do you call your father's brother's daughter ?", "first cousin"),
            ("what is my aunt's son's son to me ?", "first cousin once removed"),
            ("how am i related to my grandpa's sister ?", "great-aunt"),
            ("what is my sister's grandson to me ?", "great-nephew"),
            ("what is my dad's cousin's son to me ?", "second cousin"),
            ("how am i related to the son of my aunt ?", "first cousin"),
        ])

    def test_by_marriage_and_direct_line(self):
        self.check([
            ("what is my husband's mother to me ?", "mother-in-law"),
            ("what do you call your son's wife ?", "daughter-in-law"),
            ("what is my uncle's wife to me ?", "aunt by marriage"),
            ("what is my grandfather's son to me ?", "or your own father"),
        ])

    def test_quiet_without_a_relation_ask(self):
        for text in ["what is my sister's name ?", "my mother's sister's son is visiting", "what is a cousin ?"]:
            with self.subTest(text=text):
                self.assertIsNone(relation(text))

    def test_role_model_entry(self):
        self.assertEqual(respond("How can I be a better role model for my kids?").note, "family.parenting.role_model")
        self.assertNotEqual(respond("Who are some good role models in sports?").note, "family.parenting.role_model")


if __name__ == "__main__":
    unittest.main()
