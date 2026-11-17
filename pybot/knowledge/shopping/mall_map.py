"""Finding your way around a mall: where the food court usually is, and where the restrooms are.

What the food court serves is shopping.mall.food_court (mall.py, which the copy gate keeps frozen, so
these rows live here and carry an extra location trigger to outrank it); finding one store is
shopping.trip.mall_find_store.
"""

from ._shared import MALL

WHERE = ["where", "find", "finding", "located", "location", "nearest", "closest", "are there", "is there",
         "which floor", "what floor", "which level", "what level", "directions"]

_NOT_EAT = ["where should i eat", "where should we eat", "where to eat", "what to eat", "what should i eat",
            "what should we eat", "healthy", "healthiest", "best food", "good food", "cheap", "cheapest", "menu",
            "allerg*", "vegan", "vegetarian", "gluten", "work at", "working at", "job"]

ENTRIES = [
    {"id": "shopping.mall_map.food_court_where",
     "any": ["where", "where to find", "where is", "where are", "where the", "located", "location", "which floor",
             "what floor", "which level", "what level", "find the food court", "finding the food court",
             "get to the food court", "directions"],
     "also": [["food court", "food courts"]],
     "not": _NOT_EAT,
     # One location word must beat shopping.mall.food_court, which answers what the food court serves.
     "weight": 0.15,
     "answers": ["Food courts usually sit on the top floor or the lowest level near the middle of the mall, often "
                 "beside the escalators, the movie theater or one of the big department stores. The quickest way "
                 "there is the directory map at any entrance or the store map in the mall's app or website, and any "
                 "store employee or the guest services desk can point you to it."],
     "ask": ""},

    {"id": "shopping.mall_map.restrooms",
     "any": ["restroom", "restrooms", "bathroom", "bathrooms", "toilet", "toilets", "washroom", "washrooms",
             "ladies room", "men's room", "mens room", "family restroom", "changing table*", "baby changing",
             "nursing room", "lactation room"],
     "also": [MALL + ["department store", "department stores", "outlet mall", "outlet malls", "food court"], WHERE],
     "not": ["clean*", "remodel*", "renovat*", "my bathroom", "our bathroom", "the bathroom at home", "potty train*",
             "work at", "job"],
     "answers": ["Mall restrooms are usually down short side corridors near the food court, beside the big "
                 "department stores at each end, or by the elevators, and the directory maps mark them with the "
                 "usual symbols. Department stores almost always have their own, often quieter and cleaner, and "
                 "many malls put a family restroom with changing tables near guest services."],
     "ask": ""},
]
