"""Returns and refunds, answered by what is asked: how long you have, whether you need the receipt, a
full refund or not, who pays return shipping, exchanging for another size, how long a refund takes,
worn items, missing packaging, returning online orders in a store and printing a label.

A store's own policy is a live ask (pybot/live/shopping.py, shop.returns), a return with no receipt
at all is shopping.order.no_receipt and a gift is shopping.gift.return_gift, so those stay out.
"""

RETURN = ["return", "returns", "returning", "returned", "refund", "refunds", "refunded", "exchange", "exchanging",
          "send it back", "send back", "sending it back", "send them back", "sending them back", "take it back",
          "taking it back", "take them back", "bring it back", "bring them back", "ship back", "ship it back",
          "ship them back", "shipping back", "shipping it back", "mail back", "mail it back", "mail them back",
          "post it back"]

# (words of the ask, answer). Checked in order: the first that matches answers.
_CELLS = [
    (["how long do i have", "how many days", "how long can i", "return window", "time limit", "deadline",
      "too late", "still return", "after 30 days", "after a month"],
     "Most stores give 30 days, some only 14 or 15 (Best Buy and Apple for most items) and some 90 (Target and "
     "Walmart for most things). The exact window is on your receipt, the order email or the store's returns page, and "
     "holiday purchases often get extra time into January."),
    (["how long does a refund", "how long does the refund", "how long will the refund", "how long for the refund",
      "how long does it take", "how long will it take", "how long until", "when will i get my money",
      "when do i get my money", "refund take", "refund to show up",
      "still no refund", "have not got my refund", "have not received my refund"],
     "Once the store receives the return, refunds usually take 3 to 5 business days to process and another 5 to 10 "
     "business days to show on a credit card, while store credit is often instant. If it's been more than two weeks "
     "since they got it, contact the store with your return tracking number."),
    (["who pays", "pay for return shipping", "pay for shipping", "return shipping", "free returns", "free return",
      "shipping cost", "shipping fee", "label fee", "pay to ship", "pay to send", "pay to mail", "pay for postage",
      "cost to ship", "cost to send", "charge me", "charge for returns", "charge to return"],
     "It depends on the store: Amazon (for most items), Zappos and Nordstrom offer free returns, while many others "
     "take a label fee of about $5 to $10 from your refund. Returning in a store is usually free if the brand has "
     "shops, and if the item arrived damaged or wrong, the seller should pay."),
    (["different size", "another size", "bigger size", "smaller size", "size up", "size down", "wrong size",
      "different color", "another color"],
     "Yes, most stores let you exchange for a different size, often free: start an exchange from your order page or "
     "take it to a store with the order email or receipt. If your size is sold out, return it for a refund and "
     "reorder, or ask to be notified when it's back."),
    (["receipt", "proof of purchase"],
     "Usually not for online orders: the purchase is tied to your account, so the order number or confirmation email "
     "is enough. In stores, many can look up the sale from the card you paid with; with no proof at all you'll "
     "often get store credit at the lowest recent price."),
    (["full refund", "all my money", "money back", "partial refund", "restocking fee", "store credit"],
     "Usually yes, if it's within the return window and unused with the tags on: you get the full price back to your "
     "original payment method. Some stores deduct return shipping or a restocking fee (often 15% on opened "
     "electronics), and sale or final-sale items may only get store credit."),
    (["clearance", "final sale", "on sale", "sale item", "sale items", "marked down", "discounted", "as is",
      "bought on sale", "was on sale"],
     "Regular sale items can usually go back like anything else, sometimes for store credit only, but anything "
     "marked final sale, clearance or 'as is' often can't be returned at all. The rule is printed on the receipt or "
     "tag and on the store's returns page, so check it before you buy."),
    (["wore it", "worn it", "wore them", "worn them", "worn once", "wore it once", "washed it", "washed them",
      "already washed", "already worn", "already wore", "washed", "worn", "used it", "used them"],
     "Most stores only take clothes back unworn, unwashed and with the tags on, so a worn item is often refused. The "
     "exception is a defect: if it ripped, shrank or fell apart after one wear, ask for a defect return or exchange, "
     "which most stores honor."),
    (["tags off", "took the tags off", "removed the tags", "no tags", "cut off the tags", "cut the tags", "cut the tag",
      "tag off", "tags are off", "without tags", "without the tags", "without a tag", "without the tag",
      "lost the tags", "threw away the tags", "pulled off the tags", "ripped off the tags"],
     "Often, if it's clearly unworn and you have the receipt or order number: plenty of stores take clothes back "
     "without tags, though some refuse, especially for swimwear, formalwear and final-sale pieces. Bring the tag if "
     "you kept it, and expect store credit rather than a refund at stricter shops."),
    (["packaging", "the box", "original box", "without the box", "threw away the box", "box it came in"],
     "Usually fine for clothes, as long as they're unworn with the tags on. For electronics and toys, a missing box or "
     "accessories can mean a restocking fee or a refusal, so pack everything that came with it; for shipping, any "
     "sturdy box or mailer works."),
    (["in store", "in a store", "in the store", "to the store", "at the store", "in person"],
     "Usually yes, if the brand has physical stores: bring the item, the order number or confirmation email and the "
     "card you paid with. In-store returns are usually free and refund faster. Marketplace sellers on Amazon, eBay or "
     "Etsy are the exception, since they ship returns themselves."),
    (["label", "no printer", "drop off", "drop it off", "where do i send", "how do i send", "ship it back",
      "mail it back", "start a return", "how do i return", "how to return", "how can i return", "process",
      "how do i do that", "how do i do it", "how do i go about", "what do i do", "what should i do",
      "how does it work", "steps"],
     "Start the return from your order page or the store's returns portal, pick a reason and a drop-off option, and "
     "it'll email you a label to print and tape on the box. No printer? Many stores give a QR code instead that UPS, "
     "FedEx or the post office scans and prints for free."),
]


def _return(turn, ctx):
    for words, answer in _CELLS:
        if turn.has_any(words):
            return answer
    return ""


# Every cell's phrases, as the entry's `any`: the knowledge module proposes only its best entry, so the entry must
# not match a message that no cell answers, or its empty answer would hide the next-best entry.
_ASKS = []
for _words, _ in _CELLS:
    _ASKS += [w for w in _words if w not in _ASKS]


ENTRIES = [
    {"id": "shopping.returns.ask",
     "any": _ASKS,
     "also": [RETURN],
     "not": ["without a receipt", "without the receipt", "no receipt", "lost the receipt", "lost my receipt",
             "gift", "gifts", "present", "presents", "tax return", "tax returns", "return to work", "return from",
             "return home", "return trip", "return flight", "return ticket", "return the favor", "return the favour",
             "return a call", "return his call", "return her call", "returning to", "return on investment",
             "library book", "library books", "rental car", "investment", "exchange rate", "currency",
             "exchange students", "student exchange", "exchange vows", "exchange numbers", "exchange gifts",
             "your policy", "your return policy", "do you accept", "do you offer", "what is your"],
     "answers": [_return],
     "ask": ""},
]
