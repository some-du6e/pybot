"""Trends module: "what's popular right now" asks name a few picks that have stayed big lately, by
area. Every message here is invented for the test."""

import unittest

from pybot import Bot
from pybot.core import bot as core_bot
from pybot.modules.trends import MODULE

# (message, expected row id, kind)
HITS = [
    ("Which sneakers are in right now?", "fashion.sneakers", "list"),
    ("What colors are big this spring?", "colors.spring", "list"),
    ("what r ppl watching these days", "media.tv", "list"),
    ("We just moved. What's trending in home decor?", "home.decor", "list"),
    ("Any popular songs at the moment?", "media.songs", "list"),
    ("What kind of boots are in style this winter?", "fashion.boots", "list"),
    ("What are the current trends in kitchen design?", "home.kitchen", "list"),
    ("What are some trendy foods right now?", "food.overall", "list"),
    ("Which drinks are trendy these days?", "food.drinks", "list"),
    ("Which fitness trends are popular lately?", "life.fitness", "list"),
    ("What apps is everyone using these days?", "life.apps", "list"),
    ("What toys are kids into right now?", "life.toys", "list"),
    ("What's the latest craze among teenagers?", "life.kids_crazes", "list"),
    ("What hairstyles are trending?", "beauty.hair", "list"),
    ("What nail colors are in this fall?", "beauty.nails.colors", "list"),
    ("What do teens like to wear these days?", "fashion.teens", "list"),
    ("What do people love to eat these days?", "food.overall", "list"),
    ("What's popular in K-pop right now?", "media.kpop", "list"),
    ("What are the trendy wedding colors this year?", "life.wedding_colors", "list"),
    ("Which handbags are in style at the moment?", "fashion.handbags", "list"),
    ("What coats are trendy this winter?", "fashion.coats", "list"),
    ("What jewelry is in style right now?", "fashion.jewelry", "list"),
    ("What are the trending travel destinations this year?", "life.travel", "list"),
    ("What's the most popular car right now?", "life.cars", "list"),
    ("What books is everyone reading right now?", "media.books", "list"),
    ("What's the latest diet trend?", "food.diets", "list"),
    ("What cocktails are trendy right now?", "food.cocktails", "list"),
    ("What anime is everyone watching lately?", "media.anime", "list"),
    ("Which video games are popular nowadays?", "media.video_games", "list"),
    ("What paint colors are popular for bedrooms these days?", "home.paint_colors", "list"),
    ("what makeup looks are trending rn", "beauty.makeup", "list"),
    ("What are the latest trends in technology?", "life.tech", "list"),
    ("What jobs are in demand right now?", "life.jobs", "list"),
    ("What's hot in men's fashion this season?", "fashion.mens", "list"),
    ("What are teens wearing these days?", "fashion.teens", "list"),
    ("What's in style for fall?", "fashion.fall", "list"),
    ("What sports are getting popular lately?", "life.sports", "list"),
    ("Which hobbies are trending these days?", "life.hobbies", "list"),
    ("What coffee drinks are popular right now?", "food.coffee", "list"),
    ("What podcasts are people listening to these days?", "media.podcasts", "list"),
    ("What's trending in education these days?", "life.education", "list"),
    ("Which college majors are popular right now?", "life.majors", "list"),
    ("What are the latest wellness trends?", "life.wellness", "list"),
    ("Are there any new sleep trends I should know about?", "life.sleep", "list"),
    ("Which gaming console is the most popular right now?", "life.consoles", "list"),
    ("Are e-bikes popular these days?", "life.ebikes", "list"),
    ("What are trendy names for dogs right now?", "life.pet_names", "list"),
    ("What dog breeds are trendy right now?", "life.dog_breeds", "list"),
    ("Who are the most popular actors right now?", "life.actors", "list"),
    ("Who is the most popular athlete these days?", "life.athletes", "list"),
    # a bare who-ask takes its area from the context, like a bare what-ask
    ("I want to find a new band to listen to. Who is popular at the moment?", "media.music", "list"),
    ("I've gotten into K-pop lately. Who's trending right now?", "media.kpop", "list"),
    ("What sneakers is everyone buying?", "fashion.sneakers", "list"),
    ("What's the it bag this season?", "fashion.handbags", "list"),
    ("What are the must-have pieces this fall?", "fashion.fall", "list"),
    ("Do you know any trendy cocktails for a party?", "food.cocktails", "list"),
    ("What movies are in theaters right now?", "media.in_theaters", "list"),
    ("Any good films showing at the cinema these days?", "media.in_theaters", "list"),
    ("Which film festivals are the big ones to follow this year?", "media.film_festivals", "list"),
    ("Are there any music festivals this summer?", "media.music_festivals", "list"),
    ("What has the Perseverance rover found lately?", "space.mars", "list"),
    ("What's new with NASA these days?", "space.news", "list"),
    ("Is there anything good on TV these days?", "media.tv", "list"),
    ("What's a good book to read these days?", "media.books", "list"),
    # The area comes from the rest of the message.
    ("My hoodie is falling apart. Which ones are popular at the moment?", "fashion.sweatshirts", "list"),
    ("I need new jeans. What styles are in?", "fashion.jeans", "list"),
    ("I want to try a new hairstyle. What's trending right now?", "beauty.hair", "list"),
    ("Our living room needs a refresh. What's in style these days?", "home.decor", "list"),
    # Still in? A verdict for that item.
    ("Are skinny jeans still in?", "fashion.jeans.still", "still"),
    ("Is farmhouse decor still in style?", "home.decor.still", "still"),
    ("Are crocs still popular?", "fashion.shoes.still", "still"),
    ("Do people still wear Uggs?", "fashion.boots.still", "still"),
    ("Are crop tops in or out?", "fashion.tops.still", "still"),
    ("Is gray going out of style for living rooms?", "home.decor.still", "still"),
    ("Is oversized still in fashion?", "fashion.overall.still", "still"),
    ("Is pink in style right now?", "colors.names.still", "still"),
    ("Is it trendy to mix gold and silver jewelry?", "fashion.jewelry.still", "still"),
    ("Are wide leg jeans in style?", "fashion.jeans.still", "still"),
    # How to keep up with trends.
    ("How do I keep up with fashion trends?", "fashion.overall.howto", "howto"),
    ("How can I make my wardrobe more trendy without spending a lot?", "fashion.overall.howto", "howto"),
    ("Any tips for following home decor trends?", "home.decor.howto", "howto"),
]

# Messages the module must leave alone.
MISSES = [
    "I want to close my current account. What do I need to bring?",
    "When is the latest bus to the airport?",
    "What fruits are in season at the market right now?",
    "What's the weather right now in Denver?",
    "I've been feeling tired lately. Is that normal?",
    "My dog has been barking a lot lately. What can I do?",
    "Who is the current president of France?",
    "What's the latest version of Python?",
    "Is tennis a popular sport?",
    "What are some popular dog breeds for families?",
    "It's so hot right now, what should I wear?",
    "What movies are playing near me tonight?",
    "I'm looking for theater productions in my city. Are there any musicals playing right now?",
    "What should I bring to a music festival this summer?",
    "My son watches too much TV these days. How do I limit it?",
    "What's trending on Twitter today?",
    "I'm a teacher. What's trending right now?",
    "How can I keep up with trends in teaching?",
    "Is my car still under warranty?",
    "What concerts are happening this weekend?",
    "What's the current exchange rate for euros?",
    "Are there any sales on sneakers right now?",
    "How much do boots cost these days?",
    "What's in a Caesar salad?",
    "Is it still raining in Seattle?",
    "My hair keeps falling out lately. What could cause that?",
    "What's the stock market doing right now?",
    "What is everyone wearing to the wedding on Saturday?",
    "What are the must-have items for a new baby?",
    "What MP3 players are popular right now?",
    "Is it cool if I bring my dog to work?",
]

# Trends still matches these, but another module answers them in the full bot: the live module's
# pointer (0.85; which should win is task #217's call, and docs/trends.md says the named films won
# on dev) and the Home knowledge entry for bedroom colors.
OTHER_WINS = frozenset(["What movies are in theaters right now?",
                        "Are there any music festivals this summer?",
                        "What paint colors are popular for bedrooms these days?"])

# Color asks answer for the item, even when only the context names it; an item the ask names
# wins over one from the context, and the first item mentioned wins among context items.
COLOR_HITS = [
    ("I need a new raincoat before spring. What colors are popular this season?", "fashion.coats.colors"),
    ("Shopping for a watch for my dad. Which colors are trending lately?", "fashion.watches.colors"),
    ("My old sneakers are falling apart. What colours are in at the moment?", "fashion.sneakers.colors"),
    ("I want to buy a leather bag for work. What colors are popular right now?", "fashion.handbags.colors"),
    ("Thinking of getting new frames for my glasses. What colors are trendy?", "fashion.glasses.colors"),
    ("I finally want a proper suit. Which colors are in style lately?", "fashion.suits.colors"),
    ("Buying my first bow tie. What colors are popular this year?", "fashion.ties.colors"),
    ("My jeans are worn out. What washes are popular right now?", "fashion.jeans.colors"),
    ("I want a new lipstick. Which shades are trending right now?", "beauty.makeup.colors"),
    ("I'm getting a manicure to go with my dress. What colors are in this fall?", "beauty.nails.colors"),
    ("I'm shopping for a hat to go with my coat. What colors are big right now?", "fashion.hats.colors"),
    ("I have a navy blazer already. What shoe colors are trending?", "fashion.shoes.colors"),
    ("What are the trendy swimsuit colors this summer?", "fashion.swimwear.colors"),
]

# Watches, suits and ties as things you wear, not TV, verbs or games.
ITEM_HITS = [
    ("I'm looking for a nice watch for my husband. What's trending these days?", "fashion.watches"),
    ("Saving up for a luxury watch. Which styles are popular right now?", "fashion.watches"),
    ("I need a new suit for interviews. What styles are in right now?", "fashion.suits"),
    ("Are double-breasted suits in style?", "fashion.suits"),
    ("I'm buying a tie for a wedding. What's trending?", "fashion.ties"),
]
ITEM_NOT = [
    ("I'm hosting a watch party. What shows are popular right now?", "media.tv"),
    ("What are people watching these days?", "media.tv"),
    ("What's the most popular tie knot right now?", None),
    ("We had a tie game last night. What sports are popular right now?", None),
    ("What hairstyles are trending that would suit me?", "beauty.hair"),
    ("I'm looking for a new bathing suit. What styles are trending?", "fashion.swimwear"),
    ("Is the show Suits still popular?", None),
    ("I'm looking for a new smartwatch. What's popular right now?", None),
]


class TrendsTest(unittest.TestCase):

    def test_color_asks_answer_for_the_item(self):
        for msg, note in COLOR_HITS:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertEqual((c.module, c.note), ("trends", note))

    def test_wearable_watches_suits_ties(self):
        for msg, row_id in ITEM_HITS:
            with self.subTest(msg=msg):
                found = MODULE.describe(msg)
                self.assertEqual(found and found[0], row_id)
        for msg, row_id in ITEM_NOT:
            with self.subTest(msg=msg):
                found = MODULE.describe(msg)
                self.assertNotIn(found and found[0], ("fashion.watches", "fashion.suits", "fashion.ties"))
                if row_id:
                    self.assertEqual(found and found[0], row_id)

    def test_hits(self):
        for msg, row_id, kind in HITS:
            with self.subTest(msg=msg):
                found = MODULE.describe(msg)
                self.assertIn(row_id, (found[0], found[0] + "." + row_id.rsplit(".", 1)[-1]))
                self.assertEqual(found[1], kind)
                if msg in OTHER_WINS:
                    continue
                c = Bot(seed=1).respond(msg)
                self.assertEqual((c.module, c.note), ("trends", row_id))

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertIsNone(MODULE.describe(msg))
                self.assertNotEqual(Bot(seed=1).respond(msg).module, "trends")

    def test_answers_are_short_and_dateless(self):
        for row in MODULE.rows():
            texts = [row.answer, row.howto, row.colors] + [a for _, a in row.still]
            for t in texts:
                if not t:
                    continue
                self.assertLessEqual(len(t), 480, row.id)
                self.assertNotRegex(t, r"\b20[0-9][0-9]\b", row.id)
                self.assertNotIn("this year", t, row.id)

    def test_routing_and_ids(self):
        ids = [row.id for row in MODULE.rows()]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn(MODULE, core_bot.registry.modules())


if __name__ == "__main__":
    unittest.main()
