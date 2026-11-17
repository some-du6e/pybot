"""Extension entries (no "names", see pybot/modules/sports.py) that fill the commonest profile
gaps of sports defined in other files (task #77): is it popular and where, its benefits, is it
safe, what age kids can start, common injuries, how long it takes to learn and what it costs. They fill gaps only, so a row's own cell always wins.
Swimming, running and hiking benefits stay with the examples lists (fitness.benefits_*)."""

SPORTS = [
    # ---- is it popular, and where ----
    {"id": "skateboarding",
     "popular": "Yes, skateboarding is hugely popular, with millions of skaters in the US alone and skate parks in most "
                "towns, and it became an Olympic sport at Tokyo 2020. It's especially big in the US, Brazil, Japan and "
                "Australia, and Japan's young skaters have won many of the Olympic golds.",
     "benefits": "Skateboarding builds balance, coordination and leg and core strength, and an hour of cruising and "
                 "practicing is good cardio. It also teaches persistence, since every trick takes many tries, and skate "
                 "parks have a friendly, social scene.",
     "safety": "Skateboarding's risks come mostly from falls: wrist fractures, ankle sprains and head injuries. Always "
               "wear a helmet, add wrist guards and knee and elbow pads while learning, skate in a park rather than in "
               "traffic, and learn to fall by rolling instead of catching yourself with straight arms.",
     "age": "Kids can start skateboarding around 5 or 6 with a helmet and pads, and some begin younger on a smaller "
            "board. Adults can learn too: skate parks have plenty of beginners in their 30s and 40s."},
    {"id": "surfing",
     "popular": "Yes, surfing is popular wherever there are good waves, with an estimated 20 to 35 million surfers "
                "worldwide, and it joined the Olympics at Tokyo 2020. The big surfing nations are the US (especially "
                "California and Hawaii), Australia, Brazil, Indonesia, Portugal and South Africa.",
     "benefits": "Surfing is a full-body workout: paddling builds your shoulders, back and arms, popping up and riding "
                 "work your legs and core, and a long session burns plenty of calories. Time in the ocean is great for "
                 "your mood and stress too.",
     "age": "Kids can start surfing at about 5 to 7 if they're confident swimmers, on a big soft-top board in small, "
            "gentle waves with an instructor. Adults can learn at any age."},
    {"id": "climbing",
     "popular": "Yes, climbing has boomed thanks to indoor gyms: the US alone has more than 600 climbing gyms, sport "
                "climbing joined the Olympics at Tokyo 2020, and bouldering is the fastest-growing style. It's big in "
                "the US, France, Spain, Japan, Austria and the UK.",
     "age": "Kids can start at a climbing gym from about 4 or 5 on easy walls with auto-belays or a parent belaying, "
            "and youth teams often start around 7 or 8. There's no upper limit: plenty of people climb into their 60s "
            "and 70s."},
    {"id": "figure_skating",
     "popular": "Yes, figure skating is one of the most-watched Winter Olympic sports, especially in Japan, Russia, the "
                "US, Canada, South Korea and China, and stars like Yuzuru Hanyu, Kim Yuna and Michelle Kwan drew huge "
                "TV audiences.",
     "benefits": "Figure skating builds leg strength, balance, flexibility and core control, and it's good cardio, "
                 "burning around 300 to 500 calories an hour. Recreational skating is a fun, low-impact workout for "
                 "any age.",
     "safety": "Recreational skating is safe: most injuries are bruises and wrist injuries from falls. Take learn-to-"
               "skate lessons, wear well-fitting skates and gloves, and consider a helmet as a beginner; jumps bring "
               "more ankle and knee strain later.",
     "age": "Kids can start learn-to-skate classes at about 3 or 4, and those who want to compete usually start by 5 "
            "to 7. Adults can learn at any age, and most rinks run adult classes."},
    {"id": "snowboarding",
     "popular": "Yes, snowboarding is one of the most popular winter sports: about a quarter of the people on US ski "
                "slopes ride boards, and it has been an Olympic sport since 1998. It's big in the US, Canada, Japan, "
                "Switzerland and Austria.",
     "benefits": "Snowboarding works your legs, glutes and core for balance, burns roughly 300 to 450 calories an hour "
                 "and improves coordination and flexibility. It's also a fun way to get outside all winter.",
     "safety": "Snowboarding is reasonably safe, but beginners fall a lot and wrist injuries are the most common, so "
               "wear wrist guards and a helmet. Take a lesson, learn to fall onto your forearms or backside rather than "
               "outstretched hands, and stay on runs that match your level.",
     "age": "Most kids are ready to snowboard at about 6 to 8, when they have the leg strength and balance, though some "
            "schools start 4 or 5 year olds on special kids' boards. Adults can learn at any age."},
    {"id": "bowling",
     "popular": "Yes, bowling is one of America's most popular participation sports, with tens of millions of people "
                "bowling at least once a year, and it's big in Japan, South Korea, the UK and Scandinavia. It's a "
                "favorite for leagues, birthday parties and casual nights out.",
     "benefits": "Bowling is a light workout: you walk and swing a heavy ball dozens of times a game, which uses your "
                 "arms, shoulders, legs and core and sharpens hand-eye coordination. Its biggest plus is social, since "
                 "people of any age and ability can play together.",
     "age": "Kids can bowl from about 3 with bumpers, a ball ramp and a light 6 lb ball, and youth leagues start around "
            "5 or 6. Bowling suits every age."},
    {"id": "martial_arts",
     "popular": "Yes, martial arts are popular worldwide: taekwondo alone has tens of millions of practitioners in more "
                "than 200 countries, karate and judo are huge in Japan and Europe, and kids' classes are among the most "
                "popular after-school activities in the US."},
    {"id": "softball",
     "popular": "Yes, softball is one of the most popular team sports for girls and women in the US, played in high "
                "schools and colleges nationwide, and slow-pitch is a huge adult recreational sport. It's also big in "
                "Japan, Australia, Mexico and Canada, and it returns to the Olympics at Los Angeles 2028.",
     "benefits": "Softball builds hand-eye coordination, sprint speed and throwing strength, and fielding keeps you "
                 "agile. It's a social team sport that's easy to pick up, especially slow-pitch for adults.",
     "safety": "Softball is a safe sport: the main risks are being hit by the ball, sliding injuries and shoulder "
               "strain. Batting helmets with face guards, fielder's masks for young players and learning to slide "
               "properly prevent most of them.",
     "age": "Kids usually start with T-ball at 4 to 6 and move to coach-pitch and then fast-pitch softball around 8 to "
            "10. Adults play slow-pitch at any age."},
    {"id": "field_hockey",
     "popular": "Yes, field hockey is one of the world's most played team sports, especially in India, Pakistan, the "
                "Netherlands, Belgium, Australia, Germany and Argentina, and it has been an Olympic sport since 1908. In "
                "the US it's mostly a girls' and women's high school and college sport.",
     "benefits": "Field hockey is great cardio, since players run several kilometers a game in short bursts, and it "
                 "builds speed, agility, leg strength and hand-eye coordination from controlling the ball with the "
                 "stick. It's a strong team-building sport too.",
     "age": "Kids can start field hockey at about 5 to 7 in youth programs, though most US players begin in middle "
            "school around 11 to 13. Adults can play in club and masters leagues."},
    {"id": "water_polo",
     "popular": "Water polo is popular in a handful of countries, especially Hungary, Serbia, Croatia, Italy, Spain, "
                "Greece and Montenegro, where it draws big crowds, and it's one of the oldest Olympic team sports, "
                "played since 1900. In the US it's mainly a high school and college sport, strongest in California.",
     "benefits": "Water polo is one of the toughest workouts in sport: players swim and tread water with the eggbeater "
                 "kick for the whole game, building strength, endurance and cardio fitness with no impact on the "
                 "joints. It also teaches teamwork and quick decisions.",
     "learn_time": "Water polo is hard at first, since you need to be a strong swimmer and tread water for long "
                   "stretches without touching the bottom. Most new players get comfortable in a season of regular "
                   "practice, and strong swimmers pick it up fastest.",
     "age": "Kids can start water polo at about 8 to 10 once they're strong swimmers, and many clubs run splashball "
            "programs for younger kids. Adults can join masters water polo at any age."},
    {"id": "triathlon",
     "popular": "Yes, triathlon has grown into a major participation sport since the 1970s, with millions of people "
                "racing each year, from short sprint races to the Ironman. It's been in the Olympics since 2000, and "
                "the Ironman World Championship in Kona, Hawaii, is its most famous race."},
    {"id": "marathon",
     "popular": "Yes, marathons are hugely popular: more than a million people finish one each year worldwide, and the "
                "biggest, like New York, London, Berlin, Chicago, Boston and Tokyo, each draw tens of thousands of "
                "runners and huge crowds.",
     "safety": "Running a marathon is safe for healthy people who train properly: serious events like cardiac arrest "
               "are very rare, roughly 1 in 100,000 to 200,000 runners. Train for 16 to 20 weeks, get a checkup if you "
               "have heart risks, drink to thirst and don't run through sharp pain."},
    {"id": "wrestling",
     "popular": "Yes, amateur wrestling is one of the oldest and most widespread sports, huge in Iran, Russia, Turkey, "
                "Japan, Mongolia and the US, where it's a major high school and college sport, and it has been in the "
                "modern Olympics since 1896. Pro wrestling like WWE is a separate, scripted show.",
     "benefits": "Wrestling builds strength, power, flexibility and endurance in every part of your body, and it's "
                 "famous for building mental toughness and discipline. Wrestlers also gain body control and balance "
                 "that help in football, MMA and other sports.",
     "safety": "Wrestling is reasonably safe with good coaching: most injuries are sprains, shoulder and knee strains "
               "and skin infections, which clean mats prevent. Wear headgear to protect your ears, learn to fall, and "
               "avoid cutting weight quickly.",
     "age": "Kids can start wrestling at about 5 to 7 in youth clubs, and most join school teams in middle or high "
            "school. Adults can train at clubs or try related sports like judo and jiu-jitsu."},

    # ---- benefits ----
    {"id": "hockey",
     "benefits": "Hockey is a fantastic workout: short, intense shifts of skating build leg power, speed and cardio "
                 "fitness, and stickhandling improves coordination and balance. Kids also learn teamwork and "
                 "resilience, and youth leagues keep body checking out until about 13 or 14."},
    {"id": "rugby",
     "benefits": "Rugby builds strength, speed and endurance, since players sprint, tackle and push in scrums for 80 "
                 "minutes, and it's known for teaching teamwork, discipline and respect for the referee. Touch and tag "
                 "rugby give the same fitness and skills without the contact.",
     "age": "Kids can start tag or touch rugby at about 5 or 6, and tackling is usually brought in gradually between "
            "about 9 and 12, depending on the country's youth rules. Adults can play social or touch rugby at any "
            "age."},
    {"id": "cricket",
     "benefits": "Cricket builds hand-eye coordination, concentration and patience, and bowling and fielding involve "
                 "plenty of sprinting, throwing and catching. It's a sociable sport for all ages, though it's less "
                 "intense than soccer or basketball, so players often add running for fitness.",
     "safety": "Cricket is fairly safe: most injuries are bowlers' back strains and bruises or broken fingers from the "
               "hard ball. Batters and wicketkeepers wear helmets, pads and gloves, and young fast bowlers follow "
               "over limits to protect their backs.",
     "age": "Kids can start at about 5 to 7 with soft-ball programs like England's All Stars Cricket, and move to a "
            "hard ball at around 9 to 11. Adults can join club or social teams at any age."},
    {"id": "skiing",
     "benefits": "Skiing is a great workout for your legs, glutes and core, burning around 300 to 500 calories an hour "
                 "downhill and even more cross-country, and it builds balance and coordination. Being out in the "
                 "mountains lifts your mood too.",
     "safety": "Skiing is about as safe as other active sports, with roughly 2 to 3 injuries per 1,000 skier days, "
               "mostly knee sprains. Take lessons, stick to runs that match your level, wear a helmet, and have a ski "
               "shop set your bindings for your weight and ability.",
     "age": "Kids can start skiing at about 3 or 4 in ski school, and 5 to 7 is ideal for group lessons. Adults can "
            "learn at any age."},
    {"id": "mma",
     "benefits": "MMA training is one of the most complete workouts: striking builds cardio and power, while wrestling "
                 "and jiu-jitsu build strength, flexibility and endurance. Many people train it for fitness and "
                 "self-defense without ever fighting, and it builds discipline and confidence."},
    {"id": "badminton",
     "benefits": "Badminton is excellent cardio: rallies full of quick sprints, lunges and jumps burn about 300 to 450 "
                 "calories an hour and build leg strength, agility, reflexes and hand-eye coordination. It's easy to "
                 "start, social, and gentle enough to play for life.",
     "age": "Kids can start badminton at about 5 to 7 with short rackets, and club programs often begin at 8 to 10. "
            "Adults can pick it up at any age."},
    {"id": "table_tennis",
     "benefits": "Table tennis sharpens your reflexes and hand-eye coordination, keeps you moving with quick footwork "
                 "and is gentle on your joints, so it suits every age. It's also mentally engaging, which is why it's "
                 "popular in programs for older adults.",
     "age": "Kids can start table tennis at about 5 to 7, once they can see over the table, and people keep playing "
            "into their 80s and 90s."},
    {"id": "lacrosse",
     "benefits": "Lacrosse is a fast, running-heavy sport that builds endurance, speed, agility and hand-eye "
                 "coordination from cradling, passing and catching with the stick. It also teaches teamwork, and many "
                 "athletes play it to stay fit for other sports.",
     "safety": "Lacrosse is reasonably safe with the right gear: the boys' game allows contact, with helmets, gloves "
               "and pads, while the girls' game limits contact and uses eye protection. Most injuries are sprains and "
               "bruises, and good coaching on checking keeps it safe.",
     "age": "Kids can start lacrosse at about 5 to 7 in youth programs with soft balls, and body checking for boys "
            "usually begins around 12 or 13. Adults can join rec leagues."},
    {"id": "track",
     "benefits": "Track and field builds speed, power and endurance, and with events from sprints and hurdles to jumps "
                 "and throws, there's one for every body type. It also teaches goal setting, since you can measure your "
                 "progress in every race.",
     "age": "Kids can join running clubs and track programs at about 6 to 8, with fun races and jumping and throwing "
            "games, and usually specialize in events in their teens. Adults can compete in masters athletics at any "
            "age."},

    # ---- is it safe ----
    {"id": "basketball",
     "safety": "Basketball is a safe sport for most people: injuries are mostly ankle sprains, jammed fingers and knee "
               "strains rather than anything serious. Warm up, wear supportive basketball shoes, and use an ankle brace "
               "if you've sprained one before."},
    {"id": "tennis",
     "safety": "Tennis is one of the safer sports: injuries are mostly overuse problems like tennis elbow and shoulder "
               "or wrist strain, plus the odd ankle sprain. Warm up, use a racket and grip size that fit you, learn "
               "good technique, and wear proper court shoes."},
    {"id": "baseball",
     "safety": "Baseball is fairly safe: the biggest risks are overuse elbow and shoulder injuries in young pitchers, "
               "so follow pitch-count limits like Little League's, and being hit by the ball. Batting helmets, "
               "catcher's gear and sliding properly prevent most other injuries."},
    {"id": "volleyball",
     "safety": "Volleyball is a low-risk sport: the common injuries are ankle sprains from landing on someone's foot at "
               "the net, jammed fingers, and shoulder or knee overuse. Good landing technique, ankle braces, knee pads "
               "and a proper warm-up keep players safe.",
     "age": "Kids can start volleyball at about 7 to 9 with lighter balls and lower nets, and club programs usually "
            "begin at 10 to 12. Adults can join rec and beach leagues at any age."},
    {"id": "gymnastics",
     "safety": "Gymnastics is safe with good coaching: a reputable club teaches skills in careful steps, with mats, "
               "spotting and strength work first. Injuries are mostly wrist, ankle and back strains from overuse, so "
               "rest days and speaking up about pain matter."},
    {"id": "swimming",
     "safety": "Swimming is one of the safest sports for your body, with very little impact and few injuries beyond "
               "swimmer's shoulder. The real danger is drowning, so learn to swim well, swim where there's a "
               "lifeguard, never swim alone, and watch children constantly in and near water."},

    # ---- what age ----
    {"id": "golf",
     "age": "Kids can start swinging plastic clubs at 2 or 3, and most are ready for junior lessons with cut-down clubs "
            "at about 5 to 7. There's no upper limit: golf is one of the best sports to keep playing into your 80s."},
    {"id": "boxing",
     "age": "Kids can start boxing fitness and technique classes at about 8 to 10, and amateur competition usually "
            "begins around 10 to 12 with headgear and strict rules. Adults can box for fitness at any age."},
    {"id": "cycling",
     "age": "Most kids learn to ride a bike between about 3 and 7, often starting on a balance bike at 2 or 3, which "
            "makes pedaling easier later. Adults can learn too, with a few sessions on a flat, quiet path."},
    # ---- common injuries ----
    {"id": "snowboarding",
     "injuries": "The most common snowboarding injuries are wrist sprains and fractures from falling onto outstretched "
                 "hands, then shoulder, collarbone and tailbone injuries; knee injuries are rarer than in skiing. Wrist "
                 "guards, a helmet and learning to fall onto your forearms prevent the worst of them."},
    {"id": "surfing",
     "injuries": "Most surfing injuries are cuts and bruises from your own board or fins, plus sprains, shoulder strain "
                 "from paddling and scrapes on reef or rocks. Wear a leash, cover your head when you fall, and pick "
                 "spots that suit your level, checking for rocks and rip currents."},
    {"id": "skateboarding",
     "injuries": "Common skateboarding injuries are wrist sprains and fractures, ankle sprains, scrapes and, more "
                 "seriously, head injuries. A helmet, wrist guards and knee and elbow pads prevent most of them, and "
                 "learning to fall and roll helps a lot.",
     "learn_time": "Most beginners can push, balance and turn within a few sessions, and the ollie, the first real "
                   "trick, usually takes a few weeks to a few months of practice. Skating a few times a week is the "
                   "fastest way to progress.",
     "cost": "Skateboarding is cheap: a good complete board costs about $80 to $150, a helmet and pads $50 to $100, and "
             "skate parks are usually free. Shoes wear out fast, so budget for a new pair every few months if you "
             "skate a lot."},
    {"id": "climbing",
     "aka": ["rock climber", "rock climbers", "boulderer", "boulderers"],
     "injuries": "Climbing injuries are mostly overuse: finger pulley strains, shoulder and elbow tendon problems, plus "
                 "ankle sprains from falling or jumping off boulders. Warm up your fingers, build up slowly, rest "
                 "between hard sessions and land on the pads with bent knees.",
     "learn_time": "You can climb easy routes in your first session, and most people move up several grades in their "
                   "first few months with two or three sessions a week. Technique and finger strength take years to "
                   "build, which is part of the fun."},
    {"id": "martial_arts",
     "injuries": "Most martial arts injuries are bruises, sprained fingers, wrists and ankles, and knee strain from "
                 "kicks and pivots, with grappling arts adding shoulder and elbow strains. Good schools teach falling "
                 "first, spar with control and use mouthguards and pads.",
     "learn_time": "Most beginners learn the basics in a few months and earn a first belt after about 3 to 6 months of "
                   "two or three classes a week. A black belt takes about 3 to 5 years in karate or taekwondo and "
                   "around 10 in Brazilian jiu-jitsu."},
    {"id": "figure_skating",
     "injuries": "Common figure skating injuries are ankle sprains, knee pain such as jumper's knee, hip and back "
                 "strain from jumps and spins, and wrist injuries from falls. Well-fitted skates, strength and "
                 "flexibility work and gradual jump progressions prevent most of them.",
     "cost": "Figure skating gets expensive as you progress: a session of group learn-to-skate classes costs about "
             "$100 to $200, but competitive skaters pay for private coaching, ice time, skates ($300 to $1,000 or "
             "more), costumes and competitions, often over $10,000 a year."},
    {"id": "softball",
     "injuries": "Softball injuries are mostly shoulder and elbow strain from throwing and windmill pitching, ankle and "
                 "knee sprains from base running and sliding, and bruises or fractures from batted balls. Helmets with "
                 "face guards, warming up and good sliding technique prevent most of them.",
     "rules": "Softball is like baseball on a smaller field: the ball is bigger, it's pitched underhand from 43 feet in "
              "fastpitch, and a game lasts seven innings. Fastpitch is the competitive version, while slow-pitch, "
              "with a high, arcing pitch, is the popular recreational game."},
    {"id": "lacrosse",
     "injuries": "Common lacrosse injuries are ankle sprains and knee ligament tears from cutting, bruises and finger "
                 "injuries from stick checks, and concussions, mainly in the boys' contact game. Helmets, gloves, pads "
                 "and good checking technique keep the risk down.",
     "cost": "Lacrosse costs more to start than many sports: a boys' stick, helmet, gloves and shoulder and arm pads "
             "run about $300 to $500 new, while girls need only a stick, goggles and a mouthguard. Rec seasons cost "
             "about $150 to $400, and club teams more."},
    {"id": "cricket",
     "injuries": "Cricket's common injuries are lower-back stress injuries in fast bowlers, hamstring strains from "
                 "sprinting between the wickets, and broken fingers or bruises from the hard ball. Helmets, pads, "
                 "gloves and workload limits for young bowlers prevent most of them."},
    {"id": "track",
     "injuries": "Track and field injuries depend on the event: hamstring strains in sprinters, shin splints and stress "
                 "fractures in distance runners, ankle and knee injuries in jumpers, and shoulder and elbow strain in "
                 "throwers. Gradual training, good spikes and a proper warm-up prevent most of them."},
    {"id": "rowing",
     "injuries": "Rowing's common injuries are lower-back pain, rib stress fractures from heavy training and wrist and "
                 "forearm tendon strain, plus blisters on your hands. Good technique, driving with your legs first, "
                 "core strength and building up gradually prevent most of them."},
    {"id": "wrestling",
     "injuries": "Common wrestling injuries are shoulder and knee sprains, neck strains, cauliflower ear and skin "
                 "infections like ringworm. Headgear, clean mats, showering right after practice and learning to fall "
                 "safely prevent most of them."},
    {"id": "mma",
     "injuries": "MMA injuries are mostly cuts and bruises, hand and foot fractures from striking, and knee and "
                 "shoulder injuries from grappling, plus concussion risk in hard sparring and fights. Gloves, shin "
                 "guards, controlled sparring and tapping early keep most training safe."},

    # ---- how long to learn, what it costs ----
    {"id": "soccer",
     "learn_time": "Soccer is easy to start, since you only need a ball, but hard to master: most beginners pass and "
                   "dribble comfortably after a few months of regular play. Adults catch up fastest by playing "
                   "small-sided games every week and practicing touches against a wall."},
    {"id": "basketball",
     "learn_time": "The basics, dribbling, passing and a layup, take a few weeks, and most beginners feel comfortable "
                   "in pickup games after a few months. A consistent jump shot and court sense take years, so shoot a "
                   "few hundred shots a week.",
     "cost": "Basketball is one of the cheapest sports: a ball costs $20 to $40, outdoor courts are free, and you "
             "mainly need good basketball shoes ($60 to $150). Rec and school leagues usually cost $50 to $200 a "
             "season, while travel or AAU teams can run into the thousands."},
    {"id": "baseball",
     "learn_time": "Baseball is one of the harder sports to learn, since hitting a pitched ball is famously difficult, "
                   "and fielding and the rules take time too. Most beginners get comfortable throwing, catching and "
                   "hitting in a season of regular practice, and batting cages speed that up.",
     "cost": "Baseball is moderately expensive: a youth glove, bat, helmet and cleats cost about $150 to $400, and rec "
             "leagues around $100 to $250 a season. Travel baseball costs far more, often $2,000 to $5,000 a year "
             "with tournaments and travel."},
    {"id": "hockey",
     "learn_time": "Hockey is hard to learn mainly because of skating: most adults need a few months of lessons to "
                   "skate comfortably, then another season to stickhandle and pass on the move. Once you can skate, "
                   "you can join a beginner league."},
    {"id": "volleyball",
     "learn_time": "The basics, passing, setting and serving, take a few weeks, and most beginners enjoy rec games "
                   "within a couple of months. Reading the game and hitting well take a few seasons, and beach "
                   "volleyball is harder still.",
     "cost": "Volleyball is cheap to play casually: a ball costs $20 to $50, and you only need court shoes and knee "
             "pads. Rec leagues are affordable, but competitive youth club volleyball often costs $1,500 to $5,000 "
             "or more a season with travel."},
    {"id": "badminton",
     "learn_time": "Badminton is easy to start, and most people can rally in their first session. Proper grips, "
                   "footwork and shots like the clear and the drop take a few months of regular play, and a club or "
                   "coach helps a lot."},
    {"id": "pickleball",
     "learn_time": "Pickleball is one of the easiest sports to learn: most people pick up the rules and play a real "
                   "game in their first session and feel comfortable within a few weeks. The kitchen rule and the "
                   "soft dinking game take a little longer."},
    {"id": "table_tennis",
     "learn_time": "Table tennis is easy to start, and most people rally in their first session. Spin, a good forehand "
                   "loop and footwork take months of regular practice, and a club with a coach speeds things up."},
    {"id": "gymnastics",
     "learn_time": "Basic skills like forward rolls, cartwheels and handstands take a few months of classes, while "
                   "advanced skills such as back handsprings usually take a year or more of regular training with a "
                   "coach."},
]
