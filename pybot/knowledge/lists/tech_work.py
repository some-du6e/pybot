"""Technology, work and education: software, languages, platforms, workplaces and school life."""

from ...maths.numbers import TEENS, UNITS

# Ages 1 to 12 as digits and words.
_NUM = [str(n) for n in range(1, 13)] + [w for w, n in list(UNITS.items()) + list(TEENS.items()) if 1 <= n <= 12]
# A child's age in a gift ask ("my niece is turning 5", "my son turns seven", "she is 8 years old"): the
# gift goes to the kids' row, not to the rows for grown women and men.
_KID_AGE = ([w + " " + n for w in ("turning", "turns") for n in _NUM]
            + [n + " " + w for w in ("year old", "years old", "yo") for n in _NUM]
            + ["little girl", "little boy", "kindergarten*", "preschool*"])

LISTS = [
    # ---- technology
    {"id": "tech.programming_languages",
     "any": ["programming language*", "coding language*", "computer language*", "languages"],
     "also": [["programming", "coding", "code", "developer*", "software", "computer*", "tech"]],
     "not": ["app*", "mobile", "ios", "android", "iphone", "game*", "gaming", "web*", "data", "machine learning",
             "ai", "artificial intelligence", "beginner*", "first", "easiest", "kids"],
     "answers": ["The most popular programming languages are Python (easy to learn, used for data and "
                 "automation), JavaScript (websites), Java, C# (games with Unity and Windows apps), C++ (speed "
                 "and game engines), Swift and Kotlin (iPhone and Android apps), and SQL for databases. Python "
                 "is the friendliest first language."]},
    {"id": "tech.languages_apps",
     "any": ["programming language*", "coding language*", "languages", "language", "what to learn"],
     "also": [["app", "apps", "mobile", "ios", "android", "iphone"]],
     "not": ["learning app*", "language app*", "duolingo", "foreign", "spanish", "french"],
     "answers": ["For mobile apps the main languages are Swift for iPhone and iPad, Kotlin (and older Java) for "
                 "Android, and Dart with Flutter or JavaScript/TypeScript with React Native to build for both "
                 "from one codebase. Web apps use JavaScript or TypeScript, often with Python, Node.js or Java "
                 "on the server."]},
    {"id": "tech.languages_games",
     "any": ["programming language*", "coding language*", "languages", "language"],
     "also": [["game*", "gaming"]],
     "answers": ["Game developers mostly use C++ (Unreal Engine and most big console games), C# (the Unity "
                 "engine, popular with indie studios), GDScript or C# in Godot, and Lua for scripting, as in "
                 "Roblox. Python with Pygame is handy for learning, and JavaScript powers browser games. Unity "
                 "with C# is the most common starting point."]},
    {"id": "tech.languages_web",
     "any": ["programming language*", "coding language*", "languages", "language"],
     "also": [["web*", "website*", "front end", "back end", "frontend", "backend"]],
     "answers": ["Websites are built with HTML (structure), CSS (style) and JavaScript or TypeScript "
                 "(interactivity), usually with frameworks like React or Vue. On the server, popular choices are "
                 "JavaScript with Node.js, Python (Django, Flask), PHP, Ruby on Rails, Java and C#."]},
    {"id": "tech.languages_data",
     "any": ["programming language*", "coding language*", "languages", "language"],
     "also": [["data", "machine learning", "ai", "artificial intelligence", "statistic*", "analytics"]],
     "answers": ["For data science and AI, Python is the top choice (with libraries like pandas, NumPy, "
                 "scikit-learn and PyTorch), plus SQL for databases, R for statistics, and Julia or Scala for "
                 "some heavy-duty work. Python and SQL together cover most data jobs."]},
    {"id": "tech.languages_beginners",
     "any": ["programming language*", "coding language*", "languages", "language"],
     "also": [["beginner*", "first language", "easiest", "easy to learn", "kids", "start with", "starting out"]],
     "answers": ["The best first programming languages are Python (clean, readable and used everywhere), "
                 "JavaScript (you can see results in a browser right away), and Scratch for kids. Free "
                 "resources like freeCodeCamp, Codecademy and Harvard's CS50 are great places to start."]},
    {"id": "tech.social_media",
     "any": ["social media*", "social network*", "social app*", "social platform*"],
     "not": ["marketing", "detox", "break", "safety", "addict*", "time"],
     "answers": ["The biggest social media platforms are Facebook, YouTube, Instagram, TikTok, WhatsApp, X "
                 "(Twitter), Snapchat, Pinterest, Reddit and LinkedIn. Instagram and TikTok are best for photos "
                 "and short videos, Reddit for communities around interests, and LinkedIn for professional "
                 "networking."]},
    {"id": "tech.ecommerce",
     "any": ["e commerce*", "ecommerce*", "online store*", "online shop*", "online marketplace*",
             "shopping site*", "shopping website*", "websites to buy", "sites to buy", "online retailer*",
             "where i can buy", "places to buy", "where to buy", "shopping app*"],
     "not": ["clothes", "clothing", "groceries", "grocery"],
     "answers": ["Popular places to shop online are Amazon (huge selection, fast delivery), Walmart, Best Buy "
                 "(great for electronics like laptops), eBay (new and used deals), Target, Newegg (computers "
                 "and parts) and brand stores like Apple, Dell or Lenovo. To sell online, the main platforms "
                 "are Shopify, Etsy, Amazon and eBay."]},
    {"id": "tech.word_processors",
     "any": ["word processor*", "word processing*", "writing software", "writing app*", "document editor*",
             "text editor*", "office suite*", "office software"],
     "answers": ["Popular word processors are Microsoft Word (the standard, part of Microsoft 365), Google Docs "
                 "(free and great for sharing and collaborating), Apple Pages (free on Mac and iPhone) and the "
                 "free open-source LibreOffice Writer. For distraction-free writing, Scrivener and iA Writer "
                 "are well loved."]},
    {"id": "tech.browsers",
     "any": ["web browser*", "browser*", "internet browser*"],
     "not": ["cookie*", "game*"],
     "answers": ["The main web browsers are Google Chrome (the most used), Safari (built into Apple devices), "
                 "Microsoft Edge, Mozilla Firefox (privacy-friendly and open source), Brave (blocks ads and "
                 "trackers by default) and Opera. Firefox or Brave are good picks if privacy matters most."],
     "pick": "Chrome is the safe default, and Firefox or Brave are the best picks if privacy matters most."},
    {"id": "tech.operating_systems",
     "any": ["operating system*", "os options", "types of os"],
     "answers": ["The main operating systems are Windows (most PCs), macOS (Apple computers), Linux (free and "
                 "open source, with versions like Ubuntu and Fedora), ChromeOS (Chromebooks), and Android and "
                 "iOS on phones and tablets."]},
    {"id": "tech.wearables",
     "any": ["wearable*", "wearable display*", "wearable tech*", "smart glasses", "smartwatch*", "smart watch*",
             "fitness tracker*", "ar glasses", "vr headset*", "smart ring*"],
     "answers": ["Common wearables include smartwatches (Apple Watch, Samsung Galaxy Watch, Garmin), fitness "
                 "bands like Fitbit, smart rings like Oura, smart glasses with built-in displays, augmented "
                 "and mixed reality headsets such as the Apple Vision Pro, VR headsets like the Meta Quest, and "
                 "head-up displays in helmets and car windshields."]},
    {"id": "tech.cloud_storage",
     "any": ["cloud storage*", "cloud service*", "cloud backup*", "online storage", "cloud drive*",
             "backup service*", "file storage"],
     "answers": ["Popular cloud storage services are Google Drive (15 GB free, shared with Gmail), Apple "
                 "iCloud (best for iPhone users), Microsoft OneDrive (included with Microsoft 365), Dropbox "
                 "(simple and reliable) and privacy-focused Proton Drive or Sync.com. Pick the one built into "
                 "the devices you already use."],
     "pick": "Usually the easiest choice is the one built into your phone: iCloud for iPhone, Google Drive for Android."},
    {"id": "tech.video_calls",
     "any": ["video conferenc*", "video call app*", "video chat app*", "video calling app*", "video meeting*",
             "video call*", "meeting software", "meeting app*"],
     "not": ["trouble", "issue*", "problem*", "fix*", "lag*", "tips"],
     "answers": ["Popular video calling tools are Zoom, Microsoft Teams, Google Meet, Cisco Webex, FaceTime "
                 "for Apple devices, and WhatsApp or Messenger for casual calls. Zoom and Google Meet are the "
                 "easiest for meetings with people outside your company."]},
    {"id": "tech.consoles",
     "any": ["console*", "gaming system*", "game system*", "gaming platform*"],
     "not": ["car", "center console*"],
     "answers": ["The main gaming consoles are the PlayStation 5, Xbox Series X and Series S, and the Nintendo "
                 "Switch 2 and the original Switch, plus handheld gaming PCs like the Steam Deck. Nintendo is "
                 "best for families and exclusives like Mario and Zelda, PlayStation for big story games."],
     "pick": "For families and casual play the Nintendo Switch is the easiest pick; for big new games, a PlayStation 5 or Xbox Series X."},
    {"id": "tech.note_apps",
     "any": ["note taking app*", "notes app*", "note app*", "note taking tool*", "note taking software"],
     "answers": ["Popular note-taking apps are Notion (notes, to-dos and databases in one), Evernote, Microsoft "
                 "OneNote (free and great with a stylus), Apple Notes, Google Keep for quick lists, and "
                 "Obsidian for linking notes together. Apple Notes or Google Keep are the simplest starts."]},
    {"id": "tech.photo_editing",
     "any": ["photo editing*", "photo editor*", "image editing*", "image editor*", "editing software",
             "editing app*", "video editing*", "video editor*"],
     "answers": ["Popular photo editors are Adobe Lightroom and Photoshop (the professional standards), "
                 "Affinity Photo (a one-time purchase), free GIMP and Photopea, Canva for quick designs and "
                 "Snapseed on phones. For video, try CapCut, DaVinci Resolve (free) or Adobe Premiere Pro."]},
    {"id": "tech.search_engines",
     "any": ["search engine*"],
     "answers": ["The main search engines are Google (by far the most used), Microsoft Bing, DuckDuckGo "
                 "(doesn't track you), Yahoo, Ecosia (plants trees with ad money) and Brave Search. Baidu leads "
                 "in China and Yandex in Russia."]},
    {"id": "tech.email",
     "any": ["email provider*", "email service*", "email app*", "email client*", "email account*",
             "email platform*"],
     "answers": ["Popular email services are Gmail (free, with great search and spam filtering), Outlook.com, "
                 "Apple iCloud Mail, Yahoo Mail and Proton Mail for strong privacy and encryption. Gmail and "
                 "Outlook work well on every device."]},
    {"id": "tech.productivity_apps",
     "any": ["productivity app*", "productivity tool*", "project management tool*", "project management software",
             "project management app*", "to do app*", "task app*", "organization app*", "collaboration tool*"],
     "answers": ["Popular productivity tools are Todoist and Microsoft To Do for task lists, Trello and Asana "
                 "for projects, Notion for notes and wikis, Google Workspace or Microsoft 365 for documents, "
                 "Slack for team chat and Google Calendar for scheduling. Pick one task app and use it daily."]},
    {"id": "tech.gadgets",
     "any": ["gadget*", "tech gift*", "tech accessor*", "tech item*", "cool tech"],
     "not": ["kitchen*", "cooking"],
     "answers": ["Popular gadgets are wireless earbuds like AirPods or Galaxy Buds, a smartwatch, a portable "
                 "charger, a Kindle e-reader, smart speakers like the Amazon Echo, Bluetooth item trackers like "
                 "AirTags, noise-cancelling headphones and a compact action camera."]},
    {"id": "tech.headphones",
     "any": ["headphone*", "earbud*", "earphone*"],
     "answers": ["Popular headphones include Apple AirPods and AirPods Pro, Sony WH-1000XM5 and WF-1000XM5 "
                 "(great noise cancelling), Bose QuietComfort, Samsung Galaxy Buds, Sennheiser Momentum and "
                 "budget picks from Anker Soundcore. Over-ear models are best for long flights, earbuds for "
                 "the gym."]},
    {"id": "tech.smart_home",
     "any": ["smart home device*", "smart home*", "smart device*", "home automation", "smart speaker*",
             "smart plug*", "smart gadget*"],
     "answers": ["Popular smart home devices are smart speakers like Amazon Echo and Google Nest, smart plugs, "
                 "smart bulbs like Philips Hue, video doorbells like Ring, smart thermostats like Nest or "
                 "Ecobee, robot vacuums and smart locks. Smart plugs and bulbs are the cheapest place to start."]},
    # ---- work
    {"id": "work.environments",
     "any": ["workplace environment*", "work environment*", "workplace*", "work setting*", "working environment*",
             "work culture*", "workplace culture*", "types of workplace*"],
     "not": ["safety", "hazard*", "stress*", "conflict*", "bully*"],
     "answers": ["Common workplace environments are traditional offices, open-plan offices, fully remote work, "
                 "hybrid setups that mix home and office, coworking spaces, fast-paced startups, large "
                 "corporations, and hands-on settings like stores, hospitals, labs or outdoor job sites. Hybrid "
                 "is popular for flexibility, while offices make mentoring and teamwork easier."]},
    {"id": "work.workspaces",
     "any": ["workspace*", "work space*", "coworking*", "co working*", "office space*", "types of office*",
             "office type*", "office setup*", "office layout*"],
     "answers": ["Popular types of workspace are private offices, open-plan offices, coworking spaces like "
                 "WeWork or Regus (flexible desks with a community), hot desks you book as needed, serviced "
                 "offices, and a home office. Coworking spaces are great if you work remotely but want "
                 "structure and people around you."]},
    {"id": "work.break_activities",
     "any": ["activit*", "thing* to do", "ideas", "ways to"],
     "also": [["break", "breaks", "lunch break*", "short break*"], ["work", "office", "desk", "job", "shift"]],
     "answers": ["Good activities for a short break at work are a brisk 5 to 10 minute walk, stretching your "
                 "neck, shoulders and back, getting water or a healthy snack, a few minutes of slow breathing, "
                 "chatting with a coworker, or stepping outside for fresh air and daylight. Getting away from "
                 "your screen is the key part."]},
    {"id": "work.performance_factors",
     "any": ["factor*", "thing*", "key*", "element*"],
     "also": [["performance", "productiv*", "success at work", "succeed at work", "do well at work"]],
     "not": ["car", "computer", "laptop", "engine", "athlet*", "sport*"],
     "answers": ["Key factors in job performance are clear goals and expectations, the right skills and "
                 "training, motivation and engagement, regular feedback, a good manager and team, the tools to "
                 "do the job, and your own well-being, including sleep, stress and work-life balance. "
                 "Clarifying expectations with your manager is often the quickest win."]},
    {"id": "work.soft_skills",
     "any": ["soft skill*", "skill*", "qualit*", "strength*"],
     "also": [["job", "jobs", "work", "workplace", "employer*", "career*", "resume*", "interview*", "hire",
               "hiring", "professional"]],
     "not": ["cooking", "kitchen", "computer skill*", "technical skill*", "coding", "programming", "sport*"],
     "answers": ["The skills employers value most are communication, teamwork, problem-solving, adaptability, "
                 "time management, leadership, critical thinking and a strong work ethic, plus the technical "
                 "skills of your field. Good communication pays off in every role."]},
    {"id": "work.remote_jobs",
     "any": ["remote job*", "work from home job*", "jobs i can do from home", "online job*", "remote work job*",
             "home based job*"],
     "answers": ["Common remote jobs are customer support, software development, web and graphic design, "
                 "writing and editing, digital marketing, virtual assistant work, online tutoring and teaching, "
                 "bookkeeping, data entry and translation. FlexJobs, We Work Remotely and LinkedIn's remote "
                 "filter are good places to search."]},
    {"id": "work.side_hustles",
     "any": ["side hustle*", "side job*", "side gig*", "ways to make extra money", "extra income", "make money on the side",
             "ways to earn extra"],
     "answers": ["Popular side hustles are freelancing (writing, design, coding), tutoring, pet sitting and dog "
                 "walking, food delivery or rideshare driving, selling crafts on Etsy, reselling clothes on "
                 "eBay or Poshmark, and babysitting. Start with a skill you already have, so there's nothing "
                 "to buy upfront."]},
    {"id": "work.walking_benefits",
     "any": ["benefit*", "advantage*", "pros", "reason*", "good thing*"],
     "also": [["walk", "walking", "walks"]],
     "answers": ["Walking to work builds daily exercise into your routine, strengthens your heart, helps manage "
                 "weight and lowers stress, so you arrive more alert. It also saves money on gas, parking or "
                 "fares, cuts your carbon footprint, and gives you time to think or listen to a podcast."]},
    {"id": "work.remote_benefits",
     "any": ["benefit*", "advantage*", "pros", "reason*", "good thing*"],
     "also": [["remote work*", "working from home", "work from home", "working remotely", "telecommut*", "hybrid work*"]],
     "answers": ["Working from home saves commuting time and money, gives you more flexibility for family and "
                 "errands, often means fewer interruptions for focused work, and lets companies hire from "
                 "anywhere. The trade-offs are loneliness and blurred boundaries, so a set routine and a "
                 "dedicated workspace help."]},
    # ---- education
    {"id": "edu.learning_platforms",
     "any": ["learning platform*", "online course*", "online class*", "e learning*", "elearning", "online learning",
             "learning site*", "learning website*", "course platform*", "platform*", "website*", "sites",
             "resource*"],
     "also": [["learn*", "course*", "class*", "education*", "study", "studying", "skill*", "teach*", "online"]],
     "not": ["kids", "children", "history", "music", "coding", "programming", "python", "language*",
             "mental health", "e commerce", "shopping", "social media", "streaming"],
     "weight": -0.01,
     "answers": ["Popular online learning platforms are Coursera and edX (university courses, many free to "
                 "audit), Khan Academy (free, great for school subjects), Udemy (affordable practical courses), "
                 "LinkedIn Learning (career skills), Skillshare (creative skills) and Duolingo for languages."],
     "pick": "For free school-level learning start with Khan Academy; for university-style courses, Coursera or edX."},
    {"id": "edu.kids_apps",
     "any": ["educational app*", "learning app*", "app", "apps", "games", "websites", "sites", "educational game*",
             "learning game*"],
     "also": [["kid", "kids", "child", "children", "toddler*", "preschool*", "son", "daughter"],
              ["educational", "learn*", "education", "school", "math", "reading", "teach*"]],
     "answers": ["Great educational apps for kids are Khan Academy Kids (free, ages 2 to 8), PBS Kids Games, "
                 "Duolingo ABC for early reading, Prodigy for math, ScratchJr for coding, Epic! for children's "
                 "books and Toca Boca for creative play. Khan Academy Kids is the best free all-rounder."]},
    {"id": "edu.history_resources",
     "any": ["resource*", "website*", "sites", "podcast*", "channel*", "books", "ways to learn"],
     "also": [["history"]],
     "answers": ["Good resources for learning history are Khan Academy, Crash Course World History and US "
                 "History on YouTube, the BBC History website, the Smithsonian's online collections, "
                 "History.com, and podcasts like Hardcore History and The Rest Is History. Your library's free "
                 "apps like Libby add audiobooks too."]},
    {"id": "edu.coding_resources",
     "any": ["resource*", "website*", "sites", "course*", "platform*", "ways to learn", "places to learn"],
     "also": [["coding", "programming", "python", "javascript", "code", "web development"]],
     "answers": ["Great resources for learning to code are freeCodeCamp (free, project-based), Harvard's CS50 "
                 "on edX, Codecademy, The Odin Project for web development, Python's official tutorial, and "
                 "Automate the Boring Stuff with Python (free online). Building a small project of your own is "
                 "the best teacher."]},
    {"id": "edu.language_learning",
     "any": ["language learning app*", "language app*", "resource*", "app*", "website*", "ways to learn",
             "platform*"],
     "also": [["language*", "spanish", "french", "german", "italian", "japanese", "mandarin", "chinese", "korean"]],
     "not": ["programming", "coding", "code"],
     "answers": ["Popular ways to learn a language are apps like Duolingo, Babbel, Busuu and Memrise, Anki "
                 "flashcards for vocabulary, iTalki or Preply for lessons with a tutor, podcasts like Coffee "
                 "Break Spanish or French, and shows with subtitles. A weekly conversation with a real person "
                 "speeds things up most."]},
    {"id": "edu.languages_to_learn",
     "any": ["language*"],
     "also": [["learn*", "study", "popular", "useful", "speak"]],
     "not": ["programming", "coding", "code", "developer*", "software", "computer science", "app*",
             "resource*", "body language", "sign language", "love language*", "parts of speech", "spoken",
             "most common", "world"],
     "weight": -0.02,
     "answers": ["Popular languages to learn are Spanish (widely spoken and easy for English speakers), French, "
                 "Mandarin Chinese, German, Japanese, Italian, Korean and Arabic. Spanish and Italian are among "
                 "the quickest for English speakers to pick up."]},
    {"id": "edu.school_holiday_activities",
     "any": ["thing* to do", "activit*", "idea*", "fun thing*"],
     "also": [["school", "class", "classroom", "students"], ["holiday*", "christmas", "halloween", "festive",
                                                             "end of year", "last day"]],
     "answers": ["Fun holiday activities at school include a class party with games, making cards or crafts like "
                 "paper snowflakes and ornaments, a holiday movie or story time, a cookie or hot chocolate "
                 "social, a gift swap or Secret Santa, a talent show, and a door-decorating contest between "
                 "classes."]},
    {"id": "edu.school_subjects",
     "any": ["school subject*", "subjects", "subject*"],
     "also": [["school", "study", "learn", "student*", "class*", "college", "university"]],
     "not": ["career*", "job*", "health*", "medic*", "nurs*"],
     "answers": ["The core school subjects are math, English or language arts, science (biology, chemistry and "
                 "physics), and history or social studies, plus art, music, physical education, a foreign "
                 "language and computing."]},
    {"id": "edu.subjects_health_career",
     "any": ["subject*", "classes", "courses"],
     "also": [["career*", "job*", "work"], ["health*", "medic*", "nurs*", "doctor*", "hospital*"]],
     "answers": ["For a career in healthcare, focus on biology and chemistry first, then math (especially "
                 "statistics), physics, and English for clear communication. Psychology, anatomy and health "
                 "science classes help too, and volunteering at a hospital or clinic shows real commitment."]},
    {"id": "edu.extracurriculars",
     "any": ["extracurricular*", "after school activit*", "after school club*", "school club*", "clubs",
             "club*"],
     "also": [["school", "student*", "college", "extracurricular*", "after school", "kids", "teen*"]],
     "not": ["golf", "night*", "book club*"],
     "answers": ["Popular extracurriculars are sports teams, music (band, choir, orchestra), drama, debate and "
                 "Model UN, student government, robotics or coding clubs, the school newspaper or yearbook, art "
                 "clubs and volunteering. Colleges care more about depth in one or two than a long list."]},
    {"id": "edu.study_techniques",
     "any": ["study technique*", "study method*", "study strateg*", "study habit*", "ways to study",
             "studying technique*", "learning technique*", "learning strateg*", "memory technique*",
             "memorization technique*"],
     "answers": ["The most effective study techniques are active recall (test yourself instead of rereading), "
                 "spaced repetition (review over several days, for example with Anki flashcards), the Pomodoro "
                 "method (25 minutes on, 5 off), explaining ideas in your own words (the Feynman technique) and "
                 "mixing different types of problems."]},
    {"id": "edu.learning_styles",
     "any": ["learning style*", "styles of learning", "types of learner*", "kinds of learner*", "learner type*"],
     "answers": ["The commonly cited learning styles are visual, auditory, reading and writing, and kinesthetic "
                 "(hands-on), known as VARK. Research shows matching teaching to one style doesn't improve "
                 "results much, so mixing methods, like reading, drawing diagrams and testing yourself, works "
                 "best for everyone."]},
    {"id": "edu.degrees",
     "any": ["degree*"],
     "also": [["type*", "kind*", "college", "university", "academic", "levels", "different"]],
     "not": ["temperature", "angle*", "celsius", "fahrenheit", "burn*"],
     "answers": ["The main types of degrees are associate degrees (two years), bachelor's degrees (usually four "
                 "years, like a BA or BS), master's degrees (one to two more years, like an MA, MS or MBA), "
                 "doctorates (PhD), and professional degrees such as an MD for doctors or a JD for lawyers."]},
    {"id": "edu.teaching_methods",
     "any": ["teaching method*", "teaching style*", "teaching strateg*", "teaching technique*",
             "instructional strateg*", "ways to teach"],
     "answers": ["Common teaching methods are direct instruction (the teacher explains), inquiry-based and "
                 "project-based learning, cooperative group work, the flipped classroom (watch lessons at home, "
                 "practice in class), Montessori-style hands-on learning, and differentiated instruction for "
                 "different levels."]},
    # ---- shopping
    {"id": "shop.personalized_gifts",
     "any": ["personalized gift*", "personalised gift*", "custom gift*", "customized gift*", "engraved gift*",
             "monogrammed gift*"],
     "answers": ["Popular personalized gifts are engraved jewelry like a name necklace or initial bracelet, a "
                 "custom photo book or calendar, monogrammed towels or tote bags, an engraved watch or wallet, a "
                 "star map print of a special date, a custom pet portrait, and personalized mugs or cutting "
                 "boards."]},
    {"id": "shop.gifts_her",
     "any": ["gift*", "present*"],
     "also": [["sister", "mom", "mother", "mum", "wife", "girlfriend", "grandma", "grandmother", "aunt", "her",
               "woman", "women", "niece", "daughter", "best friend"]],
     "not": ["personalized", "personalised", "custom", "baby", "graduat*", "wedding", "new mom", "new mother",
             "newborn"] + _KID_AGE,
     "answers": ["Gift ideas she'll love are a cozy cashmere or knit scarf, a nice candle, a skincare or spa "
                 "set, dainty jewelry, a good book or Kindle, a framed photo or photo book, a class or "
                 "experience like pottery or a concert, and her favorite treats in a gift basket."]},
    {"id": "shop.gifts_him",
     "any": ["gift*", "present*"],
     "also": [["brother", "dad", "father", "husband", "boyfriend", "grandpa", "grandfather", "uncle", "him",
               "man", "men", "nephew", "son", "guy"]],
     "not": ["personalized", "personalised", "custom", "baby", "graduat*", "wedding"] + _KID_AGE,
     "answers": ["Gift ideas he'll enjoy are a quality wallet or watch, wireless earbuds, a grilling or "
                 "coffee gadget, a nice whiskey or craft beer sampler, a book or vinyl record, tickets to a "
                 "game or concert, a cozy hoodie, or gear for his hobby, like golf balls or fishing tackle."]},
    {"id": "shop.gifts_kids",
     "any": ["gift*", "present*", "toy*"],
     "also": [["kid", "kids", "child", "children", "toddler*", "boy", "girl", "year old"] + _KID_AGE],
     "not": ["dog*", "cat*", "pet*"],
     "answers": ["Popular gifts for kids are LEGO sets, art and craft kits, board games like Ticket to Ride "
                 "First Journey or Outfoxed, science kits, picture books or a chapter-book series, outdoor toys "
                 "like a scooter or kite, and Magna-Tiles for little builders."]},
    {"id": "shop.gifts_teachers",
     "any": ["gift*", "present*"],
     "also": [["teacher*", "coach*", "tutor*"]],
     "answers": ["Teachers love a heartfelt handwritten note from the student, gift cards for coffee, books or "
                 "Amazon, a nice mug with good coffee or tea, a plant, classroom supplies they can use, and "
                 "a small candle or hand cream. A group gift card from the whole class goes furthest."]},
    {"id": "shop.gifts_coworkers",
     "any": ["gift*", "present*"],
     "also": [["coworker*", "co worker*", "colleague*", "boss", "office", "secret santa", "employee*"]],
     "answers": ["Easy gifts for coworkers are a nice mug with coffee or tea, a small plant or succulent, "
                 "gourmet chocolates, a desk organizer, a gift card for a local cafe, a scented candle, or a "
                 "fun notebook and pen. Keep it around $15 to $25 for office gift swaps."]},
    {"id": "shop.gifts_general",
     "any": ["gift idea*", "gift*", "present*"],
     "not": ["personalized", "personalised", "custom", "sister", "mom", "mother", "wife", "girlfriend", "brother",
             "dad", "father", "husband", "boyfriend", "kid*", "child*", "teacher*", "coworker*", "colleague*",
             "dog*", "cat*", "pet*", "wrap*", "card*"],
     "weight": -0.02,
     "answers": ["Popular gift ideas are a cozy blanket or candle, a good book, wireless earbuds, a gourmet food "
                 "or coffee sampler, a framed photo or photo book, an experience like a cooking class or "
                 "concert tickets, a plant, or a subscription box tied to their hobby."]},
    {"id": "shop.grocery_list",
     "any": ["shopping list*", "grocery list*", "groceries", "grocery staple*", "grocery essential*",
             "grocery item*", "things to buy", "things i should buy", "essentials", "basics", "staples",
             "pantry staple*", "pantry essential*"],
     "also": [["shopping", "grocer*", "supermarket", "store", "list", "pantry", "kitchen", "food"]],
     "not": ["wardrobe", "clothes", "baby", "camp*", "beach*", "travel*", "hik*"],
     "answers": ["A good basic grocery list: milk, eggs, bread, butter, cheese and yogurt; fruit and vegetables "
                 "like bananas, apples, onions, potatoes and salad greens; proteins such as chicken, beans or "
                 "tofu; pantry staples like rice, pasta, canned tomatoes and oats; plus coffee or tea. Plan a "
                 "few meals first, then shop by store section."]},
    {"id": "shop.bulk_benefits",
     "any": ["benefit*", "advantage*", "pros", "reason*", "good thing*"],
     "also": [["bulk", "wholesale", "costco", "warehouse club*", "large quantit*"]],
     "answers": ["Buying in bulk lowers the price per unit, cuts down on shopping trips, means you rarely run "
                 "out of staples and uses less packaging. It works best for non-perishables like rice, pasta, "
                 "toilet paper and cleaning supplies, or foods you can freeze; just avoid perishables you won't "
                 "finish."]},
    {"id": "shop.shipping",
     "any": ["shipping option*", "shipping method*", "delivery option*", "shipping", "delivery method*",
             "ways to ship"],
     "answers": ["Common shipping options are standard ground shipping (usually 3 to 7 business days, often "
                 "free over a minimum spend), expedited or two-day shipping, overnight or next-day delivery, "
                 "same-day delivery in some cities, and free in-store or curbside pickup. Check the return "
                 "policy before you order, too."]},
    {"id": "shop.payment_methods",
     "any": ["payment method*", "payment option*", "ways to pay", "methods of payment", "forms of payment"],
     "answers": ["Common payment methods are credit and debit cards, PayPal, Apple Pay and Google Pay, "
                 "buy-now-pay-later services like Klarna and Afterpay, gift cards, bank transfers and cash. "
                 "Credit cards and PayPal give the strongest buyer protection for online orders."]},
    {"id": "shop.grocery_delivery",
     "any": ["grocery delivery*", "delivery service*", "delivery app*", "food delivery*", "meal kit*"],
     "answers": ["Popular grocery delivery services are Instacart (shops many local stores), Amazon Fresh and "
                 "Whole Foods through Amazon, Walmart+, Target's Shipt and most supermarkets' own apps, plus "
                 "DoorDash and Uber Eats for quick top-ups. Enter your zip code in each app to see which ones "
                 "deliver to you."]},
    {"id": "shop.discount_stores",
     "any": ["discount store*", "discount retailer*", "budget store*", "cheap store*", "thrift store*",
             "outlet*", "stores to save money", "affordable store*"],
     # Wall sockets are "outlets" too: "What are the best outlet covers for babies?"
     "not": ["outlet cover*", "outlet plug*", "outlet cap*", "electrical outlet*", "power outlet*", "wall outlet*",
             "electric outlet*", "socket*", "gfci", "wiring", "breaker*", "childproof*", "babyproof*", "baby proof*",
             "child proof*", "poking"],
     "answers": ["Popular stores for bargains are Walmart, Target, Costco and Sam's Club for bulk, Aldi and "
                 "Lidl for groceries, TJ Maxx, Marshalls and Ross for discounted brands, Dollar Tree, outlet "
                 "malls, and thrift stores like Goodwill for clothes and furniture."]},
    {"id": "shop.electronics_deals",
     "any": ["sale*", "deal*", "discount*"],
     "also": [["electronic*", "tech", "laptop*", "tv", "tvs", "phone*"]],
     "not": ["near me", "today", "right now", "currently", "happening now"],
     "answers": ["The biggest electronics sales usually come on Black Friday and Cyber Monday, Amazon Prime Day "
                 "in July, back-to-school season, and after big product launches when older models drop in "
                 "price. Price trackers like CamelCamelCamel and Honey help you spot a real deal."]},
    {"id": "shop.new_parent_gifts",
     "any": ["gift*", "present*"],
     "also": [["new mom", "new mother", "new parent*", "new dad", "baby shower", "newborn", "new baby",
               "just had a baby"]],
     "answers": ["Thoughtful gifts for a new mom are freezer meals or a meal delivery gift card, a cozy robe and "
                 "slippers, a big insulated water bottle, a baby carrier or nursing pillow, a photo book or "
                 "framed newborn photo, and above all an offer of help: babysitting, laundry or a grocery run."]},
]
