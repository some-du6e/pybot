"""Entertainment: "what makes a good X" asks (knowledge/entertainment/craft.py) and jobs in film, TV,
theater, music and games (glossary/entertainment_jobs.py)."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class CraftTest(unittest.TestCase):
    def test_craft_asks(self):
        for msg, want in [
            ("In your opinion, what makes a great story in a video game?", "ent.craft.game_story"),
            ("How do video games tell stories?", "ent.craft.game_story"),
            ("What makes a good horror film?", "ent.craft.horror"),
            ("I host game nights a lot. What makes a good board game?", "ent.craft.board_game"),
            ("What do you think makes a TV series good?", "ent.craft.tv_show"),
            ("What are the qualities of a good podcast?", "ent.craft.podcast"),
            ("What makes a great villain?", "ent.craft.villain"),
            ("What makes a film a classic?", "ent.craft.classic_movie"),
            ("What makes a good movie?", "ent.craft.movie"),
            ("What makes a song catchy?", "ent.craft.song"),
            ("What makes a good documentary?", "ent.craft.documentary"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "knowledge:" + want)

    def test_near_misses(self):
        for msg in [
            "What makes a good gaming chair?",
            "What makes a good movie theater?",
            "What makes Marvel movies so popular?",
            "What makes someone musical?",
            "What makes a good book report?",
            "I want a scary horror movie for tonight",
        ]:
            with self.subTest(msg=msg):
                self.assertNotIn(":ent.craft.", note(msg))


class JobsTest(unittest.TestCase):
    def test_roles(self):
        for msg, term in [
            ("What is the role of a theatre director?", "theater director"),
            ("What does a stage manager do during a show?", "stage manager"),
            ("Can you tell me what a dramaturg does?", "dramaturg"),
            ("What does a cinematographer do?", "cinematographer"),
            ("What's a foley artist?", "foley artist"),
            ("What is the job of a casting director?", "casting director"),
            ("What does a roadie do?", "roadie"),
            ("What does a showrunner do?", "showrunner"),
        ]:
            with self.subTest(msg=msg):
                self.assertIn(note(msg), ("glossary:glossary.does:" + term, "glossary:glossary.def:" + term))


if __name__ == "__main__":
    unittest.main()
