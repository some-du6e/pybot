"""Packing for a short work trip or a conference: clothes that mix, the shoes and layers that
conference days need, and what goes in the carry-on.

What to wear on stage or at the conference itself is fashion.occasion.conference; general packing
methods (rolling, cubes, carry-on rules) are in packing.py.
"""

WORK_TRIP = ["business trip*", "work trip*", "conference", "conferences", "trade show*", "tradeshow*", "convention",
             "conventions", "work travel", "travel for work", "traveling for work", "travelling for work",
             "trip for work", "client meeting*", "client visit*", "offsite", "business travel*", "sales trip*",
             "work event*", "work retreat*", "company retreat*", "training course", "summit", "expo"]

ENTRIES = [
    {"id": "travel.work_trip.packing",
     "any": ["pack*", "what should i pack", "what to pack", "what do i pack", "what should i bring", "what to bring",
             "should i bring", "need to bring", "what do i bring", "bring with me", "take with me", "suitcase*", "carry on", "luggage", "what to take", "what should i take",
             "forget anything", "forgetting anything", "packing list"],
     "also": [WORK_TRIP],
     "not": ["video conference*", "conference call*", "parent teacher*", "comic con", "comicon", "cosplay*", "anime",
             "costume*", "fan convention*", "lunch", "booth",
             # how to pack one thing (shirts, a suit) is travel.packing.wrinkles and the other method rows
             "wrinkl*", "crease*", "fold*", "roll*", "neat", "garment bag*", "iron*", "steam*", "pack them",
             "pack it", "pack my suit", "pack a suit", "pack shirts", "pack my shirts", "pack dress shirts"],
     "answers": ["Pack two or three outfits that all work with one blazer or jacket, comfortable dress shoes, since "
                 "conference days mean hours of standing and walking, and a sweater, because meeting rooms run cold. "
                 "Keep your laptop, chargers, a power bank, ID, any badge or slides, business cards and a notebook in "
                 "your carry-on along with toiletries and medicines, so nothing important rides in checked luggage."],
     "ask": ""},
]
