import unittest

from pybot import Bot

# Invented messages (none from eval data). Each pair once went to a neighbor that shares a word:
# "tying" a tie is not buying one, a fan's outfit is not the players' kit, "store" can be a shop,
# "how long" can be a return window, an item named in a sale ask gets that item's answer, and an
# outfit for a nightclub in Miami is a night-out ask, not packing for Miami.
ROUTES = [
    ("What's the easiest way of tying a bow tie?", "fashion.style.bow_tie_knot"),
    ("What's a good outfit for a baseball game?", "fashion.occasion.sports_game"),
    ("What should I wear to a club in Vegas?", "fashion.occasion.night_out"),
    ("What makes a good rain jacket for walking to work?", "fashion.shop.rain_jacket"),
    ("What's the best raincoat for biking to work?", "fashion.shop.rain_jacket"),
    ("Bought boots online last week. How long do I have to send them back?", "shopping.returns.ask"),
    ("Which store has the best prices on dog food?", "shopping.where.pet_supplies"),
    ("Is Walmart Plus worth the money?", "shopping.buy.membership"),
    ("Are there good Black Friday deals on laptops?", "shopping.buy.sale_event_item"),
    ("What's worth buying during the Memorial Day sales?", "shopping.choices.holiday_sale"),
    ("I keep forgetting stuff when I go shopping, how do I remember it all?", "shopping.list.method"),
    ("Is window shopping a waste of time?", "shopping.habits.window_shopping"),
    ("Can you haggle at a farmers market?", "shopping.habits.haggle_market"),
    ("Is retail therapy actually bad for you?", "shopping.choices.retail_therapy"),
    ("I enjoy window shopping on weekends.", "shopping.habits.window_shopping"),
]

# The other sense keeps its own answer.
KEEPS = [
    ("How long do leather boots last?", "fashion.shoes.lifespan"),
    ("What should I pack for a week in Miami?", "miami.packing"),
    ("Are farmers markets cheaper than grocery stores?", "food.produce.farmers_market_price"),
    ("How should I store an opened bag of dog food?", "pets.food.storage"),
    ("What's the trick to memorizing a list of the presidents?", "education.aspect.memorize_list"),
    ("What should I wear to play soccer?", "soccer.wear"),
    ("Any tips for walking to work in the rain?", "walking.weather"),
    ("Is it rude to try on clothes and leave without buying?", "shopping.etiquette.browse_try_on"),
]


class ShopFashionRoutesTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=5).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES + KEEPS:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_window_shopping_answers_the_worry(self):
        self.assertTrue(self.ask("I love window shopping as a hobby. Is that weird?").text.startswith("Not at all"))
        self.assertTrue(self.ask("I enjoy window shopping on weekends.").text.startswith("Window shopping"))

    def test_sale_answer_names_the_item(self):
        self.assertIn("mattress", self.ask("Any good Presidents Day deals on mattresses?").text)


if __name__ == "__main__":
    unittest.main()
