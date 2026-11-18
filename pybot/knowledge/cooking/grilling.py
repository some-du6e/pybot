"""Grilling and smoking: general grilling tips, steak, burgers, chicken and vegetables on the grill,
lighting charcoal or gas, smoking low and slow, ribs and marinating.

Choosing between gas, charcoal and pellet grills lives in equipment.py. Hosting a barbecue
(menus, quantities, guests) is a separate topic, so the tips entry stays out of it.
"""

from ._shared import NOT_FOOD_FOR, has

GRILL = ["grill", "grilled", "grilling", "grills", "bbq", "barbecue", "barbecued", "barbecuing", "barbeque"]
NOT_PEOPLE_GRILLING = ["grilled cheese", "grilling me", "grill me", "grilled me", "grilling him", "grilling her",
                       "grilling them", "grilling us", "grilled him", "grilled her", "grilled them", "grilled us",
                       "with questions", "interview", "interviews", "interrogate", "interrogated"]
# "baby back ribs" must not trip the "a baby" near miss.
NOT_FOOD_FOR_RIBS = [w for w in NOT_FOOD_FOR if "baby" not in w]


def _lighting(turn, ctx):
    if has(turn, ("gas", "propane")):
        return ("Open the lid first so gas can't build up, open the propane tank valve slowly, then turn one burner to "
                "high and press the igniter, or hold a long lighter to the burner. Once it catches, light the others, "
                "close the lid and preheat for 10 to 15 minutes. If it doesn't light within a few seconds, turn it "
                "off, wait 5 minutes and try again.")
    return ("A chimney starter is the easiest way to light charcoal: fill it with briquettes or lump charcoal, stuff two "
            "sheets of crumpled newspaper or a fire starter cube underneath, and light it. In 15 to 20 minutes the "
            "top coals will be glowing and covered in gray ash; pour them out, piled on one side for a hot zone and "
            "thinner on the other, then put the grate on and let it heat for 5 minutes. No lighter fluid needed.")


def _smoking(turn, ctx):
    if has(turn, ("oven", "slow", "crock", "crockpot", "instant")):
        return ("For pulled pork without a smoker, rub a 4 to 5 lb (2 kg) pork shoulder with salt, brown sugar, paprika "
                "and garlic, then cook it in a slow cooker on low for 8 to 10 hours, or covered in a 300 F (150 C) "
                "oven for 5 to 6 hours, until it shreds easily with two forks, around 200 F (93 C) inside. Shred it "
                "and toss it with its juices and some barbecue sauce.")
    return ("Smoking is low and slow: hold the smoker at 225 to 250 F (107 to 121 C) and use a mild fruit wood like "
            "apple or cherry for pork and poultry, or hickory and oak for beef. Pork shoulder and brisket take roughly "
            "1 to 1 1/2 hours per pound and are done around 195 to 203 F (90 to 95 C), when a probe slides in like "
            "butter; ribs take 5 to 6 hours. Keep the lid closed, since every peek adds time.")


def _marinate(turn, ctx):
    if has(turn, ("long", "time", "overnight", "hours", "minutes", "too")):
        return ("Marinate chicken for 2 to 12 hours, beef, pork and lamb for 2 to 24, and fish or shrimp for just 15 to "
                "30 minutes, since the acid starts to turn delicate seafood mushy. Always marinate in the fridge in a "
                "sealed bag or covered dish, and don't reuse marinade that touched raw meat unless you boil it "
                "first.")
    return ("A simple all-purpose marinade: 1/4 cup (60 ml) of olive oil, 2 tablespoons each of lemon juice and soy "
            "sauce, 2 minced garlic cloves, a teaspoon each of honey and dried herbs, and black pepper. That's enough "
            "for about 1 1/2 lb (700 g) of chicken, pork or beef; marinate chicken 2 to 12 hours, beef and pork up to "
            "24, and fish only 15 to 30 minutes, always in the fridge.")


def _grill_veg(turn, ctx):
    if turn.has_any(("which", "what vegetables", "what veggies", "best vegetables", "best veggies", "work best",
                     "good on the grill", "ideas")):
        return ("The best vegetables for the grill are zucchini and summer squash, bell peppers, red onions, corn on "
                "the cob, asparagus, portobello mushrooms and eggplant, plus halved romaine or cherry tomatoes on "
                "skewers. Cut them into large flat pieces, brush with oil and salt, and grill over medium-high heat "
                "for 4 to 6 minutes per side.")
    return ("Cut vegetables into large flat slices or thick rounds so they don't fall through the grates, or use "
            "skewers or a grill basket, toss them with oil and salt, and grill over medium-high heat. Zucchini, "
            "peppers, onions and asparagus take about 4 to 6 minutes per side, portobello mushrooms about 5, and corn "
            "on the cob 10 to 15 minutes turned often. Finish with a squeeze of lemon or a drizzle of balsamic.")


ENTRIES = [
    {"id": "cooking.grill.tips",
     "any": ["grill", "grilling", "grills", "barbecue", "barbecuing", "barbeque", "bbq"],
     "also": [["tips", "tip", "advice", "how to", "how do i", "beginner", "beginners", "first time", "learn",
               "learning", "better", "basics", "mistakes", "never grilled", "new to"]],
     "not": NOT_PEOPLE_GRILLING + ["boss", "teacher", "host", "hosting", "party", "guests", "invite", "invites",
                                   "menu", "side dish", "side dishes", "sides", "clean", "cleaning", "type of grill",
                                   "kind of grill", "which grill", "buy", "steak", "steaks", "burger", "burgers",
                                   "chicken", "vegetable", "vegetables", "veggies", "corn", "fish", "salmon",
                                   "shrimp", "ribs", "brisket", "light", "lighting", "charcoal", "sauce", "sauces",
                                   "pellet", "smoker", "gas grill"] + NOT_FOOD_FOR,
     "answers": ["Preheat the grill for 10 to 15 minutes with the lid closed, then scrape the grates clean and oil them "
                 "so food doesn't stick. Set up a hot side and a cooler side: sear over direct heat, then move thicker "
                 "pieces to the cool side and close the lid to finish. Flip once, never press burgers flat, and use an "
                 "instant-read thermometer instead of guessing: 165 F (74 C) for chicken, 160 F (71 C) for "
                 "burgers."]},

    {"id": "cooking.grill.steak",
     "any": ["steak", "steaks", "ribeye", "rib eye", "sirloin", "strip steak", "new york strip", "t bone",
             "flank steak", "skirt steak", "tomahawk", "porterhouse"],
     "also": [GRILL],
     "not": ["restaurant", "restaurants", "steakhouse", "near me", "order"] + NOT_PEOPLE_GRILLING + NOT_FOOD_FOR,
     "answers": ["Get the grill very hot, around 450 to 500 F (230 to 260 C), and clean and oil the grates. Salt the "
                 "steak well, then grill a 1 inch (2.5 cm) steak about 4 to 5 minutes per side over direct heat for "
                 "medium-rare, flipping once. Check with a thermometer: 130 to 135 F (54 to 57 C) is medium-rare and "
                 "140 to 145 F (60 to 63 C) medium. Rest it 5 minutes and slice against the grain."]},

    {"id": "cooking.grill.burgers",
     "any": ["burger", "burgers", "hamburger", "hamburgers", "patty", "patties", "cheeseburger", "cheeseburgers"],
     "also": [GRILL + ["cook", "cooking", "cooked", "make", "making", "how long", "flip", "flipping", "juicy",
                       "dry", "temperature", "pan", "skillet"]],
     "not": ["restaurant", "restaurants", "near me", "order", "ordering", "fast food", "mcdonalds", "burger king",
             "toppings", "topping", "bun", "buns", "sides", "side dish", "calories", "healthy", "healthier",
             "veggie burger", "veggie burgers", "veggie", "vegan", "plant based", "beyond", "impossible", "turkey",
             "salmon", "chicken", "bean", "black bean", "ideas", "recipe ideas"] + NOT_PEOPLE_GRILLING
            + NOT_FOOD_FOR,
     "answers": ["Shape 3/4 inch (2 cm) thick patties a little wider than the buns and press a shallow dimple in the "
                 "center so they don't puff up. Season with salt and pepper right before cooking, then grill or "
                 "pan-fry over medium-high heat for about 4 to 5 minutes per side, flipping once and never pressing "
                 "them flat, until they reach 160 F (71 C) inside. Add cheese in the last minute and toast the buns "
                 "while the burgers rest."]},

    {"id": "cooking.grill.chicken",
     "any": ["chicken", "chicken breast", "chicken breasts", "chicken thighs", "chicken wings", "drumsticks",
             "chicken legs"],
     "also": [GRILL],
     "not": ["coop", "backyard", "hen", "hens", "restaurant", "near me", "salad"] + NOT_PEOPLE_GRILLING
            + NOT_FOOD_FOR,
     "answers": ["Grill boneless chicken breasts or thighs over medium-high direct heat, about 400 to 450 F (200 to "
                 "230 C), for 5 to 7 minutes per side; pound breasts to an even thickness first so they cook evenly. "
                 "Bone-in pieces do best over indirect heat with the lid closed for 30 to 40 minutes, then a quick "
                 "finish over the flames. Take it off at 165 F (74 C), and brush on barbecue sauce only in the last "
                 "few minutes so the sugar doesn't burn."]},

    {"id": "cooking.grill.vegetables",
     "any": ["vegetable", "vegetables", "veggie", "veggies", "zucchini", "peppers", "bell peppers", "asparagus",
             "eggplant", "portobello", "mushrooms", "onions"],
     "also": [GRILL],
     "not": ["garden", "grow", "growing", "plant", "veggie burger", "veggie burgers", "salad"] + NOT_PEOPLE_GRILLING
            + NOT_FOOD_FOR,
     "weight": 0.1,
     "answers": [_grill_veg]},

    {"id": "cooking.grill.lighting",
     "any": ["light charcoal", "lighting charcoal", "light the charcoal", "light a charcoal", "start charcoal",
             "starting charcoal", "chimney starter", "lighter fluid", "light the grill", "light a grill",
             "light my grill", "lighting the grill", "start the grill", "start a grill", "coals ready",
             "charcoal ready", "light a gas grill", "light my gas grill"],
     "answers": [_lighting]},

    # Heating the grill before cooking and how hot it should be: lid down, then the target by food.
    {"id": "cooking.grill.preheat",
     "any": ["preheat", "preheating", "preheated", "pre heat", "pre heating", "heat up the grill", "heat the grill",
             "heat up my grill", "heat up a grill", "warm up the grill", "how hot", "grill temperature",
             "temperature of the grill", "grill is ready", "grill ready", "grill hot enough", "hot enough"],
     "also": [GRILL],
     "not": ["oven", "pan", "skillet", "air fryer", "grill pan", "panini", "george foreman", "griddle",
             "weather", "outside"] + NOT_PEOPLE_GRILLING + NOT_FOOD_FOR,
     "weight": 0.15,
     "answers": ["Preheat with the lid closed for 10 to 15 minutes: a gas grill on high, or charcoal until the coals "
                 "are covered in gray ash, about 15 to 20 minutes after lighting. Aim for 450 to 500 F (230 to 260 C) "
                 "for burgers and steaks and 350 to 400 F (175 to 200 C) for chicken, then scrape the hot grates "
                 "clean and oil them so nothing sticks."]},

    {"id": "cooking.grill.smoking",
     "any": ["smoker", "smokers", "smoking meat", "smoke meat", "smoked meat", "smoke a brisket", "smoking a brisket",
             "smoked brisket", "brisket", "pulled pork", "pork shoulder", "pork butt", "wood chips", "smoking wood",
             "low and slow", "smoke a turkey", "smoked turkey", "smoke chicken", "smoked chicken", "smoking chicken"],
     "also": [["meat", "brisket", "ribs", "pork", "beef", "wood", "chips", "pellet", "pellets", "bbq", "barbecue",
               "grill", "cook", "cooking", "how long", "temperature", "chicken", "turkey", "time", "hours",
               "first time", "beginner", "tips", "make", "making", "tender", "shoulder", "butt"]],
     "not": ["quit", "quitting", "cigarette", "cigarettes", "lung", "lungs", "nicotine", "vape", "vaping", "tobacco",
             "cancer", "health", "heavy smoker", "smoke detector", "smoke alarm", "chain smoker", "weed",
             "marijuana"] + NOT_FOOD_FOR,
     "answers": [_smoking]},

    {"id": "cooking.grill.ribs",
     "any": ["ribs", "baby back ribs", "baby backs", "spare ribs", "spareribs", "rack of ribs", "pork ribs",
             "beef ribs"],
     "also": [["cook", "cooking", "make", "making", "oven", "bake", "baking", "grill", "grilling", "smoke", "smoker",
               "tender", "fall off the bone", "how long", "temperature", "bbq", "barbecue", "slow cooker",
               "crock pot"]],
     "not": ["broke", "broken", "fracture", "fractured", "bruised", "cracked", "pain", "hurt", "hurts", "injury",
             "injured", "rib cage", "breathing", "cough", "coughing", "doctor", "restaurant", "near me",
             "short ribs"] + NOT_FOOD_FOR_RIBS,
     "answers": ["Low and slow is the key to tender ribs. In the oven, rub them with salt and spices, wrap them tightly "
                 "in foil and bake at 275 F (135 C) for 2 1/2 to 3 hours for baby backs (3 to 4 for spare ribs), then "
                 "unwrap, brush with barbecue sauce and broil or grill for a few minutes to caramelize. On a smoker, "
                 "hold 225 to 250 F (107 to 121 C) for 5 to 6 hours. They're ready when the meat pulls back from the "
                 "bone ends and the rack bends easily."]},

    {"id": "cooking.grill.marinate",
     "any": ["marinate", "marinated", "marinating", "marinade", "marinades"],
     "not": ["olives", "olive", "tofu"] + NOT_FOOD_FOR,
     "answers": [_marinate]},
]
