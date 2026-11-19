"""More everyday asks on Technology labels that fell back or went off-topic on main (task #860,
round 3): computer history (floppy disks, when homes got computers, the word "bug", Moore's law,
the first mouse, why early computers were huge), signs of remote access, editing a PDF, photo
slideshows, sites that break in Safari, changing the default browser, home automation (routines,
lights on arrival or a schedule, a coffee maker on a smart plug, renter-friendly gear, mixing
brands), smart-home privacy (TVs that track viewing, police and speaker recordings, robot vacuum
maps), news doomscrolling, notification anxiety, VR sickness and eye strain, factory exoskeletons
and fake meeting links. Plain definitions stay with the glossary; buying advice with devices."""

_VR = ["vr", "virtual reality", "vr headset*", "meta quest", "quest 2", "quest 3", "quest 3s", "oculus",
       "psvr", "psvr2", "playstation vr", "vision pro", "vr goggles"]
_SMART = ["smart home", "smart device*", "smart plug*", "smart bulb*", "smart light*", "smart switch*",
          "smart lock*", "smart thermostat*", "smart camera*", "smart speaker*", "alexa", "echo", "google home",
          "google nest", "nest", "homekit", "apple home", "smartthings", "home assistant"]

ENTRIES = [
    # Computers / Computer history
    {"id": "technology.labels.floppy_disk",
     "any": ["floppy disk*", "floppy disc*", "floppies", "diskette*", "floppy drive*"],
     "answers": ["Not much by today's standards: the common 3.5-inch floppy of the late 1980s and 1990s held "
                 "1.44 MB, about 700 pages of plain text but less than one phone photo today. Older 5.25-inch "
                 "floppies held 360 KB to 1.2 MB, and IBM's first 8-inch disk in 1971 about 80 KB. A cheap 64 GB "
                 "USB stick holds as much as 44,000 of them, which is why the save icon is still a floppy."],
     "ask": ""},
    {"id": "technology.labels.home_computers",
     "any": ["home computer*", "computers at home", "computer at home", "computers in homes", "computer in homes",
             "computer in their home*", "computers in their home*", "apple ii", "apple 2", "commodore 64",
             "commodore pet", "trs 80"],
     "also": [["when did", "when were", "when was", "history", "invented", "became common", "become common",
               "became popular", "become popular", "big deal", "1970s", "1980s", "70s", "80s", "back then",
               "years ago", "start having", "started having", "start owning", "start buying", "started buying",
               "start to have", "regular people", "ordinary people", "normal people", "everyday people",
               "families", "popular", "famous", "important"]],
     "not": ["work from home", "working from home", "slow", "virus", "wifi", "wi fi", "set up", "setup",
             "eye strain", "buy a", "should i buy", "recommend"],
     "answers": ["Computers moved into homes in 1977, when the Apple II, Commodore PET and Tandy TRS-80 went on "
                 "sale ready to plug in, for about $600 to $1,300. The Apple II's color graphics and the VisiCalc "
                 "spreadsheet made it a hit, and the cheaper Commodore 64 (1982) became the best-selling computer "
                 "model ever. Even so, only about 15% of US homes had a computer by 1989, and half by 2000."],
     "ask": ""},
    {"id": "technology.labels.computer_bug_word",
     "any": ["computer bug*", "software bug*", "program bug*", "debugging", "debug", "bug in the computer",
             "bug in a computer", "bugs in software", "bug in software", "called a bug", "called bugs",
             "call it a bug", "call them bugs", "glitch a bug", "glitches bugs", "first bug", "bug", "bugs"],
     "also": [["where does", "where did", "origin", "come from", "came from", "why do we call", "why do they call",
               "why do people call", "why do programmers call", "why is it called", "why are they called",
               "why are", "why is", "why do", "term", "word", "named", "moth", "history", "first", "call",
               "called"],
              ["computer*", "code", "coding", "software", "program", "programs", "programmer*", "programming",
               "glitch*", "error*", "mistake*", "debug*", "tech", "app", "apps", "machine*"]],
     "not": ["bed bug*", "stomach bug", "garden", "plants", "insect bite*", "spray", "flu"],
     "answers": ["The famous story is from 1947: operators of the Harvard Mark II computer found a moth stuck in "
                 "one of its relays and taped it into the logbook as the \"first actual case of bug being found.\" "
                 "Grace Hopper, who worked on that machine, loved telling it. Engineers had called glitches bugs "
                 "long before, though, and Thomas Edison used the word in the 1870s; \"debugging\" grew from there."],
     "ask": ""},
    {"id": "technology.labels.moores_law",
     "any": ["moore's law", "moores law", "moore law"],
     "answers": ["Moore's law is Intel co-founder Gordon Moore's 1965 prediction that the number of transistors "
                 "on a computer chip would keep doubling, a pace he set at about every two years in 1975. It held "
                 "for roughly 50 years, which is why computers and phones kept getting faster, smaller and "
                 "cheaper. It has slowed since the 2010s as transistors near the size of a few atoms, so chips "
                 "now improve more through new designs and stacking."],
     "ask": ""},
    {"id": "technology.labels.first_mouse",
     "any": ["computer mouse", "the mouse", "a mouse", "mouse", "mice"],
     "also": [["invent*", "first", "when did", "who made", "who created", "history", "start using",
               "started using", "come out", "came out", "original"],
              ["computer*", "pc", "pcs", "mac", "macintosh", "click*", "cursor", "keyboard", "point and click"]],
     "not": ["trap*", "pest*", "rodent*", "pet mouse", "pet mice", "cat", "cats", "snake*", "dropping*", "mickey",
             "squeak*", "cheese", "field mouse", "house mouse", "deer mouse", "gaming mouse", "wireless mouse",
             "mouse pad", "best mouse", "buy", "stopped working", "not working", "broken", "double click*"],
     "answers": ["Douglas Engelbart invented the computer mouse in the 1960s, a wooden box with two metal wheels, "
                 "and showed it off in his famous 1968 \"Mother of All Demos.\" Xerox's Alto used one in 1973, but "
                 "it reached homes with the Apple Macintosh in 1984, which made pointing and clicking normal. "
                 "Before that, most home computers were run from the keyboard alone."],
     "ask": ""},
    {"id": "technology.labels.early_computers_huge",
     "any": ["first computers", "early computers", "first computer", "eniac", "computers used to be",
             "old computers were", "computers were so", "computers so big", "computers so huge",
             "computers so large", "room sized computer*", "computers the size of a room"],
     "also": [["huge", "big", "so big", "large", "size of a room", "whole room", "entire room", "room sized",
               "massive", "giant", "enormous", "take up", "took up", "weigh", "weighed", "heavy", "bulky",
               "smaller", "shrink", "shrank"]],
     "not": ["buy", "buying", "monitor", "kid", "kids", "son", "daughter", "child", "recommend", "budget",
             "laptop", "laptops", "gaming", "recycle*", "donate", "sell", "wipe"],
     "answers": ["Early computers filled whole rooms because they ran on vacuum tubes, glass switches about the "
                 "size of a light bulb: ENIAC (1945) used about 17,500 of them, weighed 30 tons and took up 1,800 "
                 "square feet. The transistor (1947) and then the microchip (1958) shrank those switches until "
                 "billions fit on a chip the size of a fingernail, which is why a phone today is millions of times "
                 "faster than ENIAC."],
     "ask": ""},
    # Computers / Computer security
    {"id": "technology.labels.remote_access_signs",
     "any": ["remote access", "remotely access*", "remote into", "remoted into", "controlling my computer",
             "controlling my laptop", "control my computer", "control my laptop", "mouse moving by itself",
             "mouse moves by itself", "mouse moving on its own", "mouse moves on its own", "cursor moving by itself",
             "cursor moves by itself", "cursor moving on its own", "cursor moves on its own",
             "someone is in my computer", "hacked into my computer", "hacked into my laptop", "anydesk",
             "teamviewer"],
     "also": [["how", "tell", "know", "sign*", "check", "someone", "somebody", "hacker*", "scam*", "stranger",
               "what do i do", "what should i do", "help", "worried"]],
     "not": ["set up", "setting up", "from my phone", "from work", "from another", "access my", "connect to my",
             "my work computer from", "for my parents", "help my mom", "help my dad"],
     "answers": ["Warning signs are the mouse moving or programs opening on their own, settings or passwords "
                 "changing, the webcam light coming on, or remote tools like AnyDesk or TeamViewer that you didn't "
                 "install. If you see that, disconnect from the internet, uninstall any remote app you don't "
                 "recognize and run a full scan with Microsoft Defender or Malwarebytes. Then change your email and "
                 "bank passwords from another device and turn on two-factor login."],
     "ask": ""},
    # Computers / Software applications
    {"id": "technology.labels.edit_pdf",
     "any": ["pdf", "pdfs"],
     "also": [["edit", "edited", "editing", "editable", "type on", "type in", "type into", "fill out", "fill in",
               "sign", "signature", "add text", "change the text", "change text", "make changes", "change it"]],
     "not": ["to pdf", "into a pdf", "into pdf", "as a pdf", "as pdf", "save as", "export*", "print to",
             "make a pdf", "create a pdf", "scan*"],
     "answers": ["For quick changes, open the PDF in Microsoft Word (File > Open turns it into an editable "
                 "document) or Google Docs, or use a free online editor like Smallpdf, iLovePDF or Sejda. To fill in "
                 "a form or add a signature, the free Adobe Acrobat Reader or a Mac's Preview app is enough, while "
                 "full text and image edits need paid Adobe Acrobat. If it asks for a password, the file is locked "
                 "and you'll need the sender's permission."],
     "ask": ""},
    {"id": "technology.labels.photo_slideshow",
     "any": ["slideshow", "slideshows", "slide show", "slide shows", "photo montage", "photo video",
             "video of photos", "video from photos", "video out of photos", "video with photos", "photo slideshow*",
             "picture slideshow*", "make a slideshow", "slideshow app*", "slideshow maker*", "slideshow program*",
             "make a photo slideshow", "create a photo slideshow", "create a slideshow", "put together a slideshow"],
     "also": [["make", "making", "create", "creating", "put together", "app", "apps", "program", "software",
               "free", "tool", "tools", "easiest", "how do i", "how can i"]],
     "not": ["powerpoint", "presentation*", "for class", "school project", "for work", "lecture"],
     "answers": ["Canva is the easiest free option: pick a slideshow template, drop in your photos and add a song "
                 "from its library. On an iPhone or Mac, iMovie or the Photos app's Memories make one in minutes, "
                 "and on Windows, Clipchamp comes free. Show each photo for about 4 seconds, so 60 photos make a "
                 "4-minute show, and pick one song that suits the mood."],
     "ask": ""},
    # Internet / Web browsers
    {"id": "technology.labels.site_breaks_in_browser",
     "any": ["safari", "different browser*", "another browser", "other browser*", "fine in chrome",
             "fine in firefox", "fine in edge", "works in chrome", "work in chrome", "works in firefox",
             "work in firefox"],
     "also": [["broken", "look wrong", "looks wrong", "look weird", "looks weird", "not loading", "will not load",
               "does not load", "not working", "does not work", "will not work", "messed up", "glitch*",
               "display*", "layout", "look different", "looks different", "fine in", "works in"],
              ["site", "sites", "website*", "page", "pages", "web page*", "webpage*"]],
     "not": ["safari park", "safari trip", "on safari", "a safari", "african safari", "kenya", "tanzania",
             "lion*", "animal*", "game drive*", "jeep", "serengeti"],
     "answers": ["Many sites are built and tested mostly in Chrome, whose engine (Blink) handles some code "
                 "differently from Safari's WebKit, so a layout or button can break in one and not the other. "
                 "Update Safari first, then turn off content blockers for that site and clear its website data "
                 "(Settings > Privacy > Manage Website Data). If it still breaks, use Chrome or Firefox for that "
                 "site; the bug is on the website's side, not yours."],
     "ask": ""},
    {"id": "technology.labels.default_browser",
     "any": ["default browser", "default web browser", "default internet browser", "set chrome as default",
             "set chrome as my default", "make chrome my default", "make chrome the default", "make chrome default",
             "set firefox as default", "set firefox as my default", "make firefox my default",
             "make firefox the default", "make firefox default", "keeps opening in edge", "keep opening in edge",
             "always opens edge", "links open in edge"],
     "not": ["best", "which", "should i use", "recommend", "safest", "fastest"],
     "answers": ["On Windows 11, open Settings > Apps > Default apps, pick your browser (say Chrome or Firefox) "
                 "and click Set default at the top. On a Mac, go to System Settings > Desktop & Dock > Default web "
                 "browser, and on an iPhone, open Settings, find the browser's app and choose Default Browser App. "
                 "Most browsers also offer a Make default button the first time you open them."],
     "ask": ""},
    # Smart home devices / Home automation
    {"id": "technology.labels.smart_routines",
     "any": ["routine", "routines", "automation", "automations"],
     "also": [_SMART],
     "not": ["skin care", "skincare", "workout routine", "exercise routine", "gym routine", "morning routine for",
             "marketing automation", "email automation", "excel", "spreadsheet*", "factory", "jobs"],
     "answers": ["A routine is a list of actions your smart home runs from one trigger: a phrase (\"Alexa, good "
                 "night\"), a time, sunrise or sunset, a sensor, or your phone arriving home. In the Alexa app, tap "
                 "More > Routines > +, choose When this happens, then add actions like turning on lights, reading "
                 "the weather or setting the thermostat. Google Home calls them Automations, and Apple Home has an "
                 "Automation tab."],
     "ask": ""},
    {"id": "technology.labels.lights_on_arrival",
     "any": ["turn on automatically", "turn off automatically", "come on automatically", "go off automatically",
             "switch on automatically", "turn themselves on", "turn on by themselves", "when i get home",
             "when i come home", "when i arrive home", "when i leave the house", "when i leave home",
             "when we get home", "at sunset", "on a schedule", "on a timer", "set a schedule", "geofenc*"],
     "also": [["light", "lights", "lamp", "lamps", "bulb", "bulbs", "smart plug*", "plugs", "thermostat",
               "heating", "air conditioning", "smart"]],
     "not": ["car", "cars", "headlight*", "truck", "dog", "dogs", "cat", "cats", "puppy", "kid", "kids",
             "christmas", "solar", "street light*", "streetlight*", "feeder", "sprinkler*", "baby"],
     "answers": ["Set it up as an automation in your smart home app: Alexa, Google Home and Apple Home can switch "
                 "lights, plugs or the thermostat at a set time, at sunset, or when your phone arrives home (that "
                 "needs location access on the phone). Smart bulbs, or a smart plug for a lamp, do the job without "
                 "rewiring, and for arrivals a motion sensor or smart lock trigger is more reliable than phone "
                 "location."],
     "ask": ""},
    {"id": "technology.labels.coffee_smart_plug",
     "any": ["coffee maker*", "coffee machine*", "coffeemaker*", "coffee pot*", "drip coffee"],
     "also": [["smart plug*", "smart outlet*", "wifi plug*", "wi fi plug*", "smart socket*", "alexa",
               "google home", "automatically", "automate", "on a schedule", "on a timer"]],
     "answers": ["Yes, as long as the coffee maker has a simple on/off switch: leave it switched on, load water "
                 "and grounds the night before, and set a morning schedule in the plug's app or in Alexa or Google "
                 "Home. Machines with digital buttons go back to off after a power cut, so a plug can't start them. "
                 "Skip smart plugs for space heaters or anything above the plug's rating, usually 15 amps."],
     "ask": ""},
    {"id": "technology.labels.renter_smart_home",
     "any": ["rent", "renting", "renter*", "rental", "apartment", "landlord", "lease", "dorm"],
     "also": [_SMART + ["smart doorbell*", "video doorbell*", "ring doorbell", "home automation",
                        "security camera*", "smart stuff", "smart tech", "smart gadget*"],
              ["drill*", "holes", "install", "without", "allowed", "renter friendly", "what can i", "options",
               "ideas", "take with me", "move out", "moving out"]],
     "not": ["rent a car", "car rental", "rental car"],
     "answers": ["Lots works without drilling: smart bulbs and plugs, a battery video doorbell (Ring or Blink) "
                 "that mounts with adhesive or over your peephole, a smart lock like August or SwitchBot that fits "
                 "over your existing deadbolt on the inside, stick-on door sensors and plug-in cameras. Keep the "
                 "original bulbs and parts to swap back when you move out, and ask your landlord before replacing "
                 "a thermostat or lock."],
     "ask": ""},
    {"id": "technology.labels.mixed_brands",
     "any": ["different brands", "different companies", "multiple brands", "mix of brands", "mixed brands",
             "one app", "single app", "one place", "control everything", "control them all", "control all of them",
             "work together", "talk to each other"],
     "also": [_SMART],
     "answers": ["Usually, yes: add every device to one assistant app, Amazon Alexa, Google Home or Apple Home, by "
                 "linking each brand's account (in Alexa: Devices > + > Add Device, or enable the brand's skill). "
                 "Gear with the Matter logo works with all three, and for a big mixed setup a SmartThings or Home "
                 "Assistant hub ties together brands that don't talk to each other. Then group devices by room and "
                 "run one routine for all of them."],
     "ask": ""},
    # Smart home devices / Smart home privacy
    {"id": "technology.labels.smart_tv_tracking",
     "any": ["smart tv*", "smart television*", "my tv", "tvs", "samsung tv*", "lg tv*", "vizio", "roku tv*"],
     "also": [["track what i watch", "tracks what i watch", "tracking what i watch", "know what i watch",
               "knows what i watch", "spy on", "spying on", "spy", "track me", "tracking me", "tracks me",
               "collect data", "collects data", "collecting data", "collect my data", "sell my data",
               "sells my data", "selling my data", "my data", "viewing data", "viewing history", "privacy",
               "acr", "automatic content recognition", "listening to me", "watching me", "track", "tracking"]],
     "not": ["data plan", "how much data", "gb", "gigabyte*", "mount*", "wall", "remote control"],
     "answers": ["Most do: a feature called ACR (automatic content recognition) identifies what's on screen, even "
                 "from cable or a game console, and the data is used for ads. You can switch it off in settings: "
                 "Viewing Information Services on Samsung, Live Plus on LG, Viewing Data on Vizio and Smart TV "
                 "Experience on Roku TVs, and decline the ad-tracking options. Using a streaming stick on a TV that "
                 "stays offline avoids most of it."],
     "ask": ""},
    {"id": "technology.labels.police_recordings",
     "any": ["police", "law enforcement", "government", "fbi", "court", "warrant", "subpoena", "detective*"],
     "also": [["alexa", "echo", "google home", "google nest", "nest", "ring doorbell", "ring camera*",
               "ring footage", "doorbell camera*", "smart speaker*", "smart camera*", "voice recording*",
               "recordings", "footage"]],
     "not": ["call the police", "called the police", "report*", "stolen", "package*", "neighbor*"],
     "answers": ["Usually only with legal paperwork: Amazon and Google say they hand over voice recordings or "
                 "camera footage for a valid warrant or court order, apart from emergencies, and US courts have "
                 "ordered Echo recordings in a few murder cases. Since a speaker only saves what follows the wake "
                 "word, you can limit it further: delete your history in the Alexa or Google Home app, or set it "
                 "not to save recordings at all."],
     "ask": ""},
    {"id": "technology.labels.robot_vacuum_privacy",
     "any": ["robot vacuum*", "roomba*", "robot vac*", "robovac*", "robot mop*", "robotic vacuum*"],
     "also": [["privacy", "private", "spy", "spying", "share my", "shares my", "sharing my", "sell my", "sells",
               "selling", "data", "hack*", "photos of", "pictures of", "cloud", "map my house", "map my home",
               "maps my house", "maps my home", "map of my house", "map of my home", "floor plan", "share it",
               "share them"]],
     "not": ["best", "which", "recommend", "worth", "carpet*", "hardwood", "pet hair", "stairs", "battery"],
     "answers": ["Many do map your home: lidar or camera models build a floor plan so they can clean room by "
                 "room, and the map syncs to the maker's cloud for the app. The big brands say they don't sell "
                 "maps, but camera models have leaked images before, as Roomba test units did in 2022. For "
                 "privacy, pick a lidar model without a front camera, decline optional data sharing in the app, "
                 "and delete the maps before you sell it."],
     "ask": ""},
    # Social media / Social media and mental health
    {"id": "technology.labels.news_doomscrolling",
     "any": ["doomscroll*", "doom scroll*", "scrolling the news", "scroll the news", "scrolling news",
             "scrolling through the news", "scrolling through news", "news makes me anxious",
             "news is making me anxious", "news gives me anxiety", "news anxiety", "bad news all day"],
     "answers": ["It can be: studies link long news-scrolling sessions to more anxiety, low mood and worse sleep, "
                 "because feeds keep serving the most alarming stories. Pick a set time for news, say 15 minutes "
                 "after breakfast, read one trusted site or a daily newsletter instead of an endless feed, and keep "
                 "your phone out of the bedroom. When you catch yourself scrolling, ask whether there's anything "
                 "you can actually do about it today."],
     "ask": ""},
    {"id": "technology.labels.notification_anxiety",
     "any": ["notifications", "notification", "check my phone", "checking my phone", "phantom vibration*",
             "without my phone", "away from my phone", "check my notifications", "checking my notifications",
             "check notifications", "checking notifications", "miss a notification", "missing notifications"],
     "also": [["anxious", "anxiety", "nervous", "stress", "stressed", "uneasy", "panic*", "restless",
               "can not stop", "compuls*", "addicted", "urge", "on edge"]],
     "not": ["boss", "slack", "work email*", "shopping app*", "test", "exam", "interview", "date", "doctor",
             "results"],
     "answers": ["That pull is very common: apps are built to reward checking, so your brain starts expecting a "
                 "ping and feels uneasy without one. Turn off notifications for everything except calls and "
                 "messages from real people, check social apps at set times instead of on every buzz, and leave "
                 "your phone in another room for an hour a day. Most people find the urge fades within a week or "
                 "two."],
     "ask": ""},
    # Wearable tech / Wearable displays
    {"id": "technology.labels.vr_motion_sickness",
     "any": ["motion sick*", "nause*", "queasy", "dizzy", "dizziness", "makes me sick", "make me sick",
             "feel sick", "feeling sick", "get sick", "throw up", "sick"],
     "also": [_VR],
     "answers": ["Start with short sessions of 10 to 15 minutes and stop at the first hint of queasiness, since "
                 "pushing through makes it worse. Choose seated, slower games, switch movement to teleport instead "
                 "of smooth walking, turn on comfort options like vignette and snap turning, and set the lens "
                 "spacing (IPD) to your eyes. A fan blowing on you helps, and most people build tolerance over a "
                 "week or two."],
     "ask": ""},
    {"id": "technology.labels.vr_eyes",
     "any": ["eye", "eyes", "eyesight", "headache*", "eye strain", "hurt your eyes", "hurt my eyes",
             "hurts my eyes", "bad for your eyes", "bad for my eyes", "bad for eyes", "damage your eyes",
             "damage my eyes", "eye damage", "safe for your eyes", "safe for my eyes", "strain my eyes",
             "strain your eyes"],
     "also": [_VR],
     "not": ["eye tracking", "eye track*", "worth", "buy", "glasses", "prescription"],
     "answers": ["Not permanently for most people, but VR can cause temporary eye strain, dryness and headaches, "
                 "because your eyes focus on screens an inch or two away while judging depth as if things were far "
                 "off. Take a break every 20 to 30 minutes, set the lens spacing (IPD) correctly, blink often and "
                 "stop if your eyes ache. Children are more sensitive, which is why Meta sets a minimum age of 10 "
                 "and Sony 12."],
     "ask": ""},
    # Wearable tech / Wearable tech for specific industries
    {"id": "technology.labels.factory_exoskeleton",
     "any": ["exoskeleton*", "exosuit*", "exo suit*"],
     "also": [["factory", "factories", "warehouse*", "workers", "workplace", "at work", "industr*", "lift*",
               "construction", "job site*", "employee*", "assembly", "wear", "wearable*", "powered", "robotic"]],
     "not": ["insect*", "bug", "bugs", "crab*", "lobster*", "shrimp", "spider*", "beetle*", "animal*",
             "arthropod*", "molt*", "shell", "paralyz*", "spinal", "stroke", "walk again", "rehab*",
             "wheelchair"],
     "answers": ["In factories and warehouses, exoskeletons take strain off workers' backs, shoulders and arms "
                 "during repetitive lifting and overhead work. Passive vests like Ford's EksoVest use springs to "
                 "hold the arms up and have been on assembly lines since 2018, while powered suits like German "
                 "Bionic's Cray X help lift heavy boxes. They cut fatigue and strain injuries, but they don't "
                 "replace good lifting technique or breaks."],
     "ask": ""},
    # Video calls / Video call security
    {"id": "technology.labels.fake_meeting_link",
     "any": ["meeting link*", "zoom link*", "teams link*", "meet link*", "webex link*", "meeting invite*",
             "meeting invitation*", "zoom invite*", "teams invite*", "invite link*", "link to join", "join link*"],
     "also": [["safe", "scam*", "phish*", "fake", "legit", "legitimate", "real", "trust", "suspicious", "virus*",
               "malware", "hack*"]],
     "not": ["how do i share", "how do i send", "how do i create", "how do i make", "send a", "create a"],
     "answers": ["Only if you were expecting it: scammers send fake meeting invites whose links lead to a "
                 "lookalike login page that steals your password. Check that it's from someone you know and that "
                 "the link goes to zoom.us, teams.microsoft.com or meet.google.com, and if anything feels off, open "
                 "the app yourself and join from your calendar, or ask the sender by text. A real meeting never "
                 "needs you to download a strange file or re-enter your password."],
     "ask": ""},
]
