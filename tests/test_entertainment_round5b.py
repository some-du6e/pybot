"""Round-5 Entertainment asks, second batch (task #848, knowledge/entertainment/asks_round5b.py).
Invented messages, never dev prompts: each ask reaches its entry, and near misses keep their own answers."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.note or c.module


class Round5bAsksReachTheirEntryTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("We're doing Universal for four days. Is a multi-day ticket cheaper per day?",
             "ent.r5b.multiday_tickets"),
            ("When do the theme parks start decorating for the holidays?", "ent.r5b.christmas_decorations"),
            ("Is there somewhere at Disneyland where I can nurse my baby?", "ent.r5b.baby_care_center"),
            ("Do I need water shoes for the lazy river and slides?", "ent.r5b.water_shoes"),
            ("Is Great Wolf Lodge fun in the middle of winter?", "ent.r5b.indoor_water_parks"),
            ("What sleeves should I buy to protect the cards in my board games?", "ent.r5b.card_sleeves"),
            ("Are Catan expansions worth getting?", "ent.r5b.expansions"),
            ("Could a publisher steal my board game idea if I send it to them?", "ent.r5b.protect_game_idea"),
            ("How much would it cost to print 1,000 copies of my card game?", "ent.r5b.manufacturing_cost"),
            ("How do Scrabble tournaments decide who wins?", "ent.r5b.tournament_scoring"),
            ("Is there any way to dodge Ticketmaster's service fees?", "ent.r5b.avoid_ticket_fees"),
            ("How do I transfer a Ticketmaster ticket to a friend's phone?", "ent.r5b.transfer_ticket"),
            ("Why does the bass at concerts shake my whole chest?", "ent.r5b.loud_bass"),
            ("Two bands I love overlap at Coachella. How do I plan my day?", "ent.r5b.festival_see_most_sets"),
            ("My friends want to go to Burning Man next year. What's it actually like?", "ent.r5b.burning_man"),
            ("When should I book a hotel for Oktoberfest?", "ent.r5b.festival_hotel_timing"),
            ("Is a romantic comedy the same thing as a romance film?", "ent.r5b.romcom_vs_romance"),
            ("Why do so many people love being scared by horror films?", "ent.r5b.why_horror_popular"),
            ("Why do critics and fans disagree so much on superhero movies?",
             "ent.r5b.critics_audiences_disagree"),
            ("What's the least crowded time to see a new movie?", "ent.r5b.cinema_quiet_times"),
            ("Do recliner seats at AMC cost extra?", "ent.r5b.recliner_seats"),
            ("What exactly is a matte painting in filmmaking?", "ent.r5b.matte_painting"),
            ("What does shoegaze music sound like?", "ent.r5b.shoegaze"),
            ("Should a 7-year-old start on piano or guitar?", "ent.r5b.guitar_or_piano_first"),
            ("Is there an app to see who viewed my Facebook profile?", "ent.r5b.profile_viewers"),
            ("If I delete a photo from Instagram, is it gone forever?", "ent.r5b.deleted_photos"),
            ("What do saves mean on my Instagram insights?", "ent.r5b.instagram_saves"),
            ("Is it safe to show my date of birth on my Facebook profile?", "ent.r5b.fake_birthday"),
            ("Should I delete our photos from Instagram after the breakup?", "ent.r5b.breakup_post"),
            ("Is a happy birthday post on Facebook enough, or should I call?", "ent.r5b.birthday_wishes_online"),
            ("Do you think it's better to watch a series weekly or all at once?", "ent.r5b.binge_vs_weekly"),
            ("Why do people call Succession prestige TV?", "ent.r5b.prestige_tv"),
            ("The first season of this show is boring. Does it get better?", "ent.r5b.slow_first_season"),
            ("Can I get up to use the restroom during the musical?", "ent.r5b.theater_bathroom"),
            ("How did Broadway get its name?", "ent.r5b.why_called_broadway"),
            ("What's a good director's concept for a production of Hamlet?", "ent.r5b.director_concept"),
            ("Some actors in my youth production are really shy. How do I help them open up?",
             "ent.r5b.shy_actors"),
            ("How do we choose a musical for our community theater to put on?", "ent.r5b.choose_play_to_stage"),
            ("What games are the biggest esports games?", "ent.r5b.esports_games"),
            ("Is Fortnite a first-person or third-person game?", "ent.r5b.fps_vs_third_person"),
            ("Is Minecraft considered a sandbox game?", "ent.r5b.sandbox_games"),
            ("Why doesn't Link ever talk in the Zelda games?", "ent.r5b.silent_protagonist"),
            ("Who writes the stories in big video games?", "ent.r5b.game_writers"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)


class Round5bNearMissesTest(unittest.TestCase):
    def test_near_misses_keep_their_answers(self):
        for msg, wrong in [
            ("My toddler loves his sandbox. What kind of sand is safe?", "ent.r5b.sandbox_games"),
            ("How do I transfer my flight ticket to someone else?", "ent.r5b.transfer_ticket"),
            ("Why are bass guitars so hard to learn?", "ent.r5b.loud_bass"),
            ("What fps should my gaming monitor run at?", "ent.r5b.fps_vs_third_person"),
            ("Who wrote the song Bohemian Rhapsody?", "ent.r5b.game_writers"),
            ("How do I save money on concert tickets?", "ent.r5b.instagram_saves"),
            ("When should I book a hotel for my trip to Paris?", "ent.r5b.festival_hotel_timing"),
            ("Is it okay to change my baby's diaper on a restaurant table?", "ent.r5b.baby_care_center"),
            ("Why are my bank's service fees so high?", "ent.r5b.avoid_ticket_fees"),
            ("What should I get my friend for her birthday?", "ent.r5b.birthday_wishes_online"),
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), wrong)


if __name__ == "__main__":
    unittest.main()
