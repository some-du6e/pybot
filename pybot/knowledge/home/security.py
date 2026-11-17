"""Home security in depth: monitored or DIY alarms, what to look for in a camera, wired or
wireless, camera subscriptions, whether cameras deter burglars, smart lock safety, doors, sliding
doors, windows, garage doors, safes, package theft, renter-friendly security and what to do after
a break-in. Camera placement and lock types are in safety.py and choices.py (#141), and what a
device is and popular picks stay with the devices module (knowledge/technology/devices).
`any` names the ask and `also` names the thing; NOT_PHOTO keeps photography and car cameras out."""

CAMERA = ["camera", "cameras", "cam", "cams", "cctv", "surveillance", "doorbell cam*", "doorbell camera*",
          "video doorbell*", "ring doorbell*", "nest cam*", "arlo", "wyze", "blink camera*", "eufy", "reolink"]
HOME_SEC = ["security", "home", "house", "property", "outdoor", "outside", "front door", "porch", "driveway",
            "yard", "backyard", "garage", "burglar*", "intruder*", "doorbell*", "break in*", "theft", "thieves",
            "apartment", "front yard", "back door"]
NOT_PHOTO = ["photo*", "picture*", "photograph*", "instagram", "vlog*", "youtube", "lens", "lenses", "dslr",
             "mirrorless", "selfie*", "webcam*", "zoom", "video call*", "dash cam*", "dashcam*", "trail cam*",
             "action cam*", "gopro", "baby monitor*", "pet cam*", "laptop", "speed camera*", "traffic camera*",
             "body cam*", "camera roll", "camera app", "film*", "filming", "record myself", "workout*", "stream*",
             "twitch", "content", "nursery"]
ALARM = ["security system*", "alarm system*", "home security", "alarm company", "alarm companies", "adt",
         "simplisafe", "vivint", "ring alarm", "abode", "burglar alarm*", "house alarm*", "home alarm*",
         "security company", "security companies", "alarm monitoring", "alarm", "alarms"]
SMART_LOCK = ["smart lock*", "smart door lock*", "keyless lock*", "keyless entry", "keypad lock*", "keypad door lock*",
              "smart deadbolt*", "electronic lock*", "electronic door lock*", "digital lock*", "digital door lock*",
              "wifi lock*", "wi fi lock*", "august lock*", "yale lock*", "schlage encode", "fingerprint lock*",
              "fingerprint door lock*"]
NOT_ONLINE = ["computer", "laptop", "account*", "password*", "wifi network", "wi fi network", "router", "online",
              "email", "identity", "cyber*", "social security", "job security", "security deposit", "deposit",
              "security clearance", "security guard*", "airport", "tsa"]

ENTRIES = [
    {"id": "home.security.monitored_or_diy",
     "any": ["professional monitoring", "professionally monitored", "monitored", "monitoring", "self monitor*",
             "self install*", "diy", "do it myself", "install it myself", "set it up myself", "do it yourself"],
     "also": [ALARM],
     "not": ["baby monitor*", "blood pressure", "heart rate", "credit", "glucose", "computer monitor*", "screen time",
             "smoke alarm*", "fire alarm*", "alarm clock*", "wake up"],
     "answers": ["For most homes a DIY system is plenty: kits from SimpliSafe, Ring Alarm or Abode cost about $200 to "
                 "$400, go up in an hour with peel-and-stick sensors, and you can watch them yourself through the app "
                 "for free. Professional monitoring, about $20 to $30 a month with those brands and more with ADT or "
                 "Vivint, adds a 24/7 center that calls you and sends police or fire, and often lowers your home "
                 "insurance premium."]},

    {"id": "home.security.camera_features",
     "any": ["feature*", "look for", "specs", "resolution", "choose", "choosing", "pick", "which one", "which camera*",
             "what kind", "what type", "good one", "best", "recommend*", "buy", "buying"],
     "also": [CAMERA, HOME_SEC],
     "not": NOT_PHOTO + ["where", "wired", "wireless", "subscription*", "deter*"],
     "answers": ["Look for at least 1080p video (2K makes faces and plates readable), night vision, a wide 110 to 140 "
                 "degree view, motion alerts with person detection, two-way audio, and a weatherproof rating like "
                 "IP65 for outdoor use. Check how it stores footage: a microSD card or home base avoids monthly fees, "
                 "while cloud plans run about $3 to $10 a month. Eufy, Reolink, Arlo, Ring and Wyze are popular "
                 "picks."]},

    {"id": "home.security.smart_lock_safety",
     "any": ["safe", "secure", "hack*", "hackable", "safer", "worth it", "good idea", "reliable", "risk*",
             "pros and cons", "downside*", "trust", "security", "vulnerable", "break into", "picked",
             "dead battery", "batteries die", "battery dies", "power goes out", "internet goes down",
             "wifi goes down", "wi fi goes down"],
     "also": [SMART_LOCK],
     "weight": 0.05,
     "answers": ["A good smart lock is about as secure as a regular deadbolt, since most break-ins are forced doors, "
                 "not hacked locks. Pick one with an ANSI/BHMA Grade 1 or 2 rating from a brand like Schlage, Yale or "
                 "August, turn on two-factor login in its app and keep the firmware updated. Choose a model with a "
                 "key or keypad backup, change the batteries when it warns you, and give guests temporary codes "
                 "instead of your own."]},

    {"id": "home.security.cheap_upgrades",
     "any": ["more secure", "secure my home", "secure my house", "secure our home", "secure our house",
             "secure my apartment", "secure my place", "secure the house", "secure the home", "burglar proof*",
             "burglarproof*", "deter burglar*", "deter thieves", "deter intruder*", "prevent break in*",
             "prevent a break in", "prevent burglar*", "prevent burglary", "keep burglars", "keep intruders",
             "keep thieves", "break ins", "burglaries", "home security tips", "security tips", "safer from burglar*",
             "protect my home from", "protect my house from", "protect our home from", "harder to break into",
             "less of a target", "home invasion*"],
     "not": NOT_ONLINE + ["business", "store", "office", "school", "work", "workplace",
                          "car", "car's", "bike", "bicycle", "sliding", "patio door*", "garage", "window*", "renter*",
                          "renting", "rental", "landlord", "vacation", "holiday", "away", "travel*", "abroad",
                          "trip", "hotel", "phone", "iphone", "android", "app", "apps", "data", "privacy"],
     "answers": ["The cheapest upgrades do the most: swap the short screws in your door strike plates and hinges for "
                 "3-inch (7.5 cm) ones that reach the studs, add a Grade 1 deadbolt, and put motion-sensor lights over "
                 "the doors and driveway. Lock every window, lay a bar in sliding-door tracks, trim shrubs near entry "
                 "points, and put lamps on timers or smart plugs so the house looks lived in. A visible camera or "
                 "video doorbell at the front door adds a strong deterrent."]},

    {"id": "home.security.components",
     "any": ["components", "parts", "pieces", "what comes with", "what is included", "equipment", "made up of",
             "consist of", "consists of", "what do i need for"],
     "also": [ALARM],
     "not": ["smoke alarm*", "fire alarm*", "alarm clock*", "car alarm*", "car", "car's", "phone", "computer",
             "laptop", "software", "network", "replacement part*", "spare part*", "broken"],
     "answers": ["A typical system has a hub or base station with a siren, a keypad or app to arm it, contact sensors "
                 "on doors and windows, and motion sensors for hallways and main rooms, often with glass-break, "
                 "smoke, carbon monoxide and water-leak sensors, cameras and a video doorbell added on. It all "
                 "connects to an app, and optional professional monitoring calls you and sends help when an alarm "
                 "trips."]},

    {"id": "home.security.renter",
     "any": ["renter*", "renting", "rental", "landlord", "lease", "tenant*", "dorm", "without drilling", "no drilling",
             "can not drill", "not allowed to drill", "without damaging", "no holes"],
     "also": [["secure", "security", "burglar*", "break in*", "break ins", "intruder*", "door lock*", "deadbolt*",
               "alarm system*", "security camera*", "door alarm*", "safer from", "feel safe", "feel safer",
               "safe at night"]],
     "not": NOT_ONLINE + ["car", "car's", "insurance claim"],
     "answers": ["You can secure a rental without drilling: a door security bar or a wedge alarm under the door at "
                 "night, a portable door lock, and stick-on door and window sensors from SimpliSafe, Ring or Wyze "
                 "that need no wiring. A battery camera or video doorbell comes with you when you move. Ask your "
                 "landlord to rekey the locks before you move in, and get renters insurance, which often costs about "
                 "$15 to $20 a month."]},

    {"id": "home.security.do_cameras_deter",
     "any": ["deter*", "deterrent*", "scare away", "scare off", "keep burglars away", "keep thieves away",
             "actually work", "really work", "do they work", "does it work", "effective", "stop burglar*",
             "prevent burglar*", "prevent break in*", "prevent theft", "make a difference"],
     "also": [CAMERA + ALARM + ["fake camera*", "dummy camera*", "yard sign*", "security sign*", "alarm sign*",
                                "motion light*", "motion sensor light*"]],
     "not": NOT_PHOTO + ["police", "smoke alarm*", "fire alarm*", "alarm clock*", "wake up", "pest*", "bird*",
                         "deer", "squirrel*", "raccoon*", "cat*", "dog*", "mosquito*"],
     "answers": ["Yes, mostly: in a well-known University of North Carolina survey of convicted burglars, about 60% "
                 "said they'd pick another target if they spotted an alarm or cameras, and about half would leave if "
                 "an alarm went off. Cameras work best layered with good locks and motion lights, and placed where "
                 "they're visible at the front door. Dummy cameras fool some opportunists but not anyone who looks "
                 "closely, and real footage helps police and your insurer."]},

    {"id": "home.security.wired_or_wireless",
     "any": ["wired", "wireless", "battery powered", "battery operated", "battery camera*", "hardwired", "hard wired",
             "poe", "plug in", "plugged in"],
     "also": [CAMERA, HOME_SEC],
     "not": NOT_PHOTO,
     "answers": ["Wired cameras, often PoE (one Ethernet cable for power and data), record around the clock, never "
                 "need charging and don't depend on Wi-Fi, but you have to run cables through walls. Wireless battery "
                 "cameras like Ring, Arlo or Blink go up in minutes and suit renters, but need recharging every few "
                 "months and mostly record short motion clips. Go wired for entrances you want covered 24/7 and "
                 "wireless for easy add-ons."]},

    {"id": "home.security.home_safe",
     "any": ["home safe", "home safes", "fireproof safe*", "fire proof safe*", "fire resistant safe*", "fireproof box*",
             "fire proof box*", "wall safe*", "floor safe*", "document safe*", "buy a safe", "buying a safe",
             "get a safe", "getting a safe", "kind of safe", "type of safe", "types of safe*", "safe for my valuables",
             "safe for valuables", "safe for documents", "safe for my documents", "safe for important",
             "personal safe*", "small safe*", "a safe in my", "a safe for my"],
     "not": ["gun*", "firearm*", "rifle*", "hotel", "room safe*", "dog", "cat", "baby", "food", "toys"],
     "answers": ["For papers and valuables, get a safe with a UL fire rating of at least 1 hour (UL 72 Class 350) and "
                 "a water-resistance rating if floods are a risk where you live. A steel body and a bolt-down kit "
                 "matter more than size, so a thief can't carry it off: bolt it to the floor in a closet or basement "
                 "corner. Keypads are quick, but pick one with a key backup, and keep irreplaceable originals like "
                 "deeds and wills in a bank safe deposit box."]},

    {"id": "home.security.sliding_door",
     "any": ["sliding door*", "sliding glass door*", "patio door*", "slider door*", "sliding patio door*",
             "glass door*", "french door*", "balcony door*"],
     "also": [["secure", "security", "lock*", "safe", "safer", "burglar*", "break in*", "intruder*", "pry", "forced",
               "lift*", "reinforce*", "bar", "stop someone", "keep someone"]],
     "not": ["shower", "clean*", "stuck", "sticks", "sticking", "hard to open", "hard to slide", "track clean*",
             "screen door*", "curtain*", "blind*", "dog door*", "pet door*", "fridge", "cabinet*", "oven"],
     "answers": ["Lay a cut dowel or a security bar in the bottom track so the door can't slide even if the latch is "
                 "forced, and add a secondary foot lock or loop lock, since stock latches are weak. Drive a couple of "
                 "screws into the top track or fit anti-lift blocks so the panel can't be lifted out of its frame. A "
                 "contact or glass-break sensor and clear security film on the glass finish the job."]},

    {"id": "home.security.package_theft",
     "any": ["package theft", "porch pirate*", "stolen package*", "package stolen", "packages stolen", "packages",
             "package", "deliveries", "delivery", "parcels", "parcel"],
     "also": [["stolen", "steal*", "theft", "thief", "thieves", "pirate*", "safe", "secure", "protect*", "missing",
               "disappear*", "taken", "swiped", "keep getting", "keeps getting"]],
     "not": ["vacation", "travel", "holiday package*", "software", "benefits", "compensation", "salary", "npm",
             "python", "food delivery", "pizza", "uber eats", "doordash", "grocery", "groceries", "baby", "pregnan*",
             "labor", "never arrived", "did not arrive", "has not arrived", "refund", "lost in the mail", "late",
             "delayed", "package holiday*", "tour package*", "send", "sending", "ordering", "order", "orders", "customs",
             "international*"],
     "answers": ["Ship to a pickup point instead, like an Amazon Locker or Hub, a UPS Access Point, a FedEx or post "
                 "office pickup, or your workplace, or ask a neighbor who's home. Use the delivery instructions to "
                 "ask for a spot out of view, schedule deliveries for days you're in, and add a lockable package box "
                 "and a video doorbell that alerts you when the driver arrives. For anything expensive, require a "
                 "signature."]},

    {"id": "home.security.camera_subscription",
     "any": ["subscription*", "monthly fee*", "monthly cost*", "monthly plan*", "pay monthly", "pay every month",
             "cloud storage", "cloud plan*", "cloud recording*", "local storage", "sd card*", "micro sd", "microsd",
             "without a subscription", "no subscription", "fees"],
     "also": [CAMERA + ["doorbell*", "ring", "nest", "arlo", "blink", "security system*"]],
     "not": NOT_PHOTO + ["streaming", "netflix", "spotify", "phone plan*", "gym"],
     "answers": ["Not always. Ring, Arlo and Blink save recordings only with a cloud plan, roughly $3 to $10 a month "
                 "per camera or $10 to $20 for the whole home, and without one you mostly get live view and alerts "
                 "(Nest keeps a few hours of event history free). Eufy, Reolink, Wyze and TP-Link Tapo can record "
                 "free to a microSD card or a home base, and Blink's Sync Module 2 can save clips to a USB stick."]},

    {"id": "home.security.front_door",
     "any": ["front door*", "back door*", "entry door*", "exterior door*", "door frame*", "doorframe*",
             "strike plate*", "deadbolt*", "door lock*", "doors"],
     "also": [["secure", "security", "reinforce*", "kick*", "stronger", "burglar*", "break in*", "intruder*", "safer",
               "harder to", "forced", "pick proof", "bump*"]],
     "not": ["sliding", "patio", "garage", "car", "car's", "shoes", "entryway", "organiz*", "decor*", "paint*", "color",
             "colour", "wreath*", "smart lock*", "kid*", "toddler*", "child*", "baby", "pet*", "dog*", "cat*",
             "draft*", "drafty", "squeak*"],
     "weight": 0.05,
     "answers": ["Most kicked-in doors give way at the frame, not the lock, so swap the short strike-plate and hinge "
                 "screws for 3-inch (7.5 cm) screws that reach the wall studs, or add a door reinforcement kit. Use "
                 "a solid-core wood, steel or fiberglass door and a Grade 1 deadbolt with a full 1-inch (2.5 cm) "
                 "throw, and add a wide-angle peephole or video doorbell so you can see who's there before you "
                 "open."]},

    {"id": "home.security.after_break_in",
     "any": ["was broken into", "were broken into", "got broken into", "been broken into", "someone broke into",
             "somebody broke into", "someone broke in", "somebody broke in", "burglars broke in", "thieves broke in",
             "had a break in", "burglarized", "burgled", "got robbed", "were robbed", "was robbed", "been robbed"],
     "not": ["car", "car's", "truck", "vehicle", "van", "computer", "account", "email", "phone", "hacked", "online", "wallet",
             "purse", "on the street", "mugged", "store", "shop", "business", "office", "bike", "bicycle", "vacation",
             "trip", "travel*", "abroad", "hotel", "airbnb", "subway", "train", "bus"],
     "answers": ["I'm sorry, that's frightening. If anyone might still be inside, leave and call 911; otherwise call "
                 "the police non-emergency line and don't touch anything until they've seen it. Photograph the "
                 "damage and list what's missing, with serial numbers and receipts if you have them, for the police "
                 "report and your insurer. Then repair the entry point, change or rekey the locks, and cancel any "
                 "stolen cards."]},

    {"id": "home.security.garage",
     "any": ["garage door*", "garage"],
     "also": [["secure", "security", "burglar*", "break in*", "hack*", "thief", "thieves", "intruder*", "stolen",
               "steal*", "safer from"]],
     "not": ["garage sale", "organiz*", "declutter*", "storage", "clean*", "floor", "paint*", "convert*", "gym",
             "insulat*", "band"],
     "answers": ["Keep the garage door closed whenever you're not right there, and lock the door between the garage "
                 "and the house like any exterior door. Don't leave the remote clipped in a car parked outside, add a "
                 "smart controller like myQ so you can check and close it from your phone, and zip-tie the emergency "
                 "release or fit a shield so it can't be hooked open through the top gap. Frosted film on garage "
                 "windows hides what's inside."]},

    {"id": "home.security.windows",
     "any": ["window", "windows"],
     "also": [["secure", "security", "burglar*", "break in*", "intruder*", "lock", "locks", "locking", "safer from",
               "pry", "forced", "jimmy*"]],
     "not": ["windows 10", "windows 11", "microsoft", "computer", "laptop", "pc", "software", "update*", "car",
             "browser", "tab", "tabs", "pop up", "screen", "kid*", "child*", "toddler*", "baby", "fall*", "draft*",
             "drafty", "clean*", "curtain*", "blind*", "condensation", "sliding door*"],
     "answers": ["Make sure every window has a working lock and actually gets locked, especially on the ground floor "
                 "and at the back, and add pin locks or sash stops so double-hung windows open only a few inches for "
                 "air. Clear security film makes glass much harder to break through, contact or glass-break sensors "
                 "tie windows into an alarm, and trimming shrubs below them takes away a burglar's cover."]},
]
