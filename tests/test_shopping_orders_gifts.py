import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry each should reach: online orders and how to get or
# give a gift (time, money, homemade, baskets, wrapping, sending, the card).
ROUTES = [
    # online orders
    ("Ordering a jacket from a website for the first time. How long does shipping usually take?",
     "shopping.online.delivery_time"),
    ("If I order these boots online tonight, when will they arrive?", "shopping.online.delivery_time"),
    ("Buying a lamp off Amazon. How much do they charge for shipping?", "shopping.online.shipping_cost"),
    ("Is there a way to avoid shipping fees when I order online?", "shopping.online.shipping_cost"),
    ("I'm checking out on a clothing site. What does expedited shipping mean?", "shopping.online.delivery_kind"),
    ("My cousin's party is Saturday and I need the gift fast. What's the quickest delivery for an online order?",
     "shopping.online.delivery_kind"),
    ("Just placed an order on a website by mistake. Can I cancel it?", "shopping.online.cancel"),
    ("I typed the wrong address on my online order. How do I fix it?", "shopping.online.cancel"),
    ("Shopping for shoes online. Can I pay using Apple Pay?", "shopping.online.payment"),
    ("Is Afterpay a good idea for clothes I'm buying online?", "shopping.online.payment"),
    ("I want to order jeans online but I'm scared they won't fit. Any advice?", "shopping.online.fit"),
    ("The dress I ordered online is too big. What can I do?", "shopping.online.fit"),
    ("Where do people find promo codes before they check out on a store's site?", "shopping.online.codes"),
    ("Thinking about buying headphones. Are Amazon reviews reliable?", "shopping.online.reviews"),
    ("How do I tell if the reviews on a product page are fake?", "shopping.online.reviews"),
    ("What are the advantages of shopping online over going to a store?", "shopping.online.benefits"),
    ("My neighbor uses Instacart. How does it work?", "shopping.online.grocery_how"),
    ("Which grocery delivery service has the lowest fees?", "shopping.online.grocery_cost"),
    ("Can I pick a delivery window on Instacart?", "shopping.online.grocery_schedule"),
    ("Is eBay legit for buying a used camera?", "shopping.online.ebay_safe"),
    # gifts
    ("My best friend's birthday is today and I still don't have a present for her. Help!",
     "shopping.gift.last_minute"),
    ("Need a present for my dad by tonight. What can I grab?", "shopping.gift.last_minute"),
    ("My niece turns 7 tomorrow and I forgot to buy a present. Ideas?", "shopping.gift.last_minute"),
    ("What's a nice birthday present for my brother for under $25?", "shopping.gift.budget"),
    ("Money is tight this month. What's an inexpensive gift for my girlfriend?", "shopping.gift.budget"),
    ("Any cheap gift ideas for a coworker?", "shopping.gift.budget"),
    ("I'd like to make a homemade present for my grandma. What could I do?", "shopping.gift.homemade"),
    ("What should I put in a care package for my friend's birthday?", "shopping.gift.basket"),
    ("Any creative ways to wrap a present for my son's birthday?", "shopping.gift.wrapping"),
    ("Got my sister a candle for her birthday. How should I wrap it?", "shopping.gift.wrap_it"),
    ("I bought my wife a necklace. How can I make the gift feel more meaningful?", "shopping.gift.special"),
    ("My brother lives across the country. How do I send a gift for his birthday?", "shopping.gift.send"),
    ("Can I add a gift message when I order a present online for my aunt?", "shopping.gift.send"),
    ("I got my mom a present. What do I write in the birthday card?", "shopping.gift.card_message"),
    ("Is giving a gift card to my nephew too impersonal?", "shopping.gift.card_or_gift"),
]

# Near misses: the same words in another sense or another area.
NEAR_MISSES = [
    "How long does it take to get a degree online?",
    "How long does it take to get a passport?",
    "I ordered pizza an hour ago. When will it arrive?",
    "My flight is delayed. When will it arrive?",
    "How can I affirm my partner's feelings?",
    "What's the best way to pay off my credit card?",
    "Can I pay with my card at the toll booth?",
    "Should I trust online reviews of restaurants?",
    "How do I cancel my gym membership?",
    "I need to cancel my hotel booking. Can I get my money back?",
    "Will this couch fit through my doorway?",
    "How do I wrap my sprained ankle?",
    "I need to make dinner tonight. What can I make?",
    "I forgot my password. What should I do?",
    "What should I write in a sympathy card?",
    "What should I write in my cover letter?",
    "I'm making a cake for my mom's birthday. What recipe should I use?",
    "How do I deliver a speech without getting nervous?",
    "Is it cheaper to cook at home or eat out?",
    "My boss wrote me a bad review. What should I do?",
]


class ShoppingOrdersGiftsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(("shopping.online.", "shopping.gift.")), note)

    def test_answers_follow_the_ask(self):
        self.assertIn("Same-day delivery means", self.ask("What is same day delivery when you order online?").text)
        self.assertIn("Overnight", self.ask("Ordering online: is overnight shipping worth it?").text)
        self.assertTrue(self.ask("Can I pay with PayPal on most shopping sites?").text.startswith("Yes, most"))
        self.assertIn("address", self.ask("Can I change the shipping address on my online order?").text)
        self.assertIn("return", self.ask("The shoes I ordered online don't fit. What now?").text)

    def test_grocery_delivery_closes_with_its_own_question(self):
        text = self.ask("My mom wants groceries delivered. What grocery delivery services are there?").text
        self.assertIn("zip code", text)
        self.assertTrue(text.endswith("Which stores do you usually shop at?"), text)
        self.assertNotIn("planning to order", self.ask("Where can I order a laptop online?").text)

    def test_gift_rows_fit_the_recipient(self):
        self.assertIn("LEGO", self.ask("Last-minute gift for a 5 year old's party tomorrow?").text)
        self.assertIn("$40", self.ask("What's a good gift for my sister under $40?").text)
        self.assertIn("mug", self.ask("What's an affordable gift for a coworker I barely know?").text)
        self.assertTrue(self.ask("Can I ship a birthday gift straight to my friend?").text.startswith("Yes:"))


if __name__ == "__main__":
    unittest.main()
