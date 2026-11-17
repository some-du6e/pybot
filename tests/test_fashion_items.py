"""List rows for fashion items in pybot/knowledge/lists/fashion_items.py, and fixes for words with
other meanings. Every message here is invented for the test."""

import unittest

from pybot import Bot

ROWS = [
    ("I'm shopping for a silk blouse for work. What styles are popular?", "fashion.shirts"),
    ("I need a few new button-down shirts. Any recommendations?", "fashion.shirts"),
    ("I want a pair of chinos for the office. What are some good options?", "fashion.chinos"),
    ("What are some popular tank top styles?", "fashion.tank_tops"),
    ("I'm looking for a cute crop top. Any suggestions?", "fashion.tank_tops"),
    ("What are some popular clogs?", "fashion.mules_clogs"),
    ("What cufflinks are popular for a wedding?", "fashion.cufflinks"),
    ("I want a fanny pack for traveling. Any suggestions?", "fashion.belt_bags"),
    ("Can you recommend a comfy tracksuit?", "fashion.tracksuits"),
    ("What are some popular sports bras?", "fashion.sports_bras"),
    ("I'd love a cozy bathrobe for winter. Any recommendations?", "fashion.robes"),
    ("What are some good brands of boxer briefs?", "fashion.underwear"),
    ("I need a briefcase for my new job. What are some good options?", "fashion.work_bags"),
    ("What hair accessories are popular these days?", "fashion.hair_accessories"),
    ("Any recommendations for a good umbrella that won't flip in the wind?", "fashion.umbrellas"),
    ("What are some popular engagement ring styles?", "fashion.engagement_rings"),
    ("I need opaque tights for winter. Any recommendations?", "fashion.hosiery"),
    ("What are some good brands of nursing bras?", "fashion.bras"),
    ("What are some popular scrubs for nurses?", "fashion.scrubs"),
    ("Can you recommend a good weekender bag?", "fashion.travel_bags"),
    ("What are some popular lip glosses?", "beauty.lip_products"),
    ("What are some popular nail polish brands?", "beauty.nail_polish"),
    ("What are some popular boat shoe brands?", "fashion.boat_shoes"),
    # clothes for children
    ("We're expecting our first baby. What clothes should I buy?", "fashion.kids.baby_clothes"),
    ("How many clothes does a newborn really need?", "fashion.kids.baby_clothes"),
    ("My toddler is starting to walk. What should I look for in her first shoes?", "fashion.kids.toddler_shoes"),
    ("What are some popular brands for kids' clothes?", "fashion.kids_brands"),
    ("What clothes are popular with teens?", "fashion.teen_clothes"),
    ("What flower girl dresses are popular?", "fashion.flower_girl"),
]
NOT_ROWS = [
    "My kitchen sink is clogged. What should I do?",
    "Who are some of the most famous boxers of all time?",
    "What are some popular fish for a tank?",
    "I need to write a legal brief. Any tips?",
    "What should I wear to my graduation? Do I need a robe?",
    "We need a wedding band for our reception. Any recommendations?",
    "What are some good stocking stuffers for kids?",
    "Do I need umbrella insurance? What are some good options?",
    "What are some popular body scrubs for dry skin?",
    "I need to make up my mind about colleges. Any tips?",
    "My teen has a curfew problem. Any advice?",
    "How do I wash baby clothes so they stay soft?",
]
ROUTES = [
    ("I have fair skin and freckles. What colors look good on me?", "fashion.style.skin_tone"),
    ("I'm looking for eco-friendly clothing brands. Any suggestions?", "fashion.sustainable_brands"),
    ("I want to shop more ethically. Which clothing brands do you recommend?", "fashion.sustainable_brands"),
]


class FashionItemsTest(unittest.TestCase):

    def test_rows(self):
        for msg, row in ROWS:
            with self.subTest(msg=msg):
                self.assertEqual(Bot(seed=1).respond(msg).note, row)

    def test_other_meanings(self):
        ids = {row for _, row in ROWS}
        for msg in NOT_ROWS:
            with self.subTest(msg=msg):
                self.assertNotIn(Bot(seed=1).respond(msg).note, ids)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(Bot(seed=1).respond(msg).note, entry)


if __name__ == "__main__":
    unittest.main()
