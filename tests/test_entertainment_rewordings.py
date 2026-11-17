"""Entertainment asks worded unlike the dev twins still reach the entry for their topic: toddler tickets,
running late to a show, photo takedowns, quiz scams, review scores, fan gifts, cinema savings, homemade game
balance, likes, Shakespeare-era theaters and mockumentary camera looks. Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class RewordingTest(unittest.TestCase):
    def test_reworded_asks_reach_their_entry(self):
        for msg, want in [
            ("Our daughter is turning 2 in May. Does she still get into Universal free?",
             "ent.outing_aspects.toddler_ticket"),
            ("How old do kids have to be before you pay for them at Legoland?", "ent.outing_aspects.toddler_ticket"),
            ("Traffic is awful and the play has already started. Can we still get in?",
             "ent.outing_aspects.theater_late"),
            ("My cousin posted a video of me singing badly. How do I get her to delete it?",
             "ent.twin.photo_takedown"),
            ("Is it rude to ask my mom to take down a photo of me?", "ent.social_aspects.untag_photo"),
            ("Why would a hacker care about my first pet's name?", "ent.social_aspects.quiz_security"),
            ("How does the Rotten Tomatoes score work?", "ent.film_tv.rotten_tomatoes"),
            ("Any gift ideas for my dad, who is a massive Star Trek fan?", "ent.film_tv.fan_gift"),
            ("Is there a way to make a family movie night at the cinema less expensive?",
             "ent.film_tv.cinema_save_money"),
            ("We invented a card game at home but my brother keeps winning. How do we balance it?",
             "ent.game_aspects.board_game_balance"),
            ("What's a normal number of likes for a small business on Instagram?",
             "ent.social_aspects.engagement_metric"),
            ("What was it like to watch a play back in Shakespeare's day?", "ent.twin.elizabethan_theater"),
            ("Why does Dwight keep staring at the camera in The Office?", "ent.twin.mockumentary_camera"),
        ]:
            self.assertEqual(note(msg), "knowledge:" + want, msg)

    def test_near_misses(self):
        self.assertNotIn("toddler_ticket", note("How old do you have to be to ride Space Mountain?"))
        self.assertNotIn("photo_takedown", note("I accidentally deleted my own Instagram post. Can I restore it?"))
        self.assertNotIn("mockumentary_camera", note("How do I get my toddler to look at the camera for photos?"))
        self.assertNotIn("cinema_save_money", note("How do I set up a cheap movie night at home with a projector?"))
        self.assertNotIn("sports", note("Is the wave pool at the water park safe for kids who can't swim?"))
        self.assertIn("sports", note("Is swimming a safe sport for someone with a bad knee?"))


if __name__ == "__main__":
    unittest.main()
