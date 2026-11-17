"""Entertainment twins (task #624). Asks no entry used to answer (knowledge/entertainment/twin_aspects.py and
film_age.py): setlists, sold-out tickets, where the sound is best, chess events, Scrabble, coaster parks, parks for
adults, sequels, trailers, cinema snack prices, Netflix autoplay, first games, fake followers and accounts, lesson
costs, jazz instruments, Greek theater, and whether a famous film suits a child. Asks worded unlike the dev twins
that still reach their entry. Labels a friend puts on a film ("calling Fargo a dark comedy", glossary/screen_terms.py)
and the entries that used to win those asks on a context word. Invented messages, never dev prompts."""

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
            ("Does Knott's Berry Farm have a season pass that's worth it?", "ent.twin.season_pass"),
            ("Is Kings Island open during the winter?", "ent.twin.parks_in_winter"),
            ("My nephew saw Hamilton twice. Any other musicals he'd like?", "ent.twin.musicals_like"),
            ("Will they let me bring my backpack into the arena for the concert?", "ent.twin.concert_bag_policy"),
            ("My 13 year old wants TikTok. Should her profile be private or public?", "ent.twin.teen_private_account"),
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
        self.assertNotIn("film_age", note("What's the IMDb rating of the first Harry Potter film?"))
        self.assertNotIn("sold_out", note("These tickets for a sold-out show are on StubHub. Are they fake?"))
        self.assertNotIn("first_game", note("What was the very first video game ever made?"))
        self.assertNotIn("trailers_made", note("How do I back up a boat trailer?"))
        self.assertNotIn("musicals_like", note("Who was Alexander Hamilton?"))
        self.assertNotIn("concert_bag_policy", note("What should I pack in my bag for a music festival?"))
        self.assertNotIn("season_pass", note("Are NFL season tickets worth it?"))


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


class LabelAskTest(unittest.TestCase):
    def test_label_named_by_a_calling_verb(self):
        for msg, want in [
            ("My cousin keeps calling Fargo a dark comedy. What does that even mean?",
             "glossary:glossary.it:dark comedy"),
            ("Everyone calls Clue a whodunit. What does that mean?", "glossary:glossary.it:whodunit"),
            ("My roommate called the new Godzilla a popcorn flick. What does she mean by that?",
             "glossary:glossary.it:popcorn movie"),
            ("My uncle keeps describing old Simpsons episodes as prestige TV. What does that term mean?",
             "glossary:glossary.it:prestige tv"),
        ]:
            self.assertEqual(note(msg), want, msg)

    def test_what_makes_x_a_label(self):
        for msg, want in [
            ("What makes a show a dramedy?", "glossary:glossary.def:dramedy"),
            ("What makes a film a biopic?", "glossary:glossary.def:biopic"),
            ("What makes an anime an isekai?", "glossary:glossary.def:isekai"),
        ]:
            self.assertEqual(note(msg), want, msg)

    def test_label_asks_skip_the_context_entries(self):
        self.assertIn("glossary", note("What is a popcorn movie, exactly?"))
        self.assertNotIn("classic_movie", note("Why do so many flops end up as cult films?"))
        self.assertEqual(note("Why did The Big Lebowski become a cult hit?"), "knowledge:ent.film_tv.cult_classic")

    def test_near_misses(self):
        self.assertIn("popcorn", note("What's the healthiest way to make popcorn at home?"))
        self.assertNotIn("glossary", note("My dad calls me every night. What does that mean?"))
        self.assertNotIn("glossary", note("What makes the moon look orange tonight?"))


class StagingTest(unittest.TestCase):
    def test_why_old_sitcoms_last(self):
        for msg in ["My son binges Friends every night. Why does it still hold up after all these years?",
                    "Why do so many people rewatch Seinfeld?"]:
            self.assertEqual(note(msg), "knowledge:ent.film_tv.sitcom_staying_power", msg)

    def test_friends_fan_gift_still_answers_gift_asks(self):
        self.assertEqual(note("My mom loves Friends. Any merch ideas for her birthday?"),
                         "knowledge:ent.film_tv.friends_gift")

    def test_stage_producer_is_not_the_film_producer(self):
        self.assertEqual(note("What does the producer of a Broadway show actually do?"),
                         "knowledge:ent.scene_facts.theater_producer")
        self.assertEqual(note("What does a movie producer do all day?"), "knowledge:ent.screen.producer")


if __name__ == "__main__":
    unittest.main()
