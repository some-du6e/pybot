"""Everyday how-tos for phones and computers: screenshots and screen recording, showing a phone
or laptop on the TV, moving photos to a computer, moving to a new phone, finding a lost phone,
uninstalling apps, keyboard shortcuts, Wi-Fi passwords, cleaning screens, shutting down at night,
charging habits, getting rid of old devices, organizing files, eye strain, learning the basics,
helping parents with tech, pop-ups and ads, to-do apps and Linux."""

PHONE = ["phone", "phones", "phone's", "smartphone", "smartphones", "iphone", "iphones", "android", "cellphone",
         "cell phone", "tablet", "tablets", "ipad", "ipads"]
COMPUTER = ["computer", "computers", "computer's", "laptop", "laptops", "laptop's", "pc", "pcs", "mac", "macbook",
            "desktop", "chromebook", "windows", "imac"]
DEVICE = PHONE + COMPUTER + ["device", "devices"]
ELDERS = ["mom", "dad", "mum", "mother", "father", "parents", "grandma", "grandpa", "grandmother", "grandfather",
          "grandparents", "elderly", "senior", "seniors", "older", "aging", "nan", "nana"]
TECH = ["computer", "computers", "smartphone", "smartphones", "iphone", "tablet", "ipad", "technology", "internet",
        "email", "video call*", "facetime", "zoom", "whatsapp", "texting", "online", "phone", "laptop", "apps"]
SLEEP = ["sleep better", "fall asleep", "bedtime", "insomnia", "my sleep", "to sleep", "sleep quality"]

BEGINNERS = ("Start with the everyday basics: using the mouse or touchscreen, opening apps, browsing the web, email "
             "and video calls. GCFGlobal.org has free step-by-step lessons for complete beginners, local libraries "
             "often run free classes and one-on-one help, and YouTube has short how-to videos for almost any "
             "task. Practice a little every day and write down the steps you use often.")

ENTRIES = [
    {"id": "technology.howto.screenshot",
     "any": ["screenshot", "screenshots", "screen shot", "screen shots", "screen capture", "capture my screen",
             "capture the screen", "print screen", "screen grab", "snip", "snipping tool"],
     "not": ["record", "recording", "video"],
     "answers": ["On Windows press Windows+Shift+S to snip part of the screen (or PrtScn for all of it); on a Mac "
                 "press Cmd+Shift+3 for the whole screen or Cmd+Shift+4 to drag a box. On an iPhone press the side "
                 "button and volume up together, and on most Android phones hold power and volume down. The "
                 "picture lands in your Photos or Pictures folder, or on the Mac desktop."]},
    {"id": "technology.howto.screen_recording",
     "any": ["screen record*", "record my screen", "record the screen", "recording my screen", "screen recorder*",
             "record what is on my screen", "capture video of my screen"],
     "answers": ["On an iPhone, add Screen Recording to Control Center (Settings > Control Center), then tap its "
                 "button; most Android phones have Screen Record in the quick settings panel. On Windows the "
                 "Snipping Tool has a Record option (or press Windows+Alt+R in Xbox Game Bar), and on a Mac press "
                 "Cmd+Shift+5 and choose Record. For tutorials with your webcam too, OBS Studio and Loom are "
                 "free."]},
    {"id": "technology.howto.phone_to_tv",
     "any": ["screen mirror*", "mirror my", "mirroring", "cast my", "casting", "chromecast", "airplay",
             "hdmi cable", "hdmi"],
     "also": [DEVICE + ["tv", "television", "screen", "projector", "monitor"]],
     "not": ["buy", "buying", "which tv", "best tv", "recommend*", "fishing", "fish", "movie", "film", "actor*"],
     "answers": ["The simplest way is an HDMI cable from the laptop to the TV (phones need a USB-C or Lightning to "
                 "HDMI adapter), then choose that HDMI input with the TV remote. Wirelessly, iPhones and Macs use "
                 "AirPlay with an Apple TV or an AirPlay-compatible smart TV, and Android phones and the Chrome "
                 "browser can cast to a Chromecast, Google TV or most smart TVs from the Cast or Screen "
                 "Mirroring button."]},
    {"id": "technology.howto.phone_to_tv_ask",
     "any": ["connect", "connecting", "hook up", "hooking up", "mirror", "cast", "display", "put my", "show my",
             "get my", "project", "watch videos from my", "watch my", "play videos from my", "stream from my",
             "share my screen"],
     "also": [DEVICE, ["tv", "television", "big screen", "projector", "smart tv"]],
     "not": ["buy", "buying", "which tv", "best tv", "recommend*", "kid", "kids", "child", "children",
             "screen time", "too much", "wifi", "wi fi", "internet", "speaker*", "soundbar", "headphones"],
     "answers": ["The simplest way is an HDMI cable from the laptop to the TV (phones need a USB-C or Lightning to "
                 "HDMI adapter), then choose that HDMI input with the TV remote. Wirelessly, iPhones and Macs use "
                 "AirPlay with an Apple TV or an AirPlay-compatible smart TV, and Android phones and the Chrome "
                 "browser can cast to a Chromecast, Google TV or most smart TVs from the Cast or Screen "
                 "Mirroring button."]},
    {"id": "technology.howto.photos_to_computer",
     "any": ["transfer photos", "transfer my photos", "transfer pictures", "transfer my pictures", "move photos",
             "move my photos", "move pictures", "move my pictures", "copy photos", "copy my photos",
             "get photos off", "get my photos off", "get pictures off", "get my pictures off",
             "photos from my phone to", "pictures from my phone to", "photos to my computer",
             "pictures to my computer", "photos to my laptop", "pictures to my laptop", "photos onto my computer",
             "download photos from my phone", "download my photos", "import photos", "import my photos"],
     "not": ["new phone", "print", "printing", "prints", "album", "frame"],
     "answers": ["Plug the phone into the computer with its cable and unlock it: on Windows, open the Photos app "
                 "and choose Import; on a Mac, open Photos or Image Capture. Wirelessly, turn on iCloud Photos or "
                 "Google Photos backup on the phone and the pictures appear at icloud.com or photos.google.com, "
                 "ready to download, and AirDrop is quickest from an iPhone to a Mac."]},
    {"id": "technology.howto.new_phone_transfer",
     "any": ["transfer everything", "transfer my data", "transfer data", "transfer all my", "move everything",
             "move my data", "move all my data", "move all my stuff", "data over", "everything over",
             "switch from android to iphone", "switching from android to iphone", "switch from iphone to android",
             "switching from iphone to android", "switch to iphone", "switch to android", "switching to iphone",
             "switching to android", "set up my new phone", "setting up my new phone", "set up a new phone",
             "setting up a new phone", "transfer my contacts", "move my contacts", "old phone to my new phone",
             "old phone to new phone", "to my new phone", "to the new phone", "onto my new phone",
             "to a new phone"],
     "also": [PHONE + ["contacts", "photos", "data", "new one"]],
     "not": ["number", "carrier", "sim only", "buy", "buying", "which phone", "should i get", "recommend*",
             "should i", "worth", "or keep", "upgrade"],
     "answers": ["Keep both phones charged and on Wi-Fi. From iPhone to iPhone, hold them side by side during setup "
                 "and Quick Start copies everything; between Android phones, sign in with the same Google account "
                 "and follow the copy prompts (Samsung's Smart Switch also works). Going from Android to iPhone, "
                 "use Apple's Move to iOS app; from iPhone to Android, use the cable or app the setup screen "
                 "offers. WhatsApp chats have their own transfer option in its settings."]},
    {"id": "technology.howto.lost_phone",
     "any": ["lost my phone", "lost my iphone", "find my phone", "find my iphone", "phone was stolen",
             "phone got stolen", "stolen phone", "lost phone", "misplaced my phone", "can not find my phone",
             "find a lost phone", "track my phone", "locate my phone", "phone is missing", "left my phone",
             "phone stolen", "lost my cell phone", "lost my android", "someone stole my phone", "find my device",
             "find my lost"],
     "not": ["number", "contacts", "photos", "kid", "kids", "child", "son", "daughter"],
     "answers": ["Use Find My on another Apple device or at icloud.com/find for an iPhone, or Google's Find My "
                 "Device at google.com/android/find for Android: you can see it on a map, make it ring, lock it "
                 "with a message and, as a last resort, erase it. If it was stolen, don't go after it yourself; "
                 "report it to the police and your carrier, who can block it, and change your main passwords."]},
    {"id": "technology.howto.uninstall",
     "any": ["uninstall", "uninstalling", "remove a program", "remove programs", "delete a program",
             "delete programs", "remove an app", "delete an app", "remove apps", "delete apps", "get rid of an app",
             "get rid of apps", "bloatware", "remove software", "delete software"],
     "not": ["account", "instagram", "facebook", "tiktok", "social media"],
     "answers": ["On Windows go to Settings > Apps > Installed apps, click the three dots next to the program and "
                 "choose Uninstall; on a Mac, drag the app from Applications to the Trash. On an iPhone, press and "
                 "hold the app icon and tap Remove App, and on Android press and hold it and choose Uninstall. "
                 "Deleting an app doesn't cancel a subscription, so cancel that in your app store account "
                 "first."]},
    {"id": "technology.howto.keyboard_shortcuts",
     "any": ["keyboard shortcut*", "shortcut keys", "hotkeys", "hot keys", "computer shortcuts", "useful shortcuts",
             "shortcuts on my", "shortcuts for windows", "shortcuts for mac"],
     "answers": ["The ones worth learning first: Ctrl+C, Ctrl+V and Ctrl+X to copy, paste and cut, Ctrl+Z to undo, "
                 "Ctrl+F to find a word on a page, Ctrl+T and Ctrl+Shift+T to open and reopen browser tabs, "
                 "Alt+Tab to switch windows, and Windows+L to lock the screen. On a Mac use Cmd instead of Ctrl, "
                 "Cmd+Tab to switch apps and Cmd+Space to search for anything."]},
    {"id": "technology.howto.wifi_password",
     "any": ["wifi password", "wi fi password", "wireless password", "network password", "router password",
             "password for my wifi", "password for the wifi", "password for my wi fi", "password for the wi fi"],
     "not": ["change", "changing", "secure", "strong", "neighbor*", "neighbour*", "hack*", "stealing", "steal"],
     "answers": ["If it's never been changed, the Wi-Fi name and password are printed on a sticker on your router. "
                 "A device that's already connected can show it: on an iPhone, go to Settings > Wi-Fi, tap the "
                 "network and tap Password; on Android, open the network and tap Share for a QR code that others "
                 "can scan; on Windows, it's in the network's properties. To change it, log in to the router's "
                 "app or admin page."]},
    {"id": "technology.howto.cleaning",
     "any": ["laptop", "computer", "keyboard", "screen", "monitor", "phone", "tablet", "ipad", "mouse",
             "touchscreen", "earbuds", "airpods", "phone case"],
     "also": [["clean", "cleaning", "wipe", "wiping", "dust", "dusty", "sticky", "smudge*", "fingerprint*",
               "disinfect*", "sanitize", "sanitizing", "crumbs", "greasy", "dirty", "grime"]],
     "not": ["storage", "space", "memory", "junk", "files", "up my", "virus*", "malware", "clean install",
             "cache", "cookies", "history", "kitchen", "window*", "house", "bathroom", "car", "tv",
             "television", "sunscreen", "screen door", "spill*", "spilled", "water", "liquid", "droppings",
             "trap", "traps", "pest*", "rodent*", "overheat*"],
     "answers": ["Turn it off first. Wipe the screen with a dry microfiber cloth, then with one lightly dampened "
                 "with water for smudges (a 70% isopropyl alcohol wipe is also fine for keyboards and phones), "
                 "and never spray liquid directly onto it or use window cleaner. Hold a laptop keyboard at an "
                 "angle and blow out crumbs with short bursts of compressed air."]},
    {"id": "technology.howto.shutdown_or_sleep",
     "any": ["turn off my computer", "turn off my laptop", "shut down my computer", "shut down my laptop",
             "shut off my computer", "shut off my laptop", "shutdown", "shut down", "shutting down",
             "turn it off at night", "leave my computer on", "leave my laptop on", "sleep mode", "restart my computer",
             "restart my phone", "restart my laptop", "turn off my phone", "turning off my computer",
             "turning off my laptop", "reboot", "rebooting", "turn my computer off", "turn my laptop off"],
     "also": [DEVICE,
              ["night", "every night", "should i", "is it bad", "is it okay", "is it ok", "better", "how often",
               "overnight", "leave", "all the time", "every day", "daily", "do i need", "necessary", "good idea"]],
     "not": SLEEP + ["keeps", "by itself", "randomly", "will not", "can not", "itself", "on its own", "frozen",
                     "freez*"],
     "answers": ["Sleep mode is fine day to day: it uses very little power and wakes instantly. Do restart your "
                 "computer or phone at least once a week, though, since that clears memory, finishes installing "
                 "updates and fixes many small glitches. Shut it down fully if you won't use it for several "
                 "days."]},
    {"id": "technology.howto.charging_habits",
     "any": ["charge my phone overnight", "charging overnight", "charge overnight", "charged overnight",
             "leave my phone charging", "leave it charging", "leave my laptop plugged in", "leave it plugged in",
             "keep it plugged in", "keep my laptop plugged in", "let my battery die", "let the battery die",
             "drain the battery", "let it die", "charge to 100", "100 percent", "80 percent",
             "ruin the battery", "ruin my battery", "damage the battery", "damage my battery",
             "bad for the battery", "bad for my battery", "good for the battery", "battery lifespan",
             "fast charging", "fast charger*", "wireless charging", "wireless charger*", "charging habits",
             "kill the battery", "plugged in all the time", "overcharg*", "always plugged in"],
     "also": [DEVICE + ["battery", "batteries", "charge", "charging", "charger"]],
     "not": ["car", "cars", "electric car*", "ev", "scooter", "bike", "buy", "buying", "which charger"],
     "answers": ["Charging overnight is fine: phones stop at 100%, and newer ones (Optimized Battery Charging on "
                 "iPhone, Adaptive Charging on Android) hold at 80% until shortly before you wake. What wears a "
                 "lithium-ion battery out is heat and running it down to 0% often, so top up whenever it suits "
                 "you, don't charge under a pillow or in a hot car, and keep it roughly between 20 and 80% when "
                 "you can."]},
    {"id": "technology.howto.old_devices",
     "any": ["old phone", "old phones", "old laptop", "old laptops", "old computer", "old computers", "old tablet",
             "old ipad", "old iphone", "old electronics", "old devices", "e waste", "electronic waste", "old pc",
             "old macbook", "used phone", "used laptop"],
     "also": [["recycle", "recycling", "get rid", "dispose", "disposing", "throw away", "throw out", "sell",
               "selling", "trade in", "trade it in", "donate", "donating", "wipe", "what to do with",
               "what do i do with", "what should i do with", "reuse", "safely"]],
     "not": ["data over", "move my data", "transfer"],
     "answers": ["First back it up, sign out of iCloud or your Google account, and do a factory reset so none of "
                 "your data goes with it. Then trade it in (Apple, Samsung, carriers and big electronics stores "
                 "give credit even for older models), sell it on a site like Swappa or Facebook Marketplace, or "
                 "drop it at an e-waste recycler; many electronics stores take old phones and computers for free. "
                 "Don't put it in the trash, since the batteries can start fires."]},
    {"id": "technology.howto.organize_files",
     "any": ["organize my files", "organize my digital", "organizing my digital", "organize digital",
             "organizing digital", "digital files", "digital clutter", "organize my photos", "organize my pictures",
             "organizing my photos", "organize my computer", "organize my desktop", "organize my documents",
             "messy desktop", "file organization", "organize files", "organise my files", "organise my photos",
             "digital photos", "organize my laptop", "folders on my computer", "declutter my computer",
             "declutter my phone", "digital declutter*"],
     "answers": ["Make a few top-level folders (Work, Home, Finances, Photos) with year subfolders, and start file "
                 "names with the date, like 2024-05-12 Tax return, so they sort themselves. Clear out your Desktop "
                 "and Downloads folders once a week, and keep everything in a synced cloud folder such as OneDrive, "
                 "Google Drive or iCloud so it's backed up and searchable. For photos, Google Photos and Apple "
                 "Photos sort by date, place and face automatically."]},
    {"id": "technology.howto.eye_strain",
     "any": ["eye strain", "eyestrain", "strain my eyes", "strain on my eyes", "tired eyes", "eyes hurt",
             "eyes are tired", "eyes get tired", "protect my eyes", "dry eyes", "blue light", "eyes from screens",
             "eyes from my screen", "eyes from the screen", "computer vision syndrome", "headaches from",
             "screen headache*", "eyes feel"],
     "also": [["screen", "screens", "computer", "computers", "laptop", "phone", "monitor", "tablet", "blue light",
               "computer vision", "staring", "all day", "devices", "gaming"]],
     "answers": ["Follow the 20-20-20 rule: every 20 minutes, look at something about 20 feet (6 meters) away for "
                 "20 seconds. Keep the screen an arm's length away and slightly below eye level, match its "
                 "brightness to the room, enlarge the text instead of leaning in, and blink often, since staring "
                 "at screens cuts blinking roughly in half. If headaches or blurriness continue, get an eye exam; "
                 "you may need glasses for computer distance."]},
    {"id": "technology.howto.beginners",
     "any": ["computer basics", "basic computer skills", "new to computers", "learn to use a computer",
             "learn how to use a computer", "learn to use computers", "learn how to use computers",
             "learn to use a smartphone", "learn how to use a smartphone", "learn to use my phone",
             "learn how to use my phone", "learn to use an iphone", "learn how to use an iphone",
             "learn to use my iphone", "technology for seniors", "seniors with technology",
             "not good with technology", "not tech savvy", "bad with technology", "computer classes",
             "computer class", "learn technology", "comfortable with technology", "struggle with technology",
             "afraid of technology", "intimidated by technology", "basics of computers", "computer illiterate",
             "not good with computers", "bad with computers", "new to smartphones"],
     "not": ELDERS + ["programming", "coding", "science", "degree", "career", "resume", "job", "jobs"],
     "answers": [BEGINNERS]},
    {"id": "technology.howto.helping_elders",
     "any": ["teach", "teaching", "show", "showing", "learn", "learning", "explain", "how to use",
             "get comfortable", "get used to", "set up", "setting up", "use a", "use an", "use the", "use his",
             "use her", "use their"],
     "also": [ELDERS, TECH],
     "not": ["programming", "coding", "scam*", "fraud", "hack*", "phishing", "lost", "stolen", "gift", "gifts",
             "buy", "buying", "present", "which phone", "best phone", "live with", "moving in", "nursing home",
             "dementia", "doctor", "health", "medication*", "cook*", "recipe*", "garden*", "communicat*",
             "stay in touch"],
     "answers": ["Go slowly with one or two goals they care about, like video calls with the grandkids or reading "
                 "email, and let them hold the device while you talk them through it. Write the steps down in "
                 "their own words, turn up the text size, and put shortcuts on the home screen. Free help exists "
                 "too: GCFGlobal.org has simple lessons, and many libraries and senior centers run beginner tech "
                 "classes."]},
    {"id": "technology.howto.popups_ads",
     "any": ["pop up", "pop ups", "popups", "popup", "ads", "ad blocker*", "adblock*", "advertisements", "adverts",
             "ad blocking"],
     "also": [["browser", "chrome", "safari", "firefox", "edge", "computer", "laptop", "phone", "website",
               "websites", "online", "internet", "youtube", "block", "blocker", "stop", "get rid", "remove",
               "too many", "so many", "annoying", "keep getting", "keep popping", "keeps popping"]],
     "not": ["cookies", "cookie", "virus", "malware", "career", "marketing", "advertise my", "run ads",
             "facebook ads", "google ads", "instagram ads", "advertising my", "my business", "tv ads",
             "commercials", "job ads", "kid", "kids", "pop up shop*", "pop up store*", "pop up restaurant*",
             "pop up event*", "pop up market*", "pop up tent*", "pop up camper*"],
     "answers": ["Turn on your browser's pop-up blocker (it's on by default in Chrome, Safari, Edge and Firefox) and "
                 "add a reputable ad blocker such as uBlock Origin or AdGuard, or use Brave, which blocks ads "
                 "built in. Many \"pop-ups\" are really site notifications you allowed by accident, so remove "
                 "those in the browser's site settings under Notifications. If ads appear even outside the "
                 "browser, scan for adware and remove apps or extensions you don't recognize."]},
    {"id": "technology.howto.todo_apps",
     "any": ["to do list", "to do lists", "to do app*", "todo app*", "todo list*", "task app*", "task manager app*",
             "task management", "keep track of my tasks", "track my tasks", "organize my tasks",
             "productivity app*", "planner app*", "reminder app*", "reminders app", "app for tasks",
             "app to keep track", "app to organize", "apps to organize", "productivity tools", "app for my tasks"],
     "not": ["kid", "kids", "chore chart", "chores", "budget*", "money", "spending", "workout*", "fitness",
             "habit*", "meal*", "grocery", "recipe*"],
     "answers": ["Todoist and Microsoft To Do are the most popular free to-do apps, with due dates, reminders and "
                 "lists that sync between phone and computer. TickTick adds a calendar view, Things 3 is a "
                 "favorite on Apple devices, and Trello or Notion suit bigger projects with boards. If you just "
                 "want simple reminders, Apple Reminders and Google Tasks are already on your phone."]},
    {"id": "technology.howto.linux",
     "any": ["linux", "ubuntu", "linux mint", "fedora"],
     "not": ["server", "servers", "career", "job"],
     "answers": ["Linux is free and easier than its reputation: Linux Mint and Ubuntu look and work a lot like "
                 "Windows, run well on older computers, and come with a web browser, an office suite and an app "
                 "store. The catch is software: Microsoft Office, Adobe apps and some games don't run on it, so "
                 "check the programs you rely on first. You can try it from a USB stick without installing "
                 "anything."]},
]
