"""Losing weight: how long a goal takes (from the user's own number), belly fat, plateaus, calories,
the best exercise, walking and running for weight loss, hunger, what to eat, losing fat while
building muscle, losing it fast, intermittent fasting, how much cardio, motivation and metabolism.
A bare "I want to lose weight, any tips?" stays with the fitness.weight_loss topic tip
(pybot/topics/food_health.py), which answers it well; these entries answer narrower asks.
Cardio vs weights and similar pairs are the compare module's.
"""

import re

from ._shared import is_yesno

WL = ["lose weight", "losing weight", "lost weight", "lose some weight", "lose a little weight", "lose a bit of weight",
      "lose the weight", "lose more weight", "weight loss", "weightloss", "lose fat", "losing fat", "fat loss",
      "burn fat", "burning fat", "fat burning", "burn more fat", "slim down", "slimming down", "shed pounds",
      "shed weight", "shed a few pounds", "drop pounds", "drop weight", "drop a few pounds", "lose pounds",
      "lose a few pounds", "lose kilos", "lose a few kilos", "get leaner", "get lean", "cut weight", "trim down",
      "lose inches", "calorie deficit", "on a diet", "dieting", "lose belly fat", "lose my belly", "get thinner",
      "be thinner", "lose my weight", "reduce my weight", "reduce weight"]

# Pets and babies have their own weight questions.
_NOT_PEOPLE = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten*", "pet", "pets", "baby", "babies",
               "newborn", "infant", "toddler", "hamster", "rabbit", "horse"]

_GOAL = re.compile(r"\b(?:lose|losing|drop|dropping|shed|shedding|get rid of)\s+(?:about |around |roughly |at least |"
                   r"over |almost |nearly |like |another |a good |the last |my last |the |)"
                   r"(\d{1,3}(?:\.\d)?)(?:\s*(?:-|to|or)\s*(\d{1,3}(?:\.\d)?))?\s*"
                   r"(pounds|pound|lbs|lb|kilos|kilo|kgs|kg|kilograms|kilogram|stones|stone)\b")


def _span(weeks_lo, weeks_hi):
    weeks_lo, weeks_hi = max(1, int(weeks_lo + 0.5)), max(2, int(weeks_hi + 0.5))
    if weeks_hi <= 24:
        return "about %d to %d weeks" % (weeks_lo, weeks_hi)
    lo, hi = max(1, int(weeks_lo / 4.3 + 0.5)), int(weeks_hi / 4.3 + 0.5)
    return "about %d to %d months" % (lo, max(hi, lo + 1))


def _goal(turn, ctx):
    """'I want to lose 20 pounds': how long that takes at a healthy pace, then how to get there."""
    m = _GOAL.search(turn.raw.lower())
    how = ("Aim for a daily deficit of about 500 calories: protein and vegetables at every meal, fewer sugary drinks, "
           "snacks and alcohol, 8,000 to 10,000 steps a day and two or three strength sessions a week.")
    if not m:
        return ("At a safe, steady pace of 1 to 2 pounds (0.5 to 1 kg) a week, 10 pounds takes about 5 to 10 weeks "
                "and 20 pounds about 10 to 20 weeks, with a quicker drop in the first week from water. " + how)
    amount = float(m.group(2) or m.group(1))
    unit = m.group(3)
    if unit.startswith("k"):
        pounds, weeks = amount * 2.2, (amount, amount * 2)          # 0.5 to 1 kg a week
    else:
        pounds = amount * 14 if unit.startswith("st") else amount
        weeks = (pounds / 2.0, pounds)                              # 1 to 2 pounds a week
    said = m.group(1) + (" to " + m.group(2) if m.group(2) else "") + " " + unit
    text = ("At a safe, steady pace of 1 to 2 pounds (0.5 to 1 kg) a week, losing %s takes %s, often a little faster "
            "in the first week from water weight. " % (said, _span(*weeks)))
    if pounds >= 50:
        return text + how + " For a big goal like this, your doctor can help with a plan and check your progress."
    return text + how


def _yes(text):
    """Open with "Yes," for a yes/no ask ("Can walking help me lose weight?"), else answer straight."""
    def answer(turn, ctx):
        if is_yesno(turn):
            return "Yes: " + text[0].lower() + text[1:]
        return text
    return answer


def _recomp(turn, ctx):
    """Losing fat while building muscle: "Yes," only for "Can I...?"."""
    how = ("eat a small deficit of about 300 to 500 calories, get about 1.6 to 2.2 g of protein per kg of body weight "
           "(0.7 to 1 g per pound), lift three times a week adding weight or reps over time, and sleep 7 to 9 hours. "
           "The scale moves slowly this way, so track your waist and your lifts as well.")
    if is_yesno(turn):
        return "Yes, especially if you're new to lifting or coming back after a break: " + how
    return "Do both at once: " + how


ENTRIES = [
    {"id": "fitness.weight.goal",
     "any": ["pounds", "pound", "lbs", "lb", "kilos", "kilo", "kg", "kgs", "kilograms", "stone", "stones"],
     "also": [["lose", "losing", "drop", "dropping", "shed", "shedding", "get rid of"]],
     "not": _NOT_PEOPLE + ["a day", "per day", "a week", "per week", "lost my", "luggage", "suitcase", "bag",
                           "package", "parcel"],
     "answers": [_goal]},

    {"id": "fitness.weight.how_long",
     "any": ["how long will it take", "how long does it take", "how long would it take", "how long until",
             "how long before", "how fast can i", "how quickly can i", "how quickly will", "how soon",
             "how many weeks", "how many months", "realistic", "when will i see", "when will i start", "see results"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["pounds", "pound", "lbs", "kilos", "kilo", "kg", "stone", "muscle", "abs", "six pack"],
     "answers": [_goal]},

    {"id": "fitness.weight.belly_fat",
     "any": ["belly fat", "stomach fat", "tummy fat", "fat around my", "flat stomach", "flatter stomach",
             "flat belly", "flatter belly", "flat tummy", "flatter tummy", "love handles", "muffin top", "beer belly",
             "abdominal fat", "visceral fat", "lose my belly", "lose my stomach", "lose my gut", "get rid of my belly",
             "get rid of my stomach", "get rid of my gut", "lose belly", "reduce belly", "reduce my belly",
             "smaller waist", "slimmer waist"],
     "not": _NOT_PEOPLE + ["pregnan*", "bloat*", "after birth", "c section"],
     "answers": ["You can't burn fat from one spot, so crunches alone won't flatten your stomach; losing fat overall "
                 "will, and the belly is often the last place it goes. Combine a modest calorie deficit with plenty "
                 "of protein and fiber, cut back on sugary drinks and alcohol, walk daily, strength train two or "
                 "three times a week and sleep 7 to 9 hours. Planks and dead bugs then firm up the muscle "
                 "underneath."]},

    {"id": "fitness.weight.spot_fat",
     "any": ["spot reduc*", "lose fat from", "lose fat in", "lose fat on", "burn fat from", "burn fat in",
             "burn fat on", "target fat", "fat from my", "fat on my", "fat in my", "arm fat", "thigh fat", "face fat",
             "chin fat", "double chin", "back fat", "bingo wings", "chubby cheeks", "thighs slimmer", "slimmer thighs",
             "slimmer arms", "thinner thighs", "thinner arms", "slim my thighs", "slim my arms", "slim my face"],
     "not": _NOT_PEOPLE + ["belly", "stomach", "tummy", "waist", "gut", "love handles", "pregnan*", "cooking",
                           "recipe", "meat", "pan", "skin the"],
     "answers": ["You can't choose where fat comes off: exercising one area builds the muscle there, but the fat on top "
                 "only shrinks as you lose fat overall, in an order set mostly by your genes. A modest calorie deficit, "
                 "plenty of protein, daily walks and two or three full-body strength sessions a week will slim that "
                 "area along with the rest of you."]},

    {"id": "fitness.weight.plateau",
     "any": ["plateau*", "stopped losing", "not losing weight", "not losing any weight", "not losing", "can not lose",
             "have not lost", "haven't lost", "scale is not moving", "scale has not moved", "scale will not budge",
             "scale is stuck", "stuck at the same weight", "weight is not going down", "weight will not go down",
             "same weight", "gaining weight even though", "gained weight even though", "stalled"],
     "also": [WL + ["weight", "scale", "pounds", "kilos", "diet", "dieting", "calories", "fat"]],
     "not": _NOT_PEOPLE + ["bench", "lifts", "strength", "squat", "deadlift", "reps"],
     "answers": ["Plateaus are normal: as you get lighter you burn fewer calories, and small extras creep back in. "
                 "Log everything you eat for a week to spot them, add more daily movement (2,000 to 3,000 extra "
                 "steps is an easy win), keep protein high, lift weights to hold on to muscle, and sleep 7 to 9 "
                 "hours. Judge progress by your two-week average and your waist, since water can hide fat loss for "
                 "a week or two."]},

    {"id": "fitness.weight.calories",
     "any": ["how many calories", "calories should i eat", "calories should i have", "calories a day",
             "calories per day", "calorie goal", "calorie target", "calorie intake", "calorie limit", "daily calories",
             "how much should i eat", "how much food should i eat", "how much do i need to eat"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["burn running", "burn walking", "burn swimming", "burn cycling", "burned running"],
     "answers": ["Aim for about 500 calories a day below what you burn, which loses roughly 1 pound (0.5 kg) a week. "
                 "For many women that lands around 1,500 to 1,800 calories a day and for many men 1,800 to 2,400, "
                 "depending on size and activity; an online TDEE calculator gives your own starting point. Don't go "
                 "below about 1,200 without a doctor, and adjust after two or three weeks based on results."]},

    {"id": "fitness.weight.best_exercise",
     "any": ["best exercise", "best exercises", "best workout", "best workouts", "best type of exercise",
             "best kind of exercise", "best form of exercise", "best way to exercise", "what exercise", "what exercises",
             "which exercise", "which exercises", "what workout", "what workouts", "which workout",
             "what kind of exercise", "what type of exercise", "what sort of exercise", "what kind of workout",
             "what type of workout", "good exercise", "good exercises", "good workout", "good workouts",
             "exercise is best", "exercises are best", "workout is best", "should i do to lose", "exercises to lose",
             "exercise to lose", "workouts to lose", "workout to lose", "exercises for weight loss",
             "workouts for weight loss", "exercise for weight loss"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["belly", "stomach", "tummy", "love handles", "arms", "thighs", "face", "chin",
                           "or weights", "or cardio", "cardio or", "weights or", "versus", "vs", "routine", "plan",
                           "program", "schedule"],
     "answers": ["The best exercise for weight loss is the one you'll keep doing, ideally a mix: cardio such as brisk "
                 "walking, running, cycling, swimming or HIIT burns the most calories per session, and two or three "
                 "strength sessions a week keep your muscle and metabolism up. Food does most of the work on the "
                 "scale, so pair it with a modest calorie deficit."]},

    {"id": "fitness.weight.walking",
     "any": ["walking", "walk", "walks", "steps", "10000 steps", "10 000 steps", "step count"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["run or walk", "walk or run", "running or walking", "walking or running", "versus", "vs",
                           "or swimming", "or cycling", "treadmill or"],
     "answers": [_yes("A brisk 30 to 60-minute walk burns roughly 150 to 300 calories, and because it's easy on your "
                      "joints and appetite you can do it every day. Aim for 8,000 to 10,000 steps, add hills or a "
                      "faster pace as you get fitter, and pair it with a modest calorie deficit, since what you eat "
                      "drives most of the loss.")]},

    {"id": "fitness.weight.running",
     "any": ["run", "running", "runs", "jog", "jogging", "runner"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["run or walk", "walk or run", "running or walking", "walking or running", "versus", "vs",
                           "or swimming", "or cycling", "running out", "run out", "hate running", "hate to run",
                           "hate jogging", "do not like running", "do not like to run", "do not enjoy running",
                           "can not run", "not a runner", "instead of running", "other than running",
                           "besides running", "without running", "no running"],
     "answers": [_yes("Running burns roughly 100 calories per mile (60 per km), more than most exercise, so it's a "
                      "great tool when paired with a modest calorie deficit. Start with run-walk intervals three "
                      "times a week and build slowly, since extra weight adds stress to joints, and watch the bigger "
                      "appetite: a large post-run snack can cancel out a 30-minute run.")]},

    {"id": "fitness.weight.hunger",
     "any": ["always hungry", "hungry all the time", "constantly hungry", "so hungry", "feel hungry", "feeling hungry",
             "get hungry", "getting hungry", "starving", "craving*", "snacking", "snack at night", "late night snack*",
             "stop snacking", "feel full", "stay full", "keep me full", "keep full", "feel fuller", "stay fuller",
             "appetite", "overeat*", "binge*", "emotional eating", "stress eating", "eat less"],
     "also": [WL + ["diet", "calories", "calorie"]],
     "not": _NOT_PEOPLE + ["pregnan*", "nausea", "no appetite", "lost my appetite", "loss of appetite",
                           "eating disorder*", "anorexi*", "bulimi*"],
     "answers": ["Build every meal around protein and fiber, which keep you full longest: eggs, Greek yogurt, "
                 "chicken, fish, beans, lentils, vegetables and oats. Drink a glass of water before meals, eat "
                 "slowly, keep the deficit modest (300 to 500 calories, not a crash diet) and sleep 7 to 9 hours, "
                 "since short sleep ramps up hunger. Keeping tempting snacks out of sight really helps too."]},

    {"id": "fitness.weight.diet",
     "any": ["what should i eat", "what to eat", "what can i eat", "what foods", "which foods", "foods to eat",
             "foods should i", "foods that help", "best foods", "good foods", "best diet", "good diet", "what diet",
             "which diet", "diet plan", "meal plan", "meal ideas", "healthy meals", "eat healthier", "eating habits",
             "change my diet", "my diet", "breakfast", "lunch", "dinner", "snacks", "recipes"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["hungry", "craving*", "intermittent", "fasting", "keto", "muscle", "build muscle",
                           "gain muscle", "before a workout", "after a workout", "before running", "after running",
                           "diabet*", "pregnan*"],
     "answers": ["Fill half your plate with vegetables, a quarter with lean protein like chicken, fish, eggs, tofu or "
                 "beans, and a quarter with whole grains or potatoes, and cook at home more often. Swap sugary drinks "
                 "for water, cut back on alcohol and ultra-processed snacks, and keep portions in check; a daily "
                 "deficit of 300 to 500 calories loses about a pound a week without leaving you starving."]},

    {"id": "fitness.weight.recomp",
     "any": ["at the same time", "both", "and build muscle", "and gain muscle", "and get stronger", "and tone",
             "and tone up", "get toned", "and get toned", "tone up", "toned up", "toning", "get fit and",
             "and get fit", "while building muscle", "while gaining muscle", "without losing muscle", "keep my muscle",
             "keep muscle", "recomp*", "body recomposition", "build muscle and lose", "gain muscle and lose",
             "tone up and lose", "build muscle while", "gain muscle while", "lean muscle"],
     "also": [WL],
     "not": _NOT_PEOPLE,
     "answers": [_recomp]},

    {"id": "fitness.weight.fast",
     "any": ["fast", "quickly", "quick", "in a month", "in two weeks", "in 2 weeks", "in a week", "in one week",
             "before my wedding", "before the wedding", "before summer", "before my vacation", "before vacation",
             "before my holiday", "by summer", "asap", "as soon as possible", "crash diet*", "rapid"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["how fast can i", "how quickly can i", "how quickly will", "fast food", "breakfast",
                           "fasting", "pounds", "lbs", "kilos", "kg", "stone", "metabolism"],
     "answers": ["Losing 1 to 2 pounds (0.5 to 1 kg) a week is the fastest pace that lasts: crash diets mostly strip "
                 "water and muscle, and the weight comes back. To get there, cut sugary drinks, alcohol and snacks, "
                 "eat protein and vegetables at every meal, walk 10,000 steps a day and lift weights three times a "
                 "week. Expect a quicker drop in the first week from water weight."]},

    {"id": "fitness.weight.fasting",
     "any": ["intermittent fasting", "intermittent fast", "16 8", "fasting", "fast for 16", "skip breakfast",
             "skipping breakfast", "skipping meals", "skip meals", "omad", "one meal a day", "eating window"],
     "also": [WL + ["weight", "fat"]],
     "not": _NOT_PEOPLE + ["ramadan", "religious", "blood test", "before surgery", "pregnan*", "diabet*"],
     "answers": ["It can work if it helps you eat less overall: the popular 16:8 method means eating within an "
                 "8-hour window, like noon to 8 pm. Studies find it works about as well as ordinary calorie cutting, "
                 "not better, so choose it only if it suits your routine, keep meals rich in protein and "
                 "vegetables, and skip it if you're pregnant, diabetic or have had an eating disorder."]},

    {"id": "fitness.weight.cardio_amount",
     "any": ["how much cardio", "how much exercise", "how many minutes", "how often should i", "how many days",
             "how many times a week", "how many workouts", "how long should i", "how much should i work out",
             "how much should i exercise", "how much do i need to exercise", "how much walking", "how much running"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["eat", "calories", "weigh myself", "weigh in", "pounds", "lbs", "kilos", "kg", "stone",
                           "fast", "fasting", "sleep", "water"],
     "answers": ["For weight loss, aim for about 150 to 300 minutes of moderate cardio a week, like 30 to 45 minutes "
                 "of brisk walking, cycling or swimming on most days, plus two strength sessions to keep your "
                 "muscle. Exercise burns fewer calories than most people expect, so the deficit from what you eat "
                 "does most of the work; activity mainly helps you keep the weight off."]},

    {"id": "fitness.weight.motivation",
     "any": ["motivat*", "unmotivated", "stick to", "stick with", "keep going", "give up", "giving up", "gave up",
             "discouraged", "frustrated", "keep it up", "stay on track", "stay consistent", "fall off", "fell off"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["plateau*", "stopped losing", "not losing"],
     "answers": ["Set small goals you control, like walking 30 minutes a day or cooking dinner five nights a week, "
                 "rather than only a number on the scale. Weigh in once a week, take progress photos and measure "
                 "your waist, since the scale lags behind, and find a buddy or group to check in with. Plan for slip "
                 "ups: one bad day doesn't undo a good week, so just get back on track at the next meal."]},

    {"id": "fitness.weight.metabolism",
     "any": ["metabolism", "metabolic rate"],
     "also": [["boost", "speed up", "increase", "faster", "slow", "slower", "raise", "improve", "rev up", "fix",
               "kickstart", "kick start", "ruined", "damage*"]],
     "not": _NOT_PEOPLE + ["what is metabolism", "cell*", "biology", "photosynthesis", "plant*", "class", "homework"],
     "answers": ["Muscle is the biggest lever you control: two or three strength sessions a week raise the calories "
                 "you burn at rest. Eating enough protein (it takes more energy to digest), moving more through the "
                 "day with walks and standing breaks, and sleeping 7 to 9 hours help too, while green tea, chili and "
                 "fat-burning pills make very little difference."]},

    {"id": "fitness.weight.routine",
     "any": ["routine", "workout plan", "exercise plan", "training plan", "fitness plan", "program", "programme",
             "schedule", "weekly plan", "plan for the week", "weekly exercise plan", "weekly workout plan",
             "weekly routine", "exercise routine", "workout routine", "exercise schedule", "workout schedule",
             "exercise program", "workout program"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["meal plan", "diet plan", "eating plan", "food", "eat", "eating", "sleep", "skincare",
                           "morning routine", "bedtime routine"],
     "answers": ["A simple week: three days of 30 to 45 minutes of cardio you enjoy, like brisk walking, cycling, "
                 "swimming or the elliptical, and two or three days of full-body strength work such as squats, "
                 "push-ups, rows, lunges, glute bridges and planks, 2 or 3 sets of 10 to 15. Walk on the other days, "
                 "and pair it with a modest calorie deficit, since food drives most of the loss."]},

    {"id": "fitness.weight.carbs",
     "any": ["carbs", "carb", "carbohydrate*", "bread", "pasta", "rice", "potatoes", "low carb", "keto", "sugar",
             "sweets", "dessert*"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["diabet*", "pregnan*", "recipe", "recipes", "cook", "cooking", "bake", "baking"],
     "answers": ["Carbs don't make you gain weight on their own; total calories do. Favor fiber-rich ones like oats, "
                 "whole grains, beans, potatoes, fruit and vegetables, keep portions to about a quarter of your plate, "
                 "and cut back on refined carbs, sweets and sugary drinks, which are easy to overeat. Low-carb diets "
                 "like keto work for some people mainly because they cut calories."]},

    {"id": "fitness.weight.count_calories",
     "any": ["count calories", "counting calories", "calorie counting", "count my calories", "track calories",
             "tracking calories", "track my calories", "log my food", "logging my food", "track my food",
             "tracking my food", "food diary", "food journal", "count macros", "counting macros", "track macros",
             "tracking macros", "calorie tracking", "calorie counter"],
     "also": [WL + ["weight", "diet", "fat"]],
     "not": _NOT_PEOPLE + ["app", "apps"],
     "answers": ["It helps many people: logging everything for even two or three weeks in an app like MyFitnessPal or "
                 "Lose It! shows where extra calories hide, like drinks, cooking oil and snacks. If tracking every "
                 "bite feels stressful, use simpler habits instead, like protein and vegetables at each meal, smaller "
                 "plates and no sugary drinks, and check a weekly weigh-in."]},

    {"id": "fitness.weight.no_running",
     "any": ["hate running", "hate to run", "hate jogging", "do not like running", "do not like to run",
             "do not enjoy running", "can not run", "not a runner", "instead of running", "other than running",
             "besides running", "without running", "no running", "alternative to running", "alternatives to running"],
     "also": [WL],
     "not": _NOT_PEOPLE,
     "answers": ["You don't need to run: brisk walking, cycling, swimming, rowing, dance classes and hiking all burn "
                 "plenty of calories, and two or three strength sessions a week keep your metabolism up. Pick whatever "
                 "you enjoy enough to do three to five times a week, and let a modest calorie deficit do most of the "
                 "work."]},

    {"id": "fitness.weight.weigh_in",
     "any": ["weigh myself", "weigh in", "weigh ins", "weighing myself", "step on the scale", "use the scale",
             "get on the scale", "scale every day", "daily weigh*", "weekly weigh*"],
     "not": _NOT_PEOPLE + ["luggage", "suitcase", "bag", "package", "parcel", "ingredients", "flour", "baking",
                           "boxing", "wrestling", "fight"],
     "answers": ["Once a week, at the same time, is plenty: first thing in the morning after the bathroom and before "
                 "eating. Weighing daily works too if you watch the weekly average, since water alone can swing your "
                 "weight by 1 to 2 kg (2 to 4 pounds) from one day to the next, and your waist measurement and how "
                 "your clothes fit tell you as much as the scale."]},

    {"id": "fitness.weight.apps",
     "any": ["app", "apps", "application", "tracker app*", "calorie app*"],
     "also": [WL + ["calorie*", "food diary", "food tracking", "track my food", "count calories"]],
     "not": _NOT_PEOPLE + ["dating", "budget", "bank", "money", "pet"],
     "answers": ["MyFitnessPal and Lose It! are the most popular for logging food and calories with a barcode scanner, "
                 "Noom adds coaching on habits, and Cronometer tracks nutrients in detail. Pair one with the step "
                 "counter on your phone or watch, like Apple Health, Google Fit or Fitbit, and most have free "
                 "versions that are plenty to start with."]},

    {"id": "fitness.weight.gym",
     "any": ["join a gym", "gym membership", "need a gym", "need to join a gym", "need to go to the gym", "sign up for a gym",
             "worth joining a gym", "go to a gym", "have to go to the gym"],
     "also": [WL],
     "not": _NOT_PEOPLE + ["which gym", "best gym", "cheap gym", "near me", "cancel"],
     "answers": ["You don't need one: walking, home workouts and a modest calorie deficit are enough to lose weight. A "
                 "gym helps if you'll actually go, since it adds equipment, classes and a routine, so pick one close to "
                 "home or work, try a free trial or day pass first, and book a session with a trainer to learn a plan."]},
]
