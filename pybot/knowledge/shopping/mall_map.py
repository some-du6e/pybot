"""Finding your way around a mall: where the food court usually is, where the restrooms are, the
healthier picks at the food court, and leaving shopping bags in the car.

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

    {"id": "shopping.mall_map.food_court_healthy",
     "any": ["healthy", "healthier", "healthiest", "low calorie", "lighter", "light option*", "good for you",
             "nutritious", "on a diet", "dieting", "eat clean", "not junk", "protein"],
     "also": [["food court", "food courts", "mall food", "food at the mall", "eat at the mall", "eating at the mall"]],
     "weight": 0.15,
     "answers": ["Look for grilled rather than fried: a burrito bowl with beans and salsa, a grilled chicken sandwich "
                 "or wrap, a poke or sushi counter, a sub piled with vegetables, or a salad with the dressing on the "
                 "side. Skip the sugary drinks and share any fries or pretzels, and the food court stays an easy "
                 "lunch rather than a heavy one."],
     "ask": ""},

    {"id": "shopping.mall_map.bags_in_car",
     "any": ["bags in my car", "bags in the car", "shopping bags", "purchases in my car", "purchases in the car",
             "leave my bags", "leave bags", "leaving bags", "stuff in my car", "things in my car", "in the trunk",
             "in my trunk", "break in*", "broken into", "car break in*"],
     "also": [MALL + ["parking lot", "parking garage", "mall parking", "shopping", "store", "stores", "outlet",
                      "outlets"],
              ["safe", "safely", "okay", "ok", "risk*", "stolen", "steal*", "theft", "thieves", "break in*",
               "broken into"]],
     "not": ["pet", "pets", "dog", "dogs", "kid", "kids", "baby", "child", "hot car", "groceries in a hot"],
     "answers": ["It's fine if they're out of sight: move bags into the trunk before you park, not in the lot "
                 "where someone can watch, since thieves look for cars being loaded during busy seasons. Never leave "
                 "anything on the seats, and for a long day, take a load back to the car and then repark or head "
                 "to another entrance."],
     "ask": ""},
]
