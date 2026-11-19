"""Online safety: viruses and antivirus, how phones and accounts get hacked, app permissions,
passwords, password managers, two-factor authentication, phishing and scams, public and home
Wi-Fi, video-call security, encryption, privacy, parental controls and backups.
Near misses to keep out: a flu virus, home security systems, "life hacks"."""

DEVICE = ["phone", "phones", "phone's", "iphone", "iphones", "android", "smartphone", "smartphones",
          "smartphone's", "computer", "computers", "computer's", "laptop", "laptops", "laptop's", "pc", "pcs",
          "mac", "macs", "macbook", "tablet", "tablets", "ipad", "chromebook", "windows", "device", "devices"]
PHONE = ["phone", "phones", "phone's", "smartphone", "smartphones", "smartphone's", "iphone", "iphones",
         "iphone's", "android", "cell", "cellphone", "mobile"]
WIFI = ["wi fi", "wifi", "wireless network", "home network", "router", "routers"]
VIRUS = ["virus", "viruses", "malware", "spyware", "ransomware", "trojan", "trojans", "adware", "keylogger*"]
HEALTH = ["flu", "cold", "colds", "covid*", "coronavirus", "vaccine*", "vaccinat*", "sick", "fever", "immune",
          "immunity", "symptom*", "contagious", "doctor", "bacteria", "germ", "germs", "body", "cells", "dna", "hiv",
          "measles", "stomach", "norovirus", "throat", "cough*", "sneez*", "illness", "disease*", "pandemic",
          "epidemic", "hand washing", "wash my hands", "antibiotic*", "biology", "plant", "plants", "pet", "dog",
          "cat"]
VIDEO_CALL = ["video call*", "video chat*", "video conferenc*", "video meeting*", "zoom", "facetime", "skype",
              "google meet", "microsoft teams", "ms teams", "teams call*", "teams meeting*", "webex",
              "online meeting*", "virtual meeting*"]
CAMERA_ZOOM = ["lens", "lenses", "optical zoom", "digital zoom", "zoom in", "zoom out", "binocular*", "telescope",
               "dslr", "mirrorless", "zoom lens"]
NOT_HACK = ["life hack*", "growth hack*", "hackathon*", "hacky sack", "cleaning hack*", "kitchen hack*",
            "travel hack*"]
CAREER = ["career", "careers", "job", "jobs", "degree", "degrees", "certification*", "work in", "become a",
          "salary", "major", "study", "studying", "course", "courses", "internship*"]

ENTRIES = [
    {"id": "technology.security.malware_what",
     "any": ["malware", "spyware", "ransomware", "trojan", "trojans", "adware", "computer virus", "computer viruses",
             "keylogger*", "computer worm*"],
     "also": [["what is", "what are", "what does", "what exactly", "mean", "means", "definition", "difference",
               "explain", "types", "kinds", "how does", "how do", "work", "works", "is it"]],
     "not": HEALTH + CAREER + ["protect", "protecting", "prevent", "avoid", "keep my", "keep it", "keep them",
                               "safe", "remove", "get rid",
                               "signs", "infected", "have a", "got a", "has a", "think"],
     "answers": ["Malware is any software made to harm you or your device: viruses that spread between files and "
                 "computers, spyware that secretly records what you do, ransomware that locks your files until "
                 "you pay, and trojans disguised as useful apps. It usually arrives through email attachments, "
                 "fake downloads and pirated software, and an up-to-date system with its built-in protection, "
                 "such as Microsoft Defender, stops most of it."]},
    {"id": "technology.security.virus_protection",
     "any": VIRUS,
     "also": [DEVICE + ["files", "email", "emails", "download*", "software", "internet", "online", "website",
                        "websites"]],
     "not": HEALTH + CAREER,
     "answers": ["Windows and Macs come with solid free protection (Microsoft Defender and Apple's XProtect), so "
                 "the main jobs are keeping it on and installing system and browser updates promptly. Download "
                 "software only from official sites or app stores, don't open unexpected attachments or links, "
                 "and back up your files to the cloud or an external drive so ransomware can't hold them hostage. "
                 "If you want a paid suite, Bitdefender and Norton are the best rated."]},
    {"id": "technology.security.virus_signs",
     "any": VIRUS,
     "also": [DEVICE + ["files", "email", "browser"],
              ["have a virus", "got a virus", "has a virus", "have malware", "has malware", "infected", "signs",
               "remove", "removing", "get rid", "pop up", "pop ups", "popups", "acting weird", "acting strange",
               "how do i know", "how can i tell", "think", "might have", "clean", "scan", "caught a"]],
     "not": HEALTH + CAREER,
     "answers": ["Common signs are sudden slowness, pop-ups that won't stop, a new browser homepage or toolbar you "
                 "didn't add, and programs opening on their own. Disconnect from the internet, run a full scan "
                 "with Microsoft Defender or Malwarebytes' free scanner, remove what it finds, then change your "
                 "important passwords from a clean device. If it keeps coming back, back up your files and reset "
                 "the system."]},
    {"id": "technology.security.antivirus_choice",
     "any": ["antivirus", "anti virus", "virus protection", "security software", "virus scanner*",
             "malware protection", "norton", "mcafee", "bitdefender", "malwarebytes", "kaspersky",
             "windows defender", "microsoft defender", "avast", "internet security"],
     "not": HEALTH + CAREER,
     "answers": ["For most people the free Microsoft Defender built into Windows is enough, as long as you keep "
                 "Windows updated; it now scores near the top in independent lab tests, and Macs have similar "
                 "protection built in. If you want extras such as a VPN, identity monitoring or cover for several "
                 "family devices, Bitdefender and Norton 360 are the best-rated paid suites, and Malwarebytes is "
                 "a good free second-opinion scanner."]},
    {"id": "technology.security.phone_hacking",
     "any": ["hacker", "hackers", "hacking", "hack into", "hack my", "hack phones", "hack a phone", "get hacked",
             "getting hacked", "being hacked", "from hackers", "from hacking", "hackers get", "hacked into"],
     "also": [PHONE],
     "not": NOT_HACK + CAREER + ["ethical", "learn hacking"],
     "answers": ["Most phone hacks trick you rather than break the phone: phishing texts and emails that link to "
                 "fake login pages, malicious apps from outside the official stores, unsecured public Wi-Fi, and "
                 "reused passwords leaked in data breaches. Keep your phone updated, install apps only from the "
                 "App Store or Google Play, use a passcode plus Face ID or a fingerprint, and turn on two-factor "
                 "authentication for your main accounts."]},
    {"id": "technology.security.computer_hacking",
     "any": ["hacker", "hackers", "hacking", "hack into", "hack my", "get hacked", "getting hacked",
             "being hacked", "from hackers", "from hacking", "hackers get", "hacked into"],
     "also": [["computer", "computers", "laptop", "laptops", "pc", "network", "account", "accounts", "email",
               "wifi", "wi fi", "website", "online", "internet", "password", "passwords", "data"]],
     "not": NOT_HACK + CAREER + PHONE + ["ethical", "learn hacking"],
     "answers": ["Most break-ins come from tricks rather than genius code: phishing emails that steal passwords, "
                 "passwords reused from old data breaches, and unpatched software or fake downloads that install "
                 "malware. Keep your system and apps updated, use a different password for each account with a "
                 "password manager, turn on two-factor authentication, and be suspicious of unexpected links and "
                 "attachments."]},
    {"id": "technology.security.hacked_account",
     "any": ["been hacked", "got hacked", "was hacked", "were hacked", "is hacked", "hacked my", "account hacked",
             "think i was hacked", "someone hacked", "been compromised", "was compromised", "someone logged into",
             "someone logged in to", "someone got into my", "someone is using my account", "someone accessed my",
             "unauthorized login*", "unauthorized access", "account compromised", "hijacked"],
     "not": NOT_HACK + ["car"],
     "answers": ["Act fast, from a device you trust: change that account's password and your email password "
                 "(email is the key to resetting everything else), turn on two-factor authentication, and sign "
                 "out all other sessions in the security settings. Check for changed recovery details, warn "
                 "friends about strange messages sent as you, and call your bank if money is involved."]},
    {"id": "technology.security.app_safety",
     "any": ["security", "secure", "safe", "safety", "malicious", "malware", "permission", "permissions",
             "privacy", "dangerous", "trustworthy", "legit", "legitimate", "spying", "fake", "risky", "virus",
             "viruses", "protect"],
     "also": [["app", "apps", "app's", "application", "applications"],
              PHONE + ["download", "downloading", "downloads", "install", "installing", "app store", "google play",
                       "play store", "my apps", "these apps", "the apps", "an app", "third party"]],
     "not": ["kid", "kids", "child", "children", "teen", "teens", "son", "daughter", "dating"] + HEALTH,
     "answers": ["Install apps only from the App Store or Google Play, and check the developer, rating and recent "
                 "reviews first. Be wary of apps that ask for permissions they don't need, like a flashlight app "
                 "wanting your contacts, and review them now and then in Settings (Privacy & Security on iPhone, "
                 "Apps on Android). Delete apps you no longer use, and keep the phone and apps updated so "
                 "security fixes reach you."]},
    {"id": "technology.security.passwords",
     "any": ["password", "passwords", "passcode", "passcodes", "passphrase*"],
     "also": [["strong", "stronger", "strongest", "secure", "safe", "good", "create", "creating", "make", "choose",
               "pick", "remember", "remembering", "how long", "best", "tips", "weak", "same", "reuse", "reusing",
               "how often", "many", "keep track", "hard to guess", "unique", "write down", "writing down",
               "store", "storing", "change my", "changing", "forget", "forgetting", "keep forgetting",
               "hard to remember", "too many", "lots of", "so many", "all my", "organized", "organize",
               "organised", "organise", "keep them", "manage my", "managing my", "secure place"]],
     "not": ["forgot", "forgotten", "reset", "wifi password", "wi fi password", "locked out", "password manager*",
             "manager", "managers"],
     "answers": ["Length beats complexity: use a passphrase of four or more random words, like "
                 "\"maple-orbit-tuba-glow\", rather than a short word with symbols swapped in. Use a different "
                 "password for every account, let a password manager such as Bitwarden, 1Password or the one "
                 "built into your phone remember them, and turn on two-factor authentication for your email and "
                 "banking. There's no need to change them on a schedule, only when a site reports a breach."]},
    {"id": "technology.security.password_manager",
     "any": ["password manager*", "password app*", "password keeper*", "password vault*", "lastpass", "1password",
             "bitwarden", "dashlane", "keepass", "keychain"],
     "answers": ["A password manager keeps all your passwords in an encrypted vault behind one master password, "
                 "fills them in for you and creates strong, unique ones for every site. Good choices are "
                 "Bitwarden (free and open source), 1Password (polished, about $3 a month), and the free ones "
                 "built into Apple devices and Google Chrome. Protect the manager itself with a long passphrase "
                 "and two-factor authentication."]},
    {"id": "technology.security.two_factor",
     "any": ["two factor", "2fa", "two step verification", "2 step verification", "two step authentication",
             "2 factor", "multi factor", "mfa", "authenticator", "authentication app*", "verification code*",
             "second factor", "security key", "security keys"],
     "answers": ["Two-factor authentication means logging in with your password plus a second proof: a code from "
                 "an app like Google Authenticator or Microsoft Authenticator, a text message, or a tap on your "
                 "phone. Even if someone steals your password, they can't get in without that second step. Turn "
                 "it on first for your email, bank and social media, and pick an authenticator app over text "
                 "codes when there's a choice."]},
    {"id": "technology.security.passkeys",
     "any": ["passkey", "passkeys"],
     "answers": ["A passkey replaces a password with a secret key stored on your phone or computer, which you "
                 "unlock with your face, fingerprint or screen PIN. There's nothing to type, remember or leak, and "
                 "it only works on the real website, so phishing pages can't steal it. Google, Apple, Microsoft, "
                 "Amazon and many banks support them; look for \"create a passkey\" in your account's security "
                 "settings."]},
    {"id": "technology.security.phishing",
     "any": ["phishing", "phish", "phished", "smishing", "scam email*", "scam text*", "fake email*", "fake text*",
             "suspicious email*", "suspicious text*", "suspicious link*", "suspicious message*", "email scam*", "text scam*", "fraudulent email*", "weird email*", "strange email*"],
     "answers": ["Phishing is a scam message, usually an email or text, that pretends to be from your bank, a "
                 "delivery company or a service you use, to get you to click a link and type your password or card "
                 "details into a fake site. Warning signs are urgency (\"your account will be closed\"), odd sender "
                 "addresses and links that don't match the real website. Don't click: open the app or type the "
                 "site's address yourself, and report the message as phishing."]},
    {"id": "technology.security.online_scams",
     "any": ["scam", "scams", "scammed", "scammer", "scammers", "fraud", "fraudulent", "con artist*"],
     "also": [["online", "internet", "email", "emails", "text", "texts", "message", "messages", "phone", "call",
               "calls", "website", "websites", "social media", "facebook", "marketplace", "shopping", "gift card*",
               "crypto", "avoid", "protect", "spot", "recognize", "common", "tell if", "elderly", "grandparent*",
               "parents", "mom", "dad"]],
     "not": ["phishing", "phish", "smishing", "insurance fraud", "tax fraud", "scam website*", "fake website*",
             "scam site*", "fake site*", "website is a scam", "site is a scam", "website legit", "site legit"],
     "answers": ["The common ones are phishing messages, fake shops with prices too good to be true, and someone "
                 "who rushes you to pay by gift card, wire transfer or crypto. Slow down: real companies and "
                 "government agencies never ask for gift cards or your passwords, so check the website address, "
                 "pay by credit card for the extra protection, and call the company on a number you look up "
                 "yourself."]},
    {"id": "technology.security.public_wifi",
     "any": ["public wi fi", "public wifi", "public network*", "free wi fi", "free wifi", "hotel wi fi",
             "hotel wifi", "airport wi fi", "airport wifi", "cafe wi fi", "cafe wifi", "coffee shop wi fi",
             "coffee shop wifi", "open wi fi", "open wifi", "public hotspot*", "wi fi hotspot*", "wifi hotspot*",
             "open network*", "unsecured network*", "unsecured wi fi", "unsecured wifi"],
     "answers": ["Public Wi-Fi is fine for browsing and streaming, since most sites and apps now use encrypted "
                 "HTTPS, but treat it as open: avoid banking or typing card details unless you're on a VPN, make "
                 "sure you join the venue's real network rather than a look-alike name, and turn off automatic "
                 "joining and file sharing. Your phone's own hotspot is the safer choice for anything "
                 "sensitive."]},
    {"id": "technology.security.home_wifi",
     "any": WIFI,
     "also": [["secure", "security", "safe", "protect", "protecting", "hack*", "neighbor*", "neighbour*",
               "stealing", "steal", "someone using", "someone else using", "encrypt*", "strangers",
               "change the password", "change my wifi password", "change my wi fi password"]],
     "not": ["public", "hotel", "airport", "cafe", "coffee shop", "free wifi", "free wi fi", "restaurant",
             "library", "plane", "airplane", "flight", "radiation", "health", "sleep", "sleeping", "cancer",
             "brain", "pregnan*", "baby", "emf", "kid", "kids", "child", "children", "smart home", "camera*"],
     "answers": ["Log in to your router (the address and default login are usually on a sticker on it), change "
                 "the admin password, and set the Wi-Fi security to WPA3 or WPA2 with a long password. Turn off "
                 "WPS, keep the router's firmware updated (many update themselves), and put visitors and smart "
                 "gadgets on a separate guest network."]},
    {"id": "technology.security.wifi_radiation",
     "any": ["radiation", "emf", "emfs", "electromagnetic", "radio waves"],
     "also": [WIFI + ["5g", "phone", "phones", "cell phone", "cell phones", "smartphone", "smartphones", "laptop",
                      "bluetooth", "airpods", "earbuds"]],
     "answers": ["Wi-Fi routers and phones give off low-power radio waves, the non-ionizing kind that doesn't "
                 "damage DNA the way X-rays or strong UV can, and everyday levels are far below international "
                 "safety limits. Large reviews by the WHO and national health agencies haven't found convincing "
                 "evidence of harm, though if it puts your mind at ease you can keep the router out of the "
                 "bedroom."]},
    {"id": "technology.security.video_calls",
     "any": VIDEO_CALL,
     "also": [["secure", "security", "safe", "safety", "private", "privacy", "encrypt*", "hack*", "hacked",
               "zoombomb*", "zoom bomb*", "spy", "spying", "listen in", "eavesdrop*", "confidential"]],
     "not": CAMERA_ZOOM,
     "answers": ["Mainstream apps like Zoom, Microsoft Teams, Google Meet and FaceTime encrypt calls in transit, "
                 "and FaceTime, WhatsApp and Signal use end-to-end encryption, which Zoom also offers as a "
                 "setting. To keep meetings private, use a unique link with a passcode or waiting room, don't post "
                 "links publicly, keep the app updated, and check what's visible behind you before turning on "
                 "your camera or sharing your screen."]},
    {"id": "technology.security.encryption",
     "any": ["encryption", "encrypted", "encrypt", "encrypting", "end to end"],
     "answers": ["Encryption scrambles data with a secret key so only someone with the right key can read it. "
                 "End-to-end encryption, used by WhatsApp, Signal, iMessage and FaceTime, means only you and the "
                 "person you're talking to hold the keys, so not even the company can read your messages. Phones "
                 "encrypt their storage too, which is why a lost phone with a passcode keeps your data safe."]},
    {"id": "technology.security.firewall",
     "any": ["firewall", "firewalls"],
     "not": ["great firewall", "censorship"],
     "answers": ["A firewall is a filter between your device or network and the internet that blocks connections "
                 "you didn't ask for, like a guard checking who comes in. Windows and macOS have one built in "
                 "(keep it switched on) and your home router acts as one too, so most people don't need to buy "
                 "a separate firewall."]},
    {"id": "technology.security.data_breach",
     "any": ["data breach*", "identity theft", "stolen identity", "identity stolen", "identity was stolen",
             "leaked password*", "password leak*", "breach", "breached", "leaked my", "my data was leaked",
             "my information was leaked", "dark web scan*"],
     "not": ["contract", "lease", "dam", "levee", "whale*", "trust", "promise", "etiquette"],
     "answers": ["Change the password for the breached account and anywhere you reused it, turn on two-factor "
                 "authentication, and watch for phishing emails that pretend to follow up on the breach. You can "
                 "check whether your email appeared in known breaches at haveibeenpwned.com, and if card or ID "
                 "numbers were exposed, freeze your credit (in the US with Equifax, Experian and TransUnion) and "
                 "keep an eye on your statements."]},
    {"id": "technology.security.online_privacy",
     "any": ["online privacy", "privacy online", "internet privacy", "digital privacy", "data privacy",
             "my privacy", "protect my privacy", "privacy concerns", "privacy concern", "personal information",
             "personal data", "my information", "my info", "digital footprint", "tracked online", "being tracked",
             "track me", "tracking me", "data collection", "collecting my data", "sell my data", "selling my data",
             "privacy"],
     "also": [["online", "internet", "web", "website", "websites", "app", "apps", "phone", "computer", "browser",
               "browsing", "google", "data", "digital", "companies", "advertis*", "ads", "tracked", "tracking",
               "track", "footprint"]],
     "not": ["social media", "facebook", "instagram", "tiktok", "snapchat", "twitter", "smart speaker*", "alexa",
             "echo", "google home", "smart home", "kid", "kids", "child", "children", "doctor", "medical",
             "landlord", "employer", "boss", "neighbor*", "data plan", "video call*", "zoom", "camera*"],
     "answers": ["Start with the biggest leaks: review app permissions on your phone (location, microphone, "
                 "contacts) and switch off the ones apps don't need, use a browser that blocks third-party "
                 "trackers (Firefox, Safari and Brave do it by default), and turn off ad personalization in your "
                 "Google or Apple account. Use a separate email address for shopping sign-ups, and be stingy with "
                 "your phone number and birthday on forms."]},
    {"id": "technology.security.online_safety",
     "any": ["safe online", "safety online", "online safety", "internet safety", "safe on the internet",
             "secure online", "cyber security", "cybersecurity", "cyber safety", "protect myself online",
             "safe while browsing", "online security", "digital security", "stay safe on the internet",
             "secure on the internet", "safe on the web"],
     "not": CAREER + ["kid", "kids", "child", "children", "son", "daughter", "teen", "teens", "shopping", "shop",
                      "dating", "date"],
     "answers": ["Four habits cover most of it: keep your devices and apps updated, use a different strong "
                 "password for each account with a password manager, turn on two-factor authentication for "
                 "email, banking and social media, and treat unexpected links, attachments and urgent requests "
                 "for money or codes as scams until proven otherwise. Back up your photos and files too, so a "
                 "lost phone isn't a disaster."]},
    {"id": "technology.security.parental_controls",
     "any": ["parental control*", "family link", "content filter*", "kids safe online", "children safe online",
             "kid safe online", "child safe online", "safe online for kids", "keep my kids safe online",
             "keep my child safe online", "kids online safety", "child online safety", "online safety for kids",
             "online safety for my", "protect my kids online", "protect my child online",
             "monitor my kid*", "monitor my child*", "monitor my son", "monitor my daughter",
             "block websites for", "inappropriate content", "safe for kids online"],
     "answers": ["Phones have free controls built in: Screen Time on iPhone and iPad (Settings > Screen Time) and "
                 "Google Family Link on Android let you set daily limits, approve app downloads, filter adult "
                 "content and see usage. Add YouTube Kids or your router's filters for the rest, and keep devices "
                 "out of bedrooms at night. Talking with kids about what to do if something online upsets them "
                 "matters as much as any setting."]},
    {"id": "technology.security.webcam",
     "any": ["webcam", "webcams", "web cam", "laptop camera", "computer camera", "laptop's camera",
             "computer's camera", "camera on my laptop", "camera on my computer"],
     "also": [["hack*", "spy*", "cover", "covering", "watch*", "secure", "safe", "privacy", "tape",
               "turn on by itself", "light", "someone"]],
     "answers": ["It's possible but rare: someone would need malware on your computer first, so updates, the "
                 "built-in antivirus and not opening strange attachments are the real protection. On most "
                 "laptops the indicator light comes on whenever the camera is in use, and a cheap sliding webcam "
                 "cover or a piece of tape gives you complete peace of mind."]},
    {"id": "technology.security.backup",
     "any": ["back up", "backup", "backups", "backing up", "backed up", "back my", "back everything up",
             "back it all up", "back them up", "back it up", "back all my", "back them all up"],
     "also": [DEVICE + ["files", "photos", "pictures", "data", "documents", "hard drive", "cloud", "contacts",
                        "messages", "texts", "whatsapp", "videos"]],
     "not": ["backup plan", "back up plan", "plan b", "backup singer*", "generator", "backup camera",
             "back up camera", "backing up the car", "back up the car", "reverse", "traffic", "toilet", "sink",
             "drain", "dancer*", "battery backup"],
     "answers": ["Follow the 3-2-1 rule: three copies of anything important, on two different kinds of storage, "
                 "with one kept somewhere else. In practice, turn on automatic cloud backup (iCloud on iPhone and "
                 "Mac, Google One on Android, OneDrive on Windows) and also copy everything to an external drive "
                 "every month or so with Time Machine or Windows File History."]},
    {"id": "technology.security.cloud_safety",
     "any": ["the cloud", "cloud storage", "icloud", "google drive", "dropbox", "onedrive", "google photos",
             "cloud backup*", "in the cloud", "cloud service*"],
     "also": [["safe", "safety", "secure", "security", "private", "privacy", "hack*", "trust", "risky", "risk",
               "risks", "can anyone see", "who can see"]],
     "not": ["rain", "weather"],
     "answers": ["For most people it's safer than keeping files only on one phone or laptop: Apple, Google, "
                 "Microsoft and Dropbox encrypt your files and keep copies in several data centers, so a lost or "
                 "broken device doesn't take them with it. The weak point is your account, so use a strong unique "
                 "password and two-factor authentication, and keep a second copy of anything irreplaceable on an "
                 "external drive."]},
    {"id": "technology.security.shopping_online",
     "any": ["shop online", "shopping online", "online shopping", "buy online", "buying online", "buy things online",
             "buying things online", "order online", "ordering online", "pay online", "paying online",
             "card online", "credit card online", "debit card online", "online purchases", "online purchase",
             "online store", "online stores", "online shop", "online shops", "save my credit card",
             "saving my credit card", "save my card", "card information", "card info", "card details",
             "payment information", "payment details", "card number", "online payment*", "online banking"],
     "also": [["safe", "safely", "safety", "secure", "security", "scam*", "fraud", "protect", "risk", "risky",
               "trust", "trustworthy", "legit", "careful", "hack*", "stolen", "steal"]],
     # Shopping or banking over public Wi-Fi is technology.security.public_wifi's ask.
     "not": ["kid", "kids", "child", "children", "scam website*", "fake website*", "tell if", "how can i tell",
             "how do i tell", "how do i know if", "check if", "public wi fi", "public wifi", "free wi fi",
             "free wifi", "hotel wi fi", "hotel wifi", "airport wi fi", "airport wifi", "cafe wi fi", "cafe wifi",
             "coffee shop wi fi", "coffee shop wifi", "open wi fi", "open wifi", "public network*",
             "public hotspot*"],
     "answers": ["Stick to stores you know or ones with plenty of independent reviews, check that the address bar "
                 "shows the real site, and pay by credit card or PayPal rather than debit card or bank transfer, "
                 "since they offer stronger fraud protection. Saving your card is reasonably safe on big trusted "
                 "sites, but skip it on small ones. Be wary of prices far below everyone else's or sites that only "
                 "take wire transfers, crypto or gift cards, and turn on purchase alerts in your banking app."]},
    {"id": "technology.security.website_check",
     "any": ["website safe", "site safe", "website is safe", "site is safe", "website legit", "site legit",
             "website is legit", "site is legit", "website legitimate", "website is legitimate", "trust a website",
             "trust this website", "trust this site", "fake website*", "scam website*", "safe website*",
             "legit website*", "legitimate website*", "website is real", "website is fake", "site is fake",
             "website is a scam", "site is a scam", "website trustworthy", "website is trustworthy",
             "trust a site", "website is safe to", "site is safe to", "safe to buy from", "legit to buy from",
             "check a website", "check if a website", "tell if a website", "know if a website", "fake site*",
             "fake online store*", "fake shop*"],
     "answers": ["Check the address bar carefully for the real domain (amaz0n-deals.shop is not Amazon) and don't "
                 "rely on the padlock alone, since scam sites have them too. Search the site's name with "
                 "\"scam\" or \"reviews\", look for a real address and phone number, and be wary of prices far "
                 "below everyone else's or payment only by bank transfer, crypto or gift cards. Google's Safe "
                 "Browsing site status page can check a link for you."]},
    {"id": "technology.security.spam_email",
     "any": ["spam", "junk mail", "junk email*", "unwanted email*", "promotional emails", "marketing emails",
             "unsubscribe", "unsubscribing", "spammy"],
     "not": ["spam text*", "spam call*", "food", "eat", "eating", "musubi", "recipe*", "robocall*", "spam musubi",
             "canned", "phone calls", "calls"],
     "answers": ["Mark spam as junk instead of just deleting it, so your email's filter learns what to catch, and "
                 "use the unsubscribe link at the bottom of newsletters from companies you recognize. Don't reply "
                 "to or click anything in obvious spam, since that confirms your address is live. Giving shops a "
                 "separate sign-up address, or Gmail's yourname+shops@gmail.com trick, keeps your main inbox "
                 "cleaner."]},
    {"id": "technology.security.spam_calls",
     "any": ["spam call*", "robocall*", "robo call*", "scam call*", "telemarketer*", "unknown numbers",
             "unknown callers", "unwanted calls", "junk calls", "spam phone calls", "do not call list"],
     "answers": ["Turn on your phone's built-in filter (Silence Unknown Callers on iPhone, Caller ID and spam "
                 "protection in the Android Phone app) and your carrier's free call-blocking app, and in the US add "
                 "your number at donotcall.gov. Don't answer or press any keys on robocalls, since that marks your "
                 "number as live, and hang up on anyone who asks for codes, gift cards or your bank details."]},
    {"id": "technology.security.secure_device",
     "any": ["secure", "security", "protect", "protected", "protecting", "safe from hackers", "safe from viruses"],
     "also": [["new laptop", "new computer", "new phone", "new iphone", "new pc", "new mac", "my laptop",
               "my computer", "my phone", "my iphone", "my android", "my pc", "my mac", "my tablet", "my ipad",
               "my devices", "my macbook", "my chromebook", "the laptop", "the computer"]],
     "not": VIRUS + ["hack*", "app", "apps", "car", "hot", "cold", "heat", "travel*", "airport", "luggage", "bag",
                     "plane", "flight", "kid", "kids", "child", "children", "toddler*", "eyes", "sleep", "bed",
                     "charg*", "battery", "water", "drop", "drops", "dropped", "case", "screen protector",
                     "wifi", "wi fi", "public", "radiation", "theft", "stolen", "steal*", "lost", "backpack",
                     "password", "passwords", "passcode", "shopping", "card", "cards", "bank", "damage",
                     "scratch*", "crack*", "screen", "sun", "heat", "rain"],
     "answers": ["Install all updates first and turn on automatic updates, then check that the built-in protection "
                 "is on (Windows Security or Defender on a PC; Macs, iPhones and Android phones have theirs on by "
                 "default). Set a strong PIN or password with fingerprint or face unlock, turn on Find My or Find "
                 "My Device, and switch on two-factor authentication for your Apple, Google or Microsoft account. "
                 "Install apps only from official stores and set up automatic backups."]},
    {"id": "technology.security.acting_strange",
     "any": ["acting weird", "acting strange", "acting strangely", "acting up", "acting funny", "behaving strangely",
             "behaving weird", "doing weird things", "doing strange things", "something is wrong with my",
             "something wrong with my", "weird things", "strange things", "glitchy", "glitching"],
     "also": [DEVICE + ["app", "apps"]],
     "not": ["dog", "cat", "kid", "kids", "son", "daughter", "husband", "wife", "friend", "car", "tv"],
     "answers": ["Restart it first, then think about what changed: if it began after you installed an app, "
                 "uninstall that app and install any pending system and app updates. Check the battery and storage "
                 "settings for apps you don't recognize, and if pop-ups or slowness continue, run a malware scan "
                 "(Malwarebytes has free versions for Android, Windows and Mac) or back up and reset the "
                 "device."]},
    {"id": "technology.security.kids_online",
     "any": ["online", "internet", "web", "social media", "apps", "youtube", "tiktok", "instagram", "screen",
             "screens", "phone", "phones", "tablet", "ipad", "games", "gaming", "video games", "devices"],
     "also": [["kid", "kids", "kid's", "child", "children", "child's", "children's", "son", "daughter", "teen",
               "teens", "teenager", "teenagers", "teenager's", "toddler", "preteen", "tween", "tweens"],
              ["safe", "safety", "protect", "monitor", "monitoring", "dangers", "danger", "predators",
               "inappropriate", "controls", "restrict*", "block", "filter*", "limit what", "parental"]],
     "not": ["outside", "playground", "street", "car", "pool", "food", "eat", "eating", "sleep", "bedtime",
             "school bus", "neighborhood", "first phone", "own phone", "old enough", "how old"],
     "answers": ["Phones and tablets have free controls built in: Screen Time on iPhone and iPad (Settings > Screen "
                 "Time) and Google Family Link on Android let you set daily limits, approve app downloads, filter "
                 "adult content and see usage. Add YouTube Kids or your router's filters for the rest, and keep "
                 "devices out of bedrooms at night. Talking with kids about what to do if something online upsets "
                 "them matters as much as any setting."]},
    {"id": "technology.security.small_business",
     "any": ["cyber attack*", "cyberattack*", "cyber security", "cybersecurity", "ransomware", "hackers",
             "hacking", "hacked", "data breach*", "cyber threats", "cyber crime", "cybercrime", "phishing",
             "malware", "online security", "it security", "computer security", "network security",
             "data security"],
     "also": [["my business", "small business", "my company", "our company", "our business", "my shop",
               "my store", "employees", "my staff", "our staff", "my office", "our office", "my team"]],
     "not": ["home security", "security guard*", "security camera*", "alarm", "alarms", "locks", "door",
             "doors", "insurance", "social security", "job security", "theft", "shoplift*"],
     "answers": ["Most attacks on small businesses start with a phishing email or a reused password, so turn on "
                 "two-factor authentication for email, banking and admin accounts, give everyone a password "
                 "manager, and keep every device and app updating automatically. Back up your data daily with one "
                 "copy kept offline, teach staff to spot phishing, and give each person access only to what they "
                 "need."]},
    {"id": "technology.security.public_computer",
     "any": ["public computer*", "shared computer*", "library computer*", "hotel computer*", "computer at the library",
             "someone else's computer", "a friend's computer", "computers at the library", "business center",
             "internet cafe*"],
     "answers": ["Use a private or incognito window, never tick \"remember me\" or let the browser save a password, "
                 "and sign out of every account and close the browser when you're done. Avoid banking or anything "
                 "sensitive on a shared computer, since it could have a keylogger, and delete anything you "
                 "downloaded or printed to the desktop."]},
    {"id": "technology.security.deepfakes",
     "any": ["deepfake", "deepfakes", "deep fake", "deep fakes", "ai generated video*", "ai generated image*",
             "ai generated photo*", "ai video*", "ai image*", "voice clon*", "cloned voice", "ai voice*",
             "fake video*", "fake photo*", "fake images"],
     "also": [["spot", "tell", "detect", "identify", "recognize", "know if", "real or fake", "is it real",
               "how can i", "how do i", "protect", "avoid", "worried", "scared", "concerned", "fooled", "dangerous",
               "signs"]],
     "answers": ["Look for what AI still gets wrong: blurry or flickering edges around the face and hair, odd "
                 "blinking, teeth or hands, lighting that doesn't match, and lips slightly out of sync with the "
                 "voice. Checking the source matters more than spotting glitches: see whether reputable news outlets "
                 "report it, and if an urgent call or video asks for money, hang up and call the person back on a "
                 "number you know."]},
    {"id": "technology.security.spam_texts",
     "any": ["spam text*", "spam messages", "junk text*", "spam sms", "text spam", "texts from unknown numbers",
             "random texts", "getting texts from", "spam messaging", "unwanted texts", "weird texts"],
     "answers": ["Don't reply, not even STOP unless it's a company you signed up with, and never tap the links. "
                 "Forward them to 7726 (it spells SPAM) in the US or UK so your carrier can block the sender, then "
                 "block the number and delete the message. Turning on Filter Unknown Senders on iPhone or spam "
                 "protection in Google Messages keeps most of them out of sight."]},
    {"id": "technology.security.targeted_ads",
     "any": ["ad preferences", "ads i do not like", "see ads", "seeing ads", "showing ads", "showing me ads",
             "targeted ads", "personalized ads", "personalised ads", "ads based on", "ads for things",
             "change my ads", "fewer ads", "less ads", "ads about", "ads are", "ads keep", "same ads",
             "ads following me", "ads that follow"],
     "also": [["facebook", "instagram", "google", "youtube", "tiktok", "phone", "online", "browser", "website",
               "websites", "social media", "internet", "app", "apps"]],
     "not": ["pop up", "pop ups", "popups", "popup", "ad blocker*", "run ads", "my business", "advertise my",
             "tv", "commercials"],
     "answers": ["On Facebook and Instagram, go to Settings > Accounts Center > Ad preferences, where you can hide "
                 "advertisers and topics and limit ads based on your activity elsewhere; the three dots on any ad "
                 "also let you hide it. Google has the same at myadcenter.google.com, where you can turn off "
                 "personalized ads, and a browser that blocks trackers, like Firefox, Safari or Brave, cuts down "
                 "ads that follow you around."]},
]
