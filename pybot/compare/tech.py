"""Technology pairs: cameras and photography, phones, computers, parts, networks and the
internet, TVs and audio, software, security and gaming."""

PAIRS = [
    {"id": "camera.dslr_mirrorless",
     "sides": [["dslr", "dslrs", "slr", "slrs"], ["mirrorless", "mirrorless camera", "mirrorless cameras"]],
     "answer": "A DSLR bounces light off a mirror into an optical viewfinder, while a mirrorless "
               "camera skips the mirror and shows the sensor's image on an electronic viewfinder or "
               "screen. That makes mirrorless bodies smaller and lighter, with better video and "
               "subject-tracking autofocus; DSLRs offer longer battery life and cheap used lenses. "
               "Nearly all new models today are mirrorless."},
    {"id": "camera.interchangeable_compact",
     "sides": [["dslr", "dslrs", "mirrorless", "interchangeable lens"],
               ["point and shoot", "point and shoots", "compact camera", "compact cameras", "compact"]],
     "answer": "A point-and-shoot is a small camera with a built-in zoom lens and mostly automatic "
               "settings, easy to pocket and use. A DSLR or mirrorless camera has a much bigger "
               "sensor and interchangeable lenses, giving sharper low-light shots, blurry "
               "backgrounds and full manual control, but it's bulkier and pricier. Today a good "
               "phone has largely replaced the point-and-shoot."},
    {"id": "camera.camera_phone",
     "sides": [["camera", "cameras", "regular camera", "real camera", "dedicated camera",
                "digital camera", "proper camera"],
               ["smartphone camera", "phone camera", "smartphone", "phone", "smartphones", "phones",
                "iphone camera", "camera phone"]],
     "not": ["app", "apps", "security", "doorbell", "webcam", "dashcam"],
     "answer": "A dedicated camera has a far bigger sensor and real optical zoom or swappable lenses, "
               "so it wins in low light, for sports and wildlife, and for natural background blur. "
               "A smartphone camera is always in your pocket and uses clever processing for great "
               "everyday photos and video, with instant editing and sharing. For travel snaps and "
               "social media a phone is plenty; for serious photography, get a camera."},
    {"id": "camera.digital_film",
     "sides": [["digital"], ["film", "analog", "analogue"]],
     "also": [["camera", "cameras", "photography", "photo", "photos", "photograph", "photographs"]],
     "answer": "A digital camera records images on a sensor and saves them as files, so you can "
               "check shots instantly, take thousands for free, and edit or share them right away. "
               "A film camera exposes light-sensitive film that has to be developed, so every shot "
               "costs money and you wait for results, but many people love film's grain, colors and "
               "slower, more deliberate style."},
    {"id": "camera.exposure_triangle",
     "sides": [["iso"], ["aperture", "f stop", "f number", "f stops"], ["shutter speed", "shutter"]],
     "answer": "They're the three settings that control exposure. Aperture is the size of the lens "
               "opening (f/1.8 is wide, f/16 narrow) and also sets how blurry the background gets. "
               "Shutter speed is how long the sensor is exposed (1/1000 s freezes motion, 1/30 s "
               "blurs it). ISO is the sensor's sensitivity: higher ISO brightens dark scenes but "
               "adds grainy noise."},
    {"id": "camera.optical_digital_zoom",
     "sides": [["optical", "optical zoom"], ["digital", "digital zoom"]],
     "also": [["zoom", "zooming"]],
     "answer": "Optical zoom uses the lens itself to magnify the scene, so you keep full image "
               "quality. Digital zoom just crops and enlarges part of the picture, the same as "
               "zooming in afterwards, so it gets blurrier the more you use it. When comparing "
               "cameras or phones, the optical zoom figure is the one that counts."},
    {"id": "camera.prime_zoom_lens",
     "sides": [["prime", "prime lens", "prime lenses", "primes"], ["zoom", "zoom lens", "zoom lenses", "zooms"]],
     "also": [["lens", "lenses"]],
     "answer": "A prime lens has one fixed focal length, like 50 mm, so you zoom with your feet, but "
               "it's usually sharper, lighter, cheaper and has a wider aperture for low light and "
               "blurry backgrounds. A zoom lens covers a range, like 24 to 70 mm, so you can reframe "
               "without moving, which is handy for travel and events."},
    {"id": "camera.full_frame_crop",
     "sides": [["full frame"], ["crop sensor", "crop", "aps c", "apsc", "crop sensors"]],
     "answer": "A full-frame sensor matches a 35 mm film frame, so it gathers more light: cleaner "
               "low-light images, shallower depth of field and a wider view from the same lens. A "
               "crop sensor (APS-C) is smaller, which makes cameras and lenses lighter and cheaper "
               "and gives telephoto lenses extra reach, handy for wildlife and sports on a budget."},
    {"id": "camera.raw_jpeg",
     "sides": [["raw", "raw files", "raw format"], ["jpeg", "jpg", "jpegs", "jpgs"]],
     "answer": "A JPEG is a finished, compressed image that the camera has already processed, so "
               "files are small and ready to share. A RAW file keeps all the data from the sensor, "
               "so it's much bigger and needs editing software, but you can rescue blown-out skies, "
               "fix white balance and pull detail from shadows. Shoot RAW if you enjoy editing; "
               "JPEG if you don't."},
    {"id": "image.png_jpeg",
     "sides": [["png", "pngs"], ["jpeg", "jpg", "jpegs", "jpgs"]],
     "answer": "JPEG uses lossy compression to keep photos small, which suits pictures full of color "
               "but blurs sharp edges and can't do transparency. PNG is lossless and supports "
               "transparent backgrounds, so it's better for logos, screenshots, text and graphics, "
               "though photos saved as PNG get much larger."},
    {"id": "phone.iphone_android",
     "sides": [["iphone", "iphones", "ios", "apple", "apple phone"],
               ["android", "androids", "samsung", "pixel", "google pixel", "android phone", "galaxy"]],
     "not": ["watch", "watches", "tablet", "tablets", "ipad"],
     "answer": "iPhones run Apple's iOS, which is simple and polished, gets updates for many years, "
               "and works seamlessly with Macs, AirPods and the Apple Watch. Android phones, from "
               "Samsung, Google Pixel and many others, come at every price and let you customize "
               "far more, from the home screen to default apps. If you already use Apple gear, get "
               "an iPhone; for choice and value, Android."},
    {"id": "computer.mac_pc",
     "sides": [["mac", "macs", "macbook", "macbooks", "macos", "imac", "apple laptop", "apple computer"],
               ["pc", "pcs", "windows", "windows laptop", "windows pc", "windows computer", "dell", "hp",
                "lenovo"]],
     "answer": "Macs run Apple's macOS: they're polished, well built, keep their value and work "
               "beautifully with an iPhone, but cost more and come in fewer models. Windows PCs come "
               "in every size and price from many brands, run more software, and are far better for "
               "gaming and upgrades. For creative work and simplicity, a Mac; for gaming, budget or "
               "choice, a PC."},
    {"id": "computer.windows_linux",
     "sides": [["windows"], ["linux", "ubuntu"]],
     "answer": "Windows is the most common desktop system, preinstalled on most PCs, with the "
               "widest support for games and commercial software. Linux is free and open source, "
               "comes in many versions (distros) like Ubuntu and Mint, is very secure and light "
               "enough to revive old computers, but some programs and games don't run on it."},
    {"id": "computer.laptop_desktop",
     "sides": [["laptop", "laptops", "notebook computer"],
               ["desktop", "desktops", "desktop computer", "desktop computers", "desktop pc", "tower"]],
     "answer": "A laptop is portable, with the screen, keyboard and battery built in, so you can work "
               "anywhere. A desktop gives you more power for the money, a bigger screen and "
               "keyboard, better cooling, and parts you can repair or upgrade, but it stays on your "
               "desk. Pick a laptop if you move around; a desktop for gaming, video editing or a "
               "home office."},
    {"id": "computer.laptop_tablet",
     "sides": [["laptop", "laptops", "computer", "chromebook"], ["tablet", "tablets", "ipad", "ipads"]],
     "answer": "A tablet is a light touchscreen that's great for browsing, streaming, reading and "
               "drawing, with long battery life. A laptop has a proper keyboard, more power and a "
               "full desktop operating system, so it's better for typing, schoolwork, office "
               "software and multitasking. If you mostly watch and read, go tablet; if you write or "
               "work a lot, laptop."},
    {"id": "computer.tablet_ereader",
     "sides": [["tablet", "tablets", "ipad", "ipads"],
               ["e reader", "ereader", "e readers", "ereaders", "kindle", "kindles", "kobo"]],
     "answer": "An e-reader like a Kindle uses an E Ink screen that looks like paper, so it's easy on "
               "the eyes, readable in bright sun, and lasts weeks per charge, but it really only "
               "does books. A tablet like an iPad has a bright color screen for apps, video, games "
               "and comics, but its backlight is more tiring for long reading and it needs charging "
               "daily."},
    {"id": "computer.chromebook_laptop",
     "sides": [["chromebook", "chromebooks"],
               ["laptop", "laptops", "windows laptop", "regular laptop", "macbook", "windows"]],
     "answer": "A Chromebook runs Google's ChromeOS, built around the Chrome browser and web apps, "
               "so it's cheap, quick to start, hard for viruses to touch, and great for browsing, "
               "Google Docs and schoolwork. A regular Windows laptop or MacBook runs full desktop "
               "software like Photoshop, many games and specialist programs. Get a Chromebook if "
               "you live in the browser."},
    {"id": "computer.macbook_air_pro",
     "sides": [["macbook air", "air"], ["macbook pro", "pro"]],
     "also": [["macbook", "macbooks", "mac"]],
     "answer": "The MacBook Air is thinner, lighter and fanless, so it's silent, with great battery "
               "life and plenty of power for school, browsing, office work and light photo editing. "
               "The Pro adds a brighter screen, more ports, fans for sustained performance and "
               "stronger chip options, which pays off for video editing, coding and other heavy "
               "work. Most people are happiest with the Air."},
    {"id": "computer.ssd_hdd",
     "sides": [["ssd", "ssds", "solid state", "solid state drive", "solid state drives"],
               ["hdd", "hdds", "hard drive", "hard drives", "hard disk", "hard disk drive"]],
     "answer": "An SSD stores data on flash memory chips with no moving parts, so it's several times "
               "faster (quick boot-ups and app launches), silent and tougher if dropped. An HDD "
               "stores data on spinning magnetic platters, so it's slower and more fragile but much "
               "cheaper per terabyte. A common setup: an SSD for the system and an HDD for big "
               "backups."},
    {"id": "computer.ram_storage",
     "sides": [["ram", "memory"], ["storage", "rom", "disk space", "hard drive space", "hard drive", "ssd"]],
     "not": ["foam", "card", "cards", "loss", "short term", "long term", "mattress", "brain", "game"],
     "answer": "RAM is your device's short-term working memory: it holds the apps and files you're "
               "using right now and is wiped when the power goes off. Storage (an SSD or hard drive) "
               "keeps everything long-term. More RAM lets you run more at once without slowing down "
               "(8 GB is the minimum today, 16 GB comfortable); more storage just holds more files."},
    {"id": "computer.cpu_gpu",
     "sides": [["cpu", "cpus", "processor", "processors"],
               ["gpu", "gpus", "graphics card", "graphics cards", "video card", "video cards"]],
     "answer": "The CPU is the computer's general-purpose brain, with a handful of powerful cores "
               "that handle any task very quickly one step at a time. The GPU has thousands of "
               "smaller cores doing the same simple math in parallel, which is perfect for game "
               "graphics, video editing and AI. Gamers and video editors should prioritize the GPU."},
    {"id": "network.4g_5g",
     "sides": [["4g", "lte", "4g lte"], ["5g"]],
     "answer": "5G is the newer mobile network: it can be much faster than 4G, often several hundred "
               "megabits per second and over a gigabit in ideal spots, with lower lag and room for "
               "far more devices. Real-world speeds vary a lot by location, and 4G LTE is still fine "
               "for streaming and browsing. You need a 5G phone and plan to use it."},
    {"id": "network.wifi_ethernet",
     "sides": [["wifi", "wi fi", "wireless"], ["ethernet", "ethernet cable", "lan cable", "network cable", "wired", "lan"]],
     "also": [["internet", "connection", "router", "network", "gaming", "speed", "ethernet", "wifi", "wi fi", "lan"]],
     "not": ["headphones", "earbuds", "headset", "mouse", "keyboard", "charger", "charging", "speaker", "speakers"],
     "answer": "Ethernet is a cable straight to your router, so it's faster, more stable and has "
               "lower lag, which matters for gaming, video calls and big downloads. Wi-Fi is "
               "wireless, so it's far more convenient for phones and laptops anywhere in the house, "
               "but walls, distance and neighbors' networks can slow it down. Use Ethernet for "
               "anything that stays put near the router."},
    {"id": "network.wifi_mobile_data",
     "sides": [["wifi", "wi fi"], ["mobile data", "cellular data", "cellular", "data plan", "mobile internet",
               "my data", "hotspot"]],
     "answer": "Wi-Fi connects your phone to a local router, usually your home or a café's internet, "
               "and doesn't eat into your plan. Mobile data comes from your carrier's cell towers, "
               "so it works almost anywhere with signal but counts against your monthly allowance "
               "and can be slower indoors. Switch to Wi-Fi for big downloads, updates and streaming."},
    {"id": "network.wifi_bluetooth",
     "sides": [["wifi", "wi fi"], ["bluetooth"]],
     "answer": "Bluetooth links two devices directly over a short range, about 10 meters, using "
               "little power, which suits headphones, speakers, keyboards and smartwatches. Wi-Fi "
               "connects devices to a network and the internet at much higher speeds and longer "
               "range, which is what you need for browsing, streaming and video calls."},
    {"id": "network.modem_router",
     "sides": [["modem", "modems"], ["router", "routers"]],
     "answer": "A modem connects your home to your internet provider over the cable, fiber or phone "
               "line, bringing the internet in. A router takes that single connection and shares it "
               "with all your devices over Wi-Fi and Ethernet, adding security like a firewall. "
               "Many providers now supply one box that does both."},
    {"id": "network.mesh_extender",
     "sides": [["mesh", "mesh wifi", "mesh network", "mesh system", "mesh router"],
               ["extender", "extenders", "range extender", "repeater", "repeaters", "booster", "boosters"]],
     "answer": "A Wi-Fi extender repeats your router's signal to reach a dead spot, but it often "
               "halves the speed and may create a second network name. A mesh system replaces your "
               "router with several units that work together as one seamless network, handing your "
               "devices between them as you move, so it's better for bigger or multi-story homes, "
               "though it costs more."},
    {"id": "network.fiber_cable_dsl",
     "sides": [["fiber", "fibre", "fiber optic", "fibre optic"], ["cable", "cable internet", "coax"],
               ["dsl", "adsl"]],
     "also": [["internet", "broadband", "connection", "isp", "plan", "speed", "speeds", "provider"]],
     "answer": "Fiber sends data as light through glass strands, so it gives the fastest speeds, "
               "often 1 Gbps or more, with matching upload and download and very low lag. Cable "
               "internet runs over TV coax lines: fast downloads but much slower uploads and "
               "slowdowns at busy times. DSL uses old phone lines and is the slowest. If fiber "
               "reaches your address, it's usually the best pick."},
    {"id": "network.download_upload",
     "sides": [["download", "downloads", "download speed"], ["upload", "uploads", "upload speed"]],
     "answer": "Download speed is how fast data comes to you from the internet, for streaming, "
               "browsing and grabbing files. Upload speed is how fast you send data out, for video "
               "calls, posting videos, gaming and cloud backups. Most home plans give far more "
               "download than upload, which is fine unless you stream or work from home a lot."},
    {"id": "network.bit_byte",
     "sides": [["bit", "bits", "mbps", "megabit", "megabits"], ["byte", "bytes", "megabyte per second",
               "megabytes per second", "mb s"]],
     "answer": "A byte is 8 bits. Internet speeds are sold in megabits per second (Mbps), while file "
               "sizes are shown in megabytes (MB), so divide the speed by 8 to get the download "
               "rate: a 100 Mbps connection pulls about 12.5 megabytes per second, so a 1 GB file "
               "takes roughly a minute and a half."},
    {"id": "storage.data_units",
     "sides": [["kb", "kilobyte", "kilobytes"], ["mb", "megabyte", "megabytes"],
               ["gb", "gigabyte", "gigabytes", "gig", "gigs"], ["tb", "terabyte", "terabytes"]],
     "answer": "Each step is about a thousand times bigger: 1 gigabyte (GB) is 1,000 megabytes (MB), "
               "and 1 terabyte (TB) is 1,000 GB. For a sense of scale, a phone photo is about 3 to "
               "5 MB, an hour of HD video about 3 GB, and 1 TB holds around 250,000 photos. "
               "(Computers sometimes count 1,024 instead of 1,000.)"},
    {"id": "tv.lcd_led_oled",
     "sides": [["lcd", "lcds"], ["led", "leds", "led tv"], ["oled", "oleds", "oled tv"], ["qled", "qled tv"]],
     "not": ["bulb", "bulbs", "light bulb", "lamp", "lamps", "incandescent", "fluorescent", "halogen"],
     "answer": "Most 'LED TVs' are really LCD screens lit from behind by LEDs, which makes them "
               "bright, affordable and good for sunny rooms. OLED TVs have pixels that make their "
               "own light and switch off completely, giving perfect blacks, rich contrast and wide "
               "viewing angles, but they cost more and get less bright. QLED is an LED-lit LCD with "
               "an extra color-boosting layer."},
    {"id": "tv.4k_1080p",
     "sides": [["4k", "uhd", "ultra hd", "2160p"], ["1080p", "1080", "full hd", "hd", "fhd"]],
     "answer": "4K (Ultra HD) has 3840 × 2160 pixels, four times as many as 1080p (Full HD, 1920 × "
               "1080), so images look sharper, especially on screens over about 50 inches or when "
               "you sit close. On a small TV across the room the difference is hard to see, and 4K "
               "streaming needs about 25 Mbps of internet."},
    {"id": "audio.wired_wireless_headphones",
     "sides": [["wired"], ["wireless", "bluetooth"]],
     "also": [["headphones", "headphone", "earbuds", "earbud", "earphones", "headset", "headsets",
               "airpods", "buds"]],
     "answer": "Wireless headphones connect over Bluetooth, so there's no cord to snag and you can "
               "move freely, but they need charging and can add a slight audio delay. Wired "
               "headphones plug straight in, never run flat, have zero lag and give the best sound "
               "for the money, which is why musicians and many gamers prefer them. Note that many "
               "new phones have no headphone jack."},
    {"id": "audio.noise_cancelling_isolating",
     "sides": [["noise cancelling", "noise canceling", "noise cancellation", "anc",
                "active noise cancelling", "active noise cancellation"],
               ["noise isolating", "noise isolation", "passive"]],
     "answer": "Noise-isolating headphones block sound physically with a snug seal, like foam ear "
               "tips, which works best on higher sounds like voices. Active noise cancelling uses "
               "microphones and electronics to create opposite sound waves that erase steady, low "
               "noise like plane engines and air conditioning, but it needs battery power and costs "
               "more."},
    {"id": "audio.spotify_apple_music",
     "sides": [["spotify"], ["apple music"]],
     "answer": "Both have about the same catalog of 100 million-plus songs. Spotify has the best "
               "playlists and recommendations, a free tier with ads, and works on almost any "
               "device. Apple Music has no free tier but includes lossless and spatial audio at no "
               "extra cost and fits neatly with iPhone, Siri and Apple Watch. Try the free trials "
               "and keep whichever recommends better music for you."},
    {"id": "smarthome.echo_google",
     "sides": [["echo", "echo dot", "amazon echo", "alexa", "amazon alexa"],
               ["google home", "google nest", "nest", "google assistant", "nest mini", "nest hub",
                "google speaker"]],
     "answer": "The main difference is the assistant. Echo speakers use Amazon's Alexa, which works "
               "with the widest range of smart home gadgets and makes Amazon shopping easy. Google "
               "Nest (Home) speakers use Google Assistant, which is better at general questions, "
               "follow-ups and Google Calendar, Maps and YouTube. Pick the one that matches the "
               "services you already use."},
    {"id": "wearable.smartwatch_tracker",
     "sides": [["smartwatch", "smartwatches", "smart watch", "smart watches", "apple watch"],
               ["fitness tracker", "fitness trackers", "fitness band", "tracker", "trackers", "fitbit"]],
     "answer": "A fitness tracker is a slim band focused on steps, heart rate and sleep, with a small "
               "screen and a battery that lasts a week or more. A smartwatch, like an Apple Watch "
               "or Galaxy Watch, does all that plus apps, notifications, replies, payments, GPS and "
               "calls, but it's bulkier and usually needs charging every day or two."},
    {"id": "gaming.xbox_playstation",
     "sides": [["xbox", "xboxes", "xbox series x"], ["playstation", "ps5", "ps4", "playstation 5"]],
     "answer": "They're similarly powerful and play most of the same big games. PlayStation's draw is "
               "its exclusive story games, like God of War and Spider-Man. Xbox's draw is Game "
               "Pass, a subscription library of hundreds of games, plus close ties to Windows PCs. "
               "Choose by the exclusives you want and which console your friends play on."},
    {"id": "gaming.pc_console",
     "sides": [["pc", "gaming pc", "computer", "pcs"],
               ["console", "consoles", "xbox", "playstation", "ps5", "nintendo switch", "switch"]],
     "also": [["game", "games", "gaming", "gamer", "play", "playing"]],
     "answer": "A console is cheaper up front, plug-and-play on the TV, and great for couch "
               "multiplayer and exclusive games. A gaming PC costs more but can be upgraded, runs "
               "games at higher frame rates and settings, gets frequent cheap game sales and mods, "
               "and doubles as a work computer. Casual players usually prefer a console; "
               "enthusiasts, a PC."},
    {"id": "software.hardware_software",
     "sides": [["hardware"], ["software"]],
     "answer": "Hardware is the physical parts of a computer you can touch: the screen, keyboard, "
               "processor, memory and drives. Software is the programs and instructions that run on "
               "it, like the operating system, apps and games. Hardware is the body; software tells "
               "it what to do."},
    {"id": "software.app_website",
     "sides": [["app", "apps", "mobile app", "mobile apps"], ["website", "websites", "web app", "web version", "browser"]],
     "answer": "A website runs in your browser, so it works on any device with nothing to install "
               "and is always up to date. An app is installed on your phone or computer, so it can "
               "be faster, work offline, send notifications and use the camera or GPS more "
               "smoothly. Many services offer both."},
    {"id": "web.internet_web",
     "sides": [["internet"], ["web", "world wide web", "www"]],
     "answer": "The internet is the global network of connected computers and cables, the "
               "infrastructure. The World Wide Web is one service that runs on it: the websites and "
               "pages you open in a browser. Email, online games, video calls and many apps use the "
               "internet without being part of the web."},
    {"id": "web.browser_search_engine",
     "sides": [["browser", "browsers", "web browser"], ["search engine", "search engines"]],
     "answer": "A browser is the app you use to open websites, like Chrome, Safari, Firefox or Edge. "
               "A search engine is a website that finds other websites for you, like Google, Bing or "
               "DuckDuckGo. You use a browser to visit a search engine: Chrome is a browser, Google "
               "Search is a search engine."},
    {"id": "web.http_https",
     "sides": [["http"], ["https"]],
     "answer": "HTTPS is the secure version of HTTP: the S stands for secure, and it encrypts "
               "everything between your browser and the site, so others on the network can't read "
               "or change it. That matters for passwords and payments. Browsers show a padlock for "
               "HTTPS sites and warn you about plain HTTP."},
    {"id": "web.html_css",
     "sides": [["html"], ["css"], ["javascript"]],
     "answer": "HTML builds the structure and content of a web page, the headings, paragraphs, "
               "images and links, while CSS controls how it looks: colors, fonts, spacing and "
               "layout. JavaScript adds the third layer, making the page interactive. Think of HTML "
               "as the walls, CSS as the paint and decor, and JavaScript as the electricity."},
    {"id": "code.python_java_javascript",
     "sides": [["python"], ["java"], ["javascript", "js"]],
     "answer": "Python has clean, readable syntax that makes it the most popular first language, "
               "used for data science, AI, automation and web back ends. Java is more verbose and "
               "strict but fast, and runs big business systems and Android apps. JavaScript, "
               "despite the name, is unrelated to Java; it's the language of web pages and runs in "
               "every browser."},
    {"id": "code.frontend_backend",
     "sides": [["front end", "frontend"], ["back end", "backend"]],
     "answer": "The front end is the part of a website or app you see and click, built with HTML, "
               "CSS and JavaScript. The back end runs on servers behind the scenes, handling data, "
               "accounts, payments and logic, with languages like Python, Java or Node.js and a "
               "database. Full-stack developers work on both."},
    {"id": "ai.ai_ml_dl",
     "sides": [["ai", "artificial intelligence"], ["machine learning", "ml"], ["deep learning"]],
     "answer": "Artificial intelligence is the broad goal of making computers do things that "
               "normally need human intelligence, like understanding language or recognizing "
               "images. Machine learning is the main way it's done today: instead of following "
               "hand-written rules, the system learns patterns from lots of data. Deep learning is a "
               "type of machine learning that uses large neural networks."},
    {"id": "tech.vr_ar",
     "sides": [["vr", "virtual reality"], ["ar", "augmented reality"], ["mixed reality", "mr", "xr"]],
     "answer": "Virtual reality puts you inside a completely computer-made world with a headset that "
               "blocks out your surroundings, great for games and simulations. Augmented reality "
               "layers digital images over the real world you still see, like Pokémon GO or apps "
               "that preview furniture in your room through the phone camera. Mixed reality "
               "headsets do both."},
    {"id": "security.virus_malware",
     "sides": [["virus", "viruses", "computer virus", "computer viruses"], ["malware"]],
     "answer": "Malware is the umbrella term for any malicious software, including viruses, worms, "
               "trojans, spyware and ransomware. A virus is one specific type that attaches itself "
               "to a legitimate file or program and spreads when that file is shared and opened. "
               "So every virus is malware, but most malware today isn't technically a virus."},
    {"id": "security.antivirus_firewall",
     "sides": [["antivirus", "anti virus", "antivirus software"], ["firewall", "firewalls"]],
     "answer": "A firewall works like a gatekeeper, watching network traffic and blocking suspicious "
               "connections in and out of your device. Antivirus software scans the files and "
               "programs already on your device to find and remove malware. They guard different "
               "doors, so it's best to have both; Windows and macOS include basic versions of each."},
    {"id": "security.vpn_proxy",
     "sides": [["vpn", "vpns"], ["proxy", "proxies", "proxy server"]],
     "answer": "Both hide your IP address by routing traffic through another server, but a VPN "
               "encrypts all the internet traffic from your device, every app, so it's much more "
               "private and safer on public Wi-Fi. A proxy usually covers just one app or your "
               "browser and often encrypts nothing, so it only suits simple jobs like getting round "
               "a region block."},
    {"id": "cloud.cloud_external_drive",
     "sides": [["cloud", "cloud storage", "icloud", "google drive", "dropbox", "onedrive", "cloud backup"],
               ["external hard drive", "external drive", "external hard drives", "external ssd",
                "usb drive", "flash drive", "external drives", "usb stick", "thumb drive"]],
     "answer": "Cloud storage keeps your files on a company's servers, so you can reach them from any "
               "device, share them easily, and they survive if your laptop is stolen or your house "
               "floods, but you pay monthly and need internet. An external drive is a one-off "
               "purchase, works offline and is fast for big files, but can be lost or fail. The "
               "safest plan is both."},
    {"id": "phone.prepaid_postpaid",
     "sides": [["prepaid", "pay as you go", "prepay"], ["postpaid", "contract", "monthly plan", "post paid"]],
     "also": [["phone", "phones", "plan", "plans", "sim", "carrier", "mobile", "cell"]],
     "answer": "With prepaid you pay up front for a set amount of calls, texts and data, with no "
               "credit check or contract, so it's easy to control costs. Postpaid bills you at the "
               "end of each month and often adds perks like phone financing, family discounts and "
               "priority data, but it may need a credit check and can bring surprise charges."},
    {"id": "phone.esim_sim",
     "sides": [["esim", "e sim", "esims"], ["sim", "sim card", "physical sim", "sim cards"]],
     "answer": "A SIM card is the small physical chip you slot into your phone to connect to your "
               "carrier. An eSIM does the same job but is built into the phone, so you activate a "
               "plan by scanning a QR code or through an app, with nothing to insert or lose. eSIMs "
               "make it easy to add a local data plan when traveling."},
    {"id": "media.streaming_downloading",
     "sides": [["streaming", "stream"], ["downloading", "download", "downloaded"]],
     "also": [["music", "movie", "movies", "show", "shows", "video", "videos", "songs", "song",
               "netflix", "spotify", "watch", "watching", "listen", "offline", "data"]],
     "answer": "Streaming plays music or video over the internet as it arrives, so it starts "
               "instantly and uses no storage, but it needs a steady connection and uses data the "
               "whole time. Downloading saves the whole file to your device first, so you can watch "
               "or listen offline, like on a plane, but it takes up space."},
    {"id": "device.usb_c_lightning",
     "sides": [["usb c", "type c", "usbc", "usb type c"], ["lightning", "lightning cable", "lightning port"]],
     "answer": "Both are small reversible plugs. Lightning was Apple's own connector for older "
               "iPhones and AirPods, while USB-C is the universal standard on most Android phones, "
               "laptops and, since the iPhone 15, iPhones too. USB-C also supports faster charging "
               "and data transfer, so one cable can charge almost everything."},
    {"id": "device.hdmi_displayport",
     "sides": [["hdmi"], ["displayport", "display port"]],
     "answer": "Both carry high-quality video and audio. HDMI is on nearly every TV, console and "
               "soundbar, so it's the easy choice for home entertainment. DisplayPort is mainly on "
               "computers and monitors and usually supports higher refresh rates for gaming, plus "
               "chaining several monitors from one port."},
    {"id": "device.inkjet_laser",
     "sides": [["inkjet", "inkjets", "ink jet", "inkjet printer", "inkjet printers"],
               ["laser", "laser printer", "laser printers"]],
     "answer": "Inkjet printers spray liquid ink, so they're cheap to buy and great for color photos, "
               "but cartridges are pricey and can dry out if you rarely print. Laser printers fuse "
               "toner powder with heat, so they're fast, crisp for text and much cheaper per page, "
               "and toner doesn't dry out. For mostly documents, laser; for photos, inkjet."},
    {"id": "device.mechanical_membrane_keyboard",
     "sides": [["mechanical", "mechanical keyboard", "mechanical keyboards"],
               ["membrane", "membrane keyboard", "regular keyboard", "regular", "normal keyboard"]],
     "also": [["keyboard", "keyboards"]],
     "answer": "A mechanical keyboard has a separate switch under each key, so it feels crisp and "
               "tactile, lasts for decades and can be customized, but it's louder and costs more. A "
               "membrane keyboard uses a rubber layer under the keys, so it's quieter, cheaper and "
               "lighter but feels mushier. Heavy typists and gamers often love mechanical."},
]
