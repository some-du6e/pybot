"""The bot's take on a sport as a hobby: "I want a new pastime, something sporty. What's your view
on tennis?" (format in __init__.py). Every name is loose, so the take answers only in a hobby
context; rules, players and teams stay with the sports module."""

HOBBIES = [
    {"id": "tennis", "loose": ["tennis"],
     "take": "Tennis is a great hobby: it's a full-body workout, you only need one partner, and you can play for life. "
             "Start with beginner lessons or a group clinic at a local club or public courts, and use a light racket "
             "with a large head.",
     "ask": ""},
    {"id": "golf", "loose": ["golf", "golfing"],
     "take": "Golf is a great hobby: it gets you outdoors walking for hours, it's social, and you can keep improving "
             "for decades. Start at a driving range with a few lessons, use rental or secondhand clubs, and play a "
             "short par-3 course before a full round.",
     "ask": ""},
    {"id": "pickleball", "loose": ["pickleball"],
     "take": "Pickleball is a great sporty hobby: it's easy to learn, very social and gentle on the joints, which is "
             "why it has grown so fast. Paddles are cheap, and many parks and rec centers run open play and beginner "
             "clinics.",
     "ask": ""},
    {"id": "martial_arts", "loose": ["martial arts", "karate", "judo", "taekwondo", "jiu jitsu", "brazilian jiu jitsu",
                                     "bjj", "kickboxing", "muay thai", "kung fu", "aikido"],
     "take": "Martial arts are a great hobby: they build fitness, confidence and discipline, and teach you to defend "
             "yourself. Try free trial classes at a few local schools, in styles like Brazilian jiu-jitsu, karate, "
             "judo or kickboxing, and pick the one whose teacher and atmosphere you like.",
     "ask": ""},
    {"id": "boxing", "loose": ["boxing"],
     "take": "Boxing is a great workout hobby: it builds cardio, strength and confidence, and you don't have to spar "
             "to enjoy it. Try a beginner class at a boxing gym, get hand wraps and 12 to 16 oz gloves, and focus on "
             "footwork and technique first.",
     "ask": ""},
    {"id": "skateboarding", "loose": ["skateboarding", "skating", "skateboard"],
     "not": ["ice skating", "figure skating", "roller skating"],
     "take": "Skateboarding is a fun, creative sport: it builds balance and coordination, and skate parks are "
             "welcoming. Start with a complete board from a skate shop, a helmet and wrist guards, and practice "
             "pushing, turning and stopping on smooth, flat ground before ramps.",
     "ask": ""},
    {"id": "surfing", "loose": ["surfing", "learn to surf"],
     "take": "Surfing is an amazing hobby if you live near the coast: it's a great workout and a calming way to spend "
             "time in the ocean. Take a lesson or two at a surf school, start on a big soft-top board in small "
             "waves, and learn surf etiquette and safety.",
     "ask": ""},
    {"id": "basketball", "loose": ["basketball"],
     "take": "Basketball is a great sporty hobby: it's fun cardio, you only need a ball and a hoop, and pickup games "
             "and rec leagues make it social. Practice dribbling, layups and free throws, then join a casual pickup "
             "game or adult league.",
     "ask": ""},
    {"id": "soccer", "loose": ["soccer"],
     "take": "Soccer is a great hobby: it's terrific cardio and very social. Look for a casual adult league or pickup "
             "games at local parks, many of them beginner-friendly, and a pair of turf shoes or cleats is all the gear "
             "you need.",
     "ask": ""},
    {"id": "volleyball", "loose": ["volleyball", "beach volleyball"],
     "take": "Volleyball is a great social sport: rec leagues and beach courts are full of beginners, and the basics "
             "come quickly. Start with a beginner clinic or a coed rec league, and learn to pass, set and serve.",
     "ask": ""},
    {"id": "badminton", "loose": ["badminton"],
     "take": "Badminton is a fun, easy sport to pick up: rallies come quickly, it's great for reflexes and cardio, and "
             "you can play indoors all year. Rackets and shuttles are cheap, and many community centers have drop-in "
             "sessions.",
     "ask": ""},
    {"id": "table_tennis", "loose": ["table tennis", "ping pong"],
     "take": "Table tennis is a great hobby: it's easy to learn, sharpens your reflexes and suits any age. Many "
             "community centers and clubs have tables and drop-in play, and a decent beginner paddle costs about $20 "
             "to $40.",
     "ask": ""},
    {"id": "bowling", "loose": ["bowling"],
     "take": "Bowling is a fun, social hobby: it's easy for beginners, works for any age, and leagues are a great way to "
             "meet people. Use a house ball and shoes to start, aim at the arrows on the lane rather than the pins, "
             "and join a casual league once you're hooked.",
     "ask": ""},
    {"id": "kayaking", "loose": ["kayaking", "canoeing", "paddleboarding", "paddle boarding", "paddling"],
     "take": "Kayaking is a wonderful outdoor hobby: it's calm, a good upper-body workout and lets you explore lakes, "
             "rivers and coastlines. Rent a sit-on-top kayak on a calm lake for your first trips, always wear a life "
             "jacket, and take a basic paddling or safety class.",
     "ask": ""},
    {"id": "skiing", "loose": ["skiing", "ski"],
     "not": ["jet ski", "jet skiing", "water ski", "water skiing"],
     "take": "Skiing is a thrilling hobby and a great way to enjoy the mountains in winter. Take a lesson on your first "
             "day, rent your gear rather than buying it, and stick to green runs until you can turn and stop with "
             "control.",
     "ask": ""},
    {"id": "snowboarding", "loose": ["snowboarding", "snowboard"],
     "take": "Snowboarding is a fun winter hobby: the first two or three days bring plenty of falls, but it clicks "
             "quickly after that. Take a beginner lesson, rent a board and boots, and wear a helmet and wrist guards.",
     "ask": ""},
    {"id": "archery", "loose": ["archery"],
     "take": "Archery is a calm, focused sport: it builds patience and concentration and suits any age. Start with a "
             "beginner class at an archery range, where you can rent a recurve bow before buying your own.",
     "ask": ""},
    {"id": "horse_riding", "loose": ["horseback riding", "horse riding", "riding horses", "equestrian"],
     "take": "Horseback riding is a rewarding hobby: you build balance, core strength and a bond with the horse. Start "
             "with lessons at a reputable riding stable, which provides the horse and tack, and always wear a riding "
             "helmet.",
     "ask": ""},
    {"id": "ice_skating", "loose": ["ice skating", "figure skating", "roller skating"],
     "take": "Skating is a fun hobby for any age, and it builds balance and leg strength. Start at a public rink with "
             "rental skates, and take a beginner group class to learn to glide, stop and fall safely.",
     "ask": ""},
    {"id": "disc_golf", "loose": ["disc golf", "frisbee golf"],
     "take": "Disc golf is a fun, cheap outdoor hobby: most courses are free in public parks, and you only need a "
             "couple of discs. Start with a beginner set of a putter, a midrange and a fairway driver, and play a "
             "short course with friends.",
     "ask": ""},
]
