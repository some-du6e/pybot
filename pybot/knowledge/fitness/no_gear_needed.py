"""Whether an exercise plan needs gear or a gym ("Is any gear required for this workout?", "Can I
do these moves anywhere?", "Do I have to get a gym membership to go swimming?"), and what weight
to start with. People ask it right after a list of moves or sports, where the plain reading used to get home-gym shopping advice
(fitness.equip.home_gym) or how to pick a gym (fitness.gym.choose). Setting up a home gym, sport
kit and gym choice keep their own entries in equipment.py and gym.py."""

_MOVES = ["exercise", "exercises", "workout", "workouts", "work out", "working out", "routine", "routines",
          "stretch", "stretches", "stretching", "moves", "cardio", "bodyweight", "body weight", "hiit",
          "calisthenics", "aerobics", "squats", "lunges", "push ups", "planks", "burpees", "jumping jacks"]
_NEED = ["do i need", "will i need", "would i need", "need any", "need special", "need a", "need to buy",
         "have to buy", "required", "necessary", "can i do", "do them anywhere", "do these anywhere",
         "do it anywhere", "do this anywhere", "anywhere"]
_GEAR = ["equipment", "gear", "special room", "a mat", "weights", "dumbbell*", "machines", "anything special",
         "anywhere"]
# Sports and hobbies with real kit, buying lists and setups, and asks about safety gear at work.
_KIT = ["home gym", "garage gym", "basement gym", "set up", "setting up", "build", "budget", "best", "recommend*",
        "brand*", "buy first", "shopping", "golf*", "tennis", "ski", "skiing", "snowboard*", "hik*", "camp*",
        "climb*", "bouldering", "photograph*", "camera*", "cycl*", "bike*", "biking", "swim*", "pool", "scuba",
        "snorkel*", "dive", "diving", "football", "hockey", "baseball", "softball", "soccer", "basketball",
        "volleyball", "lacrosse", "cricket", "rugby", "boxing", "martial art*", "fencing", "archery", "fishing",
        "kayak*", "surf*", "skat*", "safety equipment", "protective", "helmet*", "lab", "construction", "job",
        "work site", "worksite", "kid", "kids", "child", "children", "baby", "garden*", "paint*", "music*",
        "instrument*", "studio", "podcast*", "stream*", "game", "gaming"]

_NO_GEAR = ("Most of them need no equipment at all: bodyweight moves like squats, lunges, push-ups, planks, "
            "jumping jacks and stretches only need enough floor space to move and a pair of supportive "
            "sneakers, so a living room, bedroom or park works fine. A yoga mat or a rug makes floor work "
            "comfier, and you can add a resistance band or light dumbbells later once the moves get easy.")

_NO_GYM = ("No, you don't need a gym. Public pools and community centers sell cheap day passes and lap-swim "
           "times, parks and schools have free courts and tracks, and YMCAs and rec centers rent indoor courts "
           "by the hour. Walking, running, cycling and bodyweight workouts at home cost nothing; a gym mainly "
           "adds machines, heavy weights and classes in one place.")

ENTRIES = [
    {"id": "fitness.gear.none_needed",
     "any": _GEAR + ["need to buy anything"],
     "also": [_MOVES, _NEED],
     "not": _KIT + ["gym", "gyms", "clothes", "clothing", "outfit*", "wear", "shoes", "sneakers", "yoga", "pilates",
                    "eat", "eating", "food", "diet", "drink*", "warm up", "warming up", "breath*", "doctor",
                    "injur*", "pain", "hurt*", "sore", "free", "class", "classes", "travel*", "hotel*", "office",
                    "desk"],
     "answers": [_NO_GEAR],
     "ask": "",
     "weight": 0.1},
    {"id": "fitness.gym.not_needed",
     "any": ["join a gym", "joining a gym", "gym membership", "gym memberships", "go to a gym", "go to the gym",
             "need a gym", "at a gym", "at the gym", "a gym to", "the gym to"],
     "also": [["do i need", "do i have to", "do you need", "do you have to", "is it necessary", "necessary",
               "required", "must i", "need to"],
              ["swim", "swimming", "swims", "laps", "play", "playing", "sport", "sports", "these", "those", "them",
               "it", "this", "exercise", "exercises", "workout", "workouts", "work out", "get fit", "fit",
               "in shape", "lose weight", "build muscle", "strength", "cardio", "badminton", "table tennis",
               "squash", "basketball", "volleyball", "pickleball", "running", "jogging"]],
     "not": ["which gym", "best gym", "good gym", "choose", "choosing", "pick a", "cancel*", "how often", "how long",
             "what to bring", "what should i bring", "bag", "wear", "clothes", "outfit", "near me", "nearby",
             "in my area", "cost", "how much", "price*", "cheap*", "afford", "worth it", "worth the", "nervous",
             "anxious", "intimidat*", "first day", "first time", "etiquette", "rules", "trainer*", "kid", "kids",
             "child", "children", "which", "or at home", "or work out", "or home", "at home or", "home or",
             "or a gym", "or the gym", "versus", "vs"],
     "answers": [_NO_GYM],
     "ask": "",
     "weight": 0.1},
    {"id": "fitness.gear.start_weight",
     "any": ["what weight", "which weight", "how heavy", "how much weight", "starting weight", "what size kettlebell*",
             "what kettlebell", "kettlebell weight", "kettlebell size", "weight should i", "weight to start",
             "weight do i start", "weight for a beginner", "weight for beginners", "weights should i"],
     "also": [["start", "starting", "begin", "beginning", "beginner", "beginners", "first", "new", "use", "buy", "get",
               "pick", "lift", "lifting", "kettlebell*", "swing*", "goblet"]],
     "not": ["lose weight", "losing weight", "gain weight", "gaining weight", "body weight", "bodyweight", "my weight",
             "weigh", "baby", "babies", "dog", "dogs", "cat", "cats", "luggage", "bag", "bags", "suitcase", "backpack",
             "pack", "carry on", "hik*", "bike*", "cycl*", "dumbbell*", "barbell*", "bench press", "deadlift*",
             "squat rack", "pregnan*", "kid", "kids", "child", "children", "teen*", "vest", "blanket*", "fishing",
             "paper", "yarn", "oil", "motor"],
     "answers": ["Start lighter than you think: most beginners do well with an 8 to 12 kg (18 to 26 lb) kettlebell "
                 "for swings and goblet squats, or about 5 to 15 lb in each hand for arm and shoulder moves. Pick a "
                 "weight you can lift 10 to 12 times with good form, with the last two reps feeling hard, and move "
                 "up once 12 feel easy."],
     "ask": ""},
]
