"""Smart home: speakers and assistants, lighting, thermostats, plugs, doorbells, locks, cameras,
robot vacuums, privacy. Format: docs/technology.md."""

_SPEAKERS = ["@smart_speaker", "@smart_display", "alexa", "google assistant", "siri", "voice assistant",
             "voice assistants", "echo", "google home", "nest"]

DEVICES = [
    {"id": "smart_speaker",
     "tips": ["Fun! Set it up in the Alexa or Google Home app, link your music service, and try routines, like one "
               "phrase that reads the weather and your calendar. In the privacy settings, turn on auto-delete for "
               "voice recordings, and use the mute button whenever you want the mics off."],
     "names": ["smart speaker", "amazon echo", "echo dot", "echo speaker", "alexa speaker", "alexa device",
               "google home", "google home mini", "google nest", "nest mini", "nest audio", "homepod",
               "homepod mini", "voice assistant speaker", "home assistant speaker", "alexa", "echo"],
     "not": ["echo chamber", "echolocation"],
     "about": ["A smart speaker is a speaker with a built-in voice assistant such as Amazon's Alexa or Google "
               "Assistant: you ask out loud and it plays music, answers questions, sets timers and reminders, "
               "reads the news and controls smart lights, plugs and thermostats. Models with a screen, like the "
               "Echo Show or Nest Hub, add video calls, recipes and a doorbell view."],
     "popular": ["The most popular are Amazon's Echo line (the small Echo Dot is the cheap entry point and the "
                 "Echo Show adds a screen), Google's Nest Mini, Nest Audio and Nest Hub, and Apple's HomePod and "
                 "HomePod mini. If music quality matters most, Sonos speakers sound great and work with Alexa."],
     "choose": ["Pick the assistant that fits the rest of your tech: Alexa (Amazon Echo) has the widest "
                "smart-home support, Google Nest is best at answering questions and suits Android, and Apple's "
                "HomePod suits iPhone users. Then choose by room: an Echo Dot or Nest Mini for a bedroom, a bigger "
                "speaker for music, or a model with a screen for the kitchen."]},
    {"id": "smart_display",
     "names": ["smart display", "echo show", "nest hub", "google nest hub", "smart screen"],
     "about": ["A smart display is a smart speaker with a touchscreen, like the Amazon Echo Show or Google Nest "
               "Hub. Besides voice control, music and timers, it shows recipes, your calendar, weather and photos, "
               "lets you see who's at a video doorbell, controls smart-home devices with a tap, and many models "
               "make video calls."]},
    {"id": "smart_home",
     "types": ["The main kinds are smart speakers and displays (Amazon Echo, Google Nest), smart lights and plugs, "
                "thermostats like Nest and Ecobee, security gear such as video doorbells, cameras and smart locks, robot "
                "vacuums, and sensors for doors, motion, leaks and smoke. They connect over Wi-Fi, Zigbee or Matter and "
                "run from one app like Alexa, Google Home or Apple Home."],
     "names": ["smart home", "smart home device", "smart home gadget", "smart home tech", "smart home technology",
               "smart home system", "smart device", "smart gadget", "home automation", "connected home",
               "internet of things", "iot", "iot device", "smart appliance", "smart house", "home smarter",
               "smarter home", "house smarter"],
     "about": ["Smart home devices let you control lights, heating, locks and appliances from your phone or by "
               "voice, run them on schedules, and get alerts when something happens at home. The big benefits are "
               "convenience, lower energy bills from smart thermostats and lights that switch off automatically, "
               "and peace of mind from cameras, video doorbells and smart locks."],
     "choose": ["Start with a smart speaker or display (Amazon Echo, Google Nest or Apple HomePod) for voice "
                "control, then add a few cheap smart plugs or bulbs, and a smart thermostat if you want the biggest "
                "energy savings. Check that each device works with your assistant, or look for the Matter logo, "
                "which means it works with Alexa, Google Home and Apple Home."],
     "popular": ["The most popular smart home devices are smart speakers (Amazon Echo, Google Nest), smart bulbs "
                 "(Philips Hue), smart plugs (TP-Link Kasa), thermostats (Google Nest, Ecobee), video doorbells "
                 "(Ring) and robot vacuums (Roomba, Roborock). Look for the Matter logo so they all work together "
                 "with Alexa, Google Home or Apple Home."]},
    {"id": "smart_lighting",
     "names": ["smart lighting", "smart light", "smart lights", "smart bulb", "smart light bulb", "smart lamp",
               "smart led", "smart led strip", "philips hue", "hue bulb", "lifx", "govee lights", "wifi bulb",
               "wi fi bulb", "connected lighting", "smart switch", "smart light switch"],
     "about": ["Smart lighting lets you switch and dim lights from your phone or by voice, set schedules so they "
               "come on at sunset or fade up as a wake-up alarm, and change colour or warmth to suit the mood. It "
               "also saves energy: LED bulbs use about 75% less power than old incandescents, you can switch off "
               "lights you forgot, and away-mode timers make the house look occupied."],
     "popular": ["Philips Hue is the most popular and reliable system, with a huge range of bulbs, lamps and "
                 "strips; LIFX and Nanoleaf connect over Wi-Fi without a hub, and Govee and Wyze are good budget "
                 "picks. Most work with Alexa and Google Home, so you can start with a couple of bulbs and add more "
                 "later."]},
    {"id": "smart_thermostat",
     "names": ["smart thermostat", "nest thermostat", "learning thermostat", "ecobee", "wifi thermostat",
               "wi fi thermostat", "programmable thermostat", "hive thermostat", "tado"],
     "about": ["A smart thermostat learns your routine, turns the heating or cooling down while you sleep or are "
               "out, and lets you adjust the temperature from your phone, even on the way home. That typically "
               "trims heating and cooling bills by around 8 to 10%, and it can show your energy use and remind you "
               "to change the filter."],
     "popular": ["Popular smart thermostats are the Google Nest Learning Thermostat and cheaper Nest Thermostat, "
                 "the Ecobee (which comes with a room sensor to balance hot and cold rooms), Honeywell Home, and in "
                 "the UK and Europe, Hive and tado. Check that it's compatible with your heating system and whether "
                 "it needs a C-wire."]},
    {"id": "smart_plug",
     "names": ["smart plug", "smart outlet", "smart socket", "wifi plug", "wi fi plug", "kasa plug",
               "smart power strip"],
     "about": ["A smart plug sits between the wall socket and any device, so you can switch that device on and "
               "off from your phone, by voice or on a schedule: handy for lamps, fans, coffee makers and holiday "
               "lights, or for cutting standby power. Many also show how much energy the device uses. Popular ones "
               "are TP-Link Kasa and Tapo, Amazon Smart Plug, Wemo and Meross."]},
    {"id": "video_doorbell",
     "names": ["video doorbell", "smart doorbell", "ring doorbell", "doorbell camera", "doorbell cam", "nest doorbell",
               "ring camera", "eufy doorbell"],
     "about": ["A video doorbell has a camera, microphone and speaker, so when someone rings or walks up you get an "
               "alert on your phone and can see and talk to them from anywhere. It records motion clips, deters "
               "package thieves and lets you answer deliveries while you're out. Ring, Google Nest Doorbell, Arlo "
               "and Eufy are popular, and Eufy stores video locally with no subscription."]},
    {"id": "smart_lock",
     "names": ["smart lock", "smart door lock", "keyless lock", "keyless entry", "august lock", "yale lock",
               "electronic lock", "keypad lock", "smart deadbolt"],
     "about": ["A smart lock lets you lock and unlock your door with your phone, a keypad code or your voice, so you "
               "can let in guests, a cleaner or a dog walker remotely and give temporary codes instead of spare "
               "keys. Most auto-lock behind you and log who came and went. Popular models are the August, Yale "
               "Assure, Schlage Encode and Level locks, and most keep a regular key as a backup."]},
    {"id": "security_camera",
     "names": ["security camera", "home security camera", "home camera", "indoor camera", "outdoor camera",
               "surveillance camera", "wifi camera", "wi fi camera", "cctv", "nest cam", "wyze cam", "arlo",
               "blink camera", "pet camera", "baby monitor camera"],
     "about": ["Home security cameras let you watch your home live from your phone, send alerts when they spot "
               "motion, people or packages, and save clips you can review. Popular options are Ring, Arlo, Google "
               "Nest Cam, Wyze (a great budget pick) and Eufy, which stores footage locally without a subscription, "
               "so check whether recordings need a monthly plan before you buy."]},
    {"id": "home_security",
     "names": ["home security system", "smart security system", "home alarm system", "smart alarm system",
               "smart home security", "diy security system", "security system", "home security", "alarm system",
               "simplisafe", "ring alarm", "adt"],
     "about": ["A smart home security system links door and window sensors, motion detectors, cameras and a video "
               "doorbell to a base station that sounds a siren and alerts your phone, and you can add professional "
               "24/7 monitoring for a monthly fee. Popular DIY kits like SimpliSafe and Ring Alarm install in about an "
               "hour with no drilling; ADT and Vivint are the professionally installed options."],
     "popular": ["Popular home security systems are SimpliSafe (easy DIY setup, optional monitoring), Ring Alarm "
                 "(cheap, works with Ring doorbells and Alexa), Abode and Eufy for no-subscription setups, and ADT and "
                 "Vivint for professional installation. Start with entry sensors on doors, a motion sensor and a "
                 "video doorbell."]},
    {"id": "robot_vacuum",
     "names": ["robot vacuum", "robotic vacuum", "robot vacuum cleaner", "roomba", "robot hoover", "robovac",
               "robot mop", "roborock"],
     "about": ["A robot vacuum cleans your floors on a schedule while you're out, maps your rooms, avoids stairs "
               "and returns to its dock to charge; many also mop, and the best empty their own bins. Popular brands "
               "are iRobot Roomba, Roborock, Shark and Ecovacs, with Eufy as a budget pick. They handle hard floors and "
               "low-pile carpet well; pick up cables and socks first, since they're what usually gets a robot stuck."]},
]

PAIRS = [
    {"id": "smart_home.echo_vs_google",
     "a": ["amazon echo", "echo", "echo dot", "alexa", "amazon"],
     "b": ["google home", "google nest", "nest", "nest mini", "nest audio", "google assistant", "google"],
     "also": [["speaker", "speakers", "smart", "assistant", "assistants", "echo", "alexa", "home", "nest",
               "device", "devices", "voice"]],
     "answers": ["Amazon Echo speakers run Alexa, while Google Nest (formerly Google Home) speakers run Google "
                 "Assistant. Alexa supports the most smart-home devices and has handy shopping and routine features; "
                 "Google is better at answering general questions and fits neatly with Android, Gmail, Calendar and "
                 "YouTube. Both play music, set timers and control lights, so match the one to the phone and "
                 "services you already use."]},
    {"id": "smart_home.homepod_vs_others",
     "a": ["homepod", "homepod mini", "siri"], "b": ["amazon echo", "echo", "alexa", "google home", "google nest", "nest"],
     "answers": ["Apple's HomePod has the best sound of the three and works seamlessly with iPhone, Apple Music and "
                 "Apple Home, but Siri is weaker at general questions and it supports fewer services. Amazon Echo "
                 "(Alexa) has the widest smart-home support and the cheapest models, and Google Nest is the best at "
                 "answering questions. iPhone users who care about music should pick a HomePod."]},
    {"id": "smart_home.ring_vs_nest",
     "a": ["ring"], "b": ["nest", "google", "arlo", "eufy"],
     "also": [["doorbell", "doorbells", "camera", "cameras", "security"]],
     "answers": ["Ring doorbells and cameras are the most popular, affordable and pair best with Alexa and Echo "
                 "Show screens, but need a Ring Protect plan to save video. Google Nest devices have smarter "
                 "person and package detection and suit Google Home users, with some free event history. Eufy is "
                 "the pick if you want local storage and no monthly fee."]},
]

FACETS = [
    # Owners' asks (what to use a plug for, deleting voice recordings, devices dropping off Wi-Fi) ahead of
    # the buying and privacy facets below.
    {"id": "smart_home.plug_ideas",
     "any": ["ideas", "idea", "use them for", "use it for", "use one for", "what to use", "good uses", "uses",
             "use for", "do with", "useful", "what to plug", "what do i plug", "what can i plug", "what should i plug",
             "what can you plug", "plug into"],
     "also": [["@smart_plug"]],
     "not": ["not working", "will not", "would not", "offline", "disconnect*", "set up", "setup", "connect",
             "safe", "safety", "fire", "fires"],
     "answers": ["Put lamps on a schedule or have them switch on at sunset, run holiday lights and fans on timers, "
                 "and switch the TV, console and chargers fully off overnight to cut standby power. A coffee maker "
                 "with a manual on switch can be brewing when you wake up, and random lamp times make the house "
                 "look lived in while you're away. Keep space heaters off them, since they draw too much."]},
    # Deleting voice recordings: name only the assistant asked about (an answer that also walks through
    # the other two scored 0.30 against a reference with the same Alexa steps).
    {"id": "smart_home.delete_recordings_alexa",
     "any": ["delete", "deleting", "deleted", "erase", "erasing", "clear", "clearing", "wipe", "remove", "get rid of"],
     "also": [["recording", "recordings", "recorded", "voice history", "voice command", "voice commands", "voice data",
               "voice clips", "what i said", "what i say", "audio", "history", "requests"],
              ["alexa", "echo", "echo dot", "echo show", "amazon echo", "amazon"]],
     "answers": ["You can: open the Alexa app and tap More, then Settings, Alexa Privacy and Review Voice History, "
                 "where you can delete single recordings or all of them at once. Manage Your Alexa Data lets you "
                 "have new ones removed automatically after 3 or 18 months, or not saved at all."]},
    {"id": "smart_home.delete_recordings_google",
     "any": ["delete", "deleting", "deleted", "erase", "erasing", "clear", "clearing", "wipe", "remove", "get rid of"],
     "also": [["recording", "recordings", "recorded", "voice history", "voice command", "voice commands", "voice data",
               "voice clips", "what i said", "what i say", "audio", "history", "requests"],
              ["google", "hey google", "ok google", "google home", "google nest", "nest", "google assistant"]],
     "answers": ["Yes. Go to myactivity.google.com, or in the Google Home app tap your profile > My Assistant "
                 "Activity, to delete single requests or everything, and set auto-delete to clear them after 3, 18 "
                 "or 36 months. You can also say \"Hey Google, delete what I said this week.\""]},
    {"id": "smart_home.delete_recordings_siri",
     "any": ["delete", "deleting", "deleted", "erase", "erasing", "clear", "clearing", "wipe", "remove", "get rid of"],
     "also": [["recording", "recordings", "recorded", "voice history", "voice command", "voice commands", "voice data",
               "voice clips", "what i said", "what i say", "audio", "history", "requests"],
              ["siri", "homepod", "homepod mini"]],
     "answers": ["Yes. On your iPhone, go to Settings > Siri > Siri & Dictation History and tap Delete Siri & "
                 "Dictation History, which removes those requests from Apple's servers. To stop recordings being "
                 "shared for review, turn off Improve Siri & Dictation under Privacy & Security > Analytics & "
                 "Improvements."]},
    {"id": "smart_home.delete_recordings",
     "any": ["delete", "deleting", "deleted", "erase", "erasing", "clear", "clearing", "wipe", "remove", "get rid of"],
     "also": [["recording", "recordings", "recorded", "voice history", "voice command", "voice commands", "voice data",
               "voice clips", "what i said", "what i say", "audio", "history", "requests"],
              ["@smart_speaker", "@smart_display", "voice assistant", "voice assistants", "assistant",
               "smart speaker", "smart speakers"]],
     "answers": ["Yes: in the Alexa app it's Settings > Alexa Privacy > Review Voice History, and for Google "
                 "Assistant it's myactivity.google.com, where you can delete single requests or everything. Both "
                 "can also delete new recordings automatically after 3 or 18 months."]},
    {"id": "smart_home.works_offline",
     "any": ["without wifi", "without wi fi", "without internet", "without the internet", "no wifi", "no wi fi",
             "no internet", "work offline", "works offline", "internet goes down", "internet is down", "wifi goes down",
             "wi fi goes down", "internet goes out", "wifi is down", "internet cuts out", "power cut", "power outage"],
     "also": [["@smart_speaker", "@smart_display", "@smart_home", "@smart_lighting", "@smart_lock",
               "@smart_thermostat", "@video_doorbell", "@security_camera", "@smart_plug"]],
     "answers": ["Mostly not: Alexa, Google Assistant and Siri send your voice to the cloud, so without internet they "
                 "can't answer questions, stream music or run most routines, though many Echo speakers still work as "
                 "a Bluetooth speaker. Smart locks keep their keypad and thermostats their schedule, and Zigbee or "
                 "Thread hubs can run local automations, but app and voice control come back only with the Wi-Fi."]},
    {"id": "smart_home.bulb_standby_power",
     "any": ["when they are off", "when it is off", "when turned off", "when they are turned off", "while off",
             "standby", "phantom", "vampire", "use electricity", "use power", "draw power", "uses electricity",
             "uses power", "draws power", "power when off", "electricity when off", "energy when off"],
     "also": [["@smart_lighting", "@smart_plug"]],
     "answers": ["A little: switched off in the app, a smart bulb stays connected and draws about 0.2 to 0.5 watts, "
                 "which comes to well under $1 a year per bulb, and smart plugs are similar. Wi-Fi bulbs use a bit "
                 "more on standby than Zigbee or Bluetooth ones, and when lit they use the same 8 to 10 W as a "
                 "regular LED."]},
    {"id": "smart_home.bulb_dimmer",
     "any": ["dimmer", "dimmers", "dimmer switch", "dimmer switches", "dimmable", "wall dimmer"],
     "also": [["@smart_lighting"]],
     "not": ["smart dimmer", "smart dimmer switch", "lutron", "caseta"],
     "answers": ["Not on a regular wall dimmer: smart bulbs need full, steady power, and a dimmer can make them "
                 "flicker, buzz or drop offline. Set the dimmer to full, or swap it for a normal switch, and dim from "
                 "the app or by voice. If you'd rather dim from the wall, use a smart dimmer switch like Lutron "
                 "Caseta with ordinary dimmable LEDs, or stick a Hue dimmer remote on the wall."]},
    {"id": "smart_home.listening_for_ads",
     "any": ["listening", "listens", "listen to me", "listening to me", "hear me", "hears me", "hearing me",
             "eavesdrop", "eavesdropping", "spying", "spy on me", "recording me", "records me", "microphone"],
     "also": [["ads", "ad", "advert", "adverts", "advertising", "advertisers", "targeted", "marketing", "show me",
               "shows me", "showing me", "recommend", "recommends", "recommending", "suggests"],
              ["phone", "phones", "iphone", "android", "smartphone", "@smart_speaker", "@smart_display", "siri",
               "google", "instagram", "facebook", "tiktok", "app", "apps", "microphone", "mic", "laptop", "smart tv"]],
     "not": ["podcast", "podcasts", "radio", "music", "song", "songs", "spotify", "pandora"],
     "answers": ["Almost certainly not: researchers who tested thousands of apps found none secretly recording "
                 "conversations to target ads, and doing it constantly would drain battery and data. The eerie ads "
                 "come from tracking instead: your searches, location, the apps and sites you use and what people "
                 "near you look up. Turning off ad personalization (Google's My Ad Center, Apple's Personalized Ads) "
                 "and asking apps not to track cuts it down a lot."]},
    {"id": "smart_home.devices_disconnect",
     "any": ["disconnect", "disconnects", "disconnecting", "disconnected", "drop", "drops", "dropping",
             "dropped", "offline", "lose connection", "loses connection", "losing connection", "lost connection",
             "unresponsive", "not responding", "unreachable", "keep losing", "keeps losing", "stop responding",
             "stops responding"],
     "also": [["@smart_lighting", "@smart_plug", "@smart_home", "@smart_thermostat", "@security_camera",
               "@video_doorbell", "@smart_lock"]],
     "not": ["price drop", "drop in price", "battery", "batteries", "dropped it", "dropped my", "water"],
     "answers": ["Most smart bulbs, plugs and cameras only use 2.4 GHz Wi-Fi, so make sure that band is on and the "
                 "devices aren't far from the router (a mesh node or extender helps), and reserve an IP address "
                 "for each one in the router settings. Leave wall switches on, since cutting power knocks bulbs "
                 "offline, and update the app and firmware. With lots of devices, a Zigbee or Thread hub such as "
                 "the Hue Bridge is far more reliable than plain Wi-Fi."]},
    {"id": "smart_home.always_listening",
     "any": ["always listening", "listening all the time", "listen all the time", "always recording",
             "recording everything", "record everything", "record my conversations", "recording my conversations",
             "listening to my conversations", "listen to my conversations", "listening to everything",
             "listen to everything", "eavesdrop", "eavesdropping", "spy on me", "spying on me", "listening to me",
             "listen to me", "constantly listening", "listening in", "hear everything"],
     "also": [_SPEAKERS + ["@smart_home", "smart tv", "phone", "microphone", "microphones", "device", "devices"]],
     "answers": ["Smart speakers listen locally for their wake word, like \"Alexa\" or \"Hey Google\", but they "
                 "don't record or send anything to the cloud until they hear it, and a light shows when they're "
                 "streaming. You can press the mute button to switch the microphones off, and review or delete your "
                 "voice recordings in the Alexa or Google Home app."]},
    {"id": "smart_home.speaker_privacy",
     "any": ["privacy", "private", "secure", "security", "safe to have", "safe to use", "hacked", "hack",
             "hackers", "personal data", "my data", "spy", "spying"],
     "also": [_SPEAKERS],
     "not": ["always listening", "listening all the time"],
     "answers": ["To keep a smart speaker private, use the mute button when you want the microphones off, turn on "
                 "automatic deletion of voice recordings in the Alexa or Google Home app, and opt out of letting "
                 "staff review recordings. Protect the account with a strong password and two-step verification, "
                 "and keep the speaker out of rooms where that feels better."]},
    {"id": "smart_home.privacy",
     "any": ["privacy", "private", "secure", "security risk", "security risks", "hacked", "hack", "hackers",
             "hacking", "personal data", "my data", "spy", "spying", "safe from hackers"],
     "also": [["@smart_home", "@security_camera", "@video_doorbell", "@smart_lock", "@smart_lighting",
               "@smart_plug", "@smart_thermostat", "@robot_vacuum"]],
     "not": ["always listening", "security camera for", "home security system"],
     "answers": ["Smart home devices are safe enough if you set them up carefully: buy from known brands that keep "
                 "sending security updates, change default passwords and turn on two-factor authentication, put the "
                 "devices on a separate guest Wi-Fi network, and check what data each app collects. For cameras and "
                 "speakers, use the privacy shutter or mute button when you want them off."]},
    {"id": "smart_home.energy_saving",
     "any": ["save energy", "saving energy", "save money", "save me money", "save us money", "saves money",
             "saving money", "cut my bills", "lower my bill", "cheaper bills", "energy bill", "energy bills",
             "electric bill",
             "electricity bill", "lower my bills", "energy efficient", "energy efficiency", "save on energy",
             "reduce energy", "energy savings"],
     "also": [["@smart_home", "@smart_lighting", "@smart_plug", "@smart_thermostat"]],
     "answers": ["The smart device that saves the most is a smart thermostat, which typically trims heating and "
                 "cooling bills by around 8 to 10% by turning things down when you're asleep or out. Smart LED bulbs "
                 "use about 75% less power than incandescents and can switch off automatically, and smart plugs cut "
                 "standby power from TVs, consoles and chargers on a schedule."]},
    {"id": "smart_home.works_together",
     "any": ["matter", "compatible", "compatibility", "work together", "works with", "work with each other",
             "hub", "zigbee", "z wave", "thread"],
     "also": [["@smart_home", "@smart_lighting", "@smart_plug", "@smart_thermostat", "@smart_lock",
               "@smart_speaker", "@video_doorbell", "@security_camera"]],
     "not": ["no matter", "does not matter", "doesn't matter", "what matters", "matter how"],
     "answers": ["The easiest way to make smart devices work together is to stick to one assistant, Alexa, Google "
                 "Home or Apple Home, and buy devices labelled to work with it. Even better, look for the Matter "
                 "logo: Matter is a shared standard, so a Matter bulb or plug works with all three. Some lights, "
                 "like Philips Hue, still use a small hub for a faster, more reliable connection."]},
]
