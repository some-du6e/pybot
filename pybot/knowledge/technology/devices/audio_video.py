"""Headphones, earbuds, speakers, TVs and streaming devices, plus chargers and power banks.
Format: docs/technology.md."""

IGNORE = ["tv show", "tv shows", "tv series", "on tv", "tv time", "watching tv", "watch tv", "tv screen time",
          "tv program", "tv programme", "tv channel", "tv channels", "tv licence", "tv license"]

DEVICES = [
    {"id": "headphones",
     "types": ["The main types are over-ear headphones (cushions around your ears, the best sound and noise cancelling),"
                " lighter on-ear headphones, in-ear earbuds, either true wireless like AirPods or wired, and open-ear or "
                "bone-conduction headphones that let you hear traffic. Most come in wired or Bluetooth versions, and many"
                " add active noise cancelling."],
     "tips": ["Nice! Install the maker's app to update the firmware, tune the EQ and pick noise-cancelling modes, "
               "and try the different ear-tip sizes for a good seal, which improves bass and noise cancelling. Keep "
               "the volume below about 60% for long listening to protect your hearing."],
     "names": ["headphones", "headphone", "earbuds", "earbud", "earphones", "earphone", "wireless earbuds", "bluetooth headphones", "wireless headphones", "noise cancelling headphones",
               "noise canceling headphones", "over ear headphones", "in ear headphones", "headset", "galaxy buds",
               "samsung galaxy buds", "pixel buds", "beats headphones", "beats earbuds", "powerbeats",
               "beats studio", "sony headphones",
               "bose headphones", "ear buds", "true wireless earbuds"],
     "not": ["virtual reality", "vr"],
     "popular": ["Top picks are the Sony WH-1000X series and Bose QuietComfort Ultra for noise-cancelling "
                 "over-ears, Apple AirPods Pro for iPhone users, and Samsung Galaxy Buds or Sony's WF-1000X "
                 "earbuds for Android. On a budget, Anker Soundcore and JBL give solid sound and noise cancelling "
                 "for much less."],
     "choose": ["First pick the style: over-ear headphones are the most comfortable and best at noise cancelling "
                "for flights and offices, while earbuds are better for the gym and commuting. Then look for active "
                "noise cancelling if you travel, 20 or more hours of battery, a snug fit, and the right ecosystem: "
                "AirPods pair best with iPhone, Galaxy Buds or Pixel Buds with Android."],
     "about": ["Headphones come in three main styles: over-ear models that surround your ears for the best comfort "
               "and noise cancelling, on-ear ones that are smaller and lighter, and in-ear earbuds that slip into "
               "your pocket. Most are wireless over Bluetooth now, and many use active noise cancelling to block "
               "steady sounds like engine hum."]},
    {"id": "airpods",
     "names": ["airpods", "airpods pro", "airpods max", "air pods", "apple earbuds", "apple headphones"],
     "about": ["AirPods are Apple's wireless earbuds: they pair instantly with an iPhone, switch between your Apple "
               "devices automatically and work with Siri and Find My. The AirPods Pro add active noise cancelling, "
               "a transparency mode and hearing-health features, which makes them the best pick for iPhone users. "
               "They work with Android too, but only as plain Bluetooth earbuds."],
     "popular": ["Apple's lineup is the AirPods (open fit, no ear tips), AirPods with active noise cancelling, the "
                 "AirPods Pro (the best seal, noise cancelling and transparency mode) and the over-ear AirPods Max. "
                 "For most iPhone users, the AirPods Pro are the one to get."],
     "tips": ["Enjoy them! Run the ear-tip fit test in Bluetooth settings on your iPhone, turn on automatic "
              "switching between your Apple devices, and try Conversation Awareness and Adaptive Audio on the Pro "
              "models. Turn on Find My so you can make a lost bud play a sound."]},
    {"id": "bluetooth_speaker",
     "names": ["bluetooth speaker", "portable speaker", "wireless speaker", "jbl speaker", "jbl flip", "jbl charge",
               "outdoor speaker", "waterproof speaker", "party speaker"],
     "popular": ["Favorite portable speakers are the JBL Flip and Charge, Bose SoundLink Flex, Ultimate Ears "
                 "Wonderboom and Boom, and Sony's portable models: all splash-proof or waterproof with 12 or more "
                 "hours of battery. For room-filling sound at home, Sonos or a pair of powered bookshelf speakers "
                 "are a step up."]},
    {"id": "soundbar",
     "names": ["soundbar", "sound bar", "home theater system", "home theatre system", "surround sound system"],
     "about": ["A soundbar is a long, slim speaker that sits under your TV and makes dialogue clearer and sound much "
               "fuller than the TV's tiny built-in speakers. Connect it with HDMI eARC so your TV remote controls "
               "the volume, and add a subwoofer for deeper bass. Sonos, Samsung, Bose, Sony and Vizio are popular "
               "brands."]},
    {"id": "tv",
     "types": ["The main TV types are LED (LCD) sets, the cheapest and most common; QLED and Mini-LED TVs, brighter LED "
                "sets from Samsung, TCL and Hisense; and OLED TVs from LG, Sony and Samsung, with perfect blacks and the "
                "best picture in a dark room. Nearly all are now 4K smart TVs with built-in apps on Google TV, Roku, Fire"
                " TV, webOS or Tizen."],
     "tips": ["Enjoy it! Switch the picture mode from Vivid or Standard to Movie, Cinema or Filmmaker mode for the "
               "most natural picture, turn off motion smoothing for films, and update the TV's software. If dialogue "
               "sounds thin, a soundbar is the best upgrade."],
     "names": ["tv", "television", "smart tv", "4k tv", "oled tv", "qled tv", "led tv", "flat screen",
               "flat screen tv", "new tv", "samsung tv", "lg tv", "sony tv", "tcl tv", "hisense tv"],
     "popular": ["Reliable TV brands are LG and Sony for OLED sets with perfect blacks, Samsung for bright QLED and "
                 "OLED models, and TCL and Hisense for great value Mini-LED TVs. Most come with streaming apps "
                 "built in through Google TV, Roku, LG webOS or Samsung Tizen."],
     "choose": ["Pick the size by distance: a 55-inch TV suits sitting about 6 to 7 feet away, a 65-inch about 7 to "
                "9 feet. 4K is standard now; choose OLED for the best picture in a darker room or a bright "
                "QLED or Mini-LED for a sunny one, and look for HDR and a 120 Hz screen with HDMI 2.1 if you game. "
                "A soundbar fixes the thin sound of slim TVs."],
     "about": ["A smart TV connects to the internet, so you can stream Netflix, YouTube, Disney+ and other apps "
               "straight on the TV without an extra box, and many add voice control and casting from your phone. "
               "Nearly every TV sold today is a smart TV, running Google TV, Roku, LG webOS or Samsung Tizen."]},
    {"id": "streaming_device",
     "names": ["streaming device", "streaming stick", "streaming box", "streaming player", "roku", "fire stick",
               "fire tv stick", "fire tv", "chromecast", "apple tv box", "apple tv 4k", "google tv streamer",
               "media player"],
     "about": ["A streaming device plugs into your TV's HDMI port and brings apps like Netflix, YouTube, Disney+ and "
               "Prime Video to any TV, controlled with a remote or your voice. It's an easy way to make an older TV "
               "smart, or to get a faster, better-supported menu than the one built into your TV."],
     "popular": ["Popular streaming devices are the Roku Streaming Stick and Roku Ultra (simple and neutral), "
                 "Amazon's Fire TV Stick (cheap, with Alexa built in), the Google TV Streamer and Chromecast (best "
                 "for Android and Google users), and Apple TV 4K, the fastest and best for iPhone owners."]},
    {"id": "power_bank",
     "names": ["power bank", "portable charger", "battery pack", "portable battery", "external battery",
               "battery bank"],
     "popular": ["Anker, Belkin, Ugreen and Baseus make reliable power banks and chargers. A 10,000 mAh power bank "
                 "charges most phones about twice and fits a pocket, while 20,000 mAh tops up a tablet or a phone "
                 "four times. Look for USB-C Power Delivery for fast charging, and keep it under 100 Wh (about "
                 "27,000 mAh) to fly with it in your carry-on."],
     "about": ["A power bank is a rechargeable battery that charges your phone, earbuds or tablet on the go. A "
               "10,000 mAh model charges most phones about twice, and USB-C Power Delivery makes it charge fast. "
               "Airlines allow ones under 100 Wh (about 27,000 mAh) in carry-on bags only, never in checked "
               "luggage."]},
]

PAIRS = [
    {"id": "power.usbc_vs_lightning",
     "a": ["usb c", "usbc", "type c"], "b": ["lightning", "lightning cable", "lightning port"],
     "answers": ["Lightning is Apple's older connector, used on iPhones until the iPhone 15 switched to USB-C in 2023. "
                 "USB-C is the universal standard on Android phones, iPads, Macs, laptops and most accessories, and it "
                 "charges and transfers data faster, so one cable now works for almost everything. Older iPhones and "
                 "accessories still need a Lightning cable."]},
    {"id": "audio.wired_vs_wireless",
     "a": ["wired"], "b": ["wireless", "bluetooth"],
     "also": [["@headphones", "headphones", "earbuds", "earphones", "speaker", "speakers", "mouse", "keyboard",
               "audio", "sound", "music"]],
     "answers": ["Wired headphones give slightly better sound for the money, never need charging and have no delay, "
                 "which matters for gaming and music production. Wireless Bluetooth ones are far more convenient, "
                 "with no cable to snag, and most now add noise cancelling and 20 to 30 hours of battery. For "
                 "everyday listening wireless wins; for studio work or competitive gaming, go wired."]},
    {"id": "audio.over_ear_vs_earbuds",
     "a": ["over ear", "over the ear", "overear", "on ear", "headphones", "headphone"],
     "b": ["earbuds", "earbud", "in ear", "earphones", "airpods", "ear buds"],
     "answers": ["Over-ear headphones are more comfortable for long sessions, sound fuller and block noise best, "
                 "which makes them great for flights, offices and home listening. Earbuds are tiny, light and easy "
                 "to carry, and they stay put at the gym or on a run. Many people own both: over-ears for travel "
                 "and focus, earbuds for workouts and commuting."]},
    {"id": "audio.airpods_vs_others",
     "a": ["airpods", "airpods pro"], "b": ["galaxy buds", "pixel buds", "sony", "bose", "beats", "jabra"],
     "answers": ["AirPods Pro pair instantly with iPhones, switch between Apple devices and have excellent noise "
                 "cancelling, but lose most of those extras on Android. Samsung Galaxy Buds and Google Pixel Buds are "
                 "the Android equivalents, while Sony and Bose earbuds often lead on sound and noise cancelling and "
                 "work equally well with both."]},
    {"id": "tv.oled_vs_qled",
     "a": ["oled", "oled tv"], "b": ["qled", "led", "lcd", "mini led", "qled tv", "led tv"],
     "answers": ["OLED TVs light every pixel on its own, so they show perfect blacks, rich contrast and wide viewing "
                 "angles, ideal for movie nights in a dim room. QLED and other LED TVs use a backlight, so they get "
                 "brighter, which suits sunny rooms, cost less at big sizes and carry no burn-in risk. For a dark "
                 "living room choose OLED; for a bright room or a tighter budget, QLED or Mini-LED."]},
    {"id": "tv.smart_vs_regular",
     "a": ["smart tv", "smart tvs", "smart television"],
     "b": ["regular tv", "normal tv", "non smart tv", "dumb tv", "old tv", "ordinary tv", "standard tv",
           "regular television", "streaming stick", "fire stick", "roku", "chromecast"],
     "answers": ["A smart TV connects to the internet and runs apps like Netflix, YouTube and Disney+ itself, so you "
                 "only need one remote. A regular TV just shows what you plug in, but adding a cheap streaming stick "
                 "such as a Roku, Fire TV Stick or Chromecast makes it smart, and sticks often get updates longer and "
                 "run faster than the menus built into TVs."]},
    {"id": "tv.4k_vs_8k",
     "a": ["4k"], "b": ["8k", "1080p", "full hd", "hd"],
     "also": [["@tv", "tv", "tvs", "television", "screen", "screens", "monitor", "resolution", "video", "movies",
               "pixels", "camera", "streaming", "gaming", "console", "netflix", "youtube", "display", "projector"]],
     "answers": ["4K TVs have four times the pixels of Full HD (1080p), and almost all streaming, Blu-ray and console "
                 "games are made in 4K, so it's the standard to buy. 8K doubles that again, but there's barely any 8K "
                 "content and you can't see the difference at normal viewing distances unless the screen is huge. "
                 "Spend the extra on a better 4K panel such as OLED instead."]},
]

FACETS = [
    {"id": "audio.airpods_android",
     "any": ["android", "samsung", "pixel", "galaxy", "windows", "pc"],
     "also": [["@airpods"], ["work", "works", "use", "compatible", "connect", "pair", "worth", "good"]],
     "answers": ["Yes, AirPods work with Android phones and Windows PCs as regular Bluetooth earbuds: open the case, "
                 "hold the back button until the light flashes white, and pair them in Bluetooth settings. You lose "
                 "the Apple extras, like instant pairing, automatic switching, Siri and easy noise-control settings, "
                 "so Samsung Galaxy Buds or Pixel Buds are a better fit for Android."]},
    {"id": "power.fast_charging_worth",
     "any": ["fast charging", "fast charge", "fast charger", "fast chargers", "quick charge", "quick charging",
             "super fast charging", "rapid charging", "faster charging"],
     "also": [["worth", "pay extra", "paying extra", "pay more", "paying more", "spend more", "spending more",
               "a must", "do i need", "really need", "necessary", "deal breaker", "gimmick"]],
     "answers": ["For a phone that dies by the afternoon, yes: a 20 to 45 W fast charger turns a short coffee break "
                 "into hours of use, while a slow charger only really helps overnight. Most recent phones already "
                 "support it, so the extra cost is usually just a USB-C Power Delivery charger, about $20 to $30. "
                 "If you only ever charge in bed, it hardly matters."]},
    {"id": "power.fast_charging",
     "any": ["fast charging", "fast charge", "fast charger", "quick charge", "quick charging", "super fast charging",
             "rapid charging", "how many watts", "watt charger", "wattage"],
     "answers": ["Fast charging pushes more power into the battery while it's low, getting most phones from empty to "
                 "50% in about 30 minutes. You need a charger and cable that support your phone's standard, usually "
                 "USB-C Power Delivery for iPhones and Pixels and PPS for Samsung's Super Fast Charging, so a 20 to "
                 "45 W charger covers most phones. It's safe: phones slow down near full to protect the battery."]},
    {"id": "power.wireless_charging",
     "any": ["wireless charging", "wireless charger", "wireless chargers", "charging pad", "magsafe", "qi charger",
             "qi charging", "qi2"],
     "answers": ["Wireless charging is safe and convenient, but slower and a little warmer than a cable, and heat is "
                 "what ages batteries, so take off thick cases and avoid cheap pads that run hot. A Qi2 or MagSafe "
                 "charger snaps into place for faster, more efficient charging on recent iPhones and many Android "
                 "phones."]},
    {"id": "power.bank_on_plane",
     "any": ["plane", "planes", "flight", "flights", "flying", "fly", "airline", "airlines", "airport", "carry on",
             "checked bag", "checked luggage", "hand luggage", "tsa"],
     "also": [["@power_bank", "lithium battery", "lithium batteries", "spare battery", "spare batteries"]],
     "answers": ["Yes, power banks are allowed on planes, but only in your carry-on bag, never in checked luggage, "
                 "because lithium batteries are a fire risk in the hold. Ones under 100 Wh (about 27,000 mAh) need no "
                 "approval, 100 to 160 Wh need the airline's permission, and anything bigger is banned. Some "
                 "airlines also ban using them to charge devices during the flight."]},
    {"id": "audio.noise_cancelling",
     "any": ["noise cancelling", "noise canceling", "noise cancellation", "anc", "active noise"],
     "skip_intent": ["popular", "choose"],
     "answers": ["Active noise cancelling uses tiny microphones to listen to the sound around you, then plays the "
                 "opposite sound wave through the speakers so the two cancel out. It works best on steady noise like "
                 "engine hum, air conditioning or traffic; sudden sounds such as voices get through more, which is "
                 "why a good seal from the ear cups or tips matters too."]},
    {"id": "audio.headphones_workout",
     "any": ["gym", "running", "run", "runs", "workout", "workouts", "exercise", "exercising", "jogging", "sport",
             "sports", "swimming", "swim"],
     "also": [["@headphones", "@airpods"]],
     "intent": ["popular", "choose"],
     "answers": ["For workouts, pick earbuds that stay put and resist sweat (IPX4 or better): the Beats Powerbeats "
                 "Pro and Beats Fit Pro have secure wing tips, the Jabra and Jaybird sports models are rugged, and "
                 "Shokz bone-conduction headphones leave your ears open so you can hear traffic on runs. For "
                 "swimming, you need a waterproof model like the Shokz OpenSwim."]},
    {"id": "audio.headphones_kids",
     "any": ["kid", "kids", "child", "children", "toddler", "son", "daughter", "year old", "grandkids"],
     "also": [["@headphones"]],
     "intent": ["popular", "choose", "about"],
     "answers": ["For kids, choose volume-limited headphones capped at 85 decibels, which protects young ears: "
                 "favorites are the Puro BT2200, JLab JBuddies, Onanoff BuddyPhones and LilGadgets, many with soft, "
                 "bendable headbands that survive being sat on. Over-ear styles are safer and comfier than earbuds "
                 "for young children."]},
    {"id": "tv.size",
     "any": ["what size", "how big", "size tv", "size of tv", "screen size", "inch tv", "inches"],
     "also": [["@tv", "tv", "television"]],
     "answers": ["A simple rule for 4K: sit about 1 to 1.5 times the screen size away. That means a 55-inch TV for "
                 "about 6 to 7 feet, a 65-inch for 7 to 9 feet, and 75 inches or more if you sit 9 feet or further "
                 "away. When in doubt, go one size bigger: almost nobody regrets a larger TV."]},
    {"id": "power.charge_overnight",
     "any": ["charge overnight", "charging overnight", "charge my phone overnight", "charge it overnight",
             "leave it charging", "leave my phone charging", "overcharge", "overcharging", "100 percent",
             "100%", "80 percent", "80%"],
     "also": [["@smartphone", "@laptop", "@tablet", "phone", "battery", "charging", "charge"]],
     "answers": ["Charging overnight is safe: phones stop charging at 100% and modern ones use optimised charging to "
                 "hold at 80% until shortly before you wake. To make the battery last longer, avoid heat (don't "
                 "charge under a pillow or in a hot car), and keep the charge roughly between 20 and 80% when you "
                 "can; iPhones and many Android phones have a setting that caps charging at 80%."]},
]
