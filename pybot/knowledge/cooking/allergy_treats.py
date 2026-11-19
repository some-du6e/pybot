"""Bakes, treats, party food, breakfast and coffee for someone with an allergy or a diet (task #941).

The fact comes first in these messages (a child's peanut allergy, then cookies for a school event)
and the plain cookie, cake, party-snack or breakfast answer ignores it, or lists the very thing to
avoid. Each row needs the fact words and the ask's food words, and its answer names
the fact in the first sentence. Savory meals for the same facts stay with cooking/diets.py, which
keeps desserts and hosting asks out of its rows, so the two files do not overlap.
"""

import re

NUT = ["nut allergy", "nut allergies", "peanut allergy", "peanut allergies", "tree nut allergy",
       "tree nut allergies", "allergic to nuts", "allergic to peanuts", "allergic to tree nuts", "allergic to peanut",
       "allergic to almonds", "allergic to cashews", "nut free", "peanut free", "can not eat nuts", "can not have nuts",
       "can not eat peanuts", "can not have peanuts", "allergy to nuts", "allergy to peanuts", "nut allergic",
       "peanut allergic"]

BAKES = ["bake", "baking", "cookie", "cookies", "cake", "cakes", "cupcake", "cupcakes", "brownie", "brownies",
         "muffin", "muffins", "dessert", "desserts", "treat", "treats", "sweets", "bake sale", "baked goods",
         "banana bread", "cinnamon rolls"]

# Bakes go to the nut-free bakes row even at a party; treats and snacks stay with the party row.
BAKED_ONLY = ["bake", "baking", "cookie", "cookies", "cake", "cakes", "cupcake", "cupcakes", "brownie", "brownies",
              "muffin", "muffins", "dessert", "desserts"]

PARTY = ["party", "parties", "birthday", "birthdays", "playdate", "playdates", "potluck", "potlucks", "picnic",
         "picnics", "halloween", "celebration", "celebrations", "get together", "gathering", "sleepover",
         "sleepovers", "barbecue", "bbq", "cookout"]

# Reactions, treatment and tests belong to the health entries, not to a recipe.
NOT_MEDICAL = ["epipen*", "epi pen*", "anaphyla*", "reaction*", "symptom*", "accidentally", "ate some", "swallowed",
               "treatment*", "treated", "outgrow*", "test", "tested", "allergist*", "hives", "rash", "ate", "eaten",
               "swell*", "swollen", "lips", "throat", "breathing", "emergency", "911", "itchy", "itching", "vomit*"]

LACTOSE = ["lactose intolerant", "lactose intolerance", "lactose free", "dairy free", "dairy allergy",
           "dairy allergies", "milk allergy", "allergic to dairy", "allergic to milk", "can not have dairy",
           "can not eat dairy", "can not do dairy", "can not drink milk", "no dairy", "avoid dairy", "avoiding dairy",
           "cut out dairy", "cutting out dairy", "off dairy"]

GLUTEN = ["gluten free", "gluten intolerance", "gluten intolerant", "gluten allergy", "allergic to gluten",
          "gluten sensitivity", "gluten sensitive", "can not eat gluten", "can not have gluten", "no gluten",
          "wheat allergy", "allergic to wheat"]

DIABETES = ["diabetic", "diabetes", "prediabetic", "prediabetes", "pre diabetic", "type 2 diabetes",
            "type 1 diabetes", "blood sugar"]

_WHO = re.compile(r"\bmy (son|daughter|kid|child|boy|girl|toddler|husband|wife|partner|friend|guest|niece|nephew|"
                  r"grandson|granddaughter|brother|sister|mom|dad|mother|father|boyfriend|girlfriend|roommate|"
                  r"coworker|neighbor)\b(?!')")
# The user's own fact: "I'm allergic", "I have a nut allergy", "I'm lactose intolerant", "I can't have".
_SELF = re.compile(r"\bi (am|have been|was|became|got) (severely |very |really |a bit |mildly |recently |now )?"
                   r"(allergic|lactose|gluten|dairy|diabetic|prediabetic|pre diabetic)\b|\bi have (a |an )?"
                   r"(severe |bad |mild |serious )?(peanut|nut|tree nut|dairy|milk|gluten|wheat) "
                   r"(allergy|allergies|intolerance|sensitivity)\b|\bi can not (eat|have|do|drink)\b|"
                   r"\bi have (type [12] )?diabetes\b|\bi am (on a |eating )?(gluten|dairy) free\b")


def _who(text):
    """'your son' for 'my son ...', 'you' when the fact is the user's own, '' when it is unclear."""
    m = _WHO.search(text)
    if m:
        return "your " + m.group(1)
    if _SELF.search(text):
        return "you"
    return ""


def _nuts(text):
    if "peanut" in text and "tree nut" not in text:
        return "peanuts"
    if "tree nut" in text or "almond" in text or "cashew" in text:
        return "tree nuts"
    return "nuts"


def _cant(who, what):
    """'Since your son can't have peanuts, ' / 'Since you can't have dairy, ' / ''."""
    return "Since %s can't have %s, " % (who, what) if who else ""


def _cap(s):
    return s[:1].upper() + s[1:]


_BAKE_KINDS = (
    (("cupcake", "cupcakes"), "vanilla or chocolate cupcakes with plain buttercream"),
    (("cake", "cakes"), "a vanilla or chocolate cake with plain buttercream"),
    (("brownie", "brownies"), "classic cocoa brownies with no nuts or nut flour"),
    (("muffin", "muffins"), "banana, blueberry or chocolate chip muffins with an oat crumble instead of nuts"),
    (("cookie", "cookies"), "sugar cookies, snickerdoodles, oatmeal raisin or chocolate chip cookies"),
)


def _nut_free_bakes(turn, ctx):
    text = turn.text
    words = turn.wordset
    bake = "sugar cookies, cocoa brownies, banana muffins or vanilla cupcakes"
    for keys, what in _BAKE_KINDS:
        if not words.isdisjoint(keys):
            bake = what
            break
    lead = _cant(_who(text), _nuts(text)) or "For a nut-free batch, "
    tail = ("Check whether the school allows homemade treats, since some only take store-bought ones with a label."
            if not words.isdisjoint(("class", "classroom", "school", "classmates", "teacher", "daycare"))
            else "Wash bowls and trays first if they've touched nut butter.")
    return (lead + "bake from scratch so you control every ingredient: " + bake + ", with chocolate from a "
            "nut-free brand like Enjoy Life. Skip peanut butter, almond flour, Nutella and praline, read every "
            "label (flour, chips, sprinkles) for 'may contain nuts', and " + tail[0].lower() + tail[1:])


def _nut_free_chocolate(turn, ctx):
    text = turn.text
    lead = _cant(_who(text), _nuts(text))
    return ((lead + "go with Enjoy Life chocolate chips" if lead else "Enjoy Life chocolate chips are the easiest "
             "safe pick") + ": they're made in a dedicated nut-free facility and skip the other top allergens "
            "too, and Pascha and Divvies are nut-free brands as well. Many big-brand chips carry 'may contain' or "
            "'shared equipment' warnings, so read the label on every bag, since recipes and factories change.")


def _nut_free_party(turn, ctx):
    text = turn.text
    lead = _cant(_who(text), _nuts(text)) or "To keep it nut-free, "
    return (lead + "build the party around food you can check: popcorn, pretzels, fruit skewers, veggie sticks "
            "with ranch, cheese cubes, mini pizzas and sandwiches with sunflower seed butter or jam, plus a "
            "homemade cake. Read every label for 'may contain nuts', keep packaged treats in their wrappers, and "
            "give the other parents a heads-up so nothing with nuts comes in.")


def _diet_lead(text, default):
    who = _who(text)
    if "lactose" in text:
        if who == "you":
            return "Since you're lactose intolerant, "
        return "Since %s is lactose intolerant, " % who if who else default
    return _cant(who, "dairy") or default


def _dairy_free_breakfast(turn, ctx):
    text = turn.text
    if "lactose" in text:
        return (_diet_lead(text, "Without lactose, ") + "good breakfasts are oatmeal or cereal with lactose-free "
                "milk or calcium-fortified soy or oat milk, eggs or a tofu scramble on whole-grain toast, a fruit "
                "smoothie made with fortified soy milk, or overnight chia pudding. Lactose-free yogurt and "
                "calcium-fortified orange juice add calcium too.")
    return (_diet_lead(text, "Without dairy, ") + "good breakfasts are oatmeal or cereal with calcium-fortified "
            "soy or oat milk, eggs or a tofu scramble on toast with avocado, a fruit smoothie with soy milk, or "
            "overnight chia pudding. Check bread, waffles and pancake mixes for milk, and use olive oil or a "
            "dairy-free spread instead of butter.")


def _dairy_free_coffee(turn, ctx):
    text = turn.text
    end = (" With lactose intolerance, lactose-free milk like Lactaid tastes just like regular milk."
           if "lactose" in text else " Most coffee shops carry oat, soy and almond milk if you ask.")
    return (_diet_lead(text, "Without dairy, ") + "oat milk is the favorite in coffee because it's creamy and "
            "froths like milk (Oatly Barista and Califia are popular). Soy milk is the next creamiest, while "
            "almond and coconut are lighter and a bit nutty or sweet." + end)


def _gluten_free_dinner(turn, ctx):
    text = turn.text
    lead = _cant(_who(text), "gluten") or "For a gluten-free guest, "
    return (lead + "plan a meal that's naturally free of it: roast chicken or salmon with potatoes and vegetables, "
            "a rice stir-fry with tamari instead of soy sauce, tacos on corn tortillas, chili or risotto. Check "
            "labels on stock, sauces and spice mixes, thicken gravy with cornstarch instead of flour, and serve "
            "fruit or a flourless chocolate cake for dessert.")


def _diabetic_dessert(turn, ctx):
    who = _who(turn.text)
    if who == "you":
        lead = "With diabetes, "
    elif who:
        lead = "Since %s has diabetes, " % who
    else:
        lead = "With diabetes, "
    return (lead + "the best desserts pair a little sweetness with fiber, protein or fat: berries with Greek "
            "yogurt, a square or two of 70% dark chocolate, chia pudding, a baked apple with cinnamon, or a small "
            "slice of a regular dessert right after a meal rather than on its own. Sugar-free recipes with stevia "
            "or monk fruit help, but count the flour as carbs too.")


ENTRIES = [
    # Bakes for someone with a nut allergy: the cookie answer listed peanut butter cookies, and the
    # nut rows of diets.py keep desserts out on purpose.
    {"id": "cooking.allergy.nut_free_bakes",
     "any": NUT,
     "also": [BAKES],
     "not": NOT_MEDICAL + ["chocolate chip", "chocolate chips", "bakery", "bakeries", "store bought", "buy",
                           "brand", "brands", "restaurant*"],
     "weight": 0.2,
     "answers": [_nut_free_bakes],
     "ask": ""},
    # Which chocolate or candy is safe, asked with the nut allergy in the same message or earlier.
    {"id": "cooking.allergy.nut_free_chocolate",
     "any": ["chocolate chip", "chocolate chips", "chocolate", "chocolates", "chocolate bar", "chocolate bars",
             "candy", "candies", "candy bar", "candy bars"],
     "also": [NUT],
     "not": NOT_MEDICAL,
     "weight": 0.2,
     "answers": [_nut_free_chocolate],
     "ask": ""},
    # Party food for a child with a nut allergy: the party-snack answer offered a charcuterie board.
    # Bakes for the party go to the bakes row.
    {"id": "cooking.allergy.nut_free_party",
     "any": NUT,
     "also": [PARTY, ["snack", "snacks", "food", "foods", "finger food", "treat", "treats", "menu", "ideas",
                      "serve", "bring", "goodie bag*", "goody bag*"]],
     "not": NOT_MEDICAL + BAKED_ONLY,
     "weight": 0.2,
     "answers": [_nut_free_party],
     "ask": ""},
    # A morning meal for someone without lactose or dairy got dairy-free dinners. Hosting a brunch for
    # a guest with the allergy stays with cooking.diet.dairy_free.
    {"id": "cooking.allergy.dairy_free_breakfast",
     "any": LACTOSE,
     "also": [["breakfast", "breakfasts", "morning meal", "in the morning", "mornings"]],
     "not": NOT_MEDICAL + ["host", "hosting", "guest", "guests", "coming over", "come over", "restaurant*",
                           "hotel*", "coffee", "latte*", "baby", "infant*", "formula"],
     "weight": 0.2,
     "answers": [_dairy_free_breakfast],
     "ask": ""},
    # Milk for coffee or tea without dairy got the list of coffee drinks.
    {"id": "cooking.allergy.dairy_free_coffee",
     "any": LACTOSE,
     "also": [["coffee", "coffees", "latte", "lattes", "cappuccino", "cappuccinos", "creamer", "creamers",
               "flat white", "espresso", "tea"]],
     "not": NOT_MEDICAL + ["baby", "infant*", "formula"],
     "weight": 0.2,
     "answers": [_dairy_free_coffee],
     "ask": ""},
    # Dinner for a gluten-free guest got generic dinner ideas, pasta and pizza included.
    # Celiac disease keeps cooking.diet.celiac (crumbs and toasters) and baking the gluten-free flour row.
    {"id": "cooking.allergy.gluten_free_dinner",
     "any": GLUTEN,
     "also": [["dinner", "dinners", "cook", "cooking", "make", "meal", "meals", "main", "main course", "lunch",
               "menu", "serve", "host", "hosting", "coming over", "come over", "guest", "guests", "feed"]],
     "not": NOT_MEDICAL + ["celiac", "coeliac", "bake", "baking", "baked", "flour", "flours", "cookie*", "cake*",
                           "cupcake*", "muffin*", "brownie*", "bread*", "pizza*", "pasta*", "dough", "pancake*",
                           "restaurant*", "order", "eat out", "eating out", "buy", "brand*", "beer*", "snack*",
                           "breakfast*", "dessert*"],
     "weight": 0.15,
     "answers": [_gluten_free_dinner],
     "ask": ""},
    # Dessert with diabetes got cheesecake and apple pie.
    {"id": "cooking.allergy.diabetic_dessert",
     "any": DIABETES,
     "also": [["dessert", "desserts", "sweet", "sweets", "something sweet", "sweet tooth", "treat", "treats",
               "cake", "cakes", "cookie", "cookies", "ice cream", "chocolate", "candy", "pudding"]],
     "not": NOT_MEDICAL + ["dog", "dogs", "cat", "cats", "pet", "pets", "insulin", "a1c", "low blood sugar",
                           "hypo*", "faint*", "dizzy", "shaky"],
     "weight": 0.15,
     "answers": [_diabetic_dessert],
     "ask": ""},
]
