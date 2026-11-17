"""Examples module: list asks ("what are some popular X", "what types of X are there") name real
examples from pybot/knowledge/lists/. Every message here is invented for the test."""

import re
import time
import unittest

from pybot import Bot
from pybot.core import bot as core_bot
from pybot.core.types import Context
from pybot.modules.examples import MODULE, is_bare
from pybot.understanding.normalize import make_turn

# (message, expected row id)
HITS = [
    ("Which board games are fun with a big group of friends?", "ent.board_games"),
    ("Name a few good tabletop games for game night", "ent.board_games"),
    ("My son wants to try a martial art. What are the main kinds?", "fitness.martial_arts"),
    ("what kinds of mattresses can i choose from", "home.mattresses"),
    ("Could you list some herbal teas that are nice before bed?", "food.herbal_teas"),
    ("I'm shopping for a mattress soon. What types are out there?", "home.mattresses"),
    ("What are the different swimming strokes called?", "sports.swimming_strokes"),
    ("which positions are there on a basketball team?", "sports.basketball_positions"),
    ("Give me some examples of amphibians", "life.amphibians"),
    ("What are the layers of the atmosphere called?", "earth.atmosphere_layers"),
    ("Tell me some popular podcasts for my commute", "ent.podcasts"),
    ("what r some popular card games to play at a family reunion", "ent.card_games"),
    ("Can you recommend board games that work with just two people?", "ent.two_player_games"),
    ("What are the main types of motorcycles?", "transport.motorcycles"),
    ("It is freezing outside. What are some hearty soups I could make?", "food.soups"),
    ("I'm redoing my kitchen floor. What flooring options are there?", "home.flooring"),
    ("What are some well known dog breeds that are good with kids?", "pets.dog_breeds"),
    ("My aunt loves to knit. What are some creative hobbies like that?", "hobby.creative"),
    ("I just got into sci-fi novels. Any good books you'd recommend?", "hobby.scifi_books"),
    ("I'm hosting a party next week. What are some party games everyone can play?", "ent.party_games"),
    ("We're getting a guinea pig or maybe a fish. What are some easy pets for beginners?", "pets.easy_pets"),
    ("I want to buy an electric car. What are the advantages of one?", "transport.ev_benefits"),
    ("Is there a list of the noble gases?", "sci.noble_gases"),
    ("I keep forgetting them, what are the eight planets in order?", "sci.solar_system_planets"),
    ("I'm trying to find a new podcast. What are some popular ones?", "ent.podcasts"),
    ("I'm starting a garden this spring. What tools will I need?", "home.garden_tools"),
    ("I want to learn to dance. What are some popular dance styles?", "music.dance_styles"),
    ("What are some common signs that my cat is sick?", "pets.cat_illness_signs"),
    ("What are the benefits of riding a bike to work?", "fitness.benefits_cycling"),
    ("We need a gift for my brother's birthday. Any ideas?", "shop.gifts_him"),
    ("What are some traditional foods in Korea?", "food.korean"),
    ("Our 40th anniversary is next month. What are some ways to celebrate?", "family.anniversary"),
    ("How could we mark my grandparents' anniversary?", "family.anniversary"),
    ("What supplies do I need to start watercolor painting?", "hobby.painting_supplies"),
    ("I want to refresh my wardrobe for summer. What styles are in fashion?", "fashion.summer_trends"),
    ("What are some good brands of cat food?", "pets.cat_food"),
]

# Messages that must not get a list reply.
MISSES = [
    "What is a board game?",                                   # definition of one thing
    "How do I set up Catan?",                                  # how-to
    "Why is soccer so popular?",                               # popular in another sense
    "Is pickleball popular with older people?",                # yes/no
    "What musicals are playing near me this weekend?",         # live and local
    "I'm having trouble keeping my bookshelf organized. Any suggestions?",  # wants tips
    "I love board games. What are some popular card sleeves?",  # unknown category in the ask
    "Do you have any tips for buying a mattress?",             # tips, not types
    "I just adopted a kitten!",                                # news, not an ask
    "What are some ways to save money on groceries?",          # how-to ask
    "What are the health benefits of green tea?",              # an aspect, not kinds of tea
    "What are the main parts of a bicycle?",
    "What are the disadvantages of memory foam mattresses?",
    "What are some popular sports in Brazil?",                 # a place the row can't speak to
]


class ExamplesModuleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        core_bot.warm()

    def respond(self, msg):
        return Bot(seed=7).respond(msg)

    def test_hits(self):
        for msg, row_id in HITS:
            with self.subTest(msg=msg):
                found = MODULE.match(make_turn(msg))
                self.assertIsNotNone(found)
                self.assertEqual(found[0].id, row_id)

    def test_bot_uses_list_reply(self):
        for msg in ("What are the main types of motorcycles?", "Name a few good tabletop games for game night",
                    "Recommend some fun tabletop games for four players"):
            with self.subTest(msg=msg):
                self.assertEqual(self.respond(msg).module, "examples")

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertIsNone(MODULE.match(make_turn(msg)))

    def test_one_fact_ask_scores_low(self):
        found = MODULE.match(make_turn("What is the longest bone in the human body?"))
        self.assertTrue(found is None or found[1] < 0.05)

    def test_now_pointer(self):
        now = self.respond("What are some popular TV shows right now?").text
        self.assertIn("this week", now)
        self.assertNotIn("this week", self.respond("What are some popular TV shows?").text)

    def test_bare_ask_takes_category_from_context(self):
        c = self.respond("My sister just got into herbal tea. What are some popular options?")
        self.assertEqual(c.note, "food.herbal_teas")
        self.assertLess(c.score, 0.7)

    def test_specific_row_beats_general(self):
        self.assertEqual(self.respond("What are some popular horror movies?").note, "ent.horror_movies")
        self.assertEqual(self.respond("What are some popular movies?").note, "ent.movies")
        self.assertEqual(self.respond("What are some popular music genres?").note, "music.genres")

    def test_anniversary_names_the_theme(self):
        text = self.respond("My parents' 30th wedding anniversary is in June. Any ideas to celebrate?").text
        self.assertIn("pearl", text)
        self.assertIn("30 years", text)
        self.assertNotIn("years", self.respond("What are some ways to celebrate an anniversary?").text[:40])

    def test_is_bare(self):
        self.assertTrue(is_bare("what are some popular options ?"))
        self.assertTrue(is_bare("what types are available for beginners ?"))
        self.assertFalse(is_bare("what are some popular dishes ?"))

    def test_rows_are_well_formed(self):
        rows = MODULE.rows()
        self.assertGreater(len(rows), 300)
        ids = [r.id for r in rows]
        self.assertEqual(len(ids), len(set(ids)))
        dated = re.compile(r"\b(?:right now|this year|this season|currently|these days|latest)\b", re.I)
        sample = make_turn("What are some nice ways to celebrate?")
        for r in rows:
            for a in r.answers:
                if callable(a):
                    a = a(sample, Context(1, {}, []))
                with self.subTest(row=r.id):
                    self.assertTrue(120 <= len(a) <= 450, len(a))
                    self.assertIsNone(dated.search(a))
                    self.assertLessEqual(len(a) + max(len(r.now), len(r.pick)), 520)

    def test_routes_by_keyword(self):
        self.assertIn("mattresses", MODULE.keywords)
        self.assertIn("podcasts", MODULE.keywords)

    def test_fast(self):
        msgs = [m for m, _ in HITS] + MISSES
        turns = [make_turn(m) for m in msgs]
        # CPU time, like the speed gate: wall time swings with the other agents' load
        start = time.process_time()
        for _ in range(5):
            for t in turns:
                MODULE.match(t)
        per_call = (time.process_time() - start) / (5 * len(turns))
        self.assertLess(per_call, 0.002)


if __name__ == "__main__":
    unittest.main()
