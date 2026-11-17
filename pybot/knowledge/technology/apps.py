"""Apps, services and sites by purpose, for "what are some popular X apps?" asks from any area:
fitness, learning or making music, music streaming, kids' learning, online courses, languages,
meditation, recipes and meal planning, travel, reading, and shops for electronics.
Each entry needs the app word, the purpose and a recommendation ask, so "my running app keeps
crashing" stays with troubleshooting. Software-specific lists (office, notes, editing, video
calls) live in software.py. More purposes, sharing the lists and helpers below, are in
apps_home.py, apps_media.py, apps_health.py, apps_out.py and apps_study.py."""

import re

APP = ["app", "apps", "app's", "application", "applications"]
SOFTWARE = APP + ["software", "program", "programs", "tool", "tools", "platform", "platforms", "service",
                  "services", "website", "websites", "site", "sites", "resources"]
LIST_ASK = ["popular", "recommend", "recommend*", "suggest*", "suggestion*", "good", "best", "which", "what are",
            "looking for", "option", "options", "favorite", "favourite", "know of", "know any", "top", "try",
            "should i use", "should i download", "any good", "some good", "worth", "need", "find", "free",
            "what is a good", "do you know", "alternative*", "new", "is there", "are there"]
# Asks that other technology entries answer better, whatever the purpose word.
OTHER_SOFTWARE = ["edit", "editing", "editor", "video call*", "video chat*", "facetime", "zoom", "skype",
                  "whatsapp", "messaging", "notes", "note taking", "to do", "password*", "vpn", "antivirus",
                  "calls", "calling", "texting", "talk to", "talking to", "keep in touch", "stay in touch",
                  "screenshot*", "backup", "back up", "cloud storage", "spreadsheet*"]
KIDS = ["kid", "kids", "kid's", "child", "children", "child's", "toddler", "toddlers", "preschooler*",
        "son", "daughter", "grandkids"]
PETS = ["pet", "pets", "pet's", "dog", "dogs", "dog's", "puppy", "puppies", "puppy's", "pup", "cat", "cats",
        "cat's", "kitten", "kittens", "kitty", "rabbit", "rabbits", "hamster", "hamsters", "guinea pig*"]
# Trouble with an app, worries about one, or making one: troubleshooting, security and programming
# entries answer those, not a list of picks.
APP_TROUBLE = ["crash*", "freez*", "not working", "stopped working", "will not open", "glitch*", "error*",
               "uninstall*", "cancel*", "unsubscrib*", "refund*", "hacked", "privacy", "is it safe", "are they safe",
               "safe to use", "app develop*", "developer*", "develop an app", "make an app", "create an app",
               "build an app", "making an app", "building an app", "creating an app", "my app", "our app",
               "addict*", "screen time", "too much time"]
# "Is there an app that...?" asks whether one exists, and people answer those with a yes.
_EXISTS = re.compile(r"(?:^| )(?:is there|are there|if there is|if there are|do you know of|do you know any"
                     r"|know of any)(?= |$)")


def by_subject(turn, table, default):
    """The text of the first (words, text) row with one of its words in the message, else `default`."""
    for words, text in table:
        if any(turn.has(w) for w in words):
            return text
    return default


def answer(default, table=()):
    """An answer function: `by_subject` over `table`, opening with "Yes," when the ask is whether such
    an app exists. Answers start with an app name, so "Yes, Merlin Bird ID..." reads naturally."""
    def reply(turn, ctx):
        text = by_subject(turn, table, default)
        return "Yes, " + text if _EXISTS.search(turn.focus) else text
    return reply


_COURSES = (
    (("history",),
     "Khan Academy has free world and US history lessons, and Crash Course's World History and US History series "
     "on YouTube are lively 10-minute overviews. Coursera and edX offer free university history courses (pay only "
     "for a certificate), and podcasts like The Rest Is History or Hardcore History bring the stories to life. The "
     "Smithsonian and BBC History websites are great for browsing."),
    (("math", "maths", "algebra", "calculus", "statistics"),
     "Khan Academy is the best free place for math at any level, from arithmetic to calculus, with practice "
     "problems that adapt to you. Brilliant teaches through interactive puzzles, 3Blue1Brown's YouTube videos make "
     "hard ideas visual, and Coursera and edX have free university courses in statistics and calculus."),
    (("science", "biology", "chemistry", "physics", "astronomy"),
     "Khan Academy and Crash Course on YouTube cover biology, chemistry and physics for free, and Coursera and edX "
     "offer university science courses you can audit at no cost. NASA's and the Smithsonian's websites are great "
     "for space and natural history, and SciShow on YouTube answers everyday science questions."),
    (("drawing", "painting", "art", "design", "photography"),
     "Skillshare and Domestika are the favorites for creative skills, with project-based classes in drawing, "
     "painting, design and photography from working artists, and Proko is excellent for figure drawing. YouTube "
     "has a huge free library too, and Coursera offers free design courses from schools like CalArts."),
)
_COURSES_DEFAULT = ("Coursera and edX have courses from universities like Stanford and Harvard (free to audit, with "
                    "paid certificates), Udemy has thousands of low-cost practical courses that go on sale often, "
                    "LinkedIn Learning (often free with a library card) is strong for work skills, Skillshare suits "
                    "creative skills, and Khan Academy is free for school subjects.")


def courses_answer(turn, ctx):
    return by_subject(turn, _COURSES, _COURSES_DEFAULT)


_MUSIC = (
    (("learn", "learning", "playing", "play", "instrument", "guitar", "piano", "keyboard", "ukulele", "violin",
      "drums", "lessons", "sing", "singing"),
     "For learning to play, Simply Piano and Yousician listen through your phone's microphone and give feedback as "
     "you play piano, guitar or ukulele, Fender Play has video guitar lessons, and Justin Guitar is free and "
     "excellent. When you want to start making your own songs, GarageBand is free on Apple devices and BandLab is "
     "free in any browser."),
)
_MUSIC_DEFAULT = ("GarageBand (free on Mac, iPhone and iPad) is the friendliest start for recording and making "
                  "beats, and BandLab does the same free in a browser or on Android. When you want more power, FL "
                  "Studio and Ableton Live are the most popular for producing music, and Logic Pro for Mac users; "
                  "Audacity is free for simple recording and editing.")


def music_answer(turn, ctx):
    return by_subject(turn, _MUSIC, _MUSIC_DEFAULT)


_RECIPES = (
    (("learn", "learning", "beginner", "beginners", "teach", "teaches", "lessons", "classes", "class", "course",
      "courses", "how to cook", "skills", "techniques"),
     "Kitchen Stories and Tasty have short step-by-step videos for beginner recipes, SideChef talks you through "
     "each step hands-free, and NYT Cooking's guides teach the core techniques. For full courses, MasterClass and "
     "Rouxbe go deeper, and YouTube is free and excellent: Basics with Babish and Joshua Weissman are great "
     "places to start."),
)
_RECIPES_DEFAULT = ("Mealime builds simple weekly meal plans with a ready-made grocery list, Paprika saves recipes "
                    "from any website and scales them, and NYT Cooking and Allrecipes have huge, well-tested recipe "
                    "libraries. For families, AnyList or Plan to Eat let you share the week's plan and shopping "
                    "list, and Supercook suggests recipes from what's already in your fridge.")


def recipes_answer(turn, ctx):
    return by_subject(turn, _RECIPES, _RECIPES_DEFAULT)


ENTRIES = [
    {"id": "technology.apps.fitness",
     "any": APP,
     "also": [["workout", "workouts", "exercise", "exercising", "fitness", "gym", "running", "run", "runs",
               "yoga", "training", "work out", "working out", "strength", "weightlifting", "lifting", "cycling",
               "steps", "pilates", "hiit", "stay active", "stay fit", "get fit", "motivated"],
              LIST_ASK],
     "not": KIDS + PETS + ["crash*", "freez*", "not working", "delete", "cancel", "subscription", "smartwatch",
                           "watch", "tracker", "headphones", "earbuds", "privacy", "safe", "data", "develop*", "build",
                           "make an app", "create an app", "business", "brain training", "potty training",
                           "toilet training", "sleep training", "habit*", "fasting", "fantasy"] + OTHER_SOFTWARE,
     "answers": ["Popular picks: Strava for running and cycling, with route tracking and a social feed that keeps you "
                 "motivated, Nike Training Club for free guided workouts at home or the gym, MyFitnessPal for "
                 "logging food and calories, Peloton for live and on-demand classes even without the bike, and "
                 "Fitbod or Strong for planning weight training. Apple Fitness+ and Google Fit tie in with your "
                 "watch."]},
    {"id": "technology.apps.music_making",
     "any": SOFTWARE,
     "also": [["music", "musician", "instrument", "instruments", "guitar", "piano", "beats", "songs",
               "song", "singing", "drums", "ukulele", "producing", "recording music", "record music", "compose",
               "composing"],
              LIST_ASK + ["beginner", "beginners", "start", "starting", "learn", "learning", "teach", "teaches",
                          "help me learn", "use", "using", "what software", "what app", "what apps",
                          "what program"]],
     "not": ["streaming", "stream", "listen", "listening", "spotify", "playlist*", "podcast*", "apple music",
             "youtube music", "pandora", "radio", "concert*", "tickets", "festival*", "lessons near",
             "teacher near", "kid", "kids", "child", "children", "identify", "shazam", "what song",
             "name of a song", "lyrics", "ringtone*", "tune", "tuning", "tuner", "tuners", "metronome",
             "radio", "white noise", "sleep sounds", "new music", "discover*", "recommendations", "karaoke",
             "learn to sing", "sing better", "singing lessons", "vocal*"] + OTHER_SOFTWARE,
     "answers": [music_answer]},
    {"id": "technology.apps.music_streaming",
     "any": ["music streaming", "streaming service", "streaming services", "streaming app", "streaming apps",
             "music service", "music services", "music app", "music apps", "streaming platform*", "spotify or",
             "or spotify", "spotify vs", "apple music or", "spotify alternative*", "alternative to spotify",
             "listen to music", "listening to music"],
     "also": [["music", "songs", "spotify", "listen", "listening", "playlist*", "podcast*", "albums", "artists"],
              LIST_ASK + ["which", "better", "options", "should i"]],
     "not": ["movie*", "tv", "shows", "netflix", "hulu", "disney", "films", "series", "anime", "sports",
             "while studying", "while working", "while running", "while i sleep", "to sleep", "concentrate",
             "focus", "headphones", "speaker*", "kid", "kids", "make music", "making music", "learn", "relax*",
             "stress*", "calm*", "unwind*", "anxious", "anxiety"] + OTHER_SOFTWARE,
     "answers": ["Spotify is the most popular, with the best playlists and recommendations and a free tier with ads. "
                 "Apple Music suits iPhone users and includes lossless and spatial audio at no extra cost, YouTube "
                 "Music is great for live versions and remixes, Amazon Music comes partly free with Prime, and Tidal "
                 "is a favorite of audiophiles. Most cost about $11 to $12 a month, with cheaper student and family "
                 "plans."]},
    {"id": "technology.apps.kids_learning",
     "any": SOFTWARE + ["games"],
     "also": [KIDS + ["preschool", "kindergarten", "elementary", "students"],
              ["educational", "learning", "learn", "education", "educate", "school", "math", "reading", "phonics"]],
     "not": ["coding", "programming", "code", "safe", "safety", "screen time", "limit", "limits", "parental",
             "inappropriate", "too much", "addicted", "college", "university", "tutor near", "daycare",
             "board game*", "card game*", "outdoor"] + OTHER_SOFTWARE,
     "answers": ["Khan Academy Kids (free, ages 2 to 8) covers reading, math and social skills, PBS Kids Games is "
                 "free and full of familiar characters, and ABCmouse is a popular paid curriculum for the same ages. "
                 "Duolingo ABC teaches early reading, Prodigy turns math practice into a game for school-age kids, "
                 "and ScratchJr and Scratch introduce coding. Epic! is a big digital library of children's "
                 "books."]},
    {"id": "technology.apps.online_courses",
     "any": ["online course*", "online class*", "online learning", "learning platform*", "online platform*",
             "e learning", "elearning", "mooc", "moocs", "course platform*", "online resources", "learn online",
             "learning online", "websites to learn", "sites to learn", "free courses", "learning websites",
             "educational websites", "learning sites", "online lessons", "online education", "courses online",
             "classes online", "online tutorials", "learning resources", "educational resources",
             "resources to learn", "online programs", "online certificate*"],
     "also": [["learn", "learning", "study", "studying", "course", "courses", "class", "classes", "skill",
               "skills", "education", "educational", "teach", "lessons", "improve", "subject", "history",
               "math", "maths", "science", "art", "drawing", "certificate", "certificates", "tutorials"]],
     "not": ["coding", "programming", "code", "python", "javascript", "language", "languages", "spanish",
             "french", "german", "japanese", "kid", "kids", "child", "children", "toddler", "music", "guitar",
             "piano", "ai", "artificial intelligence", "machine learning", "degree from", "accredited",
             "cheat*", "safe", "privacy", "teach online", "teaching online", "sell", "create a course",
             "my own course"] + OTHER_SOFTWARE,
     "answers": [courses_answer]},
    {"id": "technology.apps.language_learning",
     "any": SOFTWARE + ["podcasts", "podcast", "youtube channels"],
     "also": [["language", "languages", "spanish", "french", "german", "italian", "japanese", "korean", "chinese",
               "mandarin", "portuguese", "arabic", "russian", "hindi", "dutch", "greek", "turkish",
               "a new language", "vocabulary", "fluent", "fluency", "pronunciation"],
              LIST_ASK + ["learn", "learning", "practice", "practise", "improve", "study"]],
     "not": ["programming", "coding", "code", "sign language", "body language", "love language*", "kid", "kids",
             "child", "children", "translate", "translation", "translator", "travel app*"] + OTHER_SOFTWARE,
     "answers": ["Duolingo is the most popular free start, with short game-like lessons; Babbel teaches more "
                 "practical conversation for a small monthly fee, Busuu adds feedback from native speakers, and "
                 "Pimsleur is great for listening and speaking on a commute. To actually talk, book low-cost "
                 "lessons with a tutor on italki or Preply, or swap languages with a partner on Tandem or "
                 "HelloTalk."]},
    {"id": "technology.apps.meditation",
     "any": APP + ["websites", "podcasts"],
     "also": [["meditation", "meditate", "meditating", "mindfulness", "mindful", "relaxation", "relax",
               "relaxing", "calm", "calmer", "anxiety", "anxious", "stress", "stressed", "breathing", "breathwork"],
              LIST_ASK + ["help me", "help with", "learn"]],
     "not": ["kid", "kids", "child", "children", "sleep", "sleeping", "insomnia", "music", "workout*", "fitness",
             "therapy", "therapist", "doctor", "crisis", "dog", "dogs", "cat", "cats", "pet", "pets", "puppy",
             "baby", "white noise", "brown noise", "sleep sounds", "mental health", "depression", "depressed", "mood",
             "journal*", "habit*", "pregnan*", "smoking", "vaping"] + OTHER_SOFTWARE,
     "answers": ["Headspace and Calm are the two big names, with guided meditations from three minutes up, courses "
                 "for stress and anxiety, and free trials. Insight Timer has the largest free library of guided "
                 "sessions, Medito is completely free, and Ten Percent Happier is great for skeptics. Five to ten "
                 "minutes at the same time each day builds the habit fastest."]},
    {"id": "technology.apps.recipes",
     "any": APP + ["websites", "sites", "website"],
     "also": [["recipe", "recipes", "meal plan", "meal plans", "meal planning", "meal prep", "cooking", "cook",
               "grocery list*", "shopping list*", "dinner ideas", "what to cook", "meals"],
              LIST_ASK + ["help me", "plan", "planning", "organize", "organizing", "save", "saving"]],
     "not": ["delivery", "deliver", "order food", "takeout", "take out", "restaurant*", "doordash", "uber eats",
             "kid", "kids", "calorie*", "fitness", "workout*", "budget*"] + OTHER_SOFTWARE,
     "answers": [recipes_answer]},
    {"id": "technology.apps.travel",
     "any": APP,
     "also": [["travel", "traveling", "travelling", "trip", "trips", "vacation", "vacations", "flights", "flight",
               "hotel", "hotels", "abroad", "itinerary", "road trip", "backpacking"],
              LIST_ASK + ["help me", "plan", "planning", "organize"]],
     "not": ["fitness", "workout*", "language", "languages", "budget*", "kid", "kids", "safe", "safety",
             "public wifi", "wifi", "wi fi", "vpn", "roaming", "data plan", "esim", "sim card", "translat*",
             "camping", "campsite*", "campground*", "hiking", "hike", "hikes", "trail", "trails", "parking",
             "public transport*", "public transit"] + OTHER_SOFTWARE,
     "answers": ["Google Maps (download offline maps before you go), TripIt to pull every booking into one "
                 "itinerary, Google Flights, Skyscanner or Hopper for cheap fares, and Booking.com or Airbnb for "
                 "places to stay. Google Translate's camera mode reads menus and signs, and Citymapper is excellent "
                 "for public transit in big cities."]},
    {"id": "technology.apps.reading",
     "any": APP + ["websites", "services", "service", "platform", "platforms"],
     "also": [["reading", "read", "books", "book", "ebooks", "e books", "ebook", "audiobooks", "audiobook",
               "novels", "kindle"],
              LIST_ASK + ["help me", "track"]],
     "not": ["kid", "kids", "child", "children", "news", "write", "writing", "publish", "speed reading",
             "dyslexia", "comic*", "manga", "textbook*", "book club", "booking", "book a", "book my", "book flights",
             "book hotels", "pdf", "pdfs", "documents", "articles", "emails", "messages", "texts", "lips"] + OTHER_SOFTWARE,
     "answers": ["Libby lets you borrow e-books and audiobooks free with a library card, Kindle has the biggest "
                 "e-book store and syncs your place across devices, and Audible is the leading audiobook service, "
                 "with Spotify now including some audiobook hours too. Goodreads or StoryGraph help you track what "
                 "you've read and find what to read next."]},
    {"id": "technology.apps.electronics_shops",
     "any": ["e commerce platform*", "ecommerce platform*", "e commerce site*", "ecommerce site*", "online store*",
             "online shop*", "online retailer*", "websites", "sites", "where to buy", "where can i buy",
             "where should i buy", "best place to buy", "places to buy", "stores", "shops", "retailers"],
     "also": [["laptop", "laptops", "computer", "computers", "phone", "phones", "electronics", "tablet",
               "tablets", "camera", "headphones", "gadgets", "smartphone", "tv", "monitor", "pc", "gaming pc"],
              ["popular", "best", "good", "recommend*", "suggest*", "which", "where", "what are", "options",
               "can you tell me about", "trusted", "reliable"]],
     "not": ["repair", "fix", "sell", "selling", "recycle", "trade in", "safe", "safely", "scam*", "fake",
             "kid", "kids", "deal on", "near me", "in my area", "local"] + OTHER_SOFTWARE,
     "answers": ["Amazon has the widest selection and fast shipping, Best Buy lets you order online and pick up or "
                 "return in a store, and Walmart and Target often match prices. For computers, Newegg and B&H Photo "
                 "are popular, and buying straight from Apple, Dell, Lenovo or Samsung gets you their student and "
                 "refurbished deals. A price tracker like camelcamelcamel or Google Shopping shows whether a deal is "
                 "real."]},
]
