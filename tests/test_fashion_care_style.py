"""Item care, accessories for an outfit, vintage clothing, style inspiration and seasonal wardrobe ideas
(pybot/knowledge/fashion/care_items.py, accessories.py, vintage.py, inspiration.py), plus the follow-up
questions of occasion answers and the near-miss guards that keep fashion answers off other topics. Every
message here is invented for the test."""

import re
import unittest

from pybot import Bot
from pybot.knowledge.fashion import care_items

# (message, entry or topic id, a word the answer must contain)
ROUTES = [
    # Care for the item named, the ask clause first.
    ("My husband got a nice automatic watch for his birthday. How should he look after it?",
     "fashion.care.item", "service"),
    ("Any tips on maintaining a backpack I use every day?", "fashion.care.item", "zipper"),
    ("I'm looking for tips on how to take care of my leather belt.", "fashion.care.item", "buckle"),
    ("What's the best way to take care of a swimsuit after the pool?", "fashion.care.item", "chlorine"),
    ("What's the right way to wash a rain jacket?", "fashion.care.item", "fabric softener"),
    ("How do I clean my felt hat?", "fashion.care.item", "brim"),
    ("I just got a wool overcoat. How do I wash it?", "fashion.care.item", "dry clean"),
    ("How do I take care of silk ties so they last?", "fashion.care.item", "knot"),
    # Care.py keeps the jobs it knows in more detail.
    ("How do I wash my cashmere cardigan?", "fashion.care.knits", "hand-wash"),
    ("What's the best way to wash a puffer coat?", "fashion.care.down_jacket", "tennis"),
    # Buying guides step aside for styling asks.
    ("I'm looking for tips on how to wear a silk scarf.", "fashion.style.scarf", "loop"),
    # Accessories for an outfit, not only its matching colors.
    ("What jewelry goes with a strapless dress?", "fashion.accessory.for_outfit", "earrings"),
    ("I need accessories to go with my black jumpsuit for a party.", "fashion.accessory.for_outfit", "focal"),
    ("What accessories pair well with a gray suit?", "fashion.accessory.for_outfit", "pocket square"),
    # Vintage clothing.
    ("I found an old dress at a flea market. How can I tell if it's actually vintage clothing?",
     "fashion.vintage.authentic", "label"),
    ("I love vintage clothes, but how do I wear them so I don't look like I'm in a costume?",
     "fashion.vintage.style", "modern"),
    ("My vintage jacket smells musty. How do I clean it?", "fashion.vintage.care", "vinegar"),
    ("Is there a difference between retro and vintage clothing?", "fashion.vintage.define", "20 years"),
    ("Which vintage clothing brands are worth looking for at thrift stores?", "fashion.vintage.brands", "levi"),
    ("Which decades are most popular for vintage fashion?", "fashion.vintage.era", "1970s"),
    ("Why is vintage clothing so expensive? Is it worth buying?", "fashion.vintage.worth", "landfill"),
    # Style inspiration.
    ("I want to work on my personal style. Where can I get inspiration?", "fashion.inspiration.sources",
     "pinterest"),
    ("My wardrobe feels so boring lately. How can I make my style stand out?", "fashion.inspiration.unique",
     "signature"),
    ("Is there a quiz that can tell me my fashion style?", "fashion.inspiration.quiz", "closet"),
    ("I need some outfit ideas for autumn.", "fashion.inspiration.season", "boots"),
    ("Looking for some style inspiration for spring, any ideas?", "fashion.inspiration.season", "trench"),
    ("I'm looking for some inspiration for my winter wardrobe. What pieces should I have?",
     "fashion.inspiration.season", "coat"),
    # Personal style: the detail after "I'm trying to find my style" picks the answer.
    ("I've been working on my personal style, but I can't tell what looks good on me.",
     "fashion.inspiration.personal", "undertone"),
    ("I've been working on my personal style, but I can't tell what flatters me.", "fashion.fit.body_shape",
     "proportions"),
    ("I want to develop my own style. I mostly live in comfy clothes.", "fashion.inspiration.personal", "polished"),
    ("How do I find my personal style for the office?", "fashion.inspiration.personal", "uniform"),
    ("I'm in my 50s and trying to find my style again.", "fashion.wardrobe.style_by_age", "fit"),
    # Outfit inspiration: formulas to copy, unless the message names an occasion, trip or school.
    ("Can you give me some new ideas for my outfits?", "fashion.inspiration.outfits", "formulas"),
    ("I need fresh inspiration for my closet, everything feels stale.", "fashion.inspiration.outfits", "pinterest"),
    ("I'm starting university soon. Any inspiration for my wardrobe?", "fashion.occasion.school", "layer"),
    ("Any ideas for going-out outfits for a night with friends?", "fashion.occasion.night_out", "jeans"),
    ("I'm building a vacation wardrobe for a two-week trip. Any tips?", "fashion.style.travel_clothes", "layer"),
    # Wearing or bringing one piece for the weather: the rule of thumb for that piece.
    ("Is it warm enough to wear sandals this weekend?", "fashion.weather.should_i_wear", "70"),
    ("Heading out for a walk later. Do I need a coat?", "fashion.weather.should_i_wear", "50"),
    ("Do I need sunglasses when it's overcast?", "fashion.weather.should_i_wear", "uv"),
    # Comfortable clothes for a setting: the setting's answer, not home loungewear.
    ("What are some comfy clothes for a really hot summer day?", "fashion.comfort.setting", "linen"),
    ("I need comfortable clothes for a long day of walking around the city.", "fashion.comfort.setting",
     "cushioned"),
    ("Any comfortable clothes for chilly autumn weekends?", "fashion.comfort.setting", "layer"),
    ("What comfortable clothes should I wear for gardening?", "fashion.comfort.setting", "gloves"),
    ("I want comfy clothes for lounging around the house. Any ideas?", "fashion.loungewear", "joggers"),
    # Trend asks about a fit, with the item only in the context.
    ("I'm shopping for jeans. What fits are popular right now?", "fashion.jeans", "straight"),
    # The weekend activities list steps aside for outfits.
    ("I'm looking for some outfit ideas for the weekend. What do you suggest?", "fashion.style.casual_outfits",
     "jeans"),
    # What to wear for a situation with no weather words: the situational default, not wardrobe basics.
    ("What should I wear on a long bus ride?", "fashion.wear.general", "layer"),
    ("It's really muggy out today, what should I wear?", "weather.wear.humid", "linen"),
]

# (message, the follow-up the occasion answer ends with, or "" for none)
OCCASION_ASKS = [
    ("I'm attending a funeral on Saturday. What should I wear?", ""),
    ("I'm going to a baby shower next week. What should I wear?", "Do you know how dressy it is?"),
    ("I'm going out to a club with friends tonight. What should I wear?", "Where are you headed?"),
    ("I'm going on a first date this Friday. What should I wear?", "Where are you going on the date?"),
    ("What should I wear to my cousin's graduation ceremony?", "Is the ceremony indoors or outdoors?"),
]

# Same words, other things: none of these may reach the new entries.
NEAR_MISSES = [
    ("I need to watch my kids and take care of the house this week.", "fashion."),
    ("How do I take care of my dog's coat in winter?", "fashion."),
    ("How do I clean my sleeping bag after camping?", "fashion.care.item"),
    ("I love retro video games. Any recommendations?", "fashion.vintage"),
    ("How do I clean a vintage wooden dresser?", "fashion.vintage"),
    ("I'm trying to find my own style as a painter.", "fashion."),
    ("What are some popular art trends right now?", "fashion."),
    ("I'm looking for some fun summer activities for my kids.", "fashion."),
    ("What's a good gift for my boss? Something unique.", "fashion.inspiration"),
    ("What should I wear when biking to work?", "fashion."),
    ("My style is mostly casual. What shoes go with everything?", "fashion.inspiration"),
    ("Do kids have to wear a seatbelt in the back seat?", "fashion."),
    ("Do I need to wear a life jacket on a kayak tour?", "fashion."),
    ("Is it okay to wear sunglasses while driving at night?", "fashion."),
    ("Should I wear a dress or a jumpsuit to the wedding?", "fashion.weather"),
    ("Which accessories should I buy for my new guitar?", "fashion."),
    ("What kind of jewelry did people wear in ancient Rome?", "fashion."),
    ("What are some popular styles of architecture in Europe?", "fashion."),
    ("I'm looking for some casual outfit ideas. I like layering, but I'm not sure where to start.",
     "fashion.inspiration"),
    # The dev-tested answers for these keep their topics.
    ("I'm trying to find my personal style, but I'm not sure where to start.", "fashion.inspiration"),
    ("I'm looking for information about vintage clothing. What's the most popular type?", "fashion.vintage."),
]


class FashionCareStyleTest(unittest.TestCase):

    def test_routes(self):
        for msg, entry, word in ROUTES:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertEqual(c.note, entry)
                self.assertIn(word, c.text.lower())

    def test_occasion_follow_ups(self):
        for msg, ask in OCCASION_ASKS:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertTrue(c.note.startswith("fashion.occasion."), c.note)
                end = re.findall(r"[^.!?]*\?$", c.text)
                self.assertEqual(end[0].strip() if end else "", ask)

    def test_near_misses(self):
        for msg, prefix in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = Bot(seed=1).respond(msg).note or ""
                self.assertFalse(note.startswith(prefix), note)

    def test_care_table_covers_its_items(self):
        self.assertEqual(set(care_items.CARE), {key for key, _ in care_items.ITEMS})
        for key, text in care_items.CARE.items():
            self.assertLessEqual(len(text), 420, key)


if __name__ == "__main__":
    unittest.main()


class ScarfPointsBackTest(unittest.TestCase):
    """Invented asks: the scarf is named before an ask that points back at it."""

    def test_tie_it(self):
        from pybot import Bot
        for msg in ("I got a long silk scarf for my birthday. How do I tie it?",
                    "Just bought two wool scarves. What are some ways to wear them?",
                    "I'm looking for a new scarf. How should I style it with a coat?"):
            c = Bot(seed=0).respond(msg)
            self.assertIn("Parisian loop", c.text, msg)

    def test_other_senses(self):
        from pybot import Bot
        c = Bot(seed=0).respond("My hair keeps falling in my face. Should I tie it up with a scarf?")
        self.assertNotIn("Parisian loop", c.text)
