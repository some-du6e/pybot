"""Deals on electronics and big buys, answered by what is asked: whether refurbished, used or open-box
is a good deal, when the big sale events fall, and whether Prime Day is worth it.

What an event usually discounts is shopping.buy.sale_event (sales.py), getting ready for Black Friday
is shopping.trip.black_friday, the best month to buy an item is shopping.buy.best_time, and "this
year" dates are live asks.
"""

ELECTRONICS = ["electronics", "electronic", "laptop", "laptops", "computer", "computers", "macbook", "iphone",
               "iphones", "phone", "phones", "smartphone", "smartphones", "tablet", "tablets", "ipad", "ipads", "tv",
               "tvs", "television", "camera", "cameras", "console", "consoles", "headphones", "airpods", "smartwatch",
               "apple watch", "gadget", "gadgets", "device", "devices", "tech", "monitor", "kindle", "xbox",
               "playstation", "nintendo switch"]

# When each sale event falls, by the words that name it.
_DATES = [
    (("cyber monday", "cyber week"),
     "Cyber Monday is the Monday after US Thanksgiving, four days after Black Friday, so it always lands between "
     "November 26 and December 2. Many retailers start their Cyber Monday prices over the weekend and keep them "
     "going all week as 'Cyber Week'."),
    (("black friday",),
     "Black Friday is the day after US Thanksgiving, the fourth Friday of November, so it always lands between "
     "November 23 and 29. Most big stores start Black Friday deals online a week or two early, and Cyber Monday "
     "follows three days later."),
    (("prime day", "prime big deal days"),
     "Amazon Prime Day is usually held in July and lasts two to four days, and Amazon adds a second sale, Prime Big "
     "Deal Days, in October. Amazon announces the dates a few weeks ahead, and Walmart and Target run rival sales "
     "at the same time."),
    (("boxing day",),
     "Boxing Day is December 26, the big after-Christmas sale day in the UK, Canada and Australia, and in the US the "
     "after-Christmas clearance runs through the first week of January."),
    (("singles day", "singles' day", "11 11"),
     "Singles' Day is November 11 (11/11), the world's biggest online sale, started by Alibaba in China; AliExpress, "
     "Shein and many other retailers now join in."),
    (("back to school",),
     "Back-to-school sales run from mid-July through early September, and many US states hold sales-tax holidays on "
     "a weekend in early August, when clothes, school supplies and often computers are tax-free."),
    (("memorial day",),
     "Memorial Day is the last Monday of May, and its sales usually start the week before and run through the "
     "holiday weekend, best for mattresses, appliances, furniture and outdoor gear."),
    (("labor day",),
     "Labor Day is the first Monday of September, and its sales usually run over the long weekend, best for "
     "mattresses, appliances, summer clearance and outdoor furniture."),
    (("presidents day", "presidents' day", "president's day"),
     "Presidents' Day is the third Monday of February, and its weekend sales are good for mattresses, appliances "
     "and winter clearance."),
]


def _date(turn, ctx):
    for names, text in _DATES:
        if turn.has_any(names):
            return text
    return ""


def _refurb(turn, ctx):
    if turn.has_any(("open box", "open-box")):
        return ("Open-box items are returns or display models sold at about 10 to 25% off, and at Best Buy they're "
                "graded excellent, good or fair and keep the full manufacturer warranty. Check that every accessory is "
                "included and that you can still return it, and you can save real money on TVs, laptops and "
                "appliances.")
    if turn.has_any(("used", "second hand", "secondhand", "pre owned", "preowned", "facebook marketplace",
                     "craigslist", "ebay")) and not turn.has_any(("refurbished", "refurb", "amazon renewed")):
        return ("It can be, but buy used electronics where you can test them or return them: check the battery health, "
                "screen, ports and keyboard, make sure it's been reset and isn't locked to someone's account, and "
                "meet in a safe public place for local sales. Certified refurbished from the maker or Amazon Renewed "
                "costs a little more but comes with a warranty, which is usually the better deal.")
    lead = "Usually, yes, " if turn.qtype == "yesno" else "Refurbished is usually a great deal "
    return (lead + "if you buy certified refurbished from the maker or a big retailer: Apple, Dell, Samsung, Amazon "
            "Renewed and Best Buy test and repair the devices, give a warranty (Apple's is a full year), and charge "
            "about 15 to 40% less than new. Skip 'seller refurbished' listings with no warranty or return window.")


ENTRIES = [
    {"id": "shopping.deals.refurbished",
     "any": ["refurbished", "refurb", "amazon renewed", "open box", "used laptop", "used laptops", "used phone",
             "used phones", "used iphone", "used tv", "used computer", "used camera", "used electronics",
             "buy used", "buying used", "second hand", "secondhand", "pre owned", "preowned"],
     "also": [ELECTRONICS],
     # Comparisons ("refurbished or new?") are the compare pair shopping.refurbished_used_new.
     "not": ["car", "cars", "clothes", "clothing", "furniture", "books", "textbooks", "battery recycling",
             "recycle", "recycling", "sell my", "selling my", "trade in my old", "donate", "difference between",
             "or new", "or used", "or refurbished", "or a new", "or a used", "or a refurbished", "vs", "versus",
             "compared to", "better than", "brand new", "is ebay", "ebay legit", "ebay safe", "trust ebay",
             "ebay scam", "ebay scams"],
     # Over the device modules, which would describe the device instead of the deal (as prices.py does).
     "weight": 0.2,
     "answers": [_refurb],
     "ask": ""},

    {"id": "shopping.deals.event_date",
     "any": ["when is", "when does", "when do", "when are", "what day is", "what date is", "what date does",
             "what month is", "what month does", "how long does", "how long is", "start date", "what day does"],
     "also": [[w for names, _ in _DATES for w in names]],
     "not": ["this year", "next year", "this month", "today", "tomorrow", "right now", "currently", "open",
             "close", "closing", "hours", "parade", "game", "games", "football", "history", "origin",
             "why is it called", "start shopping", "should i start", "end", "best time", "cheapest time"],
     "answers": [_date],
     "ask": ""},

    {"id": "shopping.deals.prime_day",
     "any": ["prime day worth", "prime day really", "prime day deals worth", "worth it", "worth waiting",
             "worth shopping", "good deals", "real deals", "what should i buy", "what to buy", "best things to buy",
             "what is prime day", "what is amazon prime day", "how does prime day work", "do i need prime"],
     "also": [["prime day", "prime big deal days", "prime deals"]],
     "not": ["this year", "right now", "today"],
     "answers": ["It can be, mostly for Amazon's own devices (Echo, Kindle, Fire TV and Ring often hit their lowest "
                 "prices of the year) and for items you've already been watching. Many other 'deals' are only a little "
                 "below the usual price, so check the price history on CamelCamelCamel or Keepa first; you need a "
                 "Prime membership, though a free trial counts."],
     "ask": ""},
]
