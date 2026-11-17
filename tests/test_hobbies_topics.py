"""Hobby sub-asks in pybot/knowledge/hobbies/ (cooking_hobby, upcycling, photography, sporty, reading,
gamedev, arts_facts, hobby_life) and the hobby_talk rows and facets they rely on, in the ways people
ask, with near misses from work, school, home, travel and fitness. Invented messages."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=2).respond(msg)


class HobbyTopicCase(unittest.TestCase):
    def lands(self, note, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, note, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefix, messages):
        for m in messages:
            c = ask(m)
            self.assertFalse((c.note or "").startswith(prefix), "%r -> %s: %s" % (m, c.note, c.text[:80]))


class CookingAndUpcyclingTest(HobbyTopicCase):
    def test_cooking_hobby(self):
        self.lands("hobbies.cooking.presentation", [
            "I've taken up cooking for fun. How do I plate my food so it looks like a restaurant dish?",
            "Any tips for making my dinners look more appetizing?"])
        self.lands("hobbies.cooking.recipe_development", [
            "I love experimenting in the kitchen. How do I come up with my own recipes?",
            "What's the best way to tweak a recipe and make it my own dish?"])
        self.lands("hobbies.cooking.techniques", ["Cooking is my new hobby. Which basic techniques should every cook know?"])

    def test_upcycling(self):
        self.lands("hobbies.upcycling.ideas", ["I want a creative hobby. Do you have any upcycling project ideas?"])
        self.lands("hobbies.upcycling.clothes", ["What can I make out of my old jeans?"])
        self.lands("hobbies.upcycling.jars_bottles", ["I have a pile of empty glass jars. What can I make with them?"])

    def test_near_misses(self):
        self.avoids("hobbies.cooking", [
            "I have a work presentation about our food delivery app tomorrow. Any tips?",
            "How can I create my own workout plan?",
            "How do I get my license plate renewed?"])
        self.avoids("hobbies.upcycling", [
            "What household items can I use for a science experiment with my kids?",
            "Where can I donate my old clothes?",
            "How do I sterilize glass jars for canning?"])


class PhotographyTest(HobbyTopicCase):
    def test_printing(self):
        # "Best place to order prints" asks go to technology.apps.photo_prints (tested in test_apps_by_purpose).
        self.lands("hobbies.photo.print_where", ["Where can I get my photos printed?",
                                                 "Where do people get photos printed these days?"])
        self.lands("hobbies.photo.print_paper", ["Should I print my photos on glossy or matte paper?"])
        self.lands("hobbies.photo.print_size", ["How big can I print a photo from my phone?"])
        self.lands("hobbies.photo.print_home", ["Is it worth buying a photo printer to print at home?"])

    def test_light_raw_and_selling(self):
        self.lands("hobbies.photo.golden_hour", ["Photographers keep talking about the golden hour. What is it?"])
        self.lands("hobbies.photo.harsh_light", ["How do I take portraits in harsh midday sun?"])
        self.lands("hobbies.photo.flash_natural", ["Is natural light better than flash for photos of my kids?"])
        self.lands("hobbies.photo.raw", ["My camera can shoot RAW or JPEG. Which should I pick for my photos?"])
        self.lands("hobbies.photo.sell", ["Is stock photography a good way to make money from my pictures?"])

    def test_rows_and_skills(self):
        self.lands("hobby.skill.photo.background_blur", ["How do I get that blurred background look in my shots?"])
        self.lands("hobby.skill.photo.rule_of_thirds", ["How do I use the rule of thirds when I take pictures?"])
        self.lands("hobby.photography.start", ["I just got into photography. How do I start learning?"])
        self.lands("hobby.photography.first", ["I'm new to photography. What are some easy subjects to practice on?"])
        self.assertEqual(ask("What is the rule of thirds in photography?").module, "glossary")

    def test_near_misses(self):
        self.avoids("hobbies.photo", [
            "How can I get more natural light into my apartment?",
            "Is raw chicken safe to eat if it smells fine?",
            "Why is the golden hour after birth so important for babies?",
            "My printer says it's offline. How do I fix it?"])
        self.avoids("hobby.skill.photo", ["How do I blur my background on Zoom calls?"])


class SportyTest(HobbyTopicCase):
    def test_injuries(self):
        self.lands("fitness.injury.prevent_general", [
            "I'm looking for a new hobby, something sporty. How can I avoid injuries?",
            "I want to get more active with a new sport. How do I prevent injuries?"])
        self.lands("hobbies.sporty.common_injuries", ["What are the most common sports injuries for beginners?"])
        self.lands("hobbies.sporty.after_injury", ["I'm new to sports. What should I do if I get hurt playing?"])

    def test_sports_psychology(self):
        self.lands("hobbies.sports_psych.how_it_helps", ["How does sports psychology help athletes perform better?"])
        self.lands("hobbies.sports_psych.techniques", ["What techniques do sports psychologists teach?"])
        self.lands("hobbies.sports_psych.become", ["What degree do I need to become a sports psychologist?"])
        self.lands("hobbies.sports_psych.visualization", ["How does visualization help athletes before a race?"])
        self.lands("hobbies.sports_psych.flow", ["What does it mean when athletes say they're in the zone?"])
        self.lands("hobbies.sports_psych.mental_toughness", ["I'm curious about sports psychology. What is mental toughness?"])
        self.lands("hobbies.sports_psych.choking", ["Why do athletes choke under pressure in big moments?"])

    def test_named_sports_keep_their_answers(self):
        self.avoids("hobbies.sporty", [
            "I want to start running. How do I avoid injuries?",
            "What are some common injuries for tennis players?",
            "How do I avoid injuries at work when lifting boxes?",
            "How can I keep my dog from getting hurt at the park?"])
        self.avoids("hobbies.sports_psych", [
            "What's the best software for data visualization?",
            "How do I improve cash flow in my small business?",
            "My blood pressure is high. What should I do?"])


class HobbyTakeAndCollectionTest(HobbyTopicCase):
    def test_a_sport_as_a_hobby_gets_the_hobby_take(self):
        self.lands("hobby.swimming.take", ["I want an active new pastime. What do you think about swimming?"])
        self.lands("hobby.golf.take", ["I'm looking for a sporty hobby. How about golf?"])
        self.assertEqual(ask("What do you think about tennis?").module, "sports")

    def test_starting_a_collection_before_a_bare_ask(self):
        self.lands("hobby.collect.postcards.start", ["I'd like to start collecting postcards. Any tips?"])
        self.lands("hobby.collect.comics.start", ["I'm thinking of starting a comic collection. Any advice?"])


class HobbyContextTest(HobbyTopicCase):
    def test_interested_in_is_a_hobby_context(self):
        self.lands("hobby.video_games.take", ["I'm interested in gaming. What do you think about it?"])
        self.lands("hobby.cooking.start", ["I'm interested in cooking. Where should I begin?"])
        self.lands("hobby.baking.supplies", ["I'm curious about baking. What do I need to buy to start?"])
        self.lands("hobby.reading.start", ["I'm interested in reading more. How do I get started?"])

    def test_new_cells(self):
        self.lands("hobby.chess.supplies", ["I'm interested in chess. What do I need to get started?"])
        self.lands("hobby.board_games.first", ["I want to get into board games. What are some easy games for beginners?"])
        self.lands("hobby.video_games.improve", ["I'm into video games as a hobby. How can I improve my skills?"])
        self.lands("hobby.woodworking.supplies", ["I'm interested in woodworking. What tools do I need to start?"])
        self.lands("hobby.sewing.supplies", ["I'm interested in sewing. What do I need to get started?"])
        self.lands("hobby.lego.start", ["I'm interested in LEGO as an adult hobby. How do I get started?"])

    def test_a_stated_plan_gets_the_take(self):
        self.lands("hobby.pottery.take", ["I want a creative outlet. I'm thinking about trying pottery."])
        self.lands("hobby.calligraphy.take", ["I need a new pastime. I'd like to try calligraphy."])
        self.avoids("hobby.", ["I'm thinking about trying to fix my leaky sink.",
                               "I want to try the new Thai restaurant downtown."])

    def test_hobby_terms_are_defined(self):
        for term in ["geocaching", "amigurumi", "speedrunning", "music production", "permaculture", "kinesiology",
                     "street photography", "molecular gastronomy"]:
            self.assertEqual(ask("I'm interested in %s. What is it?" % term).module, "glossary", term)
        self.avoids("hobbies.cooking", ["What is gold plating?"])


class ReadingTest(HobbyTopicCase):
    def test_library(self):
        self.lands("hobbies.reading.library_ebooks", ["Can I read library books on my Kindle for free?"])
        self.lands("hobbies.reading.library_holds", ["The library book I want is always checked out. What can I do?"])
        self.lands("hobbies.reading.library_loans", ["How do I renew my library books before they're overdue?"])
        self.lands("hobbies.reading.library_offers", ["Besides books, what does the library offer?"])

    def test_finding_books_and_authors(self):
        self.lands("hobbies.reading.find_books", ["How do I figure out what to read next?"])
        self.lands("hobbies.reading.authors", ["Who are some of the greatest writers to read?"])
        self.lands("hobbies.reading.best_selling", ["Which novel has sold the most copies ever? Is it the best selling novel?"])

    def test_one_pick_for_a_singular_ask(self):
        self.lands("hobbies.reading.pick_mystery", ["I need a new book to read. What's a good detective story?"])
        self.lands("hobbies.reading.pick_fantasy", ["Can you recommend a fantasy novel for a beginner?"])
        self.lands("hobbies.reading.pick_scifi", ["What's a fun sci-fi novel to start with?"])
        self.lands("hobbies.reading.pick_ya", ["What's a good young adult novel?"])
        self.assertEqual(ask("What are some good fantasy books?").note, "hobby.fantasy_books")
        self.assertEqual(ask("Can you suggest some historical fiction books?").note, "hobby.historical_fiction_books")

    def test_near_misses(self):
        self.avoids("hobbies.reading", [
            "Can you recommend a romantic place to book for our anniversary dinner?",
            "I read about the mystery of the Bermuda Triangle. What happened there?",
            "What's a good fantasy football team name?",
            "How do I renew my passport?"])


class GameDevTest(HobbyTopicCase):
    def test_game_dev_row_cells(self):
        self.lands("hobby.game_dev.time", ["I'd like to get into game development. How long does a small game take?"])
        self.lands("hobby.game_dev.first", ["I'm learning game development. What should my first game be?"])
        self.lands("hobby.game_dev.supplies", ["I want to try making games. What do I need to get started?"])

    def test_entries(self):
        self.lands("hobbies.gamedev.math", ["How much math do I need for game development?"])
        self.lands("hobbies.gamedev.python", ["Can I make games with Python?"])
        self.lands("hobbies.gamedev.engine_free", ["Is Godot free to use for a commercial game?"])
        self.lands("hobbies.gamedev.art_software", ["What tools should I use to make pixel art for my game?"])
        self.lands("hobbies.gamedev.game_jam", ["Should I join a game jam as a beginner?"])
        self.lands("hobbies.gamedev.publish", ["How do I publish my indie game on Steam?"])

    def test_supplies_facet_skips_need_to_know(self):
        self.assertNotEqual(ask("I'm into game development. Do I need to know calculus?").note,
                            "hobby.game_dev.supplies")

    def test_near_misses(self):
        self.avoids("hobbies.gamedev", [
            "What are some fun math games for kids?",
            "How do I clean my clothes with a steam iron?",
            "Is a python a good pet snake?"])


class ArtsAndLifeTest(HobbyTopicCase):
    def test_painting_and_music_facts(self):
        self.lands("hobby.skill.painting.clean_brushes", ["I just started painting. What's the best way to clean brushes?"])
        self.lands("hobby.skill.watercolor.muddy", ["Why do my watercolors look muddy, and how do I fix it?"])
        self.lands("hobbies.painting.dry_time", ["How long does oil paint take to dry?"])
        self.lands("hobbies.painting.easiest_kind", ["What medium should I start with as a beginner painter?"])
        self.lands("hobbies.music.read_music_needed", ["Can I learn guitar without reading music?"])
        self.lands("hobbies.music.best_age", ["Am I too old to learn the violin at 45?"])
        self.lands("hobby.skill.songwriting.lyrics", ["How do I start writing songs on my guitar?"])
        self.assertEqual(ask("Is it easier to learn piano or guitar?").note, "music.piano_guitar")

    def test_hobby_life(self):
        self.lands("hobbies.life.find_time", ["I work full time. How can I make time for my painting?"])
        self.lands("hobbies.life.motivation", ["I always lose interest in my hobbies after a month. How do I stick with it?"])
        self.lands("hobbies.life.sell_crafts", ["Where can I sell the jewelry I make?"])
        self.lands("hobbies.life.make_money", ["Can I turn my hobby into a business?"])
        self.lands("hobbies.life.introvert", ["I'm an introvert. What hobbies would suit me?"])
        self.lands("hobbies.life.choose", ["How do I find a hobby I'll actually enjoy?"])
        self.lands("hobby.kinds.family_creative", ["I want a creative hobby I can do with my kids. Any ideas?"])
        self.lands("hobby.creative.class", ["I'd like a new creative hobby. Where can I take art classes?"])

    def test_near_misses(self):
        self.avoids("hobbies.painting", [
            "How long does wall paint take to dry before a second coat?",
            "How do I cure my art block?",
            "How long does nail polish take to dry?"])
        self.avoids("hobbies.life", [
            "How can I find time to exercise with a busy job?",
            "How can I make money as a freelance writer?",
            "I'm traveling alone for the first time. Any tips?",
            "Where can I sell my old car?"])


class FirstQuestionTest(HobbyTopicCase):
    def test_gaming(self):
        self.lands("hobbies.gaming.find_players", ["I just got into online gaming. How can I find friends to play with?"])
        self.lands("hobbies.gaming.streaming", ["I play a lot of video games. How do I become a Twitch streamer?"])
        self.lands("hobbies.gaming.how_much", ["I love gaming. How many hours a day is a healthy amount?"])
        self.lands("hobbies.gaming.addiction", ["I think I'm spending too much time gaming. How do I cut back?"])
        self.lands("hobbies.gaming.headset", ["What's the best headset for PC gaming?"])
        # "Recommend a good open world game" asks go to ent.qualified.video_game_genres (test_qualified_lists).
        self.lands("hobbies.gaming.pick_open_world", ["I want an open world game I can sink hours into.",
                                                      "I'm looking for an open world game to get lost in."])
        self.avoids("hobbies.gaming", ["My daughter plays video games all day. How much is too much?",
                                       "What's a good headset for work calls on my PC?"])

    def test_music_reading_photo_garden_psych(self):
        self.lands("hobbies.music.find_musicians", ["I play the drums. Where can I meet other musicians to jam with?"])
        self.lands("hobbies.music.home_recording", ["What equipment do I need to record music at home?"])
        self.lands("hobbies.reading.library_borrowing", ["I've never used a library. How does borrowing books work there?"])
        self.lands("hobbies.reading.bestsellers_now", ["I need a new book. What's on the bestseller list right now?"])
        self.lands("hobbies.photo.print_home", ["Can I print my photos at home with a regular printer?"])
        self.lands("hobbies.garden.companions", ["Which vegetables should I plant together in my garden?"])
        self.lands("hobbies.sports_psych.famous", ["Can you recommend some books on sports psychology?"])
        self.lands("hobby.painting.take", ["I want a creative hobby. I have always wanted to learn how to paint."])
        self.avoids("hobbies.music", ["I'm interested in tennis. How do I find people to play with?"])


class FollowUpFacetTest(HobbyTopicCase):
    def test_cost_hard_time_improve_and_benefits(self):
        self.lands("hobby.creative.cost", ["I want to start a creative hobby, but is it expensive?"])
        self.lands("hobby.instrument.cost", ["I'm interested in learning an instrument. How much does it cost?"])
        self.lands("hobby.cooking.time", ["I'm curious about cooking. How long does it take to learn?"])
        self.lands("hobby.video_games.hard", ["I'm interested in gaming as a hobby. Is it hard to get into?"])
        self.lands("hobby.drawing.improve", ["I've started drawing for fun. How can I get better?"])
        self.lands("hobby.baking.cost", ["I'm interested in baking as a hobby. Is it expensive?"])
        self.lands("hobby.cooking.take", ["I'm interested in cooking as a hobby. What are the benefits?"])
        self.avoids("hobby.", ["My doctor wants me on statins. What are the benefits?"])


class FavoritesTest(HobbyTopicCase):
    def test_the_bots_own_picks(self):
        self.lands("hobbies.favorites.book", ["I need something new to read. Do you have a favorite book?"])
        self.lands("hobbies.favorites.painter", ["I've started painting. Who is your favourite artist?"])
        self.lands("hobbies.favorites.hobby", ["I'm bored lately. What do you like to do for fun?"])
        self.lands("hobbies.favorites.video_game", ["I'm interested in gaming. What's your favorite video game?"])
        self.avoids("hobbies.favorites", ["My daughter's favorite book is Matilda. What else would she like?",
                                          "My favorite artist is Taylor Swift. Any similar singers?",
                                          "What's your favorite football team?"])

    def test_a_camera_pick_leads_with_the_recommendation(self):
        self.lands("camera.choose", ["I'm getting into photography. What kind of camera should I buy?"])
        self.lands("camera.types", ["What kinds of cameras are there?"])


if __name__ == "__main__":
    unittest.main()
