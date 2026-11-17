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


class EventsTest(unittest.TestCase):
    def test_event_asks(self):
        for msg, want in [
            ("Is there a competitive scene for chess?", "ent.events.chess_tournaments"),
            ("Are there any Smash Bros tournaments for casual players?", "ent.events.video_game_tournaments"),
            ("Do Magic the Gathering tournaments exist?", "ent.events.card_game_tournaments"),
            ("Is Oktoberfest worth going to?", "ent.events.beer_festivals"),
            ("Are there any renaissance faires in Maryland?", "ent.events.renaissance_faires"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "knowledge:" + want)

    def test_yes_only_for_yes_no_asks(self):
        self.assertTrue(Bot(seed=1).reply("Are there any comedy festivals worth going to?").startswith("Yes"))
        self.assertFalse(Bot(seed=1).reply("Which comedy festivals are the most famous?").startswith("Yes"))

    def test_near_misses(self):
        for msg in [
            "What's the best way to prepare for my first chess tournament?",
        ]:
            with self.subTest(msg=msg):
                self.assertNotIn(":ent.events.", note(msg))


class MostPopularTest(unittest.TestCase):
    def test_one_on_top(self):
        for msg, want in [
            ("I love Pixar films. Which one is the most popular?", "ent.most.pixar_movie"),
            ("Which Batman movie is the most famous?", "ent.most.dc_movie"),
            ("What's the most popular manga series?", "ent.most.anime"),
            ("Which video game has been the most popular ever?", "ent.most.video_game"),
            ("What's the most popular board game in the world?", "ent.most.board_game"),
            ("Which musical is the most famous?", "ent.most.musical"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "knowledge:" + want)

    def test_right_now_is_trends(self):
        for msg in ["What are the most popular TV shows right now?", "Who is the most popular superhero?"]:
            with self.subTest(msg=msg):
                self.assertNotIn(":ent.most.", note(msg))


class CultureTest(unittest.TestCase):
    def test_culture_asks(self):
        for msg, want in [
            ("Who came up with memes in the first place?", "ent.culture.meme_origins"),
            ("My clip got 2 million views overnight. What does going viral actually mean?", "ent.culture.going_viral"),
            ("Why are we so fascinated by celebrities?", "ent.culture.celebrity_obsession"),
            ("How do stand-up comics come up with jokes?", "ent.culture.comedians_writing"),
            ("My son is 10. Is he old enough for TikTok?", "ent.culture.kids_social_media_age"),
            ("Should I quit Instagram? Is it worth it?", "ent.culture.quit_social_media"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "knowledge:" + want)

    def test_near_misses(self):
        for msg in ["I have a viral infection. How long does it last?", "What's a good YouTube channel for learning guitar?"]:
            with self.subTest(msg=msg):
                self.assertNotIn(":ent.culture.", note(msg))


if __name__ == "__main__":
    unittest.main()
