import unittest

from pybot import Bot

MOD = "travel_destinations"


class TravelDestinationsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=5).respond(msg)

    def says(self, msg, *needles):
        c = self.ask(msg)
        self.assertEqual(c.module, MOD, msg)
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def not_ours(self, msg):
        self.assertNotEqual(self.ask(msg).module, MOD, msg)

    def test_attractions(self):
        self.says("We're flying to Rome in October. Which sights are worth seeing?", "Colosseum")
        self.says("Going to Tokyo and Osaka next spring, what should we see?", "Kyoto")
        self.says("What are some good Italian cities to visit?", "Florence")
        self.says("heading to the big apple, what are the must see spots", "Central Park")

    def test_best_time(self):
        self.says("When's the best season to go to Bali?", "April to October")
        self.says("What's the best month to visit the Grand Canyon?", "spring")
        self.says("I'm thinking about Iceland. When should I go to see the northern lights?", "September")

    def test_getting_around(self):
        self.says("What's the easiest way to get around Paris?", "Métro")
        self.says("Is it worth renting a car in Iceland?", "Ring Road")
        self.says("Do I need to rent a car in New York City?", "subway")

    def test_where_to_stay(self):
        self.says("Where should we stay in Kyoto?", "Gion")
        self.says("I'm visiting New York for a long weekend. Where should I stay?", "Midtown")

    def test_souvenirs_and_crafts(self):
        self.says("What souvenirs should I pick up in Japan?", "matcha")
        self.says("What are some local crafts to buy on my trip to Japan?", "washi")
        self.says("What should I bring back from Thailand as gifts?", "silk")

    def test_food_culture_money(self):
        self.says("Heading to Thailand soon, what dishes do I have to try?", "pad thai")
        self.says("Any etiquette I should know before visiting Japan?", "shoes")
        self.says("My wife and I are going to London. How much should we tip?", "12.5%")

    def test_packing_and_photos(self):
        self.says("What should I wear on safari in Kenya?", "neutral")
        self.says("What kind of camera should I bring to the Great Barrier Reef?", "GoPro")

    def test_islands(self):
        self.says("Which Greek island should we pick for our honeymoon?", "Santorini")
        self.says("Which Hawaiian island is best for a first trip?", "Maui")

    def test_overview_for_generic_asks(self):
        self.says("I'm off to Mexico next week!", "Yucatán")
        self.says("I'm planning a trip to Paris. Any tips?", "Louvre")

    def test_near_misses(self):
        self.not_ours("My friend Paris is coming for dinner. What should I cook?")
        self.not_ours("Paris Hilton just released a new song. What do you think?")
        self.not_ours("I live in London. What's the best time to plant tomatoes?")
        self.not_ours("What's a good Japanese dish to cook at home?")
        self.not_ours("Safari keeps crashing when I upload photos.")
        self.not_ours("How was the Grand Canyon formed?")
        self.not_ours("My cousin in Sydney just had a baby! What gift should I send?")
        self.not_ours("I'm making a New York cheesecake. What's the best time to add the eggs?")

    def test_live_comparison_and_off_topic_asks(self):
        self.not_ours("I'm planning a trip to Paris. Can you help me find a flight?")
        self.not_ours("Should I visit Tokyo or Kyoto?")
        self.not_ours("I'm going to Rome next month and need a new phone plan, any tips?")
        self.not_ours("I'm flying to Japan next week. Do I need a visa?")


if __name__ == "__main__":
    unittest.main()
