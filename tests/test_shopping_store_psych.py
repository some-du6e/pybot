import unittest

from pybot import Bot

# Invented messages (none taken from eval data) for task #741: why stores are laid out the way they are,
# emergency-fund asks beyond how much, marketplace safety, SNAP online, shopping with kids, refund timing,
# clothing sizes, mall services, customs fees, card and budget-app asks, registry gifts, club memberships.
ROUTES = [
    ("Why is the milk always in the far corner of the supermarket?", "shopping.psych.staples_back"),
    ("How come the eggs are at the very back of every grocery store?", "shopping.psych.staples_back"),
    ("Why do they put candy bars right at the register?", "shopping.psych.checkout_treats"),
    ("What's the reason supermarkets stock gum by the checkout lanes?", "shopping.psych.checkout_treats"),
    ("Why do stores put the pricier brands on the middle shelf?", "shopping.psych.eye_level"),
    ("Are the things on end caps really discounted?", "shopping.psych.end_caps"),
    ("Do free samples at the grocery store actually make people buy more?", "shopping.psych.free_samples"),
    ("Why do big box stores never have windows?", "shopping.psych.no_windows"),
    ("Why does every Hollister store smell like cologne?", "shopping.psych.scents"),
    ("Why did my supermarket rearrange all the aisles again?", "shopping.psych.moving_aisles"),
    ("How come grocery carts keep getting bigger?", "shopping.psych.big_carts"),
    ("Why are store mannequins headless?", "shopping.psych.headless_mannequins"),
    ("How often do department stores change their window displays?", "shopping.psych.window_changes"),
    ("Why do grocery stores put fruits and vegetables by the entrance?", "shopping.psych.produce_first"),
    ("Should I pay down my credit card balance or put money in savings first?", "shopping.money.debt_or_save"),
    ("I owe $6,000 on a car loan. Should I save up or pay it off first?", "shopping.money.debt_or_save"),
    ("My emergency fund is empty after a vet bill. How quickly should I refill it?",
     "shopping.money.emergency_rebuild"),
    ("Is a vacation a good reason to dip into my rainy day fund? What counts as an emergency?",
     "shopping.money.emergency_counts"),
    ("Is AliExpress safe to order from?", "shopping.online.cheap_app_safety"),
    ("Is it risky to buy makeup on Temu?", "shopping.online.cheap_app_safety"),
    ("Can you trust third-party sellers on Walmart's website?", "shopping.online.third_party_seller"),
    ("Does Amazon Fresh take EBT for delivery?", "shopping.grocery.snap_online"),
    ("When is the best time to take a toddler to the grocery store?", "shopping.kids.best_time"),
    ("How long does it take to get my money back after I return an online order?", "shopping.returns.ask"),
    ("My usual is a US 10. What's that in European sizing for a dress?", "shopping.sizes.clothing_conversion"),
    ("Why do I fit a smaller size at some stores? Is that vanity sizing?", "shopping.sizes.vanity"),
    ("Are there ATMs at most shopping malls?", "shopping.mall_map.atm"),
    ("Is there a nursing room at the mall where I can feed my baby?", "shopping.mall_map.nursing_room"),
    ("Does the outlet mall lend wheelchairs?", "shopping.mall_map.stroller_loan"),
    ("Do I owe import fees on a package I ordered from Japan?", "shopping.online.customs_fees"),
    ("Is a 0% APR balance transfer worth it for my credit card debt?", "shopping.money.balance_transfer"),
    ("I used Mint for years. What's a good replacement now that it shut down?", "shopping.money.mint_gone"),
    ("Do Dell or HP give student discounts on laptops?", "shopping.deal.student_discount"),
    ("Do websites raise the price if I keep checking a flight?", "shopping.deal.price_watching"),
    ("The blender on their registry is cheaper on another site. Can I buy it there?",
     "shopping.gift.registry_elsewhere"),
    ("Is it too late to send a wedding gift three months after the wedding?", "shopping.gift.wedding_gift_timing"),
    ("Can my roommate use my Costco membership?", "shopping.money.club_membership_share"),
    ("Is a Target RedCard worth it for the 5% discount?", "shopping.money.store_card"),
]

NEAR_MISSES = [
    "Where should I keep milk in the fridge?",
    "Should I save my card details on Amazon or not?",
    "How can I save money while I pay off my loans?",
    "What should I buy on Temu?",
    "What size should I get on Shein? Everything runs small.",
    "Why are the shelves empty at the store today?",
    "How do I get rid of the smell in my car?",
    "How do I rearrange my living room furniture?",
    "Can I snap a photo of my receipt for the Walmart app?",
    "How do I apply for food stamps?",
    "What should I do on a rainy day with my kids?",
    "How much should I keep in my emergency fund?",
    "What size shoe is an EU 40 in US sizes?",
    "How much mint goes in a mojito?",
    "What are my duties as a best man?",
    "Is duty free at the airport actually cheaper?",
    "How do I clear cookies in Safari?",
    "Which stroller is best for flying?",
    "How do I set up my own baby registry?",
]

MINE = ("shopping.psych.", "shopping.money.emergency_rebuild", "shopping.money.emergency_counts",
        "shopping.online.cheap_app_safety", "shopping.online.third_party_seller", "shopping.grocery.snap_online",
        "shopping.kids.best_time", "shopping.money.debt_or_save", "shopping.sizes.clothing_conversion",
        "shopping.sizes.vanity", "shopping.mall_map.atm", "shopping.mall_map.nursing_room",
        "shopping.mall_map.stroller_loan", "shopping.online.customs_fees", "shopping.money.balance_transfer",
        "shopping.money.mint_gone", "shopping.deal.student_discount", "shopping.deal.price_watching",
        "shopping.gift.registry_elsewhere", "shopping.gift.wedding_gift_timing",
        "shopping.money.club_membership_share")


class ShoppingStorePsychTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((self.ask(msg).note or "").startswith(MINE))

    def test_size_conversion_uses_their_number(self):
        self.assertIn("UK 14 and an EU 42", self.ask("I'm a US size 10 in dresses. What's that in UK and EU sizes?").text)

    def test_cheap_app_names_the_store(self):
        self.assertIn("AliExpress is a real company", self.ask("Is AliExpress legit?").text)


if __name__ == "__main__":
    unittest.main()
