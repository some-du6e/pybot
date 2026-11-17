"""Video calls beyond setup and fixes: camera and mute etiquette, eating on camera, joining late or
leaving early, people talking over each other, call fatigue, looking professional, lighting,
robotic or breaking-up audio, uninvited guests and recording consent. Connection and echo fixes
live in troubleshooting.py, encryption in security.py, app picks and general tips in software.py."""

from .software import CAMERA_ZOOM, VIDEO_CALL

# A call or meeting of any kind: enough when the ask's own words (camera on, mute myself) already
# say it happens on screen.
CALL = VIDEO_CALL + ["call", "calls", "meeting", "meetings", "conference call*", "group call*", "standup*",
                     "webinar*", "class", "classes", "lecture", "lectures", "online class*", "virtual class*"]
# Remote only: leaving early, crosstalk, audio and gatecrashers read differently in a meeting room.
REMOTE = VIDEO_CALL + ["call", "calls", "video", "online", "virtual", "remote", "conference call*", "group call*",
                       "webinar*", "discord"]
# A call as such, not "online" or "a video": audio dropouts, gatecrashers and recording consent.
CALLS = VIDEO_CALL + ["call", "calls", "meeting", "meetings", "conference call*", "group call*", "webinar*"]
# Being seen: eating, lighting and backgrounds.
ON_CAMERA = VIDEO_CALL + ["on camera", "on video", "webcam", "web cam", "camera on", "video on"]
HOW_TO = ["how do i", "how can i", "how to", "where is", "where do i", "where can i"]
BROKEN = ["not working", "does not work", "will not", "would not", "can not see me", "cannot see me", "black screen",
          "not showing", "blurry", "grainy", "upside down", "frozen", "broken", "fix"]

ENTRIES = [
    {"id": "technology.video_calls.camera_etiquette",
     "any": ["camera on", "camera off", "cameras on", "cameras off", "video on", "video off", "turn off my camera",
             "turn my camera off", "turn on my camera", "turn my camera on", "turn off the camera",
             "switch off my camera", "switch my camera off", "turn off my video", "turn my video off",
             "without my camera", "without video", "show my face", "camera turned off", "camera turned on"],
     "also": [CALL],
     "not": CAMERA_ZOOM + HOW_TO + BROKEN + ["security camera*", "doorbell", "dash cam*", "dashcam*", "baby monitor",
                                             "nanny cam*", "trail cam*", "light is on", "light on", "hack*", "spy*",
                                             "watching me", "a video on", "the video on", "videos on", "youtube",
                                             "tiktok", "instagram", "upload*"],
     "answers": ["It's fine to switch your camera off now and then, especially in big or casual meetings, on a "
                 "weak connection or when you need a moment, but keep it on for small or one-on-one calls, "
                 "interviews, client meetings and whenever the host asks. If you turn it off, drop a quick note "
                 "in the chat, and set a profile photo so people see your face instead of a blank tile."],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.video_calls.camera_not_working",
     "any": ["camera", "webcam", "web cam", "my video"],
     "also": [VIDEO_CALL + ["call", "calls", "meeting", "meetings", "class", "teams"],
              BROKEN + ["no video", "not show", "turn on", "turn it on", "turn my camera on", "turn on my camera",
                        "turn the camera on", "turn my video on", "start my video", "switch on", "enable", "greyed out",
                        "grayed out", "disabled", "not detected", "can not find", "cannot find", "no camera",
                        "stopped working", "keeps turning off"]],
     "not": CAMERA_ZOOM + ["security camera*", "doorbell", "dash cam*", "dashcam*", "baby monitor", "nanny cam*",
                           "should i", "rude", "etiquette", "have to", "light is on", "light on", "hack*",
                           "spy*", "blur", "background"],
     "answers": ["Click Start Video in Zoom, or the camera button in Teams or Meet, in the meeting toolbar. If it "
                 "stays black or greyed out, quit other apps that might be using the camera, allow camera access "
                 "in your privacy settings (Windows: Settings > Privacy > Camera; Mac: System Settings > Privacy "
                 "& Security > Camera), pick the right camera in the app's video settings, then restart the app."],
     "ask": ""},
    {"id": "technology.video_calls.mute_etiquette",
     "any": ["mute myself", "muting myself", "stay muted", "staying muted", "on mute", "unmute", "unmuted",
             "unmuting", "mute button", "mute when", "muted when", "should i mute", "do i mute"],
     "also": [CALL],
     "not": BROKEN + ["tv", "television", "notification*", "group chat", "group text", "instagram", "twitter",
                      "tiktok", "facebook", "whatsapp group", "mute someone", "mute people", "mute them",
                      "mute accounts", "can not hear", "cannot hear", "greyed out", "grayed out"],
     "answers": ["Yes, in group calls stay muted whenever you aren't talking, since typing, pets, traffic and echo "
                 "carry more than you think, and unmute when you speak (in Zoom and Teams you can hold the "
                 "spacebar to talk). In a one-on-one or small, quiet call it's fine to stay unmuted so the "
                 "conversation flows."],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.video_calls.eating",
     "any": ["eat", "eating", "snack", "snacks", "snacking", "my lunch", "have lunch", "having lunch", "chewing",
             "gum"],
     "also": [ON_CAMERA],
     "not": CAMERA_ZOOM + ["before", "recipe*", "meal prep*", "diet", "healthy", "restaurant*", "pack", "packed",
                           "dog", "cat", "pet", "kid", "kids", "baby", "toddler"],
     "answers": ["In a work meeting it's best not to eat on camera: chewing is distracting and the mic picks it "
                 "up. A drink is fine, and if you really have to eat, turn your camera off and stay muted, or "
                 "say so in the chat. In casual calls with friends, or a meeting billed as a virtual lunch, "
                 "eating is completely normal."],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.video_calls.late_or_early",
     "any": ["leave early", "leaving early", "left early", "leave a meeting", "leave the meeting", "leave the call",
             "leave a call", "leave meetings", "drop off early", "drop off the call", "hop off", "join late",
             "joining late", "joined late", "late to the call", "late to a call", "late to the meeting",
             "late to a meeting", "late to meetings", "late to", "always late", "meeting early", "meetings early", "call early",
             "calls early", "class early", "webinar early"],
     "also": [REMOTE, ["leave", "leaving", "left", "drop", "dropping", "hop off", "exit", "duck out", "late"]],
     "not": ["voicemail", "phone call from", "doctor", "school pickup", "online dating", "arrive early",
             "arriving early", "join early", "joining early", "log on early", "log in early", "show up early",
             "too late"],
     "answers": ["It's fine as long as you flag it: tell the host at the start, or post a quick note in the chat "
                 "(\"I have to drop at 2:30, sorry!\"), then leave quietly without interrupting. If you join "
                 "late, come in muted, and catch up from the chat or notes instead of asking for a recap."],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.video_calls.talking_over",
     "any": ["talking over each other", "talk over each other", "talks over", "talking over me", "talk over me",
             "interrupting each other", "interrupt each other", "talk at once", "talking at once",
             "talk at the same time", "talking at the same time", "speak over each other", "cut each other off",
             "cutting each other off", "everyone talks at once"],
     "also": [REMOTE],
     "not": ["podcast*", "radio"],
     "answers": ["A small delay on calls makes people collide, so build in turn-taking: use the raise-hand "
                 "button, have one person run the call and invite each speaker, and pause a second before "
                 "jumping in. With family or friends, going around the screen in order or passing to someone by "
                 "name works well, and staying muted until it's your turn cuts the crosstalk."],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.video_calls.fatigue",
     "any": ["zoom fatigue", "video call fatigue", "meeting fatigue", "exhausted", "exhausting", "drained",
             "draining", "tiring", "tired", "worn out", "burned out", "burnt out"],
     "also": [VIDEO_CALL + ["on camera", "camera on"]],
     "not": CAMERA_ZOOM + ["sleep", "insomnia", "baby", "newborn", "tired of", "sick of", "alternative*",
                           "instead of", "battery", "data", "storage"],
     "answers": ["Video calls wear you out faster than meeting in person because you stare at faces, and at "
                 "yourself, nonstop. Hide your self-view, make some calls audio-only or walking calls, set "
                 "meetings to 25 or 50 minutes so you get breaks between them, and look away from the screen or "
                 "stand up for a couple of minutes each hour."],
     "weight": 0.1},
    {"id": "technology.video_calls.look_professional",
     "any": ["messy", "background", "backgrounds", "behind me", "clutter", "cluttered", "look professional",
             "look more professional", "looking professional", "look good", "look better", "look my best",
             "presentable"],
     "also": [ON_CAMERA],
     "not": CAMERA_ZOOM + ["background check*", "background music", "background noise", "noise", "noisy",
                           "background app*", "apps running", "running in the background", "blur", "blurred",
                           "blurry", "virtual background*", "change my background", "change the background",
                           "change background", "custom background", "wear", "wearing", "outfit*", "dress",
                           "clothes", "buy", "buying", "recommend*", "which webcam", "best webcam", "good webcam"],
     "answers": ["Turn on background blur or pick a plain virtual background, then face a window or lamp so your "
                 "face is evenly lit and raise the laptop on a few books so the camera sits at eye level. Look at "
                 "the camera when you talk, and check it all in the app's video preview a few minutes before "
                 "the call."]},
    {"id": "technology.video_calls.lighting",
     "any": ["lighting", "too dark", "look dark", "looks dark", "dark on", "backlit", "backlighting",
             "ring light", "shadow", "shadows", "washed out", "glare", "silhouette"],
     "also": [ON_CAMERA],
     "not": CAMERA_ZOOM + ["photo*", "picture*", "light is on", "light on", "indicator", "headlight*",
                           "screen glare", "buy", "buying"],
     "answers": ["Put the light in front of you, not behind: sit facing a window or set a lamp behind your "
                 "screen, and avoid a bright window at your back, which turns you into a silhouette. A cheap ring "
                 "light or a desk lamp bounced off a white wall gives soft, even light, and turning the screen "
                 "brightness down a little stops the blue glow on your face."],
     "weight": 0.1},
    {"id": "technology.video_calls.robotic_audio",
     "any": ["robotic", "robot voice", "like a robot", "breaking up", "breaks up", "cutting out", "cuts out",
             "keeps cutting", "choppy audio", "choppy sound", "choppy voice", "audio drops", "voice drops",
             "garbled", "distorted"],
     "also": [CALLS + ["discord"]],
     "not": ["boyfriend", "girlfriend", "partner", "husband", "wife", "dating", "relationship", "breakup",
             "break up with", "broke up", "sugar", "carbs", "carb", "dairy", "gluten", "caffeine", "alcohol",
             "coupon*", "paper", "fabric", "scissors", "speaker", "speakers", "headphone*", "earbud*", "airpods",
             "car stereo", "radio", "cell", "cellular", "signal", "bars", "reception", "carrier", "phone call",
             "phone calls", "landline", "video game*", "online game*"],
     "answers": ["A robotic or breaking-up voice almost always means your connection is dropping data. Plug in "
                 "with an Ethernet cable or move closer to the router, close apps and downloads that use "
                 "bandwidth, and switch off your video for a moment to free up the line. If it only happens on "
                 "one device, update the app or try a wired headset, since Bluetooth can garble audio too."],
     "weight": 0.2},
    {"id": "technology.video_calls.uninvited_guests",
     "any": ["zoombomb*", "zoom bomb*", "uninvited", "gatecrash*", "crash the call", "crashing the call",
             "crashing our call", "crashed our call", "crashed the call", "crash the meeting",
             "crashing the meeting", "crashing our meeting", "crashed our meeting", "crashed the meeting",
             "strangers", "random people", "people we do not know", "people i do not know", "trolls", "intruder*",
             "unwanted guests", "keep people out"],
     "also": [CALLS + ["class", "classes", "virtual"],
              ["join*", "crash*", "show up", "showing up", "showed up", "pop in", "popping in", "get in",
               "getting in", "got in", "keep out", "keep them out", "block", "stop", "prevent", "kick", "remove",
               "uninvited", "zoombomb*", "zoom bomb*", "trolls", "intruder*", "gatecrash*", "unwanted"]],
     "not": ["door", "doorbell", "spam*", "robocall*", "phone number", "scam call*", "calls from", "calling me",
             "call me", "text me", "texts", "messag*", "dm", "dms", "friend request*", "follow*", "comment*",
             "instagram", "facebook", "tiktok", "snapchat", "roblox", "minecraft", "fortnite", "networking",
             "talk to", "talking to", "make friends", "see my", "seeing my"],
     "answers": ["Lock it down in the meeting settings: require a passcode, turn on the waiting room so you "
                 "admit each guest yourself, and lock the meeting once everyone has joined. Share the link "
                 "privately instead of posting it publicly, and limit screen sharing to the host, so if someone "
                 "does slip in you can remove them in seconds from the participants list."],
     "ask": ""},
    {"id": "technology.video_calls.recording_consent",
     "any": ["record", "records", "recording", "recorded"],
     "also": [CALLS],
     "focus": [["without telling", "without asking", "without permission", "permission", "consent", "legal",
                "illegal", "allowed", "secretly", "notify", "notified", "know if", "tell if", "see if",
                "find out", "warn", "tell them"]],
     "not": ["voicemail", "music", "song", "podcast", "screen record*", "tv show*", "record player", "vinyl",
             "world record*", "criminal record*", "medical record*", "phone call", "phone calls"],
     "answers": ["In Zoom, Teams and Google Meet everyone sees a notice when the built-in recorder starts, so "
                 "you can't record that way in secret, and the host has to allow it. Many places, including "
                 "about a dozen US states and most of Europe, require everyone's consent, so the safe habit is "
                 "to ask at the start: \"Mind if I record this so I can take notes?\""],
     "ask": "",
     "weight": 0.1},
    {"id": "technology.video_calls.boss_can_see",
     "any": ["boss see", "boss know", "employer see", "employer know", "manager see", "manager know", "company see",
             "company know", "work see", "it see", "monitor me", "monitoring me", "track what i do", "spy on me",
             "see my screen", "see what i am doing", "see what i do", "see my activity", "see my other tabs",
             "see my tabs", "see my desktop", "track my activity"],
     "also": [VIDEO_CALL + ["call", "calls", "meeting", "meetings", "slack", "work computer", "work laptop",
                            "company laptop", "company computer"]],
     "answers": ["On a call, people only see what you choose to share: your camera and the window or screen you "
                 "share, not the rest of your computer, though Teams and Slack show your status (Available, Away) "
                 "from your activity. On a company-owned laptop, IT can install monitoring software that logs apps, "
                 "websites and even screenshots, so keep personal browsing to your own devices."],
     "ask": ""},
]
