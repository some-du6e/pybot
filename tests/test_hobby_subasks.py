"""Sub-asks inside a hobby (task #589): painter styles, paint grades, game engines and reviews, collection
care, making music remotely, home recording rooms and garden tool care, with near misses that belong to
other areas. Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class SubAskTest(unittest.TestCase):
    def lands(self, entry, messages):
        for m in messages:
            c = ask(m)
            self.assertEqual(c.note, entry, "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def avoids(self, prefix, messages):
        for m in messages:
            c = ask(m)
            self.assertFalse((c.note or "").startswith(prefix), "%r -> %s: %s" % (m, c.note, c.text[:80]))

    def test_art_styles(self):
        self.lands("hobbies.art_styles.van_gogh", [
            "What style did Van Gogh paint in?",
            "I just took up painting and I adore Van Gogh. How can I get that thick swirly look?"])
        self.lands("hobbies.art_styles.impressionism", ["How can I paint in an impressionist style?"])
        self.lands("hobbies.art_styles.bob_ross", ["How do I paint like Bob Ross?"])
        self.lands("hobbies.art_styles.pop_art", [
            "My grandkid loves Warhol's soup cans. How can we make art like that together?"])
        self.assertTrue(ask("How can I paint in an impressionist style?").text.startswith("Impressionism is"))
        self.avoids("hobbies.art_styles", [
            "Who painted the Mona Lisa?",
            "Where can I look at Monet's paintings in person?",
            "I love the soft look of Monet's water lilies. Where can I see them?",
            "How do I cook pollock so it stays moist?"])

    def test_paint_grade(self):
        self.lands("hobbies.paints.grade", [
            "Are artist quality watercolors worth the extra money?",
            "I'm new to watercolor. Are expensive paints really better than cheap ones?"])
        self.avoids("hobbies.paints", [
            "Is acrylic painting worth it as a hobby?",
            "Should I pay more for paint for my bedroom walls?"])

    def test_games(self):
        self.lands("hobbies.games.engine_pick", ["What's the easiest game engine for a total beginner?"])
        self.lands("hobbies.games.no_code", ["Do I need to know how to code to make a video game?"])
        self.lands("hobbies.games.review_trust", ["Can I trust user reviews on Steam?"])
        self.avoids("hobbies.games", [
            "What's the best search engine for privacy?",
            "Is this gaming laptop seller trustworthy?",
            "Should I use Unity or Godot for my first game?"])

    def test_collections(self):
        self.lands("hobbies.collection.sun_fading", [
            "How do I stop my comic book covers from fading in the sun?"])
        self.lands("hobbies.collection.find_collectors", [
            "Where can I meet other coin collectors?",
            "I collect Funko Pops but none of my friends do. Are there groups for this?"])
        self.assertIn("r/coins", ask("Where can I meet other coin collectors?").text)
        self.lands("hobbies.collection.record_order", [
            "Is it better to organize my LPs by artist or by genre?"])
        self.avoids("hobbies.collection", [
            "My jeans are fading, how do I stop it?",
            "How do I collect donations for my community garden?"])

    def test_music_making(self):
        self.lands("hobbies.music_making.remote_collab", [
            "How can my bandmates and I jam together when we live far apart?"])
        self.lands("hobbies.music_making.recording_room", ["How do I make my podcast sound less echoey at home?"])
        self.assertIn("12th fret", ask("My acoustic guitar recordings at home sound thin. What can I do?").text)
        self.avoids("hobbies.music_making", [
            "Why does my empty room echo so much?",
            "How do I learn guitar online with a friend?"])

    def test_garden_tools(self):
        self.lands("hobbies.garden_tools.store", ["How do I keep my garden tools from rusting over winter?"])
        self.lands("hobbies.garden_tools.sharpen", ["How do I sharpen loppers?"])
        self.avoids("hobbies.garden_tools", ["How do I clean up leaves with a rake?"])

    def test_book_prizes(self):
        self.lands("hobbies.book_prizes.pulitzer", ["Which Pulitzer fiction winners are worth reading?"])
        self.lands("hobbies.book_prizes.hugo", ["Any good Hugo award winners for someone new to sci-fi?"])
        self.lands("hobbies.book_prizes.nobel", ["Which Nobel laureate should I start with?"])
        self.lands("hobbies.book_prizes.eligibility", ["Is the Pulitzer Prize only for American authors?"])
        self.avoids("hobbies.book_prizes", [
            "What are some popular literary awards?",
            "Who won the Nobel Peace Prize last year?"])

    def test_phone_photo_and_recipe_log(self):
        self.lands("hobbies.photo.phone_genres", ["What kind of photography can I do with just my iPhone?"])
        self.lands("hobbies.cooking.recipe_log", [
            "I keep changing my sourdough recipe and forget what worked. How should I log my attempts?"])
        self.avoids("hobbies.photo.phone_genres", ["What's the best phone for photography?"])

    def test_choking_under_pressure(self):
        self.lands("hobbies.sport.choking", [
            "I miss free throws in games but make them in practice. How do I handle the pressure?"])
        self.avoids("hobbies.sport", [
            "My baby keeps choking on food, what should I do?",
            "I get nervous before job interviews. Any tips?"])

    def test_garden_and_library(self):
        self.lands("hobbies.garden.before_frost", ["What can I still grow in late summer before it gets cold?"])
        self.lands("hobbies.garden_tools.spade_shovel", ["What's the difference between a spade and a shovel?"])
        self.lands("hobbies.reading.library_card_needs", ["What do I need to bring to sign up for a library card?"])
        self.avoids("hobbies.garden.before_frost", ["How do I protect my tomatoes from frost tonight?"])
        self.avoids("hobbies.reading.library_card_needs", ["Are library cards free?", "I lost my library card, what do I do?"])

    def test_painting_collections_gamedev_glue(self):
        self.lands("hobbies.art_how.abstract_start", ["How do I start painting abstract art?"])
        self.lands("hobbies.art_how.wet_on_wet", ["What's the difference between wet-on-wet and wet-on-dry watercolor?"])
        self.lands("hobbies.collection.dust", ["How do I keep dust off the figurines on my open shelves?"])
        self.lands("hobbies.collection.in_box", ["Should I keep my action figures in their original boxes?"])
        self.lands("hobbies.gamedev.csharp_cpp", ["Should I learn C# or C++ for game development?"])
        self.lands("hobbies.gamedev.how_long", ["How long does it take to make a simple video game?"])
        self.lands("hobbies.crafts.glue", ["What's the best glue for paper crafts?"])
        self.avoids("hobbies.crafts.glue", ["How do I get hot glue off my carpet?"])
        self.avoids("hobbies.gamedev.how_long", ["How long does it take to beat Elden Ring?"])
        self.avoids("hobbies.collection.dust", ["How do I clean dust out of my laptop fan?"])

    def test_smaller_hobby_asks(self):
        self.lands("hobbies.painting.acrylic_drying", [
            "My acrylics dry on my palette before I can use them. Any tricks?"])
        self.lands("hobbies.photo.blurry", ["Why are my pictures always blurry at night?"])
        self.lands("hobbies.photo.prime_lens", ["What is a prime lens?"])
        self.lands("hobbies.collection.display_lego_cards", ["How do I display my baseball cards?"])
        self.lands("hobbies.music_making.chord_progression", ["What chords sound good together for a pop song?"])
        self.lands("hobbies.sport.psychologist", ["What does a sports psychologist actually do?"])
        self.lands("hobbies.games.get_better", ["How can I stop losing in ranked Valorant matches?"])
        self.lands("hobbies.garden.community_plot_worth", ["Is it worth joining a community garden?"])
        self.avoids("hobbies.photo", ["My vision is blurry when I read. Should I worry?", "Is Amazon Prime worth it?"])
        self.avoids("hobbies.games.get_better", ["How do I get better at chess?",
                                                 "How do I get my kid to stop playing Fortnite so much?"])
        self.avoids("hobbies.painting", ["My nail polish dries too fast, what do I do?"])
        self.avoids("hobbies.garden.community_plot_worth", ["How do I start a community garden in my neighborhood?"])
        self.lands("hobbies.garden.yellow_lower_leaves", [
            "The lower leaves on my pepper plants are turning yellow. Is that normal?"])
        self.avoids("hobbies.garden.yellow_lower_leaves", ["My pothos has yellow leaves, what am I doing wrong?"])


if __name__ == "__main__":
    unittest.main()
