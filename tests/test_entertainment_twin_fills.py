"""Entertainment asks no entry used to answer (knowledge/entertainment/twin_aspects.py, film_age.py): setlists,
sold-out tickets, where the sound is best, chess events, Scrabble, coaster parks, parks for adults, sequels,
trailers, cinema snack prices, Netflix autoplay, first games, fake followers and accounts, lesson costs, jazz
instruments, Greek theater, and whether a famous film suits a child. Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class TwinFillTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("Who picks the songs a band plays each night of a tour?", "ent.twin.setlist_choice"),
            ("Taylor Swift tickets sold out in seconds last time. Any tricks to actually get some?",
             "ent.twin.sold_out_tickets"),
            ("Where in an arena does a concert sound best?", "ent.twin.concert_best_sound"),
            ("I want to enter my first rated chess tournament. What should I expect?", "ent.twin.chess_tournament"),
            ("Any tips to win more often at Words with Friends?", "ent.twin.scrabble_tips"),
            ("We're two adults with no kids. Is Universal still fun for us?", "ent.twin.parks_for_adults"),
            ("Why do some trailers spoil the whole movie?", "ent.twin.trailers_made"),
            ("Why are movie theater snacks so overpriced?", "ent.twin.cinema_popcorn_price"),
            ("My girlfriend has never played video games. What's an easy first game for her?",
             "ent.twin.first_game_pick"),
            ("Is it worth buying followers to grow my page?", "ent.twin.buying_followers"),
            ("How can I tell if the account messaging me is a catfish?", "ent.twin.fake_account"),
            ("How much do guitar lessons cost per hour?", "ent.twin.music_lesson_cost"),
            ("Why did actors in Greek tragedies wear masks?", "ent.twin.greek_theater"),
            ("Is Coraline too creepy for my 6 year old?", "ent.film_age.coraline"),
            ("Would Star Wars be okay for a 5 year old?", "ent.film_age.star_wars"),
            ("My son is 9. Is The Lord of the Rings too intense for him?", "ent.film_age.lord_of_the_rings"),
        ]:
            self.assertEqual(note(msg), "knowledge:" + want, msg)

    def test_chess_as_a_sport_gets_an_answer(self):
        # The sports module's chess.real cell takes most wordings; "board game or sport" skips it.
        for msg in ["Does chess count as a sport?", "Is chess a board game or a sport?"]:
            self.assertIn(note(msg), ("sports:chess.real", "knowledge:ent.twin.chess_sport"), msg)

    def test_near_misses(self):
        self.assertNotIn("film_age", note("Is the Harry Potter ride at Universal too scary for a 6 year old?"))
        self.assertNotIn("film_age", note("Is the Harry Potter book series good for a 7 year old?"))
        self.assertNotIn("film_age", note("What order should I watch the Star Wars movies in?"))
        self.assertNotIn("sold_out", note("These tickets for a sold-out show are on StubHub. Are they fake?"))
        self.assertNotIn("first_game", note("What was the very first video game ever made?"))
        self.assertNotIn("trailers_made", note("How do I back up a boat trailer?"))


if __name__ == "__main__":
    unittest.main()
