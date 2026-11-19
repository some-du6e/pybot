"""Guided tours as the next practical question on a trip: whether there are any ("Are there guided
tours of these attractions?"), how long they run, what they cost and what one is like. People ask
right after a list of sights or a city plan, where the plain reading used to fall back or match a
stray word ("How long do these tours usually last?" got leftovers' fridge life). Whether a guide
is worth it at a given site is travel.tour.guided_or_own and hop-on hop-off buses are
travel.tour.hop_on_hop_off (trip_choices.py)."""

_TOUR = ["tour", "tours", "guided tour*", "walking tour*", "food tour*", "bike tour*", "bus tour*", "city tour*",
         "day tour*", "boat tour*", "guided walk*", "tour guide*"]
# Tours that are not sightseeing: concert and sports tours, house viewings, job sites and the like.
_NOT_TOUR = ["concert*", "band", "bands", "singer*", "artist*", "album*", "world tour", "on tour", "tour dates",
             "tour de france", "golf", "pga", "tennis", "cycling race", "tournament*", "house tour", "home tour",
             "open house", "apartment", "college tour*", "campus tour*", "campus", "university", "school tour*",
             "daycare", "preschool", "job", "office", "factory", "plant tour", "virtual tour*", "museum app",
             "audio guide*", "study guide*", "style guide*", "tv guide", "guide dog*", "girl guide*", "user guide",
             "guidebook*", "guideline*", "helicopter", "space", "duty", "eras", "taylor swift", "beyonce", "music",
             "musician*", "rapper*", "performer*", "comedian*", "comedy", "festival*", "stadium*"]

ENTRIES = [
    {"id": "travel.tour.any_available",
     "any": ["guided tour*", "walking tour*", "tours", "tour", "tour guide*", "guided walk*", "food tour*",
             "bike tour*", "city tour*", "boat tour*"],
     "also": [["are there", "is there", "any", "do they", "do they have", "do they offer", "can i take",
               "can we take", "can i join", "can we join", "can i do", "can we do", "available", "offer",
               "where can i", "where do i", "how do i find", "how can i find", "recommend*", "good"],
              ["attraction*", "these", "those", "sights", "sightseeing", "landmark*", "city", "town", "old town",
               "downtown", "museum*", "park", "parks", "palace", "castle", "cathedral", "ruins", "site", "sites",
               "neighborhood*", "district", "area", "there", "places", "spots", "historic", "history", "food",
               "available", "guided", "walking", "bike"]],
     "not": _NOT_TOUR + ["how long", "how much", "cost*", "price*", "worth", "tip", "tipping", "what is a",
                         "what's a", "what are", "like", "safe", "book in advance", "in advance", "ahead",
                         "hop on", "hop off"],
     "answers": ["Yes, most big cities and major sights have them: walking tours with a local guide, food tours, "
                 "bike tours, and hop-on hop-off buses that loop past the main attractions. Book on the "
                 "attraction's own website or on GetYourGuide, Viator or Tripadvisor, where reviews show the best "
                 "guides, and many cities also have tip-based free walking tours that leave daily from the center."],
     "ask": ""},
    {"id": "travel.tour.how_long",
     "any": _TOUR,
     "also": [["how long do", "how long does", "how long will", "how long would", "how long is a",
               "how long are", "how many hours", "how much time", "duration", "usually last", "typically last",
               "tours last", "tour last", "tour lasts", "tours take", "tour take", "tour takes"]],
     "not": _NOT_TOUR + ["cost*", "price*", "how much does", "book", "booking", "in advance", "ahead",
                         "wait", "line", "lines", "queue*", "how long before", "how long ago", "how long have",
                         "how long has", "drive", "driving", "flight", "train"],
     "weight": 0.15,
     "answers": ["Most guided tours run about 2 to 3 hours: a city walking tour or a food tour usually takes 2 to "
                 "3 hours, a museum or landmark tour 1 to 2, a full hop-on hop-off bus loop about 1.5 to 2 hours "
                 "without getting off, and day trips out of the city 8 to 12. The tour listing gives the exact "
                 "length and meeting point, and wear comfortable shoes for the walking ones."],
     "ask": ""},
    {"id": "travel.tour.cost",
     "any": _TOUR,
     "also": [["how much", "cost", "costs", "price", "prices", "pricey", "expensive", "cheap", "cheaper", "afford",
               "budget", "fee", "fees", "pay"]],
     "not": _NOT_TOUR + ["how long", "tip", "tips", "tipping", "worth it", "worth the", "gate", "admission",
                         "entry", "ticket", "tickets"],
     "answers": ["A group walking tour usually costs about $20 to $50 a person, a food tour $70 to $130 with the "
                 "tastings included, a hop-on hop-off bus pass $30 to $60 a day and a private guide $150 to $400 "
                 "for a half day. Free walking tours run on tips, where $10 to $20 a person is normal, and "
                 "booking online a few days ahead often beats the price at the meeting point."],
     "ask": ""},
    {"id": "travel.tour.what_like",
     "any": ["tour", "tours", "guided tour*", "walking tour*", "food tour*", "bike tour*", "city tour*"],
     "also": [["what is a", "what's a", "what is it like", "what's it like", "like", "what happens",
               "what do you do", "what will i", "what do they", "what to expect", "expect", "how does it work",
               "how do they work"]],
     "not": _NOT_TOUR + ["how long", "how much", "cost*", "price*", "would you like", "i would like",
                         "like to", "likes", "do you like", "feel like", "look like", "looks like", "i like", "we like",
                         "you like", "they like", "places like", "cities like", "tours like", "something like"],
     "answers": ["You join a small group, often 10 to 25 people, at a set meeting point, and a guide walks you "
                 "between the main sights, telling the history and stories behind them and pointing out shops, "
                 "food stops and hidden corners you'd likely miss alone. There's time for photos and questions "
                 "along the way, and most finish with tips on where to eat or what to see next."],
     "ask": ""},
]
