"""Building muscle: how much protein (from the user's own body weight when given), creatine, how
long results take, gaining weight when skinny, how often to lift, building muscle without a gym,
heavy vs light weights, and what to eat before and after a workout. A bare "I want to build
muscle, where do I start?" stays with the fitness.muscle topic tip (pybot/topics/food_health.py);
sets and reps are gym.py's, definitions (creatine, progressive overload) the glossary's, and
"Do I need protein powder?" the verdicts module's.
"""

import re

from ._shared import is_yesno

MUSCLE = ["build muscle", "building muscle", "build muscles", "gain muscle", "gaining muscle", "muscle gain",
          "muscle gains", "muscle growth", "grow muscle", "grow my muscles", "put on muscle", "putting on muscle",
          "add muscle", "muscle mass", "bulk up", "bulking", "get bigger", "bigger muscles", "build up muscle",
          "build my muscles", "build some muscle", "gain some muscle", "pack on muscle", "muscular", "hypertrophy",
          "gains", "get stronger", "build strength", "gain strength", "get toned", "tone up", "toned"]

LIFT = ["lift", "lifting", "lift weights", "lifting weights", "weight training", "strength training", "weightlifting",
        "weight lifting", "resistance training", "pump iron", "bodybuilding"]

_NOT_PEOPLE = ["dog", "dogs", "puppy", "cat", "cats", "kitten*", "horse", "baby", "toddler"]

_WEIGHT = re.compile(r"\b(?:weigh|weighing|i am|i'm|im|at|currently)\s+(?:about |around |roughly |nearly |almost |over |"
                     r"just |only |)(\d{2,3}(?:\.\d)?)\s*(kg|kgs|kilos|kilo|kilograms|lbs|lb|pounds)\b")


def _protein(turn, ctx):
    """1.6 g per kg of body weight a day, in the user's own numbers when they give their weight."""
    m = _WEIGHT.search(turn.raw.lower())
    tail = (" Spread it over 3 or 4 meals of 25 to 40 g from chicken, fish, eggs, Greek yogurt, cottage cheese, tofu, "
            "lentils or a protein shake.")
    if m:
        kg = float(m.group(1))
        if not m.group(2).startswith("k"):
            kg = kg / 2.2
        if 35 <= kg <= 250:
            lo, hi = int(round(kg * 1.6 / 5.0)) * 5, int(round(kg * 2.2 / 5.0)) * 5
            return ("At your weight, aim for about %d to %d g of protein a day: about 1.6 to 2.2 g per kg of body "
                    "weight (0.7 to 1 g per pound) is the range that maximizes muscle growth." % (lo, hi)) + tail
    return ("Aim for about 1.6 g of protein per kg of body weight a day (about 0.7 g per pound), which is roughly "
            "110 g for a 70 kg (155 lb) person; up to 2.2 g per kg is fine but adds little." + tail)


def _bulky(turn, ctx):
    text = ("lifting builds firm, defined muscle and strength, not bulk, especially for women, who make far less "
            "testosterone than men; the very muscular look takes years of heavy, targeted training and eating to gain "
            "on purpose. ")
    if is_yesno(turn):
        return ("No: " + text + "Two or three strength sessions a week also protect your bones, boost your "
                "metabolism and make everyday life easier.")
    return (text[0].upper() + text[1:] + "To get stronger and leaner, lift two or three times a week with weights you "
            "can manage for 8 to 15 reps, and eat around your maintenance calories rather than in a surplus.")


ENTRIES = [
    {"id": "fitness.muscle.protein",
     "any": ["how much protein", "protein a day", "protein per day", "protein each day", "grams of protein",
             "g of protein", "enough protein", "protein do i need", "protein should i eat", "protein should i have",
             "protein should i get", "protein intake", "protein target", "protein goal"],
     "also": [MUSCLE + LIFT + ["workout*", "work out", "working out", "gym", "exercise", "exercising", "training",
                               "athlete*", "active", "muscle", "muscles", "recover*"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "teen*", "pregnan*", "vegan", "vegetarian",
                           "kidney*", "too much protein"],
     "answers": [_protein]},

    {"id": "fitness.muscle.creatine",
     "any": ["creatine"],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "teen*", "pregnan*", "creatinine", "blood test"],
     "answers": ["Creatine monohydrate is one of the best-researched supplements and is considered safe for healthy "
                 "adults at 3 to 5 g a day, taken at any time with water. It helps you squeeze out an extra rep or "
                 "two and recover between sets, so strength and muscle come a little faster, and a pound or two of "
                 "water weight at first is normal. Ask a doctor first if you have kidney problems."]},

    {"id": "fitness.muscle.results",
     "any": ["how long", "how soon", "how quickly", "how many weeks", "how many months", "when will i see",
             "when will i start", "when will i notice", "see results", "notice results", "see gains", "see muscle",
             "see a difference", "notice a difference", "see progress", "notice progress", "see any results",
             "see any change*", "see changes"],
     "also": [MUSCLE + LIFT + ["muscle", "muscles", "abs", "six pack", "stronger", "working out", "work out",
                               "workouts", "gym", "exercising", "training"]],
     "not": _NOT_PEOPLE + ["lose weight", "losing weight", "weight loss", "lose fat", "fat loss", "belly", "rest",
                           "rest between", "between sets", "workout last", "workout be", "workouts be", "should i work",
                           "should i exercise", "should i train", "should i lift", "should i spend", "should my",
                           "sore", "soreness", "recover*", "warm up", "plank", "hold", "run", "running"],
     "answers": ["You'll usually feel stronger within 2 to 4 weeks, mostly as your nerves and muscles learn the moves, "
                 "and see visible changes after about 8 to 12 weeks of training three times a week with enough "
                 "protein and sleep. Beginners can gain roughly 0.5 to 1 kg (1 to 2 pounds) of muscle a month in "
                 "the first year, and progress slows after that. Visible abs also depend on losing belly fat."]},

    {"id": "fitness.muscle.gain_weight",
     "any": ["gain weight", "gaining weight", "put on weight", "putting on weight", "skinny", "too thin", "underweight",
             "hard gainer", "hardgainer", "bulk up", "bulking", "fast metabolism", "can not gain", "struggle to gain",
             "struggling to gain", "can not put on", "add some weight", "add weight to my frame",
             "naturally thin", "very thin", "so thin"],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "my son", "my daughter", "teen*", "pregnan*",
                           "gained weight", "gaining weight even though", "not losing", "lose weight", "skinny jeans",
                           "do not want to bulk", "do not want to get bulky", "without bulking", "not bulk", "not to bulk",
                           "never bulk", "too bulky",
                           "skinny fat", "thin hair", "hair", "crust", "pancake*", "sauce"],
     "answers": ["Eat about 300 to 500 calories more than you burn, aiming to gain 0.25 to 0.5 kg (half a pound to a "
                 "pound) a week: three meals and two or three snacks, with calorie-dense foods like whole milk, "
                 "peanut butter, nuts, oats, rice, pasta, eggs and smoothies. Get about 1.6 g of protein per kg of "
                 "body weight, and lift three or four times a week with compound moves like squats, presses and rows "
                 "so the extra goes to muscle."]},

    {"id": "fitness.muscle.how_often",
     "any": ["how often", "how many days", "how many times", "how many sessions", "how many workouts",
             "days a week should", "times a week should", "every day", "everyday", "each day", "daily",
             "same muscle*", "muscle group* each", "split", "full body or"],
     "also": [MUSCLE + LIFT + ["weights"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "teen*", "eat", "eating", "protein", "meals", "creatine",
                           "rest days", "rest day", "lose weight", "weight loss", "cardio", "run", "running", "abs",
                           "core", "plank*", "stretch*", "yoga", "walk*"],
     "answers": ["Three or four days a week works best for most people: three full-body sessions, or an upper/lower "
                 "split over four days, trains each muscle about twice a week, which studies find best for growth. "
                 "Leave about 48 hours before working the same muscles hard again, and use the days between for "
                 "walking or light cardio."]},

    {"id": "fitness.muscle.no_gym",
     "any": ["without a gym", "without the gym", "without going to the gym", "without weights", "without equipment",
             "no equipment", "no weights", "no gym", "at home", "home workout*", "bodyweight", "body weight exercises",
             "bodyweight exercises", "bodyweight training", "bodyweight workouts", "just bodyweight", "only bodyweight",
             "with bodyweight", "calisthenics", "push ups and", "only push ups"],
     "also": [MUSCLE + ["muscle", "muscles", "strength", "stronger"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "lose weight", "weight loss", "cardio", "eat", "protein",
                           "how much protein", "dumbbell*", "kettlebell*", "barbell*", "resistance band*",
                           "with weights", "home gym"],
     "answers": ["Yes, bodyweight training builds real muscle as long as you keep making it harder. Do push-ups (then "
                 "decline or archer push-ups), split squats and Bulgarian split squats, rows under a sturdy table or "
                 "pull-ups on a bar, chair dips and single-leg glute bridges, 3 or 4 sets close to failure, three "
                 "times a week. Adjustable dumbbells or resistance bands speed things up, and eat enough protein."]},

    {"id": "fitness.muscle.heavy_or_light",
     "any": ["lift heavy", "heavy weights", "light weights", "lighter weights", "heavier weights", "high reps",
             "low reps", "heavy or light", "light or heavy", "more reps", "fewer reps", "lots of reps",
             "heavy lifting"],
     "also": [MUSCLE + ["muscle", "muscles", "tone", "toning", "strong", "stronger", "strength", "bulky", "lean"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "teen*", "back pain", "injur*", "pregnan*", "carry", "carrying", "moving"],
     "answers": ["No: lighter weights for 15 to 30 reps build about as much muscle as heavy ones for 6 to 10, as long "
                 "as you take each set close to failure, so the last couple of reps are a real struggle. Heavy, "
                 "low-rep sets build the most raw strength, so most programs mix both; adding weight or reps over "
                 "time is what matters most."]},

    {"id": "fitness.muscle.eat_after",
     "any": ["eat", "eating", "food", "foods", "snack", "snacks", "meal", "meals", "drink", "shake", "refuel",
             "post workout meal*", "post workout snack*", "post workout food*", "post gym meal*", "post gym snack*",
             "meal after the gym", "meal after a workout", "snack after a workout", "snack after the gym"],
     "also": [["after a workout", "after my workout", "after workouts", "after working out", "after i work out",
               "after the gym", "after gym", "after exercise", "after exercising", "after i exercise", "after lifting",
               "after weight training", "after strength training", "after training", "post workout",
               "post gym", "after a training session", "after a session"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "game", "match", "race", "marathon", "run", "running",
                           "sick", "nausea", "throw up", "vomit*", "dizzy"],
     "answers": ["Within an hour or two, have protein and carbs together: Greek yogurt with fruit, eggs on toast, a "
                 "tuna or chicken sandwich, chicken with rice, or a protein shake with a banana. About 20 to 40 g of "
                 "protein helps your muscles repair, the carbs refill the energy you used, and a big glass of water "
                 "replaces what you sweated out."]},

    {"id": "fitness.muscle.eat_before",
     "any": ["eat", "eating", "food", "foods", "snack", "snacks", "meal", "meals", "breakfast", "fuel",
             "pre workout meal*", "pre workout snack*", "pre workout food*", "pre workout breakfast", "pre gym meal*",
             "pre gym snack*", "meal before the gym", "meal before a workout", "snack before a workout",
             "snack before the gym"],
     "also": [["before a workout", "before my workout", "before workouts", "before working out", "before i work out",
               "before the gym", "before gym", "before exercise", "before exercising", "before i exercise",
               "before lifting", "before weight training", "before strength training", "before training",
               "before a training session", "before a session", "before my session", "morning workout",
               "pre workout", "preworkout", "pre gym"]],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "game", "match", "race", "marathon", "run", "running",
                           "supplement*", "powder", "pills"],
     "answers": ["Eat a carb-based meal with some protein two to three hours before, like oatmeal with fruit, a "
                 "chicken wrap or rice with eggs, or a small snack 30 to 60 minutes before if you're short on time: "
                 "a banana, toast with peanut butter or a yogurt. Skip heavy, greasy or very high-fiber food right "
                 "before, and drink a glass of water."]},

    {"id": "fitness.muscle.protein_powder",
     "any": ["protein powder*", "protein shake*", "whey", "whey protein", "protein supplement*", "plant protein",
             "vegan protein powder", "casein"],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "teen*", "pregnan*", "do i need", "need to take",
                           "should i take", "should i drink", "should i use", "necessary", "worth it", "safe", "bad for",
                           "kidney*", "what is protein powder", "what is whey", "what is a protein shake",
                           "what are protein shakes", "allerg*", "recipe*", "bake", "baking", "pancake*", "cookies"],
     "answers": ["Whey is the best-studied protein powder, and a whey isolate suits you if dairy bothers you a little; "
                 "Optimum Nutrition Gold Standard, Dymatize ISO100 and Myprotein Impact Whey are popular, well-tested "
                 "picks. For plant-based, a pea and rice blend like Orgain or Vega works well. Look for 20 to 25 g of "
                 "protein a scoop, short ingredient lists and third-party testing such as NSF Certified for Sport, and "
                 "have it any time it helps you reach your daily protein, often after training."]},

    {"id": "fitness.muscle.bulky",
     "any": ["make me bulky", "make you bulky", "get bulky", "getting bulky", "look bulky", "become bulky", "too bulky",
             "bulk me up", "too muscular", "look manly", "look masculine", "look like a bodybuilder", "bulky",
             "do not want to bulk", "without bulking", "not bulk up", "not to bulk up", "never bulk up"],
     "also": [LIFT + ["weights", "muscle", "muscles", "gym", "strength", "dumbbells", "kettlebell*"]],
     "not": _NOT_PEOPLE + ["sweater", "jacket", "coat", "clothes", "shirt", "dress", "furniture", "sofa", "tv",
                           "bulky items", "bulky waste"],
     "answers": [_bulky]},

    {"id": "fitness.muscle.cardio",
     "any": ["cardio", "running", "run", "jogging", "cycling", "hiit"],
     "also": [MUSCLE + ["lifting", "lift weights", "weight training", "strength training"],
              ["should i", "do i need", "can i", "is it okay", "is it ok", "will", "does", "kill my gains", "hurt my gains",
               "too much", "how much", "how often", "also", "too", "as well", "and"]],
     "not": _NOT_PEOPLE + ["lose weight", "weight loss", "lose fat", "burn fat", "before or after", "after or before",
                           "or weights", "weights or", "cardio or", "or cardio", "versus", "vs", "marathon", "5k", "10k"],
     "answers": ["Yes, in moderation: two or three 20 to 30-minute sessions a week of easy to moderate cardio, like "
                 "cycling, brisk walking or swimming, keeps your heart healthy and helps recovery without eating into "
                 "muscle gains. Do it after lifting or on separate days, keep most of it easy, and eat a little more to "
                 "cover the extra calories."]},

    {"id": "fitness.muscle.protein_sources",
     "any": ["protein sources", "sources of protein", "source of protein", "high protein foods", "high protein food",
             "protein rich foods", "foods with protein", "foods high in protein", "food high in protein",
             "get more protein", "eat more protein", "add more protein", "increase my protein", "more protein in my diet",
             "good protein", "best protein foods", "where can i get protein", "where do i get protein"],
     "not": _NOT_PEOPLE + ["kid", "kids", "child", "children", "teen*", "vegan", "vegetarian", "plant based",
                           "powder", "shake", "shakes", "supplement*", "kidney*", "dog food", "cat food"],
     "answers": ["Easy protein sources: eggs (about 6 g each), Greek yogurt (15 to 20 g a cup), cottage cheese, chicken "
                 "breast (about 30 g in a palm-sized piece), tuna, salmon, lean beef, lentils and beans (about 15 g a "
                 "cooked cup), tofu, edamame and milk. Add one at every meal and snack, like eggs at breakfast, a tuna "
                 "or chicken wrap at lunch and yogurt in the afternoon."]},
]
