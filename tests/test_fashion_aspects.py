"""Specific fashion aspects (pybot/knowledge/fashion/aspects.py) that other areas used to take.
Every message here is invented for the test."""

import unittest

from pybot import Bot

# (message, entry id, a word the answer must contain so the right variant was picked)
ROUTES = [
    ("My office trousers cut into my stomach after an hour at my desk. Are there comfier options?",
     "fashion.aspect.comfy_work_trousers", "stretch"),
    ("My waistband always digs in when I sit. What jeans are comfortable?",
     "fashion.aspect.comfy_work_trousers", "waistband"),
    ("I'm petite and wide-leg jeans drown me. What cut should I try instead?", "fashion.aspect.petite", "jeans"),
    ("Every oversized jacket swallows me since I'm petite. How do I wear one?", "fashion.aspect.petite",
     "shoulder"),
    ("We have a 10 day cruise and I want to pack light. How do I make a capsule wardrobe that mixes and matches?",
     "fashion.aspect.capsule_packing", "neutral"),
    ("I work from home and live in sweatpants. How can I look more put together without giving up comfort?",
     "fashion.aspect.polished_athleisure", "quarter-zip"),
    ("How should I clean my pearl necklace?", "fashion.aspect.clean_jewelry", "damp"),
    ("My cheap ring turns my finger green. How do I stop it?", "fashion.aspect.clean_jewelry", "copper"),
    ("My silver bracelet has gone black. Can I fix it at home?", "fashion.aspect.clean_jewelry", "baking soda"),
    ("My backpack is so plain and boring. How can I personalize it?", "fashion.aspect.dress_up_bag", "charm"),
    ("I want to wear a bright yellow dress to the party but I'm nervous about wearing it. Any advice?",
     "fashion.aspect.confident_bold", "outings"),
    ("Do I need cufflinks for a wedding suit?", "fashion.aspect.cufflinks", "button"),
    ("I spilled red wine on my silk dress at a party, help!", "fashion.aspect.silk_stain", "without rubbing"),
    ("How do I know if a clothing brand uses sweatshops?", "fashion.aspect.ethical_brand", "factories"),
    ("How can I tell if a brand is actually sustainable or just greenwashing?", "fashion.aspect.ethical_brand",
     "gots"),
    ("Where can I discover emerging designers?", "fashion.aspect.emerging_designers", "lvmh"),
    ("How long does it take for runway trends to reach stores like Zara?", "fashion.aspect.runway_to_store",
     "months"),
    # aspects_care.py
    ("My wool sweater shrank in the wash. How do I wash knits so it doesn't happen again?",
     "fashion.aspect.wash_to_keep", "wool"),
    ("My joggers get covered in little balls after every wash. How do I wash them to stop the pilling?",
     "fashion.aspect.wash_to_keep", "friction"),
    ("The wedding invite says semi-formal. How long should my dress be?", "fashion.aspect.dress_length", "midi"),
    ("It's a black tie optional party. Is a knee length dress okay or do I need a gown?",
     "fashion.aspect.dress_length", "welcome but not required"),
    ("My suede boots got soaked in the snow. Can I save them?", "fashion.aspect.water_spots_leather",
     "suede brush"),
    ("My leather boots got wet in the rain. What should I do?", "fashion.aspect.water_spots_leather",
     "conditioner"),
    ("Which accessories look chic in cold weather?", "fashion.aspect.winter_accessories", "scarf"),
    ("My friend is obsessed with Rare Beauty. What's the most popular product to gift?",
     "fashion.aspect.celebrity_line", "blush"),
]

# Same words, other things: none of these may reach an aspects entry.
NEAR_MISSES = [
    "My phone keeps ringing at night and it's driving me crazy.",
    "My bathtub has a dark ring around it. How do I clean it?",
    "How do I clean a tarnished silver teapot?",
    "My eyes have dark bags under them. How do I get rid of them?",
    "Is fair trade coffee worth the extra cost?",
    "Who are some up-and-coming musicians?",
    "How long is the runway at JFK airport?",
    "What should I pack for a week in Mexico?",
    "I'm flying carry-on only, how many liquids can I bring?",
    "My kid is petite for her age, should I worry?",
    "How do I wash a silk blouse?",
    "How do I look professional on video calls?",
    "What's a good office chair for sitting all day?",
    "My leather couch has water stains, how do I fix it?",
    "My dog's leather collar got wet, is it ruined?",
    "What car accessories are good for winter driving?",
    "What's the weather like in Rhode Island in May?",
    "I'm a bridesmaid, how long should my dress be?",
]


class FashionAspectsTest(unittest.TestCase):

    def test_routes(self):
        for msg, entry, word in ROUTES:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertEqual(c.note, entry)
                self.assertIn(word, c.text.lower())

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = Bot(seed=1).respond(msg).note or ""
                self.assertFalse(note.startswith("fashion.aspect."), note)


if __name__ == "__main__":
    unittest.main()
