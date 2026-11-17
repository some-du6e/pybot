"""Everyday asks the sets file under school subjects (health and hygiene, community, time,
astronomy, language, seasons): practical requests rather than textbook facts, like a skincare
routine, a small cut, finding local events, stargazing or practicing English.

Answer first, two to four sentences; offers of help ("Can you help me with my grammar?") say
yes and ask for the material, since the reply can't do the task without it."""

_PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets"]
_YOUNG = ["baby", "babies", "newborn", "infant", "toddler", "my son", "my daughter", "my kid", "my child"]

ENTRIES = [
    # ---- language ----
    {"id": "school.language.practice_english",
     "any": ["help me practice", "practice with me", "practice my english", "practice english", "practise english",
             "practise my english", "practice speaking english", "help me with my english", "help with my english",
             "improve my english"],
     "also": [["english", "language", "spanish", "french", "german", "speaking", "conversation"]],
     "not": ["public speaking", "presentation*", "interview", "essay", "math", "piano", "guitar", "toddler", "baby"],
     "answers": ["Sure! Tell me a little about yourself or your day in English, or pick a topic like food, travel or "
                 "your favorite show, and I'll reply and point out anything worth fixing. Outside our chats, a "
                 "conversation partner on Tandem or HelloTalk, shows with English subtitles and reading out loud "
                 "all build speaking fast. What would you like to start with?"]},
    {"id": "school.language.check_grammar",
     "any": ["help me with my grammar", "help with my grammar", "help me with grammar", "check my grammar",
             "fix my grammar", "correct my grammar", "improve my grammar", "grammar help", "my grammar is bad",
             "my grammar is not good", "better at grammar", "improve grammar"],
     "answers": ["Of course! Paste a sentence or paragraph you're unsure about and I'll correct it and explain each "
                 "fix. The most common trouble spots are verb tenses, subject-verb agreement (\"she walks,\" not "
                 "\"she walk\"), commas, and mix-ups like their, there and they're, so those are worth reviewing "
                 "first."]},
    {"id": "school.language.learn_sign_language",
     "any": ["learn sign language", "learning sign language", "learn asl", "learning asl", "learn american sign language",
             "learn bsl", "learn british sign language", "start sign language", "sign language classes",
             "sign language class", "teach myself sign language"],
     "not": ["baby sign*", "toddler", "infant"],
     "answers": ["Start with the fingerspelling alphabet and 50 to 100 everyday signs, like hello, thank you, family "
                 "and food, using free lessons such as Lifeprint (ASL University) or an app like SignSchool. A class at "
                 "a community college or Deaf center adds feedback on your handshapes, and practicing with Deaf "
                 "signers helps most. Learn your country's sign language: ASL in the US, BSL in the UK."]},
    # ---- astronomy ----
    {"id": "school.space.start_astronomy",
     "any": ["get started in astronomy", "get into astronomy", "start with astronomy", "get started with astronomy",
             "beginner astronomy", "astronomy for beginners", "start stargazing", "go stargazing", "stargazing tips",
             "tips for stargazing", "stargazing", "best way to see the stars", "see the stars better",
             "look at the stars", "learn the constellations", "find constellations", "amateur astronomy",
             "best way to get started", "how do i start"],
     "also": [["astronomy", "stargazing", "stars", "constellations", "night sky", "telescope", "planets"]],
     "not": ["hotel", "rating", "movie", "film", "michelin", "astrology", "horoscope", "zodiac", "buy a telescope",
             "which telescope", "best telescope"],
     "answers": ["Start with just your eyes and a free app like Stellarium or SkyView to learn the bright stars, the "
                 "planets and a few constellations like Orion and the Big Dipper. Pick a clear night away from city "
                 "lights, give your eyes 20 minutes to adjust, and use a red flashlight so you keep your night vision. "
                 "A pair of 10x50 binoculars shows far more before you buy a telescope, and local astronomy clubs host "
                 "free viewing nights."]},
    {"id": "school.space.planets_naked_eye",
     "any": ["planets without a telescope", "see planets with", "planets with the naked eye", "planets with my eyes",
             "see other planets", "planets can you see", "planets can we see", "planets visible", "see a planet",
             "see planets", "planets in the night sky", "planet in the night sky"],
     "also": [["see", "visible", "spot", "find", "look"]],
     "not": ["movie", "film", "show", "museum", "planetarium"],
     "answers": ["Yes: five planets are easy to see without a telescope, Mercury, Venus, Mars, Jupiter and Saturn. "
                 "They look like bright stars that shine steadily instead of twinkling, and they slowly shift against "
                 "the background stars over weeks. Venus is the brightest, often low in the west after sunset or the "
                 "east before dawn; a sky app shows where each one is tonight."]},
    {"id": "school.space.sunlight_travel_time",
     "any": ["light from the sun to reach", "light from the sun to get", "sunlight to reach", "sunlight to get to",
             "light to reach earth", "light to get to earth", "light from the sun take", "sun's light to reach",
             "light from the sun travel", "sunlight take to"],
     "also": [["how long", "how many minutes", "how much time", "how fast", "take"]],
     "answers": ["Sunlight takes about 8 minutes and 20 seconds to reach Earth, crossing about 150 million km at "
                 "roughly 300,000 km per second. So when you look at the Sun, you see it as it was 8 minutes ago; "
                 "light from the Moon takes just over a second."]},
    # ---- time ----
    {"id": "school.time.punctual",
     "any": ["always late", "always running late", "be more punctual", "be on time", "stop being late",
             "being late all the time", "chronically late", "late for everything", "always late for", "keep being late",
             "late all the time", "more punctual", "never on time"],
     "not": ["period", "bus", "train", "flight", "package", "delivery", "rent", "bill*", "payment*", "baby",
             "toddler", "my son", "my daughter", "my kid", "partner", "husband", "wife", "boyfriend", "girlfriend",
             "friend is always", "coworker*", "employee*"],
     "answers": ["Work out how long things really take by timing your routine for a few days, since most late people "
                 "underestimate by 25% or more. Then plan backward from when you need to arrive, add a 10 to 15 minute "
                 "buffer, and set an alarm for when to leave, not just when to start getting ready. Laying out what "
                 "you need the night before removes the usual last-minute scramble."]},
    {"id": "school.time.wake_up_on_time",
     "any": ["waking up on time", "wake up on time", "trouble waking up", "hard to wake up", "struggle to wake up",
             "can not wake up", "cannot wake up", "keep oversleeping", "oversleep", "hit snooze", "hitting snooze",
             "snooze button", "get up on time", "getting up on time", "wake up earlier", "get up earlier"],
     "not": _PETS + _YOUNG + ["middle of the night", "at night", "3am", "3 am", "4am", "wakes me up", "wake me up at",
                              "teen*", "kids", "children", "routine"],
     "answers": ["Keep the same wake-up time every day, weekends included, and work back to a bedtime that gives you 7 "
                 "to 9 hours. Put the alarm across the room so you have to get up, skip the snooze, and get bright "
                 "light right away, by opening the curtains or stepping outside. Cutting screens and caffeine late in "
                 "the day makes mornings much easier."]},
    # ---- health and hygiene ----
    {"id": "school.health.skincare_routine",
     "any": ["skincare routine", "skin care routine", "skincare", "skin care", "keep my skin healthy",
             "keep skin healthy", "healthy skin", "take care of my skin", "care for my skin", "good skin",
             "clear skin", "glowing skin"],
     "also": [["routine", "how", "what", "tips", "beginner", "beginners", "start", "basic", "simple", "best", "good",
               "keep", "healthy", "should i"]],
     "not": _PETS + _YOUNG + ["acne", "pimple*", "eczema", "psoriasis", "rash", "rosacea", "mole*", "cancer",
                              "tattoo", "sunburn", "burn", "wound", "cut", "scar*", "brand*", "buy", "products for men"],
     "answers": ["Keep it to three steps: a gentle cleanser morning and night, a moisturizer that suits your skin (a "
                 "light gel for oily skin, a richer cream for dry), and broad-spectrum SPF 30 sunscreen every morning, "
                 "which does more than any other product. Add one thing at a time, like a retinol at night, and give "
                 "it a few weeks. Sleep, water and not picking at spots help too."]},
    {"id": "school.health.small_cut",
     "any": ["small cut", "minor cut", "a cut on my", "cut my finger", "cut my hand", "cut myself",
             "scraped my", "scraped knee", "clean a cut", "clean a wound", "treat a cut", "care of a cut",
             "care of a small cut", "paper cut"],
     "not": _PETS + ["hair", "haircut", "cut hair", "cut back", "cut down", "cut out", "cut the", "cut my losses",
                     "cutting board", "budget", "costs", "grass", "lawn", "tree", "meat", "onion*", "deep", "stitches",
                     "won't stop bleeding", "glass in", "bite", "rusty", "nail"],
     "answers": ["Wash your hands, then rinse the cut under clean running water and gently clean around it with soap. "
                 "Press with a clean cloth or gauze for a few minutes to stop the bleeding, put on a thin layer of "
                 "petroleum jelly, and cover it with a bandage you change daily. See a doctor if it's deep or gaping, "
                 "keeps bleeding after 10 minutes of pressure, or turns red, hot and swollen."]},
    {"id": "school.health.share_towels",
     "any": ["share towels", "sharing towels", "share a towel", "sharing a towel", "share my towel", "share bath towels",
             "share a toothbrush", "sharing a toothbrush", "share toothbrushes", "share razors", "share a razor",
             "share combs", "share a hairbrush", "share hairbrushes"],
     "answers": ["It's best not to. Damp towels, toothbrushes, razors and hairbrushes can carry bacteria, fungi and "
                 "viruses from one person to another, spreading things like colds, athlete's foot, pinkeye and skin "
                 "infections. Give everyone their own, hang towels to dry fully between uses, and wash them every three "
                 "or four uses in warm water."]},
    {"id": "school.health.body_odor",
     "any": ["body odor", "body odour", "sweat a lot", "sweaty armpits", "armpits smell", "underarm odor",
             "underarms smell", "smelly armpits", "stop sweating so much", "smell of sweat", "sweat smell",
             "smelly feet", "feet smell", "feet stink"],
     "not": _PETS + _YOUNG + ["house", "room", "car", "fridge", "clothes smell", "washing machine", "drain", "carpet",
                              "couch", "breath", "dog", "shoes smell", "gym bag", "towel", "laundry"],
     "answers": ["Shower daily with soap, focusing on armpits, groin and feet, and dry well. Put antiperspirant on at "
                 "night, when sweat glands are quiet, so it works through the next day, and wear breathable cotton or "
                 "moisture-wicking fabrics, washing them after each wear. If you sweat heavily even when cool, a "
                 "doctor can help, since prescription antiperspirants and treatments for hyperhidrosis work well."]},
    {"id": "school.health.dry_hands",
     "any": ["dry hands", "hands get dry", "hands are dry", "hands so dry", "cracked hands", "hands cracking",
             "chapped hands", "hands are cracking", "dry skin on my hands", "rough hands", "hands from washing"],
     "not": _PETS + ["dry my hands", "dry your hands", "hand dryer", "air dryer", "paper towel"],
     "answers": ["Wash with lukewarm rather than hot water and a gentle, fragrance-free soap, pat your hands dry, and "
                 "rub in a thick hand cream or ointment right after every wash, while the skin is still a little damp. "
                 "Wear gloves for dishes and cleaning and in cold wind, and at night try a layer of petroleum jelly under "
                 "cotton gloves. See a doctor if the cracks bleed or don't heal."]},
    # ---- community ----
    {"id": "school.community.get_involved",
     "any": ["get involved in the community", "get involved in my community", "get involved in the local community",
             "get involved locally", "involved in my new town", "involved in my new community", "join the community",
             "become part of the community", "feel part of the community", "meet people in my new town",
             "meet people in a new town", "meet people in my new city", "moved to a new town", "moved to a new city",
             "new to the area", "new in town", "settle into a new town"],
     "also": [["community", "involved", "meet people", "make friends", "friends", "join", "belong", "connected",
               "lonely", "neighbors", "neighbours"]],
     "not": ["school for my", "kids", "child", "toddler", "teen*", "job", "work", "doctor", "dentist", "moving company",
             "movers", "pack", "packing"],
     "answers": ["Start where locals already gather: library events, farmers markets, town festivals and the community "
                 "center's classes. Volunteering, at a food bank, animal shelter or park clean-up, is the fastest way to "
                 "meet people with shared values, and clubs or Meetup groups for a hobby, sport or faith community give "
                 "you regular faces. Nextdoor and local Facebook groups list what's on."]},
    {"id": "school.community.find_events",
     "any": ["events in my community", "events in my area", "events near me", "local events", "community events",
             "events in my town", "events in my city", "what is happening in my town", "things happening in my area",
             "find out about events", "find local events", "events going on", "what is going on in my town",
             "events in the community"],
     "also": [["find", "find out", "how", "where", "look", "know about", "hear about", "learn about", "keep up"]],
     "not": ["this weekend", "tonight", "today", "tomorrow", "plan an event", "organize an event", "host", "venue",
             "wedding", "birthday"],
     "answers": ["Check your city or town's website and the public library's calendar first, since they list free "
                 "talks, classes and festivals. Local Facebook groups, Nextdoor, Eventbrite and Meetup cover the rest, "
                 "and bulletin boards in cafés, libraries and community centers still carry plenty. Signing up for "
                 "your town's newsletter puts it all in your inbox."]},
    {"id": "school.community.library_services",
     "any": ["services does a library", "services does the library", "library offer", "libraries offer",
             "what can you do at a library", "what can i do at the library", "what can you do at the library",
             "services at the library", "library services", "what does a library have", "library provide",
             "libraries provide"],
     "not": ["code", "python", "software", "programming"],
     "answers": ["Besides lending books, e-books and audiobooks, most public libraries offer free internet and "
                 "computers, printing and scanning, movies and music, story times and homework help, job, computer "
                 "and English classes, quiet study rooms, and often museum passes or tools to borrow. A library card "
                 "is free for residents, and many apps like Libby let you borrow e-books from home."]},
    {"id": "school.community.report_problem",
     "any": ["report a pothole", "report potholes", "report a broken streetlight", "report a street light",
             "report a streetlight", "report graffiti", "report illegal dumping", "report a problem to the city",
             "report it to the city", "fix the pothole", "pothole on my street", "pothole in my street",
             "broken streetlight", "street light is out", "streetlight is out", "report a fallen tree"],
     "answers": ["Report it to your city or town's public works department: most have an online form, an app or a 311 "
                 "phone line for potholes, broken streetlights, graffiti and dumped trash. Give the exact location, "
                 "with a nearby address or cross street and a photo if you can, and note the reference number so you "
                 "can follow up."]},
    {"id": "school.community.cleanup",
     "any": ["neighborhood clean up", "neighborhood cleanup", "neighbourhood clean up", "community clean up",
             "community cleanup", "organize a clean up", "organize a cleanup", "organise a clean up", "litter pick",
             "litter picking", "park clean up", "park cleanup", "beach clean up", "beach cleanup", "street clean up",
             "clean up my neighborhood", "clean up the neighborhood", "clean up the park"],
     "not": ["after a party", "after the party", "my room", "my house", "kitchen", "computer", "phone", "storage"],
     "answers": ["Pick a spot and a date, then check with your city's parks or public works department, which often "
                 "lends free gloves, bags and grabbers and will haul the bags away. Invite neighbors through Nextdoor, "
                 "flyers or a local group, plan two hours with a clear meeting point, and bring water and a first-aid "
                 "kit. A photo of the before and after makes the next one easier to fill."]},
    {"id": "school.community.safer_neighborhood",
     "any": ["make my neighborhood safer", "make our neighborhood safer", "make the neighborhood safer",
             "neighborhood safer", "neighbourhood safer", "make my community safer", "make our community safer",
             "safer neighborhood", "keep my neighborhood safe", "keep our neighborhood safe"],
     "answers": ["Get to know your neighbors, since people who know each other notice what's out of place, and start "
                 "or join a neighborhood watch or group chat. Report broken streetlights and abandoned cars to the "
                 "city, keep porch lights on and bushes trimmed, and ask the local police for a free safety check. "
                 "Busy, cared-for streets with events and clean-ups tend to be safer too."]},
    # ---- seasons ----
    {"id": "school.seasons.tired_in_winter",
     "any": ["tired in winter", "tired in the winter", "sleepy in winter", "sleepy in the winter", "more tired in winter",
             "tired when it is cold", "low energy in winter", "winter fatigue", "lazy in winter", "tired during winter",
             "tired in the dark months", "sluggish in winter", "winter blues", "winter tiredness"],
     "not": _PETS + _YOUNG,
     "answers": ["Shorter, darker days are the main reason: less daylight makes your body release the sleep hormone "
                 "melatonin earlier and longer, and you get less vitamin D. Get outside in the morning light, even on "
                 "cloudy days, keep moving, and keep a regular sleep schedule. If the low mood or tiredness is strong "
                 "every winter, it may be seasonal affective disorder, which a doctor can treat, often with a light "
                 "box."]},
]
