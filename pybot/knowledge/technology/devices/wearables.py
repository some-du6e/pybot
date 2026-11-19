"""Wearables: smartwatches, fitness trackers, smart rings, smart glasses, VR headsets and smart
clothing. Format: docs/technology.md."""

DEVICES = [
    {"id": "smartwatch",
     "types": ["The main types are full smartwatches like the Apple Watch, Samsung Galaxy Watch and Google Pixel Watch "
                "(apps, calls, payments and health tracking), sports and GPS watches from Garmin, Coros and Polar with "
                "long battery life, hybrid watches with real hands and basic tracking from Withings, budget models from "
                "Amazfit, and kids' smartwatches with calling and GPS."],
     "tips": ["Nice choice! Fill in your health profile (age, height, weight) so heart-rate and calorie numbers are "
               "accurate, turn off notifications from apps you don't need, and switch on fall detection and "
               "emergency SOS. Wear it snug, a finger's width above the wrist bone, for better heart-rate readings."],
     "names": ["smartwatch", "smart watch", "apple watch", "galaxy watch", "samsung galaxy watch", "pixel watch",
               "garmin watch",
               "wear os watch", "fitbit sense"],
     "about": ["A smartwatch puts your phone's most useful features on your wrist: it shows notifications, calls "
               "and messages, tracks steps, heart rate, workouts and sleep, and lets you control music, pay with "
               "a tap and use GPS on runs. Many also add safety features like fall detection and emergency SOS."],
     "popular": ["With an iPhone, the Apple Watch is the obvious pick, since it only works with iPhones. On "
                 "Android, look at the Samsung Galaxy Watch or Google Pixel Watch. Garmin watches like the Forerunner "
                 "and Venu are runners' favorites thanks to great GPS and a battery that lasts a week or more, and "
                 "Amazfit is a good budget choice."],
     "choose": ["Start with your phone: the Apple Watch works only with iPhone, while the Galaxy Watch and Pixel "
                "Watch suit Android. Then decide what matters most: battery life (Apple, Samsung and Google need "
                "charging every day or two, Garmin lasts a week or more), fitness features like GPS and heart-rate "
                "tracking, and a size that feels comfortable all day."]},
    {"id": "fitness_tracker",
     "types": ["The main types are wristband trackers like the Fitbit Charge and Xiaomi Smart Band, GPS sports watches "
                "from Garmin and Polar, smart rings such as the Oura, screenless bands like Whoop, and chest straps for "
                "the most accurate heart rate during workouts. Simple clip-on pedometers still exist for counting steps."],
     "tips": ["Nice! Fill in your profile in the app so calories and distance are accurate, set a daily step or "
               "activity goal you can actually hit, and wear it to bed for sleep tracking. Wear it snug, a finger's "
               "width above the wrist bone, for better heart-rate readings."],
     "names": ["fitness tracker", "activity tracker", "fitness band", "fitness watch", "fitbit", "step tracker",
               "step counter", "pedometer", "health tracker", "whoop", "whoop band", "smart band", "mi band"],
     "about": ["A fitness tracker is a slim wristband that counts steps, measures heart rate, and logs workouts, "
               "calories and sleep, then syncs it all to an app on your phone. It's simpler and cheaper than a "
               "smartwatch, and the battery often lasts a week or more."],
     "popular": ["Popular fitness trackers are the Fitbit Charge and Inspire, the Garmin Vivosmart and the Xiaomi "
                 "Smart Band, which is the best value. If you'd rather not have a screen, the Whoop band and the "
                 "Oura ring focus on sleep and recovery, though both need a subscription."],
     "choose": ["Pick by what you'll track: for steps, sleep and heart rate, any Fitbit, Garmin or Xiaomi band does "
                "the job; for running or cycling, get one with built-in GPS so you can leave your phone at home. "
                "Then check battery life (a week or more is common), water resistance for swimming, and whether "
                "key features need a subscription, as with Whoop and Fitbit Premium."]},
    {"id": "smart_ring",
     "names": ["smart ring", "oura", "oura ring", "galaxy ring", "samsung galaxy ring", "ultrahuman ring",
               "ringconn"],
     "about": ["A smart ring is a fitness tracker shaped like a ring: it measures sleep, heart rate, heart-rate "
               "variability, skin temperature and activity, then syncs to an app, with no screen and a battery "
               "that lasts about a week. The Oura Ring is the best known; the Samsung Galaxy Ring and Ultrahuman "
               "Ring Air work without a monthly subscription."]},
    {"id": "smart_glasses",
     "names": ["smart glasses", "ray ban meta", "ray bans meta", "meta glasses", "meta ray ban", "meta ray bans",
               "ar glasses", "augmented reality glasses", "xreal", "echo frames"],
     "about": ["Smart glasses look like normal glasses but add a camera, open-ear speakers, microphones and "
               "sometimes a small display. The Ray-Ban Meta glasses let you take photos and video, listen to "
               "music, take calls and ask an AI assistant hands-free, while display glasses like Xreal project a "
               "big virtual screen for movies, games or work."],
     "popular": ["The best-known smart glasses are the Ray-Ban Meta (camera, open-ear speakers and a voice "
                 "assistant), Xreal and Viture glasses that act as a large virtual screen for your phone, laptop or "
                 "console, and Amazon's Echo Frames, which bring Alexa and audio to everyday frames."]},
    {"id": "vr_headset",
     "types": ["There are standalone headsets that need no other device, like the Meta Quest 3 and 3S; PC VR headsets "
                "that plug into a gaming computer, such as the Valve Index or HTC Vive; console VR, the PlayStation VR2 "
                "for the PS5; and mixed-reality headsets like the Apple Vision Pro that blend apps with the room around "
                "you."],
     "tips": ["Have fun! Clear a play space of about 2 by 2 metres, draw the guardian boundary, and start with "
               "seated or slow games to avoid motion sickness. Beat Saber, Supernatural and FitXR make great "
               "workouts, and take a break every 20 to 30 minutes at first."],
     "names": ["vr headset", "virtual reality headset", "vr goggles", "mixed reality headset", "meta quest",
               "oculus", "oculus quest", "quest 3", "quest 3s", "vision pro", "apple vision pro", "psvr", "psvr2",
               "playstation vr", "vr set", "virtual reality set", "virtual reality", "vr", "vr gaming"],
     "about": ["A VR headset covers your eyes with screens and tracks your head and hands, so you feel inside a "
               "3D world for games, workouts, movies and social apps. Mixed-reality headsets like the Meta Quest "
               "3 can also show your real room through cameras and blend virtual objects into it."],
     "popular": ["The Meta Quest 3 and the cheaper Quest 3S are the most popular because they're standalone, with "
                 "no PC or console needed. PlayStation VR2 suits PS5 owners, PC gamers often link a Quest or use a "
                 "Valve Index, and the Apple Vision Pro is the premium mixed-reality option."]},
    {"id": "wearables",
     "names": ["wearable", "wearable device", "wearable tech", "wearable technology", "wearable gadget",
               "wearable display", "wearable electronics", "wearable computer", "wearable health tech",
               "wearable fitness tech", "wearable health device"],
     "about": ["Wearable tech means gadgets you wear that track or show information: smartwatches and fitness "
               "bands log steps, heart rate and sleep and show phone notifications, smart rings track sleep and "
               "recovery, and smart glasses or headsets put a display in front of your eyes. They sync with an app "
               "on your phone, so you can follow trends over time."],
     "types": ["The most common wearables with displays are smartwatches and fitness bands on your wrist, smart "
               "glasses that show notifications or directions in front of your eyes, and VR or mixed-reality "
               "headsets such as the Meta Quest and Apple Vision Pro. Smart rings like the Oura and smart clothing "
               "track your health without any screen."],
     "popular": ["The most popular wearables are the Apple Watch, Samsung Galaxy Watch and Garmin watches, Fitbit "
                 "and Xiaomi fitness bands, the Oura smart ring, Ray-Ban Meta smart glasses, and the Meta Quest VR "
                 "headset. Wireless earbuds like AirPods count too, and many add health features."]},
    {"id": "smart_clothing",
     "names": ["smart clothing", "smart clothes", "smart fabric", "smart fabrics", "smart textile",
               "smart textiles", "smart garment", "smart shirt", "smart apparel", "e textile", "e textiles",
               "electronic textile", "connected clothing", "wearable clothing", "smart sock", "smart jacket"],
     "not": ["interview", "wedding", "dress code", "formal", "office", "funeral", "dinner", "party",
             "smart casual", "business casual", "dressy", "suit", "outfit", "wear to", "dress"],
     "about": ["Smart clothing has sensors or electronics built into the fabric, so the garment itself can track "
               "things like heart rate, breathing, posture or muscle activity and send the data to your phone. "
               "Examples include shirts and sports bras with heart-rate sensors such as Hexoskin, socks that "
               "analyse your running form, and heated jackets you control from an app."],
     "popular": ["Well-known smart clothing includes Hexoskin shirts that track heart rate and breathing, "
                 "Sensoria socks that analyse running form, Nadi X yoga pants that buzz to correct your pose, and "
                 "battery-heated jackets and gloves you adjust from an app."]},
]

PAIRS = [
    {"id": "wearables.smartwatch_vs_tracker",
     "a": ["@smartwatch"], "b": ["@fitness_tracker", "@smart_ring"],
     "answers": ["A fitness tracker focuses on health basics like steps, heart rate and sleep, with a small screen "
                 "and a battery that lasts a week or more. A smartwatch does all that plus apps, calls, messages, "
                 "payments, music and maps, but usually needs charging every day or two and costs more. Choose a "
                 "tracker for simple health tracking, a smartwatch if you want your phone on your wrist."]},
    {"id": "wearables.apple_watch_vs_others",
     "a": ["apple watch"], "b": ["galaxy watch", "garmin", "fitbit", "pixel watch"],
     "answers": ["The Apple Watch has the best apps and iPhone integration, with ECG, fall detection and Apple Pay, "
                 "but it only works with iPhones and needs charging about daily. Samsung's Galaxy Watch and the Pixel "
                 "Watch are the Android equivalents, while Garmin and Fitbit focus on fitness, with longer battery "
                 "life (Garmin lasts a week or more) and work with both iPhone and Android."]},
    {"id": "wearables.fitbit_vs_garmin",
     "a": ["fitbit"], "b": ["garmin"],
     "answers": ["For running and training, Garmin has the edge: Forerunner watches like the 165 or 265 have "
                 "accurate built-in GPS, free training plans, recovery advice and a battery that lasts days, with no "
                 "subscription. Fitbit, now part of Google, is the friendlier everyday health and sleep tracker, but "
                 "its deeper insights sit behind Fitbit Premium. If fitness is the main goal, get the Garmin; for "
                 "simple step and sleep tracking, a Fitbit is plenty."]},
    {"id": "wearables.vr_vs_ar",
     "a": ["virtual reality", "vr"], "b": ["augmented reality", "ar", "mixed reality"],
     "answers": ["Virtual reality (VR) replaces what you see with a fully digital world, using a headset that "
                 "blocks out your surroundings. Augmented reality (AR) adds digital images on top of the real world, "
                 "like Pokemon Go on a phone or directions shown in smart glasses. Mixed-reality headsets such as "
                 "the Meta Quest 3 and Apple Vision Pro can do both."]},
]

FACETS = [
    # Owners' practical asks (battery, sleep numbers, glasses wearers, washing) ahead of the buying facets.
    {"id": "wearables.battery_saving",
     "any": ["battery", "batteries", "between charges", "between charging"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring"],
              ["last longer", "lasts longer", "make it last", "stretch", "save battery", "saving battery",
               "battery saving", "save the battery", "save power", "saving power", "power saving", "low power",
               "extend", "improve", "drain", "drains", "draining", "drained", "dies", "dying", "die", "dead",
               "barely lasts", "barely last", "only lasts", "only last", "does not last", "do not last",
               "will not last", "runs out", "running out", "run out", "go flat", "goes flat", "tips"]],
     "not": ["charger", "cable", "how long does", "how long do", "how long will", "how often", "replace",
             "replacement", "phone"],
     "answers": ["The screen is the biggest drain, so turn off the always-on display, lower the brightness and "
                 "shorten the screen timeout. Then cut notifications to the apps you need, switch off background "
                 "blood-oxygen and continuous heart-rate readings, use GPS only for workouts, and turn on low-power "
                 "or battery-saver mode. If it's a few years old and still dies quickly, the battery itself may be "
                 "worn out."]},
    {"id": "wearables.sleep_accuracy",
     "any": ["accurate", "accurately", "accuracy", "inaccurate", "reliable", "trust", "precise", "how good is",
             "how good are",
             "really slept", "actually slept"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring", "@wearables", "tracker", "trackers", "sleep app",
               "sleep apps", "my watch", "my band", "my ring", "the watch", "the ring"],
              ["sleep", "slept", "sleeping", "deep sleep", "rem", "sleep stages", "sleep score"]],
     "answers": ["They're fairly good at total sleep time, but the light, deep and REM stages are estimates from "
                 "your movement and heart rate, so treat them as rough trends rather than exact numbers. Feeling "
                 "exhausted after seven hours usually points to sleep quality or timing: an irregular schedule, "
                 "late caffeine or alcohol, or a condition such as sleep apnea, which is worth raising with a "
                 "doctor if it goes on for weeks."]},
    {"id": "wearables.glasses_prescription",
     "any": ["prescription", "prescriptions", "wear glasses", "wear prescription", "my glasses", "regular glasses",
             "normal glasses", "nearsighted", "near sighted", "short sighted", "shortsighted", "farsighted",
             "far sighted", "long sighted", "astigmatism", "wear contacts", "contact lenses", "corrective lenses",
             "reading glasses", "bifocals", "varifocals", "progressive lenses", "over my glasses",
             "with glasses", "with my glasses"],
     "also": [["@smart_glasses", "@vr_headset", "@wearables"]],
     "answers": ["Yes. Ray-Ban Meta and most other camera or audio smart glasses can be ordered with your "
                 "prescription through the brand or an optician, and display glasses like Xreal and Viture take "
                 "clip-in prescription inserts. VR headsets such as the Meta Quest fit over most glasses or take "
                 "snap-in prescription lenses, while the Apple Vision Pro needs Zeiss optical inserts. Check the "
                 "supported prescription range before you buy."]},
    {"id": "wearables.glasses_recording",
     "any": ["record", "records", "recording", "filming", "film people", "privacy", "creepy", "secretly",
             "without them knowing", "without knowing", "tell if someone", "tell if they", "tell when someone",
             "tell when they", "know if someone", "know when someone", "can people tell", "will people know"],
     "also": [["@smart_glasses"]],
     "answers": ["Camera glasses like the Ray-Ban Meta light a small LED on the front whenever they take a photo "
                 "or video, and they won't record if that light is covered, so people nearby can see it. It's "
                 "still polite, and in some places the law, to ask before filming people up close, and many "
                 "gyms, schools, hospitals and changing rooms ban camera glasses outright."]},
    {"id": "wearables.wash_smart_clothing",
     "any": ["wash", "washes", "washing", "washed", "washable", "washing machine", "machine wash", "laundry",
             "launder", "dryer", "tumble dry", "hand wash", "clean it", "clean them"],
     "also": [["@smart_clothing", "shirt", "shirts", "t shirt", "top", "bra", "sports bra", "leggings", "socks",
               "jacket", "vest", "gloves", "clothing", "clothes", "garment", "garments", "apparel", "shorts",
               "compression", "chest strap"],
              ["@smart_clothing", "sensor", "sensors", "electronic", "electronics", "heated", "heating", "battery",
               "batteries", "heart rate", "tracker", "pod", "module", "conductive"]],
     "not": ["washing machine sensor", "dishwasher", "car", "laptop", "keyboard", "phone", "screen", "earbuds",
             "airpods", "watch band", "error", "smart casual"],
     "answers": ["Usually yes, once the electronics are out: unclip the sensor pod or battery pack, close any zips, "
                 "and wash it inside out in a mesh bag on a gentle cold cycle. Skip fabric softener and bleach, "
                 "which can damage the sensors and conductive threads, and let it air-dry rather than going in the "
                 "dryer. Check the care label too, since some brands ask for hand-washing only."]},
    {"id": "wearables.without_phone",
     "any": ["without my phone", "without a phone", "without the phone", "without an iphone", "without my iphone",
             "phone nearby", "phone is not nearby", "leave my phone", "leave the phone", "phone at home", "standalone",
             "need a phone", "need my phone", "need an iphone", "need the phone", "own data plan", "cellular", "lte",
             "esim"],
     "also": [["@smartwatch", "@fitness_tracker"]],
     "not": ["kid", "kids", "child", "children", "son", "daughter"],
     "answers": ["Partly. Without your phone, a watch still tracks workouts, steps, heart rate and sleep, plays "
                 "downloaded music and can pay by tap, then syncs later; texts, calls and app alerts need the phone "
                 "in Bluetooth range or on the same Wi-Fi. A cellular (LTE) model with its own plan, usually about "
                 "$10 a month, calls, texts and streams on its own. An Apple Watch still needs an iPhone to set up."]},
    {"id": "wearables.water",
     "any": ["swim", "swimming", "swims", "pool", "shower", "showering", "waterproof", "water resistant",
             "water resistance", "water proof", "get wet", "in the water", "ocean", "hot tub", "sauna", "5 atm",
             "snorkel", "snorkeling", "surfing", "dive", "diving"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring"]],
     "not": ["swim workout", "swimming workout", "laps burn", "calories"],
     "answers": ["Most are rated water resistant to 50 m (5 ATM), which covers swimming laps, showers and rain, and "
                 "many have a swim mode that counts lengths. They aren't made for diving, water-skiing, hot tubs or "
                 "saunas, where heat and pressure wear down the seals, so rinse yours with fresh water after the "
                 "pool or sea. Check your model, since some budget bands are only splash-proof."]},
    {"id": "wearables.display_glasses_movies",
     "any": ["movie", "movies", "netflix", "films", "tv shows", "watch videos", "watching videos", "watch a movie",
             "big screen", "virtual screen", "gaming", "play games", "steam deck", "nintendo switch"],
     "also": [["@smart_glasses", "display glasses", "video glasses"]],
     "not": ["recording", "record", "film people", "filming", "livestream", "live stream", "post"],
     "answers": ["Yes, display glasses like Xreal and Viture are great for flights and commutes: plug them into your "
                 "phone, tablet, laptop or Switch with a USB-C cable (some phones need an adapter) and they show a big "
                 "virtual screen only you can see. Download your movies first, since plane Wi-Fi rarely streams "
                 "well. Camera glasses like the Ray-Ban Meta have no display, so they can't play video."]},
    {"id": "wearables.apple_watch_android",
     "any": ["android", "samsung", "pixel", "galaxy phone", "galaxy s"],
     "also": [["apple watch", "apple watches"], ["work", "works", "use", "compatible", "connect", "pair", "with"]],
     "answers": ["No, the Apple Watch only works with an iPhone: you need one to set it up and it can't pair with an "
                 "Android phone. On Android, the Samsung Galaxy Watch and Google Pixel Watch are the closest "
                 "equivalents, and Garmin and Fitbit work with both."]},
    {"id": "wearables.watch_kids",
     "any": ["kid", "kids", "child", "children", "son", "daughter", "year old", "tween", "teen", "teenager",
             "grandkids"],
     "also": [["@smartwatch", "@fitness_tracker"]],
     "intent": ["popular", "choose"],
     "answers": ["For kids, look for a watch with GPS tracking, calls to approved contacts and no open internet: "
                 "the Gabb Watch, Verizon Gizmo Watch and Bark Watch are popular, and an Apple Watch with Family "
                 "Setup works without the child having an iPhone. For younger kids who just want step games, the "
                 "Fitbit Ace or Garmin Bounce are fun options."]},
    {"id": "wearables.watch_health",
     "any": ["health problems", "health issues", "heart problems", "heart attack", "afib", "atrial fibrillation",
             "ecg", "ekg", "blood pressure", "blood oxygen", "oxygen level", "oxygen levels", "fall detection",
             "detect a fall", "detect falls", "sleep apnea", "irregular heartbeat", "irregular heart rhythm",
             "save my life", "save lives", "medical"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring", "@wearables"]],
     "answers": ["Smartwatches can flag some health problems early: the Apple Watch, Galaxy Watch, Pixel Watch and "
                 "some Fitbits have ECG apps that check for atrial fibrillation, irregular-rhythm alerts, blood-oxygen "
                 "readings and fall detection that can call emergency services, and recent models warn about signs "
                 "of sleep apnea. They're screening tools, not a diagnosis, so share any alerts with your doctor."]},
    {"id": "wearables.heart_rate_sensor",
     "any": ["track heart rate", "track my heart rate", "measure heart rate", "measure my heart rate",
             "tracks heart rate", "measures heart rate", "heart rate sensor", "heart rate monitor", "read my pulse",
             "measure my pulse", "know my heart rate", "track your heart rate", "measure your heart rate",
             "detect heart rate", "monitor heart rate", "monitor my heart rate"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring", "@wearables", "@headphones"]],
     "answers": ["Most smartwatches and fitness bands shine green LED lights into your wrist and use a light sensor to "
                 "measure how much bounces back: blood absorbs green light, so the reading rises and falls with each "
                 "heartbeat (this is called photoplethysmography). Many also have electrical sensors for an ECG. "
                 "It's accurate at rest; for intense intervals, a chest strap is more precise."]},
    {"id": "wearables.watch_battery",
     "any": ["battery life", "battery last", "battery lasts", "charge it every", "how often do i need to charge",
             "how often do you charge", "how long does the battery", "how long do the batteries"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring"]],
     "answers": ["It depends on the type: an Apple Watch lasts about 18 to 36 hours, Samsung Galaxy and Google Pixel "
                 "Watches a day or two, Garmin sports watches one to two weeks, and simple fitness bands like the "
                 "Fitbit Charge or Xiaomi Smart Band one to three weeks. Always-on displays and GPS workouts drain it "
                 "fastest."]},
    {"id": "wearables.watch_sleep_tracking",
     "any": ["track my sleep", "track sleep", "sleep tracking", "tracks sleep", "monitor my sleep", "monitor sleep"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring", "@wearables"]],
     "answers": ["Yes: most smartwatches, fitness bands and smart rings track sleep using motion and heart-rate "
                 "sensors, estimating how long you slept, your light, deep and REM stages, and how often you woke. "
                 "The numbers are estimates rather than lab-accurate, so watch the trends over weeks. Smart rings "
                 "like the Oura and Garmin or Fitbit devices are known for good sleep tracking."]},
    # Arm-swing step counting: ahead of wearables.watch_accuracy, whose answer doesn't cover a still wrist.
    {"id": "wearables.still_wrist_steps",
     "any": ["stroller", "strollers", "pram", "pushing a cart", "shopping cart", "pushing a buggy", "buggy",
             "wheelbarrow", "treadmill handrail*", "holding the handrail*", "holding the rail*", "arms still",
             "arm still"],
     "also": [["@fitness_tracker", "@smartwatch", "@smart_ring", "tracker", "trackers", "pedometer", "step counter"]],
     "answers": ["Often not fully: wrist trackers count steps from your arm swing, so pushing a stroller or a "
                 "shopping cart, or holding the treadmill rails, can miss a lot of them. Moving the tracker to your "
                 "ankle or clipping it to your waistband, or carrying your phone in a pocket, counts from your legs "
                 "or hips instead. The distance on a GPS watch outdoors still comes out right."]},
    {"id": "wearables.watch_accuracy",
     "any": ["accurate", "accurately", "accuracy", "inaccurate", "reliable", "trust"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring"],
              ["heart rate", "calorie", "calories", "steps", "sleep", "blood pressure", "oxygen", "data",
               "readings", "health"]],
     "answers": ["Wrist trackers are quite accurate for steps and resting heart rate, decent for sleep duration, "
                 "and least reliable for calories burned, which can be off by 20 to 40%. Heart rate during intense "
                 "intervals can lag, so a chest strap is better for serious training. Use the numbers for trends "
                 "rather than exact values."]},
    {"id": "wearables.watch_calls",
     "any": ["answer calls", "answer phone calls", "answer a call", "take calls", "take phone calls", "take a call",
             "make calls", "make phone calls", "make a call", "phone calls", "talk on", "calls on", "call from"],
     "also": [["@smartwatch"]],
     "not": ["without my phone", "without a phone", "without the phone", "phone at home", "cellular", "lte",
             "kid", "kids", "child", "children", "son", "daughter"],
     "answers": ["Yes: the Apple Watch, Galaxy Watch and Pixel Watch let you answer and talk through the watch's own "
                 "speaker and mic while your phone is nearby, and cellular models work with the phone at home. "
                 "Simpler fitness watches and bands, like most Garmins and the Fitbit Charge, only show who's calling "
                 "and let you decline or send a quick reply. For longer calls, connect Bluetooth earbuds to the "
                 "watch."]},
    {"id": "wearables.watch_pay",
     "any": ["pay at", "pay for things", "pay for stuff", "pay with", "pay by", "pay in stores", "tap to pay",
             "contactless", "apple pay", "google pay", "google wallet", "samsung pay", "samsung wallet",
             "garmin pay", "fitbit pay", "mobile payment*", "make payments", "payments"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring"]],
     "answers": ["Yes, if it has NFC: the Apple Watch uses Apple Pay, the Pixel and Galaxy Watch use Google Wallet "
                 "or Samsung Wallet, and most Garmin and newer Fitbit models have Garmin Pay or Google Wallet. Add "
                 "your card in the watch's app on your phone, then hold the watch near the card reader; it works "
                 "anywhere contactless cards are accepted, even with your phone at home."]},
    {"id": "wearables.watch_lifespan",
     "any": ["how long do", "how long does", "how long will", "how many years", "last before", "lifespan",
             "life span", "need a new one", "need to replace", "replace it", "replace my", "wear out", "wears out",
             "worth upgrading", "upgrade my"],
     "also": [["@smartwatch", "@fitness_tracker", "@smart_ring"]],
     "not": ["battery", "batteries", "charge", "charging", "per charge", "a day", "workout", "strap", "band size",
             "screen protector"],
     "answers": ["Most smartwatches and fitness trackers last about 3 to 5 years: the battery slowly loses capacity, "
                 "and after a few years the newest software updates stop arriving, which matters most for Apple Watch "
                 "and Wear OS models. Garmins and simple bands often keep going longer. A battery replacement, about "
                 "$99 through Apple, can add a couple of years if everything else still works."]},
    {"id": "wearables.tracker_weights",
     "any": ["weightlifting", "weight lifting", "lifting weights", "lift weights", "strength training",
             "weight training", "lifting", "reps", "bench press", "squats"],
     "also": [["@fitness_tracker", "@smartwatch", "@smart_ring"]],
     "answers": ["Partly. Most trackers and watches have a strength mode that logs time, heart rate and estimated "
                 "calories, and Garmin and Samsung watches can even count reps automatically, though you'll fix a "
                 "few. Calories for lifting are rough, since heart rate lags behind short sets. To see real "
                 "progress, log your weights and reps in an app like Strong or Hevy alongside the watch."]},
]
