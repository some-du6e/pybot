"""Extension entries (no "names", see pybot/modules/sports.py) for sports defined in other
files (task #77): what to wear and which muscles it works. They fill gaps only. Without a wear
cell, "What should I wear to play X?" falls back to the sport's equipment cell; late starters
are in late_start.py."""

SPORTS = [
    # ---- what to wear and which muscles it works ----
    {"id": "tennis",
     "wear": "Wear breathable athletic clothes, like shorts or a skirt and a moisture-wicking shirt, and proper tennis "
             "shoes, which have flat, non-marking soles and side support for quick lateral moves; running shoes roll "
             "your ankles more easily. Add a cap, sunglasses and sunscreen for outdoor courts.",
     "muscles": "Tennis works your legs and glutes for the constant sprinting and lunging, your core for rotating "
                "into each shot, and your shoulders, forearms and back for the swing. It's great interval cardio too, "
                "since points come in short bursts."},
    {"id": "golf",
     "wear": "Most courses ask for a collared golf shirt, tailored shorts or trousers (no jeans or gym shorts) and "
             "golf shoes or clean sneakers with soft soles. Add a cap or visor, a glove for your lead hand and a "
             "layer or rain jacket, and check the course's dress code, since private clubs are stricter."},
    {"id": "bowling",
     "wear": "Wear comfortable clothes you can bend and swing in, like jeans or slacks and a T-shirt, and bring "
             "socks, since you'll rent bowling shoes at the alley; street shoes aren't allowed on the approach. "
             "Skip very tight clothes and dangling sleeves or jewelry."},
    {"id": "basketball",
     "wear": "Wear basketball shoes with mid or high-top ankle support and good grip, athletic shorts, a "
             "moisture-wicking shirt or jersey and thick athletic socks. Take off jewelry, and add a mouthguard or "
             "knee pads for hard pickup games.",
     "muscles": "Basketball works your legs, glutes and calves through running, jumping and quick cuts, your core "
                "for balance and changes of direction, and your shoulders and arms for shooting and passing. It's "
                "excellent interval cardio too."},
    {"id": "soccer",
     "wear": "Players wear cleats for the surface (molded studs for grass, flatter turf shoes for artificial turf), "
             "shin guards under long socks, shorts and a moisture-wicking jersey. Goalkeepers add padded gloves, "
             "and jewelry isn't allowed in games.",
     "muscles": "Soccer works your legs hardest: quads, hamstrings, glutes and calves for running, sprinting and "
                "kicking, plus your hip flexors and core for balance and turning. Pros run about 10 to 12 km "
                "(6 to 7 miles) a game, so it's great cardio too."},
    {"id": "baseball",
     "wear": "Players wear baseball pants, a jersey or T-shirt, a cap, molded cleats and long socks, plus a batting "
             "helmet at the plate and a glove in the field. Catchers add a mask, chest protector and shin guards, "
             "and boys usually wear a protective cup."},
    {"id": "boxing",
     "wear": "For a boxing class, wear comfortable workout clothes, like shorts or leggings and a T-shirt or tank "
             "top, with flat, light sneakers or boxing shoes rather than thick-soled running shoes. Bring hand "
             "wraps, gloves (many gyms lend them at first), water and a towel.",
     "muscles": "Boxing is a full-body workout: punches start in your legs and hips, rotate through your core and "
                "finish with your shoulders, chest and arms, while footwork works your calves and thighs. It's "
                "intense cardio as well."},
    {"id": "cycling",
     "wear": "Wear padded cycling shorts, which make longer rides far more comfortable, a moisture-wicking jersey or "
             "top, and a helmet every time. Add gloves, sunglasses and bright or reflective layers so drivers see "
             "you, and a light rain jacket in changeable weather; for short casual rides, any sportswear is fine.",
     "muscles": "Cycling works your legs most: the quadriceps push the pedals down, while your glutes, hamstrings "
                "and calves help through the rest of the stroke. Your core holds you steady, and climbing out of the "
                "saddle adds work for your arms and shoulders."},
    {"id": "skiing",
     "wear": "Dress in three layers: a moisture-wicking base layer (no cotton), a fleece or light down mid-layer, "
             "and a waterproof jacket and ski pants. Add one pair of thin ski socks, waterproof gloves or mittens, "
             "goggles, a neck gaiter and a helmet, which you can rent along with your skis.",
     "muscles": "Skiing works your quadriceps hardest, along with your glutes, hamstrings and calves holding the "
                "bent-knee stance, and your core for balance and turning. Cross-country skiing adds a big upper-body "
                "workout from the poles."},
    {"id": "snowboarding",
     "wear": "Dress in layers: a moisture-wicking base layer, a fleece mid-layer and a waterproof jacket and pants; "
             "beginners sit in the snow a lot, so waterproof pants matter. Add thin snow socks, waterproof gloves, "
             "goggles, a helmet and wrist guards, which prevent the most common beginner injury."},
    {"id": "swimming",
     "wear": "For lap swimming, wear a snug athletic swimsuit, like a one-piece or jammers, with goggles and a swim "
             "cap if you have long hair or the pool requires one. Baggy board shorts create drag, and flip-flops, a "
             "towel and a water bottle complete your bag.",
     "muscles": "Swimming works almost every major muscle: your lats, shoulders and arms pull you through the water, "
                "your core keeps your body flat, and your glutes and legs power the kick. Freestyle and butterfly hit "
                "the back and shoulders hardest, while breaststroke works the chest and inner thighs more."},
    {"id": "martial_arts",
     "wear": "For your first classes, wear comfortable workout clothes like a T-shirt and sweatpants or shorts with "
             "no zips or buttons, and expect to train barefoot. Later you'll buy a uniform: a gi for karate, judo "
             "and jiu-jitsu or a dobok for taekwondo, while kickboxing and Muay Thai use shorts and a T-shirt."},
    {"id": "gymnastics",
     "wear": "Gymnasts wear a fitted leotard, or snug shorts and a T-shirt for boys and beginners, and train "
             "barefoot. Tie long hair back, take off all jewelry, and avoid baggy clothes that catch on the "
             "equipment."},
    {"id": "volleyball",
     "wear": "Wear court shoes with gum soles and good ankle support, athletic shorts or spandex, a moisture-wicking "
             "shirt and knee pads, which save your knees on digs. For beach volleyball you play barefoot in a "
             "swimsuit or shorts, with sunglasses and sunscreen."},
    {"id": "figure_skating",
     "wear": "Wear warm, flexible layers you can move in, like leggings and a fleece, with thin socks under your "
             "skates and gloves to protect your hands when you fall. Skip jeans, which turn cold and stiff when wet, "
             "and beginners can wear a helmet."},
    {"id": "climbing",
     "wear": "Wear stretchy clothes you can lift your legs in, like leggings or climbing pants and a T-shirt or tank "
             "top, with climbing shoes, which gyms rent. Avoid baggy tops that hide your feet and anything that "
             "snags, and tie back long hair.",
     "muscles": "Climbing works your back, forearms, fingers and biceps for pulling, your core for keeping close to "
                "the wall, and your legs, which should do most of the pushing. Good climbers use their legs more than "
                "their arms, which saves their grip."},
    {"id": "surfing",
     "wear": "In warm water, a swimsuit with a rash guard is enough, and the rash guard stops the board rubbing your "
             "chest. In cooler water you need a wetsuit: about 3/2 mm for water around 60 to 65 °F (16 to 18 °C) and "
             "4/3 mm or thicker below that, with booties and a hood in cold seas.",
     "muscles": "Paddling works your shoulders, back and arms hardest, which is why surfing builds such a strong upper "
                "body, while popping up uses your chest, triceps and core. Riding the wave works your legs, glutes and "
                "core for balance."},
]
