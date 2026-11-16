"""Programming: which language for apps, websites, games, data or a first language; learning to
code; building an app; what coding and algorithms are. The language answer reads the user's own
words to pick the domain they named."""

CODING = ["program*", "coding", "code", "coder", "coders", "developer*", "software",
          "app", "apps", "website", "websites", "web", "game", "games", "gaming", "computer", "computers", "data",
          "python", "javascript", "java", "swift", "kotlin", "tech", "machine learning", "ai"]
HUMAN_LANGUAGE = ["spanish", "french", "german", "italian", "chinese", "mandarin", "japanese", "korean", "english",
                  "arabic", "portuguese", "russian", "hindi", "sign language", "body language", "love language*",
                  "foreign", "duolingo", "fluent", "speak", "speaking", "travel", "abroad", "bilingual"]

_DOMAINS = (
    (("game", "games", "gaming", "unity", "unreal", "godot", "video game", "video games"),
     "Most indie games are made in Unity with C#, big-budget 3D games in Unreal Engine with C++ (or its visual "
     "Blueprints), and Godot is a free, beginner-friendly engine with its own Python-like language, GDScript. "
     "Unity or Godot is the usual place to start, and both have free tutorials for a first 2D game."),
    (("website", "websites", "web", "front end", "frontend", "back end", "backend", "web development",
      "web developer", "wordpress"),
     "Every website is built with HTML for structure, CSS for style and JavaScript for interactivity, so start "
     "there. For the server side, popular choices are JavaScript with Node.js, Python with Django or Flask, and "
     "PHP, which runs WordPress. Frameworks such as React come once you're comfortable with plain JavaScript."),
    (("data", "data science", "analytics", "analysis", "analyst", "machine learning", "ai",
      "artificial intelligence", "statistics", "science"),
     "Python is the main language for data work and AI, with libraries like pandas, NumPy and scikit-learn; SQL "
     "is essential for pulling data out of databases; and R is popular for statistics in research. Python plus "
     "SQL covers most data analyst and data science jobs."),
    (("app", "apps", "android", "ios", "iphone", "mobile", "phone", "phones", "smartphone", "app development",
      "application", "applications"),
     "For mobile apps, Swift is the native language for iPhone and iPad apps and Kotlin (or the older Java) for "
     "Android. Flutter, which uses Dart, and React Native, which uses JavaScript, let you build one app for both "
     "platforms, which is why many beginners and startups pick them."),
    (("beginner", "beginners", "first", "start", "starting", "easiest", "easy", "kid", "kids", "child",
      "children", "learn first", "new to"),
     "Python is the usual first language: it reads almost like English and is used for websites, data, "
     "automation and AI. If you mainly want to build websites, start with HTML, CSS and JavaScript instead, and "
     "for kids Scratch is a fun, visual way in."),
)
LEARN_TO_CODE = ("Pick one language and build small projects from day one; Python is the friendliest start. "
                 "Free courses that work well are freeCodeCamp, The Odin Project for web development, Harvard's "
                 "CS50 on edX and Codecademy's free lessons. Aim for 30 to 60 minutes a day and make something you "
                 "actually want, like a simple game or a budget tracker, since that's where it sticks.")
_DEFAULT = ("It depends on what you want to build: Python for beginners, data and AI; JavaScript with HTML and CSS "
            "for websites; Swift or Kotlin for iPhone or Android apps; C# with Unity for games; and SQL for "
            "working with databases. Python is the usual first pick because it reads almost like plain English.")


def languages_answer(turn, ctx):
    for words, text in _DOMAINS:
        if any(turn.has(w) for w in words):
            return text
    return _DEFAULT


ENTRIES = [
    {"id": "technology.programming.languages",
     "any": ["programming language", "programming languages", "coding language", "coding languages",
             "computer language", "computer languages", "scripting language*", "language to learn",
             "languages to learn", "language should i learn", "languages should i learn", "language do i need",
             "languages do i need", "language is used", "languages are used", "languages used",
             "language used", "language is best", "languages are best", "best language", "language for",
             "languages for", "python or", "or python", "language should i use", "languages should i use",
             "language should i start"],
     "also": [CODING],
     "not": HUMAN_LANGUAGE + ["first programming language", "oldest programming language", "first coding language",
                              "history of programming", "invented"],
     "answers": [languages_answer]},
    {"id": "technology.programming.learn_to_code",
     "any": ["learn to code", "learn coding", "learn programming", "learning to code", "learning programming",
             "learning coding", "start coding", "start programming", "get into coding", "get into programming",
             "teach myself to code", "teach myself coding", "teach myself programming", "self taught programmer",
             "self taught coder", "self taught developer",
             "coding bootcamp*", "learn python", "learning python", "learn javascript", "learning javascript",
             "learn web development", "learn html", "how to code", "coding classes", "coding class",
             "coding course*", "programming course*", "programming classes", "coding for beginners",
             "programming for beginners", "beginner programmer", "new to coding", "new to programming"],
     "not": HUMAN_LANGUAGE + ["kid", "kids", "child", "children", "son", "daughter"],
     "answers": [LEARN_TO_CODE]},
    {"id": "technology.programming.learn_to_code_general",
     "any": ["programming", "coding", "computer programming", "computer science", "software development",
             "web development"],
     "also": [["learn", "learning", "start", "begin", "beginner", "beginners", "where do i start",
               "where should i start", "where can i start", "get started", "how do i start", "teach myself",
               "resources", "course", "courses", "classes", "class", "books", "tutorials", "websites", "self study"]],
     "not": HUMAN_LANGUAGE + ["kid", "kids", "child", "children", "son", "daughter", "teen", "teens", "language",
                              "languages", "tv", "degree", "career", "job", "jobs", "salary", "bootcamp*",
                              "how long", "hard to learn", "difficult to learn", "too old", "smart enough",
                              "how much time", "math", "maths", "hard", "difficult"],
     "answers": [LEARN_TO_CODE]},
    {"id": "technology.programming.how_hard",
     "any": ["coding", "programming", "to code", "python", "javascript", "web development", "software development"],
     "also": [["how long", "hard to learn", "difficult to learn", "hard", "difficult", "easy to learn", "too old",
               "math", "maths", "smart enough", "how much time"]],
     "not": HUMAN_LANGUAGE + ["kid", "kids", "child", "children", "son", "daughter", "teen", "teens", "snake*",
                              "reptile*", "pet", "language", "languages", "tv", "salary", "job", "jobs", "career"],
     "answers": ["Most people can write small useful programs after one to three months of steady practice, and "
                 "getting job-ready usually takes six months to a year or more. Coding is less about math than "
                 "about breaking a problem into small logical steps, so it's learnable at any age; the hard part is "
                 "sticking with it through the frustrating first weeks, which is easiest when you build projects "
                 "you care about."]},
    {"id": "technology.programming.front_back_end",
     "any": ["front end", "frontend", "back end", "backend", "full stack", "fullstack"],
     "also": [CODING + ["developer", "developers", "development", "web", "difference", "what is", "what does"]],
     "not": ["car", "truck", "body", "back end of", "front end of", "alignment", "loader"],
     "answers": ["The front end is everything you see and click in a website or app, built with HTML, CSS and "
                 "JavaScript (often with a framework like React). The back end runs on servers, storing data, "
                 "handling logins and doing the work behind the scenes, in languages like Python, JavaScript "
                 "(Node.js), Java or PHP with a database such as PostgreSQL. A full-stack developer does both."]},
    {"id": "technology.programming.kids_coding",
     "any": ["coding", "programming", "learn to code", "write code", "writing code", "coder", "coders"],
     "also": [["kid", "kids", "child", "children", "son", "daughter", "teen", "teens", "teenager*", "year old",
               "students"]],
     "not": HUMAN_LANGUAGE + ["dress code", "tv", "screen time", "after school program*", "summer program*",
                              "programs for", "program for"],
     "answers": ["Scratch (free, from MIT) is the classic start for ages 8 and up: kids snap code blocks together "
                 "to make games and animations, and ScratchJr does the same for 5 to 7 year olds. Code.org's Hour "
                 "of Code and Khan Academy are free next steps, and around 11 to 13 many kids are ready for "
                 "Python or building Minecraft mods and simple websites."]},
    {"id": "technology.programming.build_app",
     "any": ["make an app", "build an app", "create an app", "develop an app", "making an app", "building an app",
             "creating an app", "developing an app", "app development", "my own app", "develop apps", "build apps",
             "make apps", "create apps", "app idea", "first app", "publish an app", "make my own app"],
     "not": ["programming language*", "coding language*", "languages", "language"],
     "answers": ["Start by sketching the main screens on paper and deciding whether you need iPhone, Android or "
                 "both. No-code tools like Glide, Adalo or FlutterFlow can get a simple app working in a weekend; "
                 "to code it, learn Swift with Apple's free SwiftUI tutorials, Kotlin for Android, or Flutter to "
                 "build both at once. Publishing costs $99 a year on Apple's App Store and a one-time $25 on "
                 "Google Play."]},
    {"id": "technology.programming.what_is_coding",
     "any": ["what is coding", "what is programming", "what is computer programming", "what is code",
             "what does coding mean", "what is a programming language", "what does programming mean",
             "what is software development", "what coding is", "what programming is", "explain coding",
             "how does coding work", "how does programming work"],
     "answers": ["Coding, or programming, means writing step-by-step instructions in a language a computer can "
                 "follow, which is how every app, website and game is made. A line of Python like "
                 "print(\"Hello!\") tells the computer to show that word on screen, and real programs combine "
                 "thousands of small steps like that with decisions (if this, do that) and repeats (loops)."]},
    {"id": "technology.programming.algorithm",
     "any": ["algorithm", "algorithms"],
     "not": ["long division", "rubik*"],
     "answers": ["An algorithm is a step-by-step set of instructions for solving a problem or doing a task, a bit "
                 "like a recipe. Computers run them for everything: sorting your email, finding the fastest route "
                 "in Google Maps, and deciding which posts or videos a social media app shows you next, based on "
                 "what you and people like you have watched, liked and shared."]},
]
