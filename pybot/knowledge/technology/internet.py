"""Internet basics: browsers, HTTP(S), IP addresses, DNS, Wi-Fi, routers, the cloud, cookies,
VPNs, censorship, connection types and speeds. Troubleshooting lives in troubleshooting.py and
safety in security.py. Hyphenated words arrive split: write "wi fi" as well as "wifi"."""

WIFI = ["wi fi", "wifi", "wireless internet", "wireless network"]
NETWORK = ["internet", "online", "web", "website", "websites", "browser", "browsers", "wi fi", "wifi",
           "network", "networks", "router", "computer", "computers", "phone", "phones", "device", "devices",
           "connection", "data"]

ENTRIES = [
    {"id": "technology.internet.web_browser",
     "any": ["browser", "browsers"],
     "answers": ["The big browsers are all free: Google Chrome (fast, with the most extensions, synced to your "
                 "Google account), Microsoft Edge (built into Windows, just as fast and lighter on memory), Apple "
                 "Safari (the quickest and most battery-friendly on Macs and iPhones) and Mozilla Firefox, which "
                 "with Brave is the best for privacy. Using the one that matches your phone keeps your bookmarks "
                 "and passwords in sync."]},
    {"id": "technology.internet.private_browsing",
     "any": ["incognito", "private browsing", "private window", "private tab", "inprivate"],
     "answers": ["Private or incognito mode stops your browser from saving your history, cookies and form entries "
                 "on that device once you close the window, which is handy on a shared computer. It does not hide "
                 "what you do from websites, your employer or your internet provider; for that you would need a "
                 "VPN."]},
    {"id": "technology.internet.clear_browsing_data",
     "any": ["clear", "clearing", "delete", "deleting", "erase", "wipe", "get rid of"],
     "also": [["cache", "cookies", "browsing history", "browser history", "search history", "browsing data",
               "internet history"]],
     "not": ["bake", "baking", "recipe", "oven", "jar"],
     "answers": ["In Chrome, Edge or Firefox press Ctrl+Shift+Delete (Cmd+Shift+Delete on a Mac) to open the "
                 "clear-data panel, choose a time range such as All time, tick cookies and cached files, and "
                 "confirm. On a phone it's in the browser's Settings under Privacy (for Safari on iPhone: "
                 "Settings > Safari > Clear History and Website Data). Clearing cookies signs you out of most "
                 "sites, so keep your passwords handy."]},
    {"id": "technology.internet.http_https",
     "any": ["http", "https", "hypertext"],
     "answers": ["HTTP (Hypertext Transfer Protocol) is the set of rules browsers and websites use to exchange "
                 "pages: your browser asks a server for a page and the server sends back the text, images and "
                 "code. HTTPS is the secure version that encrypts that traffic; the padlock in the address bar "
                 "shows it's on, so look for it before typing a password or card number."]},
    {"id": "technology.internet.ip_address",
     "any": ["ip address*", "ip addresses", "ipv4", "ipv6"],
     "answers": ["An IP address is the number that identifies a device on a network so data reaches the right "
                 "place, like a postal address for your computer (for example 192.168.1.10). Your router gives "
                 "each device at home a private one, and your internet provider gives your whole home one public "
                 "address, which you can see by searching \"what is my IP\"."]},
    {"id": "technology.internet.dns",
     "any": ["dns", "domain name system"],
     "answers": ["DNS (the Domain Name System) is the internet's phone book: it turns a name like google.com into "
                 "the numeric IP address computers use to find the site. Your internet provider runs one for you "
                 "by default, and switching to a public one such as Cloudflare (1.1.1.1) or Google (8.8.8.8) can "
                 "make browsing a little faster and more private."]},
    {"id": "technology.internet.url_domain",
     "any": ["url", "urls", "domain name", "domain names", "web address*", "website address*", "domain"],
     "also": [NETWORK + ["url", "urls", "domain name", "register", "buy", "own"]],
     "not": ["public domain", "domain of", "eminent domain"],
     "answers": ["A URL is a web page's full address, like https://www.example.com/news: \"https\" is the protocol, "
                 "example.com is the domain name, and /news is the page on that site. You can register your own "
                 "domain through a registrar such as Namecheap, Cloudflare or GoDaddy, usually for about $10 to "
                 "$20 a year."]},
    {"id": "technology.internet.wifi",
     "any": WIFI,
     "answers": ["Wi-Fi is the wireless link between your devices and your router: the router turns your internet "
                 "line into radio signals that phones, laptops and TVs pick up, usually within 30 meters or so "
                 "indoors. The 2.4 GHz band reaches farther through walls, while 5 GHz (and 6 GHz on newer Wi-Fi "
                 "6E and 7 routers) is faster but shorter-range."]},
    {"id": "technology.internet.wifi_vs_data",
     "any": ["mobile data", "cellular data", "cellular", "data plan", "4g", "5g", "lte", "ethernet"],
     "also": [WIFI],
     "not": ["protein", "gram", "grams", "sugar"],
     "answers": ["Wi-Fi connects you to the internet through a nearby router, usually your home or a cafe's "
                 "broadband, so it doesn't use your phone plan; mobile data (4G or 5G) comes from cell towers and "
                 "counts against your plan's allowance, but works almost anywhere. Phones switch to Wi-Fi "
                 "automatically when they know the network, and an Ethernet cable beats both for a steady, fast "
                 "connection at a desk."]},
    {"id": "technology.internet.router_modem",
     "any": ["router", "routers", "modem", "modems", "mesh wi fi", "mesh wifi", "mesh network*", "mesh system*"],
     "not": ["wood", "woodworking", "carpentry", "router bit*", "router table"],
     "answers": ["A modem connects your home to your internet provider's line (fiber, cable or DSL), and a router "
                 "shares that connection with your devices over Wi-Fi and Ethernet cables; many providers supply "
                 "one box that does both. If you buy your own, a Wi-Fi 6 router suits most homes, and a mesh "
                 "system such as Eero, Google Nest Wifi or TP-Link Deco covers bigger or multi-floor homes."]},
    {"id": "technology.internet.cloud",
     "any": ["the cloud", "cloud computing", "cloud storage", "cloud based", "cloud service", "cloud services",
             "icloud"],
     "not": ["rain", "weather", "sky", "cumulus", "storm"],
     "answers": ["\"The cloud\" means storage and software that run on big data centers owned by companies like "
                 "Google, Apple, Amazon and Microsoft, which you reach over the internet instead of keeping on your "
                 "own device. Photos in iCloud or Google Photos, files in Dropbox, Gmail and Netflix all live "
                 "there, so you can get to them from any device and don't lose them if your phone breaks."]},
    {"id": "technology.internet.cloud_storage_options",
     "any": ["cloud storage", "cloud service*", "online storage", "cloud backup*", "file storage",
             "store my files", "store files", "store my photos", "storage service*", "google drive", "dropbox",
             "onedrive", "icloud"],
     "also": [["popular", "best", "good", "option", "options", "recommend", "recommend*", "which", "what are",
               "free", "choose", "should i use", "compare", "difference", "better", "alternative*", "suggest*"]],
     "not": ["rain", "weather"],
     "answers": ["The big four are Google Drive (15 GB free, shared with Gmail and Google Photos), Apple iCloud "
                 "(5 GB free, best with an iPhone or Mac), Microsoft OneDrive (5 GB free, built into Windows and "
                 "Office) and Dropbox (2 GB free, very simple sharing). Paid plans start at a few dollars a month "
                 "for 100 GB or more, and the best pick is usually the one built into the devices you already "
                 "use."]},
    {"id": "technology.internet.cookies",
     "any": ["cookies", "cookie"],
     "also": [["website", "websites", "browser", "browsers", "online", "internet", "web", "accept", "tracking",
               "track", "tracked", "privacy", "pop up", "pop ups", "popup*", "consent", "third party", "banner*",
               "site", "sites", "block", "data", "computer", "phone"]],
     "not": ["clear", "clearing", "delete", "deleting", "erase", "wipe", "get rid of", "bake", "baking", "baked", "recipe", "recipes", "oven", "dough", "chocolate", "chip", "sugar",
             "butter", "flour", "eat", "eating", "jar", "cutter", "cutters", "decorat*", "frosting", "icing",
             "girl scout*", "biscuit*", "cookie sheet", "dessert*", "cake", "cakes", "bakery", "batch"],
     "answers": ["Cookies are small files a website saves in your browser to remember you: they keep you logged "
                 "in, hold your shopping cart and save your settings. Third-party cookies from ad companies also "
                 "follow you across sites to target ads. Accepting the necessary ones is fine; choose \"reject "
                 "all\" or \"necessary only\" on the banners if you'd rather not be tracked, and you can clear them "
                 "anytime in your browser's privacy settings."]},
    {"id": "technology.internet.vpn",
     "any": ["vpn", "vpns", "virtual private network*"],
     "answers": ["A VPN (virtual private network) encrypts your internet traffic and routes it through a server "
                 "somewhere else, so people on the same Wi-Fi and your internet provider can't see what you're "
                 "doing, and websites see the server's location instead of yours. It's most useful on public "
                 "Wi-Fi and when traveling; reputable choices include Proton VPN (which has a free plan), Mullvad "
                 "and NordVPN. Avoid unknown free VPNs, which often sell your data."]},
    {"id": "technology.internet.censorship",
     "any": ["censorship", "censor", "censors", "censored", "censoring", "blocked websites", "website blocking",
             "block websites", "blocks websites", "great firewall"],
     "also": [["internet", "online", "web", "website", "websites", "social media", "government", "governments",
               "country", "countries", "great firewall", "free speech", "search results"]],
     "not": ["movie*", "film*", "tv", "television", "song*", "lyrics", "book*", "kid*", "child*", "parental"],
     "answers": ["Internet censorship is when a government or organization controls what people can see or publish "
                 "online, by blocking websites, filtering search results, removing posts or cutting off access "
                 "altogether. China's \"Great Firewall\", which blocks Google, YouTube and Facebook, is the "
                 "best-known example, and schools and workplaces filter sites too. Many people get around it with "
                 "VPNs, although some countries restrict those as well."]},
    {"id": "technology.internet.what_is_internet",
     "any": ["what is the internet", "how does the internet work", "how does internet work",
             "how the internet works", "what exactly is the internet", "explain the internet",
             "how does the internet actually work"],
     "answers": ["The internet is a worldwide network of computers linked by cables (including undersea fiber), "
                 "cell towers and satellites. When you open a site, your device sends a request through your "
                 "internet provider, the data travels in small packets that each find their own route, and the "
                 "website's server sends back the page, which is reassembled on your screen in a fraction of a "
                 "second."]},
    {"id": "technology.internet.web_vs_internet",
     "any": ["world wide web", "www"],
     "answers": ["The internet is the global network of connected computers; the World Wide Web is one service "
                 "that runs on it, made of web pages linked together and opened in a browser. Email, video calls "
                 "and online games use the internet without being part of the web. Tim Berners-Lee invented the "
                 "web in 1989, while the internet itself grew out of ARPANET, started in 1969."]},
    {"id": "technology.internet.speed_needed",
     "any": ["mbps", "megabits", "gbps", "bandwidth", "internet speed*", "internet plan*", "download speed*",
             "upload speed*", "speed do i need", "how fast should my internet", "fast internet"],
     "not": ["slow", "slower", "slowly", "slowing", "keeps dropping", "drops"],
     "answers": ["For most homes 100 Mbps download is plenty: HD streaming uses about 5 Mbps per screen, 4K about "
                 "25, and a video call 3 to 4 Mbps each way. Go for 300 Mbps or more if several people stream, "
                 "game or work from home at once, and check the upload speed too if you post videos or are on "
                 "lots of calls."]},
    {"id": "technology.internet.connection_types",
     "any": ["fiber", "fibre", "broadband", "dsl", "cable internet", "satellite internet", "starlink",
             "5g home internet", "fixed wireless", "fiber optic*"],
     "also": [["internet", "connection", "provider", "providers", "plan", "plans", "broadband", "wi fi", "wifi",
               "starlink", "dsl", "speed", "speeds", "isp"]],
     "not": ["diet", "dietary", "food", "foods", "eat", "eating", "fruit*", "vegetable*", "nutrition", "digest*",
             "protein", "grams", "constipation", "yarn", "fabric", "clothing"],
     "answers": ["Fiber is the fastest and most reliable home internet, often 300 Mbps to over 1 Gbps with equally "
                 "fast uploads; cable comes next, usually 100 to 1,000 Mbps but slower uploads; DSL over phone "
                 "lines is slower still; and satellite (such as Starlink) or 5G home internet fills in where no "
                 "wired service reaches. If fiber is available at your address, it's usually the best value."]},
    {"id": "technology.internet.5g",
     "any": ["5g", "4g", "lte"],
     "not": ["protein", "fat", "fiber", "sugar", "carb", "carbs", "gram", "grams", "calorie*", "serving",
             "wi fi", "wifi", "home internet"],
     "answers": ["5G is the newest generation of mobile network. It's faster than 4G LTE (often 100 to 300 Mbps "
                 "versus 20 to 50) with less lag, so downloads, streaming and video calls on your phone are "
                 "quicker. You need a 5G phone and a plan that includes it; coverage is best in cities, and "
                 "elsewhere your phone simply falls back to 4G."]},
    {"id": "technology.internet.bluetooth",
     "any": ["bluetooth"],
     "answers": ["Bluetooth is a short-range wireless link, usually up to about 10 meters, that connects devices "
                 "directly without Wi-Fi: headphones, speakers, smartwatches, keyboards, car stereos. You pair a "
                 "device once from your phone or computer's Bluetooth settings while it's in pairing mode, and "
                 "after that it reconnects automatically when both are on and nearby."]},
    {"id": "technology.internet.search_engines",
     "any": ["search engine", "search engines"],
     "answers": ["A search engine finds web pages that match what you type. Google handles about 90% of searches "
                 "worldwide; Bing, DuckDuckGo (which doesn't track you), Yahoo and Ecosia (which funds tree "
                 "planting) are the main alternatives. Putting a phrase in quotes, or adding site: and a website "
                 "such as site:bbc.com, narrows the results a lot."]},
    {"id": "technology.internet.email_services",
     "any": ["email service*", "email provider*", "email account*", "email app*", "e mail service*",
             "e mail provider*", "email client*", "email address", "email platform*"],
     "also": [["popular", "best", "good", "option", "options", "recommend*", "which", "free", "new", "secure",
               "private", "suggest*", "should i use", "alternative*", "set up", "create", "open"]],
     "not": ["hacked", "spam", "phishing", "scam*", "write", "writing", "professional email"],
     "answers": ["Gmail is the most popular free email, with 15 GB of storage and strong spam filtering. "
                 "Outlook.com is a close second and works smoothly with Microsoft Office, iCloud Mail suits "
                 "iPhone and Mac users, and Proton Mail is the pick for privacy, with end-to-end encryption. All "
                 "are free to sign up for and have good phone apps."]},
    {"id": "technology.internet.dark_web",
     "any": ["dark web", "deep web", "darknet", "dark net"],
     "answers": ["The dark web is a small part of the internet that ordinary browsers can't reach: its sites need "
                 "special software such as the Tor browser and hide who runs and visits them. Journalists and "
                 "people living under censorship use it, but so do illegal markets selling stolen data, which is "
                 "why some services alert you if your email or passwords turn up there. The deep web is just "
                 "pages behind logins, like your email or bank account."]},
    {"id": "technology.internet.net_neutrality",
     "any": ["net neutrality", "internet neutrality"],
     "answers": ["Net neutrality is the principle that internet providers must treat all traffic equally, without "
                 "blocking, slowing down or charging extra for particular websites or apps. Supporters say it "
                 "keeps the internet open and fair to small sites; opponents say it limits how providers manage "
                 "and pay for their networks. The EU has it in law, while US rules have been adopted and repealed "
                 "several times."]},
    {"id": "technology.internet.choose_provider",
     "any": ["internet provider", "internet providers", "internet service provider*", "isp", "isps",
             "internet plan", "internet plans", "internet service"],
     "also": [["choose", "choosing", "pick", "best", "which", "switch", "switching", "new", "good", "compare",
               "cheaper", "recommend*", "look for", "should i get", "deal", "deals", "moving"]],
     "not": ["slow", "slower", "slowly", "keeps dropping", "drops", "disconnect*"],
     "answers": ["Start by checking which providers serve your exact address (in the US, the FCC's broadband map "
                 "or BroadbandNow list them). Favor fiber if it's offered, compare upload speeds and data caps, "
                 "not just the headline download speed, and ask what the price becomes after the promotional "
                 "period ends. 100 to 300 Mbps covers most households."]},
    {"id": "technology.internet.build_website",
     "any": ["build a website", "create a website", "make a website", "start a website", "set up a website",
             "my own website", "website builder*", "build my website", "create my website", "make my website",
             "build a site", "personal website", "build websites", "make websites", "website for my",
             "website for our", "own site", "design a website", "designing a website", "building a website",
             "making a website", "creating a website"],
     "answers": ["The easiest route is a website builder such as Squarespace, Wix or WordPress.com: pick a "
                 "template, drag in your text and photos, and publish, usually for $15 to $30 a month with a domain "
                 "name included. For an online shop, Shopify is built for selling. If you'd rather code it "
                 "yourself, learn HTML and CSS and host the site free on GitHub Pages."]},
    {"id": "technology.internet.how_email_works",
     "any": ["how does email work", "how email works", "how do emails work", "how does e mail work",
             "email actually work", "emails actually work", "how email actually works", "how does an email get",
             "where do emails go"],
     "answers": ["When you hit send, your email app hands the message to your provider's mail server, which looks "
                 "up the recipient's domain (the part after the @) and passes the message across the internet to "
                 "their provider's server. It waits there until their app downloads it, with spam and virus "
                 "filters checking it along the way, and the whole trip usually takes a few seconds."]},
    {"id": "technology.internet.how_search_works",
     "any": ["search engine", "search engines", "google search", "google"],
     "also": [["how does", "how do", "how it works", "how they work", "work", "works", "rank", "ranks", "ranking",
               "decide", "decides", "results"]],
     "not": ["google drive", "google docs", "google sheets", "google home", "google photos", "google maps",
             "google meet", "google pixel", "pixel", "nest", "chromecast", "google tv", "account", "seo",
             "my business", "my website", "my site"],
     "answers": ["A search engine sends automated programs called crawlers to read billions of web pages and stores "
                 "what they find in a giant index. When you search, it pulls the matching pages from that index "
                 "in a fraction of a second and ranks them by how well they match your words, how trustworthy the "
                 "site is and how many other sites link to it, which is why the top results are usually the most "
                 "useful."]},
    {"id": "technology.internet.email_inbox",
     "any": ["organize my email", "organize my emails", "organize my inbox", "organizing my inbox", "inbox zero",
             "clean up my inbox", "clean my inbox", "manage my email", "manage my emails", "managing email",
             "managing my email", "email overload", "too many emails", "overflowing inbox", "inbox is overflowing",
             "inbox is full", "organise my inbox", "organize email", "keep up with email", "keep up with my email",
             "drowning in email*", "email is out of control", "inbox is a mess"],
     "answers": ["Unsubscribe from everything you don't read (Gmail and Outlook show an unsubscribe button at the "
                 "top of newsletters), then archive everything older than a month in one go. Set up filters or "
                 "rules that label receipts, newsletters and notifications and skip the inbox, and check email at "
                 "a few set times a day, replying right away to anything that takes under two minutes."]},
    {"id": "technology.internet.isp",
     "any": ["isp", "isps", "internet service provider", "internet service providers"],
     "also": [["what is", "what does", "what are", "mean", "means", "stand for", "explain", "what do"]],
     "not": ["choose", "choosing", "best", "which", "switch", "compare", "cheaper", "slow", "drops"],
     "answers": ["An ISP (internet service provider) is the company that connects your home or phone to the "
                 "internet, such as Comcast Xfinity, AT&T, Verizon or Spectrum in the US, or BT and Virgin Media in "
                 "the UK. You pay it monthly for a plan with a set speed, and it supplies the line (fiber, cable, "
                 "DSL or wireless) and usually the modem or router."]},
    {"id": "technology.internet.blog_platform",
     "any": ["blog", "blogs", "blogging", "blogger"],
     "also": [["platform", "platforms", "start", "starting", "create", "creating", "make", "set up", "host",
               "best", "which", "site", "website", "how do i", "where", "free", "should i use", "newsletter"]],
     "not": ["read", "reading", "follow", "favorite", "recommend a blog", "good blogs", "travel blogs",
             "food blogs", "vlog*"],
     "answers": ["WordPress.com and Substack are the easiest free places to start: Substack is built around a "
                 "newsletter that readers subscribe to, while WordPress gives you a full site you can grow, and "
                 "self-hosted WordPress later gives you complete control. Medium is the simplest of all and comes "
                 "with readers built in, and Squarespace or Wix suit a polished personal or business blog."]},
    {"id": "technology.internet.wifi_generations",
     "any": ["wifi 6", "wi fi 6", "wifi 6e", "wi fi 6e", "wifi 7", "wi fi 7", "wifi 5", "wi fi 5", "802 11ax",
             "802 11ac", "802 11be"],
     "answers": ["Wi-Fi 6 is today's mainstream standard: compared with Wi-Fi 5 it's faster, copes much better with "
                 "lots of devices at once and saves battery on phones, which matters in a busy home. Wi-Fi 6E adds "
                 "the less crowded 6 GHz band and Wi-Fi 7 is faster still, but you only benefit if your devices "
                 "support them, so a Wi-Fi 6 router is the sweet spot for most homes."]},
    {"id": "technology.internet.gps",
     "any": ["gps"],
     "also": [["how does", "how do", "work", "works", "how it works", "know where", "accurate", "accuracy",
               "satellite*", "explain", "track", "find my location", "without internet", "offline"]],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "collar", "car", "buy", "buying", "watch", "smartwatch"],
     "answers": ["GPS works with about 30 satellites orbiting Earth, each constantly broadcasting its position and "
                 "the exact time from an onboard atomic clock. Your phone listens for at least four of them and "
                 "works out where you are from how long each signal took to arrive, usually to within about 5 "
                 "meters, and it works without internet; Wi-Fi and cell towers just help it lock on faster."]},
    {"id": "technology.internet.large_files",
     "any": ["large file", "large files", "big file", "big files", "big attachment*", "large attachment*",
             "file is too big", "file too large", "file too big", "file is too large", "attachment is too big",
             "attachment too big", "send large", "send big", "share large", "transfer large", "share big",
             "send a large", "send a big", "send a video"],
     "not": ["text", "texting"],
     "answers": ["Upload it to Google Drive, OneDrive, Dropbox or iCloud and send a share link instead of attaching "
                 "it, since most email services cap attachments at 20 to 25 MB. WeTransfer sends up to a few GB "
                 "free with no account, and between Apple devices AirDrop is the quickest. Zipping a folder of "
                 "files first keeps them together in one download."]},
    {"id": "technology.internet.email_problems",
     "any": ["email", "emails", "e mail", "gmail", "outlook", "inbox", "email account"],
     "also": [["not sending", "will not send", "not receiving", "not getting", "stuck in my outbox",
               "stuck in the outbox", "outbox", "bounc*", "not going through", "not syncing", "stopped working",
               "not working", "can not send", "not loading", "not coming through", "not showing up",
               "keeps failing", "error"]],
     "not": ["spam", "phishing", "scam*", "hacked", "password", "job", "interview", "recruiter", "reply",
             "replied", "respond*", "boss", "coworker*"],
     "answers": ["Check the Outbox for stuck messages, make sure you're online, and look for an oversized "
                 "attachment: most providers cap them at 20 to 25 MB, so share big files as a cloud link instead. "
                 "In an app like Outlook or Apple Mail, confirm the account password hasn't changed, or remove and "
                 "re-add the account; sending from the provider's website shows whether the app is the problem. "
                 "Missing incoming mail is often sitting in Spam or a filter."]},
]
