"""Phones: popular lines, how to choose, iPhone vs Android, foldables, storage, new phone tech and
kids' first phones. Format: docs/technology.md."""

# Phrases that contain a device word but are not about the device.
IGNORE = ["phone call", "phone number", "phone interview", "phone plan", "phone bill", "phone line", "on the phone",
          "phone screening", "phone etiquette", "mobile app", "mobile game", "mobile data", "mobile banking",
          "mobile home", "phone addiction", "phone time", "phone use", "phone usage", "phone habits"]

DEVICES = [
    {"id": "smartphone",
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
     "not": ["cracked", "broken", "smashed"],
     "answers": ["A tempered-glass screen protector and a case with raised edges around the screen and camera "
                 "protect against most drops. Brands like OtterBox, Spigen, ZAGG and Apple's own cases are "
                 "reliable; a slim case is enough for everyday use, while a rugged one suits kids, building sites "
                 "or hiking."]},
]
