"""Technology concepts people ask about in everyday life: emerging tech, privacy and online
safety, digital habits, and online work and media."""

TERMS = [
    # emerging technology
    {"term": "quantum computing", "aka": ["quantum computer", "quantum computers"],
     "def": "Quantum computing uses qubits, which can be 0 and 1 at the same time (superposition) and linked together "
            "(entanglement), to solve certain problems far faster than ordinary computers, like simulating molecules "
            "for new medicines or cracking hard math puzzles. Today's machines are still small and error-prone."},
    {"term": "edge computing",
     "def": "Edge computing processes data close to where it's created, on a device or a nearby server, instead of "
            "sending everything to a distant cloud data center. It cuts delay, which matters for self-driving cars, "
            "factory robots and smart cameras."},
    {"term": "robotics", "aka": ["robot", "robots"],
     "def": "Robotics is the field of designing, building and programming robots, machines that sense their "
            "surroundings and carry out tasks on their own or under control. Robots weld cars, vacuum floors, assist "
            "in surgery and explore Mars."},
    {"term": "nanotechnology",
     "def": "Nanotechnology is engineering things at the scale of atoms and molecules, billionths of a meter. It's "
            "behind stain-resistant fabrics, clear zinc sunscreens, faster computer chips and experimental cancer "
            "treatments."},
    {"term": "self driving car", "aka": ["self-driving car", "self driving cars", "autonomous vehicle",
                                         "autonomous vehicles", "driverless car", "driverless cars", "autonomous car"],
     "def": "A self-driving (autonomous) car uses cameras, radar, lidar and AI software to steer, brake and navigate "
            "without a human driver. Robotaxis from companies like Waymo already carry passengers in a few cities, "
            "while most consumer cars offer only driver-assist features."},
    {"term": "biometrics", "aka": ["biometric", "biometric authentication"],
     "def": "Biometrics means identifying people by unique body features, like fingerprints, faces, irises or voices. "
            "Unlocking your phone with your face or thumb is biometric authentication."},
    {"term": "facial recognition", "aka": ["face recognition", "face id"],
     "def": "Facial recognition is technology that identifies or verifies a person by analyzing the shape and features "
            "of their face in a photo or video. It unlocks phones and tags photos, and its use by police raises "
            "privacy concerns."},
    {"term": "home automation",
     "def": "Home automation means controlling household systems automatically or remotely, like lights, heating, "
            "locks, blinds and appliances, through apps, voice assistants and schedules. Routines like \"good night\" "
            "can lock the doors and switch everything off at once."},
    {"term": "generative ai", "aka": ["gen ai", "ai art", "ai generated art"],
     "def": "Generative AI is artificial intelligence that creates new content, such as text, images, music or video, "
            "from a prompt, after learning patterns from huge amounts of examples. Chatbots and image generators are "
            "popular examples."},
    {"term": "cloud gaming", "aka": ["game streaming"],
     "def": "Cloud gaming streams video games from powerful remote servers to your screen, like Netflix for games, so "
            "you can play demanding titles on a phone, TV or basic laptop without a console. It needs a fast, stable "
            "internet connection."},
    {"term": "mesh network", "aka": ["mesh wifi", "mesh wi fi", "mesh router"],
     "def": "A mesh Wi-Fi network uses several small router units placed around your home that work together as one "
            "network, getting rid of dead zones in bigger or multi-story houses."},
    {"term": "streaming device", "aka": ["streaming stick", "roku", "chromecast", "fire tv stick", "apple tv"],
     "def": "A streaming device, like a Roku, Fire TV Stick, Chromecast or Apple TV, plugs into your TV's HDMI port and "
            "connects to Wi-Fi so you can watch Netflix, YouTube and other apps on any TV."},
    {"term": "noise cancelling headphones", "aka": ["noise canceling headphones", "active noise cancellation",
                                                    "noise cancellation", "anc"],
     "def": "Noise-cancelling headphones use microphones to pick up outside sound and play an opposite sound wave that "
            "cancels it out, which is great for planes, trains and open offices. They work best on steady low noise "
            "like engine hum."},
    {"term": "earbuds", "aka": ["wireless earbuds", "true wireless earbuds"],
     "def": "Earbuds are small headphones that sit in your ear; true wireless ones connect by Bluetooth with no cable "
            "and charge in a pocket case, like AirPods or Galaxy Buds."},
    {"term": "mechanical keyboard",
     "def": "A mechanical keyboard has an individual spring-loaded switch under each key, giving a crisp, satisfying "
            "feel and sound. They last longer than ordinary keyboards and are popular with gamers and writers."},
    {"term": "gaming console", "aka": ["game console", "video game console", "console"],
     "sense": ["games", "game", "gaming", "playstation", "xbox", "nintendo", "switch", "play", "video", "buy"],
     "def": "A gaming console is a device built for playing video games on a TV, like the PlayStation 5, Xbox Series X "
            "or Nintendo Switch, which also works as a handheld."},
    # privacy and online safety
    {"term": "data privacy", "aka": ["online privacy", "digital privacy", "internet privacy"],
     "def": "Data privacy is your right to control how your personal information, like your name, location, contacts "
            "and browsing habits, is collected, used and shared online. Checking app permissions, privacy settings "
            "and what you post goes a long way."},
    {"term": "data breach", "aka": ["data leak", "security breach"],
     "def": "A data breach is when hackers or a mistake expose private information, like passwords, emails or card "
            "numbers, from a company's systems. If you're affected, change that password everywhere you used it and "
            "turn on two-factor authentication."},
    {"term": "social engineering",
     "def": "Social engineering is tricking people into giving away information or access, rather than hacking "
            "systems directly, like a fake IT call asking for your password or a text pretending to be your boss. "
            "Pause and verify through a separate channel."},
    {"term": "dark web",
     "def": "The dark web is a hidden part of the internet that needs special software like Tor to reach, offering "
            "anonymity. It's used by privacy-minded people and journalists, but also for illegal markets selling "
            "stolen data."},
    {"term": "incognito mode", "aka": ["private browsing", "private mode"],
     "def": "Incognito (private browsing) mode stops your browser from saving your history, cookies and form entries "
            "on that device. It doesn't hide your activity from websites, your employer or your internet provider."},
    {"term": "ad blocker", "aka": ["ad blockers", "adblock"],
     "def": "An ad blocker is a browser extension or app that hides ads and pop-ups on websites, making pages load "
            "faster and blocking some tracking. uBlock Origin is a popular free one."},
    {"term": "browser extension", "aka": ["browser extensions", "browser add on", "plugin"],
     "def": "A browser extension is a small add-on that gives your web browser extra features, like blocking ads, "
            "managing passwords or checking grammar. Only install ones from trusted developers."},
    {"term": "captcha", "aka": ["recaptcha"],
     "def": "A CAPTCHA is a quick test websites use to check you're a human and not a bot, like typing wavy letters, "
            "clicking pictures of traffic lights or ticking an \"I'm not a robot\" box."},
    {"term": "passkey", "aka": ["passkeys"],
     "def": "A passkey is a newer way to sign in without a password: your device stores a secure key and you confirm "
            "with your fingerprint, face or PIN. It can't be phished or reused, and Google, Apple and Microsoft "
            "support it."},
    {"term": "scam", "aka": ["online scam", "online scams", "internet scam"],
     "def": "An online scam is a trick to steal your money or personal details, like fake shops, prize messages, "
            "romance scams or texts about a missed delivery. Red flags are urgency, requests for gift cards or "
            "transfers, and links you didn't expect."},
    {"term": "digital citizenship",
     "def": "Digital citizenship means using technology responsibly: being respectful online, protecting your privacy, "
            "thinking critically about what you read, giving credit for others' work and standing up to "
            "cyberbullying."},
    {"term": "information literacy", "aka": ["media literacy", "news literacy"],
     "def": "Information (or media) literacy is the ability to find, evaluate and use information well: checking who "
            "made it, what evidence backs it, whether other sources agree and whether it's trying to sell or "
            "persuade."},
    {"term": "misinformation", "aka": ["disinformation", "fake news"],
     "def": "Misinformation is false or misleading information shared by people who believe it; disinformation is "
            "spread on purpose to deceive. Check the source, look for other reliable reports and be wary of posts "
            "that make you angry fast."},
    {"term": "digital divide",
     "def": "The digital divide is the gap between people who have easy access to computers and fast internet and "
            "those who don't, often because of cost, location or age, which affects school, work and services."},
    # digital habits and wellbeing
    {"term": "digital detox",
     "def": "A digital detox is taking a deliberate break from phones, social media and screens, from an evening to a "
            "week or more, to reduce stress and reconnect with offline life. Even phone-free meals and bedrooms "
            "help."},
    {"term": "digital wellbeing", "aka": ["digital wellness", "digital well being"],
     "def": "Digital wellbeing means keeping a healthy relationship with technology: managing screen time, turning off "
            "non-essential notifications and keeping phones out of the bedroom. Built-in tools like Screen Time and "
            "Digital Wellbeing show your usage."},
    {"term": "doomscrolling", "aka": ["doom scrolling"],
     "def": "Doomscrolling is endlessly scrolling through bad news or upsetting posts, often late at night, which "
            "raises anxiety. Setting app time limits and keeping your phone out of reach at bedtime help break the "
            "habit."},
    {"term": "fomo", "aka": ["fear of missing out"],
     "def": "FOMO, the fear of missing out, is the anxious feeling that others are having fun or opportunities without "
            "you, often fueled by social media."},
    {"term": "notifications", "aka": ["push notifications", "push notification", "notification"], "no_plural": True,
     "def": "Notifications are alerts apps send to your phone or computer, like messages, news and reminders. Turning "
            "off all but the important ones is one of the easiest ways to stay focused."},
    # online work and media
    {"term": "content creation", "aka": ["content creator", "content creators"],
     "def": "Content creation is making videos, posts, podcasts, photos or articles to share online, often on YouTube, "
            "TikTok or Instagram. Content creators earn through ads, sponsorships, subscriptions and selling "
            "products."},
    {"term": "influencer marketing",
     "def": "Influencer marketing is when brands pay or partner with social media creators to promote products to "
            "their followers, through sponsored posts, reviews or affiliate links."},
    {"term": "affiliate marketing", "aka": ["affiliate link", "affiliate links"],
     "def": "Affiliate marketing is earning a commission by promoting another company's products: you share a special "
            "link, and when someone buys through it, you get a cut, as many bloggers and YouTubers do."},
    {"term": "user experience", "aka": ["ux", "ux design", "user experience design"],
     "def": "User experience (UX) is how easy and pleasant a product, app or website is to use. UX designers study how "
            "people behave and design flows, layouts and buttons so tasks feel simple."},
    {"term": "web development", "aka": ["web developer", "web design"],
     "def": "Web development is building and maintaining websites: front-end developers handle what you see with HTML, "
            "CSS and JavaScript, and back-end developers handle servers and databases."},
    {"term": "data science", "aka": ["data scientist", "data analytics", "data analysis"],
     "def": "Data science is using statistics, programming and domain knowledge to find patterns and insights in data, "
            "like predicting sales or spotting fraud. Python, SQL and spreadsheets are core tools."},
    {"term": "video conferencing", "aka": ["video call", "video calls", "zoom call"],
     "def": "Video conferencing is meeting online with live video and audio, on tools like Zoom, Google Meet or "
            "Microsoft Teams, with screen sharing and chat. Good lighting in front of you and a headset make a big "
            "difference."},
    {"term": "e signature", "aka": ["electronic signature", "digital signature", "e-signature"],
     "def": "An e-signature is a legal way to sign documents electronically, by typing, drawing or clicking, through "
            "services like DocuSign or Adobe Sign, with no printing or scanning."},
    {"term": "online banking", "aka": ["mobile banking", "internet banking"],
     "def": "Online banking lets you manage your bank account through a website or app: checking balances, paying "
            "bills, transferring money and depositing checks by photo. Use strong passwords and the bank's official "
            "app."},
    {"term": "digital wallet", "aka": ["mobile wallet", "e wallet"],
     "def": "A digital wallet is an app, like Apple Wallet, Google Wallet or PayPal, that stores your payment cards, "
            "tickets and passes so you can pay by phone or watch."},
    {"term": "peer to peer payment", "aka": ["p2p payment", "venmo", "zelle", "cash app"],
     "def": "Peer-to-peer payment apps, like Venmo, Zelle, Cash App and PayPal, let you send money directly to friends "
            "from your phone. Only send to people you know, since payments are hard to reverse."},
]
