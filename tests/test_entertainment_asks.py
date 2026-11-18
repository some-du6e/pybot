"""Round-4 Entertainment asks (task #669): asks_outings, asks_screen, asks_social_play, asks_more
and the Breaking Bad watch order. Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class AsksReachTheirEntryTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("Do Six Flags tickets cost less if I buy them online instead of at the gate?",
             "ent.asks.park_online_vs_gate"),
            ("My parents are in their 70s. Can they get discounted tickets at Dollywood?",
             "ent.asks.park_senior_discount"),
            ("Can we leave Cedar Point to eat at our hotel and come back in later?", "ent.asks.park_reentry"),
            ("Is Fright Fest included with a regular Six Flags ticket?", "ent.asks.halloween_event_ticket"),
            ("Should I use the Disney app to check wait times at the park?", "ent.asks.park_app"),
            ("What do I need to pack for a day at a water park with my kids?", "ent.asks.water_park_wear"),
            ("My son is not a strong swimmer. Is a water park okay for him?", "ent.asks.water_park_non_swimmer"),
            ("Can I wear my contacts on the water slides?", "ent.asks.water_park_glasses"),
            ("I'm in my second trimester. Can I go to a water park?", "ent.asks.water_park_pregnancy"),
            ("What actually happens in the green room before a show?", "ent.asks.green_room"),
            ("How many hours does it take a crew to build the stage for a stadium tour?", "ent.asks.stage_load_in"),
            ("How would I get a job as a stagehand on a concert tour?", "ent.asks.become_roadie"),
            ("I'm so nervous about my meet and greet with Olivia Rodrigo. What do I say?",
             "ent.asks.meet_greet_nerves"),
            ("Will Taylor Swift tickets get cheaper the day of the concert?", "ent.asks.ticket_price_timing"),
            ("Why do Ticketmaster's platinum tickets cost so much?", "ent.asks.dynamic_pricing"),
            ("Is it fun to bring a toddler to a music festival?", "ent.asks.festival_with_kids"),
            ("How do I get a booth to sell tacos at a food festival?", "ent.asks.food_festival_vendor"),
            ("My son has a tree nut allergy. Is a food festival safe for him?", "ent.asks.food_festival_allergy"),
            ("Is it rude to drink wine in my seat at a Broadway show?", "ent.asks.theater_eat_drink"),
            ("Why won't actors say Macbeth backstage?", "ent.asks.scottish_play"),
            ("What's a good Metascore on Metacritic?", "ent.screen_asks.metacritic"),
            ("Why do angry fans review bomb movies?", "ent.screen_asks.review_bombing"),
            ("Is Regal Unlimited a good deal?", "ent.screen_asks.movie_subscription"),
            ("How do filmmakers use a green screen?", "ent.screen_asks.green_screen"),
            ("How does motion capture work for CGI characters?", "ent.screen_asks.motion_capture"),
            ("Is a stunt double ever hurt doing movie stunts?", "ent.screen_asks.stunts"),
            ("What's the best way to have a watch party with my long distance boyfriend?",
             "ent.screen_asks.watch_together"),
            ("Is Black Mirror an anthology show?", "ent.screen_asks.anthology"),
            ("Is The Office worth watching if I didn't like the pilot?", "ent.screen_asks.office_season_one"),
            ("Which should I watch first, El Camino or Better Call Saul?", "ent.watch_order.series"),
            ("Is it safe to post pics from my trip while I'm still away?", "ent.social_asks.trip_photos_timing"),
            ("What's a good engagement rate for a small TikTok account?", "ent.social_asks.engagement_rate"),
            ("Why have my TikTok views dropped so much this month?", "ent.social_asks.reach_dropped"),
            ("Can I mute my aunt on Facebook without her knowing?", "ent.social_asks.unfollow_or_mute"),
            ("My manager sent me a follow request on Instagram. Should I accept?",
             "ent.social_asks.boss_friend_request"),
            ("Is it bad to turn off read receipts?", "ent.social_asks.left_on_read"),
            ("Where can I sell my old board games for a fair price?", "ent.play_asks.sell_board_games"),
            ("My Catan set is missing pieces. Where do I find replacements?", "ent.play_asks.missing_pieces"),
            ("How do I write a rulebook for the card game I'm designing?", "ent.play_asks.write_rulebook"),
            ("How do Swiss pairings work in a Magic tournament?", "ent.play_asks.swiss_format"),
            ("Do my choices really matter in Baldur's Gate 3?", "ent.play_asks.choices_matter"),
            ("Should video games count as art?", "ent.play_asks.games_as_art"),
            ("Is there anything free at Universal for my birthday?", "ent.asks_more.park_birthday"),
            ("Is it safe to swim in the wave pool with a two-day-old tattoo?", "ent.asks_more.water_park_tattoo"),
            ("Where should I leave my car keys at a water park?", "ent.asks_more.water_park_phone"),
            ("Are limited view seats at a Broadway show worth buying?", "ent.asks_more.obstructed_view"),
            ("Can I volunteer at Glastonbury to get in for free?", "ent.asks_more.festival_volunteer"),
            ("Are dogs allowed at street festivals?", "ent.asks_more.dog_at_festival"),
            ("Are D-Box seats fun for a superhero movie?", "ent.asks_more.motion_seats"),
            ("Do any theaters do relaxed performances for kids with sensory issues?",
             "ent.asks_more.sensory_friendly"),
            ("Is it safe for actors when they blow up cars in action movies?", "ent.asks_more.movie_explosions"),
            ("I loved Breaking Bad. Is Ozark worth watching?", "ent.asks_more.show_worth_it"),
            ("How many hours would it take to watch every episode of Friends?", "ent.asks_more.binge_length"),
            ("What's a gacha game and why do people spend so much on them?", "ent.asks_more.game_genres"),
            ("What is a deckbuilder?", "ent.asks_more.game_genres"),
            ("How does an esports organization like FaZe make money?", "ent.asks_more.esports_team_money"),
            ("Is it rude to share someone's DMs in a group chat as a screenshot?", "ent.asks_more.share_screenshot"),
            ("Is it weird if I text back right away?", "ent.asks_more.reply_timing"),
            ("Are group piano lessons good for a 6 year old?", "ent.asks_more.group_or_private_lessons"),
        ]:
            self.assertTrue(note(msg).endswith(want), (msg, note(msg)))

    def test_near_misses_stay_out(self):
        for msg in [
            "Can I buy Yellowstone National Park passes online?",
            "My grandparents want to visit Disney World. Which rides are good for them?",
            "My kids are scared of Halloween costumes. How do I help them?",
            "What should I wear to a pool party?",
            "How do I set up a tent at a festival?",
            "Who is the best sound engineer in music history?",
            "How many episodes are in Stranger Things season 4?",
            "Should I go back to the office or keep working from home?",
            "How do I fix a loose wire in my lamp?",
            "Should I sell my old Xbox games?",
            "What Swiss cheese is best for fondue?",
            "Can my baby watch cartoons on TV?",
            "Can you give me a list of good movies?",
            "What are the best art games for kids?",
            "What does 4x zoom mean on my camera?",
            "Is severance pay worth it?",
            "Is bear spray worth it for hiking?",
            "I need a deck builder for my backyard. Who should I call?",
            "My autistic son loves Bluey. What other shows would he like?",
            "I just finished Breaking Bad. Is Better Call Saul worth watching?",
            "How do I take a screenshot on my laptop?",
        ]:
            got = note(msg)
            self.assertNotIn(".asks.", got, (msg, got))
            self.assertNotIn("_asks.", got, (msg, got))
            self.assertNotIn(".asks_more.", got, (msg, got))


if __name__ == "__main__":
    unittest.main()
