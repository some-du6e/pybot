"""Everyday family facts shared without a question (task #148): modules/family_statements.py kinds after
"visiting", reached through modules/family_news.py. Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def respond(msg):
    return Bot(seed=3).respond(msg)


class FamilyFactsTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(respond(msg).note, want)

    def test_fact_kinds(self):
        self.check([
            ("I've been thinking about my family lately. We're a really tight-knit bunch.",
             "family_news.close_family"),
            ("Our family gets along so well.", "family_news.close_family"),
            ("I grew up in a tiny family, it was just me and my mom.", "family_news.small_family"),
            ("Family means everything to me.", "family_news.matters"),
            ("I really miss my grandparents.", "family_news.miss"),
            ("Thinking about my family again. We hardly ever see each other these days.", "family_news.apart"),
            ("I'm a mom of four.", "family_news.kids"),
            ("We have a daughter and two little boys.", "family_news.kids"),
            ("My aunt is a police officer.", "family_news.job"),
            ("My grandparents were both farmers.", "family_news.job"),
            ("My cousin just enlisted in the navy.", "family_news.enlisted"),
            ("My grandma's an amazing baker.", "family_news.cook"),
            ("My great-uncle always tells us crazy stories.", "family_news.stories"),
            ("My older sister is my role model.", "family_news.trait"),
            ("My grandfather just turned 75.", "family_news.age"),
            ("My great-grandpa is 97 years old.", "family_news.age"),
            ("My mother-in-law lives with us.", "family_news.live_with"),
            ("My little sister just started college.", "family_news.college"),
            ("My brothers and I grew up with our cousins next door.", "family_news.grew_up"),
            ("My parents sacrificed so much for us.", "family_news.grateful"),
            ("Our whole family has a group chat.", "family_news.group_chat"),
            ("My family plays board games every Friday night.", "family_news.routine"),
            ("My family loves to go camping together.", "family_news.routine"),
            ("I have a ton of nieces and nephews.", "family_news.big_family"),
            ("Our family is pretty huge.", "family_news.big_family"),
            ("Our hamster is a member of the family.", "family_news.pet_family"),
            ("My dad's a mechanic.", "family_news.job"),
        ])

    def test_reply_details(self):
        self.assertIn("three kids", respond("I have one son and two daughters.").text)
        self.assertNotIn("How old", respond("I have two kids, a 7 year old and a 3 year old.").text)
        self.assertIn("How old is your son", respond("I have a son.").text)
        self.assertIn("their footsteps", respond("My parents are both nurses.").text)
        self.assertIn("Happy 60th birthday to your mom", respond("My mom just turned 60.").text)
        self.assertIn("a whole century", respond("My great-grandmother is 101 years old.").text)
        self.assertIn("Your great-grandmother has", respond("My great-grandmother is 101 years old.").text)
        self.assertIn("him", respond("My grandpa used to tell the funniest stories.").text)
        self.assertIn("parents", respond("I still live with my parents.").text)
        self.assertNotIn("generations", respond("I live with my brother.").text)
        self.assertIn("rabbit's name", respond("My rabbit is part of the family.").text)
        self.assertIn("Missing family is hard", respond("I miss my family so much.").text)
        self.assertIn("Missing your dad", respond("I really miss my dad.").text)

    def test_near_misses_are_left_alone(self):
        notes = [
            "My family is close by.",
            "We live close to the school.",
            "My mom is a nurse and she's always exhausted.",
            "My brother is a teacher's pet.",
            "My son is kind of shy.",
            "We have to move every year because of my dad's job.",
            "I have a kid in my class who is mean to me.",
            "My son is 12.",
            "My daughter just turned 16.",
            "I miss the old days.",
            "I have three kids. How do I get them to share?",
            "My family is really important to me, so I want to plan a reunion.",
            "My husband is a firefighter and I worry about him.",
            "My dog is part of the family but he keeps barking at night.",
            "We have two dogs.",
        ]
        for msg in notes:
            with self.subTest(msg=msg):
                note = respond(msg).note or ""
                self.assertFalse(note.startswith("family_news.") and note != "family_news.thinking", note)

    def test_moving_in_is_not_moving_away(self):
        self.assertEqual(respond("My parents are moving in with us.").note, "family_news.live_with")
        self.assertEqual(respond("My parents are moving to Florida.").note, "family_news.moving")


if __name__ == "__main__":
    unittest.main()
