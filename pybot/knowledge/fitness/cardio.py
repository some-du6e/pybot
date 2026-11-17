"""Cardio: good cardio workouts, low-impact options for sore joints or older adults, HIIT
sessions, the benefits of swimming, cycling, walking and strength training, and types of fitness
classes. Home cardio without equipment is in home.py; running has its own task."""

from ._shared import PAIN, is_yesno


def _benefits(yes_text, text):
    def answer(turn, ctx):
        return ("Yes! " + yes_text) if is_yesno(turn) else text
    return answer


_BENEFIT = ["benefit", "benefits", "good for", "good exercise", "good workout", "a good way", "worth it",
            "why should i", "healthy", "healthier", "help me", "helps", "is it good", "effective"]

ENTRIES = [
    {"id": "fitness.cardio.general",
     "any": ["cardio", "cardiovascular", "aerobic"],
     "also": [["cardio", "exercise", "exercises", "workout", "workouts", "work out", "working out", "activity",
               "activities", "fitness", "in shape", "get fit", "training", "routine"]],
     "not": ["system", "disease", "diseases", "heart attack", "respiration", "bacteria", "anaerobic", "kids",
             "children", "home", "at home", "house", "apartment", "indoors", "indoor", "living room", "bedroom",
             "machine", "machines", "treadmill", "elliptical", "bike", "weights", "weight training",
             "strength training", "lifting", "class", "classes", "pregnant", "pregnancy", "depression", "anxiety",
             "mental", "mood", "blood pressure", "diabetes", "heart disease", "cholesterol"] + PAIN,
     "answers": ["Brisk walking, running, cycling, swimming, rowing and dancing are all great cardio, and swimming "
                 "and cycling are the easiest on your joints. Aim for 150 minutes a week, like 30 minutes five days "
                 "a week, at a pace where you can talk but not sing. To build fitness faster, add intervals once a "
                 "week: 1 minute hard, 2 minutes easy, repeated 6 to 8 times."]},

    {"id": "fitness.cardio.low_impact",
     "any": ["low impact", "low intensity", "joint friendly", "easy on the joints", "easy on my joints",
             "easy on my knees", "gentle exercise*", "gentle workout*", "bad knee", "bad knees", "knee problems",
             "joint problems", "bad joints", "overweight", "older adult*", "seniors", "senior", "elderly",
             "over 50", "over 60", "over 65", "over 70", "in my 50s", "in my 60s", "in my 70s", "retired",
             "retirement"],
     "also": [["exercise", "exercises", "exercising", "workout", "workouts", "work out", "working out", "cardio",
               "fitness", "physical activity", "stay active", "keep active", "get active", "in shape", "get fit",
               "stay fit"]],
     "not": ["dog", "dogs", "cat", "cats", "puppy", "gift", "gifts", "discount", "insurance", "savings",
             "pension", "plan for retirement"],
     "answers": ["Swimming and water aerobics are the gentlest options, since the water supports your weight. "
                 "Cycling or a stationary bike, the elliptical, rowing, brisk walking and tai chi also raise your "
                 "heart rate without pounding your joints. Two or three days a week of light strength work, like "
                 "chair squats, wall push-ups and resistance bands, keeps your muscles and balance strong too."]},

    {"id": "fitness.cardio.hiit",
     "any": ["hiit", "high intensity interval*", "interval training", "interval workout*", "tabata",
             "hiit workout*", "hiit routine*", "hiit session*", "hiit class*", "beginner hiit"],
     "not": ["treadmill", "treadmills", "exercise bike*", "stationary bike*", "spin bike*", "rowing machine*",
             "rower", "elliptical", "peloton"],
     "also": [["workout", "workouts", "routine", "beginner", "beginners", "start", "good", "how often", "how long",
               "ideas", "examples", "exercises", "session", "sessions", "at home", "try"]],
     "answers": ["A simple beginner HIIT session: 30 seconds hard, 30 seconds easy, for 10 to 20 minutes. Pick 4 or "
                 "5 moves like jumping jacks, squats, mountain climbers, high knees and burpees, and cycle through "
                 "them after a 5-minute warm-up. Two or three sessions a week is plenty, with easier days in "
                 "between, because HIIT is hard on the body."]},

    {"id": "fitness.cardio.fun",
     "any": ["fun", "fun way", "fun ways", "more fun", "enjoyable", "enjoy", "boring", "bored", "get bored",
             "hate the gym", "hate going to the gym", "do not like the gym", "not a gym person", "hate running",
             "do not like running", "hate exercise", "hate exercising", "something different", "mix it up",
             "switch it up", "new ways"],
     "also": [["exercise", "exercising", "workout", "workouts", "work out", "working out", "fitness", "active",
               "get fit", "stay fit", "in shape", "cardio"]],
     "not": ["kids", "children", "family", "my son", "my daughter", "dog", "dogs", "puppy", "music", "playlist",
             "podcast*", "while i", "class at school", "motivated", "motivation", "vacation", "trip", "holiday",
             "travel", "visit", "visiting", "date", "party", "birthday", "weekend", "city", "town", "rainy day",
             "snow day", "summer", "winter"] + PAIN,
     "answers": ["Pick something that feels like play: a dance or Zumba class, a team sport like soccer or "
                 "volleyball, hiking, swimming, cycling with friends, indoor rock climbing, martial arts, or active "
                 "video games like Ring Fit Adventure or Beat Saber. Rotating two or three keeps it fresh, and doing "
                 "it with a friend or a class makes it social."]},

    {"id": "fitness.cardio.endurance",
     "any": ["endurance", "stamina", "get tired quickly", "get winded", "tire easily", "out of breath quickly"],
     "also": [["improve", "improving", "build", "building", "increase", "increasing", "boost", "better", "more",
               "low", "poor", "exercise", "exercises", "workout", "workouts", "cardio", "fitness"]],
     "not": ["mental", "focus", "study", "studying", "work day", "at work", "job", "sex", "sexual", "bed",
             "pregnan*", "sick", "illness", "covid", "dog", "dogs", "phone", "battery", "car"] + PAIN,
     "answers": ["Build it gradually: do 3 to 5 cardio sessions a week, most at an easy pace where you can still "
                 "talk, and make one of them 5 to 10 minutes longer each week. Add one interval session, like 6 to "
                 "8 rounds of 1 minute hard and 2 minutes easy, and two days of strength work. Most people notice "
                 "much better stamina within 4 to 6 weeks."]},

    {"id": "fitness.cardio.swimming",
     "any": ["swimming", "swim", "swims", "laps"],
     "also": [_BENEFIT + ["exercise", "workout", "workouts", "fitness", "in shape"]],
     "not": ["learn to swim", "learning to swim", "lessons", "teach", "kids", "children", "my son",
             "my daughter", "baby", "dog", "dogs", "pool party", "swimsuit", "swimwear", "goggles", "ear",
             "ears", "pool cleaning", "chlorine", "after eating", "cramp", "near me", "pool near"] + PAIN,
     "answers": [_benefits(
         "Swimming is one of the best all-round exercises: it works your arms, legs, back and core at once, builds "
         "heart and lung fitness, and the water takes almost all the strain off your joints. An hour of steady "
         "laps burns about 400 to 600 calories. Start with 20 to 30 minutes, resting at the wall as needed.",
         "Swimming works your arms, legs, back and core at once and builds heart and lung fitness, while the water "
         "takes almost all the strain off your joints, so it suits nearly any age or weight. An hour of steady laps "
         "burns about 400 to 600 calories. Start with 20 to 30 minutes, mixing strokes and resting at the wall as "
         "needed.")]},

    {"id": "fitness.cardio.cycling",
     "any": ["cycling", "biking", "bike ride*", "riding a bike", "ride a bike", "riding my bike", "spin class*",
             "spinning class*"],
     "also": [_BENEFIT + ["exercise", "workout", "workouts", "fitness", "in shape", "cardio"]],
     "not": ["learn to ride", "learning to ride", "kids", "children", "my son", "my daughter", "commute",
             "commuting", "to work", "helmet", "lock", "stolen", "flat tire", "flat tyre", "repair", "chain",
             "motorbike", "motorcycle", "buy", "which bike", "what bike", "trip", "tour", "route", "routes",
             "trail", "trails"] + PAIN,
     "answers": [_benefits(
         "Cycling builds heart and lung fitness and strong legs and glutes while staying easy on your knees and "
         "hips. A moderate 30-minute ride burns about 200 to 300 calories, and it's easy to fit in by riding to "
         "work or the shops. Indoors, a spin class or stationary bike gives the same benefits in any weather.",
         "Cycling builds heart and lung fitness and strong legs and glutes while staying easy on your knees and "
         "hips, which makes it great for beginners and people with sore joints. A moderate 30-minute ride burns "
         "about 200 to 300 calories, and a spin class or stationary bike gives the same benefits indoors.")]},

    {"id": "fitness.cardio.walking",
     "any": ["walking", "walk", "walks", "brisk walk*", "power walking"],
     "also": [["good exercise", "enough exercise", "good workout", "a good way", "benefits", "benefit",
               "count as exercise", "is walking", "for exercise", "for fitness", "to get fit", "in shape",
               "how many steps", "10000 steps", "10 000 steps", "steps a day"]],
     "not": ["lose weight", "losing weight", "weight loss", "lose fat", "burn fat", "fat loss", "slim down",
             "dog", "dogs", "puppy", "walk my", "walking my", "baby", "toddler", "learn to walk", "walking boots",
             "shoes", "tour", "tours", "city", "trail", "trails", "hike", "hiking", "sleepwalk*"] + PAIN,
     "answers": [_benefits(
         "Brisk walking counts as moderate exercise: 30 minutes five days a week meets the 150-minute weekly "
         "guideline and lowers your risk of heart disease, diabetes and depression. Walk fast enough that you can "
         "talk but not sing, about 100 steps a minute. Around 7,000 to 10,000 steps a day is a good target.",
         "Brisk walking is one of the easiest ways to get fit: 30 minutes five days a week meets the 150-minute "
         "weekly guideline and lowers your risk of heart disease, diabetes and depression. Walk fast enough that "
         "you can talk but not sing, about 100 steps a minute, and aim for 7,000 to 10,000 steps a day.")]},

    {"id": "fitness.cardio.strength_benefits",
     "any": ["strength training", "lifting weights", "lift weights", "weight training", "weightlifting",
             "weight lifting", "resistance training"],
     "also": [_BENEFIT + ["important", "should i", "do i need", "women", "older", "bulky", "bulk"]],
     "not": ["beginner", "beginners", "start", "starting", "new to", "routine", "plan", "program", "cardio",
             "how often", "how many", "warm up", "warmup", "warming up", "warm ups"] + PAIN,
     "answers": [_benefits(
         "Strength training builds muscle and bone density, raises the calories you burn at rest, improves "
         "balance and posture, and makes everyday jobs like carrying shopping easier. Two sessions a week covering "
         "your legs, back, chest, shoulders and core is enough to see real gains, and it won't make you bulky "
         "without years of heavy, targeted training.",
         "Strength training builds muscle and bone density, raises the calories you burn at rest, improves "
         "balance and posture, and protects your joints as you age. Two sessions a week that work your legs, "
         "back, chest, shoulders and core is enough to see real gains in a couple of months, and it won't make "
         "you bulky without years of heavy, targeted training.")]},

    {"id": "fitness.cardio.classes",
     "any": ["class", "classes"],
     "also": [["fitness", "exercise class", "exercise classes", "workout class", "workout classes", "gym classes",
               "group fitness", "group exercise", "group workout*", "aerobics", "spin", "zumba", "barre",
               "boot camp", "bootcamp", "crossfit"]],
     "not": ["gym class", "pe class", "physical education", "yoga", "pilates", "school", "college", "university", "cooking", "art", "dance class",
             "swimming", "swim", "nervous", "anxious", "intimidat*", "scared", "near me", "nearby",
             "online class", "online classes", "first class", "business class", "economy", "class trip",
             "class schedule", "kids", "children", "teacher", "teaching", "instructor", "become a"],
     "answers": ["Most gyms run yoga and Pilates for flexibility and core strength, spin (indoor cycling) and HIIT "
                 "or boot camp for cardio, Zumba and dance for fun cardio, barre for toning, and strength or "
                 "BodyPump classes with weights. If you're new, a beginner yoga, Pilates or low-impact class is an "
                 "easy start; try a few and keep the one you look forward to."]},

    {"id": "fitness.cardio.stress",
     "any": ["stress", "stressed", "stressful", "anxiety", "anxious", "low mood", "my mood", "mood", "depressed",
             "depression", "mental health", "clear my head", "unwind", "overwhelmed", "burnout", "burned out"],
     "also": [["exercise", "exercises", "exercising", "workout", "workouts", "work out", "working out", "physical activity",
               "kind of activity", "fitness", "gym", "sport", "sports", "move more"],
              ["help", "helps", "good for", "best", "reduce", "relieve", "ease", "calm", "beat", "fight", "deal with",
               "cope", "manage", "kind of", "type of", "sort of", "what exercise", "which exercise", "does exercise",
               "can exercise", "improve"]],
     "not": ["yoga", "pilates", "tai chi", "meditat*", "breathing", "gym anxiety", "nervous about the gym", "intimidat*",
             "self conscious", "before a game", "before the game", "before a race", "kid", "kids", "child", "children",
             "dog", "dogs", "work stress", "at work", "my job", "exam*", "test"] + PAIN,
     "answers": ["Almost any movement helps, but the best stress-busters are rhythmic cardio you enjoy, like a brisk 20 "
                 "to 30-minute walk, a run, a bike ride or a swim, which lowers stress hormones and lifts your mood "
                 "within minutes. Yoga and tai chi add slow breathing that calms your nervous system, and exercising "
                 "outdoors, in daylight or with a friend, boosts the effect."]},
]
