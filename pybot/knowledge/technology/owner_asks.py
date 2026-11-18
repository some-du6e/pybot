"""Everyday asks from phone and app owners that sit under the same topics as the device tables: app
reviews (do developers read them, leaving one, rating pop-ups, reporting a fake one), app
permissions and signing in with Google or Facebook, apps missing in your country, apps without a
card, updating every app, paying for Microsoft Office, downloading free software, dark mode and
battery, replacing a phone battery, Apple or Samsung versus a repair shop, a muffled speaker, a
stolen phone, Face ID versus a passcode, VPNs on a phone and their legality, 6G, AI features,
satellite texting, smart glasses, mesh Wi-Fi, smart bulb hubs, app time limits, muting a smart
speaker, heated clothing and Ethernet for video calls. Each answer names only the platform asked
about when the message names one."""

import re

_W = re.compile


def _has(text, pattern):
    return pattern.search(" " + text + " ") is not None


PHONE = ["phone", "phones", "iphone", "iphones", "android", "smartphone", "smartphones", "samsung", "galaxy",
         "pixel", "cell", "cellphone", "mobile", "tablet", "ipad"]
APP = ["app", "apps", "application", "applications", "game", "games", "app store", "play store", "google play"]

_IOS = _W(r" (?:iphone|iphones|iphone's|ipad|ipads|ios|apple|app store|icloud) ")
_ANDROID = _W(r" (?:android|androids|samsung|galaxy|pixel|motorola|oneplus|xiaomi|play store|google play) ")


def _platform(text):
    ios, android = _has(text, _IOS), _has(text, _ANDROID)
    if ios and not android:
        return "ios"
    if android and not ios:
        return "android"
    return "both"


def _by_platform(ios, android, both):
    def answer(turn, ctx):
        return {"ios": ios, "android": android, "both": both}[_platform(turn.text)]
    return answer


_PERMISSIONS = _by_platform(
    "Only give an app the access it needs for what you use it for: a photo editor needs your photos, a game or "
    "flashlight needs nothing. When an iPhone app asks for photos, choose Limited Access to share just the ones you "
    "pick, and review every app's access under Settings > Privacy & Security; take back anything that doesn't make "
    "sense.",
    "Only give an app the access it needs for what you use it for: a photo editor needs your photos, a game or "
    "flashlight needs nothing. On Android, open Settings and search for Permission manager to see which apps can "
    "reach your photos, contacts, camera and microphone, and pick Allow only while using the app where you can.",
    "Only give an app the access it needs for what you use it for: a photo editor needs your photos, a game or "
    "flashlight needs nothing. Review it all under Settings > Privacy & Security on an iPhone, or the Permission "
    "manager in Android's settings, and take back anything that doesn't make sense.")

_UPDATE_ALL = _by_platform(
    "Open the App Store, tap your profile picture at the top right, pull down to refresh and tap Update All. To stop "
    "doing it by hand, turn on Settings > App Store > App Updates, and your iPhone installs them overnight.",
    "Open the Play Store, tap your profile picture, then Manage apps & device, and tap Update all. Under Settings > "
    "Network preferences > Auto-update apps you can have them install automatically over Wi-Fi.",
    "On an iPhone, open the App Store, tap your profile picture and tap Update All; on Android, open the Play Store, "
    "tap your profile picture > Manage apps & device > Update all. Both stores can also update apps automatically "
    "overnight once you switch it on in their settings.")

_STOLEN = _by_platform(
    "Act fast: from another device, sign in at icloud.com/find, choose the iPhone and turn on Mark As Lost, which "
    "locks it and shows your number, then erase it if you won't get it back. Call your carrier to suspend the SIM so "
    "nobody can use your number or receive your codes, change your Apple ID and email passwords, and report it to the "
    "police with its IMEI number.",
    "Act fast: from another device, go to google.com/android/find and choose Secure device to lock it and show your "
    "number, then erase it if you won't get it back (Samsung's SmartThings Find works too). Call your carrier to "
    "suspend the SIM so nobody can use your number or receive your codes, change your Google and email passwords, "
    "and report it to the police with its IMEI number.",
    "Act fast: from another device, use icloud.com/find for an iPhone or google.com/android/find for Android to lock "
    "the phone and show your number, then erase it if you won't get it back. Call your carrier to suspend the SIM so "
    "nobody can use your number or receive your codes, change your main passwords, and report it to the police with "
    "its IMEI number.")

_TIME_LIMITS = _by_platform(
    "On an iPhone, go to Settings > Screen Time > App Limits > Add Limit, pick the app (or the whole Social "
    "category), set a daily time and tap Add. When the time is up the app is blocked for the day, and a Screen Time "
    "passcode that someone else picks stops you from simply tapping Ignore Limit.",
    "On Android, open Settings > Digital Wellbeing & parental controls, tap the app in the dashboard and set an App "
    "timer (on a Samsung it's Settings > Digital Wellbeing > App timers). Once the time is used up, the app's icon "
    "greys out and it won't open until midnight.",
    "Use your phone's own timers: on an iPhone, Settings > Screen Time > App Limits > Add Limit; on Android, Settings "
    "> Digital Wellbeing > App timers. Pick the app, set a daily time, and when it's used up the app is blocked for "
    "the rest of the day.")

_SPEAKER = [("alexa", _W(r" (?:alexa|echo|echos|echo dot|amazon) ")),
            ("google", _W(r" (?:google home|google nest|nest|hey google|google assistant|google speaker) ")),
            ("homepod", _W(r" (?:homepod|homepods|siri) "))]


def _speaker(text):
    found = [name for name, pat in _SPEAKER if _has(text, pat)]
    return found[0] if len(found) == 1 else "any"


def _mute(turn, ctx):
    return {
        "alexa": "Yes: press the microphone button on top of the Echo, and the light ring turns red to show the "
                 "microphones are cut off; press it again when you want Alexa back. On an Echo Show the same button "
                 "can also close the camera shutter.",
        "google": "Yes: slide the microphone switch on the side or back of the Google Nest speaker, and the lights "
                  "turn orange to show the microphones are off until you switch it back.",
        "homepod": "A HomePod has no mute switch, but you can say \"Hey Siri, stop listening\", or turn off Listen "
                   "for \"Siri\" in the Home app under the HomePod's settings; it then only listens when you touch "
                   "the top.",
        "any": "Yes: an Amazon Echo has a microphone button on top that turns its light red, and Google Nest speakers "
               "have a switch on the side or back that turns the lights orange; either way the microphones are cut "
               "off until you switch them back. A HomePod has no switch, so say \"Hey Siri, stop listening\".",
    }[_speaker(turn.text)]


def _bluetooth_speaker(turn, ctx):
    return {
        "alexa": "Yes: say \"Alexa, pair Bluetooth\" (or in the Alexa app go to Devices > your Echo > Bluetooth "
                 "Devices > Pair a new device), then pick the Echo in your phone's Bluetooth settings. Next time just "
                 "say \"Alexa, connect my phone\".",
        "google": "Yes: say \"Hey Google, Bluetooth pairing\" (or in the Google Home app open the speaker's Settings > "
                  "Audio > Paired Bluetooth devices > Enable pairing mode), then pick the speaker in your phone's "
                  "Bluetooth settings.",
        "homepod": "Not over regular Bluetooth: a HomePod plays audio from an iPhone, iPad or Mac with AirPlay, from the "
                   "AirPlay icon in Control Center, so an Android phone can't stream to it directly.",
        "any": "Usually, yes: say \"Alexa, pair Bluetooth\" to an Echo, or \"Hey Google, Bluetooth pairing\" to a Google "
               "Nest speaker, then pick it in your phone's Bluetooth settings. A HomePod is the exception: it only "
               "plays from Apple devices through AirPlay.",
    }[_speaker(turn.text)]


_IPHONE_ONLY = _W(r" (?:iphone|iphones|iphone's|apple) ")


def _repair_shop(turn, ctx):
    maker = "Apple" if _has(turn.text, _IPHONE_ONLY) else ("Samsung" if _has(turn.text, _W(r" (?:samsung|galaxy) "))
                                                           else "the maker")
    extra = (" Ask an independent shop whether it uses genuine parts, since a non-Apple screen or battery shows an "
             "\"unknown part\" notice." if maker == "Apple" else " Ask an independent shop which parts it uses and "
             "how long its repair warranty lasts.")
    return ("Go to %s or an authorized repair shop if the phone is still under warranty or a care plan, since a "
            "third-party fix can void it, and for water damage or complicated faults. For an older phone's screen or "
            "battery, a well-reviewed independent shop is often cheaper and can do it the same day.%s" % (maker, extra))


def _battery(turn, ctx):
    price = ("Apple charges about $70 to $120 depending on the model" if _has(turn.text, _IPHONE_ONLY)
             else "the maker or a repair shop charges about $50 to $120")
    return ("Usually, yes, if the rest of the phone still does what you need: once battery health falls below about "
            "80% or it shuts off early, a new battery makes it last a full day again, and " + price + ", far less "
            "than a new phone. It's only not worth it if the phone no longer gets software updates.")


ENTRIES = [
    # App reviews
    {"id": "technology.owner_asks.developers_read_reviews",
     "any": ["read the reviews", "read reviews", "read my review", "read my app review", "read the app reviews", "read our reviews", "read app reviews",
             "see the reviews", "see my review", "respond to reviews", "reply to reviews", "answer reviews",
             "care about reviews", "care about ratings", "look at reviews", "read the ratings", "pay attention to reviews"],
     "also": [["developer", "developers", "app maker", "app makers", "devs", "dev", "makers", "the company"]],
     "answers": ["Many do, especially small studios: the App Store and Google Play let developers reply publicly to "
                 "reviews, and they watch them closely because ratings affect how high an app shows up in searches. "
                 "A specific review, naming your device, the app version and what went wrong, is the one most likely "
                 "to get a reply or a fix, though the app's own support link usually reaches the team faster."],
     "ask": "", "weight": 0.1},
    {"id": "technology.owner_asks.leave_review",
     "any": ["leave a review", "leaving a review", "leave reviews", "write a review", "writing a review", "rate an app",
             "rate the app", "rating an app", "rate apps", "leave a rating", "leaving a rating", "give a review",
             "post a review", "leave a star rating", "give it five stars", "give it 5 stars"],
     "also": [APP + ["developer", "developers"]],
     "not": ["restaurant", "hotel", "amazon", "product", "doctor", "google maps", "yelp", "business"],
     "answers": ["Yes, especially for small developers: ratings decide how high an app appears in App Store and Google "
                 "Play searches, so an honest review with a line about what you like really helps it get found. On an "
                 "iPhone, open the app's page in the App Store and tap a star under Ratings & Reviews; on Android, "
                 "find it in Google Play and tap a star under Rate this app."],
     "ask": "", "weight": 0.1},
    {"id": "technology.owner_asks.rating_prompts",
     "any": ["asking me to rate", "ask me to rate", "asks me to rate", "asking me to review", "asks me to review",
             "asking for a rating", "asking for ratings", "asking for a review", "ask for a review", "ask for reviews",
             "asking for reviews", "rate this app", "rating pop up", "rating pop ups", "rating popup", "rating popups",
             "review pop up", "review pop ups", "rate us", "enjoying this app"],
     "answers": ["Ratings decide where an app ranks in App Store and Google Play searches, so developers ask while "
                 "you're happy, right after you finish a level or a task. Apple limits that pop-up to three times a "
                 "year per app, and you can switch it off entirely in Settings > App Store > In-App Ratings & "
                 "Reviews; on Android, tap Not now or rate it once and it usually stops."],
     "ask": "", "weight": 0.1},
    {"id": "technology.owner_asks.report_fake_review",
     "any": ["report a review", "report reviews", "report the review", "report a fake review", "report fake reviews",
             "report fake ratings", "report a fake rating", "flag a review", "flag reviews", "flag fake reviews",
             "flag the review"],
     "also": [APP + ["app review", "app reviews"]],
     "not": ["amazon", "product", "restaurant", "hotel", "yelp", "google maps", "business"],
     "weight": 0.2,
     "answers": [_by_platform(
         "In the App Store, open the app's Ratings & Reviews, touch and hold the review and tap Report a Concern, then "
         "pick the reason, such as spam or off-topic. If the whole app seems to be buying ratings, you can also tell "
         "Apple through reportaproblem.apple.com.",
         "In Google Play, open the app's Ratings and reviews, tap the three dots next to the review and choose to "
         "report it, picking a reason such as spam or fake. Google removes reviews that break its rules, and repeated "
         "reports on one app get its ratings looked at.",
         "On an iPhone, touch and hold the review in the App Store and tap Report a Concern; in Google Play, tap the "
         "three dots next to the review and report it. Pick a reason such as spam or fake, and the store's team "
         "checks it against its rules.")],
     "ask": ""},
    # App security
    {"id": "technology.owner_asks.app_permissions",
     "any": ["access to my photos", "access my photos", "access to my contacts", "access my contacts",
             "access to my camera", "access my camera", "access to my microphone", "access my microphone",
             "access to my files", "access to my pictures", "access my pictures", "app permissions", "permissions",
             "permission"],
     "also": [APP],
     "not": ["location", "kids", "child", "children", "parental", "landlord", "employer", "boss", "school"],
     "answers": [_PERMISSIONS],
     "ask": "", "weight": 0.15},
    {"id": "technology.owner_asks.social_login",
     "any": ["sign in with google", "sign in with facebook", "sign in with apple", "log in with google",
             "log in with facebook", "log in with apple", "login with google", "login with facebook",
             "signing in with google", "signing in with facebook", "logging in with google", "logging in with facebook",
             "continue with google", "continue with facebook", "my google account to sign", "my facebook account to sign",
             "my google account to log", "my facebook account to log", "with my google account",
             "with my facebook account", "with my google", "with my facebook", "google or facebook account",
             "facebook or google account", "google or facebook login", "social login", "social logins"],
     "answers": ["Generally, yes: the app never sees your password, and Google or Facebook warn you about suspicious "
                 "logins, but it does share your name, email and sometimes your photo, and if that one account is "
                 "lost, every linked app goes with it. Sign in with Apple can hide your real email. Protect the main "
                 "account with two-factor authentication and remove apps you no longer use in its security settings."],
     "ask": "", "weight": 0.1},
    # App stores
    {"id": "technology.owner_asks.app_not_in_country",
     "any": ["not available in my country", "not available in my region", "not available in this country",
             "not available in your country", "not available in the uk", "not available in canada",
             "in my country", "in my region", "my country's", "country's app store", "country's play store", "region locked", "region lock", "change my app store country",
             "change my play store country", "change the country", "app store country", "play store country",
             "different country", "another country", "other countries"],
     "also": [APP + ["download"], ["find", "available", "unavailable", "not show", "can not", "download", "get it",
                                   "change", "switch", "why"]],
     "not": ["travel", "trip", "move to", "moving to", "visa", "roaming", "sim", "esim", "censorship", "vpn"],
     "answers": ["Developers choose which countries get their app, and some are held back by local laws or licensing, "
                 "so each country's store has a different line-up. You can only switch your store to a country where "
                 "you live and have a payment method: on an iPhone under Settings > your name > Media & Purchases > "
                 "View Account > Country/Region, or in Google Play's settings, which allows one change a year."],
     "ask": "", "weight": 0.1},
    {"id": "technology.owner_asks.apps_without_card",
     "any": ["without a credit card", "without a card", "without adding a card", "without adding a credit card",
             "without a payment method", "no credit card", "no payment method", "without entering a card",
             "without my card", "without payment", "without a debit card", "without putting in my card"],
     "also": [APP + ["apple id", "apple account", "download", "downloads"]],
     "answers": [_by_platform(
         "Yes: free apps don't need a card. Go to Settings > your name > Payment & Shipping, tap the card and remove "
         "it, or choose None when you create the Apple Account; you'll need to clear any unpaid balance and active "
         "subscriptions first. For paid apps, an Apple gift card works instead.",
         "Yes: free apps don't need a card. When Google Play asks for a payment method, tap Skip, and you can still "
         "download every free app; for paid ones, a Google Play gift card or your carrier's billing works instead.",
         "Yes: free apps don't need a card. On an iPhone, choose None as the payment method under Settings > your "
         "name > Payment & Shipping, and on Android, tap Skip when Google Play asks for one; for paid apps, a gift "
         "card works instead.")],
     "ask": "", "weight": 0.1},
    {"id": "technology.owner_asks.update_all_apps",
     "any": ["update all my apps", "update all apps", "update all the apps", "update my apps", "updating my apps",
             "update apps", "update all of my apps", "apps updated", "apps update automatically",
             "apps to update automatically", "auto update apps", "automatic app updates", "update apps automatically",
             "update my apps automatically"],
     "not": ["skip", "skipping", "ignore", "ignoring", "put off", "risky", "matter", "laptop", "windows", "computer"],
     "answers": [_UPDATE_ALL],
     "ask": "", "weight": 0.1},
    # Software applications
    {"id": "technology.owner_asks.office_worth_paying",
     "any": ["microsoft office", "microsoft 365", "office 365", "ms office", "office subscription"],
     "also": [["worth", "pay", "paying", "free alternative", "free alternatives", "free version", "free instead",
               "need to buy", "cheaper", "good enough", "is it necessary"]],
     "not": ["student discount", "outlook email"],
     "answers": ["For most home use, the free options are enough: Google Docs, Sheets and Slides, LibreOffice and the "
                 "free web versions of Word and Excel at office.com all open and save Office files. Microsoft 365, "
                 "about $100 a year for one person or $130 for a family of six with 1 TB of storage each, earns its "
                 "price if you need advanced Excel, the full desktop apps offline, or files that must match your "
                 "work's exactly."],
     "ask": "", "weight": 0.1},
    {"id": "technology.owner_asks.free_software_safe",
     "any": ["free software", "free programs", "free program", "freeware", "download software", "downloading software",
             "download programs", "downloading programs", "software from the internet", "programs from the internet",
             "cracked software", "pirated software", "software online", "programs online"],
     "also": [["safe", "safely", "risky", "virus", "viruses", "malware", "trust", "dangerous", "legit", "trustworthy"]],
     "answers": ["It can be, if you get it from the right place: download from the developer's own website or the "
                 "Microsoft Store or Mac App Store, never from ads or download sites with several big Download "
                 "buttons. Untick bundled toolbars and offers in the installer, keep Windows Security or your Mac's "
                 "built-in protection on, and steer clear of cracked programs, one of the commonest ways malware "
                 "spreads."],
     "ask": "", "weight": 0.1},
    # Smartphone features
    {"id": "technology.owner_asks.dark_mode_battery",
     "any": ["dark mode", "dark theme", "dark themes"],
     "also": [["battery", "batteries", "power", "save", "saves", "saving", "last longer", "drain"]],
     "answers": ["Only on phones with an OLED screen, which includes most recent iPhones and Android phones: there "
                 "black pixels are switched off, so dark mode saves up to about 40% of screen power at full "
                 "brightness, though only a few percent at the indoor brightness most people use. On an LCD screen "
                 "the backlight stays on whatever the colour, so it saves almost nothing."],
     "ask": "", "weight": 0.15},
    # Smartphone repair
    {"id": "technology.owner_asks.phone_battery_replace",
     "any": ["replace the battery", "replacing the battery", "battery replacement", "battery replaced", "new battery",
             "replace my battery", "replacing my battery", "replace its battery", "change the battery",
             "swap the battery"],
     "also": [PHONE],
     "not": ["car", "laptop", "macbook", "watch", "smoke", "remote", "key fob", "scale", "ebike", "e bike"],
     "answers": [_battery],
     "ask": "", "weight": 0.15},
    {"id": "technology.owner_asks.repair_shop_choice",
     "any": ["third party repair", "third party shop", "repair shop", "repair shops", "independent repair",
             "independent shop", "apple store", "authorized repair", "official repair", "genius bar", "local repair",
             "local shop", "samsung repair", "mall kiosk", "repair place"],
     "also": [["repair", "repairs", "fix", "fixed", "screen", "battery", "cracked", "broken"],
              ["or", "versus", "vs", "better", "should i", "worth", "cheaper", "safe", "trust", "which"]],
     "not": ["car", "laptop", "macbook", "bike", "shoe", "shoes", "watch"],
     "answers": [_repair_shop],
     "ask": "", "weight": 0.1},
    {"id": "technology.owner_asks.muffled_speaker",
     "any": ["muffled", "crackling", "crackly", "distorted", "speaker is quiet", "speaker quiet", "speaker sounds",
             "speaker not working", "speaker stopped working", "speaker does not work", "sound is quiet",
             "earpiece is quiet", "can barely hear"],
     "also": [["speaker", "speakers", "earpiece", "sound", "calls", "audio"], PHONE],
     "not": ["car", "tv", "laptop", "headphones", "earbuds", "airpods", "bluetooth speaker", "voice", "cold", "ear"],
     "answers": ["Usually it's dirt in the speaker grille: brush it gently with a dry, soft toothbrush, lift lint out "
                 "with a bit of sticky tape, and check that the case or screen protector isn't covering it. If the "
                 "phone got wet, give it a day to dry, then restart it and make sure Bluetooth isn't sending the "
                 "sound elsewhere. If it's still muffled, the speaker needs replacing, typically $50 to $100."],
     "ask": "", "weight": 0.1},
    # Smartphone security
    {"id": "technology.owner_asks.phone_stolen",
     "any": ["stolen", "stole my phone", "stole my iphone", "steals my phone", "lost my phone", "lose my phone",
             "lost my iphone", "lose my iphone", "lost my android", "lost my samsung", "phone was stolen",
             "phone got stolen", "phone gets stolen"],
     "also": [PHONE],
     "not": ["car", "wallet", "bike", "identity", "package", "credit card", "card", "account", "password",
             "find a lost", "track a lost"],
     "answers": [_STOLEN],
     "ask": "", "weight": 0.1},
    {"id": "technology.owner_asks.biometrics_vs_passcode",
     "any": ["face id", "face unlock", "facial recognition", "fingerprint", "fingerprint scanner", "touch id",
             "biometric", "biometrics", "fingerprint unlock"],
     "also": [["passcode", "pin", "pin code", "password", "pattern", "safer", "secure", "security", "safe",
               "hack", "hacked", "unlock"]],
     "not": ["laptop", "windows hello", "door", "lock box", "gun", "airport", "passport", "police"],
     "answers": ["Both are secure, and they work best together. Apple puts the odds of a stranger unlocking Face ID "
                 "at 1 in 1,000,000, against 1 in 10,000 for guessing a 4-digit PIN, and it stops people watching "
                 "you type your code. The passcode is still the master key, so make it six digits or longer; on "
                 "cheaper Android phones, camera-only face unlock is weaker than the fingerprint sensor."],
     "ask": "", "weight": 0.1},
    {"id": "technology.owner_asks.vpn_on_phone",
     "any": ["vpn", "vpns", "a vpn"],
     "also": [PHONE, ["need", "should i", "worth", "use", "using", "get", "point", "necessary"]],
     "not": ["legal", "illegal", "netflix", "china", "work vpn", "company vpn"],
     "answers": ["Mostly for public Wi-Fi: on café, hotel or airport networks a VPN stops others on the network seeing "
                 "what you do, and it lets you watch home streaming abroad. At home or on mobile data you don't really "
                 "need one, since banking and most apps already encrypt their traffic. If you get one, pick a "
                 "well-known service like Proton VPN, Mullvad or NordVPN, and skip unknown free VPN apps, which often "
                 "sell your data."],
     "ask": "", "weight": 0.15},
    {"id": "technology.owner_asks.vpn_legal",
     "any": ["vpn", "vpns", "a vpn"],
     "also": [["legal", "illegal", "allowed", "against the law", "banned", "ban", "law"]],
     "answers": ["Yes, in most countries, including the US, UK, Canada, Australia and the EU, using a VPN is legal, "
                 "although whatever you do through it still has to be. A handful of countries ban or tightly restrict "
                 "them, including China, Russia, Iran, North Korea, Belarus and Turkmenistan. Streaming services may "
                 "block VPNs under their terms, but that's their rule, not the law."],
     "ask": "", "weight": 0.2},
    # Upcoming smartphone technology
    {"id": "technology.owner_asks.six_g",
     "any": ["6g", "6g phone", "6g phones", "6g network", "6g networks"],
     "answers": ["6G is the next generation of mobile networks after 5G, aiming for even faster speeds, near-instant "
                 "response and better coverage, partly with new radio frequencies and satellites. The standards are "
                 "still being written and the first commercial networks are expected around 2030, so no phone has it "
                 "yet and it's no reason to wait before buying one."],
     "ask": "", "weight": 0.2},
    {"id": "technology.owner_asks.phone_ai_features",
     "any": ["ai features", "ai feature", "ai on my phone", "ai on phones", "ai phone", "ai phones", "apple intelligence",
             "galaxy ai", "ai in phones", "ai in my phone", "ai tools on", "phone ai", "smartphone ai", "ai stuff"],
     "also": [["useful", "worth", "need", "gimmick", "gimmicky", "point", "good for", "actually", "what can", "what do",
               "do anything", "hype", "overrated", "use"]],
     "answers": ["Some are genuinely handy: erasing people from the background of photos, live translation of calls "
                 "and texts, summaries of long messages and notifications, and Circle to Search on Android. Others, "
                 "like AI-written texts and generated images, are more fun than useful. Apple Intelligence, Galaxy AI "
                 "and Google's Gemini features come free on recent phones, so they're a bonus rather than a reason to "
                 "upgrade."],
     "ask": "", "weight": 0.15},
    {"id": "technology.owner_asks.satellite_texting",
     "any": ["satellite", "satellites", "via satellite", "by satellite", "satellite messaging", "satellite texting",
             "satellite sos", "satellite connectivity"],
     "also": [["text", "texts", "texting", "message", "messages", "messaging", "sos", "emergency", "no signal",
               "no service", "call", "calls", "phone", "phones", "iphone", "android", "pixel", "galaxy"]],
     "not": ["tv", "dish", "internet", "radio", "weather", "gps", "images", "pictures", "space station", "moon",
             "orbit", "launch"],
     "answers": ["Yes, on many recent phones: the iPhone 14 and later can send texts and Emergency SOS by satellite "
                 "when there's no signal, free for now in the US and some other countries, and recent Pixel and "
                 "Galaxy phones can too. T-Mobile's T-Satellite service with Starlink adds texting from dead zones to "
                 "many other phones. You need a clear view of the sky, and each message takes a few seconds to a "
                 "minute."],
     "ask": "", "weight": 0.1},
    # Wearable displays
    {"id": "technology.owner_asks.smart_glasses_worth",
     "any": ["smart glasses", "ray ban meta", "ray bans meta", "meta glasses", "meta ray ban", "meta ray bans",
             "ray ban smart glasses", "meta ray ban glasses"],
     "also": [["worth", "good", "useful", "point", "buy", "buying", "get", "gimmick", "recommend", "should i", "do they"]],
     "not": ["prescription", "glasses wearer", "contacts", "contact lenses", "vr", "virtual reality", "headset",
             "movies", "privacy", "record", "recording", "creepy"],
     "answers": ["They're worth it if you'd really use hands-free photos, calls and music: the Ray-Ban Meta glasses "
                 "start around $300, look like normal sunglasses, shoot photos and video from your point of view and "
                 "play audio through open-ear speakers. Most models have no screen in the lens (Meta's Ray-Ban Display "
                 "adds one for about $800), and the battery lasts a few hours of use, with a top-up from the case."],
     "ask": "", "weight": 0.15},
    # Wi-Fi
    {"id": "technology.owner_asks.mesh_wifi",
     "any": ["mesh", "mesh wifi", "mesh wi fi", "mesh system", "mesh network", "mesh router", "mesh routers",
             "wifi extender", "wi fi extender", "wifi extenders", "wi fi extenders", "range extender", "range extenders",
             "wifi booster", "wi fi booster", "wifi boosters", "wi fi boosters"],
     "also": [["wifi", "wi fi", "internet", "router", "signal", "house", "home", "rooms", "upstairs", "network",
               "coverage", "extender", "booster"]],
     "not": ["bag", "bags", "strainer", "sieve", "fabric", "shirt", "shoes", "fence", "screen door", "netting"],
     "answers": ["A mesh system is worth it if your home is big, has several floors or thick walls, or the Wi-Fi drops "
                 "out in some rooms: two or three units around the house share one network and hand your devices "
                 "between them. Popular kits are Eero, TP-Link Deco, Google Nest Wifi and Netgear Orbi, from about "
                 "$150 for two, and they beat cheap plug-in extenders, which often halve the speed. In a small flat, "
                 "one good router in a central spot is enough."],
     "ask": "", "weight": 0.1},
    # Smart lighting
    {"id": "technology.owner_asks.smart_bulb_hub",
     "any": ["hub", "a hub", "the hub", "bridge", "a bridge", "hue bridge", "smart hub", "zigbee hub"],
     "also": [["smart bulb", "smart bulbs", "smart light", "smart lights", "light bulbs", "bulbs", "bulb", "hue",
               "smart lighting", "lights", "lighting"], ["need", "needs", "require", "required", "without", "work",
                                                         "necessary", "have to"]],
     "not": ["bike", "wheel", "usb hub", "usb c hub", "laptop", "monitor", "dental", "teeth", "nose"],
     "answers": ["Most don't any more: Wi-Fi and Bluetooth smart bulbs from Wyze, Kasa, Govee and Philips Hue connect "
                 "straight to their app and to Alexa, Google Home or Apple Home. A hub such as the Hue Bridge, or a "
                 "Zigbee or Matter controller, helps once you have lots of bulbs, since it keeps them off your Wi-Fi, "
                 "reacts faster and runs schedules even when the internet is down."],
     "ask": "", "weight": 0.1},
    # Social media addiction
    {"id": "technology.owner_asks.app_time_limits",
     "any": ["time limit", "time limits", "app limit", "app limits", "app timer", "app timers", "daily limit",
             "daily limits", "limit my time", "limit how much time", "limit my screen time", "set a limit",
             "set limits", "block the app", "block apps", "lock me out", "lock myself out"],
     "also": [["app", "apps", "instagram", "tiktok", "youtube", "facebook", "snapchat", "reddit", "twitter",
               "social media", "phone", "iphone", "android", "games"]],
     "not": ["kid", "kids", "child", "children", "son", "daughter", "teen", "teenager", "parental", "toddler",
             "exam", "test", "parking", "speed"],
     "answers": [_TIME_LIMITS],
     "ask": "", "weight": 0.15},
    # Smart speakers
    {"id": "technology.owner_asks.mute_smart_speaker",
     "any": ["turn off the microphone", "turn off the mic", "turn the mic off", "turn the microphone off",
             "turn off its microphone", "mute the microphone", "mute the mic", "mute", "disable the microphone",
             "disable the mic", "switch off the microphone", "switch off the mic", "stop it listening",
             "stop it from listening", "stop listening", "turn off listening", "mute button", "mic off",
             "microphone off"],
     "also": [["echo", "alexa", "google home", "nest", "smart speaker", "smart speakers", "homepod", "siri", "speaker",
               "speakers", "echo dot"]],
     "not": ["zoom", "teams", "call", "meeting", "laptop", "tv", "car", "headphones", "earbuds"],
     "answers": [_mute],
     "ask": "", "weight": 0.15},
    {"id": "technology.owner_asks.smart_speaker_bluetooth",
     "any": ["bluetooth speaker", "as a speaker", "as a bluetooth", "play music from my phone",
             "play music from my iphone", "play music from my android", "pair my phone", "connect my phone",
             "pair it with my phone", "connect it to my phone", "stream from my phone", "bluetooth"],
     "also": [["echo", "alexa", "google home", "nest", "homepod", "smart speaker", "echo dot", "nest mini",
               "nest audio"], ["phone", "iphone", "android", "music", "spotify", "laptop", "pair", "connect", "use"]],
     "not": ["car", "headphones", "earbuds", "airpods", "tv", "lights", "bulbs", "thermostat"],
     "answers": [_bluetooth_speaker],
     "ask": "", "weight": 0.15},
    # Smart clothing
    {"id": "technology.owner_asks.heated_clothing",
     "any": ["heated jacket", "heated jackets", "heated vest", "heated vests", "heated gloves", "heated socks",
             "heated clothing", "heated clothes", "heated coat", "heated coats", "battery heated", "heated hoodie"],
     "also": [["work", "works", "warm", "worth", "good", "safe", "last", "battery", "wash", "washing", "really",
               "actually"]],
     "weight": 0.2,
     "answers": ["Yes, they work well: thin carbon-fibre panels in the back and chest, powered by a small battery pack, "
                 "warm up in a minute or two and reach about 40 to 55 °C (100 to 130 °F), usually for 3 to 10 hours "
                 "depending on the setting. They're best for slow outdoor time like matches, fishing, rides or winter "
                 "commutes; take the battery out before machine-washing on a gentle cycle."],
     "ask": ""},
    # Video call quality
    {"id": "technology.owner_asks.ethernet_video_calls",
     "any": ["ethernet", "ethernet cable", "wired connection", "lan cable", "network cable", "plug into the router",
             "plug in to the router", "wired internet"],
     "also": [["zoom", "teams", "video call", "video calls", "meetings", "meeting", "calls", "google meet", "webex",
               "facetime", "skype", "gaming", "lag"]],
     "answers": ["Yes, if you can: an Ethernet cable gives a steadier connection than Wi-Fi, with no drops from walls, "
                 "distance or the neighbours' networks, so frozen video and robotic audio mostly disappear. Most "
                 "laptops need a cheap USB-C to Ethernet adapter. If a cable can't reach, sit closer to the router "
                 "and use its 5 GHz band."],
     "ask": "", "weight": 0.1},
]
