"""More sports aspects the sport tables lack (task #882, second batch): watching and fan asks
(puck safety, kids at sports bars, free streams, autographs, Tour de France breaks, Jordans),
playing asks (breathing pattern, club distances, glove break-in, a coach who yells, recruiting),
and terms people meet while watching (scrum, lineout lifts, a let, false 9, man-to-man, goalball).
See aspects_more.py for the first batch and how these compete with the sports module's cells.
"""

_GOLF = ["golf", "golfer", "golfing", "club", "clubs", "swing", "range", "driving range", "course", "lessons",
         "iron", "irons", "tee"]
_SPORTS = ["soccer", "basketball", "football", "baseball", "softball", "volleyball", "track", "swim", "swimming",
           "swimmer", "tennis", "lacrosse", "hockey", "wrestling", "golf", "rowing", "sport", "sports", "athlete",
           "athletic", "team", "play", "plays"]
_KID_OWN = ("my son", "my daughter", "my kid", "my child", "my boy", "my girl", "son's", "daughter's", "kid's", "kids'")


def _coach_yells(turn, ctx):
    if turn.has_any(_KID_OWN):
        return ("Ask your kid what's actually said: loud instructions in the heat of a game are common, but insults, "
                "humiliation or singling one player out are not okay. Encourage them to talk to the coach first, and "
                "if it's abusive, ask for a calm meeting away from game day, then go to the club or athletic director "
                "if nothing changes.")
    return ("Try to hear the instruction rather than the volume: many coaches yell to be heard or out of intensity, "
            "so pick out the fix ('get back faster'), nod and do it. If it feels personal or constant, ask for a "
            "quick talk after practice, since 'What do you want me to work on?' usually changes the tone, and if a "
            "coach insults or humiliates players, tell a parent, a captain or the athletic director.")


ENTRIES = [
    # -- watching --------------------------------------------------------------------------------
    {"id": "sports.hockey.puck_safety",
     "any": ["puck", "pucks"],
     "also": [["glass", "netting", "stands", "seat", "seats", "sitting", "sit", "fans", "spectator", "spectators",
               "crowd", "front row", "rows", "row"],
              ["hit", "hits", "hurt", "safe", "safety", "fly", "flying", "dangerous", "injured", "injury",
               "worried", "scared", "nervous"]],
     "weight": 0.15,
     "answers": ["It's rare but it happens. The glass along the boards and the netting behind both goals stop almost "
                 "every shot, so seats right against the glass are among the safest; pucks that do leave the ice "
                 "mostly fly over the side and corner glass into the first 10 to 20 rows. Watch the play rather than "
                 "your phone, cover your head if one comes your way, and if you catch it, the puck is yours to keep."],
     "ask": ""},
    {"id": "sports.bar.kids_allowed",
     "any": ["kids", "kid", "children", "child", "family", "toddler", "baby", "teen", "teens", "minors", "under 21",
             "underage"],
     "also": [["sports bar", "sports bars", "bar", "bars", "pub", "pubs", "brewery", "breweries"],
              ["allowed", "allow", "bring", "take", "ok", "okay", "welcome", "friendly", "appropriate", "can kids",
               "can i bring", "can we bring"]],
     "not": ["candy bar", "granola bar", "salad bar", "monkey bars", "bar mitzvah", "bat mitzvah", "chocolate bar",
             "bar exam", "protein bar", "snack bar", "toolbar", "pull up bar", "drink*", "alcohol"],
     "answers": ["Usually, yes, at sports bars that serve food: in most US states kids can eat in the restaurant area "
                 "with an adult, though seats at the bar itself are off-limits and some places go 21-and-over late at "
                 "night or on big fight nights. Call ahead to check, pick an afternoon or early game, and ask for a "
                 "booth away from the bar."],
     "ask": ""},
    {"id": "sports.watch.free_streams",
     "any": ["free site", "free sites", "free stream", "free streams", "illegal stream", "illegal streams",
             "illegal streaming", "pirate", "pirated", "pirating", "free website", "free websites", "free link",
             "free links", "reddit stream", "reddit streams"],
     "also": [["fight", "fights", "ufc", "boxing", "game", "games", "match", "matches", "nfl", "nba", "soccer",
               "football", "f1", "ppv", "pay per view", "super bowl", "world cup"],
              ["legal", "illegal", "allowed", "safe", "okay", "ok", "trouble", "risk", "risky", "law", "fined",
               "arrested", "sued"]],
     "weight": 0.2,
     "answers": ["No: free sites that show paid fights or games without the broadcast rights are illegal, and though "
                 "the authorities mostly go after the people running them, those sites are riddled with malware, fake "
                 "'update' pop-ups and scams. Legal ways to save are a free trial of the official service, splitting "
                 "the pay-per-view with friends at home, or watching at a sports bar."],
     "ask": ""},
    {"id": "sports.fans.autographs",
     "any": ["autograph", "autographs", "get autographs", "getting autographs", "autographs from", "signatures",
             "sign my", "sign a ball", "sign things", "players to sign",
             "get it signed", "get them signed", "get signed"],
     "also": [["game", "games", "player", "players", "stadium", "arena", "ballpark", "practice", "spring training",
               "training camp", "team", "warm ups", "warmups", "dugout", "bench"]],
     "not": ["authentic*", "fake", "fakes", "worth", "value", "sell", "selling", "appraise*", "certificate", "psa",
             "jsa", "beckett", "forged", "forgery", "real", "genuine", "contract", "lease", "document*", "petition*"],
     "weight": 0.2,
     "answers": ["Get there when the gates open and head to the rail near the dugout, bench or tunnel during warm-ups, "
                 "since players usually sign before games rather than after. Bring a ball or card and the right pen (a "
                 "blue ballpoint for baseballs, a Sharpie for cards and jerseys), say please and thank you, and try "
                 "spring training, training camps or team fan fests, where signing is much easier. Players tend to "
                 "pick kids first."],
     "ask": ""},
    {"id": "sports.cycling.nature_breaks",
     "any": ["bathroom", "toilet", "pee", "peeing", "restroom", "nature break", "nature breaks",
             "relieve themselves"],
     "also": [["tour de france", "the tour", "peloton", "giro", "vuelta", "pro cyclists", "professional cyclists",
               "pro riders", "riders", "stage", "stages", "bike race", "bike races", "cycling race", "cycling races"]],
     "not": ["need to pee", "pee a lot", "pee so much", "frequent*", "urinat*"],
     "answers": ["Riders mostly stop together for a 'nature break' on quiet early stretches, and by unwritten rule the "
                 "peloton doesn't attack while the leaders are stopped. Some pee from the bike while coasting with a "
                 "teammate's hand on their back, and since they eat and drink on the move from musettes and team "
                 "cars, stopping is rare."],
     "ask": ""},
    {"id": "sports.fashion.jordans_price",
     "any": ["jordans", "air jordans", "air jordan", "jordan 1s", "jordan 4s", "jordan 11s", "jordan 1", "jordan 4",
             "jordan 11"],
     "also": [["expensive", "cost", "costs", "price", "prices", "pricey", "how much", "overpriced", "resale",
               "afford"]],
     "answers": ["Most Air Jordans retail for about $110 to $230, priced high for the Jordan name and Nike's marketing, "
                 "but the real markups come from scarcity: popular colorways drop in limited runs, and resellers buy "
                 "them up and charge two to ten times retail on sites like StockX and GOAT. To pay retail, enter the "
                 "release raffles on Nike's SNKRS app and at sneaker shops."],
     "ask": ""},
    {"id": "sports.fashion.first_air_jordan",
     "any": ["jordans", "air jordans", "air jordan", "jordan 1", "jordan 1s"],
     "also": [["come out", "came out", "released", "release date", "original", "history", "invented", "what year",
               "when did", "when was", "first air jordan", "first jordan", "first jordans", "first ever"]],
     "not": ["expensive", "price", "cost", "resale"],
     "answers": ["The first Air Jordan, the Air Jordan 1, went on sale in 1985, designed by Peter Moore for Michael "
                 "Jordan's first Nike deal. Nike turned a league warning over the colors of an earlier shoe into its "
                 "famous 'banned' ad, the shoes sold out, and the line became its own Jordan Brand in 1997."],
     "ask": ""},

    # -- playing ---------------------------------------------------------------------------------
    {"id": "sports.swimming.breathing_pattern",
     "any": ["breathe every", "breathing every", "breath every", "every two strokes", "every three strokes",
             "every 2 strokes", "every 3 strokes", "bilateral breathing", "breathe on both sides",
             "breathing pattern", "breathe on one side", "breathing to one side", "breathe to one side"],
     "also": [["swim", "swimming", "freestyle", "front crawl", "stroke", "strokes", "laps", "pool"]],
     "answers": ["Every three strokes, called bilateral breathing, keeps your stroke even and trains both sides, so "
                 "it's the usual goal for laps; every two strokes gives you more air and is fine for hard efforts, "
                 "and many distance racers use it. A good habit is breathing every three in warm-ups and easy sets "
                 "and switching to every two when you need the oxygen."],
     "ask": ""},
    {"id": "sports.swimming.water_in_ear",
     "any": ["water in my ear", "water in his ear", "water in her ear", "water in their ears", "water in your ear",
             "water in my ears", "water in his ears", "water in her ears", "water in ear", "water in the ear",
             "water out of my ear", "water out of his ear", "water out of her ear", "water out of your ear",
             "swimmer's ear", "swimmers ear", "water stuck", "stuck in my ear", "stuck in his ear", "stuck in her ear",
             "stuck in your ear", "stuck in their ears", "stuck in my ears"],
     "also": [["ear", "ears", "swimmer's ear", "swimmers ear"]],
     "answers": ["Tilt the head to that side and gently tug the earlobe while shaking it, or lie on that side for a few "
                 "minutes; a hair dryer on low, held about a foot away, also helps it dry. Drying drops from the "
                 "pharmacy after swims help prevent swimmer's ear (skip them with ear tubes), never use cotton swabs, "
                 "and see a doctor if the ear hurts, itches badly or leaks."],
     "ask": ""},
    {"id": "sports.swimming.chlorine_hair",
     "any": ["chlorine", "chlorinated", "pool water", "chlorine damage"],
     "also": [["hair"]],
     "answers": ["Wet your hair with clean tap water and smooth in a little conditioner before you swim, since hair "
                 "that's already soaked takes up less pool water, then wear a silicone cap. Rinse right after, and "
                 "use a clarifying or swimmer's shampoo once or twice a week to strip chlorine and copper buildup, "
                 "which is also what turns light hair green."],
     "ask": ""},
    {"id": "sports.golf.club_distances",
     "any": ["7 iron", "seven iron", "8 iron", "9 iron", "6 iron", "5 iron", "pitching wedge", "3 wood", "driver",
             "hybrid", "irons"],
     "also": [["how far", "distance", "distances", "yards", "how many yards", "carry"], _GOLF],
     "not": ["car", "cars", "drive", "license", "uber", "taxi", "truck", "bus", "printer", "software", "battery"],
     "answers": ["An average male amateur carries a 7-iron about 140 to 150 yards and a driver about 210 to 230, while "
                 "many women and beginners hit a 7-iron 100 to 120 and a driver 150 to 180; tour pros hit a 7-iron "
                 "about 175. Each club up or down changes it by 10 to 15 yards, so learn your own numbers at the range "
                 "instead of chasing anyone else's."],
     "ask": ""},
    {"id": "sports.nutrition.pasta_night_before",
     "any": ["pasta", "spaghetti", "carb load", "carb loading", "carbo load", "carbo loading"],
     "also": [["night before", "before a game", "before the game", "before his game", "before her game",
               "before a match", "before the match", "before a race", "before the race", "before a meet",
               "before a tournament", "game day", "race day", "pregame", "pre game"]],
     "answers": ["Yes, a normal plate of pasta with some lean protein and vegetables the night before is a good choice, "
                 "since the carbs top up the energy stored in the muscles. Don't overeat or try anything new, keep the "
                 "sauce simple rather than heavy and creamy, then have a light carb breakfast and plenty of water on "
                 "game day."],
     "ask": ""},
    {"id": "sports.recruiting.college",
     "any": ["recruited", "recruit", "recruiting", "recruiters", "scouts", "scout", "noticed by", "get noticed",
             "play in college", "play college", "college team"],
     "also": [["college", "colleges", "university", "ncaa", "d1", "d2", "d3", "division 1", "division one"],
              _SPORTS],
     "not": ["boy scouts", "girl scouts", "scouting trip", "job", "jobs", "employer*", "company", "military", "army"],
     "weight": 0.1,
     "answers": ["Start by freshman or sophomore year: play at the highest level you can, usually a club or travel team "
                 "that goes to college showcase tournaments, and make a short highlight video with your stats and "
                 "grades. Then email coaches at schools that fit both your level and your studies, register with the "
                 "NCAA Eligibility Center, go to their camps, and keep your grades up, since coaches recruit students "
                 "as well as players."],
     "ask": ""},
    {"id": "sports.coaching.coach_yells",
     "any": ["coach yells", "coach yelling", "coach is yelling", "coach yelled", "coach screams", "coach screaming",
             "coach is mean", "coach is harsh", "coach is too hard", "coach keeps yelling", "coach always yells",
             "yells at me", "yelling at me", "screams at me", "yells at my son", "yells at my daughter",
             "yells at the kids", "yelling at the kids", "yells at us", "yelling at us"],
     "also": [["coach", "coaches", "practice", "practices", "game", "games", "team"]],
     "not": ["parent yells", "parents yell", "my boss", "my manager", "my teacher", "my husband", "my wife",
             "my mom", "my dad"],
     "answers": [_coach_yells],
     "ask": ""},
    {"id": "sports.collecting.psa_grading",
     "any": ["psa", "graded", "grading", "get graded", "beckett", "bgs", "sgc", "gem mint", "psa 10"],
     "also": [["card", "cards", "collect", "collecting", "collector", "rookie", "pokemon", "baseball", "slab",
               "slabbed"]],
     "not": ["psa test", "prostate", "blood test", "school", "teacher", "exam", "student", "students", "homework",
             "public service", "announcement", "essay", "paper"],
     "answers": ["PSA (Professional Sports Authenticator) is the biggest card grading company: you send in a card, its "
                 "experts check that it's genuine and grade its condition from 1 to 10, then seal it in a tamper-proof "
                 "plastic slab with a label. A PSA 10 Gem Mint card can sell for many times the price of an ungraded "
                 "one, and grading costs from about $20 to well over $100 a card, depending on its value and how fast "
                 "you want it back."],
     "ask": ""},

    # -- terms people meet while watching ----------------------------------------------------------
    {"id": "sports.rugby.scrum",
     "any": ["scrum", "scrums", "scrummage"],
     "also": [["rugby", "forwards", "pack", "referee", "match", "game", "watch", "watching", "push", "pushing",
               "hooker", "prop", "props"]],
     "not": ["agile", "scrum master", "sprint", "standup", "stand up", "jira", "software", "project", "kanban",
             "certification", "certified"],
     "answers": ["A scrum restarts rugby play after a minor mistake like a knock-on or forward pass: the eight forwards "
                 "on each side bind together and push against the other pack, the scrum-half rolls the ball into the "
                 "tunnel between them, and the hookers try to heel it back to their side. Rugby league scrums have "
                 "six players a side and are barely contested."],
     "ask": ""},
    {"id": "sports.rugby.lineout_lift",
     "any": ["lift", "lifts", "lifting", "lifted", "hoist", "hoisted", "hold up", "holding up", "in the air"],
     "also": [["rugby", "lineout", "line out", "lineouts"]],
     "not": ["weights", "weight lifting", "weightlifting", "gym", "squat*", "bench", "deadlift*", "strength"],
     "answers": ["In a lineout, which restarts play after the ball goes out over the sideline, the hooker throws the "
                 "ball in straight down the middle of two lines of forwards. Teammates lift a jumper by the shorts "
                 "and thighs so they can catch it up to about four meters high before the other side's jumper gets "
                 "there; lifting has been legal since the late 1990s, and it makes winning your own throw far more "
                 "likely."],
     "ask": ""},
    {"id": "sports.tennis.let",
     "any": ["call a let", "calls a let", "called a let", "calling a let", "a let", "let serve", "let call",
             "let cord", "it is a let", "lets in tennis"],
     "also": [["tennis", "umpire", "serve", "serves", "net", "chair umpire", "service box", "pickleball"]],
     "not": ["let down", "let me", "let him", "let her", "let them", "let us", "let my"],
     "weight": 0.15,
     "answers": ["A let means the point is replayed. On a serve it's called when the ball clips the top of the net and "
                 "still lands in the correct service box, and the server gets that serve again; a let is also called "
                 "if something interrupts play, like a ball rolling onto the court. A serve that clips the net and "
                 "lands out is just a fault."],
     "ask": ""},
    {"id": "sports.soccer.false_nine",
     "any": ["false 9", "false nine", "false number 9", "false number nine"],
     "answers": ["A false 9 is a center forward who drops deep into midfield instead of staying up against the "
                 "defenders. That drags a center back out of position or leaves him with no one to mark, opening "
                 "space for wingers and midfielders to run into; Lionel Messi at Barcelona under Pep Guardiola is the "
                 "classic example."],
     "ask": ""},
    {"id": "sports.basketball.man_to_man",
     "any": ["man to man", "man to man defense", "man to man defence", "man defense", "person to person defense"],
     "also": [["defense", "defence", "basketball", "zone", "guard", "guarding", "explain", "mean"]],
     "weight": 0.15,
     "answers": ["In man-to-man defense, each defender guards one specific opponent wherever they go, staying between "
                 "them and the basket, instead of guarding an area as in a zone. It's the standard defense in youth "
                 "and most high school basketball because it teaches footwork and accountability: teammates help when "
                 "someone gets beaten and call out screens so they can switch or fight through them."],
     "ask": ""},
    {"id": "sports.baseball.position_numbers",
     "any": ["scorecard", "score card", "scorebook", "score book", "keep score", "keeping score", "position number",
             "position numbers", "number 6", "numbered 6", "6 4 3"],
     "also": [["baseball", "softball", "shortstop", "inning", "innings", "little league", "mlb", "pitcher",
               "catcher", "double play"]],
     "answers": ["In baseball scoring each position has a number: 1 pitcher, 2 catcher, 3 first base, 4 second base, "
                 "5 third base, 6 shortstop, 7 left field, 8 center field and 9 right field. Shortstop is 6 rather "
                 "than 5 because early shortstops played as a short outfielder, so the numbering went around the "
                 "bases first, which is why a double play from short to second to first is written 6-4-3."],
     "ask": ""},
    {"id": "sports.baseball.glove_break_in",
     "any": ["break in", "breaking in", "broke in", "break it in", "soften", "softening", "stiff"],
     "also": [["glove", "gloves", "mitt", "mitts"]],
     "not": ["shoes", "boots", "cleats", "jeans", "leather jacket", "boxing", "gardening", "winter", "ski",
             "motorcycle", "dish*", "oven mitt*"],
     "answers": ["Play catch with it as much as you can, since that shapes the pocket best. To speed it up, rub a "
                 "little glove conditioner or oil into the leather, put a ball in the pocket, wrap the glove with "
                 "rubber bands or string for a few nights, and keep flexing the fingers and heel. Skip the oven, the "
                 "microwave and soaking it in water, which dry out and crack the leather."],
     "ask": ""},

    # -- Paralympics -----------------------------------------------------------------------------
    {"id": "sports.paralympics.pay",
     "any": ["paralympic", "paralympics", "paralympian", "paralympians"],
     "also": [["paid", "pay", "salary", "salaries", "money", "earn", "earns", "prize money", "make a living",
               "income", "funding", "sponsor", "sponsors", "sponsorship", "bonus", "bonuses"]],
     "weight": 0.2,
     "answers": ["Most Paralympians aren't paid a salary: they fund training through national grants, sponsors and "
                 "their own jobs. Medal bonuses vary by country, and since 2018 the US pays Paralympic medalists the "
                 "same as Olympians, $37,500 for gold, $22,500 for silver and $15,000 for bronze; only a few stars "
                 "make a full living from endorsements."],
     "ask": ""},
    {"id": "sports.paralympics.goalball",
     "any": ["goalball"],
     "answers": ["Goalball is a Paralympic team sport for blind and visually impaired athletes: two teams of three, "
                 "all wearing blackout eyeshades so it's fair, roll a ball with bells inside toward the other side's "
                 "9-meter-wide goal, and defenders dive sideways to block it by sound. The arena has to stay silent "
                 "during play, and games are two 12-minute halves."],
     "ask": ""},
    {"id": "sports.paralympics.winter_sports",
     "any": ["winter paralympics", "winter paralympic", "winter paralympic games"],
     "also": [["sport", "sports", "event", "events", "which", "what", "compete", "competitions"]],
     "answers": ["The Winter Paralympics have six sports: para alpine skiing, para snowboard, para biathlon, para "
                 "cross-country skiing, para ice hockey (played on sleds) and wheelchair curling. The first Winter "
                 "Paralympics were held in Ornskoldsvik, Sweden, in 1976."],
     "ask": ""},
]
