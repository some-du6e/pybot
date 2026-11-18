"""Computers and tablets: laptops, desktops, Chromebooks, tablets, e-readers, monitors and printers,
plus RAM, storage and processors in plain words. Format: docs/technology.md."""

IGNORE = ["baby monitor", "heart rate monitor", "blood pressure monitor", "glucose monitor", "computer science",
          "computer virus", "computer skills", "computer class", "desktop background", "tablet computer"]

# Asks about what is using the memory or CPU right now go to technology.device_asks.memory_hog.
USAGE = ["hogging", "hog", "hogs", "eating up", "using all", "using up", "using the most", "using so much",
         "using too much", "task manager", "activity monitor", "which app is", "which program is", "what app is",
         "what program is", "what is using", "high cpu", "cpu usage", "memory usage", "ram usage", "maxed out"]

_COMPUTERS = ["@laptop", "@desktop", "@chromebook", "@gaming_pc", "computer", "computers", "pc", "pcs", "mac",
              "macbook"]

DEVICES = [
    {"id": "laptop",
     "types": ["The main types are everyday clamshell laptops (Windows models and MacBooks), ultrabooks that are thin, "
                "light and long-lasting like the MacBook Air or Dell XPS, 2-in-1s that fold or detach into a tablet "
                "(Microsoft Surface Pro, Lenovo Yoga), Chromebooks for simple, browser-based use, gaming laptops with "
                "powerful graphics cards, and rugged or workstation laptops for heavy-duty work."],
     "tips": ["Nice, enjoy it! Run all the system updates first, sign in to your cloud storage so your files sync, "
               "and set up backups (Time Machine on a Mac, OneDrive or an external drive on Windows). Uninstall "
               "trial apps you won't use, and keep it out of hot cars and bags to protect the battery."],
     "names": ["laptop", "notebook computer", "macbook", "macbook air", "macbook pro", "thinkpad", "ultrabook",
               "windows laptop", "new computer", "laptop computer", "2 in 1 laptop",
               "two in one laptop", "surface laptop", "surface pro", "dell xps"],
     "popular": ["Popular laptops are Apple's MacBook Air (light, silent and great battery life, ideal for most "
                 "people), Lenovo's ThinkPad and Yoga, HP's Envy and Spectre, Dell's Inspiron and XPS lines, ASUS "
                 "Zenbook and Microsoft's Surface Laptop. On a tight budget, Acer Aspire models and Chromebooks are "
                 "good value, and gamers look at ASUS ROG, Lenovo Legion or Razer."],
     "choose": ["Start with what you'll use it for and your budget. For everyday work, school and streaming, aim "
                "for 16 GB of RAM (8 GB at minimum), a 512 GB SSD, a recent Intel Core Ultra, AMD Ryzen or Apple "
                "M-series chip, and 8 or more hours of battery. A 13 to 14-inch screen is the portable sweet spot; "
                "then read reviews and compare prices on a few retailers before you buy."],
     "about": ["A laptop is a portable computer with the screen, keyboard, trackpad and battery built in, so it "
               "runs full programs like Microsoft Office, browsers, photo editors and games anywhere. The main "
               "choices are Windows laptops, Apple's MacBooks and Google's cheaper Chromebooks."]},
    {"id": "desktop",
     "types": ["The main types are tower PCs (the classic box, easiest to upgrade, from Dell, HP and Lenovo or custom-"
                "built for gaming), all-in-ones with the computer built into the screen like the iMac, mini PCs such as "
                "the Mac mini that fit in one hand, and powerful workstations for video editing and 3D work."],
     "names": ["desktop", "desktop computer", "desktop pc", "all in one computer", "all in one pc", "imac",
               "mac mini", "tower pc", "home computer", "family computer"],
     "popular": ["Popular desktops are Apple's iMac (an all-in-one with a great screen) and the compact Mac mini, "
                 "HP and Dell all-in-ones, and towers from Dell, HP and Lenovo, which are easier to upgrade. Aim for "
                 "16 GB of RAM and a 512 GB SSD for everyday use; gamers should look for a dedicated NVIDIA GeForce "
                 "RTX or AMD Radeon graphics card."],
     "about": ["A desktop computer sits on your desk with a separate monitor, keyboard and mouse (or a built-in "
               "screen on an all-in-one like the iMac). It gives you more power for the money than a laptop, a "
               "bigger screen and easy upgrades, which suits home offices, gaming and video editing."]},
    {"id": "gaming_pc",
     "names": ["gaming pc", "gaming computer", "gaming laptop", "gaming rig", "gaming desktop"],
     "about": ["A gaming PC is a computer built to run games smoothly, mainly thanks to a powerful graphics card "
               "(GPU), plus a fast processor, plenty of RAM and a high refresh-rate screen. It plays games from "
               "Steam and other stores, often with better graphics than consoles, and doubles as a computer for "
               "streaming, video editing and work."],
     "choose": ["The graphics card matters most for gaming: an NVIDIA GeForce RTX 60-class card, such as an RTX "
                "4060 or 5060, or an AMD Radeon equivalent handles most games smoothly at 1080p, and a 70-class card "
                "suits 1440p. Pair it with a recent Intel Core i5 or AMD Ryzen 5 or better, 16 to 32 GB of RAM, a 1 "
                "TB SSD and a high refresh-rate screen (144 Hz or more)."],
     "popular": ["Popular gaming laptops are the ASUS ROG and TUF, Lenovo Legion, MSI, Razer Blade and Alienware "
                 "lines; for desktops, prebuilt towers from Alienware, HP Omen, Lenovo Legion and CyberPowerPC, or "
                 "building your own for the best value. Look for an NVIDIA GeForce RTX or AMD Radeon graphics card "
                 "and 16 GB of RAM or more."]},
    {"id": "chromebook",
     "tips": ["Enjoy it! Sign in with your Google account and everything from Chrome, Gmail and Drive syncs over. "
               "Install the Android apps you need from the Play Store, pin your favorite web apps to the shelf, and "
               "note its update expiry date in Settings, About ChromeOS."],
     "names": ["chromebook", "chrome book", "chromeos", "chrome os"],
     "about": ["A Chromebook is a laptop that runs Google's ChromeOS instead of Windows or macOS. It's built around "
               "the Chrome browser and web apps like Google Docs, Gmail and YouTube, also runs Android apps, starts "
               "in seconds and updates itself with built-in virus protection. They're cheap and great for "
               "students and browsing, but can't run full programs like Photoshop or most PC games."],
     "popular": ["Well-reviewed Chromebooks include the Lenovo IdeaPad Flex and Duet, Acer Chromebook Plus and "
                 "Spin, ASUS Chromebook Plus and HP Chromebook x360. Look for the Chromebook Plus label, which means "
                 "at least 8 GB of RAM and a faster chip, and check how many years of updates are left."]},
    {"id": "tablet",
     "types": ["The main types are Apple's iPads (iPad, iPad mini, iPad Air and iPad Pro), Android tablets like "
                "Samsung's Galaxy Tab and Lenovo's Tab series, Windows 2-in-1s such as the Microsoft Surface Pro that "
                "double as laptops, Amazon's low-cost Fire tablets, and kids' tablets with sturdy cases. E-readers like "
                "the Kindle are a simpler kind made just for reading."],
     "tips": ["Enjoy it! Sign in with your Apple or Google account so apps and photos sync, turn on automatic "
               "updates and backups, and set up Screen Time or Family Link if kids will use it. A case with a stand "
               "makes it much nicer for watching videos and video calls."],
     "names": ["tablet", "ipad", "ipad air", "ipad pro", "ipad mini", "android tablet", "galaxy tab",
               "samsung tablet", "samsung galaxy tab", "fire tablet", "amazon fire", "kindle fire", "drawing tablet",
               "kids tablet"],
     "about": ["A tablet is a lightweight touchscreen computer, bigger than a phone, that's great for reading, "
               "streaming, video calls, browsing, drawing with a stylus and kids' games, with all-day battery life. "
               "With a keyboard case it handles email and light documents, though a laptop is still better for "
               "heavy typing and full programs."],
     "popular": ["The Apple iPad is the most popular tablet, from the basic iPad to the iPad Air and iPad Pro, with "
                 "the iPad mini for a smaller size. On Android, Samsung's Galaxy Tab S series is the best alternative "
                 "and the Galaxy Tab A is cheaper, while Amazon's Fire tablets are the budget pick for reading, "
                 "streaming and kids."],
     "choose": ["Pick the system first: an iPad if you use an iPhone, a Samsung Galaxy Tab if you're on Android, or "
                "an Amazon Fire for cheap streaming and reading. Then choose the size (8 inches for reading in bed, "
                "11 to 13 inches for movies, drawing and work), at least 128 GB of storage if you download shows, "
                "and whether you'll want a stylus or keyboard case."]},
    {"id": "e_reader",
     "tips": ["Happy reading! Borrow e-books free from your library with Libby or OverDrive, send documents and "
               "articles to it by email, and set the font size and warm light for reading in bed. The battery lasts "
               "weeks, so you'll only need to charge it now and then."],
     "names": ["e reader", "ereader", "e book reader", "ebook reader", "kindle", "kindle paperwhite", "kobo",
               "e ink", "eink", "e ink reader"],
     "not": ["kindle fire", "fire tablet"],
     "about": ["An e-reader is a device built just for reading e-books, with an E Ink screen that looks like paper: "
               "no glare in sunlight, easy on the eyes and a battery that lasts weeks. It holds thousands of books, "
               "and most have a warm front light for reading in bed. The Amazon Kindle Paperwhite and Kobo Clara "
               "and Libra are the most popular."],
     "popular": ["The most popular e-readers are Amazon's Kindle and Kindle Paperwhite (the best all-rounder, "
                 "waterproof with a warm light), the Kindle Scribe for writing notes, and Kobo's Clara and Libra, "
                 "which read more file formats and borrow library books through OverDrive. The Kindle Colorsoft and "
                 "Kobo Libra Colour add a colour screen for comics."]},
    {"id": "monitor",
     "types": ["Monitors differ mainly by panel: IPS for accurate color and wide viewing angles, VA for deep contrast, "
                "TN for cheap, fast gaming, and OLED for perfect blacks. Beyond that, there are ultrawide and curved "
                "monitors, 4K monitors for sharp detail, high-refresh gaming monitors (144 Hz and up), and portable USB-C"
                " monitors to pair with a laptop."],
     "names": ["monitor", "computer monitor", "computer screen", "external monitor", "gaming monitor",
               "pc monitor", "second monitor", "external display"],
     "not": ["monitor my", "monitor your", "monitor his", "monitor her", "monitor their"],
     "choose": ["For everyday work, a 27-inch monitor at 1440p (QHD) is the sweet spot: sharp text and room for two "
                "windows side by side, while 24 inches at 1080p is fine on a budget. Gamers should look for 144 Hz "
                "or faster, photo editors for good colour accuracy (100% sRGB), and laptop users for a USB-C port "
                "that also charges the laptop."],
     "popular": ["Reliable monitor brands are Dell (the UltraSharp line for work), LG, Samsung, ASUS and BenQ, with "
                 "AOC and Acer for good budget picks. For gaming, look at LG UltraGear, Samsung Odyssey and ASUS "
                 "ROG; a 27-inch 1440p screen is the sweet spot for most people."]},
    {"id": "printer",
     "types": ["The main types are inkjet printers (cheap to buy and good for color photos, but ink is pricey), laser "
                "printers (fast and cheap per page, best for lots of black-and-white documents), ink tank printers like "
                "Epson EcoTank and Canon MegaTank with refillable bottles, all-in-ones that also scan and copy, compact "
                "photo printers, and 3D printers that build plastic objects."],
     "names": ["printer", "home printer", "inkjet printer", "laser printer", "all in one printer", "photo printer",
               "ink tank printer"],
     "not": ["3d printer", "3d printing", "3d printers"],
     "popular": ["Brother laser printers are favorites for cheap, reliable black-and-white documents. For colour "
                 "and photos, Epson's EcoTank and Canon's MegaTank printers use refillable ink tanks that cost far "
                 "less per page than cartridges, and HP's OfficeJet and LaserJet lines are common in home offices."],
     "choose": ["Choose by what you print: a mono laser printer (such as a Brother) is cheapest per page and never "
                "dries out if you mostly print documents, while an ink-tank printer like an Epson EcoTank or Canon "
                "MegaTank is best for colour and photos. Check the cost of replacement ink or toner, not just the "
                "printer price, and get Wi-Fi so you can print from your phone."]},
    {"id": "printer_3d",
     "names": ["3d printer", "3d printing", "three d printer"],
     "about": ["A 3D printer builds objects layer by layer, usually by melting plastic filament (PLA is the easiest "
               "to start with) from a digital design you download from sites like Printables or Thingiverse or "
               "make yourself. People use them for replacement parts, organisers, cosplay, toys and prototypes."],
     "popular": ["Popular beginner 3D printers are the Bambu Lab A1 and A1 mini (fast and almost plug-and-play), "
                 "the Prusa MK4 and Mini, known for reliability, and Creality's Ender 3 series as the budget "
                 "classic. Start with PLA filament and free designs from Printables or Thingiverse."]},
]

PAIRS = [
    {"id": "computers.gaming_vs_regular",
     "a": ["@gaming_pc"],
     "b": ["regular", "normal", "ordinary", "standard", "everyday", "office", "@desktop", "@laptop", "non gaming"],
     "answers": ["A gaming PC has a powerful dedicated graphics card (an Nvidia GeForce RTX or AMD Radeon), a faster "
                 "processor, 16 to 32 GB of RAM, a fast SSD and stronger cooling, so it runs demanding games smoothly "
                 "at high settings. A regular PC relies on the graphics built into its processor, which is plenty "
                 "for browsing, office work and streaming but struggles with modern 3D games."]},
    {"id": "computers.mac_vs_pc",
     "a": ["mac", "macs", "macbook", "macbooks", "macos", "apple laptop", "apple computer", "imac"],
     "b": ["pc", "pcs", "windows", "windows laptop", "windows pc", "windows computer"],
     "not": ["mac and cheese", "mac n cheese", "window cleaning", "clean windows", "clean my windows",
             "cleaning windows", "replacement windows", "double glazed", "window frames"],
     "answers": ["Macs run macOS, which is polished, secure and works smoothly with iPhones, and MacBooks have "
                 "excellent battery life and build quality. Windows PCs cost less at every level, come from many "
                 "brands, and are better for gaming and some specialist software. Choose a Mac if you're in the "
                 "Apple world and want it to just work; choose Windows for more choice, gaming or a lower price."]},
    {"id": "computers.laptop_vs_desktop",
     "a": ["@laptop", "@chromebook", "laptop", "laptops"], "b": ["@desktop", "desktop", "desktops"],
     "answers": ["A laptop is portable, with the screen, keyboard and battery built in, so you can work anywhere. A "
                 "desktop gives you more power for the money, a bigger screen and easy upgrades or repairs, which "
                 "suits gaming, video editing or a fixed home office. If you need to move around, get a laptop; if "
                 "it will stay on one desk, a desktop is better value."]},
    {"id": "computers.laptop_vs_tablet",
     "a": ["@laptop", "@chromebook", "laptop", "laptops", "computer"], "b": ["@tablet", "tablet", "tablets", "ipad"],
     "answers": ["A laptop is better for typing, multitasking and full programs like Microsoft Office, coding tools "
                 "or video editors. A tablet is lighter, cheaper and better for reading, streaming, drawing and "
                 "casual browsing, and with a keyboard case it can handle email and light documents. If you write a "
                 "lot for work or school, choose a laptop; for entertainment and portability, a tablet."]},
    {"id": "computers.chromebook_vs_laptop",
     "a": ["@chromebook"], "b": ["@laptop", "windows", "macbook", "regular laptop", "normal laptop"],
     "answers": ["A Chromebook runs Google's ChromeOS and lives in the Chrome browser and web apps like Google Docs, "
                 "so it's cheap, fast to start, low-maintenance and great for school and browsing. A Windows laptop "
                 "or MacBook runs full desktop programs, such as Microsoft Office apps, Photoshop, video editors and "
                 "games, and works offline better. If you mostly use the web, a Chromebook is plenty."]},
    {"id": "computers.kindle_vs_tablet",
     "a": ["@e_reader"], "b": ["@tablet", "ipad", "tablet"],
     "answers": ["A Kindle or other e-reader has an E Ink screen that looks like paper, so it's easier on the eyes "
                 "for long reading, works in bright sunlight and lasts weeks per charge, but it mainly does books. "
                 "An iPad or other tablet has a bright colour screen for comics, magazines, video, apps and "
                 "browsing, but it's heavier, glares outdoors and needs charging daily. For mostly reading, choose "
                 "the e-reader."]},
    {"id": "computers.kindle_vs_book",
     "a": ["@e_reader", "e book", "e books", "ebook", "ebooks"],
     "b": ["paper book", "paper books", "physical book", "physical books", "printed book", "printed books",
           "real book", "real books", "paperback", "paperbacks", "hardcover", "print books"],
     "answers": ["An e-reader holds thousands of books in something lighter than one paperback, lets you adjust "
                 "the text size, look up words and buy or borrow books instantly, and e-books are often cheaper. "
                 "Paper books need no charging, are easy to flip through, lend and resell, and many people remember "
                 "what they read a little better. Lots of readers use both: e-books for travel, paper at home."]},
    {"id": "computers.kindle_vs_kobo",
     "a": ["kindle", "kindles"], "b": ["kobo", "kobos", "nook"],
     "answers": ["A Kindle ties you to Amazon's huge store, Kindle Unlimited and Audible, with polished hardware like "
                 "the Paperwhite. A Kobo reads more formats, such as EPUB from other shops, and has library borrowing "
                 "through OverDrive built in, which suits people who buy from different stores or borrow a lot. Both "
                 "have glare-free E Ink screens, warm lights and weeks of battery."]},
    {"id": "computers.ssd_vs_hdd",
     "a": ["ssd", "ssds", "solid state drive", "solid state"], "b": ["hdd", "hdds", "hard drive", "hard drives",
                                                                     "hard disk", "hard disk drive"],
     "answers": ["An SSD (solid-state drive) stores data on flash chips with no moving parts, so it's several "
                 "times faster, quieter, lighter and tougher than a hard disk drive (HDD), which uses spinning "
                 "platters. HDDs are much cheaper per terabyte, which makes them good for backups and big media "
                 "libraries. For the drive your computer runs from, always choose an SSD."]},
    {"id": "computers.inkjet_vs_laser",
     "a": ["inkjet", "inkjet printer", "ink jet"], "b": ["laser", "laser printer"],
     "answers": ["Inkjet printers spray liquid ink, so they're cheap to buy and great for colour photos, but "
                 "cartridges are expensive and can dry out if you rarely print. Laser printers use toner powder: "
                 "they cost more up front but print text fast, sharp and much cheaper per page, and toner doesn't "
                 "dry out. For mostly documents, choose a laser; for photos, an inkjet or an ink-tank model like an "
                 "Epson EcoTank."]},
    {"id": "computers.ipad_vs_galaxy_tab",
     "a": ["ipad", "ipads"], "b": ["galaxy tab", "samsung tablet", "android tablet", "fire tablet", "amazon fire"],
     "answers": ["The iPad has the biggest choice of tablet apps, smooth performance and long software support, and "
                 "it works best alongside an iPhone or Mac. Samsung's Galaxy Tab S models match it on screens, often "
                 "include the S Pen stylus in the box and suit Android users, while Amazon Fire tablets are much "
                 "cheaper but limited mostly to Amazon's apps and media."]},
]

FACETS = [
    {"id": "computers.ram_upgrade",
     "any": ["upgrade", "upgrading", "add more", "add ram", "adding ram", "install", "installing", "put in", "swap",
             "replace", "replacing", "expand", "increase"],
     "also": [["ram", "memory"], ["myself", "yourself", "on my own", "diy", "can i", "can you", "is it possible",
                                  "how do i", "how to", "how can i", "is it hard", "is it easy", "is it worth"],
              _COMPUTERS],
     "not": ["ram truck", "dodge ram", "sheep", "goat", "phone", "iphone", "storage", "ssd", "hard drive", "brain",
             "memory card*", "sd card*"],
     "answers": ["Usually yes on desktops and many Windows laptops: look up your model's RAM type (DDR4 or DDR5) and "
                 "maximum with Crucial's System Scanner or the manual, buy a matching stick, and it's a few screws "
                 "and a firm click into the slot. Many thin laptops and all recent MacBooks have memory soldered to "
                 "the board, though, so check that yours has a free or removable slot first."]},
    {"id": "computers.ram",
     "any": ["ram", "gb of memory", "memory do i need", "how much memory", "16gb", "16 gb", "8gb", "8 gb", "32gb",
             "32 gb"],
     "also": [_COMPUTERS + ["@smartphone", "@tablet", "gaming", "editing", "memory", "programs", "browser tabs",
                            "multitasking", "how much"]],
     "not": ["ram truck", "dodge ram", "sheep", "goat", "rams", "battering ram", "storage", "ssd", "hard drive"] + USAGE,
     "answers": ["RAM is your computer's short-term working memory, holding the apps and browser tabs you have open "
                 "right now. For browsing, email and office work, 8 GB is the minimum and 16 GB is the comfortable "
                 "choice that will last for years; go for 32 GB if you edit video, run heavy design software or play "
                 "demanding games."]},
    {"id": "computers.storage",
     "any": ["how much storage", "storage do i need", "how big a hard drive", "how big of a hard drive",
             "how many gb", "how many gigabytes", "how much space", "256gb", "256 gb", "512gb", "512 gb", "1tb",
             "1 tb", "storage space", "hard drive size", "ssd size"],
     "also": [_COMPUTERS],
     "answers": ["For a laptop, 256 GB is the bare minimum, 512 GB is the comfortable choice for most people, and "
                 "1 TB suits big photo and video libraries or games, which can take 100 GB each. If you keep files "
                 "in the cloud (OneDrive, Google Drive, iCloud), you can get by with less, and an external SSD is a "
                 "cheap way to add more later."]},
    {"id": "computers.processor",
     "any": ["processor", "processors", "cpu", "chip", "chipset", "intel or amd", "intel vs amd", "core i5",
             "core i7", "ryzen"],
     "also": [_COMPUTERS],
     "not": ["potato chip", "chips"] + USAGE,
     "answers": ["The processor (CPU) is the computer's brain, and for everyday use any recent mid-range chip is "
                 "plenty: an Intel Core Ultra 5 or Core i5, an AMD Ryzen 5, or Apple's M-series in a Mac. Step up to "
                 "a Core i7, Ryzen 7 or M-series Pro for video editing or heavy multitasking; for gaming, the "
                 "graphics card matters even more than the CPU."]},
    {"id": "computers.laptop_student",
     "any": ["college", "university", "student", "students", "school", "schoolwork", "homework", "studying",
             "uni", "class", "classes"],
     "also": [["@laptop", "@chromebook", "@tablet"]],
     "intent": ["popular", "choose"],
     "answers": ["For school or college, a light laptop with all-day battery matters most: a MacBook Air, Lenovo "
                 "ThinkPad or Yoga, HP Envy or Dell Inspiron with 16 GB of RAM and a 512 GB SSD will last through "
                 "your degree. A Chromebook is a cheap option if you mostly use Google Docs and the web. Check "
                 "student discounts from Apple, Microsoft, Dell and HP before you buy."]},
    {"id": "computers.laptop_budget",
     "any": ["cheap", "budget", "affordable", "inexpensive", "low cost", "on a budget", "under 500", "under 300",
             "under 400", "not too expensive", "do not want to spend"],
     "also": [["@laptop", "@chromebook"]],
     "intent": ["popular", "choose"],
     "answers": ["For a good budget laptop, look at the Acer Aspire 5 or Swift Go, Lenovo IdeaPad Slim, ASUS "
                 "Vivobook or HP Pavilion, and aim for at least 8 GB of RAM (16 GB if you can), a 256 GB or larger "
                 "SSD and a 1080p screen. If you mostly browse and use Google Docs, a Chromebook Plus gives you more "
                 "for less, and refurbished MacBook Airs are great value too."]},
    {"id": "computers.laptop_gaming",
     "any": ["gaming", "games", "gamer", "play games", "fortnite", "minecraft", "steam"],
     "also": [["@laptop", "@desktop"]],
     "intent": ["popular", "choose"],
     "answers": ["For a gaming laptop, the graphics card matters most: an NVIDIA GeForce RTX 60-class card, such as "
                 "an RTX 4060 or 5060, runs most games smoothly at 1080p. Add 16 GB of RAM, a 1 TB SSD and a 144 Hz or "
                 "faster screen. Popular lines are ASUS ROG and TUF, Lenovo Legion, MSI and Razer Blade; expect "
                 "shorter battery life and more weight than a regular laptop."]},
    {"id": "computers.editing_machine",
     "any": ["video editing", "edit videos", "editing videos", "edit video", "photo editing", "edit photos",
             "editing photos", "edit my photos", "graphic design", "music production", "produce music",
             "premiere", "final cut", "davinci", "photoshop", "lightroom", "content creation"],
     "also": [["@laptop", "@desktop", "@gaming_pc", "computer", "computers", "pc", "mac", "macbook"]],
     "intent": ["popular", "choose"],
     "answers": ["For photo and video editing, the MacBook Pro with an M-series Pro chip is the favorite: fast, quiet "
                 "and with a superb screen; on Windows, look at the Dell XPS, ASUS ProArt or Zenbook Pro, or a "
                 "creator laptop with an NVIDIA RTX card. Aim for 32 GB of RAM (16 GB for photos only), a 1 TB SSD and "
                 "a colour-accurate screen."]},
    {"id": "computers.ipad_as_laptop",
     "any": ["as a laptop", "instead of a laptop", "replace my laptop", "replace a laptop", "laptop replacement",
             "replacement for my laptop", "replace my computer", "instead of a computer"],
     "also": [["@tablet"]],
     "answers": ["For many people, yes: an iPad Air or Pro with a keyboard case and trackpad handles email, documents, "
                 "browsing, video calls and even photo editing, and Samsung's Galaxy Tab S has a desktop-style DeX "
                 "mode. It still falls short for full desktop apps, coding, heavy multitasking and file management, so "
                 "check that the apps you rely on exist on the tablet first."]},
    {"id": "computers.tablet_kids",
     "any": ["kid", "kids", "child", "children", "toddler", "son", "daughter", "grandkids", "grandchildren"],
     "also": [["@tablet"]],
     "intent": ["popular", "choose", "about"],
     "answers": ["For kids, Amazon's Fire Kids tablets are the favorite: a tough bumper case, a two-year worry-free "
                 "guarantee, a year of Amazon Kids+ content and strong parental controls. A basic iPad in a "
                 "protective case is the step up, using Screen Time to set limits and approve app downloads."]},
    {"id": "computers.tablet_drawing",
     "any": ["drawing", "draw", "sketch", "sketching", "digital art", "illustration", "procreate", "art"],
     "also": [["@tablet"]],
     "intent": ["popular", "choose"],
     "answers": ["For digital art, the iPad with an Apple Pencil and the Procreate app is the most popular setup, "
                 "and the iPad Air is the sweet spot. On Android, the Samsung Galaxy Tab S series includes an S Pen "
                 "in the box. If you'd rather draw on your computer, a Wacom or XP-Pen pen tablet is a cheaper "
                 "option."]},
]
