"""Yes/no verdicts for travel, transport, entertainment, hobbies, music and sports topics
(format in __init__.py)."""

_ALONE = "alone|by myself|on my own|solo|without friends|without anyone"

YESNO = {
    "travel.ski": {
        "hard": "Not really with a lesson: most beginners can ride the easy green runs after one to three days of "
                "lessons. Snowboarding is harder for the first few days but often clicks faster after that.",
        "safe": "Generally, yes: skiing is about as safe as other active sports, with roughly 2 to 3 injuries per "
                "1,000 days on the slopes. Take a lesson, wear a helmet, stick to runs that match your level and stop "
                "when you're tired.",
    },
    "travel.solo": {
        "safe": "Generally, yes: millions of people travel solo every year. Pick well-reviewed stays in central areas, "
                "share your plans with someone at home, keep copies of your documents and arrive somewhere new in "
                "daylight.",
        "normal": "Yes, solo travel is very common now, and it's a great way to set your own pace and meet people. "
                  "Hostels, walking tours and cooking classes make it easy to find company when you want it.",
        "idea": "Yes, solo travel is a great way to set your own pace, meet people and build confidence. Start with an "
                "easy, well-traveled destination, book your first nights ahead and share your plans with someone at "
                "home.",
    },
    "travel.documents": {
        "need:passport*": "Yes, for almost any international trip you need a valid passport, and many countries want "
            "it valid for 6 months past your return date. A few short hops between neighbors, like within the EU for "
            "EU citizens, accept a national ID card.",
        "need:visa*": "It depends on your passport and where you're going: many countries let tourists in visa-free for "
            "up to 90 days, others need an e-visa or an online travel authorization. Check the official government "
            "site of the country you're visiting.",
    },
    "travel.insurance": {
        "worth": "Usually, yes, especially for trips abroad, where a hospital stay can cost thousands. A good policy "
                 "covers emergency medical care, cancellation and lost bags, often for about 4 to 8% of the trip "
                 "cost.",
        "need": "It's a good idea for most trips abroad, where a hospital stay can cost thousands: a good policy covers "
                "emergency medical care, cancellation and lost bags, often for about 4 to 8% of the trip cost.",
    },
    "travel.airport": {
        "need:arrive*|get there|get to the airport|be at the airport|hours early|hours before|hours ahead|early": "For international flights, about "
            "3 hours ahead is the usual advice, and 2 hours for domestic ones. Allow more at busy airports and "
            "holidays, and a little less with no bags to check and fast-track security.",
    },
    "travel.all_inclusive": {
        "worth": "Usually, yes, if you'll eat and drink mostly at the resort: one price covers meals, drinks and "
                 "activities, which makes budgeting easy and usually beats paying for each. It's less of a deal if "
                 "you want to explore and eat out.",
    },
    "travel.camping": {
        "safe": "Generally, yes: camping is safe when you choose an established campground, check the weather, store "
                "food away from your tent and tell someone your plans. For a first solo trip, pick a staffed site "
                "with other campers nearby.",
    },
    "travel.cruise": {
        "worth": "Yes, for many people: one price covers your cabin, meals and entertainment while you visit several "
                 "places without repacking. Budget for the extras, like drinks, Wi-Fi, tips and excursions, which can "
                 "add 30% or more.",
        "safe": "Yes, cruising is very safe: serious incidents are rare and ships follow strict safety rules. The main "
                "risks are stomach bugs, so wash your hands often, and seasickness, which stabilizers keep mild on "
                "big ships.",
    },
    "transport.car_care": {
        "need:oil": "Not as often as the old 3,000-mile rule: most modern cars on synthetic oil go 5,000 to 10,000 "
            "miles (8,000 to 16,000 km) between changes. Your owner's manual or the car's oil-life monitor gives the "
            "right interval.",
    },
    "transport.buying_car": {
        "idea:used|second hand|pre owned|preowned": "Yes, a used car is often the smartest buy, since new cars lose 20 "
            "to 30% of their value in the first year. Get a vehicle history report and an inspection by an "
            "independent mechanic before you pay.",
    },
    "transport.road_trip": {
        "should": "Yes, a quick check a week before is worth it: tires and tire pressure, oil and coolant, brakes, "
                  "lights and wipers. Pack a phone charger, water and a basic emergency kit too.",
    },
    "transport.insurance": {
        "need": "Yes, in almost every US state and most countries you need at least liability insurance to drive "
                "legally, and full coverage (collision and comprehensive) is usually required on a financed or leased "
                "car.",
    },
    "transport.learning": {
        "hard": "Not really with regular practice: most new drivers need about 40 to 50 hours behind the wheel, "
                "including some at night and in bad weather, and a few lessons with an instructor help with the test.",
        "late": "No, people learn to drive at every age: start in quiet areas with an instructor, practice regularly, "
                "and take the test when you feel confident rather than on a deadline.",
    },
    "transport.flying": {
        "safe": "Yes, flying is the safest way to travel: the odds of a fatal accident on a commercial flight are well "
                "under 1 in 10 million. Turbulence feels scary but rarely does more than spill drinks, so keep your "
                "seatbelt on when seated.",
    },
    "ent.movies": {
        "normal:" + _ALONE: "Yes, plenty of people go to the movies alone: you pick the film, the time and the best "
            "seat, and nobody talks through it. Weekday showings are quieter if you feel self-conscious.",
    },
    "ent.theater": {
        "normal:" + _ALONE: "Yes, lots of people go to the theater alone, and single seats are often easier to find, "
            "sometimes in great spots. Arrive early, read the program, and chat with your neighbors at the interval "
            "if you like.",
        "need:dress*|wear|suit|formal|outfit": "No, most theaters have no dress code, so smart casual is fine; people "
            "dress up more for opening nights, opera and ballet. Bring a layer, as theaters can be chilly.",
    },
    "ent.concerts": {
        "normal:" + _ALONE: "Yes, going to a concert alone is very common: you can move around freely, get closer to "
            "the stage, and fans around you are usually friendly. Share your plans with a friend and sort out your "
            "ride home.",
    },
    "ent.comedy": {
        "normal:" + _ALONE: "Yes, plenty of people go to comedy shows alone: you can grab a single seat near the front, "
            "laugh at your own pace, and nobody minds. Just know comics sometimes chat with the front row.",
    },
    "ent.tv": {
        "okay:binge*": "Yes, now and then: a weekend binge is fine, but long sessions mean hours of sitting and later "
            "bedtimes, so get up between episodes and stop an hour before bed.",
    },
    "ent.games": {
        "okay": "Yes, in moderation: games can build problem-solving and reaction skills and are a fine way to unwind "
                "or connect with friends. Take breaks every hour or so, and don't let gaming eat into sleep, exercise "
                "or homework.",
        "good": "Yes, in moderation: games can build problem-solving, reaction and teamwork skills, especially "
                "puzzle, strategy and co-op games. Stick to age ratings, set time limits and keep screens out of "
                "bedrooms at night.",
    },
    "ent.board_games": {
        "good": "Yes, board games teach kids turn-taking, counting, reading and how to lose gracefully, and they're "
                "screen-free family time. Candy Land and Uno suit little ones, and Ticket to Ride or Carcassonne "
                "work from about age 7.",
        "popular": "Yes, board games are booming: the market has grown for years, helped by modern hits like Catan, "
                   "Ticket to Ride, Wingspan and Codenames, and board game cafes now open in many cities.",
    },
    "ent.podcasts": {
        "popular": "Yes, very: there are millions of podcasts, and more than half of Americans over 12 have listened to "
                   "one. Big shows like The Joe Rogan Experience, Crime Junkie and The Daily reach millions of "
                   "listeners an episode.",
    },
    "ent.start_podcast": {
        "hard": "Not really: you can start with a USB mic like the Samson Q2U, free software like Audacity and a free "
                "host such as Spotify for Creators. Picking a clear format and posting on a steady schedule are the "
                "harder parts.",
    },
    "hobbies.reading": {
        "healthy": "Yes, reading regularly builds vocabulary and focus, lowers stress, and fiction can even boost "
                   "empathy. Twenty minutes a day, say before bed instead of scrolling, adds up to about 15 to 20 "
                   "books a year.",
        "good:club*": "Yes, a book club is a great way to meet people: you get a regular meeting and a ready-made "
            "topic to talk about. Look on Meetup, at your library or local bookshop, or join one online.",
    },
    "hobbies.photography": {
        "need:camera*|dslr|lens*|gear|equipment": "No, a recent smartphone takes excellent photos, and learning light "
            "and composition matters far more than gear. If you want to upgrade later, a used mirrorless camera with "
            "a kit lens is a great next step.",
    },
    "hobbies.art": {
        "hard": "Not really with practice: drawing is a skill you learn, not a gift. Ten to fifteen minutes a day of "
                "simple shapes, shading and drawing what you see, with a beginner book or YouTube course, shows real "
                "progress within weeks.",
        "late": "No, it's never too late to learn to draw or paint: it's a skill, not a gift, and adults often "
                "progress quickly with daily practice. Start with a sketchbook, a pencil and a beginner course.",
    },
    "hobbies.needlework": {
        "hard": "No, knitting and crochet are easy to start: learn one stitch from a YouTube video, use medium-weight "
                "yarn with 5 mm needles or hook, and make a scarf or dishcloth first. Most beginners get the hang of "
                "it in a weekend.",
    },
    "hobbies.hiking": {
        "safe": "Generally, yes: hiking is a safe hobby when you plan ahead. Check the weather and trail difficulty, "
                "tell someone your route, carry water, snacks, a map and a charged phone, and turn back if conditions "
                "change.",
        "need:boot*|shoe*": "Not for most trails: trail runners or hiking shoes with good grip are fine for day hikes. "
            "Boots with ankle support help on rocky, muddy or steep ground and with a heavy pack.",
    },
    "hobbies.fishing": {
        "need:licen*|permit*": "Usually, yes: most US states and many countries require a fishing license for anyone "
            "over about 16, sold online or at tackle shops by the day, week or year. Kids are usually exempt.",
    },
    "hobbies.writing": {
        "healthy:journal*|diary": "Yes, journaling can ease stress and anxiety and help you sort through your "
            "thoughts; even 10 minutes of writing a few times a week helps. Try writing about what's on your mind or "
            "three things you're grateful for.",
    },
    "hobbies.puzzles": {
        "healthy": "Yes, puzzles like crosswords, sudoku and jigsaws exercise memory, focus and problem-solving, and "
                   "they're a relaxing break from screens. Mixing up the kinds you do keeps them challenging.",
    },
    "hobbies.dance": {
        "late": "No, it's never too late to learn to dance: beginner classes in salsa, swing, ballroom or line dancing "
                "welcome all ages, and adult beginners pick up the basic steps within a few weeks.",
        "hard": "Not really: most beginners learn the basic steps of salsa, swing or ballroom in a few classes, and "
                "rhythm comes with practice. Start with a beginner class and don't worry about looking polished.",
    },
    "music.instrument": {
        "late": "No, adults learn instruments very well: you practice with more focus than kids, and 15 to 30 minutes "
                "a day gets most beginners playing simple songs within a few months. Keyboard and ukulele are the "
                "easiest starts.",
        "hard": "Not really, if you practice a little every day: most beginners play simple songs within a couple of "
                "months. Ukulele and keyboard are the easiest starts, while violin takes longer to sound good.",
        "can:myself|by myself|on my own|self taught|teach myself|online|youtube|app|apps|without a teacher": "Yes, "
            "plenty of players are self-taught: apps like Yousician or Simply Piano and free YouTube lessons cover the "
            "basics, and a few lessons with a teacher help you catch bad habits early.",
        "worth": "Yes, learning an instrument pays off: it relieves stress, sharpens memory and focus, and gives you a "
                 "lifelong hobby. A cheap beginner instrument and 15 minutes a day are enough to start.",
    },
    "music.streaming": {
        "worth": "Yes, for most regular listeners: a paid plan removes ads, lets you play any song and download music "
                 "for offline listening. The free tier is fine for casual listening, and family and student plans "
                 "cut the price.",
    },
    "music.singing": {
        "late": "No, adults can learn to sing at any age: lessons or apps teach breath support and pitch, and most "
                "people improve a lot within a few months of regular practice.",
        "can": "Yes, almost anyone can learn to sing in tune with practice, since true tone deafness is rare. A teacher "
               "or a pitch app helps you hear and match notes, and 15 minutes a day builds control.",
    },
    "music.focus": {
        "works": "It can: instrumental music, lo-fi or classical at low volume helps many people focus, while songs "
                 "with lyrics tend to distract during reading and writing. Try both and keep what works for you.",
    },
    "sports.swimming": {
        "safe:eat*|ate|meal*|lunch|food|dinner": "Yes, it's safe to swim after eating: the old wait-30-minutes rule "
            "has no evidence behind it. A big meal might make you sluggish or give you a stitch, so take it easy for "
            "a bit after a heavy lunch.",
        "late:learn*|lesson*|start*|take up|taking up": "No, adults learn to swim all the time: adult beginner lessons at local pools go at your pace, and "
                "most people are swimming short distances within a few weeks.",
        "normal:adult*|grown up|my age|years old|older|at 30|at 40|at 50|at 60": "Yes, it's common: many adults never learned to swim, and adult beginner classes are full of people "
                  "in the same boat. Instructors are used to nerves and start you in shallow water at your own pace.",
    },
}
