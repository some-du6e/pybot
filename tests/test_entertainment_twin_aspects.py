"""Entertainment aspect entries (knowledge/entertainment/*_aspects.py): film festivals, effects, genre
labels, review scores, binge-watching, cinema savings, fan gifts, own-game balance, esports, game
storytelling, theater, theme parks with kids, resale tickets, social posts and lo-fi music.
Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class AspectRoutingTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("We're heading to Sundance for the first time in January. How do we get the most out of it?",
             "ent.film_tv.film_festival_tips"),
            ("Was Jurassic Park all CGI or were there real puppets?", "ent.film_tv.jurassic_park_effects"),
            ("What exactly is film noir?", "ent.film_tv.noir"),
            ("What does the Rotten Tomatoes percentage actually measure?", "ent.film_tv.rotten_tomatoes"),
            ("I stayed up until 3am watching episodes again. How do I stop bingeing at night?",
             "ent.film_tv.binge_watching_sleep"),
            ("Movie tickets are so expensive now. How can I save money at the cinema?",
             "ent.film_tv.cinema_save_money"),
            ("My brother loves The Office. What merch would make a good present?", "ent.film_tv.fan_gift"),
            ("How can I make my homemade card game fair for everyone?", "ent.game_aspects.board_game_balance"),
            ("What does roguelite mean in games?", "ent.game_aspects.roguelike"),
            ("Why does Elden Ring tell its story through item text?",
             "ent.game_aspects.environmental_storytelling"),
            ("How should I keep my board games organized on shelves?", "ent.game_aspects.board_game_storage"),
            ("What happens if you show up late to a play?", "ent.outing_aspects.theater_late"),
            ("My 2 year old, does she need a ticket for the theme park?", "ent.outing_aspects.toddler_ticket"),
            ("Are Halloween Horror Nights too scary for an 8 year old?", "ent.outing_aspects.halloween_park_kids"),
            ("How do I tell if a Ticketmaster resale ticket is real?", "ent.outing_aspects.resale_legit"),
            ("Is it rude to ask a friend to delete a photo of me?", "ent.social_aspects.untag_photo"),
            ("What is the best metric to judge my TikTok posts?", "ent.social_aspects.engagement_metric"),
            ("Is it too late to learn to read music at 50?", "ent.music_aspects.adult_learn_read_music"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "knowledge:" + want)

    def test_near_misses(self):
        for msg, avoid in [
            ("Which pinot noir goes best with salmon?", "ent.film_tv.noir"),
            ("How do I balance work and family life?", "ent.game_aspects.board_game_balance"),
            ("I'm engaged! Where do we start planning the wedding?", "ent.social_aspects.engagement_metric"),
            ("How can I save money on groceries each week?", "ent.film_tv.cinema_save_money"),
            ("Is it rude to leave a party early?", "ent.social_aspects.untag_photo"),
            ("What are the best Halloween costumes for kids?", "ent.outing_aspects.halloween_park_kids"),
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), "knowledge:" + avoid)


if __name__ == "__main__":
    unittest.main()
