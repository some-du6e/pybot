"""Everyday asks about playing a sport that the sport x aspect cells miss: gear that won't fit,
a technique that keeps going wrong, what a position does, what a beginner needs.

Each entry names the thing (a mouthguard, the serve, a shortstop) and the trouble or ask, so it
answers the many ways people word it without catching the sport's other questions.
"""

# The ask is a parent's about a child: an adult asking about their own temper is sports.sportsmanship.
_KID = ["son", "son's", "daughter", "daughter's", "kid", "kid's", "kids", "child", "children", "boy", "girl",
                "teen", "teenager", "he", "she", "him", "her"]
_SPORT_CONTEXT = ["game", "games", "match", "matches", "team", "lost", "loses", "losing", "loss", "win", "wins",
                  "winning", "opponent", "opponents", "soccer", "basketball", "baseball", "softball", "hockey",
                  "football", "tennis", "sport", "sports", "league", "coach", "tournament", "handshake", "handshakes"]
_BIKE = ["bike", "bikes", "biking", "cycling", "cycle", "cycles", "ride", "riding", "rode", "rides", "bicycle",
         "bicycles", "spin class", "spin classes", "spinning", "peloton", "commute", "commuting", "saddle"]

ENTRIES = [
    {"id": "sports.gear.mouthguard_fit",
     "any": ["mouthguard", "mouthguards", "mouth guard", "mouth guards", "mouthpiece", "mouthpieces", "gum shield",
             "gum shields"],
     "also": [["fit", "fits", "fitting", "fitted", "falls out", "falling out", "fall out", "fell out", "coming out",
               "comes out", "loose", "slips", "slipping", "boil", "boiling", "mold", "mould", "molding", "size",
               "sizing", "choose", "pick", "buy", "get one", "best", "which", "what kind", "type", "comfortable",
               "uncomfortable", "gag", "gags", "gagging", "bulky", "too big"]],
     "not": ["grind*", "clench*", "night guard*", "nightguard*", "bruxism", "snor*", "sleep*", "apnea", "tmj"],
     "answers": ["Get a boil-and-bite guard in the right youth or adult size and mold it properly: 30 seconds in "
                 "just-boiled water, a few seconds to cool, then bite down and suck the air out so it shapes to the "
                 "upper teeth. It should reach back to the molars and stay put with the mouth open; most can be "
                 "remolded, and a dentist-made guard is the next step if it still won't stay."],
     "ask": ""},

    {"id": "sports.hydration.during_games",
     "any": ["drink", "drinking", "drinks", "hydrate", "hydrated", "hydrating", "hydration", "sports drink",
             "sports drinks", "gatorade", "powerade", "electrolyte*", "water"],
     "also": [["game", "games", "match", "matches", "halftime", "half time", "second half", "tournament",
               "tournaments", "practice", "practices", "league", "race day", "training session", "training sessions"],
              ["tired", "fatigue", "fatigued", "exhausted", "worn out", "run out of", "running out of", "gassed",
               "energy", "cramp*", "should i", "what should", "do i need", "how much", "sip", "something", "anything"]],
     "not": ["drinking game*", "beer*", "alcohol*", "wine", "cocktail*", "bar", "bars", "pub", "pubs", "party",
             "parties", "video game*", "board game*", "game night", "watch", "watching", "fans", "stadium",
             "tailgat*", "dog", "dogs", "cat", "cats", "plant", "plants"],
     "answers": ["Yes. Water at every stoppage and at halftime is enough for most matches, plus a glass or two in the "
                 "couple of hours beforehand. If games run past an hour or it's hot, switch to a sports drink: the "
                 "salt and sugar help with that late-game slump, and a banana or orange slices at the break top up "
                 "your energy."]},

    {"id": "sports.swimming.water_up_nose",
     "any": ["nose", "nostril", "nostrils", "nasal"],
     "also": [["water"], ["swim", "swims", "swimming", "swimmer", "pool", "laps", "lap", "underwater", "dive",
                          "diving", "flip turn*", "backstroke", "lake"]],
     "not": ["nosebleed*", "bleed*", "bloody", "blow my nose", "runny", "allerg*"],
     "weight": 0.2,  # nose + water + swimming is the whole ask; a stroke-technique cell (0.82) is not
     "answers": ["Exhale slowly through your nose any time your head is in the water: the outward pressure keeps the "
                 "pool from flooding in, and some swimmers hum to do it without thinking. Push a little more air out "
                 "during push-offs, flip turns and backstroke, where it's worst, and use a nose clip if you want an "
                 "easy fix while you practice."]},

    {"id": "sports.swimming.goggles_fog_leak",
     "any": ["goggle", "goggles"],
     "also": [["fog", "fogs", "fogging", "foggy", "fogged", "mist*", "steam*", "leak", "leaks", "leaking", "leaky",
               "fill with water", "fills with water", "filling with water", "water gets in", "water inside"]],
     "weight": 0.15,  # a narrow match: foggy-glasses answers (0.69) are about coming in from the cold
     "not": ["ski", "skis", "skiing", "snowboard*", "lab", "chemistry", "vr", "welding", "motocross", "glasses",
             "mask", "masks"],
     "answers": ["For fog, use anti-fog spray or a drop of baby shampoo rubbed inside and rinsed off, never wipe the "
                 "inner lens with your fingers, and dip them in the pool before you start. For leaks, adjust the "
                 "nose bridge and keep the strap snug but not tight, high on the back of your head: if they stick to "
                 "your face for a few seconds without the strap, they're the right fit."]},

    {"id": "sports.tennis.serve_into_net",
     "any": ["serve", "serves", "serving", "first serve", "second serve"],
     "also": [["net", "into the net", "in the net", "double fault*", "faults", "fault"]],
     "not": ["volleyball", "badminton", "pickleball", "table tennis", "ping pong", "dinner", "food", "restaurant",
             "wine", "jury", "military", "server", "web", "customer*", "fishing net", "hair net", "net worth",
             "safety net"],
     "answers": ["It's usually the contact point, not power: a toss that's too low or drifts behind you, or pulling "
                 "your head down early, makes you swing down into the net. Toss higher and a little in front of your "
                 "hitting shoulder, keep your eyes up until after contact, hit at the very top of your reach, and use "
                 "a continental grip so you brush up the back of the ball for spin. Swinging harder makes it worse."],
     "ask": ""},

    {"id": "sports.cycling.saddle_sore",
     "any": ["sore", "soreness", "hurt", "hurts", "hurting", "pain", "painful", "aching", "aches", "numb", "numbness",
             "chafing", "chafe", "chafed", "saddle sore*", "bruised", "tender"],
     "also": [["butt", "bum", "behind", "rear", "backside", "bottom", "buttocks", "saddle", "seat", "sit bones",
               "groin", "crotch", "perineum", "tailbone", "down there"], _BIKE],
     "not": ["horse*", "motorcycle*", "motorbike*", "driving", "car", "cars", "train", "flight", "plane", "bus", "sitting all day", "desk", "knee", "knees", "back pain",
             "lower back", "neck", "wrist*", "hand", "hands"],
     "answers": ["Pretty normal: most new riders feel it for the first two or three weeks until their sit bones "
                 "toughen up, and riding regularly speeds that up. Cycling shorts with a chamois pad (no underwear "
                 "underneath), a level saddle at the right height, with your knee just slightly bent at the bottom of "
                 "the stroke, and some chamois cream help a lot. If it hasn't eased after a few weeks, ask a bike shop "
                 "to check that the saddle width suits you."],
     "ask": ""},

    {"id": "sports.soccer.defend_counter",
     "any": ["counterattack", "counterattacks", "counter attack", "counter attacks", "counter attacking",
             "counterattacking", "on the counter", "on the break", "breakaway", "breakaways"],
     "also": [["soccer", "football", "team", "players", "defend", "defending", "defense", "defence", "corner",
               "corners", "set piece*", "free kick*", "midfield*", "u10", "u11", "u12", "u13", "u14", "u15", "u16"]],
     "not": ["basketball", "hockey", "lacrosse", "handball", "rugby", "chess", "video game*", "fifa", "fighting",
             "boxing", "martial art*", "fencing"],
     "answers": ["Never commit everyone forward: on corners and free kicks keep a back line of two or three, your "
                 "fastest defender plus a defensive midfielder who reads the game, marking their forwards from the "
                 "goal side. When possession is lost, the closest player slows the dribbler down rather than lunging, "
                 "buying time for teammates to recover. A drill where a corner turns straight into a counter teaches "
                 "the habit."],
     "ask": ""},

    {"id": "sports.baseball.shortstop_role",
     "any": ["shortstop", "shortstops", "short stop"],
     "answers": ["Shortstop is the infield spot on the left side, between the second and third basemen, and it usually "
                 "sees more ground balls than any other position. The job is to field those and throw across to first, "
                 "cover second base on steals and double plays, and act as the cutoff for throws in from left and "
                 "center field, so coaches pick a quick, sure-handed player with a strong arm."],
     "ask": ""},

    {"id": "sports.baseball.catcher_role",
     "any": ["catcher", "catchers"],
     "also": [["baseball", "softball", "little league", "t ball", "tee ball", "position", "positions", "pitcher",
               "pitchers", "pitch", "pitches", "plate", "do", "does", "role", "job", "play", "plays", "playing"]],
     "not": ["rye", "dream catcher*", "dreamcatcher*", "dog catcher*", "fly catcher*", "flycatcher*", "rat catcher*",
             "mole catcher*", "pokemon"],
     "answers": ["The catcher crouches behind home plate and catches every pitch, gives or relays the pitch signs, "
                 "blocks balls in the dirt, throws out runners trying to steal and guards the plate on plays at home. "
                 "It takes full gear (mask, helmet, chest protector and shin guards) and strong legs, and good "
                 "catchers are the team's on-field leaders."],
     "ask": ""},

    {"id": "sports.baseball.outfield_roles",
     "any": ["outfield", "outfielder", "outfielders", "center field", "centerfield", "center fielder",
             "left fielder", "right fielder", "play left field", "play right field", "playing left field",
             "playing right field", "in left field", "in right field"],
     "also": [["baseball", "softball", "little league", "position", "positions", "do", "does", "role", "job", "play",
               "plays", "playing", "put", "coach", "fly ball*", "catch"]],
     "not": ["out of left field", "came from left field"],
     "answers": ["Outfielders catch fly balls and field hits that get past the infield, then throw quickly to the "
                 "cutoff man or the right base. The center fielder covers the most ground and calls off the corner "
                 "outfielders on balls between them, and the right fielder needs a strong arm for the long throw to "
                 "third. Watching the batter and getting a quick first step matter more than speed alone."],
     "ask": ""},

    {"id": "sports.golf.beginner_clubs",
     "any": ["club", "clubs", "golf clubs", "set of clubs", "golf set", "golf sets"],
     "also": [["golf", "golfing", "golfer", "driving range", "golf course", "tee time", "round of golf"],
              ["beginner", "beginners", "start", "starting", "started", "first time", "never played", "new to", "need",
               "buy", "buying", "which", "what"]],
     "not": ["membership*", "join", "joining", "nightclub*", "night club*", "book club*", "fan club*",
             "country club", "club head speed", "yard", "yards", "distance", "how far"],
     "answers": ["You need far fewer than the 14 clubs allowed: a beginner can get by with a driver or 3-wood, a "
                 "hybrid, a 7-iron and 9-iron, a pitching wedge, a sand wedge and a putter. For your first rounds, "
                 "rent clubs at the course or borrow a friend's, and if you stick with it, a used half set or a boxed "
                 "beginner set runs about $200 to $400."]},

    {"id": "sports.sportsmanship.teach_kid",
     "any": ["sore loser*", "bad loser*", "poor loser*", "good sport", "better sport", "sportsmanship",
             "good loser", "shake hands", "shaking hands", "shake their hand*", "shake his hand*", "shake her hand*",
             "handle losing", "handles losing", "take losing", "takes losing", "deal with losing", "lose gracefully",
             "losing gracefully", "lose well", "tantrum*", "meltdown*", "sulk*", "throws a fit"],
     "also": [_KID, _SPORT_CONTEXT],
     "not": ["good sport for", "good sport to", "a good sport if", "good sport that", "video game*", "screen time",
             "ipad", "tablet", "phone", "bedtime", "toddler*", "board game*", "card game*"],
     "answers": ["Let the disappointment cool off first, then tell your kid it's fine to feel upset but the handshake "
                 "line is how players respect each other, win or lose. Agree on a routine for after every game (shake "
                 "hands, say 'good game', then name one thing they did well), praise them each time they do it, and "
                 "model it yourself by congratulating the other team and never blaming the referee."]},
]
