"""Kinds of things in computing: computers and their parts, app stores, software, networks, internet
connections, storage, memory, cables, input and output devices, cyber attacks, AI, websites and
robots. Gadgets people buy (laptops, TVs, cameras) are the devices module's; see docs/technology.md."""

_GAMES = ["game", "games", "gaming", "gamer*"]

LISTS = [
    {"id": "tech.computer_types",
     "any": ["type* of computer*", "kind* of computer*", "sort* of computer*", "categor* of computer*",
             "classification* of computer*", "classes of computer*", "computer type*", "different computers",
             "examples of computer*"],
     "not": _GAMES + ["science", "virus*", "program*", "language*", "part*", "component*", "skill*", "job*",
                      "career*", "desk*", "chair*", "memory", "network*", "mouse", "mice", "cable*"],
     "answers": ["The everyday types are desktops (a tower or all-in-one that stays on a desk), laptops "
                 "(portable, with the screen, keyboard and battery built in), tablets like the iPad (touchscreen "
                 "only) and smartphones, which are pocket computers. Behind the scenes there are servers that run "
                 "websites, mainframes for banks, supercomputers for science, and tiny embedded computers inside "
                 "cars and appliances."]},
    {"id": "tech.computer_parts",
     "any": ["computer part*", "part* of a computer", "part* of the computer", "part* of computer*",
             "computer component*", "component* of a computer", "component* of computer*", "pc part*",
             "pc component*", "part* of a pc", "computer hardware", "hardware component*", "part* of a laptop",
             "laptop part*", "inside a computer", "inside of a computer"],
     "answers": ["The main parts of a computer are the CPU (processor), which does the thinking; RAM, the "
                 "short-term working memory; storage (an SSD or hard drive) that keeps your files; the "
                 "motherboard that connects everything; the power supply; and often a graphics card (GPU) for "
                 "games and video. Outside, you add a monitor, keyboard and mouse."]},
    {"id": "tech.app_stores",
     "any": ["app store*", "app marketplace*", "app shop*", "places to download apps", "places to get apps",
             "where to download apps", "where to get apps", "stores for apps", "app download site*"],
     "answers": ["The two main app stores are Apple's App Store for iPhone and iPad and the Google Play Store for "
                 "Android phones and tablets. Others include the Microsoft Store for Windows PCs, the Mac App "
                 "Store, Samsung's Galaxy Store, the Amazon Appstore for Fire tablets and Steam for PC games. "
                 "Sticking to the official store for your device is the safest way to avoid malware."]},
    {"id": "tech.software_types",
     "any": ["type* of software", "kind* of software", "software type*", "categor* of software",
             "software categor*", "examples of software", "classes of software", "forms of software",
             "type* of computer program*", "kind* of computer program*"],
     "not": ["music", "editing", "antivirus", "accounting", "design", "engineer*", "developer*", "career*", "job*"],
     "answers": ["Software comes in two main types: system software, which runs the device itself, like Windows, "
                 "macOS, Android and device drivers, and application software, the programs you use for tasks, "
                 "like Microsoft Word, Chrome, Photoshop, Spotify and games. Utilities such as antivirus and "
                 "backup tools, and programming tools for writing code, are often counted as their own groups."]},
    {"id": "tech.network_types",
     "any": ["type* of network*", "kind* of network*", "network type*", "computer network*",
             "type* of computer network*", "type* of networking", "lan and wan", "wan and lan"],
     "not": ["social", "tv", "television", "event*", "business networking", "professional*", "career*",
             "neural", "mobile network*", "phone network*", "carrier*"],
     "answers": ["The main types of computer networks are a LAN (local area network) linking devices in one home, "
                 "school or office, often wirelessly as a WLAN over Wi-Fi; a WAN (wide area network) connecting "
                 "sites across cities or countries, with the internet as the biggest; a PAN for your own gadgets "
                 "over Bluetooth; and a MAN covering a city. A VPN makes a private, encrypted link over a public "
                 "network."]},
    {"id": "tech.internet_connections",
     "any": ["type* of internet*", "kind* of internet*", "internet connection*", "internet option*",
             "type* of broadband", "kind* of broadband", "broadband option*", "internet type*",
             "way* to get internet", "home internet option*", "internet access option*"],
     "not": ["provider*", "isp*", "slow*", "speed test*", "drop*", "keeps", "trouble", "problem*", "issue*",
             "fix*", "safe*", "security", "privacy"],
     "answers": ["The main types of home internet are fiber (the fastest and most reliable, often 1 Gbps or more, "
                 "with equally fast uploads), cable through the TV coax line (fast and widely available), DSL "
                 "over phone lines (slower and older), 5G or 4G home internet from mobile networks, and satellite "
                 "such as Starlink for rural areas. If fiber reaches your street, it's usually the best choice."]},
    {"id": "tech.storage_devices",
     "any": ["storage device*", "type* of storage", "kind* of storage", "storage medi*", "data storage",
             "computer storage", "storage type*", "type* of hard drive*", "kind* of hard drive*",
             "type* of drive*", "kind* of drive*", "way* to store data", "way* to store files",
             "type* of computer storage", "storage hardware"],
     "not": ["food", "kitchen", "closet*", "garage", "clothes", "unit*", "furniture", "shel*", "bin*",
             "container*", "toy*", "room", "house", "home", "solution*", "idea*", "basket*", "box*", "shed*",
             "fridge", "freezer", "pantry", "car*", "driving", "driver*", "drive way", "test drive*", "road trip*",
             "golf", "wine", "battery", "batteries", "energy"],
     "answers": ["The main storage devices are hard disk drives (HDDs, cheap and roomy but slower), solid-state "
                 "drives (SSDs, much faster and standard in new laptops), USB flash drives, SD and microSD memory "
                 "cards for cameras and phones, external drives for backups, and optical discs like DVDs and "
                 "Blu-rays. Cloud storage such as Google Drive or iCloud keeps files online instead."]},
    {"id": "tech.memory_types",
     "any": ["computer memory", "type* of computer memory", "kind* of computer memory", "type* of ram",
             "kind* of ram", "ram and rom", "rom and ram", "memory in a computer", "memory in computers"],
     "answers": ["Computers use two main types of memory: RAM (random access memory), the fast, temporary "
                 "working memory that holds your open apps and files and is wiped when the power goes off, and "
                 "ROM (read-only memory), which permanently stores startup instructions like the BIOS. There's "
                 "also tiny, ultra-fast cache memory inside the processor, while files live long-term on an SSD "
                 "or hard drive."]},
    {"id": "tech.input_devices",
     "any": ["input device*", "input hardware", "example* of input*"],
     "not": ["output*"],
     "answers": ["Common input devices are the keyboard and mouse, touchpads and touchscreens, microphones, webcams "
                 "and scanners, plus game controllers, joysticks, styluses and barcode readers. They all send "
                 "information into the computer, while output devices like monitors, printers and speakers "
                 "bring it back out to you."]},
    {"id": "tech.output_devices",
     "any": ["output device*", "output hardware", "example* of output*"],
     "not": ["input*"],
     "answers": ["Common output devices are monitors and screens, printers, speakers and headphones, and "
                 "projectors, plus 3D printers and braille displays. They take information from the computer and "
                 "turn it into something you can see, hear or hold, the opposite of input devices like a "
                 "keyboard, mouse or microphone."]},
    {"id": "tech.input_output_devices",
     "any": ["input and output device*", "input output device*", "output and input device*", "i o device*",
             "input and output*", "peripheral*", "computer peripheral*"],
     "answers": ["Input devices send information into a computer: the keyboard, mouse, touchscreen, microphone, "
                 "webcam and scanner. Output devices bring results back out to you: the monitor, printer, "
                 "speakers, headphones and projector. Some, like touchscreens and headsets with a mic, do both."]},
    {"id": "tech.cables",
     "any": ["usb cable*", "type* of usb", "kind* of usb", "usb type*", "charging cable*", "charger cable*",
             "type* of charger*", "kind* of charger*", "phone charger*", "type* of cable*", "kind* of cable*",
             "computer cable*", "cable type*", "usb port*", "type* of port*", "kind* of port*", "connector*",
             "type* of plug*", "charging port*"],
     "not": ["car", "cars", "ev", "evs", "electric car*", "electric vehicle*", "tesla", "tv provider*",
             "cable tv", "cable company", "cable provider*", "knit*", "sweater*", "gym", "machine*", "exercise*",
             "workout*", "travel adapter*", "outlet*", "socket*", "country", "countries", "europe*", "abroad",
             "electrical plug*", "power plug*", "wall plug*", "trip", "suspension", "bridge*"],
     "answers": ["The main cables are USB-C (the small reversible plug now used by most phones, including iPhone 15 "
                 "and later, laptops and tablets), USB-A (the classic flat rectangle on chargers and older "
                 "computers), Micro-USB on older Android phones and gadgets, and Apple's Lightning on older "
                 "iPhones. For video, HDMI connects TVs and monitors, and Ethernet cables give the fastest wired "
                 "internet."]},
    {"id": "tech.cyber_attacks",
     "any": ["cyber attack*", "cyberattack*", "type* of hack*", "kind* of hack*", "cyber threat*",
             "online threat*", "security threat*", "cybersecurity threat*", "cyber security threat*",
             "type* of cybercrime*", "cybercrime*", "cyber crime*", "internet threat*", "type* of attack* online",
             "hacking technique*", "hacker technique*", "way* hackers"],
     "not": ["life hack*", "hacks for", "kitchen", "cleaning", "heart attack*", "panic attack*", "shark*"],
     "answers": ["The most common cyber attacks are phishing (fake emails, texts or sites that trick you into "
                 "giving up passwords), malware such as viruses, spyware and ransomware that locks your files for "
                 "a payment, password attacks that reuse leaked logins, DDoS attacks that flood a website with "
                 "traffic, and snooping on unsecured Wi-Fi. Unique passwords and two-factor authentication block "
                 "most of them."]},
    {"id": "tech.ai_types",
     "any": ["type* of ai", "kind* of ai", "type* of artificial intelligence", "kind* of artificial intelligence",
             "ai type*", "branch* of ai", "branch* of artificial intelligence", "field* of ai",
             "categor* of ai", "forms of ai", "forms of artificial intelligence"],
     "answers": ["AI is usually split by ability into narrow AI, which does one job such as recognizing faces, "
                 "recommending videos or answering questions (all of today's AI), and general AI, a still "
                 "hypothetical system that could learn anything a person can. The main branches are machine "
                 "learning, deep learning, natural language processing behind chatbots like ChatGPT, computer "
                 "vision, generative AI and robotics."]},
    {"id": "tech.ai_examples",
     "any": ["example* of ai", "example* of artificial intelligence", "ai in everyday life",
             "ai in daily life", "ai in our daily lives", "ai in our lives", "everyday ai", "uses of ai",
             "use* of artificial intelligence", "ai we use", "ai around us", "artificial intelligence in everyday life",
             "artificial intelligence in daily life", "way* ai is used", "way* we use ai"],
     "not": ["job*", "work", "career*", "health*", "medic*", "doctor*", "hospital*", "school*", "education",
             "teach*", "class*", "farm*", "agricultur*", "bank*", "financ*", "business*", "art", "music"],
     "answers": ["You use AI every day: voice assistants like Siri and Alexa, face unlock on your phone, the "
                 "recommendations on Netflix, YouTube and Spotify, spam filters and autocorrect, Google Maps "
                 "predicting traffic, fraud alerts from your bank, translation apps, and chatbots like ChatGPT "
                 "that write and answer questions."]},
    {"id": "tech.website_types",
     "any": ["type* of website*", "kind* of website*", "website type*", "type* of web site*", "kind* of web site*",
             "categor* of website*", "different websites"],
     "not": ["learn*", "study*", "music", "travel*", "kids", "shopping", "recipe*", "job*", "news"],
     "answers": ["Common types of websites are online stores like Amazon, blogs and personal sites, news and "
                 "magazine sites, business and portfolio sites that show off a company or someone's work, social "
                 "media and forums like Reddit, wikis and learning sites like Wikipedia or Khan Academy, and web "
                 "apps such as Gmail or Google Docs that work like programs in your browser."]},
    {"id": "tech.robot_types",
     "any": ["robot", "robots", "type* of robot*", "kind* of robot*", "robot type*", "type* of robotic*",
             "kind* of robotic*"],
     "not": ["toy*", "kit*", "lego", "vacuum*", "mower*", "movie*", "film*", "cartoon*", "show*", "book*",
             "game", "games", "dance", "costume*", "name*", "kids", "child*", "build*", "make", "making"],
     "answers": ["Common types of robots are industrial robot arms that weld and assemble cars, collaborative "
                 "robots (cobots) that work beside people, service robots like Roomba vacuums and delivery bots, "
                 "medical robots such as the da Vinci surgical system, exploration robots like NASA's Mars rovers, "
                 "humanoid robots like Boston Dynamics' Atlas, and drones."]},
    {"id": "tech.mouse_types",
     "any": ["computer mouse", "computer mice", "type* of mouse", "type* of mice", "kind* of mouse",
             "kind* of mice", "mouse type*"],
     "also": [["computer*", "laptop*", "pc", "pcs", "wireless", "gaming", "ergonomic", "bluetooth", "usb", "optical",
               "trackball*", "keyboard*", "desk", "office"]],
     "not": ["rodent*", "pest*", "trap*", "pet*", "field mouse", "house*", "cat", "cats", "infestation",
             "droppings", "baby", "babies", "wild", "garden", "live", "living"],
     "answers": ["The main kinds of computer mice are standard optical or laser mice, wireless mice that connect "
                 "by Bluetooth or a small USB receiver, ergonomic and vertical mice that ease wrist strain, "
                 "trackball mice you roll with a thumb, gaming mice with extra buttons and adjustable DPI, and "
                 "compact travel mice. Laptops also have a built-in touchpad."]},
]
