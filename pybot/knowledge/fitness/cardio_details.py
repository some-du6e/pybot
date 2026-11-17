"""Narrow cardio and running asks that broad entries answer with a generic workout or fact:
quiet cardio and videos for apartments, apps and games that make exercise feel like play, HIIT
against steady jogging, how fast to add running mileage, heel or forefoot striking, and
training to jump higher. Each needs the aspect words, so "what's a good cardio workout?" stays
with cardio.py and home.py."""

from ._shared import EXERCISE

_WORKOUT = EXERCISE + ["cardio", "hiit", "aerobic", "aerobics", "sweat", "heart rate", "routine", "routines",
                       "video", "videos", "youtube", "moves"]


def _quiet(turn, ctx):
    if turn.wordset & {"video", "videos", "youtube", "channel", "channels", "follow along", "app", "apps"}:
        return ("Walk at Home by Leslie Sansone is the classic quiet option: brisk walking moves with no jumping, "
                "from 15 minutes up. Pamela Reif and Fitness Blender have plenty of low-impact cardio too; add "
                "'no jumping' to your search to find them, and work out on a thick mat or rug.")
    return ("Keep one foot on the floor and move fast: squats, reverse lunges, standing knee-to-elbow crunches, "
            "skaters without the hop, shadowboxing and slow mountain climbers. Do each for 40 seconds with 20 "
            "seconds of rest, 3 or 4 rounds, on a thick mat or rug, and your heart rate climbs without a single "
            "thump downstairs.")


def _game_apps(turn, ctx):
    if turn.wordset & {"console", "nintendo", "xbox", "playstation", "vr", "headset", "oculus", "tv"}:
        return ("Ring Fit Adventure on the Nintendo Switch is the best known: a full role-playing game where squats, "
                "presses and jogging in place fight the monsters. Just Dance is great cardio for the whole family, "
                "and on a VR headset, Beat Saber and FitXR make a sweaty workout feel like play.")
    return ("Try Zombies, Run!: you play a survivor in a zombie apocalypse, story missions play through your "
            "headphones between songs, and surprise chases make you speed up. Its makers also do The Walk, a "
            "thriller for walkers, and Pokémon GO and Pikmin Bloom turn every walk into a collecting game.")


ENTRIES = [
    {"id": "fitness.cardio.quiet_no_jump",
     "any": ["quiet cardio", "quiet workout*", "quiet exercise*", "quiet hiit", "quietly", "no jumping",
             "without jumping", "no jumps", "without any jumping", "jump free", "low noise", "neighbors",
             "neighbours", "downstairs", "apartment", "apartment friendly", "thin floors", "silent", "noise",
             "thumping", "stomping", "quiet enough", "quieter", "keep it quiet", "keep the noise down",
             "making noise", "make noise", "too loud", "not too loud", "noisy", "second floor", "upstairs",
             "thin walls", "thin floor*", "below me", "under me", "downstairs neighbor*", "downstairs neighbour*"],
     "also": [_WORKOUT],
     "not": ["drum*", "guitar", "piano", "violin", "singing", "music practice", "dog", "dogs", "puppy",
             "treadmill", "washing machine", "party", "parties", "rent", "lease", "landlord", "moving"],
     "answers": [_quiet],
     "ask": ""},

    {"id": "fitness.apps.game_like",
     "any": ["game", "games", "gamif*", "adventure", "story", "quest", "zombie*", "like a game", "rpg", "level up",
             "pokemon", "exergam*", "fitness game*"],
     "also": [["app", "apps", "application", "console", "nintendo switch", "nintendo", "vr", "headset"],
              ["run", "running", "runs", "jog", "jogging", "walk", "walking", "workout", "workouts", "exercise",
               "exercising", "fitness", "cardio", "steps", "active", "moving", "move more"]],
     "not": ["board game*", "card game*", "video game addict*", "too much", "screen time", "addict*", "game day",
             "team", "teams", "league", "match", "watch the game", "tickets", "stadium"],
     "answers": [_game_apps],
     "ask": ""},

    {"id": "fitness.cardio.hiit_vs_steady",
     "any": ["hiit", "high intensity", "interval training", "intervals", "tabata", "sprint intervals"],
     "also": [["better", "vs", "versus", "compared", "than", "or", "instead", "difference", "which"],
              ["jog", "jogging", "running", "run", "steady", "steady state", "long runs", "walk", "walking",
               "cycling", "bike", "swim", "swimming", "elliptical", "treadmill", "slow cardio", "regular cardio",
               "normal cardio"]],
     "not": ["dog", "dogs", "puppy", "pregnan*", "heart condition", "knee surgery"],
     "answers": ["Both burn fat, and studies find similar results overall, but HIIT gets there in less time, so it "
                 "suits a 20-minute window. It's hard on the body, though: save it for two or three days a week, "
                 "with easy runs or brisk walks between. Doing it consistently and what you eat matter more than "
                 "which one you pick."],
     "ask": ""},

    {"id": "fitness.running.mileage_increase",
     "any": ["mileage", "more miles", "more distance", "more kilometers", "more kilometres", "add miles",
             "adding miles", "increase my distance", "increase distance", "increasing distance", "run longer",
             "running longer", "longer runs", "run further", "run farther", "10 percent", "ten percent",
             "weekly miles", "miles a week", "miles per week", "km a week", "kilometers a week", "up my mileage",
             "build up my", "add distance", "adding distance", "weekly mileage", "my mileage", "running mileage",
             "add more miles", "adding more miles", "increase my mileage", "increasing my mileage"],
     "also": [["how", "when", "how fast", "how quickly", "how much", "safe", "safely", "ready", "too much",
               "too fast", "should i", "rule"],
              ["run", "runs", "running", "runner", "jog", "jogging", "5k", "10k", "half marathon", "marathon",
               "race", "mileage", "miles", "km"]],
     "not": ["car", "cars", "lease", "vehicle", "truck", "mpg", "gas", "fuel", "flight", "frequent flyer", "airline",
             "points", "bike", "biking", "cycling", "commute", "dog", "dogs", "used"],
     "weight": 0.15,
     "answers": ["Add about 10% a week at most, so 10 miles this week becomes 11 next, and put most of it into your "
                 "long run rather than every run. Every third or fourth week, cut back by about a quarter so your "
                 "legs can catch up, and only add more when the day after a run feels normal, with no lingering "
                 "aches."],
     "ask": ""},

    {"id": "fitness.running.foot_strike",
     "any": ["heel strik*", "heel strike", "forefoot", "midfoot", "land on my heels", "landing on my heel*",
             "land on my toes", "landing on my toes", "foot strike", "footstrike", "land on the balls",
             "run on my toes", "running on my toes", "on the balls of my feet"],
     "also": [["run", "running", "runner", "runs", "jog", "jogging", "stride", "land", "landing"]],
     "not": ["high heels", "dance", "dancing", "ballet", "jump rope", "skipping rope"],
     "weight": 0.1,
     "answers": ["You don't need to switch: studies haven't shown that landing on your forefoot prevents injuries, and "
                 "forcing it tends to shift strain to your calves and Achilles. The bigger fix is overstriding: "
                 "shorten your stride and take slightly quicker steps, about 5 to 10% more per minute, so each foot "
                 "comes down beneath your body instead of reaching ahead of it."],
     "ask": ""},

    {"id": "fitness.jump.vertical",
     "any": ["vertical jump", "my vertical", "jump higher", "jumping higher", "jump high", "higher vertical",
             "increase my vertical", "improve my vertical", "dunk", "dunking", "explosive", "explosiveness",
             "jump height"],
     "also": [["exercise", "exercises", "drill", "drills", "workout", "workouts", "train", "training", "improve",
               "increase", "better", "help", "build", "how", "plyo*", "legs", "gym"]],
     "not": ["dog", "dogs", "cat", "cats", "horse", "horses", "rabbit", "bunny", "fence", "parachute", "bungee",
             "skydiv*", "trampoline park", "frog", "frogs", "flea", "fleas", "kangaroo*", "ski jump*",
             "price", "prices", "stock", "stocks", "car", "cars", "diarrh*", "stomach", "poop", "temper", "anger",
             "angry", "argument*", "fight", "fights", "volcano*", "bomb*", "chemical*", "reaction*", "cookie*",
             "biscuit*", "donut*", "doughnut*", "tea", "coffee", "milk", "dunk tank"],
     "weight": 0.15,
     "answers": ["Jumping higher comes from strength plus practice at being explosive. Twice a week, do heavy squats "
                 "or trap-bar deadlifts for 3 to 5 reps, then plyometrics like broad jumps, depth jumps and "
                 "single-leg bounds, a few sets of 5 with a full minute of rest so each one is all-out. Most people "
                 "gain an inch or two within two to three months."],
     "ask": ""},
]
