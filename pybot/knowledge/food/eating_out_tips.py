"""Choosing where to eat: finding a good restaurant and its signs, a place for a date, with kids or with a
group, reservations, buffets, eating out cheaply, vegetarian-friendly places and reading reviews. The pool
asks these as "I'm looking for a place to eat. <ask>?"; kinds of eateries, tipping and fine dining are in
eating_out.py. Live or local asks ("near me", "tonight") are left to the live module.
"""

from ._shared import NOT_FOOD_FOR

EAT_OUT = ["restaurant", "restaurants", "place to eat", "places to eat", "eat out", "eating out", "dine out",
           "dining out", "where to eat", "where should we eat", "where should i eat", "dinner out", "kind of place",
           "eatery", "eateries"]

# Live, local or at-home asks belong elsewhere: the live module, the meal and party files, Fashion, Family.
NOT_TIPS = NOT_FOOD_FOR + ["near me", "nearby", "in my area", "around here", "tonight", "right now", "open now",
                           "cook", "cooking", "recipe", "recipes", "at home", "make dinner", "wear", "outfit", "job",
                           "jobs", "work at", "working at", "open a restaurant", "opening a restaurant",
                           "start a restaurant", "own restaurant", "business"]

_LITTLE = ("toddler", "toddlers", "my baby", "a baby", "babies", "baby", "infant", "infants", "for my baby")

ENTRIES = [
    {"id": "food.eating_out.find_good",
     "any": ["find a good restaurant", "find good restaurants", "find a good place to eat", "find a place to eat",
             "find places to eat", "choose a restaurant", "choosing a restaurant", "pick a restaurant",
             "picking a restaurant", "decide where to eat", "deciding where to eat", "how do i find", "how can i find",
             "best way to find", "good restaurant", "good restaurants", "good place to eat", "good places to eat"],
     "also": [EAT_OUT],
     "not": NOT_TIPS + ["date", "kids", "children", "family", "group", "cheap", "budget", "vegetarian", "vegan",
                        "reviews", "look for in", "signs of", "sign of", "tell if", "know if", "red flags", "judge"],
     "answers": ["Check recent reviews on Google Maps or Yelp, aiming for places rated 4 stars or more by lots of "
                 "people, and read a few middle reviews for the real picture. Look at the menu online first: a "
                 "short, focused menu usually means fresher food. A place that's busy with locals is a great sign, "
                 "and asking a friend for their favorite rarely disappoints."]},

    {"id": "food.eating_out.good_signs",
     "any": ["look for in a good restaurant", "look for in a restaurant", "makes a good restaurant",
             "signs of a good restaurant", "sign of a good restaurant", "tell if a restaurant is good",
             "know if a restaurant is good", "judge a restaurant", "restaurant red flags", "signs of a bad restaurant",
             "tell if a restaurant is bad", "avoid a bad restaurant"],
     "not": NOT_TIPS,
     "answers": ["Good signs: it's busy, especially with locals, the menu is short and focused rather than pages long, "
                 "the dining room and restrooms are clean, staff know the dishes, and recent reviews are consistent. "
                 "Red flags are an empty room at peak time, sticky menus, a pushy greeter outside and dozens of "
                 "cuisines on one menu."]},

    {"id": "food.eating_out.date",
     "any": ["first date", "date night", "romantic restaurant", "romantic place to eat", "for a date", "on a date",
             "anniversary dinner", "anniversary", "date spot", "date spots"],
     "also": [EAT_OUT + ["kind of restaurant", "type of restaurant", "where to go", "where should we go"]],
     "not": NOT_TIPS + ["gift", "activities", "things to do", "conversation", "talk about", "nervous", "pay",
                        "pays", "split", "ideas for a date", "date ideas", "kiss"],
     "answers": ["Pick a quiet, mid-priced place where you can talk: a cozy Italian trattoria, a tapas or small-plates "
                 "bar, a sushi spot, a wine bar or a bistro with soft lighting. Skip anything loud, very expensive or "
                 "messy to eat, check the menu so there's something you'll both like, and book a table."]},

    {"id": "food.eating_out.kids",
     "any": ["family with kids", "with kids", "with my kids", "with children", "with a toddler", "with toddlers",
             "kid friendly", "family friendly", "for families", "for the family", "with the kids", "child friendly",
             "with a baby", "with my family"],
     "also": [EAT_OUT + ["kind of restaurant", "type of restaurant"]],
     # Eating out with a toddler or a baby is this entry's ask, so those words leave the shared `not` list.
     "not": [w for w in NOT_TIPS if w not in _LITTLE] + ["dinner ideas", "meal ideas", "picky", "lunchbox",
                                                         "school lunch", "snack", "snacks", "baby food",
                                                         "feed a baby", "for my baby", "baby led", "weaning"],
     "answers": ["Casual places are easiest with kids: pizza restaurants, diners, Mexican spots and family chains "
                 "usually have kids' menus, high chairs, crayons and quick service. Go early, around 5 to 6 pm before "
                 "the rush, ask for a booth, and bring a small toy or book for the wait."]},

    {"id": "food.eating_out.group",
     "any": ["with a group", "big group", "large group", "group of friends", "for a group", "group dinner",
             "a party of", "for a party of", "big party", "large party", "group of people", "group of us"],
     "also": [EAT_OUT + ["kind of restaurant", "type of restaurant", "book", "booking"]],
     "not": NOT_TIPS + ["party food", "host", "hosting", "potluck", "games", "activities"],
     "answers": ["Places built for sharing work best for groups: family-style Chinese or Italian, Korean barbecue, "
                 "tapas, Indian, pizza or a big taqueria. Book ahead, ask about a set menu or a private room for 8 "
                 "or more, check whether they add an automatic tip, and agree on how to split the bill before you "
                 "go."]},

    {"id": "food.eating_out.reservation",
     "any": ["reservation", "reservations", "book a table", "booking a table", "reserve a table", "make a booking",
             "need to book", "should i book"],
     "also": [EAT_OUT + ["dinner", "lunch", "brunch", "table"]],
     "not": NOT_TIPS + ["hotel", "hotels", "flight", "flights", "camp", "camping", "campsite", "car", "rental",
                        "spa", "appointment", "salon", "doctor", "cancel", "cancellation", "no show"],
     "answers": ["For dinner on a Friday or Saturday, at popular or upscale places, or for a group of 4 or more, yes: "
                 "book a few days ahead through OpenTable, Resy or the restaurant's site, or call. Casual spots and "
                 "weekday lunches rarely need one, and many places keep bar seats or a few tables for walk-ins."]},

    {"id": "food.eating_out.buffet",
     "any": ["buffet", "buffets", "all you can eat"],
     "not": NOT_TIPS + ["what is a buffet", "what does buffet mean", "hotel breakfast", "wedding", "party",
                        "host", "hosting", "set up", "setting up"],
     "answers": ["A buffet is worth it if you're hungry and like variety; at a typical price you come out ahead after "
                 "a couple of plates. Go at the start of a meal service when the trays are fresh, take a lap before "
                 "loading up, start with the pricier dishes like seafood or carved meats, and go easy on bread and "
                 "fries."]},

    {"id": "food.eating_out.cheap",
     "any": ["cheap place to eat", "cheap places to eat", "eat out cheap", "eat out cheaply", "eating out cheap",
             "eating out on a budget", "eat out on a budget", "save money eating out", "save money when eating out",
             "save money at restaurants", "cheap eats", "affordable restaurant", "affordable restaurants",
             "budget restaurant", "budget restaurants", "inexpensive restaurant", "inexpensive restaurants",
             "restaurants on a budget", "dining out on a budget", "eat out for less", "cheap restaurant",
             "cheap restaurants"],
     "not": NOT_TIPS,
     "answers": ["Go at lunch, when many places serve the same dishes for less, and look for happy hours, early-bird "
                 "specials and deals in restaurant apps. Counter-service spots, food trucks, food halls and "
                 "family-run places like taquerias, pho shops or Indian buffets give great value, and skipping drinks "
                 "and starters or sharing a main cuts the bill fast."]},

    {"id": "food.eating_out.vegetarian",
     "any": ["vegetarian friendly", "vegan friendly", "good for vegetarians", "good for vegans",
             "vegetarian restaurant", "vegetarian restaurants", "vegan restaurant", "vegan restaurants",
             "vegetarian options", "vegan options", "eat out as a vegetarian", "eat out as a vegan",
             "eating out as a vegetarian", "eating out as a vegan", "vegetarian at a restaurant",
             "vegan at a restaurant", "for vegetarians", "for vegans"],
     "also": [EAT_OUT + ["menu", "menus", "order", "ordering"]],
     "not": NOT_TIPS,
     "answers": ["Indian, Middle Eastern, Ethiopian, Thai and Mediterranean restaurants have the most vegetarian "
                 "dishes, from dal and falafel to curries and mezze. Apps like HappyCow list vegetarian and vegan "
                 "spots, menus online often mark V or VG dishes, and elsewhere you can ask whether a dish can be "
                 "made without meat; most kitchens are happy to swap."]},

    {"id": "food.eating_out.reviews",
     "any": ["restaurant reviews", "read reviews", "reading reviews", "trust reviews", "yelp reviews",
             "google reviews", "online reviews", "food reviews"],
     "also": [EAT_OUT + ["food", "eat", "yelp"]],
     "not": NOT_TIPS + ["product", "products", "amazon", "hotel", "hotels", "book", "books", "movie", "movies",
                        "write a review", "writing a review", "leave a review", "bad review"],
     "answers": ["Look at the most recent reviews and the overall pattern rather than one rave or rant, and read the "
                 "3-star ones, which tend to be the most balanced. Photos from diners show real portions, a place "
                 "with hundreds of reviews is more reliable than one with ten, and comments that name specific "
                 "dishes tell you what to order."]},
]
