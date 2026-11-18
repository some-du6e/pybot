"""Shopping round-2 aspect entries (knowledge/shopping/twin_aspects2.py). Invented messages, never dev
prompts: each ask reaches its entry, and near misses stay with the entries that fit them."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=1).respond(msg)
    return c.module + ":" + c.note


class TwinAspects2Test(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        for msg, want in [
            ("I ordered a lamp from Target's website. Can I take it back to the store instead of mailing it?",
             "shopping.returns.online_order_in_store"),
            ("I sent my return back last week. How long until I see the refund on my card?",
             "shopping.returns.refund_timing"),
            ("The price of the blender in my Amazon cart keeps changing. Why does that happen?",
             "shopping.prices.why_online_prices_change"),
            ("I'm about to make a big purchase, a new fridge. How should I research it?",
             "shopping.research.big_purchase"),
            ("Is it worth the drive to Costco across town to save money on groceries?",
             "shopping.prices.drive_to_save"),
            ("When is the mall least crowded?", "shopping.when.quietest_time"),
            ("Would a gift card be a tacky present for my aunt?", "shopping.gifts.gift_card_etiquette"),
            ("I have to run errands with my 2 year old. What should I pack?", "shopping.kids.what_to_bring_toddler"),
            ("My son wandered off at the store last week and I panicked. What should we do next time?",
             "shopping.kids.lost_at_the_mall"),
            ("Does the 50/30/20 budget even work if you live in an expensive city?",
             "money.budget.fifty_thirty_twenty_realistic"),
            ("I'm a freelancer and my pay is all over the place. How should I budget?",
             "money.budget.irregular_income"),
            ("Should I track my spending in Excel or get a budget app?", "money.budget.spreadsheet_or_app"),
            ("Are organic strawberries sprayed with anything?", "food.organic.pesticides_allowed"),
            ("Is organic milk worth the extra money?", "food.organic.milk_and_meat"),
            ("Is the family size box of cereal always the better deal?",
             "shopping.unit_price.bigger_not_always_cheaper"),
            ("Which clothing brands give a student discount?", "shopping.deal.student_discount_clothes"),
            ("What day of the week do stores mark down clothes?", "shopping.sales.best_day_of_week"),
            ("Is it smart to drain my emergency fund to clear my credit card debt?",
             "money.emergency_fund.use_for_debt"),
            ("I always miss out on flash sales. How can I get notified?", "shopping.deal.hear_about_sales_early"),
            ("How do I choose a scarf to wear with my puffer jacket?", "fashion.accessories.scarf_with_coat"),
            ("I want a well stocked pantry. What should I keep on hand?", "shopping.list.pantry_staples"),
        ]:
            self.assertEqual(note(msg), "knowledge:" + want, msg)

    def test_near_misses_keep_their_entries(self):
        for msg, avoid in [
            ("What should I do if my kid gets lost at a theme park?", "shopping.kids.lost_at_the_mall"),
            ("Should I spray organic pesticides on my roses?", "food.organic.pesticides_allowed"),
            ("How long do I have to return something to get a refund?", "shopping.returns.refund_timing"),
            ("Why did the price of my flight change overnight?", "shopping.prices.why_online_prices_change"),
            ("How do I get a student discount on a MacBook?", "shopping.deal.student_discount_clothes"),
            ("What should I bring to my toddler's birthday party?", "shopping.kids.what_to_bring_toddler"),
            ("What are the staple foods in Thai cooking?", "shopping.list.pantry_staples"),
            ("Is it worth driving to the beach this weekend?", "shopping.prices.drive_to_save"),
            ("What day of the week is cheapest to fly?", "shopping.sales.best_day_of_week"),
            ("How do I use a gift card on Amazon?", "shopping.gifts.gift_card_etiquette"),
        ]:
            self.assertNotEqual(note(msg), "knowledge:" + avoid, msg)

    def test_park_entry_keeps_parks(self):
        self.assertEqual(note("We're going to Disneyland. What if one of the kids gets lost?"),
                         "knowledge:ent.outing_aspects.lost_kids_meeting_spot")


if __name__ == "__main__":
    unittest.main()
