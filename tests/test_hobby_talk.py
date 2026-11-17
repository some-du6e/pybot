"""Creative hobbies (pybot/modules/hobby_talk.py, tables in pybot/knowledge/hobbies/)."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


def note(msg):
    return reply(msg).note


class TakeTest(unittest.TestCase):
    def test_take_on_a_named_hobby(self):
        for msg, want in [
            ("I want a creative hobby. What do you think about pottery?", "hobby.pottery.take"),
            ("I need a new pastime. How about knitting?", "hobby.knitting.take"),
            ("Looking for something creative to do on weekends. Thoughts on calligraphy?", "hobby.calligraphy.take"),
            ("I'm thinking of taking up woodworking as a hobby. What do you think?", "hobby.woodworking.take"),
            ("Would candle making be a fun hobby for me?", "hobby.candle_making.take"),
            ("Is origami a good hobby for a beginner?", "hobby.origami.take"),
            ("My friends say I should find a hobby. Should I try scrapbooking?", "hobby.scrapbooking.take"),
            ("I'm after a creative outlet. What's your opinion on watercolor?", "hobby.watercolor.take"),
            ("I want a fresh pastime, ideally creative. What do you reckon about writing?", "hobby.creative_writing.take"),
            ("I'm looking for a hobby I can do in my spare time. What do you think about baking?", "hobby.baking.take"),
            ("Do you think embroidery is a relaxing hobby?", "hobby.embroidery.take"),
            ("I've been wanting to try birdwatching. Is it worth it?", "hobby.birdwatching.take"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_yes_no_take_opens_with_yes(self):
        self.assertTrue(reply("Is woodworking a good hobby to pick up?").text.startswith("Yes, woodworking"))
        self.assertTrue(reply("I want a new hobby. Is LEGO a good choice?").text.startswith("Yes, LEGO"))
        self.assertFalse(reply("I'm into crafts. What do you think about crochet?").text.startswith("Yes"))


class SportTakeTest(unittest.TestCase):
    def test_sport_takes_in_a_hobby_context(self):
        for msg, want in [
            ("I want a sporty pastime. What's your view on tennis?", "hobby.tennis.take"),
            ("I need a new hobby to stay active. How about pickleball?", "hobby.pickleball.take"),
            ("I'd like a hobby that gets me outside. Is kayaking a good choice?", "hobby.kayaking.take"),
            ("I'm thinking of taking up karate as a hobby. What do you think?", "hobby.martial_arts.take"),
            ("I want a fun new hobby. Thoughts on bowling?", "hobby.bowling.take"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_hobby_needs(self):
        for msg, want in [
            ("I want a new hobby that keeps me active. Any ideas?", "hobby.kinds.sporty"),
            ("I'd like a hobby that keeps my mind sharp. Any suggestions?", "hobby.kinds.challenging"),
            ("I'm after a hobby I can share with my kids. What would you suggest?", "hobby.kinds.family"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_sport_near_misses(self):
        for msg in ["What do you think about tennis?", "Who is the best basketball player ever?",
                    "I love watching golf. Who won the Masters?", "What do you think about jet skiing?",
                    "I play soccer on weekends. How do I avoid shin splints?"]:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).module, "hobby_talk", msg)


class FacetTest(unittest.TestCase):
    def test_craft_facets(self):
        for msg, want in [
            ("I just bought my first crochet hook. What should I make first?", "hobby.crochet.first"),
            ("I'd love to get into soap making. What do I need?", "hobby.soap_making.supplies"),
            ("I want to learn calligraphy. Where should I start?", "hobby.calligraphy.start"),
            ("I've been curious about macrame. Is it hard to learn?", "hobby.macrame.hard"),
            ("I'm getting into polymer clay. Any tips for a complete beginner?", "hobby.polymer_clay.start"),
            ("How do I get started with cross stitch?", "hobby.cross_stitch.start"),
            ("I'm interested in jewelry making. What tools do I need?", "hobby.jewelry_making.supplies"),
            ("Is pottery an expensive hobby?", "hobby.pottery.cost"),
            ("I'm keen to try whittling. What supplies should I buy?", "hobby.whittling.supplies"),
            ("I'd like to try resin art. How do I begin?", "hobby.resin_art.start"),
            ("I'm new to knitting. What are some easy projects for beginners?", "hobby.knitting.first"),
            ("I want to try watercolor. What do I need to buy?", "hobby.watercolor.supplies"),
            ("I just started crocheting. What are some easy first projects?", "hobby.crochet.first"),
            ("What are good beginner woodworking projects?", "hobby.woodworking.first"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)


class LikesTest(unittest.TestCase):
    def test_hobbies_that_build_on_a_liking(self):
        for msg, want in [
            ("I want a creative hobby. I really love music.", "hobby.likes.music"),
            ("I'm hunting for a creative pastime. I'm really into fashion.", "hobby.likes.fashion"),
            ("What creative hobbies would suit someone who loves reading?", "hobby.likes.reading"),
            ("I'm looking for a hobby. I've always enjoyed being outdoors. Any ideas?", "hobby.likes.nature"),
            ("I need a new creative hobby. I love making things with my hands.", "hobby.likes.hands"),
            ("Can you suggest hobbies for people who like video games?", "hobby.likes.games"),
            ("I like baking a lot. What other creative hobbies could I try?", "hobby.likes.baking"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_kinds_of_creative_hobby(self):
        for msg, want in [
            ("I'm looking for a creative hobby. Can you suggest something calming?", "hobby.kinds.relaxing"),
            ("I want a creative hobby but I'm on a tight budget. Any ideas?", "hobby.kinds.cheap"),
            ("I want a creative hobby, but I'm not very artistic.", "hobby.kinds.untalented"),
            ("I'd like a creative hobby I can do from home. Any suggestions?", "hobby.kinds.home"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)


class CollectionTest(unittest.TestCase):
    def test_keeping_a_collection(self):
        for msg, want in [
            ("I've started collecting coins. How should I store them?", "hobby.collect.coins.store"),
            ("My vinyl record collection is getting out of hand. How do I organize it?", "hobby.collect.vinyl.store"),
            ("I collect Pokemon cards. What's the best way to protect them?", "hobby.collect.cards.store"),
            ("My comic book collection is a mess. Any advice?", "hobby.collect.comics.store"),
            ("My collection keeps growing. How do I keep it organized?", "hobby.collect.any.store"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)


    def test_value_find_start(self):
        for msg, want in [
            ("I inherited my grandpa's coin collection. How do I find out what it's worth?", "hobby.collect.coins.value"),
            ("I collect old postcards. Where can I find more of them?", "hobby.collect.postcards.find"),
            ("I want to start a stamp collection. How do I begin?", "hobby.collect.stamps.start"),
            ("I've got a big collection of vinyl. Are any of my records valuable?", "hobby.collect.vinyl.value"),
            ("I collect antique teapots. Where's the best place to find new ones?", "hobby.collect.any.find"),
            ("My vinyl records are piling up. How should I store them?", "hobby.collect.vinyl.store"),
            ("Are my old comic books worth anything?", "hobby.collect.comics.value"),
            ("My kids have a ton of Pokemon cards. How can we keep them organized?", "hobby.collect.cards.store"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)


class GearSkillTest(unittest.TestCase):
    def test_gear_picks(self):
        for msg, want in [
            ("I'm getting into painting as a hobby. Which paint is best for a beginner?", "hobby.gear.painting.paint"),
            ("I want to start painting for fun. What brushes should I get?", "hobby.gear.painting.brushes"),
            ("I paint with acrylics as a hobby. Do I need an easel?", "hobby.gear.painting.easel"),
            ("I'm learning watercolor. What kind of paper should I use?", "hobby.gear.watercolor.paper"),
            ("I want to learn to sew. Can you recommend a sewing machine?", "hobby.gear.sewing.machine"),
            ("I'm learning to crochet. What size hook should I start with?", "hobby.gear.crochet.hook"),
            ("I want to make my own video games. Which game engine should I use?", "hobby.gear.game_dev.engine"),
            ("What's a good guitar for a total beginner?", "hobby.gear.music.guitar"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_skills(self):
        for msg, want in [
            ("I took up painting recently. How do I mix colors properly?", "hobby.skill.painting.mix_colors"),
            ("I love photography. Any tips for shooting portraits?", "hobby.skill.photo.portraits"),
            ("I'm into photography. How can I get good shots of the night sky?", "hobby.skill.photo.night"),
            ("How do I take better pictures of my dog?", "hobby.skill.photo.pets"),
            ("I've started drawing as a hobby. How do I draw faces?", "hobby.skill.drawing.faces"),
            ("I want to learn to play the piano. How do I read sheet music?", "hobby.skill.music.read_music"),
            ("I just started knitting. How do I cast on?", "hobby.skill.knitting.cast_on"),
            ("I play guitar for fun. How can I find other musicians to play with?", "hobby.skill.music.jam"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_more_facets(self):
        for msg, want in [
            ("I've just started painting for fun. Who are some famous painters I should know?", "hobby.painting.famous"),
            ("I paint as a hobby. How can I get better at it?", "hobby.painting.improve"),
            ("I'm into photography as a hobby. Can I just use my phone?", "hobby.photography.phone"),
            ("I want to learn an instrument. Should I take lessons or teach myself?", "hobby.instrument.class"),
            ("I'd like to try game development. Do I need to know how to code?", "hobby.game_dev.code"),
            ("I want a creative hobby. Are there any good online classes?", "hobby.creative.class"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)


class InstrumentTest(unittest.TestCase):
    def test_instrument_facets(self):
        for msg, want in [
            ("I just bought my first guitar. Which chords should I start with?", "hobby.guitar.first"),
            ("I've been practicing violin for a month. Is it hard to get good?", "hobby.violin.hard"),
            ("I'm teaching myself piano. How long until I can play real pieces?", "hobby.piano.time"),
            ("I got a ukulele for my birthday. What songs are good for beginners?", "hobby.ukulele.first"),
            ("I want to get into DJing. What gear do I need?", "hobby.dj.supplies"),
            ("I've taken up the drums. Do I need a real kit at home?", "hobby.drums.supplies"),
            ("I'm curious about the cello. What do you think?", "hobby.cello.take"),
            ("I play bass in a garage band. What should I practice?", "hobby.bass_guitar.practice"),
            ("I'd like to understand music theory. How do I begin?", "hobby.music_theory.start"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_instrument_skills(self):
        for msg, want in [
            ("I started guitar last week and my fingertips hurt. Is that normal?", "hobby.skill.guitar.sore_fingers"),
            ("I'm learning bass. How do I read tabs?", "hobby.skill.guitar.tabs"),
            ("I sing in a church choir. How can I reach high notes?", "hobby.skill.singing.high_notes"),
            ("I get really nervous playing piano in front of people. Any tips?", "hobby.skill.music.stage_fright"),
            ("I want to write a song for my girlfriend. How do I write lyrics?", "hobby.skill.songwriting.lyrics"),
            ("I'm getting into drawing, but I struggle with faces. Any advice?", "hobby.skill.drawing.faces_named"),
            ("I crochet every evening and my wrists hurt. What can I do?", "hobby.skill.crafts.hand_pain"),
            ("I made a batch of soy candles. How long should they cure?", "hobby.candle_making.time"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)


class NearMissTest(unittest.TestCase):
    def test_other_areas_keep_their_asks(self):
        for msg in [
            "I'm painting my kitchen cabinets. What supplies do I need?",
            "I'm painting the living room walls. Any tips for a beginner?",
            "I'm buying a camera for my job. What do you think about the Sony a6400?",
            "Any thoughts on cooking for a crowd of twenty?",
            "I'm writing my resume. How do I get started?",
            "We collect rainwater in barrels. How should we store it?",
            "I'm collecting survey data. How should I organize it?",
            "Is a knit sweater good for cold weather?",
            "I'm a teacher. Is drawing good for kids?",
            "Is photography a good career?",
            "Is it worth hiring a photographer for our wedding?",
            "I love music. Who invented the piano?",
            "I'm looking for a creative hobby. I love music. What instrument should I learn first?",
            "Should I learn to knit or crochet first?",
            "I'm interested in pottery. What is raku?",
            "Is Pottery Barn furniture worth the price?",
            "I'm trying to get fit. What do you think about running?",
            "I'm learning to bake. Is baking soda the same as baking powder?",
            "What's a good color palette for a small bedroom?",
            "Any tips on centering text in a Word document?",
            "What's a good keyboard for gaming?",
            "What's a good microphone for my podcast?",
            "How do I take care of my dog's teeth?",
            "I'm a coin collector. What are the rarest coins in the world?",
            "How should I store my tax records?",
            "Where can I buy stamps?",
            "What do you think about flu shots?",
            "What are some good champagne flutes?",
            "Should we hire a DJ for the office party?",
            "I love photography. My dog keeps barking at night. Any advice?",
            "How do I get more bass out of my car speakers?",
            # list asks for games belong to examples, not the first-project facet
            "Recommend some fun tabletop games for four players",
            "Can you suggest a few good card games to play with friends?",
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).module, "hobby_talk", msg)


if __name__ == "__main__":
    unittest.main()
