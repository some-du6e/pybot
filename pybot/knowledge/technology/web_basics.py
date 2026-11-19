"""Web and computer basics people ask about in passing: what a 404 or a 500 error means, what a server
does, 2.4 vs 5 GHz Wi-Fi, which countries censor the internet and what's blocked in China, what clearing
the cache or cookies does, punch cards, ENIAC and antivirus on a Mac. Wi-Fi, browsers and HTTP primers
live in internet.py, security in security.py, computer history in computer_history.py."""

WEB = ["website", "websites", "page", "pages", "link", "links", "site", "sites", "browser", "url", "web", "clicked",
       "click", "online", "internet", "error", "mean", "means", "meaning"]
CENSOR = ["censor", "censors", "censorship", "censored", "block websites", "blocks websites",
          "block* the most websites", "block* the most sites", "block* the most content", "block* the most internet",
          "blocked websites", "block the internet", "blocks the internet", "great firewall", "internet freedom",
          "banned websites", "ban websites", "restrict the internet", "restricted internet", "internet restrictions"]

ENTRIES = [
    {"id": "technology.web_basics.error_404",
     "any": ["404", "error 404", "404 error", "page not found", "404 not found"],
     "not": ["area code", "phone number", "atlanta", "call", "calls", "calling"],
     "answers": ["A 404 means the website is working but the page you asked for isn't there: the link is old or "
                 "mistyped, or the page was moved or deleted. Check the address for typos, try the site's home page "
                 "or search box, or paste the link into the Wayback Machine (web.archive.org) to see an older copy."],
     "ask": ""},
    {"id": "technology.web_basics.server_error",
     "any": ["500 error", "error 500", "internal server error", "502 error", "error 502", "bad gateway",
             "503 error", "error 503", "service unavailable", "gateway timeout"],
     "also": [WEB + ["computer", "laptop", "phone", "device", "wrong", "fix", "my end", "my side"]],
     "weight": 0.15,
     "answers": ["A 500, 502 or 503 error means the problem is on the website's end, not yours: its server crashed, "
                 "is overloaded or is down for maintenance. There's nothing to fix on your device, so wait a few "
                 "minutes and reload; if it lasts, check the site's social media or a status page like "
                 "downdetector.com to see whether others have the same problem."],
     "ask": ""},
    {"id": "technology.web_basics.server",
     "any": ["server", "servers", "web server", "web servers"],
     "also": [["what is", "what does", "what do", "what are", "how does", "how do", "mean", "means", "actually",
               "explain", "purpose", "used for", "job"]],
     "not": ["restaurant", "restaurants", "waiter", "waitress", "waiting tables", "tip", "tips", "tipping", "tennis",
             "volleyball", "badminton", "pickleball", "serve", "serving", "food", "bartender", "hostess", "shift",
             "shifts", "discord", "minecraft", "server error", "500", "502", "503", "jury", "process server"],
     "answers": ["A server is a computer that runs around the clock to send websites, email, files or apps to other "
                 "computers over a network. When you open a website, your browser asks the site's server for the "
                 "page and it sends it back, and the same happens when you stream a show or save to the cloud. Most "
                 "servers sit in big data centers, but any computer that shares things this way can act as one."],
     "ask": ""},
    {"id": "technology.web_basics.wifi_bands",
     "any": ["2 4 ghz", "2 4ghz", "5 ghz", "5ghz", "6 ghz", "6ghz", "dual band", "tri band", "wifi band",
             "wi fi band", "wifi bands", "wi fi bands", "frequency band", "band steering"],
     "not": ["phone signal", "5g", "radio station", "cell tower"],
     "answers": ["2.4 GHz reaches farther and gets through walls better but is slower and more crowded, while 5 GHz "
                 "is much faster with less interference but has a shorter range; 6 GHz (Wi-Fi 6E and 7) is faster "
                 "still, at shorter range again. Use 5 GHz for streaming, gaming and video calls near the router, and "
                 "2.4 GHz for far rooms and smart-home gadgets, many of which only support it."],
     "ask": ""},
    {"id": "technology.web_basics.censorship_countries",
     "any": CENSOR,
     "also": [["country", "countries", "where", "which", "nations", "governments", "worst", "most", "strictest"]],
     "not": ["china", "chinese", "school", "work", "parental", "kid", "kids", "child", "children", "router",
             "book", "books", "movie", "movies", "tv", "art", "speech"],
     "weight": 0.1,
     "answers": ["North Korea, China, Iran, Myanmar and Russia have the tightest controls, and Freedom House ranks "
                 "China and Myanmar as the least free online. China's Great Firewall blocks Google, YouTube, "
                 "Facebook, Instagram, WhatsApp and Wikipedia, while countries such as Turkmenistan, Saudi Arabia "
                 "and Cuba also filter the web heavily, and many others cut access during protests or elections."],
     "ask": ""},
    {"id": "technology.web_basics.china_blocked",
     "any": ["china", "chinese", "beijing", "shanghai", "shenzhen", "guangzhou", "great firewall"],
     "also": [["blocked", "block", "blocks", "banned", "ban", "censored", "censorship", "not work", "will not work",
               "work there", "not be able to use", "can not use", "able to use", "vpn", "vpns", "firewall", "apps",
               "websites", "google", "gmail", "whatsapp", "instagram", "facebook", "youtube", "social media",
               "internet", "wifi", "wi fi", "esim", "sim card"]],
     "not": ["made in china", "china cabinet", "china plates", "fine china", "china set", "chinese food",
             "restaurant", "takeout", "take out", "recipe", "recipes", "new year", "zodiac", "dragon", "history",
             "dynasty", "great wall", "learn chinese", "mandarin", "cantonese", "language", "tariff", "tariffs",
             "shipping", "aliexpress", "temu", "shein"],
     "weight": 0.1,
     "answers": ["Google (with Gmail, Maps and YouTube), Facebook, Instagram, WhatsApp, X and Wikipedia are blocked "
                 "by China's Great Firewall, and Netflix and ChatGPT aren't available. People there use WeChat for "
                 "messages and payments, Alipay, Baidu for search and maps, and Weibo and Douyin, so set up WeChat "
                 "and Alipay before going. A roaming eSIM from home or a VPN reaches blocked sites, though VPNs "
                 "sit in a legal gray area."],
     "ask": ""},
    {"id": "technology.web_basics.cache_cookies",
     "any": ["cache", "cached", "cookies", "browsing data", "browser data", "browser history"],
     "also": [["log me out", "logged out", "log out", "sign me out", "signed out", "lose my", "will it delete",
               "what happens", "what does", "should i", "worth it", "difference", "speed up", "faster", "slow",
               "slower", "safe to", "is it bad", "do i need to", "how often", "will i lose"]],
     "not": ["baking", "bake", "recipe", "recipes", "chocolate chip", "oven", "dough", "eat", "eating", "accept",
             "accepting", "allow cookies", "cookie banner", "cookie banners", "cookie pop up", "cookie popups"],
     "answers": ["Clearing the cache only deletes saved copies of pages and images, so it's safe and can fix "
                 "glitches, though sites load a little slower at first. Clearing cookies signs you out of most "
                 "sites and resets their settings, but saved passwords stay unless you tick that box too. If the "
                 "browser keeps slowing down, clear the cache first and remove extensions you don't use."],
     "ask": ""},
    {"id": "technology.web_basics.punch_cards",
     "any": ["punch card", "punch cards", "punched card", "punched cards", "punchcard", "punchcards"],
     "not": ["time clock", "clock in", "clocking in", "loyalty", "coffee", "rewards"],
     "answers": ["A punch card was a stiff paper card with 80 columns, and each column's pattern of punched holes "
                 "stood for one letter or digit. Programmers typed their code on a keypunch machine, one line per "
                 "card, and a card reader sensed the holes with metal brushes or light to feed the program and data "
                 "into the computer. A big program filled boxes of cards, so dropping one was a disaster."],
     "ask": ""},
    {"id": "technology.web_basics.eniac",
     "any": ["eniac"],
     "answers": ["ENIAC, finished in 1945 at the University of Pennsylvania, filled a room about 30 by 50 feet, "
                 "weighed around 30 tons and used nearly 18,000 vacuum tubes. It could do about 5,000 additions a "
                 "second, far slower than a cheap calculator today, and was built to work out artillery tables for "
                 "the US Army."],
     "ask": ""},
    {"id": "technology.web_basics.mac_antivirus",
     "any": ["antivirus", "anti virus", "virus protection", "malware protection", "virus", "viruses", "malware",
             "virus scanner", "norton", "mcafee"],
     "also": [["mac", "macs", "macbook", "macbooks", "imac", "macos", "mac os", "apple computer", "apple laptop"]],
     "not": ["windows", "pc", "iphone", "ipad", "android"],
     "weight": 0.1,
     "answers": ["Most Mac users don't need paid antivirus: macOS has built-in protection (XProtect scans for known "
                 "malware and Gatekeeper blocks unverified apps) that updates itself. Keep macOS updated, get apps "
                 "from the App Store or the developer's own site, and ignore \"your Mac is infected\" pop-ups. For a "
                 "second opinion, Malwarebytes for Mac has a free scanner."],
     "ask": ""},
]
