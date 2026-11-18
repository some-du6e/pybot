"""Device asks with one clear answer: which app is eating a computer's or phone's memory or CPU,
battery technology that is coming to phones, telling fake app reviews from real ones, whether rice
saves a wet phone, and whether skipping updates is risky. General slowness stays with
technology.troubleshoot.slow_computer, how much RAM to buy with the devices facet computers.ram,
and drying a wet device without rice with technology.troubleshoot.water_damage."""

import re

_W = re.compile


def _has(text, pattern):
    return pattern.search(" " + text + " ") is not None


_MAC = _W(r" (?:mac|macs|macbook|macbooks|imac|mac mini|macos|activity monitor) ")
_WINDOWS = _W(r" (?:windows|pc|pcs|task manager|dell|hp|lenovo|asus|acer|surface|thinkpad) ")
_IPHONE = _W(r" (?:iphone|iphones|ipad|ipads|ios) ")
_PHONE = _W(r" (?:phone|phones|smartphone|smartphones|android|samsung|galaxy|pixel|tablet) ")

_HOG = {
    "mac": ("Open Activity Monitor (press Cmd+Space and type its name) and click the Memory tab, then the Memory "
            "column, so the hungriest apps rise to the top; the CPU tab works the same way for processor load. "
            "Select anything you don't need and quit it with the X button. Browsers with lots of open tabs are the "
            "usual culprit."),
    "windows": ("Press Ctrl+Shift+Esc to open Task Manager, and on the Processes tab click the Memory column header "
                "so the hungriest apps rise to the top (the CPU column works the same way). Right-click anything "
                "you don't need and choose End task. Browsers with lots of open tabs are the usual culprit, and the "
                "Startup apps page stops programs from loading every time you turn the computer on."),
    "both": ("On Windows, press Ctrl+Shift+Esc for Task Manager and click the Memory column on the Processes tab; on "
             "a Mac, open Activity Monitor (Cmd+Space, then type its name) and pick the Memory tab. Either way the "
             "hungriest apps rise to the top, so you can quit the ones you don't need. Browsers with lots of open "
             "tabs are the usual culprit."),
    "iphone": ("An iPhone manages its memory itself and shows no per-app RAM list, so look at Settings > Battery, "
               "which ranks the apps working hardest, and Settings > General > iPhone Storage for the ones taking "
               "the most space. Swiping away an app that misbehaves and restarting the phone now and then clears "
               "out the rest."),
    "phone": ("On Android, Settings > Battery ranks the apps working hardest, and Developer options > Memory (Device "
              "care > Memory on a Samsung) lists how much RAM each app uses. Force-stop or uninstall the worst "
              "offenders under Settings > Apps, and restart the phone now and then to clear the rest."),
}


def _hog(turn, ctx):
    text = turn.text
    if _has(text, _IPHONE):
        return _HOG["iphone"]
    if _has(text, _MAC):
        return _HOG["mac"]
    if _has(text, _WINDOWS):
        return _HOG["windows"]
    if _has(text, _PHONE) and not _has(text, _W(r" (?:computer|laptop|desktop|chromebook) ")):
        return _HOG["phone"]
    return _HOG["both"]


_UPDATES = ("most updates fix security flaws that are already being exploited, so an out-of-date phone or app is "
            "an easy target, and banking and email apps matter most. Switch on automatic updates and let the big "
            "ones install overnight while the device charges.")
_RISK_ASK = _W(r" (?:risky|risk|bad|dangerous|unsafe|a problem|a big deal|harmful|hurt|harm|a mistake) ")
_SAFE_ASK = _W(r" (?:ok|okay|fine|safe|alright|all right|get away with) ")
_NEED_ASK = _W(r" (?:need|needed|have to|necessary|matter|matters|important|worth it) ")


def _skip_updates(turn, ctx):
    focus = turn.focus
    if turn.qtype != "yesno":
        return "It leaves you exposed: " + _UPDATES
    if _has(focus, _RISK_ASK):
        return "Yes, it is: " + _UPDATES
    if _has(focus, _SAFE_ASK):
        return "Not for long, no: " + _UPDATES
    if _has(focus, _NEED_ASK):
        return "Yes, a lot: " + _UPDATES
    # "Should I skip / can I ignore the update?"
    return "Better not: " + _UPDATES


_BATTERY_TECH = ("Better batteries are on the way, and one has already arrived: silicon-carbon batteries, in recent "
                 "phones from Honor, OnePlus and Xiaomi, hold roughly 10 to 25% more charge for their size, which is "
                 "how some now reach 6,000 mAh or more without getting thicker. Solid-state cells, which should charge quicker and wear out "
                 "more slowly, are still a few years from ordinary phones. Until then, a new battery once its health "
                 "falls near 80% is the cheapest fix.")
BATTERY_NOT = ["car", "cars", "ev", "evs", "electric vehicle*", "electric car*", "tesla", "solid state drive*", "ssd",
               "drive", "drives", "grid", "solar", "home battery", "powerwall", "bike", "e bike", "scooter",
               "aa", "aaa", "remote", "toy", "toys", "smoke detector*", "which phone", "which phones", "best phone*"]

UPDATES_NOT = ["after the update", "after an update", "since the update", "since updating", "slow", "slower",
               "battery", "resume", "linkedin", "status", "news", "keep me updated", "weather", "upgrade",
               "upgrading", "new phone", "new laptop", "workout", "meal", "class", "classes", "breakfast", "school",
               "meeting", "meetings", "gym", "project", "boss", "manager", "team", "client*", "family", "friends",
               "wardrobe", "kitchen", "home", "house", "decor", "map", "maps", "car"]

DEVICE = ["phone", "phones", "smartphone*", "iphone", "iphones", "android", "laptop", "laptops", "computer",
          "computers", "tablet", "tablets", "ipad", "ipads", "device", "devices", "gadget*", "mac", "pc", "earbuds",
          "airpods", "headphones", "smartwatch*", "watch", "kindle", "controller"]
WET = ["water", "wet", "rain", "toilet", "sink", "pool", "bath", "bathtub", "puddle", "lake", "sea", "ocean",
       "drink", "coffee", "soda", "juice", "beer", "wine", "spilled", "spilt", "spill", "dropped", "dunked",
       "submerged", "soaked", "drenched", "washing machine", "laundry", "liquid"]

ENTRIES = [
    {"id": "technology.device_asks.memory_hog",
     "any": ["hogging", "hog", "hogs", "eating up", "eating my", "eats up", "eat up", "using all", "using up",
             "uses up", "using the most", "uses the most", "use the most", "using so much", "using too much",
             "uses so much", "uses too much", "taking up all", "what is using", "which app is using",
             "which program is using", "what app is using", "what program is using", "which apps are using",
             "which programs are using", "which process*", "what process*", "task manager", "activity monitor",
             "high cpu", "cpu usage", "memory usage", "ram usage", "cpu at 100", "memory at 100", "cpu is at",
             "memory is at", "ram is at", "maxed out", "maxing out", "draining", "drains", "sucking up"],
     "also": [["memory", "ram", "cpu", "processor", "resources", "processing power"]],
     "not": ["storage", "hard drive", "disk space", "ssd", "space on", "photo", "photos", "pictures", "videos",
             "songs", "files",
             "icloud", "cloud", "brain", "remember", "forget", "forgetting", "memories", "memorize", "ram truck",
             "battery", "training", "memory game*", "memory card*", "sd card*",
             "sheep", "goat", "how much ram", "how much memory", "upgrade", "upgrading", "buy", "buying", "should i get"],
     "answers": [_hog],
     "ask": "",
     "weight": 0.15},
    {"id": "technology.device_asks.battery_tech",
     "any": ["solid state batter*", "silicon carbon", "graphene batter*", "battery breakthrough*",
             "battery innovation*", "battery technolog*", "battery tech", "new battery tech*", "future batter*",
             "batteries of the future", "next generation batter*", "next gen batter*"],
     "not": BATTERY_NOT,
     "answers": [_BATTERY_TECH],
     "ask": "",
     "weight": 0.15},
    {"id": "technology.device_asks.battery_future",
     "any": ["better batteries", "longer lasting batteries", "bigger batteries", "new batteries",
             "new kind of battery", "new kinds of batteries", "new type of battery", "new types of batteries",
             "battery improvements", "batteries improve", "batteries get better", "batteries ever get better",
             "batteries ever improve", "batteries improving", "batteries getting better", "battery life improve",
             "battery life get better"],
     "also": [["coming", "future", "soon", "ever", "years", "invent*", "develop*", "research*", "working on",
               "on the way", "next few", "someday", "one day", "eventually"]],
     "not": BATTERY_NOT,
     "answers": [_BATTERY_TECH],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.device_asks.fake_app_reviews",
     "any": ["fake review*", "fake rating*", "reviews are fake", "reviews fake", "ratings are fake", "ratings fake",
             "bought reviews", "paid reviews", "fake 5 star", "fake five star", "trust the reviews",
             "trust app reviews", "trust reviews", "trust the ratings", "trust ratings", "reviews real",
             "reviews legit", "reviews are real", "reviews are legit", "real reviews", "honest reviews",
             "inflated rating*", "ratings inflated", "reviews genuine", "genuine reviews", "rating is fake",
             "star rating", "star ratings"],
     "also": [["app", "apps", "app store", "play store", "google play", "application", "applications", "game",
               "games"],
              ["fake", "real", "trust", "legit", "genuine", "honest", "inflated", "bought", "paid", "tell", "spot",
               "know", "believe", "check"]],
     "not": ["amazon", "product", "products", "restaurant*", "hotel*", "yelp", "tripadvisor", "doctor*",
             "contractor*", "seller*", "buy", "buying"],
     "answers": ["Switch the sort to the newest reviews first: a high average built up years ago can hide a slide "
                 "after a recent update or a new paywall, and that's where the angry comments sit. Praise that "
                 "arrives in clumps, never mentions a feature and reads like a template is the usual sign of paid "
                 "ratings, while long complaints that describe a real problem are worth believing. A quick search "
                 "of the app's name on Reddit settles the rest."],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.device_asks.rice",
     "any": ["rice", "bag of rice", "in rice", "into rice"],
     "also": [DEVICE, WET + ["dry", "dry out", "dries", "drying", "works", "work", "help", "helps", "save", "fix"]],
     "not": ["cook*", "recipe*", "rice cooker*", "fried rice", "boil*", "eat", "eating", "meal", "dinner", "lunch",
             "sushi", "pudding", "flour", "pantry", "store", "storing", "weevil*", "bugs", "costco"],
     "answers": ["No, don't bother with rice: Apple itself warns against it, since it dries a phone no faster than "
                 "open air and its grains and starch dust can lodge in the ports. Turn the device off, don't charge it, wipe it, take out the SIM tray and case, and "
                 "stand it up somewhere dry with a fan blowing on it for 24 to 48 hours before you try it again. If "
                 "it was salt water or a sugary drink, or it acts up afterwards, take it to a repair shop before "
                 "corrosion sets in."],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.device_asks.updates_matter",
     "any": ["security update*", "software update*", "system update*", "security patch*", "updates", "update"],
     "also": [["matter", "matters", "important", "necessary", "really need", "need to install", "have to install",
               "worth installing", "bother installing", "bother with", "point of", "actually do", "really do",
               "do anything"]],
     "not": UPDATES_NOT,
     "answers": [_skip_updates],
     "ask": ""},
    {"id": "technology.device_asks.skip_updates",
     "any": ["skip", "skipping", "skipped", "ignore", "ignoring", "ignored", "put off", "putting off", "putting it off",
             "put it off", "never update", "never install", "not update",
             "not install", "not updating", "not installing", "without updating", "out of date", "outdated",
             "turn off updates", "turn off automatic updates", "remind me later"],
     "also": [["update", "updates", "updating", "security patch*", "patches", "software update*", "system update*"],
              ["risky", "risk", "bad", "dangerous", "matter", "matters", "important", "safe", "ok", "okay", "fine",
               "need to", "have to", "really need", "necessary", "big deal", "hurt", "harm", "problem", "worth",
               "should i", "do i need", "get away with", "what happens"]],
     "not": UPDATES_NOT,
     "answers": [_skip_updates],
     "ask": "",
     "weight": 0.1},
]
