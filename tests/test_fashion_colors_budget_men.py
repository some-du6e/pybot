import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry or row each should reach.
ROUTES = [
    # occasions.py: wedding guest colors by season and time of day
    ("I'm going to a fall wedding. What colors should I wear?", "fashion.occasion.wedding_colors"),
    ("What color should a guest wear to a spring wedding?", "fashion.occasion.wedding_colors"),
    ("I'm going to a wedding and I need to know what color dress to wear.", "fashion.occasion.wedding_colors"),
    ("I bought a dress for a summer wedding. Which colors are popular for guests?", "fashion.occasion.wedding_colors"),
    ("What colours are appropriate for a beach wedding?", "fashion.occasion.wedding_colors"),
    ("My cousin's wedding is in December. What's the best color to wear?", "fashion.occasion.wedding_colors"),
    ("What color suit should I wear to my friend's wedding?", "fashion.occasion.wedding_colors"),
    # wedding guests: dressy casual has its own answer; "what's appropriate" asks about attire
    ("My invitation says dressy casual. What should I wear?", "fashion.occasion.dressy_casual"),
    ("We're invited to a wedding at a cathedral. What's appropriate for the ceremony?",
     "fashion.occasion.wedding_guest"),
    # buying.py: affordable picks for the item
    ("I'm looking for a new wallet. What are some affordable options?", "fashion.buy.affordable"),
    ("I need a watch that won't break the bank. Any ideas?", "fashion.buy.affordable"),
    ("I need new jeans that look good without spending a lot. Any picks?", "fashion.buy.affordable"),
    ("I need a winter coat but I'm on a tight budget. Any suggestions?", "fashion.buy.affordable"),
    ("What are some inexpensive sunglasses with real UV protection?", "fashion.buy.affordable"),
    ("I'm looking for a new handbag. What are some affordable brands?", "fashion.buy.affordable"),
    # trends/fashion_mens.py: men's versions of the item trend rows
    ("I'm looking for new shoes for my husband. What's popular right now?", "fashion.mens_shoes"),
    ("What jeans are in style for guys these days?", "fashion.mens_jeans"),
    ("What kind of boots are trendy for men this fall?", "fashion.mens_boots"),
    ("My boyfriend needs new shirts. What's in style lately?", "fashion.mens_tops"),
    ("What colors are popular in men's sneakers right now?", "fashion.mens_sneakers.colors"),
    ("What jewelry is trending for men?", "fashion.mens_jewelry"),
    # lists/fashion.py rows answer men with men's pieces
    ("I'm looking for a new pair of jeans for men. What styles are popular?", "fashion.jeans"),
    ("What are some popular men's accessories?", "fashion.accessory.mens"),
    # loungewear: brands and what's in, not the runway looks
    ("I want comfy clothes for lounging around the house. Which brands are good?", "fashion.loungewear"),
    ("I need comfortable clothes to wear at home. What's trending lately?", "fashion.loungewear"),
    ("What lounge sets are in style right now?", "fashion.loungewear"),
    ("My old shorts are worn out. Which styles are in this summer?", "fashion.shorts"),
    # brands for a style or for men; trends for teens, men and a season
    ("Can you recommend some fashion brands for guys?", "fashion.brands"),
    ("What are the most popular streetwear brands?", "fashion.streetwear_brands"),
    ("Tell me about fashion trends for teens. What's popular?", "fashion.trends"),
    ("I'd like to know about the fall fashion trends. What's popular?", "fashion.fall_trends"),
    # wardrobe updates on a budget or for pieces that last
    ("I need to refresh my wardrobe, but I don't have much money.", "fashion.shop.budget"),
    ("I'm trying to update my closet, but I want clothes that will last.", "fashion.shop.quality"),
    # gear_wear.py: shoes for driving, socks for flying, shorts for cycling
    ("Which shoes are safest to drive in?", "fashion.gear.driving_shoes"),
    ("Is driving in flip-flops dangerous?", "fashion.gear.driving_shoes"),
    ("Is it okay to drive in stilettos?", "fashion.gear.driving_shoes"),
    ("I have a 10-hour flight tomorrow. Do I need special socks?", "fashion.gear.flight_socks"),
    ("Are compression stockings worth it for flying?", "fashion.gear.flight_socks"),
    ("What kind of shorts do cyclists wear on long rides?", "fashion.gear.cycling_shorts"),
    ("Which shoes work best on bike pedals?", "fashion.gear.bike_shoes"),
    ("I walk to work every day. What shoes would you recommend?", "fashion.shop.comfortable_shoes"),
    # verb "dress" and "suit" no longer pick the noun's entries
    ("I'm looking for a new dress for work. What styles are appropriate?", "fashion.style.work_dresses"),
    ("How do I know which colors suit me?", "fashion.style.skin_tone"),
]

NEAR_MISSES = [
    # wedding colors: the couple's own planning, bridesmaids, decor, and a tie for a named suit color
    ("What colors should I choose for my wedding decor?", "fashion.occasion.wedding_colors"),
    ("What color should my bridesmaids wear?", "fashion.occasion.wedding_colors"),
    ("What color tie goes with a navy suit for a wedding?", "fashion.occasion.wedding_colors"),
    ("What color shoes should I wear with a gray suit to a wedding?", "fashion.occasion.wedding_colors"),
    # affordable picks: quality complaints, other areas and how much to spend
    ("My cheap boots fell apart. What should I look for in a good pair?", "fashion.buy.affordable"),
    ("I'm looking for a new coffee maker. What are some cheap options?", "fashion.buy.affordable"),
    ("How much should I spend on a good watch?", "fashion.buy.affordable"),
    ("Where can I buy cheap kids clothes?", "fashion.buy.affordable"),
    ("Where can I find cheap jeans that still look good?", "fashion.buy.affordable"),
    ("I'm looking for a new laptop. What are some affordable options?", "meals.budget"),
    ("I'm looking for a new watch. What are some affordable options?", "meals.budget"),
    # style lists step aside for sports and travel asks; gear entries stay out of other drives and shopping
    ("What shorts are best for cycling?", "fashion.shorts"),
    ("What socks are good for long flights?", "fashion.socks"),
    ("What shoes are best for driving?", "fashion.shoes"),
    ("What shoes should I wear on the train to work?", "fashion.shoes"),
    ("Which shoes can I wear in the snow?", "fashion.shoes"),
    ("I'm organizing a shoe drive for donations. Any tips?", "fashion.gear.driving_shoes"),
    ("My hard drive is full of photos of shoes. How do I free space?", "fashion.gear.driving_shoes"),
    ("What should I wear on a long flight?", "fashion.gear.flight_socks"),
    ("Where can I buy motorcycle riding shorts?", "fashion.gear.cycling_shorts"),
    ("What's the best color for a car in summer?", "fashion.seasonal_colors"),
    ("Which colors are in for Christmas lights this winter?", "fashion.seasonal_colors"),
    ("What colors should I paint my bedroom this spring?", "fashion.seasonal_colors"),
    ("What are the best soccer shoes for kids on a bike team?", "fashion.gear.bike_shoes"),
    # men's rows: both genders, still-in verdicts, and the dress verb
    ("What shoes are popular for men and women right now?", "fashion.mens_shoes"),
    ("Are skinny jeans still in for guys?", "fashion.mens_jeans"),
    ("I'm trying to dress more professionally for work. Any tips?", "fashion.style.work_dresses"),
    ("How should I dress for work when it's hot?", "fashion.buy.guide_dress"),
]


class FashionColorsBudgetMenTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=0).respond(msg)

    def test_routes(self):
        for msg, want in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, want)

    def test_near_misses(self):
        for msg, avoid in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((self.ask(msg).note or "").startswith(avoid))

    def test_meal_plan_options_stay_with_meals(self):
        msg = "I'm planning cheap dinners for my family. Can you suggest some budget options?"
        self.assertEqual(self.ask(msg).note, "meals.budget_options")

    def test_wedding_colors_follow_the_season(self):
        self.assertIn("burgundy", self.ask("What colors should I wear to an autumn wedding?").text)
        self.assertIn("pastels", self.ask("What color should I wear to a spring wedding?").text)
        self.assertIn("jewel tones", self.ask("What colors are best for an evening wedding?").text)
        self.assertIn("white", self.ask("What color should I wear to a wedding?").text)

    def test_wedding_guest_follows_the_setting(self):
        self.assertIn("grass", self.ask("My friend's wedding is in a vineyard. What should guests wear?").text)
        self.assertIn("modestly", self.ask("What do I wear to a church wedding as a guest?").text)
        self.assertIn("city hall", self.ask("What should I wear to a small courthouse wedding?").text)
        self.assertIn("burgundy", self.ask("What should I wear to an October wedding?").text)
        self.assertIn("step below cocktail", self.ask("What does dressy casual attire mean for a wedding?").text)

    def test_conduct_asks_stay_out_of_wedding_attire(self):
        for msg in ["What's appropriate to bring to a wedding?", "What's appropriate to say in a wedding card?",
                    "Is it appropriate to bring kids to a wedding?"]:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.ask(msg).note, "fashion.occasion.wedding_guest")

    def test_mens_answers_name_mens_pieces(self):
        text = self.ask("I'm shopping for my dad. What shoes are trendy right now?").text
        self.assertNotIn("ballet flats", text)
        self.assertNotIn("kitten heels", text)
        text = self.ask("I'm looking for new jeans for my husband. What styles are popular?").text
        self.assertNotIn("mom jeans", text)

    def test_brand_answers_follow_the_ask(self):
        self.assertIn("Skims", self.ask("I'm looking for cozy clothes to wear at home. Any good brands?").text)
        self.assertIn("COS", self.ask("Which clothing brands should I try? I like minimalist outfits.").text)
        self.assertIn("Bonobos", self.ask("Can you suggest some clothing brands for my husband?").text)
        self.assertIn("Free People", self.ask("I want to try new clothing brands. I love a boho look. Any ideas?").text)
        self.assertNotIn("slip skirts", self.ask("Tell me about the latest fashion trends for men. What's popular?").text)

    def test_shoe_style_list_keeps_style_asks(self):
        for msg in ["I need new shoes. Which styles are popular?", "What kinds of shoes are trendy for fall?"]:
            with self.subTest(msg=msg):
                self.assertTrue((self.ask(msg).note or "").startswith("fashion.shoes"))

    def test_answers_stay_short(self):
        for msg, _ in ROUTES:
            with self.subTest(msg=msg):
                self.assertLessEqual(len(self.ask(msg).text), 450)


if __name__ == "__main__":
    unittest.main()
