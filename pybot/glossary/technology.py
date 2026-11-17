"""Technology terms: the internet and the web, networking, devices and hardware, software,
security and privacy, AI, social media and online business."""

_TECH = ["computer", "computers", "storage", "data", "files", "file", "online", "internet", "icloud", "backup",
         "photos", "phone", "google", "drive", "dropbox", "computing", "server", "servers", "tech", "technology", "app"]

TERMS = [
    # internet and web
    {"term": "internet", "aka": ["the internet"],
     "def": "The internet is a worldwide network that links billions of computers, phones and other devices so they "
            "can share information. The web, email, video calls and streaming all run over it, sending data in small "
            "packets through cables, cell towers and satellites."},
    {"term": "world wide web", "aka": ["www", "the web"],
     "def": "The World Wide Web is the collection of websites and pages you reach through a browser, linked together "
            "by hyperlinks. Tim Berners-Lee invented it in 1989; it runs on the internet but isn't the same thing, "
            "since email and apps use the internet too."},
    {"term": "web browser", "aka": ["browser", "internet browser"],
     "def": "A web browser is an app for finding and viewing websites, like Google Chrome, Safari, Firefox or "
            "Microsoft Edge. You type an address or search in the bar at the top, and it fetches the page and "
            "displays it, with tabs so you can keep several sites open."},
    {"term": "website",
     "def": "A website is a collection of related web pages under one address, like wikipedia.org, that you open in a "
            "browser. Sites can be anything from a personal blog to an online store or a news service."},
    {"term": "search engine",
     "def": "A search engine is a website that finds information on the web for you, like Google, Bing or DuckDuckGo. "
            "It constantly scans and indexes billions of pages, then ranks the most relevant ones when you type in "
            "a search."},
    {"term": "url", "aka": ["web address", "uniform resource locator"],
     "def": "A URL (uniform resource locator) is the address of a page on the web, like https://www.example.com/news. "
            "It tells your browser which protocol to use (https), which website (the domain) and which page (the "
            "path)."},
    {"term": "domain name", "aka": ["domain"],
     "sense": ["website", "web", "internet", "dns", "url", "register", "host", "hosting", "com"],
     "def": "A domain name is the easy-to-remember name of a website, like google.com, that stands in for its numeric "
            "IP address. You rent one yearly from a registrar such as Namecheap or GoDaddy."},
    {"term": "http", "aka": ["hypertext transfer protocol"], "no_plural": True,
     "def": "HTTP (Hypertext Transfer Protocol) is the set of rules browsers and web servers use to request and send "
            "web pages, images and other data. HTTPS is the secure version: it encrypts that traffic, and it's what "
            "the padlock icon in your address bar means."},
    {"term": "https", "aka": ["hypertext transfer protocol secure"],
     "def": "HTTPS is the secure version of HTTP, the protocol that carries web pages to your browser. It encrypts the "
            "connection so others can't read or tamper with what you send, like passwords or card numbers; look for "
            "the padlock in the address bar."},
    {"term": "html", "aka": ["hypertext markup language"],
     "def": "HTML (HyperText Markup Language) is the code used to structure web pages, using tags like <h1> for "
            "headings, <p> for paragraphs and <a> for links. CSS styles the page and JavaScript makes it interactive."},
    {"term": "dns", "aka": ["domain name system"],
     "def": "DNS (Domain Name System) is the internet's phone book: it translates names like google.com into the "
            "numeric IP addresses computers use to find each other."},
    {"term": "ip address",
     "def": "An IP address is a unique number that identifies a device on a network or the internet, like "
            "192.168.1.10, so data knows where to go. Your router usually has one public address that all your home "
            "devices share."},
    {"term": "cookie", "aka": ["cookies", "browser cookie", "browser cookies"], "no_plural": True,
     "sense": ["website", "websites", "browser", "internet", "online", "web", "accept", "tracking", "privacy", "site"],
     "def": "A cookie is a small file a website saves in your browser to remember you, like keeping you logged in or "
            "holding items in your cart. Third-party cookies can also track you across sites for advertising, which "
            "is why sites ask you to accept them."},
    {"term": "cache", "sense": ["browser", "clear", "clearing", "website", "computer", "phone", "app", "memory",
                                "data", "files", "web"],
     "def": "A cache is a store of copies of data your device or browser keeps so things load faster next time, like "
            "images from websites you visit often. Clearing it frees up space and can fix pages that load wrongly."},
    {"term": "bandwidth",
     "def": "Bandwidth is how much data an internet connection can carry at once, usually measured in megabits per "
            "second (Mbps). More bandwidth means more people can stream, game and video call at the same time "
            "without slowdowns."},
    {"term": "broadband",
     "def": "Broadband is fast, always-on internet access, through cable, fiber-optic lines, DSL phone lines or "
            "satellite, as opposed to old dial-up. Fiber is usually the fastest, often 1 Gbps or more."},
    {"term": "fiber optic", "aka": ["fiber optics", "fibre optic", "fiber internet", "fibre broadband",
                                    "fiber optic internet"],
     "def": "Fiber-optic internet sends data as pulses of light through thin glass strands. It's the fastest and most "
            "reliable kind of home connection, often 1 Gbps or more, with equally fast uploads."},
    {"term": "wi fi", "aka": ["wifi", "wireless internet", "wireless network"],
     "def": "Wi-Fi is wireless technology that connects phones, laptops and other devices to the internet through a "
            "router using radio waves, without cables. Its range is usually tens of meters indoors, and walls and "
            "distance weaken the signal."},
    {"term": "router",
     "def": "A router is the box that creates your home network and connects all your devices to the internet, "
            "usually over Wi-Fi. It directs data between your modem and each phone, laptop or TV; putting it high up "
            "and central gives the best coverage."},
    {"term": "modem",
     "def": "A modem is the device that connects your home to your internet provider's line, cable, fiber or phone, "
            "and turns that signal into internet your router can share. Many providers now supply a single box that "
            "does both jobs."},
    {"term": "hotspot", "aka": ["mobile hotspot", "personal hotspot", "wifi hotspot"],
     "def": "A hotspot is a place or device that provides Wi-Fi internet access. A personal hotspot turns your phone "
            "into a mini router, sharing its mobile data with a laptop or tablet."},
    {"term": "bluetooth",
     "def": "Bluetooth is a short-range wireless technology that connects devices to each other, usually within about "
            "10 meters, like wireless earbuds to your phone or a keyboard to a tablet. It uses little power and needs "
            "no internet."},
    {"term": "5g",
     "def": "5G is the fifth generation of mobile network technology. It offers much faster speeds and lower delay "
            "than 4G, often hundreds of megabits per second, which helps with streaming, video calls and connecting "
            "lots of devices at once."},
    {"term": "vpn", "aka": ["virtual private network"],
     "def": "A VPN (virtual private network) encrypts your internet connection and routes it through a server "
            "elsewhere, hiding your activity from your Wi-Fi network and your real location from websites. It's "
            "useful on public Wi-Fi and for privacy, though it can slow your connection a little."},
    {"term": "cloud computing", "aka": ["the cloud", "cloud"], "sense": _TECH,
     "def": "The cloud means storing files and running software on remote servers over the internet instead of on your "
            "own device. Google Drive, iCloud and Dropbox keep your photos and documents online, so you can reach "
            "them from any device and they're safe if your phone breaks."},
    {"term": "cloud storage",
     "def": "Cloud storage keeps your files on a company's servers over the internet, like Google Drive, iCloud, "
            "OneDrive or Dropbox, so you can open them from any device and they survive if your device is lost. Most "
            "services give you 5 to 15 GB free."},
    {"term": "streaming",
     "def": "Streaming is watching or listening to video and audio over the internet as it plays, without downloading "
            "the whole file first. Netflix, YouTube and Spotify stream; HD video needs roughly 5 Mbps and 4K about "
            "25 Mbps."},
    {"term": "streaming service", "aka": ["streaming services", "streaming platform", "streaming platforms"],
     "no_plural": True,
     "def": "A streaming service is a subscription platform that lets you watch shows and movies or listen to music "
            "online, on demand, like Netflix, Disney+, Max and Spotify. You pay monthly, and most let you cancel "
            "anytime."},
    {"term": "podcast",
     "def": "A podcast is a series of audio (sometimes video) episodes you can stream or download, on almost any "
            "topic, from true crime to comedy to history. Apps like Spotify and Apple Podcasts let you subscribe so "
            "new episodes appear automatically."},
    {"term": "blog",
     "def": "A blog is a website or section of one where a person or group posts articles regularly, usually in an "
            "informal, personal style, with the newest posts first. People blog about cooking, travel, tech and "
            "almost everything else."},
    {"term": "vlog",
     "def": "A vlog is a video blog: a series of videos, often filmed casually, where someone shares their life, "
            "travels or opinions, usually on YouTube."},
    {"term": "email", "aka": ["e mail", "electronic mail"],
     "def": "Email is a way of sending written messages, files and photos over the internet to anyone with an email "
            "address, like name@example.com. Messages arrive in seconds and wait in the inbox until the person reads "
            "them."},
    {"term": "spam", "sense": ["email", "emails", "inbox", "messages", "folder", "junk", "filter", "texts", "calls"],
     "def": "Spam is unwanted bulk messages, usually ads or scams, sent by email, text or social media. Spam filters "
            "move most of it to a junk folder; never click links in suspicious ones."},
    {"term": "net neutrality",
     "def": "Net neutrality is the principle that internet providers must treat all online traffic equally, without "
            "blocking, slowing or charging extra for particular websites or apps."},
    {"term": "internet censorship", "aka": ["online censorship", "web censorship"],
     "def": "Internet censorship is when governments or other authorities block or control what people can see, post "
            "or search online, by filtering websites, removing posts or restricting apps. China's Great Firewall, "
            "which blocks sites like Google and YouTube, is the best-known example."},
    {"term": "digital footprint",
     "def": "Your digital footprint is the trail of information you leave online: posts, photos, comments, searches "
            "and accounts. It can be seen by employers and others for years, so it's worth checking your privacy "
            "settings and thinking before you post."},
    {"term": "digital literacy",
     "def": "Digital literacy is the skill of using technology well and safely: finding and judging information "
            "online, spotting scams and fake news, protecting your privacy and communicating respectfully."},
    {"term": "cyberbullying", "aka": ["cyber bullying", "online bullying"],
     "def": "Cyberbullying is bullying through phones, social media, games or messages, like spreading rumors, posting "
            "hurtful comments or sharing embarrassing photos. If it happens, save the evidence, block the person and "
            "tell a trusted adult or report it."},
    # devices and hardware
    {"term": "computer",
     "def": "A computer is a machine that stores and processes information by following instructions called programs. "
            "It takes input from a keyboard, mouse or touchscreen, processes it with its CPU and memory, and shows "
            "results on a screen; laptops, desktops, tablets and phones are all computers."},
    {"term": "laptop",
     "def": "A laptop is a portable computer with the screen, keyboard, trackpad and battery built into one folding "
            "case. Most run Windows, macOS or ChromeOS, and for everyday use 8 to 16 GB of RAM and an SSD keep them "
            "fast."},
    {"term": "desktop computer", "aka": ["desktop", "desktop pc"],
     "sense": ["computer", "pc", "laptop", "monitor", "tower", "gaming", "buy", "work", "build"],
     "def": "A desktop computer is one designed to stay on a desk, with a separate monitor, keyboard and mouse. It "
            "gives more power and upgrade options for the money than a laptop, which makes it popular for gaming and "
            "heavy work."},
    {"term": "tablet",
     "sense": ["ipad", "screen", "device", "devices", "app", "apps", "laptop", "phone", "computer", "android",
               "touchscreen", "buy", "tech", "technology"],
     "def": "A tablet is a thin, portable touchscreen computer, bigger than a phone but without a built-in keyboard, "
            "like an iPad or Samsung Galaxy Tab. It's great for reading, streaming, browsing and drawing, and many "
            "can add a keyboard case."},
    {"term": "chromebook",
     "def": "A Chromebook is a laptop that runs Google's ChromeOS, built around the Chrome browser and web apps. "
            "They're usually affordable, start fast and get automatic updates, which is why schools love them, but "
            "they're less suited to heavy software like pro video editing."},
    {"term": "smartphone",
     "def": "A smartphone is a mobile phone that works like a small computer, with a touchscreen, internet, a camera "
            "and apps. The two main kinds are Apple's iPhone (iOS) and Android phones from makers like Samsung and "
            "Google."},
    {"term": "smartwatch", "aka": ["smart watch"],
     "def": "A smartwatch is a wrist-worn computer that pairs with your phone to show notifications, track fitness and "
            "health (steps, heart rate, sleep), and run apps. The Apple Watch, Samsung Galaxy Watch and Garmin are "
            "popular, and battery life ranges from a day to a couple of weeks."},
    {"term": "fitness tracker", "aka": ["activity tracker"],
     "def": "A fitness tracker is a wearable band, like a Fitbit, that counts your steps and tracks heart rate, sleep "
            "and calories burned. It's simpler than a smartwatch and often lasts a week or more on a charge."},
    {"term": "wearable technology", "aka": ["wearables", "wearable tech", "wearable", "wearable device",
                                            "wearable devices"],
     "def": "Wearable technology means electronic devices you wear on your body, like smartwatches, fitness trackers, "
            "wireless earbuds, smart rings and VR headsets. They track things like steps, heart rate and sleep and "
            "keep you connected without pulling out your phone."},
    {"term": "smart clothing", "aka": ["smart clothes", "smart fabric", "smart fabrics", "smart textiles",
                                       "e textiles"],
     "def": "Smart clothing is clothing with built-in sensors or electronics, like shirts that track heart rate and "
            "breathing, socks that analyze your running stride, or jackets that heat up at the touch of a button. "
            "It sends data to a phone app, usually through a small removable module."},
    {"term": "wearable display", "aka": ["wearable displays", "smart glasses", "head mounted display"],
     "def": "A wearable display is a screen you wear rather than hold, such as a smartwatch face, smart glasses or a "
            "VR or AR headset, so information appears in front of your eyes or on your wrist."},
    {"term": "smart home",
     "def": "A smart home has devices connected to the internet that you can control from your phone or by voice, like "
            "lights, thermostats, door locks, cameras and speakers. You can set routines, like the lights dimming and "
            "the heat turning down at bedtime."},
    {"term": "smart speaker",
     "def": "A smart speaker is a Wi-Fi speaker with a built-in voice assistant, like the Amazon Echo (Alexa), Google "
            "Nest or Apple HomePod (Siri). You ask it to play music, answer questions, set timers or control smart "
            "home devices."},
    {"term": "voice assistant", "aka": ["virtual assistant", "digital assistant"],
     "def": "A voice assistant is software you control by talking, like Siri, Alexa or Google Assistant. It can answer "
            "questions, set reminders and timers, play music, send messages and control smart home devices."},
    {"term": "internet of things", "aka": ["iot"],
     "def": "The Internet of Things (IoT) is the growing network of everyday objects connected to the internet, like "
            "smart thermostats, doorbells, fridges, fitness trackers and city traffic sensors, which collect and "
            "share data."},
    {"term": "smart tv", "aka": ["smart television"],
     "def": "A smart TV is a television that connects to the internet and has streaming apps like Netflix and YouTube "
            "built in, so you don't need a separate box."},
    {"term": "e reader", "aka": ["ereader", "e-reader", "kindle"],
     "def": "An e-reader is a device for reading digital books, like an Amazon Kindle or Kobo. Its E Ink screen looks "
            "like paper, is easy on the eyes even in sunlight, and the battery lasts for weeks."},
    {"term": "drone", "sense": ["fly", "flying", "camera", "aerial", "photos", "video", "pilot", "buy", "quadcopter",
                                "remote", "technology", "tech", "faa"],
     "def": "A drone is an aircraft without a pilot on board, flown by remote control or by a computer. Camera drones "
            "like those from DJI are popular for aerial photos and video; in many countries you need to register "
            "bigger ones and keep them in sight."},
    {"term": "3d printer", "aka": ["3d printing"],
     "def": "A 3D printer builds solid objects layer by layer from a digital design, usually by melting plastic "
            "filament. People print toys, replacement parts, prototypes and even houses and medical implants."},
    {"term": "virtual reality", "aka": ["vr"],
     "def": "Virtual reality (VR) uses a headset to surround you with a computer-made 3D world that responds as you "
            "move your head and hands. It's used for games, fitness, training pilots and surgeons, and virtual "
            "travel; the Meta Quest is a popular headset."},
    {"term": "augmented reality", "aka": ["ar"],
     "def": "Augmented reality (AR) adds digital images on top of the real world, seen through a phone camera or smart "
            "glasses. Pokémon Go, Snapchat filters and apps that show how furniture would look in your room all use "
            "AR."},
    {"term": "operating system", "aka": ["os"],
     "def": "An operating system is the main software that runs a computer or phone and lets apps work, managing "
            "memory, files and hardware. Windows, macOS, Linux, iOS, Android and ChromeOS are operating systems."},
    {"term": "software",
     "def": "Software is the programs and apps that tell a computer what to do, like a web browser, a game or a word "
            "processor. Hardware is the physical machine; software is the instructions that run on it."},
    {"term": "hardware",
     "sense": ["computer", "software", "parts", "device", "devices", "tech", "technology", "pc", "laptop"],
     "def": "Hardware is the physical parts of a computer or device that you can touch: the processor, memory, storage "
            "drive, screen, keyboard and so on. Software is the programs that run on it."},
    {"term": "app", "aka": ["application", "mobile app"],
     "sense": ["phone", "phones", "download", "smartphone", "store", "iphone", "android", "tablet", "install",
               "mobile", "apps", "computer", "software"],
     "def": "An app (short for application) is a program you install on a phone, tablet or computer to do a specific "
            "job, like messaging, banking, maps or games. On phones you get them from the App Store or Google Play."},
    {"term": "cpu", "aka": ["processor", "central processing unit"],
     "def": "The CPU (central processing unit), or processor, is the chip that carries out a computer's instructions, "
            "its brain. Its speed and number of cores largely decide how fast the computer feels; Intel, AMD and "
            "Apple make the main ones."},
    {"term": "gpu", "aka": ["graphics card", "graphics processing unit", "video card"],
     "def": "A GPU (graphics processing unit), or graphics card, is the chip that draws images, video and game "
            "graphics, doing thousands of calculations at once. A strong one matters for gaming, video editing and "
            "AI work; NVIDIA and AMD make the main ones."},
    {"term": "ram", "aka": ["random access memory", "memory"],
     "sense": ["computer", "laptop", "phone", "gb", "pc", "fast", "slow", "apps", "programs", "tech", "storage",
               "processor", "cpu", "upgrade"],
     "def": "RAM (random access memory) is a computer's short-term working memory, holding the apps and files you're "
            "using right now. More RAM lets you run more at once without slowdowns: 8 GB is fine for basics and 16 GB "
            "is comfortable for heavier work."},
    {"term": "ssd", "aka": ["solid state drive", "solid-state drive"],
     "def": "An SSD (solid-state drive) is storage that keeps data on flash memory chips with no moving parts. It's "
            "much faster, quieter and tougher than an old spinning hard drive, so computers with one start up and "
            "open apps in seconds."},
    {"term": "hard drive", "aka": ["hard disk", "hard disk drive", "hdd"],
     "def": "A hard drive (HDD) stores data on spinning magnetic disks. It's cheaper per gigabyte than an SSD, which "
            "makes it good for backups and big media libraries, but it's slower and more fragile."},
    {"term": "usb", "aka": ["universal serial bus", "usb c", "usb-c"],
     "def": "USB (universal serial bus) is the standard connector for charging devices and plugging in accessories "
            "like keyboards, drives and phones. USB-C is the newer small, reversible plug that can carry power, data "
            "and video through one cable."},
    {"term": "flash drive", "aka": ["usb drive", "usb stick", "thumb drive", "memory stick"],
     "def": "A flash drive is a small, portable storage stick that plugs into a USB port, used to carry and back up "
            "files. Common sizes run from 32 GB to 1 TB."},
    {"term": "hdmi",
     "def": "HDMI is the standard cable and port for sending high-definition video and audio between devices, like "
            "from a laptop or game console to a TV or monitor."},
    {"term": "pixel", "sense": ["screen", "image", "images", "photo", "photos", "camera", "display", "resolution",
                                "digital", "picture", "megapixel"],
     "def": "A pixel is one of the tiny dots of color that make up a digital image or screen. A 4K TV has about 8 "
            "million of them, and more pixels packed in means a sharper picture."},
    {"term": "megapixel", "aka": ["mp"],
     "def": "A megapixel is one million pixels, used to describe camera resolution. A 12-megapixel photo is plenty for "
            "phones and prints, and beyond that, lens and sensor quality matter more than megapixels."},
    {"term": "screen resolution", "aka": ["resolution", "display resolution"],
     "sense": ["screen", "display", "monitor", "tv", "pixels", "4k", "1080p", "hd", "image", "camera", "video",
               "laptop", "phone"],
     "def": "Resolution is the number of pixels a screen or image has, written as width × height. Full HD is "
            "1920 × 1080, and 4K is 3840 × 2160, about four times as many pixels, so it looks sharper on big "
            "screens."},
    {"term": "4k", "aka": ["4k resolution", "ultra hd", "uhd"],
     "def": "4K, or Ultra HD, is a screen or video resolution of 3840 × 2160 pixels, four times Full HD. It looks "
            "noticeably sharper on TVs of about 50 inches and up, and streaming it needs roughly 25 Mbps."},
    {"term": "oled",
     "def": "OLED is a screen technology where every pixel makes its own light, so it can turn fully off for perfect "
            "blacks, vivid colors and wide viewing angles. It's used in high-end TVs and phones and costs more than "
            "LCD."},
    {"term": "lcd", "aka": ["led tv", "lcd screen"],
     "def": "An LCD screen uses a backlight shining through liquid crystals to make the picture; most LED TVs are LCDs "
            "with LED backlights. They're bright and affordable, though blacks aren't as deep as on OLED."},
    {"term": "gigabyte", "aka": ["gb"],
     "def": "A gigabyte (GB) is a unit of digital storage, about a billion bytes. It holds roughly 250 songs or an "
            "hour of standard-definition video; a terabyte (TB) is 1,000 gigabytes."},
    {"term": "firmware",
     "def": "Firmware is software built into a device's hardware that controls its basic functions, like the code "
            "inside a router, TV or printer. Manufacturers release firmware updates to fix bugs and security holes."},
    {"term": "software update", "aka": ["system update", "updates"],
     "def": "A software update is a new version of an app or operating system that fixes bugs, closes security holes "
            "and sometimes adds features. Turning on automatic updates is one of the easiest ways to stay safe."},
    {"term": "backup", "aka": ["back up", "data backup"],
     "sense": ["files", "data", "computer", "phone", "photos", "cloud", "drive", "important", "lose", "lost"],
     "def": "A backup is an extra copy of your files kept somewhere else, like the cloud or an external drive, so you "
            "don't lose them if your device breaks or is stolen. A good rule is three copies, on two kinds of "
            "storage, with one kept off-site."},
    {"term": "qr code",
     "def": "A QR code is a square barcode that your phone camera can scan to open a link, menu, payment or Wi-Fi "
            "login instantly. It was invented in Japan in 1994 to track car parts."},
    {"term": "nfc", "aka": ["near field communication"],
     "def": "NFC (near-field communication) lets two devices exchange data when they're within a few centimeters, "
            "which is how tap-to-pay with your phone or card works."},
    {"term": "contactless payment", "aka": ["tap to pay", "mobile payment", "apple pay", "google pay"],
     "def": "Contactless payment means paying by holding a card, phone or watch near a card reader instead of swiping "
            "or inserting it. Apple Pay and Google Pay are popular, and they're secure because your real card number "
            "isn't shared."},
    {"term": "gps", "aka": ["global positioning system"],
     "def": "GPS (Global Positioning System) uses signals from a network of about 30 satellites to pinpoint your "
            "location anywhere on Earth, usually to within a few meters. Phones, cars and fitness watches use it for "
            "maps and directions."},
    # software, AI and coding
    {"term": "artificial intelligence", "aka": ["ai"],
     "def": "Artificial intelligence (AI) is technology that lets computers do things that normally need human "
            "thinking, like understanding language, recognizing images, translating and making recommendations. Voice "
            "assistants, chatbots and Netflix suggestions all use it."},
    {"term": "machine learning",
     "def": "Machine learning is a kind of artificial intelligence where computers learn patterns from lots of "
            "examples instead of following hand-written rules. It's how spam filters, photo face recognition and "
            "streaming recommendations work."},
    {"term": "chatbot",
     "def": "A chatbot is a computer program you can chat with in text or voice, like a customer-service bot on a "
            "website or an AI assistant. Simple ones follow scripts, while advanced ones use AI to understand and "
            "answer questions."},
    {"term": "algorithm",
     "def": "An algorithm is a step-by-step set of instructions for solving a problem or doing a task. A recipe is an "
            "everyday algorithm, and apps use them to decide things like which posts show up in your feed."},
    {"term": "coding", "aka": ["programming", "computer programming"],
     "def": "Coding, or programming, is writing instructions for computers in a programming language like Python or "
            "JavaScript. It's how apps, websites and games are made, and free sites like Codecademy, freeCodeCamp and "
            "Scratch make it easy to start."},
    {"term": "programming language", "aka": ["coding language"],
     "def": "A programming language is a set of words and rules for writing instructions a computer can run. Python is "
            "great for beginners and data, JavaScript runs websites, and Swift and Kotlin are used for phone apps."},
    {"term": "python", "sense": ["programming", "code", "coding", "language", "learn", "computer", "developer",
                                 "software", "data", "script"],
     "def": "Python is a popular programming language known for readable, almost English-like code. It's a top choice "
            "for beginners and is used for websites, data analysis, automation and artificial intelligence."},
    {"term": "javascript",
     "def": "JavaScript is the programming language of the web: it runs in your browser to make pages interactive, "
            "like menus, maps and forms. With Node.js it also runs on servers, making it one of the most widely used "
            "languages."},
    {"term": "open source", "aka": ["open source software"],
     "def": "Open-source software has its code published for anyone to use, study, change and share, often built by "
            "volunteers and companies together. Firefox, Linux, Android's core and LibreOffice are open source."},
    {"term": "linux",
     "def": "Linux is a free, open-source operating system created by Linus Torvalds in 1991. It runs most web servers "
            "and supercomputers, it's the base of Android, and desktop versions like Ubuntu are free alternatives to "
            "Windows."},
    {"term": "spreadsheet",
     "def": "A spreadsheet is a grid of rows and columns for organizing numbers and data and doing calculations with "
            "formulas, like a budget or a sign-up list. Microsoft Excel and Google Sheets are the most common."},
    {"term": "word processor",
     "def": "A word processor is an app for writing and formatting documents, like Microsoft Word, Google Docs or "
            "Apple Pages, with tools for spell-checking, fonts, headings and printing."},
    {"term": "user interface", "aka": ["ui"],
     "def": "A user interface is everything you see and use to control an app or device: buttons, menus, screens and "
            "icons. A good one makes tasks easy without needing instructions."},
    {"term": "data", "sense": ["computer", "information", "digital", "storage", "phone", "mobile", "internet",
                               "privacy", "science", "plan", "collect"],
     "def": "Data is information, like numbers, words, photos or measurements, that can be stored and processed by "
            "computers. Your phone's \"mobile data\" is the internet allowance you use away from Wi-Fi."},
    {"term": "big data",
     "def": "Big data means extremely large sets of information, too big for ordinary tools, that companies and "
            "researchers analyze to find patterns, like shopping trends or traffic flows."},
    # security and privacy
    {"term": "malware", "aka": ["malicious software"],
     "def": "Malware is any software designed to harm your device or steal your information, including viruses, "
            "spyware and ransomware. Keeping software updated, avoiding suspicious downloads and links, and using "
            "built-in antivirus protect you."},
    {"term": "computer virus", "aka": ["virus"],
     "sense": ["computer", "computers", "laptop", "phone", "malware", "software", "antivirus", "files", "email",
               "download", "tech", "internet", "online", "hacked", "pc"],
     "def": "A computer virus is a kind of malware that attaches itself to files or programs and spreads to other "
            "computers, often damaging files or stealing data. Antivirus software, updates and avoiding unknown "
            "attachments keep it out."},
    {"term": "ransomware",
     "def": "Ransomware is malware that locks or encrypts your files and demands payment to unlock them. Regular "
            "backups are the best protection, because you can restore your files without paying."},
    {"term": "spyware",
     "def": "Spyware is malicious software that secretly watches what you do on your device, like the sites you visit "
            "or the passwords you type, and sends it to someone else."},
    {"term": "antivirus", "aka": ["antivirus software", "anti virus"],
     "def": "Antivirus software scans your computer or phone for malware, blocks it and removes it. Windows Defender, "
            "built into Windows, is good enough for most people."},
    {"term": "phishing",
     "def": "Phishing is a scam where criminals send fake emails, texts or websites pretending to be a bank, company "
            "or someone you know, to trick you into giving passwords or card details. Check the sender's address and "
            "never click unexpected links asking you to log in."},
    {"term": "firewall",
     "def": "A firewall is a security system, in software or hardware, that watches network traffic and blocks "
            "connections that look unauthorized or dangerous, like a guard at the door of your computer or network."},
    {"term": "encryption",
     "def": "Encryption scrambles data into a code that only someone with the right key can unlock. It protects "
            "messages, passwords and payments; apps like WhatsApp and Signal use end-to-end encryption so only you "
            "and the person you message can read the chats."},
    {"term": "two factor authentication", "aka": ["2fa", "two step verification", "two-factor authentication",
                                                  "multi factor authentication", "mfa"],
     "def": "Two-factor authentication (2FA) adds a second check when you log in, like a code texted to your phone or "
            "shown in an authenticator app, on top of your password. Even if someone steals your password, they still "
            "can't get in."},
    {"term": "password manager",
     "def": "A password manager is an app that creates strong, unique passwords for every account and remembers them "
            "for you, so you only need one master password. Bitwarden, 1Password and the ones built into Apple and "
            "Google devices are popular."},
    {"term": "hacker",
     "def": "A hacker is someone skilled at getting into computer systems. Criminal hackers break in to steal data or "
            "money, while ethical (white-hat) hackers are hired to find security holes so they can be fixed."},
    {"term": "identity theft",
     "def": "Identity theft is when someone steals your personal information, like your Social Security number or bank "
            "details, and uses it to open accounts, borrow money or shop in your name. Watch your statements, freeze "
            "your credit and use strong, unique passwords."},
    {"term": "cybersecurity", "aka": ["cyber security"],
     "def": "Cybersecurity is protecting computers, networks and data from attacks, theft and damage. For individuals, "
            "the basics are strong unique passwords, two-factor authentication, software updates and caution with "
            "links."},
    {"term": "deepfake", "aka": ["deep fake"],
     "def": "A deepfake is a fake video, image or audio clip made with AI to make someone appear to say or do "
            "something they never did. Odd blinking, mismatched lighting and lips out of sync with speech can give "
            "one away."},
    # social media and online business
    {"term": "social media",
     "def": "Social media is websites and apps where people create and share posts, photos and videos and connect with "
            "others, like Instagram, TikTok, Facebook, YouTube and X. It's great for staying in touch and finding "
            "communities, but it's worth setting time limits and privacy settings."},
    {"term": "social media analytics",
     "def": "Social media analytics means collecting and studying data from platforms like Instagram, TikTok and "
            "Facebook, such as likes, shares, reach, follower growth and comments, to see what content works and who "
            "your audience is. Tools like Meta Business Suite, Hootsuite and Sprout Social show these numbers.",
     "use": "The main purpose of social media analytics is to show what's working: tracking likes, shares, reach, "
            "clicks and follower growth tells you which posts land with your audience, when to post and whether "
            "your social media is paying off, so you can improve your content and strategy."},
    {"term": "influencer", "aka": ["social media influencer"],
     "def": "An influencer is someone with a large, engaged following on social media who can sway what their "
            "audience buys or thinks. Brands pay them to promote products in their posts and videos."},
    {"term": "hashtag",
     "def": "A hashtag is a word or phrase after a # sign, like #travel, that groups social media posts on the same "
            "topic so people can find and follow them."},
    {"term": "algorithm on social media", "aka": ["social media algorithm", "the algorithm"],
     "def": "A social media algorithm is the set of rules an app uses to decide which posts you see and in what order, "
            "based on what you like, watch, share and linger on."},
    {"term": "search engine optimization", "aka": ["seo"],
     "def": "Search engine optimization (SEO) is improving a website so it ranks higher in Google and other search "
            "results: useful content that answers what people search for, clear titles, fast pages and links from "
            "other trusted sites."},
    {"term": "digital marketing", "aka": ["online marketing"],
     "def": "Digital marketing is promoting products or services online, through search engines, social media, email, "
            "websites and online ads. It's measurable, so businesses can see which campaigns bring in customers."},
    {"term": "e commerce", "aka": ["ecommerce", "online shopping"],
     "def": "E-commerce is buying and selling goods and services online, through sites like Amazon, eBay or a store's "
            "own website. Shopify lets small businesses set up their own online shops."},
    {"term": "e commerce platform", "aka": ["ecommerce platform", "e commerce platforms", "ecommerce platforms",
                                            "online marketplace"],
     "def": "An e-commerce platform is a website or software for buying and selling online. Marketplaces like Amazon, "
            "eBay and Walmart.com let you buy from many sellers in one place, and tools like Shopify let a business "
            "run its own online store."},
    {"term": "cryptocurrency", "aka": ["crypto", "cryptocurrencies"],
     "def": "Cryptocurrency is digital money that exists only online and is recorded on a blockchain instead of being "
            "issued by a bank or government. Bitcoin and Ethereum are the best known; prices swing wildly, so only "
            "invest what you can afford to lose."},
    {"term": "bitcoin",
     "def": "Bitcoin is the first and best-known cryptocurrency, launched in 2009 by the anonymous Satoshi Nakamoto. "
            "It's digital money recorded on a public blockchain, with a fixed limit of 21 million coins, and its price "
            "is famously volatile."},
    {"term": "blockchain",
     "def": "A blockchain is a shared digital record of transactions, copied across many computers and linked in "
            "blocks so past entries can't be secretly changed. It's the technology behind cryptocurrencies like "
            "Bitcoin."},
    {"term": "nft", "aka": ["non fungible token", "non-fungible token"],
     "def": "An NFT (non-fungible token) is a unique digital certificate of ownership recorded on a blockchain, often "
            "linked to digital art, music or collectibles. Owning one doesn't usually give you the copyright to the "
            "item."},
    {"term": "subscription", "sense": ["monthly", "service", "services", "cancel", "netflix", "streaming", "app",
                                       "pay", "box", "membership"],
     "def": "A subscription is a regular payment, usually monthly or yearly, for ongoing access to a product or "
            "service, like Netflix, Spotify or a meal-kit box. It's worth reviewing them every few months and "
            "canceling the ones you don't use."},
]
