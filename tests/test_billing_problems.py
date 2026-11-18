"""Billing problems (knowledge/shopping/billing_problems.py): charged after cancelling, charged twice,
overcharged, a charge nobody recognizes, late fees, finding subscriptions and stopping recurring
charges; phone charging, airline refunds, scam texts and pricing your own work stay elsewhere."""

import unittest

from pybot.core.bot import Bot

HITS = [
    ("I quit my gym in May and they're still taking money from my account.", "shopping.billing.charged_after_cancel",
     "gym"),
    ("I canceled a streaming service but got billed again this month. How do I get it back?",
     "shopping.billing.charged_after_cancel", "proof"),
    ("My cable company keeps charging me after I cancelled. What can I do?", "shopping.billing.charged_after_cancel",
     "fcc.gov"),
    ("I cancelled the order yesterday but the charge is still showing on my card.",
     "shopping.billing.charged_after_cancel", "pending hold"),
    ("The restaurant double charged my card. What should I do?", "shopping.billing.charged_twice", "pending"),
    ("My purchase went through twice on my debit card.", "shopping.billing.charged_twice", "duplicate"),
    ("The cashier rang up the jeans at full price instead of the sale price on the tag.",
     "shopping.billing.overcharged_register", "receipt"),
    ("I think the plumber overcharged me. Can I do anything?", "shopping.billing.overcharged", "dispute"),
    ("There's a weird charge on my statement from a company I've never heard of.", "shopping.billing.unknown_charge",
     "parent company"),
    ("Is it possible to get a late fee removed from my credit card?", "shopping.billing.late_fee", "Often, yes"),
    ("How can I see every subscription I'm paying for?", "shopping.billing.find_subscriptions", "statements"),
    ("How can I block a company from charging my card again?", "shopping.billing.stop_recurring", "merchant"),
    ("How do I cancel a direct debit?", "shopping.billing.stop_recurring", "Direct Debit Guarantee"),
]

MISSES = [
    "My laptop is still charging slowly after I cancelled the update.",
    "My train got cancelled, can I get a refund?",
    "How much should I charge for walking dogs?",
    "My phone does not recognize my SIM card.",
    "I got a text saying there's a charge I didn't make. Is it a scam?",
    "What's the best music streaming subscription?",
    "Is a TV that costs twice as much really better?",
    "How do I stop payment on a check I wrote?",
    "My landlord added a late fee to my rent. Is that allowed?",
]


def reply(msg):
    return Bot(1).respond(msg)


class BillingProblemTests(unittest.TestCase):
    def test_hits(self):
        for msg, want, word in HITS:
            with self.subTest(msg=msg):
                c = reply(msg)
                self.assertEqual(c.note, want)
                self.assertIn(word, c.text)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((reply(msg).note or "").startswith("shopping.billing."), reply(msg).note)


if __name__ == "__main__":
    unittest.main()
