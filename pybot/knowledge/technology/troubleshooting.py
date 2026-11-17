"""Fixing common tech problems, likely cause first, then two or three fixes: video calls that
freeze or echo, slow computers and phones, slow or dropping Wi-Fi, weak phone signal, battery
drain, overheating, printers, frozen apps, devices that won't turn on, full storage, Bluetooth,
forgotten passwords, charging, water damage, cracked screens and random restarts.
Statements count: "my laptop is so slow" has no question mark but still needs the fix.
Entries ending in _phrase share an answer with their sibling but need no `also` group, because
the phrase already names the problem ("bad wifi", "wifi extender")."""

PHONE = ["phone", "phones", "phone's", "smartphone", "smartphones", "smartphone's", "iphone", "iphones",
         "iphone's", "android", "cellphone", "cell phone", "mobile", "tablet", "tablets", "ipad", "ipads"]
COMPUTER = ["computer", "computers", "computer's", "laptop", "laptops", "laptop's", "pc", "pcs", "mac", "macbook",
            "macbooks", "desktop", "chromebook", "windows", "imac"]
DEVICE = PHONE + COMPUTER + ["device", "devices"]
WIFI = ["wi fi", "wifi", "internet", "connection", "broadband", "router", "network"]
VIDEO_CALL = ["video call*", "video chat*", "video conferenc*", "video meeting*", "zoom", "facetime", "skype",
              "google meet", "microsoft teams", "ms teams", "teams call*", "teams meeting*", "webex",
              "online meeting*", "virtual meeting*", "conference call*"]
CAMERA_ZOOM = ["lens", "lenses", "optical zoom", "digital zoom", "zoom in", "zoom out", "binocular*", "telescope",
               "dslr", "mirrorless", "zoom lens"]
SLOW = ["slow", "slower", "slowly", "slowing", "sluggish", "lag", "lags", "lagging", "laggy", "takes forever",
        "taking forever", "speed up", "speed it up", "faster", "so long to", "ages to"]
BUYING = ["buy", "buying", "new phone", "new laptop", "new computer", "which phone", "which laptop",
          "which computer", "recommend*", "upgrade to", "best phone", "best laptop"]
NOT_PEOPLE = ["relationship*", "partner", "friend", "friends", "family", "kid", "kids", "son", "daughter",
              "feel", "feeling", "emotional", "husband", "wife", "boyfriend", "girlfriend", "flight", "flights",
              "layover", "train", "bus"]

SLOW_INTERNET = ("Restart the modem and router first (unplug both for 30 seconds), then run a speed test at "
                 "speedtest.net right next to the router. If it's fast there, the problem is Wi-Fi range: move "
                 "the router to a central, raised spot away from walls and appliances, or add a mesh system for "
                 "a big home. If it's slow even next to the router, compare the result with the speed you pay "
                 "for and call your provider.")
WIFI_DROPS = ("Restart the modem and router (unplug both for 30 seconds) and the device itself. If only one "
              "device drops or won't connect, forget the network and rejoin with the password, then update that "
              "device; if every device has trouble, move the router somewhere central and away from microwaves "
              "and thick walls, update its firmware, and ask your provider to check the line, which they can "
              "test remotely.")
WONT_TURN_ON = ("Plug it into a charger you know works and leave it for 15 to 30 minutes, since a fully drained "
                "battery can look dead. Then force a restart by holding the power button for 10 to 20 seconds (on "
                "an iPhone, press volume up, volume down, then hold the side button). If you hear sounds or see "
                "lights but the screen stays black, turn the brightness up or try an external monitor; if "
                "nothing happens at all, the battery or charging port likely needs a repair shop.")

ENTRIES = [
    {"id": "technology.troubleshoot.video_call_connection",
     "any": VIDEO_CALL,
     "also": [["freez*", "frozen", "choppy", "lag", "lags", "lagging", "laggy", "drop", "drops", "dropping",
               "dropped", "quality", "blurry", "pixelat*", "cutting out", "cuts out", "keeps cutting", "delay",
               "delayed", "stutter*", "buffer*", "glitch*", "disconnect*", "crash*", "slow", "grainy",
               "poor connection", "bad connection", "unstable"]],
     "not": CAMERA_ZOOM + ["secure", "security", "safe", "privacy", "hack*"],
     "answers": ["Choppy or frozen video is almost always the connection. Move closer to the router or plug in "
                 "with an Ethernet cable, close other apps and browser tabs, and pause downloads, streaming or "
                 "cloud backups on other devices. If it still stutters, update the app, switch off HD video or "
                 "your camera for a moment, and run a speed test: a smooth video call needs about 3 to 4 Mbps up "
                 "and down."]},
    {"id": "technology.troubleshoot.video_call_audio",
     "any": VIDEO_CALL,
     "also": [["echo", "echoing", "hear me", "can not hear", "no sound", "audio", "microphone", "mic",
               "muffled", "feedback", "hear myself", "background noise", "noise", "noisy", "volume", "hearing",
               "hear people", "hear them", "hear anyone", "hear others", "hear the", "sound", "mute", "muted"]],
     "not": CAMERA_ZOOM + ["secure", "security", "safe", "privacy", "hack*", "freez*", "frozen", "choppy"],
     "answers": ["Echo usually means someone's speakers are feeding back into their microphone, so the quickest "
                 "fix is headphones or earbuds with a mic. If people can't hear you, check the app's audio "
                 "settings to make sure the right microphone is selected and not muted, allow microphone access "
                 "in your system's privacy settings, and turn on noise suppression in Zoom, Teams or Meet to cut "
                 "background sounds."]},
    {"id": "technology.troubleshoot.slow_computer",
     "any": COMPUTER,
     "also": [SLOW + ["running slow"]],
     "not": BUYING + ["slow cooker", "cooker", "internet", "wi fi", "wifi", "connection", "typing", "type faster",
                      "learn faster", "read faster", "battery", "charg*", "slow motion"],
     "answers": ["Restart it first, since days of uptime clog the memory, then see what's hogging it in Task "
                 "Manager on Windows (Ctrl+Shift+Esc) or Activity Monitor on a Mac. Uninstall programs you don't "
                 "use, stop apps from launching at startup, keep at least 15% of the drive free, and install "
                 "updates. If it's still slow and has an old hard drive or only 4 GB of RAM, switching to an SSD "
                 "or adding memory makes a huge difference."]},
    {"id": "technology.troubleshoot.slow_phone",
     "any": PHONE,
     "also": [SLOW],
     "not": BUYING + ["internet", "wi fi", "wifi", "connection", "data", "charg*", "battery", "slow motion",
                      "slow cooker"],
     "answers": ["Restart it, then free up space: phones slow down when storage is nearly full, so aim to keep "
                 "10 to 20% free. Update the system and apps, delete or offload apps you don't use, and turn off "
                 "background app refresh for the ones that don't need it. If it's several years old and still "
                 "sluggish after that, backing it up and doing a factory reset often makes it feel new."]},
    {"id": "technology.troubleshoot.slow_internet",
     "any": WIFI + ["download", "downloads", "downloading", "streaming", "netflix", "buffering"],
     "also": [["slow", "slower", "slowly", "speed up", "faster", "lag", "lags", "lagging", "laggy", "buffer*",
               "sluggish", "keeps loading", "takes forever", "taking forever", "dead zone*", "far from",
               "other room*", "upstairs", "downstairs", "every room", "whole house", "coverage", "weak"]],
     "not": ["slow cooker", "environment*", "planet", "carbon", "slow motion", "dating", "social network*",
             "networking"] + VIDEO_CALL + NOT_PEOPLE,
     "answers": [SLOW_INTERNET]},
    {"id": "technology.troubleshoot.slow_internet_phrase",
     "any": ["bad wifi", "bad wi fi", "bad internet", "poor connection", "bad connection", "weak wifi",
             "weak wi fi", "slow internet", "slow wifi", "slow wi fi", "improve my wifi", "improve my wi fi",
             "improve my internet", "boost my wifi", "boost my wi fi", "better wifi", "better wi fi",
             "wifi booster*", "wi fi booster*", "wifi extender*", "wi fi extender*", "range extender*",
             "improve wifi", "boost wifi", "wifi signal", "wi fi signal", "spotty wifi", "spotty wi fi",
             "spotty internet", "terrible wifi", "terrible internet", "internet is terrible", "wifi is terrible"],
     "not": ["slow cooker", "dating", "networking"] + VIDEO_CALL + NOT_PEOPLE,
     "answers": [SLOW_INTERNET]},
    {"id": "technology.troubleshoot.wifi_drops",
     "any": WIFI,
     "also": [["keeps dropping", "drops", "dropping", "disconnect*", "cuts out", "cutting out", "keeps going out",
               "goes out", "on and off", "keeps losing", "lose connection", "losing connection", "unstable",
               "intermittent*", "can not connect", "will not connect", "not connecting", "no internet",
               "stopped working", "not working", "is down", "went down", "keeps going down", "connected but",
               "does not work", "will not work", "keeps disconnecting", "lost connection", "trouble connecting",
               "problems connecting", "problem connecting", "issues connecting", "keeps saying",
               "no connection", "works on my phone", "but not my laptop", "but not on my laptop",
               "not my computer", "but not my computer", "only my laptop", "only on my laptop", "one device",
               "only one device", "except my", "every device but"]],
     "not": ["dating", "social network*", "networking", "public", "hotel", "airport"] + VIDEO_CALL + NOT_PEOPLE,
     "answers": [WIFI_DROPS]},
    {"id": "technology.troubleshoot.phone_signal",
     "any": ["no signal", "weak signal", "bad signal", "poor signal", "signal is weak", "signal is bad",
             "low signal", "no service", "no bars", "one bar", "bad reception", "poor reception", "no reception",
             "dropped calls", "calls keep dropping", "calls drop", "cell signal", "phone signal", "cell service",
             "signal strength", "dead spot*"],
     "also": [PHONE + ["cell", "calls", "call", "carrier", "texts"]],
     "not": ["wi fi", "wifi", "router", "tv", "radio", "satellite", "traffic", "turn signal"],
     "answers": ["Turn on Wi-Fi calling (in your phone's call or cellular settings) so calls and texts go over your "
                 "home internet, and toggle airplane mode on and off to reconnect to the nearest tower. Signal is "
                 "usually better near windows and upstairs; if it's weak everywhere at home, ask your carrier "
                 "about a signal booster, or check other carriers' coverage maps for your street."]},
    {"id": "technology.troubleshoot.phone_battery",
     "any": ["battery", "batteries", "battery's", "battery life"],
     "also": [PHONE + ["watch", "smartwatch"],
              ["drain*", "dies", "dying", "die", "runs out", "running out", "goes down", "does not last",
               "last longer", "lasts", "life", "save", "saving", "quickly", "fast", "faster", "short", "health",
               "hold a charge", "holding a charge", "drops", "percent", "overnight", "improve", "extend",
               "conserve", "preserve", "keeps dying", "dead"]],
     "not": BUYING + COMPUTER + ["car", "cars", "vehicle", "electric", "ev", "aa", "aaa", "smoke", "remote",
                                 "charger to buy"],
     "answers": ["The biggest drains are screen brightness, apps running in the background and a weak signal. "
                 "Check Settings > Battery to see which apps use the most and restrict or delete them, turn on "
                 "auto-brightness and dark mode, and switch on Low Power Mode (iPhone) or Battery Saver "
                 "(Android). If battery health has dropped below about 80%, a battery replacement costs far less "
                 "than a new phone and brings back all-day life."]},
    {"id": "technology.troubleshoot.laptop_battery",
     "any": ["battery", "batteries", "battery's", "battery life"],
     "also": [COMPUTER,
              ["drain*", "dies", "dying", "die", "runs out", "running out", "goes down", "does not last",
               "last longer", "lasts", "life", "save", "saving", "quickly", "fast", "faster", "short", "health",
               "hold a charge", "holding a charge", "drops", "percent", "improve", "extend", "conserve",
               "keeps dying", "dead"]],
     "not": BUYING + ["car", "cars", "vehicle", "electric", "ev"],
     "answers": ["Lower the screen brightness, close apps and browser tabs you aren't using (Chrome with many tabs "
                 "is a big drain), and turn on Battery Saver on Windows or Low Power Mode on a Mac. The battery "
                 "settings show which apps use the most power. Laptop batteries wear out after a few hundred "
                 "charge cycles, so if the battery health report shows it well below its original capacity, a "
                 "replacement battery is the real fix."]},
    {"id": "technology.troubleshoot.overheating",
     "any": ["overheat*", "gets hot", "getting hot", "gets really hot", "too hot", "very hot", "running hot",
             "heats up", "heating up", "gets warm", "getting warm", "burning hot"],
     "also": [DEVICE + ["console", "charger"]],
     "not": ["weather", "outside", "car", "engine", "dog", "cat", "baby", "body", "room", "house", "oven", "stove",
             "summer", "shower", "bath", "pan", "oil", "attic"],
     "answers": ["Some warmth while charging, gaming or on video calls is normal. If it gets uncomfortably hot, "
                 "take it out of its case, keep it out of direct sun and off soft surfaces like beds (laptops need "
                 "their vents clear), close heavy apps, and avoid using it while it charges. For a laptop, blowing "
                 "dust out of the vents with compressed air often fixes it, and a phone that heats up while idle "
                 "may have a failing battery or a runaway app."]},
    {"id": "technology.troubleshoot.printer_connection",
     "any": ["printer", "printers", "printer's"],
     "also": [["offline", "not printing", "will not print", "not working", "not connecting", "can not connect",
               "will not connect", "connect", "connecting", "error", "stuck", "problem", "problems", "issue",
               "issues", "trouble", "fix", "keeps saying", "wifi", "wi fi", "wireless", "does not print",
               "not showing up", "can not find", "queue", "nothing happens", "stopped working"]],
     "not": ["3d printer*", "buy", "buying", "recommend*", "which printer", "best printer"],
     "answers": ["Turn the printer and your computer off and on, and restart the router if it's a Wi-Fi printer, "
                 "since most \"offline\" errors are a dropped connection. Check that the printer is on the same "
                 "Wi-Fi network as your computer, clear stuck jobs from the print queue, and set it as the "
                 "default printer. If it still won't connect, remove it in Settings and add it again, or install "
                 "the latest driver or app from the maker's website."]},
    {"id": "technology.troubleshoot.printer_quality",
     "any": ["printer", "printers", "printer's"],
     "also": [["streak*", "faded", "blank", "lines", "smudg*", "quality", "light", "missing colors",
               "wrong color*", "jam", "jams", "jammed", "jamming", "paper jam*", "ink", "toner", "blurry"]],
     "not": ["3d printer*", "buy", "buying", "recommend*", "which printer", "best printer", "photo prints",
             "art prints", "screen print*", "block print*", "fabric", "t shirt*", "shirt*"],
     "answers": ["For streaks, faded or blank pages, run the printer's head-cleaning or nozzle-check tool (in its "
                 "settings menu or app) once or twice and check the ink or toner levels; cartridges that sat "
                 "unused may have dried, so reseat or replace them. For a paper jam, turn the printer off, open "
                 "every access door and pull the paper out slowly in the direction it travels, then fan the stack "
                 "before reloading."]},
    {"id": "technology.troubleshoot.frozen",
     "any": ["freez*", "frozen", "not responding", "unresponsive", "locks up", "locking up", "keeps crashing",
             "crash", "crashes", "crashing", "crashed", "hangs"],
     "also": [DEVICE + ["app", "apps", "program", "programs", "software", "browser", "chrome", "screen",
                        "game", "games", "excel", "mouse", "cursor"]],
     "not": VIDEO_CALL + ["weather", "cold", "outside", "car", "cars", "freezer", "food", "pipes", "winter",
                          "ice", "frost*", "stock market", "meal", "meals", "bike", "bicycle", "motorcycle",
                          "plane", "hands", "feet", "toes", "fingers", "chicken", "meat", "bread", "fruit",
                          "vegetable*", "soup", "leftovers", "picture*", "art", "shelf", "shelves", "tv",
                          "curtain*", "crash course*", "crash diet*", "market crash"],
     "answers": ["Force it to restart first: hold the power button for about 10 seconds, or on Windows press "
                 "Ctrl+Shift+Esc and end the frozen program in Task Manager (Cmd+Option+Esc on a Mac). Once it's "
                 "back, install updates for the system and the app, and make sure at least 10 to 15% of storage "
                 "is free. If one app keeps crashing, uninstall and reinstall it; if everything freezes, "
                 "overheating or a failing drive may be the cause, so back up your files."]},
    {"id": "technology.troubleshoot.wont_turn_on",
     "any": ["will not turn on", "does not turn on", "not turning on", "can not turn on", "will not start",
             "will not boot", "not booting", "does not boot", "black screen", "will not power on",
             "not powering on", "does not power on", "is dead", "completely dead", "will not come on",
             "does not come on", "stuck on the logo", "stuck on the apple logo", "stuck on boot",
             "screen went black", "screen is black", "will not wake up"],
     "also": [DEVICE],
     "not": ["car", "cars", "engine", "truck", "motorcycle", "dishwasher", "washing machine", "oven", "heater",
             "air conditioner", "furnace", "tv", "television", "battery is dead", "car battery"],
     "answers": [WONT_TURN_ON]},
    {"id": "technology.troubleshoot.storage_full",
     "any": ["storage full", "storage is full", "out of storage", "out of space", "no space", "not enough storage",
             "not enough space", "running out of storage", "running out of space", "free up space",
             "free up storage", "storage almost full", "low storage", "low on storage", "full storage",
             "more storage", "clear space", "clear up space", "make space", "make room", "storage space",
             "memory is full", "memory full", "storage"],
     "also": [DEVICE + ["icloud", "gmail", "google drive", "photos", "apps"]],
     "not": ["closet*", "garage", "kitchen", "room", "house", "home", "apartment", "car", "suitcase", "luggage",
             "basement", "attic", "shed", "unit", "furniture", "food", "fridge", "freezer", "toys", "clothes",
             "buy", "buying", "how much storage", "which phone", "enough", "64gb", "128gb", "256gb", "512gb",
             "1tb", "storage device*", "type* of", "kind* of", "sort* of"],
     "answers": ["Check what's using the space in Settings > General > iPhone Storage, or Settings > Storage on "
                 "Android; it's usually photos, videos and message attachments. Back up photos to Google Photos "
                 "or iCloud and remove the local copies, delete apps you don't use (or let the phone offload "
                 "them), and clear old WhatsApp media and downloaded shows. On a computer, empty the trash and "
                 "Downloads folder and run the built-in storage cleanup."]},
    {"id": "technology.troubleshoot.bluetooth",
     "any": ["bluetooth", "airpods", "earbuds", "wireless headphones", "bluetooth speaker*", "wireless speaker*",
             "headphones"],
     "also": [["not connect*", "will not connect", "can not connect", "keeps disconnect*", "not working",
               "will not pair", "can not pair", "not pairing", "trouble", "problem", "problems", "issue", "issues",
               "fix", "stopped working", "disconnect*", "not showing up", "does not show up", "can not find",
               "will not show up", "keeps cutting out", "cuts out", "cutting out"]],
     "not": ["wine", "food", "cheese", "public speaker*", "guest speaker*", "speaker at", "speaking", "speech",
             "buy", "buying", "recommend*", "which headphones", "best headphones"],
     "answers": ["Turn Bluetooth off and on on both devices, then put the headphones or speaker back into pairing "
                 "mode, usually by holding the power or pairing button until a light flashes. If it still won't "
                 "connect, choose \"Forget this device\" in your phone's Bluetooth settings and pair it again from "
                 "scratch, make sure it isn't still connected to another phone or laptop nearby, and charge it "
                 "fully."]},
    {"id": "technology.troubleshoot.forgot_password",
     "any": ["forgot my password", "forgot the password", "forgot password", "forgotten my password",
             "forgotten password", "can not remember my password", "do not remember my password",
             "reset my password", "reset password", "lost my password", "can not log in", "can not sign in",
             "can not log into", "can not get into my account", "password reset", "locked out of my account",
             "forgot my login", "can not access my account", "forgot my email password"],
     "not": ["passcode", "phone", "iphone", "android", "wifi", "wi fi"],
     "answers": ["Use the \"Forgot password?\" link on the sign-in page: it sends a reset link or code to your "
                 "email or phone, so check your spam folder if it doesn't show up. If you no longer have that "
                 "email or number, look for \"Try another way\" or the account recovery form, which asks questions "
                 "to verify it's you. Once you're back in, save the new password in a password manager and turn on "
                 "two-factor authentication."]},
    {"id": "technology.troubleshoot.forgot_passcode",
     "any": ["forgot my passcode", "forgot my phone passcode", "forgot my iphone passcode", "forgot the passcode",
             "forgotten my passcode", "forgot my pin", "locked out of my phone", "locked out of my iphone",
             "phone is disabled", "iphone is disabled", "iphone unavailable", "forgot my phone password",
             "forgot my lock screen", "can not unlock my phone"],
     "answers": ["There's no way around a forgotten phone passcode without erasing the phone, which is why "
                 "backups matter. On an iPhone, after several wrong tries tap \"Forgot Passcode?\" or \"Erase "
                 "iPhone\" on the lock screen and sign in with your Apple ID, or use recovery mode with a "
                 "computer; on Android, use a factory reset and sign in with your Google account. Then restore "
                 "your data from your iCloud or Google backup."]},
    {"id": "technology.troubleshoot.charging",
     "any": ["not charging", "will not charge", "does not charge", "stopped charging", "stops charging",
             "charging slowly", "charges slowly", "charging slow", "charging port", "charge port",
             "charging issue*", "charging problem*", "not holding a charge", "will not hold a charge",
             "charging cable", "charger is not working", "charger not working", "charger stopped working",
             "slow charging", "takes forever to charge", "not charge", "charge properly"],
     "also": [DEVICE + ["charger", "cable", "port"]],
     "not": ["car", "cars", "electric car*", "ev", "scooter", "bike", "credit card", "fee", "fees"],
     "answers": ["Try a different cable and plug first, since worn cables are the most common cause. Then look into "
                 "the charging port with a flashlight: pocket lint packs in over time and blocks the connection, "
                 "so gently clear it with a wooden toothpick (never metal) and restart the device. If it still "
                 "won't charge, the port or battery needs a repair shop, which usually costs far less than a "
                 "replacement."]},
    {"id": "technology.troubleshoot.water_damage",
     "any": ["water damage*", "water damaged", "in water", "got wet", "wet", "in the toilet", "in the pool",
             "in the sink", "in the bath", "in the bathtub", "in rice", "bag of rice", "spilled", "spilt",
             "liquid", "in the lake", "in the ocean", "into water", "rain on my"],
     "also": [DEVICE + ["airpods", "earbuds", "keyboard"]],
     "not": ["dog", "cat", "plant", "plants", "rain jacket", "waterproof jacket", "boots", "hair", "skin",
             "clothes", "carpet", "floor", "basement", "ceiling", "buy", "buying", "which phone", "is waterproof",
             "water resistant phone", "best phone"],
     "answers": ["Turn it off right away, unplug it and don't try to charge it. Wipe it dry, remove the case (and "
                 "the SIM tray on a phone), then let it dry for at least 24 to 48 hours; tip a laptop upside down "
                 "in a tent shape so liquid drains out. Skip the bag of rice, which works no better than open air, "
                 "and if it won't turn on or acts strangely afterward, take it to a repair shop soon, before "
                 "corrosion sets in."]},
    {"id": "technology.troubleshoot.cracked_screen",
     "any": ["cracked screen", "cracked my screen", "screen cracked", "screen is cracked", "broke my screen",
             "broken screen", "screen broke", "shattered screen", "screen shattered", "cracked my phone",
             "dropped my phone", "screen is broken", "cracked phone", "screen cracks", "smashed my phone",
             "smashed screen", "screen repair", "replace my screen", "replace the screen"],
     "answers": ["If the touch still works, put a screen protector or clear packing tape over it so the glass "
                 "doesn't splinter, and get it fixed before the cracks spread. A screen replacement from the "
                 "manufacturer or a good repair shop usually costs about $100 to $300 depending on the model, much "
                 "less with AppleCare+, Samsung Care+ or phone insurance. Back up the phone first in case "
                 "anything goes wrong during the repair."]},
    {"id": "technology.troubleshoot.restarts",
     "any": ["blue screen", "bsod", "keeps restarting", "restarts by itself", "restarting by itself",
             "restarts on its own", "restarting on its own", "keeps rebooting", "random restarts",
             "shuts down by itself", "shuts off by itself", "keeps shutting down", "keeps shutting off",
             "keeps turning off", "turns off by itself", "turns off randomly", "shuts down randomly",
             "restarts randomly", "boot loop", "turns itself off", "restarts itself"],
     "also": [DEVICE],
     "not": ["car", "cars", "engine", "tv", "television", "dishwasher", "washing machine", "heater", "furnace"],
     "answers": ["Random restarts or blue screens usually come from overheating, a bad update or driver, or failing "
                 "hardware. Install all pending updates, make sure the vents aren't blocked or clogged with dust, "
                 "and undo anything you installed just before it started. On Windows, search the stop code shown "
                 "on the blue screen to find the culprit; if it keeps happening, back up your files now and have "
                 "it checked."]},
    {"id": "technology.troubleshoot.computer_noise",
     "any": ["noise", "noises", "noisy", "loud", "making a noise", "buzzing", "clicking", "grinding", "whirring",
             "beeping", "humming", "fan is loud", "fan noise", "loud fan", "rattling", "squealing", "whining"],
     "also": [COMPUTER + ["fan", "hard drive"]],
     "not": VIDEO_CALL + ["neighbor*", "neighbour*", "kids", "keyboard sounds", "typing", "music", "speaker*",
                          "headphones", "office", "coworker*", "car", "fridge", "washing machine", "window",
                          "street", "traffic", "outside", "soundproof*", "insulat*", "house", "apartment",
                          "blinds", "curtain*", "ceiling fan*", "bathroom fan*", "exhaust fan*", "box fan*",
                          "pedestal fan*", "range hood*", "furnace", "hvac", "ac", "air conditioner*", "heater",
                          "blower", "dryer", "dishwasher", "microwave", "freezer"],
     "answers": ["A whirring or roaring sound is usually the fan working hard because of dust or a demanding app: "
                 "check Task Manager or Activity Monitor for anything hogging the processor, and blow the vents "
                 "clean with compressed air. Clicking, grinding or buzzing from inside can mean a failing hard "
                 "drive or fan, so back up your files right away and have it looked at."]},
]
