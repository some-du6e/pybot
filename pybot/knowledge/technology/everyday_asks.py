"""Everyday tech asks that people word in many ways: Wi-Fi that is weak in one room, someone else on
your Wi-Fi, a browser's "Not secure" label or certificate warning, which apps can use the microphone,
camera or location, leaving a laptop or phone on the charger, too many browser tabs, which browser to
use, a grainy webcam, how tough foldable phones are, whether smart glasses are worth it, last year's
flagship against a new mid-range phone, Google Docs against Word, assistants and other brands'
devices, telling whether a phone is hacked and whether password managers are safe. General slow
internet stays with technology.troubleshoot.slow_internet and extenders against mesh with the devices
facet network.mesh_extender."""

import re

_W = re.compile


def _has(text, pattern):
    return pattern.search(" " + text + " ") is not None


_IPHONE = _W(r" (?:iphone|iphones|ipad|ipads|ios|apple) ")
_ANDROID = _W(r" (?:android|samsung|galaxy|pixel|oneplus|motorola|xiaomi) ")
_LAPTOP = _W(r" (?:laptop|laptops|macbook|macbooks|notebook|chromebook|computer) ")
_PHONE = _W(r" (?:phone|phones|iphone|iphones|smartphone|android|samsung|galaxy|pixel|ipad|tablet) ")
_YESNO_SAFE = _W(r" (?:is it safe|is it ok|is it okay|is it fine|should i|can i|could i|safe to|ok to|okay to"
                 r"|is that safe|is this safe|dangerous|risky|worry|worried) ")

PHONES = ["phone", "phones", "iphone", "iphones", "android", "samsung", "galaxy", "pixel", "smartphone*",
          "cell phone*", "mobile", "ipad", "ipads", "tablet", "tablets"]
WIFI = ["wifi", "wi fi", "wireless", "router", "signal", "internet", "connection", "network", "mesh"]

# --- Wi-Fi that fades in one part of the home ---------------------------------------------------------
ROOMS = ["bedroom", "bedrooms", "living room", "kitchen", "basement", "garage", "garden", "backyard", "back yard",
         "patio", "porch", "attic", "loft", "upstairs", "downstairs", "top floor", "second floor", "third floor",
         "ground floor", "back room", "back of the house", "other end of the house", "other side of the house",
         "far end of the house", "far side of the house", "home office", "spare room", "guest room", "some rooms",
         "certain rooms", "other rooms", "one room", "my room", "shed", "conservatory", "den", "family room",
         "dining room", "bathroom", "nursery", "rooms"]
WEAK = ["weak", "weaker", "slow", "slower", "bad", "terrible", "awful", "poor", "patchy", "spotty", "drops",
        "drop out", "drops out", "cuts out", "keeps dropping", "keeps cutting", "barely", "does not reach",
        "do not reach", "can not reach", "will not reach", "not reach", "not reaching", "no signal", "one bar",
        "dead spot*", "dead zone*", "useless", "struggles", "struggling", "fine in", "works fine", "fast in",
        "great in", "good in", "strong in", "mesh", "extender*", "booster*", "boost", "extend", "reach", "reaches",
        "coverage", "disconnect*"]
_ROOM = ("Weak Wi-Fi in one part of the home usually comes down to where the router sits: move it up high, out in "
         "the open and near the middle of the house, away from thick walls, mirrors and the microwave. If that "
         "room is still patchy, a mesh kit such as TP-Link Deco, Eero or Google Nest Wifi (about $100 to $250) "
         "covers the whole house as one network and loses far less speed than a plug-in extender.")

# --- someone else on your Wi-Fi ----------------------------------------------------------------------
_INTRUDER = ("Open your router's app or admin page (the address is on its sticker, often 192.168.1.1) and look at "
             "the list of connected devices: anything you can't match to your own phones, TVs and gadgets is a "
             "suspect. To kick it off, change the Wi-Fi password, use WPA2 or WPA3 security and turn off WPS, and "
             "give visitors a separate guest network from now on.")

# --- "Not secure" and certificate warnings -----------------------------------------------------------
_NOT_SECURE = ("that label means the site still uses plain HTTP instead of HTTPS, so whatever you type travels "
               "unencrypted and someone on the same Wi-Fi could read it. Reading the page is fine, but don't enter "
               "passwords, card numbers or personal details there, and if a site you trust suddenly shows it, close "
               "it and type the address yourself instead of following a link.")


def _not_secure(turn, ctx):
    if turn.qtype == "yesno" or _has(turn.focus, _YESNO_SAFE):
        return "Not for anything private: " + _NOT_SECURE
    return "It's a warning that the connection isn't encrypted: " + _NOT_SECURE


_CERT = ("That warning means your browser couldn't confirm the site really is who it claims to be. Usually it's "
         "harmless: the site's security certificate has expired, your device's date and time are wrong, or you're "
         "on hotel or café Wi-Fi that wants you to sign in first. Fix the clock and try another network, and never "
         "click through it on a bank, shopping or email site, where it can mean someone is intercepting the "
         "connection.")

# --- which apps can use the microphone, camera or location -------------------------------------------
_PERM_IPHONE = ("On an iPhone, open Settings > Privacy & Security and tap Location Services, Microphone, Camera, "
                "Photos or Contacts: each one lists every app with access, and you can switch any of them off or set "
                "location to While Using the App. The App Privacy Report at the bottom of that page shows which apps "
                "actually used them lately, and an orange or green dot at the top of the screen means the mic or "
                "camera is on right now.")
_PERM_ANDROID = ("On Android, open Settings > Security & privacy > Privacy > Permission manager (Settings > Apps > "
                 "Permissions on older phones) to see every app allowed to use your location, microphone, camera, "
                 "photos and contacts, and switch off whatever an app doesn't need. The Privacy dashboard next to "
                 "it shows which apps used them in the last 24 hours, and a green icon in the corner means the mic "
                 "or camera is on right now.")
_PERM_BOTH = ("On an iPhone, open Settings > Privacy & Security and tap Location Services, Microphone or Camera to "
              "see every app with access; on Android it's Settings > Security & privacy > Privacy > Permission "
              "manager. Switch off anything an app doesn't need and set location to While using the app, then "
              "check the iPhone's App Privacy Report or Android's Privacy dashboard to see which apps actually "
              "used them lately.")


def _permissions(turn, ctx):
    text = turn.text
    if _has(text, _IPHONE) and not _has(text, _ANDROID):
        return _PERM_IPHONE
    if _has(text, _ANDROID) and not _has(text, _IPHONE):
        return _PERM_ANDROID
    return _PERM_BOTH


# --- leaving a laptop or phone on the charger --------------------------------------------------------
_PLUGGED_LAPTOP = ("It's fine on a modern laptop: it stops charging at 100% and runs straight off the mains, so it "
                   "can't overcharge. What slowly wears the battery is sitting full and warm for months, so switch "
                   "on the charge limit if yours has one (Optimized Battery Charging on a Mac, or the battery "
                   "setting in Lenovo Vantage, MyASUS, Dell or HP's app, which holds it around 80%) and keep the "
                   "vents clear.")
_PLUGGED_PHONE = ("Charging overnight is fine: phones stop at 100% and only top up gently after that, so they can't "
                  "overcharge. To slow battery wear, turn on the built-in protection (Optimized Charging or the 80% "
                  "limit on an iPhone, Adaptive Charging or Protect battery on Android), and don't leave it charging "
                  "under a pillow or in a thick case, since heat is what really ages a battery.")


def _plugged(turn, ctx):
    text = turn.text
    if _has(text, _LAPTOP) and not _has(text, _PHONE):
        return _PLUGGED_LAPTOP
    if _has(text, _PHONE) and not _has(text, _LAPTOP):
        return _PLUGGED_PHONE
    return _PLUGGED_LAPTOP


PLUG_NOT = ["car", "cars", "ev", "evs", "tesla", "electric car*", "toothbrush*", "vape*", "scooter*", "e bike*",
            "ebike*", "power bank*", "fridge", "freezer", "tv", "tvs", "router", "modem", "air fryer", "kettle",
            "heater", "lamp", "christmas lights", "fairy lights", "drill", "mower", "vacuum", "roomba", "camera",
            "headphones", "earbuds", "airpods", "watch", "controller", "kindle", "speaker"]

# --- too many browser tabs ---------------------------------------------------------------------------
_TABS = ("Yes, a pile of open tabs can do it: each one holds memory, and a few dozen can take 4 GB or more, most "
         "of what an 8 GB laptop has, while some keep running videos and scripts in the background. Turn on Memory "
         "Saver in Chrome (Settings > Performance) or Sleeping tabs in Edge so idle tabs nap, and bookmark the "
         "groups you're keeping for later instead of leaving them open.")

# --- which browser ----------------------------------------------------------------------------------
_BROWSER = ("For privacy, Firefox and Brave are the best of the big browsers: both block trackers out of the box, "
            "and Brave blocks most ads too. Chrome is the fast all-rounder with the most extensions but collects "
            "the most data, Edge is much the same and built into Windows, and Safari is lightest on a Mac's or "
            "iPhone's battery. Switching is painless, since each one imports your bookmarks, passwords and history "
            "from the others in a couple of minutes.")
BROWSERS = ["chrome", "google chrome", "firefox", "safari", "edge", "microsoft edge", "brave", "opera", "vivaldi",
            "duckduckgo browser", "browser", "browsers", "web browser*"]
BROWSER_NOT = ["cache", "cookies", "history", "extension*", "add on*", "tab", "tabs", "password*", "bookmark*",
               "homepage", "home page", "pop up*", "popup*", "slow", "slower", "crash*", "freez*", "update*",
               "incognito", "private mode", "private browsing", "private window", "download*", "virus", "malware",
               "hijack*", "search engine", "default", "chromebook", "chromecast", "os", "edge of", "on edge",
               "cutting edge", "edges", "safari park", "safari trip", "african safari", "safari in", "game drive*"]

# --- grainy webcam ----------------------------------------------------------------------------------
_WEBCAM = ("Grain is almost always too little light: in a dim room the camera boosts its sensitivity and the "
           "picture turns to mush, so face a window or put a lamp behind your screen and it sharpens right away. "
           "Then wipe the lens, turn on HD in the app's video settings and close other apps using the camera. If "
           "it's still soft, a 1080p webcam like the Logitech C920 (about $50 to $70) beats most built-in laptop "
           "cameras.")

# --- foldable phones ---------------------------------------------------------------------------------
_FOLDABLE = ("They're much tougher than the first ones: hinges on the current Galaxy Z Fold and Flip, Pixel Fold "
             "and Razr are tested to about 200,000 folds, five years or more of normal use, and most survive a dunk "
             "in water. The crease stays and can grow a little more visible, and the soft inner screen scratches "
             "from nails, keys or sand, so keep its factory protector on, use a case, and consider the maker's "
             "protection plan, since an inner screen repair costs $300 to $600.")

# --- smart glasses ----------------------------------------------------------------------------------
_GLASSES = ("For a few things, yes: Ray-Ban Meta glasses (from about $300) take hands-free photos and video, play "
            "music and calls through open-ear speakers and answer questions by voice, and display glasses like "
            "Xreal or Viture give you a big private screen for movies on a plane. Glasses that put directions and "
            "messages in front of your eyes all day are still pricey and early, so think of today's models as a "
            "camera and headphones you wear, not a phone replacement.")

# --- last year's flagship -----------------------------------------------------------------------------
_LAST_YEAR = ("Usually, yes: last year's flagship at a discount tends to beat a new mid-range phone at the same "
              "price, with a better camera, a faster chip and a brighter screen. Just check how many years of "
              "updates it has left: iPhones get about six, and recent Pixels and Galaxy S phones seven, so a "
              "one-year-old model still has plenty. Buying it new or certified refurbished keeps the warranty.")

# --- Docs against Word, Sheets against Excel ----------------------------------------------------------------
_DOCS = ("For most everyday writing, yes: Google Docs is free, saves as you type, works on any device and makes "
         "editing together in real time easy, and it opens and exports Word files. Word is still stronger for long "
         "documents with heavy formatting, tracked changes and offline work, and it's what many offices and "
         "publishers expect. If you only need Word now and then, the free web version at office.com covers the "
         "basics.")
_SHEETS = ("For budgets, lists and shared trackers, Google Sheets is plenty: it's free, saves automatically and lets "
           "several people edit at once. Excel handles big data sets faster and has heavier tools such as Power "
           "Query, Power Pivot and macros, which is why finance and analyst jobs expect it. Formulas work almost "
           "the same in both, so what you learn in one carries over.")

# --- assistants and other brands' devices --------------------------------------------------------------
def _brands(turn, ctx):
    text = turn.text
    if _has(text, _W(r" (?:alexa|echo|amazon) ")):
        name = "Alexa"
    elif _has(text, _W(r" (?:google|nest|google assistant) ")):
        name = "Google Home"
    elif _has(text, _W(r" (?:homekit|apple home|siri|apple) ")):
        name = "Apple Home"
    else:
        name = "your assistant"
    return ("Yes, as long as each device says it works with " + name + ", and thousands do, from Philips Hue and "
            "TP-Link Kasa to Govee, Wyze and Eufy; anything with the Matter logo works with Alexa, Google Home "
            "and Apple Home alike. Set each one up in its own app once, link it in the " + name + " app, then put "
            "them in the same rooms and routines so one command controls them all.")


# --- is my phone hacked ---------------------------------------------------------------------------------
_HACKED = ("The usual signs are a battery that suddenly drains or a phone running hot while idle, a jump in data "
           "use, apps you don't remember installing, constant pop-ups, and messages or calls you didn't make. "
           "Delete anything you don't recognize (on an iPhone, also check Settings > General > VPN & Device "
           "Management for profiles), update the phone and change your Apple ID or Google password with two-factor "
           "on. If it still acts up, back up your photos and factory reset it.")

# --- are password managers safe --------------------------------------------------------------------------
_PASSWORD_MANAGER = ("Yes, a reputable one is far safer than reusing passwords or keeping them in a notes app. Your "
                     "vault is encrypted on your own device with a master password the company never sees, so even "
                     "when LastPass was breached in 2022, the thieves got scrambled vaults that only weak master "
                     "passwords put at risk. Use a long passphrase and two-factor, and pick an established option "
                     "like Bitwarden, 1Password or the one built into your iPhone or Android.")

# --- wearables that keep workers safe ---------------------------------------------------------------
_SAFETY_WEARABLES = ("The ones that do the most are posture and lifting sensors, small clips or belts such as Kinetic "
                     "Reflex or StrongArm that buzz when someone bends or twists badly, and proximity tags or vests "
                     "that warn both the walker and the forklift driver when they get too close. Smart badges that "
                     "detect a fall and call for help, and exoskeleton vests for overhead or repetitive lifting, "
                     "round out the list.")

ENTRIES = [
    {"id": "technology.everyday.wifi_weak_room",
     "any": ROOMS,
     "also": [["wifi", "wi fi", "wireless", "router", "signal", "internet", "connection"], WEAK],
     "not": ["hotel", "hotels", "airbnb", "dorm", "neighbor*", "neighbour*", "coffee shop", "cafe", "airport",
             "plane", "flight", "train", "school", "campus", "library", "cell signal", "cell service",
             "phone signal", "mobile signal", "bars of signal", "reception", "tv signal", "antenna", "radio",
             "baby monitor", "smart bulb*", "printer", "doorbell", "camera", "cameras", "thermostat", "zoom",
             "teams", "video call*", "facetime", "skype"],
     "answers": [_ROOM],
     "ask": ""},
    {"id": "technology.everyday.wifi_intruder",
     "any": ["someone else using", "someone else is using", "somebody else is using", "anyone else is using",
             "anyone else using", "anyone is using my", "other people are using", "other people using",
             "someone is using my", "someone using my", "somebody using my",
             "somebody is using my", "someone else on my", "someone on my", "somebody on my", "people using my",
             "neighbor using", "neighbors using", "neighbour using", "neighbours using", "neighbor is using",
             "neighbors are using", "neighbor stealing", "neighbors stealing", "stealing my", "steal my",
             "stealing wifi", "stealing wi fi", "unknown device*", "strange device*", "unrecognized device*",
             "devices i do not recognize", "device i do not recognize", "who is on my", "who is using my",
             "who is connected", "freeloading", "mooching", "piggyback*", "kick someone off", "kick people off",
             "kick them off", "kick devices off", "is stealing my", "are stealing my", "is stealing our",
             "are stealing our", "someone is stealing", "somebody is stealing"],
     "also": [["wifi", "wi fi", "network", "router", "internet", "bandwidth"]],
     "not": ["public", "airport", "hotel", "cafe", "coffee shop", "identity", "bank", "card", "printer",
             "smart tv", "console", "chromecast", "share", "sharing", "guest", "kids", "kid", "child", "children",
             "son", "daughter", "teen", "parental", "work laptop", "vpn"],
     "answers": [_INTRUDER],
     "ask": ""},
    {"id": "technology.everyday.not_secure",
     "any": ["not secure", "insecure", "no padlock", "no lock icon", "no lock symbol", "without a padlock",
             "without the padlock", "without a lock icon", "missing padlock", "padlock is missing",
             "padlock missing", "crossed out padlock", "crossed out lock", "red padlock", "open padlock",
             "http site*", "http website*", "http only", "only http", "no https", "not https", "without https",
             "instead of https"],
     "also": [["site", "sites", "website", "websites", "page", "pages", "web page", "browser", "chrome", "safari",
               "firefox", "edge", "address bar", "url", "address", "link", "http", "https", "online", "shop",
               "store", "form", "checkout", "login", "log in", "padlock"]],
     "not": ["feel", "feeling", "feels", "relationship*", "partner", "boyfriend", "girlfriend", "husband", "wife",
             "confidence", "self esteem", "attachment", "job", "financially", "body", "looks", "friend", "friends",
             "wifi password", "connection is not private", "connection not private", "certificate"],
     "answers": [_not_secure],
     "ask": ""},
    {"id": "technology.everyday.certificate_warning",
     "any": ["connection is not private", "connection not private", "connection is not secure",
             "connection isnt private", "privacy error", "certificate error*", "certificate warning*",
             "security certificate", "site certificate", "ssl certificate", "ssl error*", "certificate expired",
             "expired certificate", "invalid certificate", "certificate is not valid", "certificate not valid",
             "cert error*", "err cert", "net err cert", "potential security risk", "security risk ahead"],
     "also": [["site", "sites", "website", "websites", "page", "browser", "chrome", "safari", "firefox", "edge",
               "connection", "wifi", "wi fi", "internet", "laptop", "computer", "phone", "error", "warning",
               "message", "pops up", "popped up", "says", "keeps saying", "showing", "shows", "screen", "mean",
               "means"]],
     "not": ["birth certificate", "marriage certificate", "teaching certificate", "gift certificate", "course",
             "degree", "diploma"],
     "answers": [_CERT],
     "ask": ""},
    {"id": "technology.everyday.app_permissions",
     "any": ["which apps have access", "what apps have access", "which apps can access", "what apps can access",
             "apps have access", "apps can access", "apps that have access", "apps that can access",
             "apps can see", "apps have permission", "apps that have permission", "app permission*",
             "permission manager", "privacy dashboard", "app privacy report", "access to my camera",
             "access to my microphone", "access to my mic", "access to my contacts", "access to my photos",
             "access to my location", "using my microphone", "using my mic", "using my camera",
             "using my location", "listening through", "spying through", "green dot", "orange dot",
             "apps are listening", "apps listening", "app is listening", "app listening", "apps spying",
             "app is spying", "apps tracking", "which apps track", "what apps track"],
     "also": [["app", "apps", "application", "applications", "phone", "iphone", "ipad", "android", "samsung",
               "pixel", "galaxy", "tablet"],
              ["which", "what", "check", "see", "find", "find out", "know", "tell", "review", "turn off", "stop",
               "remove", "revoke", "limit", "change", "manage", "control", "how", "block", "list"]],
     "not": ["kid", "kids", "child", "children", "son", "daughter", "teen", "teenager", "parental",
             "share my location with", "sharing my location", "share location with", "find my", "life360",
             "partner", "boyfriend", "girlfriend", "husband", "wife", "smart speaker*", "alexa", "echo",
             "google home", "laptop", "computer", "mac", "macbook", "windows", "pc", "webcam", "zoom", "teams",
             "doorbell", "camera roll", "photo library"],
     "answers": [_permissions],
     "ask": ""},
    {"id": "technology.everyday.plugged_in",
     "any": ["plugged in all the time", "plugged in all day", "plugged in constantly", "plugged in 24 7",
             "always plugged in", "keep it plugged in", "keep my laptop plugged in", "keep my phone plugged in",
             "leave it plugged in", "leave my laptop plugged in", "leave my phone plugged in", "leaving it plugged in",
             "leaving my laptop plugged in", "leaving my phone plugged in", "left plugged in", "stay plugged in",
             "keep plugged in", "plugged in overnight", "charging overnight", "charge overnight",
             "charge it overnight", "charging it overnight", "charge my phone overnight", "charging my phone overnight",
             "on the charger all", "on the charger overnight", "on charge all", "charging all the time",
             "charging all night", "charge all night", "overcharge the battery", "overcharging the battery",
             "overcharge my phone", "overcharge my laptop", "overcharging my phone", "overcharging my laptop",
             "overcharge it", "overcharging it", "it overcharge", "will it overcharge", "charge to 100",
             "charging to 100", "at 100 percent", "100 percent all the time", "unplug it at 100",
             "unplug when it is full", "unplug it when it is full", "charge to 80", "80 percent limit", "80 limit"],
     "also": [["laptop", "laptops", "macbook", "macbooks", "notebook", "computer", "chromebook", "phone", "phones",
               "iphone", "iphones", "android", "samsung", "pixel", "tablet", "ipad", "battery", "batteries"],
              ["bad", "ruin", "ruins", "damage", "damages", "hurt", "hurts", "harm", "harms", "ok", "okay", "safe",
               "fine", "kill", "kills", "wear", "wears", "degrade", "degrades", "shorten", "shortens", "should i",
               "is it", "does it", "will it", "can it", "do i need", "better to", "good for", "worse"]],
     "not": PLUG_NOT,
     "answers": [_plugged],
     "ask": ""},
    {"id": "technology.everyday.browser_tabs",
     "any": ["tabs", "browser tabs", "chrome tabs", "open tabs", "tabs open"],
     "also": [["slow", "slows", "slowing", "slower", "memory", "ram", "lag", "laggy", "lagging", "freez*",
               "crash*", "sluggish", "fan", "hurt", "bad for", "battery", "drain*", "cpu", "performance"]],
     "not": ["guitar", "bar tab", "keep tabs", "keeping tabs", "keep tab", "tab key", "spreadsheet*", "excel",
             "sheets", "soda", "cat", "cats", "dog", "tabs on"],
     "answers": [_TABS],
     "ask": ""},
    {"id": "technology.everyday.browser_choice",
     "any": BROWSERS,
     "also": [["switch", "switching", "switch to", "change to", "move to", "moving to", "instead of", "vs",
               "versus", "better", "best", "which", "most private", "more private", "privacy", "private",
               "faster", "fastest", "safest", "safer", "most secure", "more secure", "recommend", "should i use",
               "worth switching", "chrome or", "firefox or", "safari or", "edge or", "brave or", "or chrome",
               "or firefox", "or safari", "or edge", "or brave"]],
     "not": BROWSER_NOT,
     "answers": [_BROWSER],
     "ask": "",
     "weight": -0.05},
    {"id": "technology.everyday.webcam_quality",
     "any": ["webcam", "webcams", "web cam", "laptop camera", "laptop cam", "laptop's camera", "built in camera",
             "built in webcam", "video quality", "camera quality", "look on camera", "look on zoom",
             "look on video", "look on teams", "how i look on"],
     "also": [["grainy", "grain", "pixelated", "pixelly", "fuzzy", "blurry", "blurred", "low quality",
               "bad quality", "poor quality", "terrible", "awful", "dark", "too dark", "washed out", "noisy",
               "potato", "clearer", "sharper", "crisp", "crisper", "look better", "improve", "better quality",
               "hd", "1080p", "low res", "low resolution"]],
     "not": ["photo", "photos", "pictures", "selfie*", "dslr", "mirrorless", "security camera*",
             "doorbell", "baby monitor", "dashcam", "dash cam", "not working", "black screen", "can not see me",
             "no video", "will not turn on", "does not turn on", "does not work", "is not working",
             "not detected", "cover", "hacked", "hack", "spy", "spying", "tape", "stream", "streaming", "twitch",
             "youtube"],
     "answers": [_WEBCAM],
     "ask": "",
     "weight": 0.15},
    {"id": "technology.everyday.foldable_durable",
     "any": ["foldable", "foldables", "foldable phone*", "folding phone*", "fold phone*", "galaxy z fold*",
             "galaxy z flip*", "z fold*", "z flip*", "galaxy fold", "galaxy flip", "pixel fold", "pixel pro fold",
             "razr", "motorola razr"],
     "also": [["phone", "phones", "galaxy", "samsung", "pixel", "motorola", "razr", "smartphone*", "screen",
               "fold", "flip", "foldable", "foldables"],
              ["durable", "durability", "break", "breaks", "broken", "crack", "cracks", "crease", "creases",
               "creasing", "last", "lasts", "hold up", "holds up", "fragile", "reliable", "reliability", "tough",
               "sturdy", "hinge", "hinges", "screen protector", "wear out", "worth", "worth it", "good idea",
               "should i", "get worse", "dust", "water", "waterproof", "drop", "drops", "repair", "repairs",
               "scratch*"]],
     "not": ["chair", "chairs", "table", "tables", "bike", "bikes", "stroller", "pram", "bed", "ladder",
             "treadmill", "knife", "map", "laundry", "towel", "towels", "keyboard", "solar", "wagon", "kayak",
             "flip flops", "flip flop"],
     "answers": [_FOLDABLE],
     "ask": ""},
    {"id": "technology.everyday.smart_glasses_worth",
     "any": ["smart glasses", "ray ban meta", "ray bans meta", "meta glasses", "meta ray ban", "meta ray bans",
             "ar glasses", "augmented reality glasses", "display glasses", "xreal", "viture", "echo frames"],
     "also": [["useful", "worth", "worth it", "everyday", "daily", "practical", "point", "good for", "use them for",
               "what can", "what do they do", "gimmick", "gimmicky", "ready", "should i buy", "should i get",
               "get a pair", "really do", "actually do", "any good"]],
     "not": ["prescription", "lenses", "contacts", "eye exam", "kid", "kids", "child", "privacy", "record me",
             "recording me", "filming", "creepy"],
     "answers": [_GLASSES],
     "ask": "",
     "weight": 0.2},
    {"id": "technology.everyday.last_year_flagship",
     "any": ["last year's", "last years", "last year s", "last year model", "previous model", "previous models",
             "previous generation", "older model", "older models", "last generation", "last gen", "older iphone",
             "older iphones", "older galaxy", "older pixel", "older flagship", "older flagships", "year old model",
             "year old flagship", "old flagship"],
     "also": [["phone", "phones", "iphone", "iphones", "galaxy", "pixel", "samsung", "smartphone*", "flagship",
               "android"],
              ["buy", "buying", "get", "getting", "worth", "should i", "better", "instead", "or", "vs", "versus",
               "choose", "pick", "deal", "mid range", "midrange", "budget"]],
     "not": ["sell", "selling", "trade in", "trading in", "trade it in", "case", "cases", "charger", "chargers",
             "screen protector", "battery replacement", "repair", "my old phone", "old phone", "my older",
             "will not", "does not", "can not", "stopped", "broken", "cracked", "slow", "for the last"],
     "answers": [_LAST_YEAR],
     "ask": ""},
    {"id": "technology.everyday.docs_vs_word",
     "any": ["google docs", "gdocs", "google doc"],
     "also": [["word", "microsoft word", "ms word", "office", "microsoft office", "microsoft 365", "office 365",
               "pages", "libreoffice"]],
     "not": ["word count", "how many words", "convert", "converting", "download as", "print", "printing",
             "share", "sharing", "comment", "comments", "track changes", "font", "fonts", "page numbers",
             "spell check", "open a word", "open word", "word file", "word document", "docx", "upload"],
     "answers": [_DOCS],
     "ask": ""},
    {"id": "technology.everyday.sheets_vs_excel",
     "any": ["google sheets", "google sheet", "sheets"],
     "also": [["excel", "microsoft excel", "ms excel"],
              ["better", "best", "vs", "versus", "or", "instead", "switch", "should i", "good enough", "as good",
               "difference", "differences", "compare", "worth", "which"]],
     "not": ["formula for", "how do i", "how to", "convert", "import", "chart", "pivot table in"],
     "answers": [_SHEETS],
     "ask": ""},
    {"id": "technology.everyday.assistant_brands",
     "any": ["different brands", "other brands", "any brand", "all brands", "mix brands", "mixing brands",
             "mix and match", "multiple brands", "different companies", "other companies", "third party",
             "work with alexa", "works with alexa", "work with google", "works with google",
             "work with homekit", "works with homekit", "work with siri", "works with siri",
             "matter compatible", "supports matter", "matter certified", "matter logo", "matter devices",
             "matter standard", "compatible with alexa", "compatible with google", "compatible with homekit"],
     "also": [["alexa", "echo", "google home", "google assistant", "google nest", "nest", "homekit", "apple home",
               "siri", "smartthings", "smart home", "hub"],
              ["light", "lights", "bulb", "bulbs", "plug", "plugs", "lock", "locks", "camera", "cameras",
               "thermostat", "device", "devices", "gadget*", "switch", "switches", "blinds", "vacuum", "doorbell",
               "sensor", "sensors", "speaker", "speakers"]],
     "not": ["iphone", "android", "phone", "spotify", "music", "apple music", "car", "cars", "fire stick"],
     "answers": [_brands],
     "ask": ""},
    {"id": "technology.everyday.phone_hacked_signs",
     "any": ["hacked", "hacking", "spyware", "stalkerware", "malware", "virus", "compromised", "bugged",
             "tapped", "spying on me", "spy on me", "monitoring me", "tracking me", "someone is in my",
             "someone in my phone", "someone has access", "acting weird", "acting strange", "acting strangely"],
     "also": [["phone", "phones", "iphone", "android", "samsung", "pixel", "galaxy", "smartphone*", "cell phone*"],
              ["how can i tell", "how do i tell", "how would i know", "how do i know", "how can i know",
               "how to tell", "how to know", "signs", "sign", "tell if", "know if", "check if", "find out",
               "is my phone", "has my phone", "could my phone", "think my phone", "suspect", "worried my phone",
               "afraid my phone", "detect", "been hacked", "is hacked", "got hacked"]],
     "not": ["account", "accounts", "instagram", "facebook", "email", "gmail", "snapchat", "tiktok", "bank",
             "wifi", "wi fi", "computer", "laptop", "pc", "mac", "game", "how do hackers", "protect", "prevent",
             "keep safe", "stop hackers", "calling me", "just by calling", "charging station", "public wifi",
             "bluetooth", "flu", "cold", "covid"],
     "answers": [_HACKED],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.everyday.safety_wearables",
     "any": ["wearable", "wearables", "wearable tech", "wearable technology", "wearable device*", "smart vest*",
             "exoskeleton*", "exosuit*", "smart helmet*", "smart badge*", "posture sensor*", "smart ppe",
             "lifting sensor*"],
     "also": [["safety", "safe", "safer", "injury", "injuries", "injured", "accident*", "hurt", "strain*", "fall",
               "falls", "fatigue", "ergonomic*", "protect", "prevent*", "hazard*", "danger*"],
              ["warehouse*", "factory", "factories", "worker", "workers", "staff", "employee*", "crew", "crews",
               "construction", "job site*", "worksite*", "work site*", "plant", "plants", "forklift*", "workplace",
               "shop floor", "industrial", "lifting", "manufacturing", "logistics", "mining", "miners", "oil rig*",
               "distribution center*", "loading dock*"]],
     "not": ["athlete*", "football", "soccer", "sport", "sports", "elderly", "grandma", "grandpa", "parent",
             "parents", "kid", "kids", "child", "children", "baby", "patient", "patients", "hospital*", "nurse*"],
     "answers": [_SAFETY_WEARABLES],
     "ask": "",
     "weight": 0.15},
    {"id": "technology.everyday.password_manager_safe",
     "any": ["password manager*", "password app*", "password vault*", "passwords app", "lastpass", "1password",
             "bitwarden", "dashlane", "keeper password*", "nordpass", "proton pass", "google password manager",
             "icloud keychain"],
     "also": [["safe", "safer", "safely", "secure", "security", "trust", "trustworthy", "hacked", "hack",
               "breach", "breached", "leak", "leaked", "risky", "risk", "dangerous", "eggs in one basket",
               "one basket", "what if", "good idea", "bad idea", "really safe", "actually safe"]],
     "not": ["kid", "kids", "child"],
     "answers": [_PASSWORD_MANAGER],
     "ask": "",
     "weight": 0.1},
]
