"""Sub-asks inside a hobby (task #589): painter styles, paint grades, game engines and reviews, collection
care, making music remotely, home recording rooms, garden tool care, book prizes, phone photography,
recipe logs, clutch nerves and library cards, with near misses that belong to other areas. Every message
here is invented for the test.

The test indexes only the #589 files and the knowledge files whose entries compete with them, so it loads
in about a second instead of warming the whole bot, and stays under the gate's test time limit on a loaded
machine. A near miss passes when none of the #589 entries answers it."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.cooking import planning
from pybot.knowledge.hobbies import (art_how, art_paints, art_styles, book_prizes, collection_care, craft_glue,
                                     game_picks, gamedev, garden_asks, garden_tools, gardening, library_asks,
                                     music_making, pastime_facts, photo_asks, photography, reading, recipe_log,
                                     sport_nerves)
from pybot.knowledge.school import everyday_life, everyday_nature, everyday_people
from pybot.knowledge.weather import cold_snow
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

_OURS = (art_how, art_paints, art_styles, book_prizes, collection_care, craft_glue, game_picks, garden_asks,
         garden_tools, library_asks, music_making, photo_asks, recipe_log, sport_nerves)
_RIVALS = (gamedev, gardening, pastime_facts, photography, reading, planning, everyday_life, everyday_nature,
           everyday_people, cold_snow)
_OUR_IDS = frozenset(e["id"] for m in _OURS for e in m.ENTRIES)


def _index():
    """A knowledge module over _OURS and _RIVALS only."""
    entries = [dict(e, source=m.__name__) for m in _OURS + _RIVALS for e in m.ENTRIES]
    k = Knowledge()
    saved = registry.knowledge_entries
    registry.knowledge_entries = lambda: entries
    try:
        k.warm()
    finally:
        registry.knowledge_entries = saved
    return k


_K = _index()


def pick(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0] if found else None


ROUTES = [
    ("What style did Van Gogh paint in?", "hobbies.art_styles.van_gogh"),
    ("I just took up painting and I adore Van Gogh. How can I get that thick swirly look?",
     "hobbies.art_styles.van_gogh"),
    ("How can I paint in an impressionist style?", "hobbies.art_styles.impressionism"),
    ("How do I paint like Bob Ross?", "hobbies.art_styles.bob_ross"),
    ("My grandkid loves Warhol's soup cans. How can we make art like that together?", "hobbies.art_styles.pop_art"),
    ("Are artist quality watercolors worth the extra money?", "hobbies.paints.grade"),
    ("I'm new to watercolor. Are expensive paints really better than cheap ones?", "hobbies.paints.grade"),
    ("How do I start painting abstract art?", "hobbies.art_how.abstract_start"),
    ("What's the difference between wet-on-wet and wet-on-dry watercolor?", "hobbies.art_how.wet_on_wet"),
    ("My acrylics dry on my palette before I can use them. Any tricks?", "hobbies.painting.acrylic_drying"),
    ("What's the easiest game engine for a total beginner?", "hobbies.games.engine_pick"),
    ("Do I need to know how to code to make a video game?", "hobbies.games.no_code"),
    ("Can I trust user reviews on Steam?", "hobbies.games.review_trust"),
    ("Should I learn C# or C++ for game development?", "hobbies.gamedev.csharp_cpp"),
    ("How long does it take to make a simple video game?", "hobbies.gamedev.how_long"),
    ("How can I stop losing in ranked Valorant matches?", "hobbies.games.get_better"),
    ("How do I stop my comic book covers from fading in the sun?", "hobbies.collection.sun_fading"),
    ("Where can I meet other coin collectors?", "hobbies.collection.find_collectors"),
    ("I collect Funko Pops but none of my friends do. Are there groups for this?",
     "hobbies.collection.find_collectors"),
    ("Is it better to organize my LPs by artist or by genre?", "hobbies.collection.record_order"),
    ("How do I keep dust off the figurines on my open shelves?", "hobbies.collection.dust"),
    ("Should I keep my action figures in their original boxes?", "hobbies.collection.in_box"),
    ("How do I display my baseball cards?", "hobbies.collection.display_lego_cards"),
    ("How can my bandmates and I jam together when we live far apart?", "hobbies.music_making.remote_collab"),
    ("How do I make my podcast sound less echoey at home?", "hobbies.music_making.recording_room"),
    ("What chords sound good together for a pop song?", "hobbies.music_making.chord_progression"),
    ("How do I keep my garden tools from rusting over winter?", "hobbies.garden_tools.store"),
    ("How do I sharpen loppers?", "hobbies.garden_tools.sharpen"),
    ("What's the difference between a spade and a shovel?", "hobbies.garden_tools.spade_shovel"),
    ("What can I still grow in late summer before it gets cold?", "hobbies.garden.before_frost"),
    ("Is it worth joining a community garden?", "hobbies.garden.community_plot_worth"),
    ("The lower leaves on my pepper plants are turning yellow. Is that normal?",
     "hobbies.garden.yellow_lower_leaves"),
    ("Which Pulitzer fiction winners are worth reading?", "hobbies.book_prizes.pulitzer"),
    ("Any good Hugo award winners for someone new to sci-fi?", "hobbies.book_prizes.hugo"),
    ("Which Nobel laureate should I start with?", "hobbies.book_prizes.nobel"),
    ("Is the Pulitzer Prize only for American authors?", "hobbies.book_prizes.eligibility"),
    ("What kind of photography can I do with just my iPhone?", "hobbies.photo.phone_genres"),
    ("Why are my pictures always blurry at night?", "hobbies.photo.blurry"),
    ("What is a prime lens?", "hobbies.photo.prime_lens"),
    ("I keep changing my sourdough recipe and forget what worked. How should I log my attempts?",
     "hobbies.cooking.recipe_log"),
    ("I miss free throws in games but make them in practice. How do I handle the pressure?",
     "hobbies.sport.choking"),
    ("What does a sports psychologist actually do?", "hobbies.sport.psychologist"),
    ("What do I need to bring to sign up for a library card?", "hobbies.reading.library_card_needs"),
    ("What's the best glue for paper crafts?", "hobbies.crafts.glue"),
    ("Where can I find a community of stamp collectors?", "hobbies.collection.find_collectors"),
    ("Can sports psychology help me with my golf game?", "hobbies.sport.psychologist"),
    ("What will I need to get a library card in my new city?", "hobbies.reading.library_card_needs"),
]

NEAR_MISSES = [
    "Who painted the Mona Lisa?",
    "Where can I look at Monet's paintings in person?",
    "I love the soft look of Monet's water lilies. Where can I see them?",
    "How do I cook pollock so it stays moist?",
    "Is acrylic painting worth it as a hobby?",
    "Should I pay more for paint for my bedroom walls?",
    "My nail polish dries too fast, what do I do?",
    "What's the best search engine for privacy?",
    "Is this gaming laptop seller trustworthy?",
    "Should I use Unity or Godot for my first game?",
    "How much time should my kid spend on video games each day?",
    "How do I get better at chess?",
    "My jeans are fading, how do I stop it?",
    "Can I dry my wet books in the sun?",
    "How do I collect donations for my community garden?",
    "How do I find records of my ancestors?",
    "What dust collection system should I get for my woodshop?",
    "My toddler's toys are loose everywhere. How do I keep them tidy?",
    "Why does my empty room echo so much?",
    "How do I learn guitar online with a friend?",
    "How do I clean up leaves with a rake?",
    "How do I protect my tomatoes from frost tonight?",
    "How do I start a community garden in my neighborhood?",
    "My pothos has yellow leaves, what am I doing wrong?",
    "What are some popular literary awards?",
    "Who won the Nobel Peace Prize last year?",
    "What's the best phone for photography?",
    "My vision is blurry when I read. Should I worry?",
    "Is Amazon Prime worth it?",
    "My baby keeps choking on food, what should I do?",
    "I get nervous before job interviews. Any tips?",
    "Are library cards free?",
    "I lost my library card, what do I do?",
    "How do I get hot glue off my carpet?",
    "What glue works on wood for fixing a chair?",
    "Where can I donate old toys in my community?",
    "What are the benefits of a community garden for a neighborhood?",
    "How does a community garden help the environment?",
    "Do kids need a library card to use the computers?",
    "What flowers can I plant in early fall?",
    "What garden chores should I do in early fall?",
    "My daughter feels a lot of pressure in her soccer games. How can I support her?",
    "How do I become a sports psychologist?",
    "How do I make my home theater sound better?",
    "How do I explain abstract art to my kids?",
]


class SubAskTest(unittest.TestCase):
    def test_routes(self):
        for msg, entry in ROUTES:
            c = pick(msg)
            self.assertEqual(c.note if c else None, entry, "%r -> %s" % (msg, c.text[:80] if c else None))

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            c = pick(msg)
            self.assertNotIn(c.note if c else None, _OUR_IDS, "%r -> %s" % (msg, c.text[:80] if c else None))

    def test_answer_variants(self):
        self.assertTrue(pick("How can I paint in an impressionist style?").text.startswith("Impressionism is"))
        self.assertIn("r/coins", pick("Where can I meet other coin collectors?").text)
        self.assertIn("12th fret", pick("My acoustic guitar recordings at home sound thin. What can I do?").text)
        self.assertNotIn("blight", pick("The lower leaves on my pepper plants are turning yellow. Is that normal?").text)


if __name__ == "__main__":
    unittest.main()
