"""Picks among sports, strokes, races, workouts, bikes, yoga styles and martial arts."""

_SWIM = ["stroke", "strokes", "swim", "swimming", "swimmer", "swimmers", "pool"]
_CYCLE = ["cycling", "race", "races", "racing", "bike", "bikes", "tour", "tours", "stage", "stages"]
_WORKOUT = ["cardio", "exercise", "exercises", "workout", "workouts", "fitness", "training", "calories",
            "gym", "class", "classes"]
_YOGA = ["yoga"]
_BIKE = ["bike", "bikes", "bicycle", "bicycles"]

PICKS = [
    {"id": "sports.swim.freestyle",
     "domain": ["swimming stroke", "swimming strokes", "swim stroke", "swim strokes", "strokes"],
     "items": ["freestyle", "front crawl"], "with": _SWIM,
     "traits": ["fastest", "popular"],
     "answers": ["Freestyle (front crawl) is the fastest stroke. The alternating arm pulls and steady flutter "
                 "kick keep you moving with almost no pause, which is why swimmers choose it in freestyle "
                 "races, and the men's 50 m record is under 21 seconds."]},
    {"id": "sports.swim.butterfly",
     "domain": ["swimming stroke", "swimming strokes", "swim stroke", "swim strokes", "strokes"],
     "items": ["butterfly"], "with": _SWIM,
     "traits": ["hardest", "strongest", "tiring", "exhausting"],
     "answers": ["Butterfly is the hardest stroke: both arms swing over the water together while you do a "
                 "dolphin kick, so it takes strong shoulders, core strength and precise timing. It's also the "
                 "second fastest, after freestyle."]},
    {"id": "sports.swim.breaststroke",
     "domain": ["swimming stroke", "swimming strokes", "swim stroke", "swim strokes", "strokes"],
     "items": ["breaststroke"], "with": _SWIM,
     "traits": ["easiest", "slowest", "relaxing"],
     "answers": ["Breaststroke is the easiest for most beginners, since you can keep your head above the water "
                 "and breathe whenever you like, and the pace is relaxed. It's also the slowest of the four "
                 "racing strokes."]},

    {"id": "sports.cycling.grand_tours",
     "domain": ["cycling race", "cycling races", "bike race", "bike races", "bicycle race", "bicycle races"],
     "items": ["grand tour", "grand tours", "tour de france"], "with": _CYCLE,
     "traits": ["hardest", "longest"],
     "answers": ["The Grand Tours are the most demanding, and the Tour de France is the hardest of them: 21 "
                 "stages over three weeks, about 3,400 km (2,100 miles), with several long mountain climbs. "
                 "Among one-day races, cobbled Paris-Roubaix is the toughest."]},
    {"id": "sports.cycling.tour_de_france",
     "domain": ["cycling race", "cycling races", "bike race", "bike races", "bicycle race", "bicycle races"],
     "items": ["tour de france"], "with": _CYCLE,
     "traits": ["popular", "biggest", "oldest", "best"],
     "answers": ["The Tour de France is the biggest and most famous, raced over three weeks every July since "
                 "1903 and watched by millions along the roads. It's also the oldest Grand Tour, ahead of the "
                 "Giro d'Italia (1909) and the Vuelta a Espana (1935)."]},

    {"id": "sports.popular.soccer",
     "domain": ["popular sport", "popular sports", "sports in the world"],
     "items": ["soccer", "football"], "with": ["sports", "sport"],
     "traits": ["popular", "biggest"],
     "answers": ["Soccer is the most popular sport in the world, with an estimated 3.5 billion fans, and a World "
                 "Cup final is watched by well over a billion people. Cricket is second, thanks to its huge "
                 "following in India, Pakistan, England and Australia."]},

    {"id": "sports.tennis.wimbledon",
     "domain": ["grand slam", "grand slams"],
     "items": ["wimbledon"], "with": ["slam", "slams", "tennis", "tournament"],
     "traits": ["oldest", "popular", "prestigious", "best"],
     "answers": ["Wimbledon is the oldest and most prestigious Grand Slam, first played in 1877 on the grass "
                 "courts of the All England Club in London. The US Open followed in 1881, the French Open in "
                 "1891 and the Australian Open in 1905."]},
    {"id": "sports.tennis.french_open",
     "domain": ["grand slam", "grand slams"],
     "items": ["french open", "roland garros"],
     "with": ["slam", "slams", "tennis", "tournament"],
     "traits": ["hardest", "clay", "slowest"],
     "answers": ["The French Open is usually seen as the hardest to win: the slow red clay at Roland Garros "
                 "means longer rallies and best-of-five-set battles of endurance, which is why Rafael Nadal's "
                 "14 titles there are so remarkable."]},

    {"id": "sports.workout.running", "items": ["running", "jogging"], "with": _WORKOUT,
     "traits": ["calories", "weight", "fat"],
     "answers": ["Running burns the most of the usual options: roughly 100 calories per mile (about 60 per km) "
                 "for an average adult, or 600 to 900 an hour depending on pace and body weight. Cycling and "
                 "swimming come close at a hard effort and are easier on the joints."]},
    {"id": "sports.workout.hiit", "items": ["hiit", "high intensity interval", "interval training"],
     "with": _WORKOUT,
     "traits": ["calories", "weight", "fat", "fastest", "time"],
     "answers": ["HIIT burns the most calories for the time it takes: short all-out bursts with brief rests keep "
                 "your heart rate high, so a 20-minute session packs in a lot. It's hard on the body, so two or "
                 "three sessions a week is plenty."]},
    {"id": "sports.workout.swimming", "items": ["swimming", "swim"], "with": _WORKOUT,
     "traits": ["joint", "knee", "back", "impact", "gentlest", "arthritis", "injury"],
     "answers": ["Swimming is the easiest on your joints: the water carries your weight, so there's no pounding, "
                 "yet it works your whole body along with your heart and lungs. Cycling is the next gentlest."]},
    {"id": "sports.workout.walking", "items": ["walking", "brisk walk", "brisk walking"], "with": _WORKOUT,
     "traits": ["easiest", "senior", "older", "elderly"],
     "answers": ["Brisk walking is the easiest to start: no equipment or gym, it's gentle on the body, and you "
                 "can build from 10 minutes to 30 at your own pace. Aim for a pace where you can talk but not "
                 "sing."]},
    {"id": "sports.workout.strength", "items": ["strength training", "weight training", "weightlifting",
                                                "lifting weights", "weights"],
     "with": _WORKOUT,
     "traits": ["muscle", "strongest", "bone", "metabolism", "toning", "tone"],
     "answers": ["Strength training is the one for building muscle: lifting weights or doing bodyweight moves "
                 "like squats and push-ups two or three times a week makes you stronger and protects your bones "
                 "as you age."]},

    {"id": "sports.bike.hybrid",
     "domain": ["types of bike", "types of bikes", "kinds of bikes", "kind of bike", "type of bike",
                "new bike", "buy a bike"],
     "items": ["hybrid", "hybrids"], "with": _BIKE,
     "traits": ["easiest", "best", "commute", "commuting", "city", "comfortable"],
     "answers": ["A hybrid bike is the best all-rounder for beginners and commuting: you sit upright with flat "
                 "handlebars, and medium-width tires handle both pavement and gravel paths. Add a rack and "
                 "fenders and it's ready for daily rides."]},
    {"id": "sports.bike.road",
     "domain": ["types of bike", "types of bikes", "kinds of bikes", "kind of bike", "type of bike",
                "new bike", "buy a bike"],
     "items": ["road bike", "road bikes"], "with": _BIKE,
     "traits": ["fastest", "lightest", "racing", "distance"],
     "answers": ["A road bike is the fastest on pavement: a light frame, thin high-pressure tires and drop "
                 "handlebars that tuck you out of the wind. It's built for speed and long rides, not rough "
                 "trails."]},
    {"id": "sports.bike.mountain",
     "domain": ["types of bike", "types of bikes", "kinds of bikes", "kind of bike", "type of bike",
                "new bike", "buy a bike"],
     "items": ["mountain bike", "mountain bikes"], "with": _BIKE,
     "traits": ["trail", "dirt", "offroad", "durable", "toughest"],
     "answers": ["A mountain bike is the one for trails: wide knobby tires, suspension and low gears let you ride "
                 "over roots, rocks and steep dirt climbs, though it's slow and heavy on the road."]},

    {"id": "sports.yoga.hatha",
     "domain": ["yoga"],
     "items": ["hatha"], "with": _YOGA,
     "traits": ["easiest", "gentlest", "senior", "older"],
     "answers": ["Hatha is the best place to start: the poses are held at a gentle pace with plenty of cues on "
                 "breathing and alignment, so you learn the basics before trying a faster flow class like "
                 "vinyasa."]},
    {"id": "sports.yoga.vinyasa",
     "domain": ["yoga"],
     "items": ["vinyasa"], "with": _YOGA,
     "traits": ["popular"],
     "answers": ["Vinyasa is the most popular style in most studios: you flow from pose to pose in time with your "
                 "breath, so it feels like a workout and every class is a little different."]},
    {"id": "sports.yoga.ashtanga",
     "domain": ["yoga"],
     "items": ["ashtanga", "power yoga"], "with": _YOGA,
     "traits": ["hardest", "strongest", "calories", "workout", "weight"],
     "answers": ["Ashtanga and power yoga are the most demanding: Ashtanga runs through the same challenging "
                 "sequence every time at a brisk pace, and power yoga is a fitness-style vinyasa, so both build "
                 "serious strength and stamina."]},
    {"id": "sports.yoga.restorative",
     "domain": ["yoga"],
     "items": ["restorative", "yin"], "with": _YOGA,
     "traits": ["relax", "relaxing", "relaxation", "stress", "anxiety", "sleep", "calm", "calming", "gentlest"],
     "answers": ["Restorative and yin yoga are the most relaxing: you hold a few supported poses for several "
                 "minutes each, with bolsters and blankets, which calms the nervous system and suits stress or "
                 "trouble sleeping."]},

    {"id": "sports.martial.krav_maga",
     "domain": ["martial art", "martial arts"],
     "items": ["krav maga"],
     "with": ["martial", "arts", "self defense", "self-defense", "karate", "boxing", "jiu jitsu"],
     "traits": ["defense", "defence", "practical", "street", "protect"],
     "answers": ["For self-defense, Krav Maga is the most practical: it was developed for the Israeli military "
                 "and drills you to handle real attacks, escape grabs and get away fast. Brazilian jiu-jitsu is "
                 "a great second if you want to control someone on the ground."]},
    {"id": "sports.martial.karate",
     "domain": ["martial art", "martial arts"],
     "items": ["karate", "taekwondo", "tae kwon do"],
     "with": ["martial", "arts", "self defense", "self-defense", "judo", "jiu jitsu", "class", "classes"],
     "traits": ["kid", "child", "son", "daughter", "discipline", "confidence"],
     "answers": ["Karate and taekwondo are the classic picks for kids: clear belt levels to work toward, lots of "
                 "structure, and a focus on discipline, respect and confidence. Judo is a good choice too if "
                 "your child likes wrestling-style play."]},
]
