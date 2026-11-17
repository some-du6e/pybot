"""Buying a used car from a private seller: negotiating with an owner, how much under the asking
price to offer, paying safely, and the paperwork that makes the car yours.

Dealer negotiation is transport.car_buying.negotiate and the inspection before buying is
transport.car_buying.used_car_check (car_buying.py); selling your own car is transport.car_buying.sell.
"""

PRIVATE = ["private seller", "private sellers", "private sale", "private party", "craigslist", "facebook marketplace",
           "marketplace", "offerup", "from an owner", "from the owner", "by owner", "individual seller",
           "private owner", "from a person", "from a stranger", "from my neighbor", "from a neighbor",
           "from a friend", "from a coworker", "from a coworker", "from an individual"]

CAR = ["car", "cars", "used car", "used cars", "vehicle", "vehicles", "truck", "trucks", "suv", "van", "minivan",
       "motorcycle", "motorbike", "sedan", "hatchback", "pickup"]

_NOT_SELLING = ["selling my", "sell my", "i am selling", "i'm selling", "my buyer", "the buyer", "a buyer", "buyers"]

ENTRIES = [
    {"id": "transport.private_seller.negotiate",
     "any": ["negotiat*", "haggl*", "bargain*", "lower the price", "talk down", "talk him down", "talk her down",
             "talk them down", "lowball*", "make an offer", "how much to offer", "what to offer", "how much should i offer",
             "what should i offer", "counteroffer", "counter offer", "price down", "get a deal", "good deal",
             "better price", "below asking", "asking price", "without sounding rude", "without being rude",
             "without offending"],
     "also": [PRIVATE, CAR],
     "not": _NOT_SELLING,
     "answers": ["Look up the private-party value on Kelley Blue Book or Edmunds for that year, mileage and trim, "
                 "then have a mechanic check the car and use anything they find, like worn tires or brakes, as a "
                 "friendly reason for a lower number. Opening around 10% under asking is normal with an owner; say "
                 "something like 'I can do $X today' and stay polite and ready to walk away."],
     "ask": ""},

    {"id": "transport.private_seller.offer_amount",
     "any": ["below asking", "below the asking", "under asking", "under the asking", "how much to offer",
             "how much should i offer", "what should i offer", "how much lower", "how low can i go", "first offer",
             "opening offer", "how much off", "how much can i negotiate", "how much room", "offer less"],
     "also": [CAR],
     "not": _NOT_SELLING + ["house", "home", "apartment", "rent"],
     "answers": ["Start about 10 to 15% under the asking price, or closer to it if the car is already priced at or "
                 "below its Kelley Blue Book or Edmunds value. Back the number with what similar cars are listed for "
                 "nearby and anything the inspection turns up, and expect to settle somewhere in the middle."],
     "ask": ""},

    {"id": "transport.private_seller.payment",
     "any": ["pay", "paying", "payment", "cash", "cashier's check", "cashiers check", "money order", "venmo", "zelle",
             "wire", "bank transfer", "deposit", "scam", "scams", "scammed", "safe", "safely"],
     "also": [PRIVATE, CAR, ["pay", "paying", "payment", "cash", "check", "money order", "venmo", "zelle", "wire",
                             "transfer", "deposit", "money"]],
     "not": _NOT_SELLING,
     "answers": ["Meet at the seller's bank and pay with a cashier's check or a transfer made there, so you both know "
                 "the money is real and you're not carrying a pile of cash. Hand it over only as you receive the "
                 "signed title and a bill of sale, check that the VIN and the seller's ID match the title, and never "
                 "wire a deposit for a car you haven't seen."],
     "ask": ""},

    {"id": "transport.private_seller.paperwork",
     "any": ["paperwork", "documents", "title", "the title", "bill of sale", "register", "registration",
             "title transfer", "transfer the title", "dmv", "plates", "tags", "what do i need", "legal", "legally"],
     "also": [PRIVATE, CAR],
     "not": _NOT_SELLING,
     "weight": 0.1,
     "answers": ["Get the title signed over to you by the person named on it, with no lien listed, and a bill of "
                 "sale showing the price, date, VIN and both signatures; some states also want a smog or safety "
                 "certificate. Then insure the car before you drive it home and take the papers to the DMV to "
                 "register it and pay the sales tax, usually within 10 to 30 days."],
     "ask": ""},
]
