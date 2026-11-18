"""Phone and software asks the device tables leave open: whether a phone needs antivirus, signs a
phone has been hacked, whether a call or text alone can hack it, installing apps from outside the
official stores, what happens to paid apps when switching between iPhone and Android, whether 5G is
worth it, how durable foldables are, whether a screen protector is worth it, whether a phone
replaces a real camera, which streaming service sounds best, and getting back an unsaved document.
Computer antivirus and hacked accounts stay with technology.security, choosing a case with
phones.screen_protector, and phone-versus-camera differences with the devices pairs."""

import re

_W = re.compile


def _has(text, pattern):
    return pattern.search(" " + text + " ") is not None


PHONE = ["phone", "phones", "iphone", "iphones", "android", "androids", "smartphone", "smartphones", "samsung",
         "galaxy", "pixel", "cell", "cellphone", "mobile", "tablet", "ipad"]

SWITCH = ["switching to android", "switch to android", "switched to android", "switching from iphone",
          "switch from iphone", "switched from iphone", "switching to iphone", "switch to iphone",
          "switched to iphone", "switching from android", "switch from android", "switched from android",
          "switching to an android", "switch to an android", "switching to an iphone", "switch to an iphone",
          "moving to android", "move to android", "moving to iphone", "move to iphone", "moving to an iphone",
          "go from iphone", "going from iphone", "go from android", "going from android", "iphone to android",
          "android to iphone", "iphone to an android", "android to an iphone", "iphone to samsung",
          "iphone to a samsung", "samsung to iphone", "samsung to an iphone", "iphone to a pixel"]
SWITCH_PHONES = ["iphone", "iphones", "android", "ios", "samsung", "galaxy", "pixel"]

_IOS = _W(r" (?:iphone|iphones|iphone's|ipad|ipads|ios|apple) ")
_ANDROID = _W(r" (?:android|androids|samsung|galaxy|pixel|motorola|oneplus|xiaomi|play store|google play) ")


def _antivirus(turn, ctx):
    text = turn.text
    ios, android = _has(text, _IOS), _has(text, _ANDROID)
    if ios and not android:
        return ("No, an iPhone doesn't need one: iOS seals every app off in its own sandbox and only installs from "
                "the App Store, so antivirus apps can't scan anything and mostly sell VPNs or identity monitoring. "
                "Keep iOS updated, turn on two-factor authentication for your Apple ID and be wary of links in "
                "texts and emails.")
    if android and not ios:
        return ("Usually not: Google Play Protect, built into every Android phone with Google Play, scans your apps "
                "for malware automatically. Stick to the Play Store, keep the phone updated and turn down apps that "
                "ask for permissions they don't need. A free scanner like Bitdefender or Malwarebytes only earns its "
                "place if you install apps from outside the store.")
    return ("Most people don't need one: iPhones only install apps from the App Store and seal each one off, and "
            "Android phones come with Google Play Protect, which scans apps for malware automatically. Keep the "
            "phone updated, stick to the official store and be wary of links in texts; a free scanner like "
            "Bitdefender only earns its place on an Android phone that installs apps from elsewhere.")


_SHEETS = _W(r" (?:excel|spreadsheet|spreadsheets|workbook|workbooks) ")
_SLIDES = _W(r" (?:powerpoint|slides|slideshow|presentation) ")
_GDOCS = _W(r" (?:google docs|google doc|google drive|google sheets|google slides) ")


def _unsaved(turn, ctx):
    text = turn.text
    if _has(text, _GDOCS):
        return ("It's almost certainly still there: Google Docs, Sheets and Slides save every change as you type. "
                "Reopen the file from drive.google.com, and if something is missing, go to File > Version history > "
                "See version history and restore an earlier copy. Docs only loses typing done offline without "
                "offline mode switched on.")
    if _has(text, _SHEETS):
        app, menu = "Excel", "File > Info > Manage Workbook > Recover Unsaved Workbooks"
    elif _has(text, _SLIDES):
        app, menu = "PowerPoint", "File > Info > Manage Presentation > Recover Unsaved Presentations"
    else:
        app, menu = "Word", "File > Info > Manage Document > Recover Unsaved Documents"
    return ("Often, yes. Reopen %s and look for the Document Recovery panel on the left, or go to %s; on a Mac, %s "
            "reopens its AutoRecovery files when it restarts. To stop it happening again, save the file to OneDrive "
            "and switch on AutoSave at the top of the window." % (app, menu, app))


_DURABLE = _W(r" (?:durable|durability|last|lasts|break|breaks|broken|fragile|crease|creases|hinge|hinges|"
              r"reliable|hold up|holds up|tough|sturdy|scratch|scratches|waterproof|water resistant) ")


def _foldable(turn, ctx):
    durable = ("They're far tougher than the first models: Samsung rates its current Galaxy Z Fold and Z Flip hinges "
               "for at least 200,000 folds, over five years of opening them 100 times a day, and most now resist "
               "water too. The weak spot is the soft inner screen, which dents and scratches more easily than glass "
               "and costs several hundred dollars to replace, so keep the factory protector on and consider the "
               "maker's care plan.")
    if _has(turn.text, _DURABLE):
        return durable
    return ("A foldable is worth it if you'll really use the bigger screen for reading, video or two apps side by "
            "side, or love a phone that folds to pocket size; flips like the Motorola Razr start around $700, while a "
            "Galaxy Z Fold costs about $1,900. Current hinges are rated for at least 200,000 folds, but the soft inner "
            "screen scratches more easily than glass, so keep its protector on.")


ENTRIES = [
    {"id": "technology.device_aspects.phone_antivirus",
     "any": ["antivirus", "anti virus", "antivirus app*", "virus protection", "virus scanner*", "malware protection",
             "security app", "security apps", "norton", "mcafee", "avast", "bitdefender", "malwarebytes"],
     "also": [PHONE],
     "not": ["windows", "pc", "pcs", "laptop", "laptops", "computer", "computers", "mac", "macbook", "desktop",
             "chromebook"],
     "answers": [_antivirus],
     "ask": ""},
    {"id": "technology.device_aspects.phone_hacked_signs",
     "any": ["hacked", "hacking my", "hacked into", "spyware", "stalkerware", "being tracked", "tracking my phone",
             "monitoring my phone", "spying on my phone", "bugged", "compromised", "someone is in my phone",
             "someone has access to my phone"],
     "also": [PHONE, ["tell", "know", "signs", "sign", "check", "find out", "suspect", "symptoms", "detect",
                      "is my phone", "is my iphone", "is my android", "is someone", "could someone", "how would i"]],
     "not": ["instagram", "facebook", "email account", "bank account", "whatsapp account", "tiktok", "snapchat"],
     "answers": ["Telltale signs are a battery that suddenly drains much faster, a phone that runs hot or slow while "
                 "idle, data use you can't explain, pop-ups, and apps, messages or calls you don't recognise. Delete "
                 "any app or profile you didn't install (on an iPhone, check Settings > General > VPN & Device "
                 "Management), update the software and change your Apple or Google password from another device. If "
                 "the signs stay, back up and factory reset the phone."],
     "ask": ""},
    {"id": "technology.device_aspects.hack_by_call",
     "any": ["calling me", "call me", "calls me", "phone call", "phone calls", "a call", "answering a call",
             "answer a call", "answer the phone", "answering the phone", "pick up", "picking up", "missed call",
             "text message", "a text", "texting me", "opening a text", "reading a text", "open a text"],
     "also": [["hack", "hacks", "hacked", "hacker", "hackers", "hacking", "virus", "malware", "spyware",
               "get into my phone", "take over my phone"]],
     "not": ["account", "instagram", "facebook", "email", "computer", "laptop"],
     "answers": ["Almost never: simply answering a call or opening a text can't hack an up-to-date phone. The danger "
                 "is the caller, who may pose as your bank or carrier to talk you into reading out a code or "
                 "password, or a link in a text that leads to a fake login page or a malicious app. Never share a "
                 "verification code, hang up and call back on the official number, and keep the phone updated."],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.device_aspects.sideload_apps",
     "any": ["outside the app store", "outside of the app store", "outside the play store", "outside of the play store",
             "outside the official", "outside of the official", "outside google play", "not from the app store",
             "not on the app store", "not in the app store", "not from the play store", "not on the play store",
             "not in the play store", "apk", "apks", "apk file*", "sideload*", "side load*", "third party app store*",
             "third party store*", "alternative app store*", "unofficial app*", "unknown sources", "unknown apps"],
     "also": [["app", "apps", "apk", "apks", "game", "games", "download", "downloads", "downloading", "install",
               "installing", "installed", "application", "applications", "sideload*", "side load*"]],
     "not": ["windows", "pc", "mac", "macbook", "laptop", "computer", "chromebook", "steam"],
     "answers": ["It's riskier: the App Store and Google Play scan apps for malware, while APK files from random "
                 "websites are one of the main ways spyware and banking trojans reach Android phones. If you need an "
                 "app that isn't in the store, get it only from the developer's own site or a well-known source like "
                 "F-Droid, check the permissions it asks for, and switch Install unknown apps back off afterwards."],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.device_aspects.switch_platform_apps",
     "any": SWITCH,
     "also": [["app", "apps", "paid", "purchase", "purchases", "purchased", "bought", "subscription", "subscriptions",
               "games", "pay for again", "buy again"], SWITCH_PHONES],
     "answers": ["Paid apps don't carry over: purchases belong to Apple's or Google's store, so you'd have to buy them "
                 "again on the other side, though many are free there anyway. Subscriptions such as Spotify, Netflix "
                 "or Microsoft 365 belong to your account with that company, so they keep working once you sign in "
                 "on the new phone. Google's Switch to Android and Apple's Move to iOS apps bring over contacts, "
                 "photos and messages."],
     "ask": "",
     "weight": 0.15},
    {"id": "technology.device_aspects.switch_platform_data",
     "any": SWITCH,
     "also": [["photo", "photos", "pictures", "contacts", "messages", "texts", "imessage", "whatsapp", "data",
               "transfer", "transferring", "move my", "keep my", "lose my", "losing my", "everything", "calendar",
               "videos", "music", "chats"], SWITCH_PHONES],
     "not": ["paid", "purchase", "purchases", "purchased", "bought", "subscription", "subscriptions"],
     "answers": ["Google's Switch to Android app on the iPhone copies your contacts, calendar, photos and videos to "
                 "the new phone over Wi-Fi during setup, and Apple's Move to iOS app on Android does the same in the "
                 "other direction, messages included. Before switching away from an iPhone, turn off iMessage and "
                 "FaceTime in Settings so texts reach your number, and move WhatsApp chats with its own transfer "
                 "option."],
     "ask": "",
     "weight": 0.15},
    {"id": "technology.device_aspects.five_g_worth",
     "any": ["5g", "5g phone", "5g phones", "5g network", "5g plan", "5g data", "5g service", "5g coverage"],
     "also": [["worth", "need", "upgrade", "upgrading", "difference", "notice", "faster", "better", "bother",
               "matter", "really", "point", "hype", "overrated"]],
     "not": ["home internet", "router", "broadband", "wifi", "wi fi", "health", "cancer", "radiation", "dangerous",
             "safe", "covid", "ghz", "stocks", "stock"],
     "answers": ["Only if your carrier has solid 5G where you live and work. It downloads faster than 4G and copes "
                 "better in crowds, but for messages, browsing and streaming most people barely notice the "
                 "difference, and it can drain the battery a little faster. Nearly every new phone has 5G anyway, so "
                 "it isn't a reason to upgrade on its own; you'll get it when you next replace your phone."],
     "ask": "",
     "weight": 0.15},
    {"id": "technology.device_aspects.foldable_phones",
     "any": ["foldable", "foldables", "foldable phone", "foldable phones", "folding phone", "folding phones",
             "fold phone", "fold phones", "galaxy z fold", "galaxy z flip", "z fold", "z flip", "pixel fold",
             "razr"],
     "also": [["durable", "durability", "last", "lasts", "break", "breaks", "broken", "fragile", "crease", "creases",
               "hinge", "hinges", "worth", "reliable", "hold up", "holds up", "tough", "sturdy", "scratch*",
               "waterproof", "water resistant", "good idea", "gimmick", "practical"]],
     "answers": [_foldable],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.device_aspects.screen_protector_worth",
     "any": ["screen protector", "screen protectors", "tempered glass", "glass protector", "glass protectors",
             "screen guard", "screen guards"],
     "also": [["worth", "need", "necessary", "bother", "point", "pointless", "waste", "really help", "do they work",
               "does it work", "actually work", "do anything", "overrated"],
              ["screen", "screens", "glass", "protector", "protectors", "guard", "guards"]],
     "not": ["laptop", "tv", "television", "monitor", "camera", "watch", "smartwatch"],
     "answers": ["For most people, yes: a $10 to $20 tempered-glass protector takes the scratches, and often the crack "
                 "from a drop, that would otherwise mean a $200 to $400 screen repair. Modern phone glass shrugs off "
                 "keys, but sand and grit in a pocket still scratch it. Pick one sold with an alignment frame so it "
                 "goes on without bubbles, and pair it with a case whose edge stands above the screen."],
     "ask": "",
     "weight": 0.2},
    {"id": "technology.device_aspects.phone_vs_real_camera",
     "any": ["real camera", "proper camera", "dedicated camera", "actual camera", "separate camera",
             "standalone camera", "dslr", "dslrs", "mirrorless", "mirrorless camera", "digital camera",
             "point and shoot"],
     "also": [PHONE, ["need", "worth", "still", "bother", "replace", "replaced", "instead", "enough", "good enough",
                      "better", "point", "obsolete", "waste"]],
     "not": ["phone camera broke", "camera app", "security camera", "webcam", "dashcam", "doorbell"],
     "answers": ["For everyday photos, travel and social media, a recent phone is enough, and its processing often "
                 "beats a beginner camera in tricky light. A camera with a bigger sensor and interchangeable lenses "
                 "still wins for sports, wildlife and other faraway subjects, clean low-light shots and real "
                 "background blur; a mirrorless model like the Canon EOS R50 or Sony a6400 with its kit lens is a "
                 "good start."],
     "ask": "",
     "weight": 0.15},
    {"id": "technology.device_aspects.streaming_sound_quality",
     "any": ["sound quality", "audio quality", "best sound", "sounds best", "sound best", "sounds better",
             "sound better", "better sound", "best audio", "better audio", "best quality", "highest quality", "lossless", "hi res", "high resolution audio",
             "hifi", "hi fi", "flac", "bitrate", "audiophile*"],
     "also": [["streaming", "stream", "spotify", "apple music", "tidal", "amazon music", "youtube music", "qobuz",
               "deezer", "music service", "music services", "music app", "music apps"]],
     "not": ["headphones for", "speaker for", "earbuds for", "video", "netflix", "podcast*", "microphone",
             "recording", "record"],
     "answers": ["Tidal, Qobuz, Apple Music and Amazon Music Unlimited all stream lossless CD-quality and hi-res audio "
                 "at no extra cost, and Apple Music and Amazon add Dolby Atmos spatial audio; Spotify added lossless "
                 "to Premium in 2025. To actually hear the difference you need wired headphones or a good speaker, "
                 "since Bluetooth earbuds compress the sound anyway."],
     "ask": "",
     "weight": 0.15},
    {"id": "technology.device_aspects.unsaved_document",
     "any": ["unsaved", "did not save", "forgot to save", "before i saved", "before i could save", "before saving",
             "without saving", "lost my document", "lost my essay", "lost my work", "lost my file", "lost my doc",
             "lost my report", "lost my paper", "recover a document", "recover my document", "recover my essay",
             "recover the document", "autosave", "auto save", "autorecover", "auto recover"],
     "also": [["word", "document", "documents", "doc", "docs", "essay", "file", "report", "paper", "assignment",
               "excel", "spreadsheet", "powerpoint", "presentation", "google docs", "work", "thesis", "draft"]],
     "not": ["game", "games", "save money", "saving money", "photos", "contacts", "game progress"],
     "answers": [_unsaved],
     "ask": "",
     "weight": 0.1},
]
