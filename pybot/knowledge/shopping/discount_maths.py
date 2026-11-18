"""Price tools: how price trackers work, and haggling at big chain stores. Two stacked discounts
("30% off, then an extra 20%") are worked out by modules/discount_stack.py.

Buy-one-get-one maths is shopping.deal.bogo (deal_checks.py) and whether a sale is real is
shopping.deal.real_sale.
"""

ENTRIES = [
    {"id": "shopping.deal.price_tracker_how",
     "any": ["how do", "how does", "how do they work", "how does it work", "what is", "what are", "work", "works"],
     "also": [["price tracker", "price trackers", "price tracking", "price alert", "price alerts", "price history",
               "camelcamelcamel", "camel camel camel", "keepa", "price drop alert*", "price watch"]],
     "not": ["safe", "safely", "legit", "privacy", "data", "flight", "flights", "airfare*", "plane ticket*",
             "air ticket*", "hotel", "hotels", "stock", "stocks", "shares", "crypto", "bitcoin", "gas price*"],
     "answers": ["A price tracker records an item's price every day or so and keeps the history, so you can see "
                 "whether today's 'sale' is really low. You set a target price, and it emails or notifies you when "
                 "the item drops to it: CamelCamelCamel and Keepa do this for Amazon, and Google Shopping and Honey "
                 "cover many other stores."],
     "ask": ""},

    {"id": "shopping.deal.haggle_big_store",
     "any": ["negotiat*", "haggl*", "bargain*", "ask for a discount", "ask for a lower price", "talk them down",
             "lower the price", "better price", "get a discount", "price down"],
     "also": [["best buy", "target", "walmart", "home depot", "lowe's", "lowes", "costco", "macy's", "macys",
               "big box", "big-box", "chain store", "chain stores", "department store", "department stores",
               "electronics store", "appliance store", "furniture store", "mattress store", "big stores",
               "retail store", "retail stores", "a store", "in store", "in stores"]],
     "not": ["salary", "raise", "rent", "job", "car", "cars", "dealer", "house", "landlord", "garage sale",
             "flea market", "yard sale", "market stall", "bazaar"],
     "answers": ["Rarely on the sticker price at big chains, but there's room around it: ask for a price match with "
                 "another store or the website, check for open-box or floor-model discounts, and ask for a bundle "
                 "deal or free delivery on big buys. Appliance, furniture and mattress stores do negotiate, "
                 "especially near the end of the month."],
     "ask": ""},
]
