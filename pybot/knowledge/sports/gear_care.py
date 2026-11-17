"""Gear care and lessons, as extension cells (see docs/sports.md, extension files).

`maintenance`: "How often should I replace my running shoes?", "When should I restring my racket?",
"How do I take care of my hockey skates?". The module's GENERIC answer covers sports without a cell.
`lessons`: "I'm going skiing for the first time. Do I need lessons?", "Should I take golf lessons?".
Also a few single asks that no aspect holds: golf's 14-club rule, shin guards, fighting in hockey,
and how long a horse race is.
"""

SPORTS = [
    {"id": "running",
     "maintenance": "Replace running shoes every 300 to 500 miles (500 to 800 km), about every four to six months if "
                    "you run 20 miles a week, or sooner if the midsole feels flat or new aches appear. Rotating two "
                    "pairs makes each last longer, and let them air-dry away from heaters."},
    {"id": "tennis",
     "maintenance": "A common rule is to restring as many times a year as you play per week, so twice a week means "
                    "twice a year, and sooner with polyester strings, which go dead after about 10 to 20 hours of "
                    "play. Replace the overgrip whenever it gets slick, often every few sessions.",
     "lessons": "Yes, a few lessons are worth it: a coach gets your grip, footwork and swing right from the start, "
                "which is much easier than fixing bad habits later. Group clinics at a club or park are affordable, "
                "and playing with people at your level between lessons speeds things up."},
    {"id": "golf",
     "maintenance": "Regrip your clubs about once a year or every 40 rounds, or when the grips feel hard, shiny or "
                    "slippery. Brush the grooves clean during a round, dry your clubs after wet rounds, and keep "
                    "headcovers on your woods.",
     "lessons": "A few lessons early on help a lot: a pro sets up your grip, stance and swing basics so you don't "
                "groove bad habits. Group clinics are cheap, and range practice between lessons, starting with "
                "short irons, is where you'll improve.",
     "skills": [([r"how many clubs", r"14 clubs", r"(maximum|max|limit) (number of )?clubs",
                  r"clubs (can|do|should|may) (you|i|we|a golfer|golfers|players) (carry|have|bring|use|take)"],
                 "The rules let you carry up to 14 clubs. A typical set is a driver, a 3-wood, a hybrid or two, irons "
                 "from about 5 to 9, a pitching wedge, a sand wedge and a putter, and beginners can start with a half "
                 "set of 7 or 8.")]},
    {"id": "cycling",
     "maintenance": "Check your chain with a chain checker every month or so and replace it at 0.5% wear on 11- and "
                    "12-speed bikes, usually every 2,000 to 3,000 miles, since a worn chain also wears out the "
                    "cassette. Clean and lube it every 100 to 200 miles or after wet rides, check tire pressure "
                    "before every ride, and get a full tune-up about once a year."},
    {"id": "hockey",
     "maintenance": "Sharpen your skates about every 10 to 15 hours on the ice, or sooner if they slide out on turns "
                    "or you hit something hard. Dry the blades after every skate, use soft guards only for storage, "
                    "and air out your gear after each game so it doesn't rot or smell.",
     "skills": [([r"fight\w*", r"fisticuffs", r"enforcers?", r"drop(s|ping)? the gloves"],
                 "Fighting has long been tolerated in hockey as a way for players, often called enforcers, to answer "
                 "dirty hits, protect star teammates and shift momentum. In the NHL it draws a five-minute major "
                 "penalty rather than an ejection, but it's banned in the Olympics and college hockey and has become "
                 "much rarer since the 2000s.")]},
    {"id": "skiing",
     "maintenance": "Wax your skis every four to six days on snow, or when the bases look dry and white, and have the "
                    "edges tuned every 10 to 15 days or when they stop gripping on ice. Dry them after skiing and "
                    "store them somewhere cool and dry, with a coat of storage wax over the summer.",
     "lessons": "Yes, take a lesson on your first day: a two-hour group lesson teaches you to stop with a snowplow "
                "(the pizza), turn and ride the lift safely, which is hard to work out alone. Many resorts sell "
                "beginner packages that bundle the lesson, rental gear and a lift ticket for the beginner area."},
    {"id": "snowboarding",
     "maintenance": "Wax your snowboard every four to six days on snow, or when the base looks dry and white, and "
                    "have the edges tuned every 10 to 15 days. Dry it after riding, check your binding screws now and "
                    "then, and store it somewhere cool and dry with a coat of wax over the summer.",
     "lessons": "Yes, take a lesson for your first day or two: snowboarding has a harder start than skiing, and an "
                "instructor teaches you to stand, use your edges, stop and fall safely. Beginner packages often "
                "include the lesson, board and boot rental and a lift ticket."},
    {"id": "surfing",
     "maintenance": "Rinse your board and wetsuit in fresh water after every surf, rewax the deck every few sessions "
                    "and strip and redo the wax every few months, and keep the board out of hot cars and direct sun, "
                    "which can damage it.",
     "lessons": "Yes, a lesson is the fastest and safest way to start: an instructor picks a gentle beach, gives you "
                "a big soft-top board and teaches you to paddle, pop up and read the waves and the safety rules. "
                "Most people stand up in their first two-hour lesson."},
    {"id": "swimming",
     "maintenance": "Rinse your swimsuit and goggles in cool fresh water after every swim and let them air-dry out of "
                    "the sun, since chlorine wears out fabric and seals. A suit lasts a few months of regular "
                    "training, and goggles need replacing when the straps or seals give out.",
     "lessons": "Yes, adult swim lessons are the quickest way to learn, especially if you're nervous in water: an "
                "instructor teaches floating, breathing and a basic stroke in a few weeks. Many pools run adult "
                "beginner classes in small groups."},
    {"id": "climbing",
     "maintenance": "Brush and dry your shoes after sessions and get them resoled when the rubber at the toe wears "
                    "thin. Retire a rope after a big fall over a sharp edge, if the sheath is damaged, or after about "
                    "five years of occasional use, and check your harness for fraying.",
     "lessons": "For indoor bouldering you can start after a short gym safety briefing, but for roped climbing take "
                "an intro or belay class, usually an hour or two, to learn the knots and belaying before you climb "
                "with a partner."},
    {"id": "baseball",
     "maintenance": "Condition a leather glove with a little glove oil once or twice a season, not more, since too "
                    "much makes it heavy and floppy. Keep a ball in the pocket and wrap it for storage, let it "
                    "air-dry if it gets wet, and retire bats that are cracked or dented."},
    {"id": "soccer",
     "maintenance": "Knock the mud off your cleats after every game, stuff them with newspaper to dry away from heat, "
                    "and replace them when the studs wear down or the sole starts to split, usually after a season or "
                    "two. Wash shin guards and socks after each use.",
     "skills": [([r"shin ?guards?", r"shin pads?"],
                 "Shin guards protect your shinbones from kicks and studs, which is why the rules make them "
                 "compulsory in matches. Wear them under your socks, covering most of the shin with the bottom edge "
                 "just above the ankle bone, and pick the size by your height.")]},
    {"id": "basketball",
     "maintenance": "Basketball shoes usually last about a season of regular play, roughly 100 to 150 hours on court; "
                    "replace them when the grip or cushioning fades or your ankles feel less supported. Keep a pair "
                    "just for indoor courts so the soles stay grippy."},
    {"id": "boxing",
     "maintenance": "Wipe and air out your gloves after every session and put deodorizers or newspaper inside, since "
                    "sweat breaks down the padding. With regular training, replace gloves every year or two when the "
                    "padding gets thin, and wash your hand wraps after every use."},
    {"id": "american_football",
     "maintenance": "Air-dry your helmet and pads after every session and wash practice gear regularly. Have helmets "
                    "inspected and reconditioned every year or two, and retire one after about 10 years, or at once "
                    "if the shell cracks."},
    {"id": "horse_racing",
     "dimensions": "Flat races usually run from 5 furlongs to about 1 1/2 miles (a furlong is an eighth of a mile) "
                   "and take one to three minutes. The Kentucky Derby is 1 1/4 miles and takes about two minutes, "
                   "with Secretariat's 1973 record of 1:59.40 still standing, while the Grand National steeplechase "
                   "is about 4 1/4 miles."},
]
