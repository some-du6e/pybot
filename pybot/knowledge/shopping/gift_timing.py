"""How far ahead to order a personalized or custom gift.

Personalized gift ideas are in gifts.py.
"""

ENTRIES = [
    {"id": "shopping.gift.personalized_lead_time",
     "any": ["how far in advance", "how far ahead", "how early", "how long does it take", "how long do", "in time",
             "too late", "lead time", "when should i order", "when to order", "order by", "arrive in time",
             "how much time"],
     "also": [["personalized", "personalised", "custom", "customized", "customised", "engraved", "engraving",
               "monogram*", "made to order", "handmade", "etsy"],
              ["gift", "gifts", "present", "presents", "order", "ordering", "jewelry", "necklace", "portrait",
               "photo book", "mug", "blanket"]],
     "answers": ["Order two to three weeks ahead: custom pieces on Etsy or from print shops often take a week or two "
                 "to make before shipping, and photo books and engraved jewelry about the same. Around Christmas or "
                 "Mother's Day allow a month, and if you're short on time, a mall engraving kiosk or a local print "
                 "shop can often do it the same day or within a few days."],
     "ask": ""},
]
