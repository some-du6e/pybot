"""Phones: popular lines, how to choose, iPhone vs Android, foldables, storage, new phone tech and
kids' first phones. Format: docs/technology.md."""

# Phrases that contain a device word but are not about the device.
IGNORE = ["phone call", "phone number", "phone interview", "phone plan", "phone bill", "phone line", "on the phone",
          "phone screening", "phone etiquette", "mobile app", "mobile game", "mobile data", "mobile banking",
          "mobile home", "phone addiction", "phone time", "phone use", "phone usage", "phone habits"]

DEVICES = [
    {"id": "smartphone",
     "types": ["Most phones today are touchscreen smartphones running Apple's iOS (the iPhone) or Google's Android "
                "(Samsung Galaxy, Google Pixel, Motorola, OnePlus), in flagship, mid-range and budget tiers. Beyond those"
                " there are foldables like the Galaxy Z Fold and Z Flip, rugged phones for tough jobs, and simple flip or"
                " basic phones for calls and texts."],
     "tips": ["Congrats on the new phone! Move your data with the built-in transfer tool (Quick Start on iPhone, "
               "Smart Switch on Samsung, or the setup copy option on other Android phones), turn on automatic cloud "
               "backup, and set up Face ID or a fingerprint plus Find My device. A case and a screen protector are "
               "worth it from day one."],
     "names": ["smartphone", "smart phone", "phone", "cell phone", "cellphone", "mobile phone", "iphone",
               "android phone", "android", "samsung phone", "galaxy phone", "pixel phone", "google pixel",
               "samsung galaxy", "galaxy s", "new phone", "handset"],
     "about": ["A smartphone is a pocket computer that makes calls and runs apps for messaging, maps, photos, "
               "banking, music and the web, with a touchscreen, cameras, GPS and an internet connection. Almost "
               "all run either Apple's iOS (the iPhone) or Google's Android (Samsung, Google Pixel, Motorola, "
               "OnePlus and others)."],
     "popular": ["The most popular phones are Apple's iPhone (standard and Pro models), Samsung's Galaxy S series "
                 "and Google's Pixel, all with excellent cameras and years of software updates. For less money, "
                 "Google's Pixel \"a\" models, Samsung's Galaxy A series, Motorola's Moto G line and OnePlus phones "
                 "are great value."],
     "choose": ["First pick a side, iPhone (iOS) or Android, since your apps, messages and accessories carry over "
                "most easily within the same system. Then compare what you'll notice every day: camera quality, "
                "battery life, screen size, at least 128 GB of storage, and how many years of updates you'll get "
                "(Apple, Google and Samsung support phones for about six or seven years)."]},
    {"id": "foldable_phone",
     "names": ["foldable", "foldable phone", "folding phone", "fold phone", "galaxy z fold",
               "galaxy z flip", "z fold", "z flip", "pixel fold", "motorola razr", "razr"],
     "about": ["A foldable phone has a flexible screen that bends: book-style models like the Samsung Galaxy Z Fold "
               "and Google Pixel Fold open into a small tablet, while flip models like the Galaxy Z Flip and "
               "Motorola Razr fold down to fit a small pocket. They cost more than regular phones and the hinge "
               "and crease need a little care, but they've become much tougher."],
     "popular": ["The best-known foldables are Samsung's Galaxy Z Fold (opens into a small tablet) and Z Flip "
                 "(folds to pocket size), Google's Pixel Fold, and Motorola's Razr flip phones, which are the most "
                 "affordable. OnePlus and Honor also make well-reviewed book-style foldables."]},
]

PAIRS = [
    {"id": "phones.iphone_vs_android",
     "a": ["iphone", "iphones", "ios", "apple"], "b": ["android", "samsung", "galaxy", "pixel", "google pixel"],
     "not": ["watch", "smartwatch", "tablet", "ipad", "earbuds", "airpods", "laptop", "macbook"],
     "answers": ["iPhones run Apple's iOS, which is simple and consistent, gets updates for years and works "
                 "seamlessly with Macs, AirPods and the Apple Watch. Android phones from Samsung, Google, Motorola "
                 "and others come at every price and let you customise far more, from the home screen to default "
                 "apps. If your family uses iMessage and FaceTime, an iPhone is easier; for choice and value, go "
                 "Android."]},
    {"id": "phones.new_vs_refurbished",
     "a": ["refurbished", "renewed", "used phone", "used laptop", "buying used", "buy used", "second hand",
           "secondhand", "pre owned"], "b": ["new", "brand new"],
     "also": [["@smartphone", "@laptop", "@tablet", "@smartwatch"]],
     "answers": ["A certified refurbished phone or laptop can save 20 to 40% and works like new if you buy from the "
                 "maker (Apple Certified Refurbished, Samsung Certified Re-Newed) or a retailer like Back Market or "
                 "Amazon Renewed that gives at least a one-year warranty. Check the battery health and return "
                 "policy; buy new if you want the longest support and warranty."]},
]

FACETS = [
    {"id": "phones.upgrade",
     "any": ["upgrade", "upgrading", "replace my phone", "replace my iphone", "new model", "latest model",
             "latest iphone", "newest iphone", "latest phone", "newest phone", "how often should i get a new",
             "how often should i buy a new", "how often should i replace", "time for a new phone",
             "time to get a new phone", "need a new phone", "get a new phone or"],
     "also": [["@smartphone", "@foldable_phone"]],
     "not": ["upgrade my plan", "data plan", "storage upgrade", "battery", "batteries", "screen", "charging port"],
     "skip_intent": ["popular"],
     "answers": ["Upgrade when your phone stops getting software and security updates, it's too slow for the apps "
                 "you use, or the camera no longer does what you want. If the only problem is battery life, a "
                 "battery replacement is far cheaper. Most people upgrade every three to four years; jumping from "
                 "a one-year-old model rarely brings a big difference."]},
    {"id": "phones.lifespan",
     "any": ["how long do", "how long does", "how long should", "how long will", "how long can", "lifespan",
             "life span", "how many years"],
     "also": [["@smartphone", "@foldable_phone"], ["last", "lasts", "keep", "lifespan", "life span", "years"]],
     "not": ["battery", "batteries", "charge", "charging", "update", "updates", "take", "takes", "screen time",
             "warranty", "contract"],
     "answers": ["A smartphone usually lasts three to five years. iPhones, Pixels and recent Samsung Galaxy phones "
                 "get six or seven years of software updates, so the battery is usually the first thing to fade, "
                 "after two to three years, and replacing it is a cheap way to get another couple of years. A "
                 "case and a screen protector help it get there."]},
    {"id": "phones.seniors",
     "any": ["senior", "seniors", "elderly", "older person", "older people", "older adult", "older adults",
             "grandma", "grandpa", "grandmother", "grandfather", "grandparent", "grandparents", "my mom",
             "my mum", "my dad", "my parents", "my mother", "my father", "aging parent", "aging parents"],
     "also": [["@smartphone"]],
     "intent": ["popular", "choose"],
     "answers": ["For an older relative, an iPhone or Samsung Galaxy works well with a few settings: larger text, "
                 "Assistive Access on iPhone or Easy mode on Samsung for a simpler home screen, and emergency SOS "
                 "set up. If they just want calls and texts, a simple phone like the Lively Flip has big buttons "
                 "and an urgent-response button."]},
    {"id": "phones.transfer_data",
     "any": ["transfer", "transferring", "move my data", "move everything", "copy my contacts", "move my contacts",
             "move my photos", "switch from android", "switch from iphone", "switching from android",
             "switching from iphone", "switch to iphone", "switch to android"],
     "also": [["@smartphone", "phone", "phones"]],
     "not": ["money", "bank", "transfer money"],
     "answers": ["The easiest way is the setup tool on the new phone: Quick Start on iPhone (hold the old iPhone "
                 "next to it), Samsung Smart Switch, or the copy-data step on Pixel and other Android phones, using "
                 "a cable or Wi-Fi. Going from Android to iPhone, use Apple's Move to iOS app. Back up the old phone "
                 "first, and keep it until you've checked photos, messages and two-factor apps."]},
    {"id": "phones.unlocked",
     "any": ["unlocked", "carrier locked", "locked to a carrier", "locked phone", "buy from my carrier",
             "buy it from the carrier", "through my carrier", "from my carrier"],
     "also": [["@smartphone", "phone", "phones"]],
     "not": ["forgot", "forgotten", "passcode", "password", "pin", "locked out"],
     "answers": ["An unlocked phone works with any carrier, so you can switch plans, use a cheaper prepaid carrier, "
                 "add a local SIM or eSIM when you travel, and resell it more easily. Buying through a carrier can "
                 "bring discounts, but the phone usually stays locked until it's paid off. If you can pay upfront or "
                 "finance it from the maker, unlocked gives you the most freedom."]},
    {"id": "phones.esim",
     "any": ["esim", "e sim", "esims", "sim card", "sim cards", "physical sim", "dual sim"],
     "also": [["@smartphone", "phone", "phones", "what is", "what are", "travel", "travelling", "traveling", "abroad",
               "carrier", "trip", "switch"]],
     "answers": ["An eSIM is a digital SIM built into your phone, so you activate a plan by scanning a QR code or in "
                 "the carrier's app instead of inserting a plastic card. It makes switching carriers quick, and for "
                 "trips abroad you can buy a local data plan from apps like Airalo or Holafly before you land. Most "
                 "recent phones support it, and many hold several eSIMs at once."]},
    {"id": "phones.old_phone",
     "any": ["do with my old", "do with an old", "do with old", "get rid of my old", "get rid of an old",
             "recycle", "recycling", "trade in", "trade it in", "sell my old", "selling my old", "dispose",
             "disposing", "e waste", "electronic waste", "donate my old", "donating my old", "old phones"],
     "also": [["@smartphone", "@laptop", "@tablet", "@desktop", "@smartwatch", "@e_reader", "phone", "phones",
               "laptop", "laptops", "computer", "computers", "electronics", "devices", "gadgets"]],
     "not": ["recycle bin", "paper", "plastic", "glass", "bottles", "cans", "clothes"],
     "answers": ["First back it up, sign out of your Apple ID or Google account so it isn't activation-locked, and "
                 "factory reset it. Then trade it in with Apple, Samsung or your carrier, sell it on Swappa, Back "
                 "Market or eBay, hand it down to family, or recycle it at a Best Buy or the maker's take-back "
                 "program. An old phone also makes a handy baby monitor, music player or spare camera."]},
    {"id": "phones.trends",
     "any": ["upcoming", "future of", "in the future", "trend", "trends", "trending", "latest technology",
             "latest tech", "latest features", "latest innovations", "new technology", "new technologies", "new tech",
             "new features", "what is new", "anything new", "newest technology", "newest features", "innovation",
             "innovations", "advances", "advancements", "emerging", "next generation", "next big thing",
             "cutting edge"],
     "also": [["@smartphone", "@foldable_phone", "smartphone technology", "phone technology", "mobile technology"]],
     "answers": ["The big trends in phones are foldables that open into a small tablet, like Samsung's Galaxy Z "
                 "Fold and Google's Pixel Fold; on-device AI that summarises, translates calls live and edits "
                 "photos; much better low-light cameras with bigger sensors and periscope zoom lenses; satellite "
                 "texting for emergencies; and faster charging with longer software support."]},
    {"id": "phones.storage",
     "any": ["how much storage", "how many gb", "how many gigabytes", "storage do i need", "128gb", "128 gb",
             "256gb", "256 gb", "512gb", "512 gb", "storage size", "storage option", "storage options",
             "enough storage"],
     "also": [["@smartphone", "@tablet", "@foldable_phone"]],
     "answers": ["128 GB is enough for most people if you back photos up to the cloud and stream music and video. "
                 "Go for 256 GB if you shoot lots of 4K video, play big games or keep your phone for four years or "
                 "more, since you can't add storage to an iPhone and most new Android phones later."]},
    {"id": "phones.kids_first_phone",
     "any": ["first phone", "first smartphone", "first cell phone", "phone for my kid", "phone for my son",
             "phone for my daughter", "phone for my child", "phone for a kid", "phone for kids", "phone for a child",
             "kids phone", "kid phone"],
     "also": [["@smartphone", "phone", "phones"],
              ["kid", "kids", "child", "children", "son", "daughter", "teen", "teens", "teenager", "tween",
               "year old", "grade", "middle school", "elementary", "my boy", "my girl"]],
     "not": ["first phone call", "invented", "invent", "inventor", "history", "ever made", "who made",
             "who created", "when was", "what was the first"],
     "answers": ["For a child's first phone, many parents start with a basic or kid-focused phone such as a Gabb "
                 "or Bark Phone, or a hand-me-down smartphone locked down with parental controls: Apple's Screen "
                 "Time or Google Family Link let you limit apps, set downtime and see their location. A smartwatch "
                 "like an Apple Watch with Family Setup or a Gabb Watch is another first step."]},
    {"id": "phones.screen_protector",
     "any": ["screen protector", "screen protectors", "phone case", "phone cases", "case for my phone",
             "protect my phone", "protect my new phone", "protect my screen"],
     "also": [["@smartphone", "phone", "screen"]],
     "not": ["cracked", "broken", "smashed",
             # "will a magnetic phone case ruin my credit cards?" (school.magnets.cards)
             "credit card", "credit cards", "debit card", "bank card", "magnet", "magnets",
             # "protect my phone from hackers / those threats" is about security, not drops
             "hack*", "virus*", "malware", "spyware", "threat*", "scam*", "phishing", "privacy", "tracking",
             "track me", "spy*", "data", "stolen", "theft", "thief", "thieves", "secure", "security"],
     "answers": ["A tempered-glass screen protector and a case with raised edges around the screen and camera "
                 "protect against most drops. Brands like OtterBox, Spigen, ZAGG and Apple's own cases are "
                 "reliable; a slim case is enough for everyday use, while a rugged one suits kids, building sites "
                 "or hiking."]},
]
