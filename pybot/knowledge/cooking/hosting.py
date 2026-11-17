"""Cooking for occasions: a barbecue menu, how much to buy and hosting tips, a brunch to host, cooking for a
crowd or a big family dinner, a birthday dinner cooked at home, holiday dinners (Christmas, Easter, New Year's
Eve) and a meal to bring someone who is ill, recovering or has a new baby.

Dinner parties and date nights are food.meals.special_dinner; party appetizers and potluck dishes are
food.meals.party_food; Thanksgiving is family.celebrate.thanksgiving. Grill types stay in equipment.py, so
the barbecue entries skip "which grill" asks.
"""

import re

from ._shared import NOT_FOOD_FOR, has

PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "parrot", "hamster",
        "rabbit"]

BBQ = ["barbecue", "barbecues", "bbq", "bbqs", "cookout", "cookouts", "cook out", "grill out", "grill party",
       "backyard party", "fourth of july", "4th of july", "july 4th", "memorial day", "labor day"]
NOT_GRILL_KIT = ["type of grill", "kind of grill", "types of grills", "which grill", "gas or charcoal",
                 "charcoal or gas", "grill to use", "what grill", "best grill", "buy a grill", "new grill",
                 "grill to buy", "gas grill", "charcoal grill", "electric grill", "which one", "grill brand",
                 "grill brands", "weber", "traeger", "pellet", "smoker", "clean", "cleaning", "lighter fluid", "light the", "lighting",
                 "sauce", "rub", "marinade", "marinate", "ribs", "brisket", "how long", "temperature",
                 "pulled pork", "bbq chicken", "barbecue chicken", "korean", "texas", "kansas city", "memphis",
                 "carolina", "restaurant", "restaurants", "near me"]
_NUM = re.compile(r"\b(\d{1,3})\s*(?:people|guests|adults|persons|of us|friends|family members|kids)\b")


def _people(turn):
    m = _NUM.search(turn.text)
    return int(m.group(1)) if m else 0


def _bbq(turn, ctx):
    n = _people(turn)
    if has(turn, ("much", "many", "quantity", "quantities", "amount", "enough", "per person", "buy")) or n:
        lead = ("For %d people, that's about %s pounds (%s kg) of meat in all. " % (n, _half(n), _kg(n))) if n else ""
        return (lead + "Plan on about 1/2 pound (225 g) of meat per adult, a little less for kids: roughly a burger "
                "and a hot dog or sausage each, plus a few extra. Count about a cup of each side per person, a bun "
                "for everyone plus spares, and 2 to 3 drinks per person for the first couple of hours, with plenty "
                "of ice.")
    if has(turn, ("tips", "tip", "advice", "first", "how do i", "how to", "help", "plan", "planning", "prepare")):
        return ("Keep the menu simple: burgers, hot dogs or sausages and one chicken or veggie option, with sides you "
                "make the day before, like coleslaw and pasta salad. Light the grill 30 minutes early, keep one side "
                "cooler for food that browns too fast, check burgers (160 F/71 C) and chicken (165 F/74 C) with a "
                "thermometer, and set out drinks and snacks so guests help themselves.")
    return ("A crowd-pleasing barbecue menu: burgers and hot dogs or sausages, chicken thighs or skewers, and a "
            "veggie option like portobello mushrooms or halloumi. For sides, coleslaw, potato or pasta salad, corn "
            "on the cob and a green salad, with watermelon, brownies or s'mores for dessert. Make the salads the "
            "day before so you can stay at the grill.")


def _half(n):
    v = n / 2.0
    return ("%d" % v) if v == int(v) else ("%.1f" % v)


def _kg(n):
    v = round(n * 0.225, 1)
    return ("%d" % v) if v == int(v) else ("%.1f" % v)


def _brunch(turn, ctx):
    return ("Pick one make-ahead egg dish, like a frittata, a quiche or an overnight French toast bake, then add a "
            "tray of oven-baked bacon (400 F/200 C for 15 to 20 minutes), a big fruit salad, yogurt with granola, "
            "and pastries or muffins. Coffee and a pitcher of orange juice or mimosas finish it, and almost "
            "everything can be ready before guests arrive.")


def _crowd(turn, ctx):
    n = _people(turn)
    lead = ("For %d people, plan about %s pounds (%s kg) of meat in all. " % (n, _half(n), _kg(n))) if n >= 8 else ""
    return lead + ("Pick dishes that scale and hold well: a big lasagna or baked ziti, slow-cooker pulled pork or "
                   "chili, roast chickens with tray-baked vegetables, or a taco or baked-potato bar where everyone "
                   "builds their own. Add a big salad and bread, and make as much as you can the day before. What "
                   "kind of food does your family usually enjoy?")


def _birthday(turn, ctx):
    return ("Cook their favorite dish if you know it; otherwise, choose a main that feels special but is easy to "
            "get right, like steak with garlic butter and roasted potatoes, salmon with lemon and herbs, a "
            "homemade lasagna or a roast chicken. Add a simple salad, light some candles, and finish with the "
            "birthday cake. What's their favorite food?")


def _holiday(turn, ctx):
    if has(turn, ("easter",)):
        return ("Easter dinner usually centers on a glazed ham or a roast leg of lamb, with scalloped or roasted "
                "potatoes, asparagus or green beans, deviled eggs and rolls, and carrot cake or a lemon dessert. "
                "A spiral-cut ham is the easiest main: it's already cooked, so it only needs glazing and warming at "
                "325 F (165 C), about 10 to 15 minutes per pound.")
    if turn.has_any(("new year's", "new years", "new year", "nye")):
        return ("Go festive but easy: a cheese and charcuterie board, shrimp cocktail and a few warm bites like "
                "sliders or stuffed mushrooms, or for a sit-down dinner, steak or salmon with a special dessert and "
                "something sparkling at midnight. In the US South, black-eyed peas and greens on New Year's Day are "
                "said to bring luck and money.")
    if has(turn, ("hanukkah", "chanukah")):
        return ("Hanukkah meals celebrate oil, so latkes (crispy potato pancakes) with applesauce and sour cream are "
                "a must, alongside a slow-braised brisket or roast chicken, and sufganiyot (jelly doughnuts) for "
                "dessert. Grate the potatoes and squeeze out as much liquid as you can so the latkes fry up crisp.")
    return ("A classic Christmas dinner is roast turkey, glazed ham, or prime rib or beef Wellington for something "
            "grand, with roast potatoes, stuffing, Brussels sprouts or green beans, cranberry sauce and gravy, then "
            "pies, a yule log or Christmas pudding. For a first-time host, a ham is the easiest main: it's already "
            "cooked and just needs glazing and warming through.")


def _care_meal(turn, ctx):
    return ("Bring something that reheats well and keeps a few days: a lasagna or baked ziti, chicken noodle or "
            "minestrone soup, enchiladas, chili or a pot pie, in a disposable pan with reheating instructions on "
            "top. Add a bag of salad, bread or muffins for breakfast, and check for allergies first. Freezer-ready "
            "portions are a bonus for new parents.")


ENTRIES = [
    {"id": "cooking.host.bbq",
     "any": BBQ,
     "also": [["food", "menu", "serve", "serving", "make", "cook", "cooking", "buy", "get", "grill", "dishes",
               "dish", "meat", "people", "guests", "crowd", "how much", "how many", "tips", "advice", "plan",
               "planning", "host", "hosting", "throw", "throwing", "having", "first", "eat", "sides", "prepare"]],
     "not": NOT_FOOD_FOR + NOT_GRILL_KIT + ["restaurant", "restaurants", "near me", "wear", "outfit", "games",
                                            "music", "playlist", "invite", "invitations", "decorations", "decor",
                                            "fireworks", "dessert", "desserts", "drinks", "cocktail", "cocktails",
                                            "side dish", "side dishes", "sides go", "rain", "weather",
                                            "vegetarian", "vegan", "chicken", "steak", "pork", "fish", "salmon",
                                            "corn", "vegetables", "veggies", "other than burgers",
                                            "besides burgers", "instead of burgers"],
     "weight": 0.1,
     "answers": [_bbq]},

    {"id": "cooking.host.brunch",
     "any": ["brunch", "brunches"],
     "also": [["host", "hosting", "having", "throw", "throwing", "make", "cook", "serve", "menu", "guests", "friends",
               "family", "crowd", "people", "party", "plan", "planning"]],
     "not": NOT_FOOD_FOR + ["restaurant", "restaurants", "near me", "place", "places", "spot", "spots", "cafe",
                            "reservation", "outfit", "wear", "drink", "drinks", "cocktail", "cocktails",
                            "dishes for a crowd", "kinds", "types", "popular", "ideas", "suggestions", "list",
                            "some"],
     "weight": 0.1,
     "answers": [_brunch]},

    # Cooking for a crowd or one big family meal (not a week of meals).
    {"id": "cooking.host.crowd",
     "any": ["crowd", "large group", "big group", "large crowd", "big crowd", "lot of people", "lots of people",
             "many people", "big family dinner", "large family dinner", "big family meal", "large family meal",
             "big family gathering", "family gathering", "family reunion", "whole family over",
             "whole family coming", "extended family", "feed everyone", "feed a lot", "feed 20", "feed 30",
             "feed 40", "feed 50"],
     "also": [["cook", "cooking", "make", "feed", "feeding", "serve", "food", "dish", "dishes", "meal", "meals",
               "menu", "dinner", "enjoy", "everyone will like", "everyone will enjoy", "recipe", "recipes"]],
     "not": NOT_FOOD_FOR + ["restaurant", "restaurants", "near me", "venue", "games", "activities", "invite",
                            "invitations", "t shirts", "shirts", "photo", "photos", "budget for the venue",
                            "dessert", "desserts", "appetizer", "appetizers", "potluck", "pot luck", "drinks",
                            "crowded", "crowds", "afraid", "anxiety", "nervous", "speech", "public speaking",
                            "theme park", "airport", "concert", "festival", "avoid", "barbecue", "bbq", "cookout",
                            "brunch", "christmas", "thanksgiving", "easter"],
     "weight": 0.1,
     "answers": [_crowd]},

    {"id": "cooking.host.birthday_dinner",
     "any": ["birthday dinner", "birthday meal", "birthday lunch", "for her birthday", "for his birthday",
             "for their birthday", "for my birthday", "birthday at home", "birthday"],
     "also": [["cook", "cooking", "make", "making", "prepare", "home cooked", "homemade"],
              ["dinner", "meal", "lunch", "main course", "dish", "food", "menu", "cook", "cooking"]],
     "not": NOT_FOOD_FOR + ["cake", "cakes", "cupcakes", "dessert", "desserts", "decorate", "decorating",
                            "decorations", "party ideas", "gift", "gifts", "present", "presents", "restaurant",
                            "restaurants", "reservation", "card", "games", "theme", "venue", "kids party",
                            "child's", "toddler", "surprise party", "balloons", "playlist*", "song", "songs",
                            "music"],
     "weight": 0.12,
     "answers": [_birthday]},

    {"id": "cooking.host.holiday_dinner",
     "any": ["christmas dinner", "christmas lunch", "christmas meal", "christmas menu", "christmas day dinner",
             "christmas eve dinner", "easter dinner", "easter lunch", "easter meal", "easter menu",
             "new year's eve dinner", "new year's dinner", "new years eve dinner", "new years dinner",
             "new year's day", "hanukkah dinner", "hanukkah meal", "hanukkah food", "christmas", "easter",
             "hanukkah"],
     "also": [["dinner", "lunch", "meal", "menu", "food", "dish", "dishes", "cook", "cooking", "make", "serve",
               "main", "main course", "traditional", "host", "hosting", "eat"]],
     "not": NOT_FOOD_FOR + ["cookie", "cookies", "dessert", "desserts", "cake", "candy", "gift", "gifts",
                            "present", "presents", "decorations", "decorate", "tree", "lights", "movie", "movies",
                            "song", "songs", "music", "carols", "travel", "trip", "flight", "restaurant",
                            "restaurants", "open on", "reservation", "egg hunt", "eggs dye", "dye eggs",
                            "drink", "drinks", "cocktail", "cocktails", "party games", "card", "cards",
                            "breakfast", "morning", "brunch", "cookbook", "cook book", "recipe book", "family recipes",
                            "scrapbook", "photo book", "activities", "activity", "games", "things to do",
                            "fun things"],  # "hosting Easter, any fun activities?" is not about the menu
     "weight": 0.1,
     "answers": [_holiday]},

    {"id": "cooking.host.care_meal",
     "any": ["had surgery", "after surgery", "had a baby", "new baby", "new parents", "new mom", "new mum", "new dad",
             "is sick", "are sick", "feeling sick", "under the weather", "lost her", "lost his", "grieving",
             "funeral", "recovering", "in the hospital", "home from the hospital", "meal train",
             "bring them a meal", "bring them food", "bring a meal", "drop off a meal", "take them a meal",
             "cook for a friend who", "meal for a friend", "meal for my neighbor", "meal for a neighbor"],
     "also": [["meal", "meals", "food", "dinner", "dinners", "cook", "make", "bring", "drop off", "take them",
               "casserole", "soup"]],
     "not": PETS + ["what should i eat", "should i eat", "can i eat", "what to eat", "my diet", "i ate",
                                 "nausea", "appetite", "my stomach", "breastfeeding", "baby food", "formula"],
     "weight": 0.1,
     "answers": [_care_meal]},
]
