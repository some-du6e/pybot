"""Health: hydration asks beyond "how much water a day". Whether coffee, tea, milk or juice count,
remembering to drink more, how to tell you're drinking enough, too much water, water-rich foods,
why you're thirsty, rehydrating fast, and sparkling water.

"How much water should I drink?" belongs to school.nutrition.water_per_day, a list of drinks to try
instead of plain water to the examples row health.water_alternatives, the signs of dehydration to
the examples row health.dehydration_signs, and water during a workout to fitness.recovery.hydration.
"""

from ._shared import PETS, has, is_yesno

# The message is about drinking enough, not about a pool, a plant or the weather.
HYDRATION = ["hydrat*", "dehydrat*", "water intake", "fluid intake", "daily water", "daily fluids", "fluids",
             "water a day", "glasses of water", "cups of water", "8 glasses", "eight glasses", "diuretic"]

NOT_DRINKING = PETS + ["plant", "plants", "garden*", "lawn", "grass", "tree", "trees", "seedling*", "pool", "aquarium",
                       "tank", "basement", "flood*", "leak*", "pipe*", "boil*", "heater"]

CAFFEINE = ("coffee", "tea", "teas", "caffeine", "caffeinated", "espresso", "latte", "cola", "energy drink",
            "energy drinks")


def _dehydrates(turn):
    """"Does coffee dehydrate you?" wants a no, where "does coffee count?" wants a yes."""
    return any(w.startswith("dehydrat") for w in turn.words) or has(turn, "diuretic")


def _counts(turn, ctx):
    if turn.has_any(CAFFEINE):
        if _dehydrates(turn):
            return ("Not really. Coffee and tea have a mild diuretic effect, but they're almost all water, so at up "
                    "to about four cups a day they hydrate you overall and count toward your daily fluids. Plain "
                    "water is still the best everyday drink, and more caffeine than that can leave you jittery or "
                    "keep you up at night.")
        return ("Yes, mostly. Coffee and tea are almost all water, and at the amounts most people drink, up to about "
                "four cups a day, their mild diuretic effect is too small to dehydrate you, so they count toward "
                "your daily fluids. Plain water is still the best everyday drink, and more caffeine than that can "
                "leave you jittery or keep you up at night.")
    if has(turn, "milk"):
        return (("No. " if _dehydrates(turn) else "Yes. ") + "Milk is about 90% water, and its protein, sugar and "
                "salt help your body hold on to the fluid, so it hydrates at least as well as plain water and counts "
                "toward your daily fluids. Juice and soda count too, but their sugar adds up fast.")
    return ("They count toward your fluids, since they're mostly water, but juice and soda are high in sugar, about "
            "10 teaspoons in a can of soda, so they make a poor main drink. Keep juice to a small glass a day, and "
            "for flavor try water with lemon or fruit, sparkling water or unsweetened iced tea.")


def _too_much(turn, ctx):
    body = ("drinking several liters in a few hours, as some marathon runners or water-challenge players do, can "
            "dilute the sodium in your blood (hyponatremia) and cause nausea, headaches and confusion. Your kidneys "
            "can clear about 1 liter an hour, so sip steadily through the day instead of chugging, and let thirst "
            "and pale yellow urine guide you.")
    if is_yesno(turn):
        return "Yes, though it's rare in everyday life: " + body
    return "It's rare in everyday life, but " + body


HEAT = ["heat", "hot", "heatwave", "heat wave", "summer", "sun", "sunny", "warm", "humid", "humidity"]


def _thirst(turn, ctx):
    if turn.has_any(HEAT):
        return ("Most likely, yes: in hot weather you sweat out more water than you notice, so your body asks for "
                "more. Drink water steadily through the day, more if you're active, and have something salty or an "
                "electrolyte drink if you've been sweating a lot. If you're still very thirsty after drinking "
                "plenty, or peeing a lot, see a doctor, since that can be a sign of high blood sugar.")
    return ("Usually it just means you need more fluids: heat, exercise, salty or spicy food, alcohol, caffeine, "
            "dry indoor air and some medicines all make you thirstier. Drink water steadily and check that your "
            "urine is pale yellow. If you stay very thirsty however much you drink, or you're peeing a lot or "
            "losing weight, see a doctor, as that can be a sign of diabetes.")


def _sparkling(turn, ctx):
    if turn.has_any(("teeth", "tooth", "enamel")):
        return ("Plain sparkling water is only mildly acidic, so it's far kinder to your teeth than soda, juice or "
                "sports drinks, and it's fine as an everyday drink. The ones to watch are flavored versions with "
                "citric acid or sugar: drink those with meals, or through a straw.")
    lead = "Yes. " if is_yesno(turn) else ""
    return (lead + "Sparkling water hydrates just as well as still water, since it's the same water with carbon "
            "dioxide added, so it counts fully toward your daily fluids. Plain or naturally flavored versions with "
            "no sugar or sweeteners are the best picks; if the bubbles make you feel bloated, mix it with still "
            "water.")


def _water_temperature(turn, ctx):
    return ("Either is fine, so drink whichever you'll drink more of. Cold water is more refreshing during exercise "
            "or in hot weather and helps you cool down, while warm or room-temperature water can feel gentler on the "
            "stomach and is soothing when you have a sore throat.")


ENTRIES = [
    {"id": "health.hydration.sports_drinks",
     "any": ["sports drink*", "gatorade", "powerade", "electrolyte drink*", "electrolyte water"],
     "not": NOT_DRINKING + ["workout*", "work out", "working out", "exercis*", "gym", "run", "running", "marathon",
                            "race", "training", "game", "match", "practice", "soccer", "football", "basketball",
                            "tennis", "kid*", "child*", "baby", "babies", "toddler*", "recipe*", "make my own",
                            "homemade"],
     "answers": ["For everyday hydration, plain water is best: a bottle of Gatorade adds about 30 g of sugar you don't "
                 "need unless you're sweating hard for over an hour, working outside in the heat, or recovering from "
                 "vomiting or diarrhea. Then the salt and sugar help you absorb fluid faster, and a low-sugar "
                 "electrolyte tablet in water does the same job."],
     "ask": ""},
    {"id": "health.hydration.best_time",
     "any": ["best time", "what time", "when should i drink", "when to drink", "first thing in the morning",
             "before meals", "empty stomach", "time of day"],
     "also": [["water", "hydrat*"]],
     "not": NOT_DRINKING + ["vitamin*", "supplement*", "medicine*", "pill*", "workout*", "exercis*", "gym", "run",
                            "running", "coffee", "tea", "alcohol", "wine", "beer", "swim*", "beach", "fish*",
                            "water my", "watering"],
     "answers": ["There's no magic time; steady sips through the day work best. Good anchors are a glass when you "
                 "wake up, one with each meal, one before and after exercise, and smaller amounts in the evening so "
                 "you're not up at night. A glass about 30 minutes before meals can also help you eat a little less."],
     "ask": ""},
    {"id": "health.hydration.with_meals",
     "any": ["with meals", "with my meals", "while eating", "during meals", "with dinner", "with lunch",
             "while i eat", "when i eat", "with food"],
     "also": [["water", "drink water", "drinking water", "drink*"]],
     "not": NOT_DRINKING + ["wine", "beer", "alcohol", "cocktail*", "pills", "pill", "medicine*", "vitamin*",
                            "supplement*", "pairing", "pair", "coffee", "tea", "soda", "juice"],
     "answers": ["No, water with meals is fine and can even help: it softens food, aids digestion and helps you feel "
                 "full sooner. The idea that it dilutes your stomach acid isn't supported. Just don't let it replace "
                 "drinking between meals, and if you get reflux, sip rather than gulp."],
     "ask": ""},
    {"id": "health.hydration.water_temperature",
     "any": ["room temperature", "ice water", "iced water", "warm water", "lukewarm", "cold or warm", "warm or cold",
             "cold or hot", "hot or cold", "chilled water"],
     "also": [["drink", "drinking", "hydrat*", "healthier", "better for you", "better for me"]],
     "not": NOT_DRINKING + ["wash*", "shower*", "bath*", "laundry", "clothes", "dishes", "face", "hair", "rice",
                            "pasta", "yeast", "bread", "dough", "tea", "coffee", "baby", "babies", "formula",
                            "lemon", "honey", "salt", "gargle"],
     "answers": [_water_temperature],
     "ask": ""},
    {"id": "health.hydration.skin",
     "any": ["skin", "complexion", "acne", "wrinkles", "glowing skin", "clear skin"],
     "also": [["drink water", "drinking water", "drink more water", "drinking more water", "drinking enough",
               "hydrat*", "water intake", "how much water"]],
     "not": NOT_DRINKING + ["moistur*", "cream*", "lotion*", "serum*", "sunscreen", "face wash", "cleanser",
                            "water based", "micellar", "rose water", "mist", "spray", "mask*", "hydrating cream",
                            "skincare", "skin care", "routine", "products", "dog", "cat"],
     "answers": ["A little, but less than people hope: drinking enough keeps skin from looking dull and dry when "
                 "you're dehydrated, but extra water beyond that won't clear acne or smooth wrinkles. Daily "
                 "sunscreen, a gentle cleanser and a moisturizer, plus enough sleep, do far more for your skin."],
     "ask": ""},
    {"id": "health.hydration.drinks_count",
     "any": list(CAFFEINE) + ["milk", "juice", "juices", "soda", "sodas", "pop", "decaf"],
     "also": [HYDRATION + ["count as water", "count toward*", "count towards", "counts toward*", "counts towards",
                           "count as fluid*", "replace water", "instead of water"]],
     "not": NOT_DRINKING + ["coffee shop*", "cafe*", "barista*", "grinder*", "espresso machine*", "coffee maker*",
                            "skin", "hair", "face", "lose weight", "weight loss", "calories", "baby", "babies",
                            "infant*", "workout", "workouts", "exercise", "exercising", "run", "running", "gym"],
     "answers": [_counts],
     "ask": ""},
    {"id": "health.hydration.reminders",
     "any": ["remember to drink", "remind me to drink", "remind myself", "reminder*", "forget to drink",
             "forgetting to drink", "forget to hydrate", "habit of drinking", "drink more water", "drinking more water",
             "drink more fluids", "get more water", "increase my water", "water habit*", "keep track of my water",
             "track my water", "drink enough water", "drinking enough water"],
     "also": [["water", "hydrat*", "fluids"]],
     "not": NOT_DRINKING + ["taste", "plain water", "boring", "bland", "flavor*", "flavour*", "like water",
                            "hate water", "do not like", "how much", "how many", "benefit*", "why", "too much",
                            "alcohol", "beer", "wine", "soda", "know if", "tell if", "signs", "sign of", "workout*",
                            "working out", "work out", "exercis*", "run", "running", "gym", "training",
                            "count", "counts", "skin", "acne", "complexion", "wrinkles"] + list(CAFFEINE)
            + ["milk", "juice", "app", "apps"],  # app asks get the picks in technology/apps_health.py
     "answers": ["Keep a refillable bottle with you and refill it at set points, like each meal and every time you "
                 "sit back down at your desk; a 1-liter bottle drunk twice covers most of what you need. Start the "
                 "day with a glass, have one with every meal, and use phone reminders, an app like WaterMinder or a "
                 "bottle with time markings until it becomes a habit."],
     "ask": "Do you find plain water boring, or is it mostly forgetting?"},
    {"id": "health.hydration.enough",
     "any": ["drinking enough", "enough water", "enough fluids", "enough fluid", "am i dehydrated",
             "if i am dehydrated", "if i am getting dehydrated", "if i am hydrated", "am i hydrated", "well hydrated",
             "properly hydrated", "hydrated enough", "know if i", "tell if i", "urine", "pee", "peeing",
             "color of my", "could i be dehydrated", "might be dehydrated", "am i getting dehydrated", "how would i know",
             "how do i know", "how can i tell", "how would i tell"],
     "also": [["water", "hydrat*", "dehydrat*", "fluid", "fluids", "drinking enough"]],
     "not": NOT_DRINKING + ["how much", "how many", "signs of dehydration", "symptoms of dehydration", "remind*",
                            "remember to", "forget*", "benefit*", "too much", "alcohol", "drunk", "beer", "wine",
                            "electrolyte*", "workout*", "exercis*", "run", "running", "marathon"],
     "answers": ["Check your urine: pale yellow, like lemonade, means you're drinking enough, while dark yellow or "
                 "amber means you need more. Other signs you're running short are thirst, a dry mouth, peeing only "
                 "a few times a day, headaches, tiredness and feeling dizzy when you stand up. Most adults do well "
                 "on 2 to 3 liters of fluid a day, more in heat or when exercising."],
     "ask": ""},
    {"id": "health.hydration.too_much",
     "any": ["too much water", "drink too much", "drinking too much", "drank too much", "overhydrat*",
             "over hydrat*", "water intoxication", "too much fluid*", "too hydrated", "hyponatremia"],
     "also": [["water", "hydrat*", "fluid*", "hyponatremia"]],
     "not": NOT_DRINKING + ["alcohol", "beer", "wine", "coffee", "soda", "juice", "milk", "drunk", "hangover"],
     "answers": [_too_much],
     "ask": ""},
    {"id": "health.hydration.water_foods",
     "any": ["fruit", "fruits", "food", "foods", "vegetable*", "veggies", "snack*", "eat", "eating", "watermelon",
             "cucumber*"],
     "also": [["lot of water", "lots of water", "high in water", "most water", "water content", "full of water",
               "watery", "water rich", "hydrating", "help me hydrate", "help hydrate", "help with hydration",
               "keep me hydrated", "keep you hydrated", "hydrate me", "help me stay hydrated", "help you stay hydrated",
               "count toward hydration", "rehydrat*"]],
     "not": NOT_DRINKING + ["grow*", "cook*", "rinse", "wash*", "skin", "hair", "face", "baby", "babies"],
     "answers": ["Watermelon, cucumber, lettuce, celery, tomatoes, zucchini, strawberries, cantaloupe, oranges and "
                 "peaches are all about 90% water, so they hydrate you while they fill you up. Soups, yogurt and "
                 "smoothies count too; most people get about a fifth of their daily water from food."],
     "ask": ""},
    {"id": "health.hydration.thirst",
     "any": ["thirsty", "thirst", "dry mouth", "parched"],
     "also": [["why", "because", "normal", "reason*", "cause*", "mean", "means", "sign of", "worried", "worry",
               "concern*", "should i be", "is it the", "is that"]],
     "not": NOT_DRINKING + ["bloodthirsty", "thirst for", "thirsty for", "workout*", "exercis*", "run", "running",
                            "baby", "babies", "toddler", "newborn"],
     "answers": [_thirst],
     "ask": ""},
    {"id": "health.hydration.rehydrate",
     "any": ["rehydrat*", "fastest way to hydrate", "hydrate fast*", "hydrate quickly", "quickest way to hydrate",
             "best way to hydrate", "hydrate after", "hydrate myself"],
     "not": NOT_DRINKING + ["skin", "hair", "face", "lips", "baby", "babies", "workout*", "exercis*", "run",
                            "running", "marathon", "gym"],
     "answers": ["Sip water steadily rather than chugging it, about a cup every 15 minutes, and add an oral "
                 "rehydration solution like Pedialyte or a sports drink if you've been sweating a lot, vomiting or "
                 "have diarrhea, since the salt and sugar help your body absorb water faster. Watery foods like "
                 "watermelon, oranges or broth help too. Get medical help if you feel confused or faint, or can't "
                 "keep fluids down."],
     "ask": ""},
    {"id": "health.hydration.sparkling",
     "any": ["sparkling water", "carbonated water", "seltzer", "seltzer water", "fizzy water", "soda water",
             "club soda", "bubbly water", "la croix"],
     "also": [HYDRATION + ["count", "counts", "as good as", "same as", "healthy", "unhealthy", "bad for", "good for",
                           "teeth", "tooth", "enamel", "instead of water", "as plain water", "still water"]],
     "not": PETS + ["cocktail*", "mocktail*", "recipe*", "baking", "batter", "stain*", "clean*", "machine*",
                    "sodastream", "carpet", "rug", "wine", "out of", "remov*", "spill*"],
     "answers": [_sparkling],
     "ask": ""},
]
