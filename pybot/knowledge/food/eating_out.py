"""Places to eat: how kinds of eateries differ ("bistro vs restaurant", "cafe or diner?"), the main
types of restaurants, tipping, and fine-dining basics.

Finding a place near the user, opening hours and bookings are live or local asks for another module,
so these entries keep "near me" and booking words in `not`. "What is a bistro?" is answered by the
glossary (pybot/glossary/eating_out.py).
"""

import re

from ._shared import NOT_FOOD_FOR

# Short descriptions, written to follow "A bistro is ...". Keys are normalized names; longer names
# are matched first, so "fast casual" wins over "casual".
PLACES = {
    "restaurant": "the general word for any place that serves meals, from fast food to fine dining",
    "bistro": ("a small, casual French-style restaurant with a short menu of simple, hearty dishes like steak frites "
               "or coq au vin, reasonable prices and a cozy feel"),
    "brasserie": ("a bigger, busier French restaurant, originally tied to a brewery, open long hours with a large "
                  "menu of classics like onion soup, seafood platters and choucroute"),
    "cafe": ("a casual spot built around coffee, tea and pastries, often with light meals like sandwiches and salads, "
             "where you usually order at the counter"),
    "coffee shop": ("a counter-service place focused on coffee drinks and baked goods, with seating for working or "
                    "chatting"),
    "diner": ("an American casual restaurant with booths and counter seats, a long menu of comfort food like burgers, "
              "pancakes and milkshakes, breakfast all day and often long hours"),
    "fast food": "counter or drive-through service with a standard menu ready in minutes, like burgers, fries and fried chicken",
    "fast casual": ("a step up from fast food: you order at the counter, but the food is fresher and made to order, "
                    "like burrito bowls, salads or gourmet burgers, at prices in between"),
    "casual dining": ("a sit-down restaurant with table service, moderate prices and a relaxed atmosphere, like a "
                      "family restaurant or a grill"),
    "fine dining": ("an upscale restaurant with multi-course meals, attentive table service, a wine list, and often a "
                    "dress code and reservations"),
    "pub": "a bar that serves beer and drinks first, often with simple food like burgers, fish and chips or pies",
    "gastropub": "a pub that takes its food seriously, with chef-made dishes alongside the beer",
    "bar": "a place mainly for drinks, sometimes with a small menu of snacks or bar food",
    "tavern": "a traditional bar or inn serving drinks and hearty food",
    "trattoria": "a casual, often family-run Italian restaurant with simple home-style dishes",
    "osteria": "a simple Italian eatery, traditionally a wine bar serving a few local dishes",
    "ristorante": "a more formal, upscale Italian restaurant with a longer menu and full service",
    "pizzeria": "a restaurant or takeout shop specializing in pizza",
    "buffet": ("a self-service restaurant where you pay a fixed price and help yourself to as much as you like from a "
               "spread of dishes"),
    "cafeteria": ("a self-service place where you carry a tray along a counter and pay for each item, common in "
                  "schools, offices and hospitals"),
    "canteen": "a self-service dining room at a school, workplace or base, with simple, cheap meals",
    "deli": "a shop selling cold cuts, cheeses, salads and made-to-order sandwiches, often with a few tables",
    "bakery": "a shop that bakes and sells bread, pastries and cakes, sometimes with coffee",
    "patisserie": "a French-style pastry shop selling fine cakes, tarts and pastries",
    "food truck": "a mobile kitchen in a truck or van serving a short menu of street food, usually to take away",
    "steakhouse": ("a restaurant specializing in steaks and chops, often with classic sides like baked potatoes and "
                   "creamed spinach"),
    "izakaya": "a casual Japanese pub serving small plates like yakitori skewers and edamame with drinks",
    "tapas bar": "a Spanish-style bar serving small plates to share, like patatas bravas and garlic shrimp",
    "food court": "an indoor area, usually in a mall, with many food counters around shared seating",
    "tea room": "a place serving tea with sandwiches, scones and cakes",
    "brewpub": "a pub that brews its own beer on site and usually serves food",
    "wine bar": "a bar focused on wine by the glass, usually with cheese, charcuterie and small plates",
    "takeaway": "a place that sells food to eat elsewhere, with little or no seating",
    "drive in": "a place where you order and eat in your car, with food brought out to you",
    "family restaurant": "a casual sit-down restaurant with a broad, kid-friendly menu and moderate prices",
    "bodega": "a small corner shop, in New York often with a deli counter making sandwiches",
}
ALIASES = {"cafe": ["cafes", "café", "cafés", "caf"], "coffee shop": ["coffee shops", "coffeehouse", "coffee house"],
           "restaurant": ["restaurants"], "bistro": ["bistros"], "brasserie": ["brasseries"], "diner": ["diners"],
           "fast food": ["fast food restaurant", "fast food restaurants", "fast food place"],
           "fast casual": ["fast casual restaurant", "fast casual restaurants"],
           "casual dining": ["casual restaurant", "casual restaurants"],
           "fine dining": ["fine dining restaurant", "fine dining restaurants", "upscale restaurant"],
           "pub": ["pubs"], "gastropub": ["gastropubs", "gastro pub"], "bar": ["bars"], "tavern": ["taverns"],
           "trattoria": ["trattorias"], "osteria": ["osterias"], "pizzeria": ["pizzerias"],
           "buffet": ["buffets"], "cafeteria": ["cafeterias"], "canteen": ["canteens"], "deli": ["delis",
           "delicatessen"], "bakery": ["bakeries"], "patisserie": ["pâtisserie", "pastry shop"],
           "food truck": ["food trucks"], "steakhouse": ["steakhouses", "steak house"], "izakaya": ["izakayas"],
           "tapas bar": ["tapas bars"], "food court": ["food courts"], "tea room": ["tearoom", "tea rooms",
           "tea house", "teahouse"], "brewpub": ["brew pub", "brewpubs"], "wine bar": ["wine bars"],
           "takeaway": ["takeout place", "takeaway place"], "drive in": ["drive ins"],
           "family restaurant": ["family restaurants"], "bodega": ["bodegas"]}

_NAMES = []
for _key in PLACES:
    for _name in [_key] + ALIASES.get(_key, []):
        _NAMES.append((_name, _key))
_NAMES.sort(key=lambda kv: -len(kv[0]))
_NAME_RX = re.compile(r"(?:^| )(" + "|".join(re.escape(n) for n, _ in _NAMES) + r")(?= |$|\?)")
_KEY = dict(_NAMES)


def _article(word):
    return "an" if word[:1] in "aeiou" else "a"


def _label(key):
    return {"cafe": "café", "drive in": "drive-in", "fast food": "fast food place", "fast casual": "fast casual place",
            "casual dining": "casual dining restaurant", "fine dining": "fine dining restaurant"}.get(key, key)


def _places_in(turn):
    """Place kinds named in the message, in order, longest names first at each position."""
    found = []
    text = turn.text.replace("?", " ")
    pos = 0
    while True:
        m = _NAME_RX.search(text, pos)
        if not m:
            break
        key = _KEY[m.group(1)]
        if key not in found:
            found.append(key)
        pos = m.end(1)
    return found


def _compare(turn, ctx):
    keys = _places_in(turn)
    if not keys:
        return ""
    a = keys[0]
    la = _label(a)
    if keys == ["restaurant"]:
        return TYPES
    if len(keys) == 1:
        return "%s %s is %s." % (_article(la).capitalize(), la, PLACES[a])
    b = keys[1]
    lb = _label(b)
    if b == "restaurant" or a == "restaurant":
        other = b if a == "restaurant" else a
        lo = _label(other)
        return ("%s %s is one kind of restaurant: %s. \"Restaurant\" itself is the general word for any place that "
                "serves meals, from fast food to fine dining." % (_article(lo).capitalize(), lo, PLACES[other]))
    return "%s %s is %s, while %s %s is %s." % (_article(la).capitalize(), la, PLACES[a], _article(lb), lb, PLACES[b])


PLACE_WORDS = sorted(_KEY)

TYPES = ("By style, there's fast food (quick counter service), fast casual (order at the counter, but fresher, "
         "made-to-order food), casual dining (a sit-down meal with table service, like a diner or family restaurant) "
         "and fine dining (upscale, multi-course, usually booked ahead). There are also cafés, bistros, buffets, pubs "
         "and food trucks; by cuisine, Italian, Mexican, Chinese, Japanese, Indian and Thai are the most common.")

ENTRIES = [
    {"id": "food.eating_out.compare",
     "any": PLACE_WORDS,
     "also": [["difference", "differences", "different from", "different than", "differ", "vs", "versus",
               "compared", "compare", "same as", "same thing", "distinguish"]],
     "not": ["near me", "open now", "reservation", "reservations", "book a table", "cheaper", "salad bar",
             "candy bar", "granola bar", "protein bar", "energy bar", "chocolate bar", "snack bar", "bar exam",
             "pull up bar", "chin up bar", "bar graph", "bar chart", "bar mitzvah", "sound bar", "progress bar",
             "bar soap", "bar of soap", "bar stool", "bar code", "types of", "kinds of", "different types",
             "different kinds", "what makes a good"] + NOT_FOOD_FOR,
     "answers": [_compare]},
    {"id": "food.eating_out.types",
     "any": ["types of restaurants", "types of restaurant", "kinds of restaurants", "kinds of restaurant",
             "type of restaurant", "kind of restaurant", "restaurant types", "different restaurants",
             "types of places to eat", "kinds of places to eat", "types of eateries", "kinds of eateries",
             "types of dining", "dining options", "styles of restaurant", "restaurant styles",
             "types of eating places", "kinds of eating places", "categories of restaurants"],
     "not": ["near me", "open now", "reservation", "work", "job", "jobs", "career", "open a restaurant",
             "start a restaurant", "own restaurant", "business"] + NOT_FOOD_FOR,
     "weight": -0.1,
     "answers": [TYPES]},
    {"id": "food.eating_out.tipping",
     "any": ["how much to tip", "how much should i tip", "how much do i tip", "how much do you tip",
             "how much tip", "should i tip", "do i tip", "do you tip", "do i need to tip", "do i have to tip",
             "tipping", "gratuity", "tip the waiter", "tip a waiter", "tip the server", "tip percentage",
             "standard tip", "normal tip", "leave a tip", "tip at a restaurant", "tip in restaurants",
             "tip for good service", "how big a tip", "is tipping"],
     "also": [["restaurant", "restaurants", "waiter", "waitress", "server", "servers", "bill", "meal", "dinner",
               "lunch", "dining", "bartender", "delivery", "takeout", "take out", "buffet", "food", "eat", "eating",
               "service", "check", "cafe", "coffee", "bar", "pub", "diner", "brunch", "pizza", "barista"]],
     "not": ["hairdresser", "haircut", "barber", "salon", "uber", "taxi", "cab", "driver", "hotel", "housekeeping",
             "movers", "contractor", "nail", "nails", "massage", "tattoo", "valet", "porter", "tour guide",
             "japan", "europe", "china", "france", "italy", "germany", "spain", "uk", "england", "australia",
             "abroad", "overseas", "country", "countries"] + NOT_FOOD_FOR,
     "answers": ["In the US, 15 to 20% of the pre-tax bill is standard at a sit-down restaurant, with 20% the norm for "
                 "good service and a little more for great service. For takeout, a few dollars or about 10% is plenty, "
                 "and at a bar, $1 to $2 a drink. Check the bill first, since some places add a service charge for "
                 "large groups."]},
    {"id": "food.eating_out.fine_dining",
     "any": ["fine dining", "fancy restaurant", "upscale restaurant", "nice restaurant", "michelin", "tasting menu",
             "formal dinner", "fancy dinner"],
     "also": [["etiquette", "manners", "tips", "tip", "first time", "what should i", "how do i", "how should i",
               "what to expect", "expect", "behave", "order", "ordering", "rules", "utensils", "cutlery", "fork",
               "forks", "knife", "napkin", "advice", "know", "nervous"]],
     "not": ["wear", "wearing", "outfit", "outfits", "dress", "dresses", "clothes", "clothing", "shoes", "suit",
             "near me", "recommend a", "open a", "start a", "job", "work at", "working at", "chef"] + NOT_FOOD_FOR,
     "answers": ["A few basics: book ahead, put your napkin on your lap when you sit down, and work through the cutlery "
                 "from the outside in, one set per course. Ask the server or sommelier for recommendations or wine "
                 "pairings, pace yourself on a tasting menu, and leave your phone off the table. In the US, tip about "
                 "20%."]},
]
