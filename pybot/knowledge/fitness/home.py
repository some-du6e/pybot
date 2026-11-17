"""Home workouts: full-body circuits without equipment, home cardio, family workouts with kids,
workout videos, short workouts for busy days, staying fit while traveling and in cold or hot weather."""

from ._shared import EXERCISE, PAIN


def _weather(turn, ctx):
    if turn.wordset & {"hot", "heat", "summer", "heatwave", "humid", "humidity"}:
        return ("Exercise early in the morning or after sunset when it's coolest, drink water before, during and "
                "after, and wear light, loose, sweat-wicking clothes and sunscreen. Swap some sessions for "
                "swimming or an air-conditioned gym or home workout, and ease off or stop if you feel dizzy, "
                "nauseous or stop sweating.")
    return ("Move the worst days indoors: a home circuit or YouTube class, the gym or a pool, indoor climbing or a "
            "dance class. When you go out, dress in layers with a sweat-wicking base, a warm mid-layer and a "
            "wind-proof shell, warm up inside first, and cover your hands and ears. Skating, skiing and snowy "
            "hikes are great winter workouts too.")

_HOME = ["at home", "home", "house", "apartment", "indoors", "indoor", "inside", "living room",
         "bedroom", "garage", "small space", "no equipment", "without equipment", "hotel room"]

# Asks that belong to a more specific entry than a general home circuit.
_NOT_CIRCUIT = ["cardio", "video", "videos", "youtube", "app", "apps", "kids", "children", "family", "families",
                "yoga", "pilates", "stretch", "stretches", "stretching", "massage", "scan", "lotion", "wash",
                "what equipment", "which equipment", "equipment do i need", "equipment should i", "piece of equipment",
                "equipment to buy", "equipment to get", "home gym", "buy", "difference", "vs", "versus",
                "how often", "how many days", "how many times", "how long", "arms", "arm", "biceps", "triceps",
                "shoulders", "legs", "thighs", "glutes", "butt", "abs", "core", "stomach", "belly", "chest",
                "back muscles", "upper body", "lower body", "dumbbell", "dumbbells", "kettlebell", "kettlebells",
                "resistance band*", "barbell", "barbells"]

ENTRIES = [
    {"id": "fitness.home.full_body",
     "any": ["full body", "whole body", "total body", "home workout", "home workouts", "home exercise*",
             "workout at home", "workouts at home", "work out at home", "working out at home", "exercise at home",
             "exercises at home", "exercising at home", "train at home", "training at home", "bodyweight",
             "body weight exercise*", "body weight workout*", "no equipment", "without equipment",
             "without any equipment", "without a gym", "no gym", "without going to the gym",
             "without much equipment", "without a lot of equipment", "minimal equipment", "little equipment",
             "little or no equipment", "not much equipment", "not a lot of equipment", "no weights",
             "without weights"],
     "also": [EXERCISE + ["routine", "routines", "circuit", "moves", "ideas", "plan"]],
     "not": _NOT_CIRCUIT + PAIN,
     "answers": ["Here's a simple full-body circuit with no equipment: 15 squats, 10 push-ups (on your knees if "
                 "needed), 10 lunges per leg, 15 glute bridges, 20 mountain climbers, 5 burpees and a 30-second "
                 "plank. Rest a minute and repeat it 3 times, about 20 to 25 minutes in all, three days a week. "
                 "When it gets easy, add reps, slow each rep down or hold a pair of dumbbells."]},

    {"id": "fitness.home.cardio",
     "any": ["cardio", "aerobic exercise*", "aerobic workout*", "get my heart rate up", "get your heart rate up",
             "heart pumping", "break a sweat", "get sweaty"],
     "also": [_HOME],
     "not": ["video", "videos", "youtube", "app", "apps", "machine", "machines", "treadmill", "treadmills",
             "exercise bike", "stationary bike", "spin bike", "elliptical", "rower", "rowing machine", "buy",
             "weights", "kids", "children", "family"] + PAIN,
     "answers": ["You can get a great cardio session at home with no equipment: jumping jacks, high knees, butt "
                 "kicks, burpees, mountain climbers, skater hops and squat jumps. Do each one for 30 to 40 seconds "
                 "with 20 seconds of rest, and go through the list 3 or 4 times for a 15 to 20 minute workout. "
                 "Jumping rope, dancing to a few fast songs and climbing the stairs count too."]},

    {"id": "fitness.home.family",
     "any": ["family", "families", "kids", "children", "my son", "my sons", "my daughter", "my daughters",
             "the kids", "my kid", "with my kid", "grandkids", "grandchildren", "toddler", "toddlers"],
     "also": [["workout", "workouts", "work out", "working out", "exercise", "exercises", "exercising", "fitness",
               "get active", "be active", "stay active", "more active", "keep active", "get moving",
               "physical activity", "physical activities", "keep fit", "stay fit"]],
     "not": ["how much exercise", "how much physical", "how much activity", "how many minutes", "how many hours",
             "how long should", "how much time", "pregnant", "pregnancy", "postpartum", "after giving birth",
             "after having", "while my kids", "while the kids", "while my son", "while my daughter", "nap",
             "naps", "napping", "babysit", "no time", "find time", "time to work out", "time to exercise",
             "time for", "busy", "family history", "family doctor", "dog", "dogs", "puppy", "cat", "cats", "brain",
             "breathing", "speech", "math", "maths", "homework", "reading", "writing", "spelling", "memory",
             "mindfulness", "eyes", "fine motor", "occupational"] + PAIN,
     "answers": ["Turn it into a game so the kids stay keen: animal walks (bear crawls, frog jumps and crab walks), "
                 "a living-room obstacle course, freeze dance, relay races, and 'Simon says' with squats, lunges, "
                 "jumping jacks and planks. Keep it to 15 to 20 minutes, let each child pick a move, and join in "
                 "yourself. Cosmic Kids Yoga and GoNoodle on YouTube are made for primary-school kids."]},

    {"id": "fitness.home.kids_how_much",
     "any": ["how much exercise", "how much physical activity", "how much activity", "how many minutes",
             "how many hours", "how much time", "how long should", "how active"],
     "also": [["kids", "kid", "children", "child", "my son", "my daughter", "teen", "teens", "teenager",
               "teenagers", "toddler", "toddlers", "preschooler", "preschoolers", "year old", "year olds"],
              ["exercise", "exercising", "physical activity", "active", "activity", "play outside", "playing outside",
               "sport", "sports", "workout", "work out"]],
     "not": ["screen", "screens", "tv", "video games", "homework", "sleep", "dog", "dogs", "puppy"],
     "answers": ["Children and teens aged 6 to 17 need at least 60 minutes of moderate to vigorous activity every "
                 "day, such as biking, running games, swimming or sports, with muscle- and bone-strengthening play "
                 "like climbing, jumping and tug-of-war on at least 3 of those days. Under-5s should be active "
                 "throughout the day, about 3 hours in total, and it can all come in short bursts."]},

    {"id": "fitness.home.videos",
     "any": ["video", "videos", "youtube", "youtuber", "youtubers", "online workout*", "online fitness",
             "online class", "online classes", "virtual class*", "virtual workout*", "streaming", "follow along",
             "channel", "channels", "dvd", "dvds", "on demand"],
     "also": [["workout", "workouts", "work out", "working out", "exercise", "exercises", "exercising", "fitness",
               "training", "cardio", "hiit", "strength", "dance workout*", "in shape", "get fit", "toning"]],
     "not": ["yoga", "pilates", "video game*", "gaming", "edit", "editing", "camera", "record", "recording",
             "film", "filming", "make videos", "making videos", "upload*", "my channel", "my own channel",
             "start a channel", "starting a channel", "grow my", "subscribers", "views", "tv channel*",
             "cable", "instructor", "certification", "certified", "become a", "course"] + PAIN,
     "answers": ["YouTube has great free options: Fitness Blender and MadFit have workouts of every length and "
                 "level, Joe Wicks (The Body Coach) does short, upbeat HIIT for beginners, and Caroline Girvan is "
                 "excellent for dumbbell strength. For a structured plan, the free Nike Training Club app has guided "
                 "video programs, and Peloton and Apple Fitness+ stream paid classes to your phone or TV."]},

    {"id": "fitness.home.quick",
     "any": ["quick workout*", "quick exercise*", "short workout*", "fast workout*", "busy schedule", "busy life",
             "busy job", "busy week", "busy mom", "busy dad", "busy parent", "busy student", "i am busy",
             "i am so busy", "i am very busy", "too busy", "no time", "not much time", "little time",
             "short on time", "do not have time", "do not have much time", "do not have a lot of time",
             "find time", "make time", "time crunch", "fit in a workout", "fit in workouts", "fit in exercise",
             "fit exercise in", "fit workouts in", "squeeze in", "lunch break", "5 minute*", "7 minute*", "10 minute*", "15 minute*",
             "20 minute*", "minutes a day", "while the kids nap", "while my kids nap", "while the baby naps",
             "30 minute workout*", "in 10 minutes", "in 15 minutes", "in 20 minutes", "in 30 minutes",
             "workout i can do in"],
     "also": [["workout", "workouts", "work out", "working out", "exercise", "exercises", "exercising", "fitness",
               "gym", "in shape", "get fit", "stay fit", "keep fit", "stay active"]],
     "not": ["motivated", "motivation", "plank", "planks", "yoga", "stretch", "stretches", "stretching", "run",
             "running", "walk", "walks", "rest between", "between sets", "warm up", "cool down", "eat", "eating",
             "meal", "meals", "before bed", "sleep", "cook", "cooking", "commute"] + PAIN,
     "answers": ["Short workouts work if you push the pace. Try the 7-minute workout: 30 seconds each of jumping "
                 "jacks, wall sit, push-ups, crunches, step-ups, squats, chair dips, plank, high knees, lunges, "
                 "push-ups with rotation and side plank, with 10 seconds of rest between. Do it once or twice "
                 "through, add a brisk 10-minute walk after meals, and you'll reach the weekly 150 minutes "
                 "without a gym."]},

    {"id": "fitness.home.weather",
     "any": ["winter", "cold weather", "cold outside", "too cold", "freezing", "snow", "snowy", "rainy", "rain",
             "bad weather", "dark evenings", "too hot", "so hot", "really hot", "very hot", "hot outside", "hot days",
             "hot weather", "heat", "heatwave", "summer heat", "humid", "this summer", "in the summer"],
     "also": [["stay active", "keep active", "exercise", "exercising", "workout", "workouts", "work out",
               "working out", "fitness", "stay fit", "keep fit", "in shape", "active"]],
     "not": ["dog", "dogs", "puppy", "cat", "cats", "kids", "children", "baby", "car", "plants", "garden",
             "clothes to buy", "what should i wear", "what to wear", "jacket", "coat", "shoes", "cardio",
             "run", "running", "bike", "cycling", "commute"] + PAIN,
     "answers": [_weather]},

    {"id": "fitness.home.travel",
     "any": ["traveling", "travelling", "travel", "trip", "trips", "vacation", "vacations", "on holiday",
             "hotel", "hotels", "business trip", "on the road"],
     "also": [["workout", "workouts", "work out", "working out", "exercise", "exercises", "exercising", "fitness",
               "stay fit", "keep fit", "stay in shape", "stay active", "keep active", "fitness routine",
               "exercise routine", "workout routine"]],
     "not": ["insurance", "pack for", "packing list", "luggage", "suitcase", "fitness class", "retreat",
             "resort", "cruise", "sightseeing", "itinerary", "book", "booking", "flight", "flights", "kids",
             "children", "family"] + PAIN,
     "answers": ["Pack a resistance band and a jump rope, which weigh almost nothing, and do a 20-minute circuit "
                 "in your room: squats, push-ups, lunges, band rows, glute bridges and planks, 3 rounds. Explore "
                 "on foot or by rental bike, take the stairs, and use the hotel gym or a free YouTube workout when "
                 "you can. Even three short sessions a week keeps your fitness from slipping."]},

    {"id": "fitness.home.work_from_home",
     "any": ["working from home", "work from home", "wfh", "remote work", "work remotely", "working remotely",
             "home office", "sitting all day", "sit all day", "desk all day", "at a desk all day", "desk job"],
     "also": [["stay active", "staying active", "be more active", "get more active", "keep active", "move more",
               "moving more", "get moving", "exercise", "exercising", "workout", "workouts", "work out", "fit",
               "in shape", "steps", "activity"]],
     "not": ["stretch*", "back pain", "neck pain", "posture", "job", "jobs", "hire", "hiring", "salary", "employer",
             "productive", "productivity", "focus", "kid", "kids", "dog", "dogs", "eat", "eating", "snack*"],
     "answers": ["Build movement into your day: a 10-minute walk before you start and another at lunch, standing or "
                 "pacing on calls, and a reminder every 30 to 60 minutes to get up for squats, stairs or a glass of "
                 "water. A standing desk or a cheap under-desk pedal helps, and a short workout at the time you used to "
                 "commute makes an easy habit."]},
]
