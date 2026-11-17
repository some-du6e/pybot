import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the hosting, media or planning entry each should reach.
ROUTES = [
    ("We're throwing a backyard BBQ for my dad's retirement. What should be on the menu?", "cooking.host.bbq"),
    ("How many burgers do I need for a cookout with 40 guests?", "cooking.host.bbq"),
    ("Any advice for hosting a Labor Day cookout?", "cooking.host.bbq"),
    ("I'm throwing a brunch party for 12 people. How should I plan the menu?", "cooking.host.brunch"),
    ("The whole family is coming over for Sunday dinner. What can I cook for that many people?",
     "cooking.host.crowd"),
    ("What's a good main dish to feed a crowd at a graduation?", "cooking.host.crowd"),
    ("I want to cook my husband a nice dinner for his birthday. What should I make?",
     "cooking.host.birthday_dinner"),
    ("What do people usually eat for Christmas dinner?", "cooking.host.holiday_dinner"),
    ("I'm in charge of Easter lunch this year. What's a good main?", "cooking.host.holiday_dinner"),
    ("My coworker is recovering from an operation. What food could I drop off for her?",
     "cooking.host.care_meal"),
    ("Do you ever watch Bake Off?", "cooking.media.show"),
    ("What happens on Hell's Kitchen?", "cooking.media.show"),
    ("I just finished MasterChef. Can you recommend something similar?", "cooking.media.show"),
    ("Is Chopped a good show to watch?", "cooking.media.chopped"),
    ("Are there any fun cake shows I could binge?", "cooking.media.baking_shows"),
    ("Tell me about Anthony Bourdain.", "cooking.media.chef"),
    ("Who is Mary Berry?", "cooking.media.chef"),
    ("Which celebrity chefs are the most famous?", "cooking.media.famous_chefs"),
    ("Can you recommend a cookbook for someone just learning to cook?", "cooking.media.cookbooks"),
    ("Who are the best cooking YouTubers?", "cooking.media.youtube"),
    ("I'd like to take an online cooking course. Any suggestions?", "cooking.media.classes"),
    ("How can I become a better cook?", "cooking.media.learn"),
    ("Which dishes freeze well so I can stock my freezer?", "cooking.plan.freezer_meals"),
    ("Are glass or plastic containers better for meal prep?", "cooking.plan.containers"),
    ("How should I turn my weekly meal plan into a grocery list?", "cooking.plan.shopping_list"),
    ("Do you really save money by cooking at home?", "cooking.plan.cheaper_at_home"),
    ("We eat the same thing every week. How do I find new recipes?", "cooking.plan.recipe_rut"),
    ("I want a fun cooking project for Saturday. Any recipe to try?", "cooking.plan.weekend_recipe"),
    ("What should I make for dinner on a chilly rainy day?", "cooking.plan.cold_weather"),
    ("Do you have a favorite traybake recipe?", "cooking.plan.sheet_pan"),
    ("I hate doing dishes. Any one pot dinner ideas?", "cooking.plan.one_pot"),
    ("I want to explore international cuisine at home. What should I cook first?", "cooking.plan.world_cuisines"),
    ("How do I teach my daughter to cook?", "cooking.plan.kids_cooking"),
    ("We order takeout way too much. How can I start cooking at home instead?", "cooking.plan.cook_at_home"),
    ("How should I organize all my recipes?", "cooking.plan.organize_recipes"),
    ("My cilantro always wilts in the fridge. How do I keep it fresh?", "cooking.plan.store_herbs"),
    ("Any advice for saving money with coupons on groceries?", "cooking.plan.coupons"),
    ("Which vegetables are in season in winter?", "cooking.plan.in_season"),
    ("Is buying seasonal produce really cheaper?", "cooking.plan.in_season"),
]

# Messages from other areas that share words with these entries but must not get them.
NEAR_MISSES = [
    "How can I get my kids involved in chores?",
    "What's chopped liver made of?",
    "I'm afraid of crowds. How can I cope at concerts?",
    "What's a good birthday gift for my mom?",
    "I'm planning a birthday party for my 5-year-old. Any ideas?",
    "How do I decorate my house for Christmas?",
    "How do I get my car ready for winter?",
    "How do I start a YouTube channel?",
    "Are there any good yoga classes for beginners?",
    "How do I keep my basil plant alive?",
    "What containers should I use to store my kids' toys?",
    "We're having a family reunion. What games can we play?",
    "I'm hosting a family reunion. How do I find a venue?",
    "My friend just had a baby. What gift should I get?",
    "I'm tired of my job. Should I quit?",
    "What's the best grill for a barbecue?",
    "I'm planning a barbecue this weekend and need a new gas grill. Which one should I buy?",
    "Is it cheaper to buy or lease a car?",
    "Who won the latest season of MasterChef?",
    "Are there any coupon codes for Amazon today?",
    "What colors are in season for fall fashion?",
    "What vegetables should I plant in the spring?",
]


class CookingOccasionsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        prefixes = ("cooking.host.", "cooking.media.", "cooking.plan.")
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note
                self.assertFalse(note.startswith(prefixes), note)

    def test_bbq_quantities_use_the_head_count(self):
        self.assertIn("For 24 people, that's about 12 pounds", self.ask("How much meat do I need for a BBQ for 24 people?").text)
        self.assertNotIn("For 0", self.ask("How much meat should I buy per person for a cookout?").text)

    def test_holiday_dinner_answers_the_holiday_asked(self):
        self.assertIn("ham", self.ask("What should we cook for Easter dinner?").text)
        self.assertIn("black-eyed peas", self.ask("Any ideas for a New Year's Eve dinner menu?").text)
        self.assertIn("latkes", self.ask("What food is traditional for a Hanukkah dinner?").text)

    def test_in_season_answers_the_season_asked(self):
        self.assertIn("apples", self.ask("What produce is in season in the fall?").text[:60])
        self.assertIn("citrus", self.ask("What fruit is in season in winter?").text[:60])

    def test_show_answers_say_what_the_show_is(self):
        self.assertIn("Paul Hollywood", self.ask("What is The Great British Bake Off?").text)
        self.assertIn("Top Chef", self.ask("Are there other shows like MasterChef?").text)


if __name__ == "__main__":
    unittest.main()
