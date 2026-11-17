"""Choosing a sport when none is named: "What's a good sport for someone with bad knees?", "Which
sport burns the most calories?", "What sport should my shy daughter try?". Knowledge ENTRIES (see
pybot/modules/knowledge.py), not sport tables: the sports module ignores this file. Plain lists
("easy sports", "sports for kids", "winter sports", "individual sports", "most popular sports")
stay in pybot/knowledge/lists/sports.py; each entry here needs a sport word, its criterion and an
ask word."""

_SPORT = ["sport", "sports"]
# Joint-friendly asks may say "activity" ("low impact activities for bad knees"). Everything else needs
# "sport": "relaxing activities", "cheap activities with friends" and "a full-body workout" are other
# areas' asks (the fitness files hold workouts).
_MOVE = _SPORT + ["activity", "activities"]
_ASK = ["what", "which", "good", "best", "recommend", "suggest", "suggestions", "try", "ideas", "options", "should",
        "pick", "choose", "any", "looking for", "information", "info"]
_NOT = ["near me", "nearby", "in my area", "tonight", "this weekend", "tickets", "bar", "bars", "car", "cars",
        "drink", "drinks", "bra", "watch", "shoes"]

ENTRIES = [
    {"id": "sports.choose.like_running",
     "any": _SPORT,
     "also": [["like running", "love running", "enjoy running", "like to run", "love to run", "enjoy running",
               "good at running", "fast runner", "lots of running", "a lot of running", "involve running"], _ASK],
     "not": _NOT,
     "answers": ["If you like running, try sports built around it: soccer, where players cover 10 to 12 km a game, "
                 "cross-country and track, lacrosse, ultimate frisbee, field hockey or triathlon. Trail running and "
                 "orienteering add scenery and variety."]},
    {"id": "sports.choose.low_impact",
     "any": _MOVE,
     "also": [["bad knees", "bad knee", "knee pain", "knee problems", "joint pain", "bad joints", "my joints",
               "arthritis", "bad back", "back pain", "bad hips", "hip pain", "low impact", "easy on the joints",
               "easy on my joints", "easy on the knees", "knee surgery", "knee replacement"], _ASK],
     "not": _NOT,
     "answers": ["Swimming and water aerobics are the gentlest, since the water carries your weight, followed by "
                 "cycling, rowing, tai chi and golf. Pickleball and doubles tennis are moderate options if short "
                 "sideways steps feel fine; avoid sports with lots of jumping and sudden cutting."]},
    {"id": "sports.choose.calories",
     "any": _SPORT,
     "also": [["most calories", "burn calories", "burns calories", "burn the most", "burns the most", "weight loss",
               "lose weight", "losing weight", "burn fat", "burns fat", "slim down"], _ASK],
     "not": _NOT,
     "answers": ["Running, hard swimming, rowing, cross-country skiing, boxing and fast cycling burn the most, roughly "
                 "500 to 900 calories an hour depending on your size and effort, with soccer, basketball and singles "
                 "tennis close behind. For weight loss, the best one is the one you'll do three or four times a week."]},
    {"id": "sports.choose.hardest",
     "any": _SPORT,
     "also": [["hardest", "most difficult", "toughest", "most demanding", "hardest to play", "hardest to master"]],
     "not": _NOT + ["hardest to watch", "hardest to learn as an adult"],
     "answers": ["Boxing usually tops the lists: an ESPN panel of scientists and athletes rated it the most demanding "
                 "sport, ahead of ice hockey, American football, basketball and wrestling, for its mix of endurance, "
                 "power, speed and toughness. Gymnastics, water polo and the decathlon are famously hard too."]},
    {"id": "sports.choose.confidence",
     "any": _SPORT,
     "also": [["confidence", "self esteem", "self-esteem", "self confidence", "self-confidence", "feel more confident",
               "be more confident"], _ASK],
     "not": _NOT,
     "answers": ["Martial arts are a classic confidence builder, since belts give clear goals and you can see yourself "
                 "improve, and swimming, gymnastics, climbing and team sports like soccer or basketball work well "
                 "too. A supportive coach and small, regular wins matter more than the sport itself."]},
    {"id": "sports.choose.adults",
     "any": _SPORT,
     "also": [["as an adult", "for adults", "adults to", "adult beginner", "adult beginners", "in my 30s", "in my 40s",
               "in my thirties", "in my forties", "grown up", "grown ups", "for grownups", "to pick up later"], _ASK],
     "not": _NOT + ["kids", "children", "seniors", "elderly", "older adults"],
     "answers": ["Pickleball, tennis, golf, swimming, cycling, running and climbing are the easiest sports to pick up "
                 "as an adult, with lessons, gyms and beginner groups everywhere, and adult rec leagues in volleyball, "
                 "soccer and softball welcome newcomers. Pick one that fits your week and that a friend will do too."]},
    {"id": "sports.choose.adhd",
     "any": _SPORT,
     "also": [["adhd", "hyperactive", "trouble focusing", "can not sit still", "lots of energy", "high energy"]],
     "not": _NOT,
     "answers": ["Sports with constant action, clear rules and lots of coaching attention suit many kids with ADHD: "
                 "swimming (Michael Phelps has talked about his ADHD), martial arts, gymnastics, tennis, track and "
                 "wrestling. Sports with long waits, like standing in the outfield, can be harder, and a patient coach "
                 "matters most."]},
    {"id": "sports.choose.dangerous",
     "any": _SPORT,
     "also": [["most dangerous", "dangerous sport", "dangerous sports", "deadliest", "most injuries", "riskiest",
               "most risky"]],
     "not": _NOT,
     "answers": ["Among mainstream sports, American football, rugby, ice hockey and horse riding have some of the "
                 "highest injury and concussion rates, and cheerleading causes a large share of catastrophic injuries "
                 "in girls' high school sports. Extreme sports like BASE jumping, big-wave surfing, motorcycle racing "
                 "and free solo climbing are far deadlier."]},
    {"id": "sports.choose.friends",
     "any": _SPORT,
     "also": [["with friends", "with my friends", "with a group", "group of friends", "as a group", "social sport",
               "social sports", "to meet people", "meet new people", "make friends"], _ASK],
     "not": _NOT + ["kids", "children"],
     "answers": ["Pickleball, volleyball, ultimate frisbee, spikeball, kickball, disc golf, pickup basketball and "
                 "bowling are easy and fun with friends, since they need little gear and mix skill levels well. Many "
                 "cities run social rec leagues where a friend group can sign up as a team."]},
    {"id": "sports.choose.cheap",
     "any": _SPORT,
     "also": [["cheap", "cheapest", "inexpensive", "affordable", "low cost", "on a budget", "not expensive",
               "does not cost much"], _ASK],
     "not": _NOT + ["tickets", "streaming", "watch"],
     "answers": ["Running, soccer, basketball, frisbee and disc golf cost almost nothing beyond shoes and a ball or "
                 "disc, and swimming at a public pool or bodyweight training in a park is cheap too. Pickleball and "
                 "table tennis need only an inexpensive paddle."]},
    {"id": "sports.choose.shy",
     "any": _SPORT,
     "also": [["shy", "introvert", "introverted", "quiet kid", "anxious kid", "socially anxious", "does not like crowds",
               "do not like crowds", "not a team player", "not into team sports", "does not like team sports",
               "do not like team sports"], _ASK],
     "not": _NOT,
     "answers": ["Individual and small-group sports suit shy kids and adults well: swimming, martial arts, gymnastics, "
                 "tennis, running, climbing, archery or dance, where you build skills at your own pace. A small class "
                 "with a warm coach, and a friend who joins too, makes starting much easier."]},
    {"id": "sports.choose.overall_fitness",
     "any": _SPORT,
     "also": [["overall fitness", "full body", "whole body", "all round", "all around fitness", "fittest", "best workout",
               "best exercise", "get in shape", "getting in shape", "stay fit", "most fit"], _ASK],
     "not": _NOT,
     "answers": ["Swimming, rowing, cross-country skiing and boxing train the whole body, heart, lungs and muscles at "
                 "once, and soccer, basketball and triathlon add speed, agility and endurance. For all-round fitness, "
                 "pair one of them with two short strength sessions a week."]},
    {"id": "sports.choose.oldest",
     "any": _SPORT,
     "also": [["oldest", "most ancient", "earliest", "first sport ever", "first sports ever", "first sport in history",
               "first sport humans", "first sport people"]],
     "not": _NOT + ["sports car", "sports cars", "oldest player", "oldest athlete", "oldest team", "oldest stadium", "oldest olympian", "oldest person"],
     "answers": ["Wrestling is often called the oldest sport, shown in cave drawings around 15,000 years old and in "
                 "ancient Egyptian art, alongside running, archery and boxing. The oldest organized competition we "
                 "know of is the ancient Olympics, first held in Greece in 776 BC."]},
    {"id": "sports.choose.most_watched_us",
     "any": _SPORT,
     "also": [["most watched", "most popular", "biggest", "most viewers", "most fans", "most followed"],
              ["america", "american", "the us", "the usa", "united states", "the states"]],
     "not": _NOT + ["american football", "college", "kids"],
     "answers": ["American football is by far the most watched sport in the US: the Super Bowl regularly draws over "
                 "100 million viewers, and NFL games are among the most-watched TV programs every week of the season. "
                 "Basketball and baseball come next, and soccer is growing fast."]},
    {"id": "sports.choose.most_watched_world",
     "any": _SPORT,
     "also": [["most watched", "most viewers", "most fans", "most followed", "biggest fan base"],
              ["world", "worldwide", "globally", "on earth", "planet"]],
     "not": _NOT,
     "answers": ["Soccer is the most watched sport in the world, with an estimated 3.5 to 4 billion fans and about 1.5 "
                 "billion people tuning in to the 2022 World Cup final. Cricket is second thanks to huge audiences in "
                 "India and Pakistan, followed by basketball, field hockey and tennis."]},
    {"id": "sports.choose.seniors",
     "any": _SPORT,
     "also": [["seniors", "senior citizens", "elderly", "older adults", "older people", "retirees", "in my 60s",
               "in my 70s", "in my sixties", "in my seventies", "over 60", "over 65", "over 70", "grandparents"], _ASK],
     "not": _NOT,
     "answers": ["Walking, swimming, water aerobics, cycling, golf, pickleball, tai chi, bowling and doubles tennis are "
                 "great for older adults, keeping the heart, balance and muscles strong while being kind to the "
                 "joints. Many community centers and YMCAs run senior leagues and classes."]},
    {"id": "sports.choose.stress",
     "any": _SPORT,
     "also": [["stress", "stressed", "anxiety", "relax", "relaxing", "clear my head", "clear my mind", "mental health",
               "calm"], _ASK],
     "not": _NOT + ["nervous before", "before a game", "before my game", "before the game", "performance anxiety"],
     "answers": ["Running, swimming, cycling and hiking ease stress because the steady rhythm calms the mind, boxing "
                 "and martial arts let you work off tension, and climbing and yoga demand a focus that pushes worries "
                 "aside. Even 20 to 30 minutes a few times a week helps."]},
    {"id": "sports.choose.teens",
     "any": _SPORT,
     "also": [["teen", "teens", "teenager", "teenagers", "high schooler", "high school student", "13 year old",
               "14 year old", "15 year old", "16 year old"], _ASK],
     "not": _NOT + ["scholarship*", "college", "recruit*"],
     "answers": ["Popular sports for teens include soccer, basketball, volleyball, track and cross-country, swimming, "
                 "tennis, wrestling and lacrosse, usually through school teams, plus climbing, skateboarding and "
                 "martial arts for those who like to train on their own. Cross-country and track rarely cut anyone, so "
                 "they're easy to join."]},
]
