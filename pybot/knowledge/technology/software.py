"""Everyday software: word processors and office suites, spreadsheets and slides, apps that sync
across phone and computer, notes, operating systems, updates, photo and video editing, messaging
and video-call apps. Video-call problems and security are in troubleshooting.py and security.py."""

DEVICE = ["phone", "phones", "phone's", "iphone", "iphones", "android", "smartphone", "smartphones", "computer",
          "computers", "computer's", "laptop", "laptops", "laptop's", "pc", "pcs", "mac", "macbook", "tablet",
          "tablets", "ipad", "ipads", "chromebook", "windows", "device", "devices"]
VIDEO_CALL = ["video call*", "video chat*", "video conferenc*", "video meeting*", "zoom", "facetime", "skype",
              "google meet", "microsoft teams", "ms teams", "teams call*", "teams meeting*", "webex",
              "online meeting*", "virtual meeting*", "video interview*"]
CALL_PROBLEMS = ["freez*", "frozen", "choppy", "lag", "lags", "lagging", "laggy", "drop", "drops", "dropping",
                 "quality", "blurry", "pixelat*", "cutting out", "cuts out", "delay", "delayed", "echo", "echoing",
                 "stutter*", "buffer*", "glitch*", "crash*", "disconnect*", "not working", "keeps"]
CALL_SECURITY = ["secure", "security", "safe", "safety", "private", "privacy", "encrypt*", "hack*", "zoombomb*",
                 "zoom bomb*", "spy", "spying"]
CAMERA_ZOOM = ["lens", "lenses", "optical zoom", "digital zoom", "zoom in", "zoom out", "binocular*", "telescope",
               "dslr", "mirrorless", "zoom lens"]
LIST_ASK = ["popular", "best", "good", "option", "options", "recommend", "recommend*", "which", "what are", "free",
            "suggest*", "alternative*", "should i use", "do you know", "any good", "favorite", "top"]

NOTES_ANSWER = ("Google Keep is the simplest free option for quick notes and lists, Microsoft OneNote is a free "
                "digital notebook with sections, Notion is great for organized notes and planning, and Apple "
                "Notes is excellent if you're all-Apple. For handwriting on an iPad, GoodNotes and Notability "
                "are the favorites. All of them sync between your phone and computer.")

ENTRIES = [
    {"id": "technology.software.word_processors",
     "any": ["word processor*", "word processing", "writing software", "document software",
             "alternative to microsoft word", "alternatives to microsoft word", "alternative to word",
             "alternatives to word", "free version of word", "like microsoft word", "instead of microsoft word",
             "instead of word", "microsoft word or", "word or google docs", "google docs or"],
     "answers": ["Microsoft Word is the standard, included with Microsoft 365, and there's a free, simpler "
                 "version on the web at office.com. Google Docs is free, runs in any browser and is the easiest "
                 "for sharing and editing together, LibreOffice Writer is a free download that opens Word files, "
                 "and Apple Pages comes free on Macs, iPhones and iPads."]},
    {"id": "technology.software.office_suites",
     "any": ["office suite*", "office software", "productivity suite*", "microsoft office", "microsoft 365",
             "office 365", "google workspace", "libreoffice", "open office", "openoffice", "iwork",
             "office programs", "office apps"],
     "answers": ["The main office suites are Microsoft 365 (Word, Excel, PowerPoint and Outlook, by subscription, "
                 "with free basic versions on the web at office.com), Google Workspace (Docs, Sheets and Slides, "
                 "free with a Google account and the easiest for working together), LibreOffice (free, open "
                 "source and offline) and Apple iWork (Pages, Numbers and Keynote, free on Apple devices). "
                 "Students can often get Microsoft 365 free through their school."]},
    {"id": "technology.software.spreadsheets",
     "any": ["spreadsheet", "spreadsheets", "microsoft excel", "ms excel", "excel spreadsheet*", "in excel",
             "excel formula*", "excel skills", "learn excel", "learning excel", "excel or", "or excel",
             "excel vs", "use excel", "using excel", "excel file*", "excel sheet*", "excel course*",
             "excel tutorial*", "excel for beginners", "google sheets"],
     "answers": ["Microsoft Excel is the standard, especially at work, and comes with Microsoft 365 (with a free "
                 "web version at office.com). Google Sheets is free, runs in the browser and is best for sharing, "
                 "and LibreOffice Calc and Apple Numbers are free alternatives. To learn, start with SUM, "
                 "AVERAGE, sorting and filters, then move on to XLOOKUP, charts and pivot tables; Microsoft's free "
                 "training pages and YouTube tutorials cover all of it."]},
    {"id": "technology.software.presentation_apps",
     "any": ["presentation software", "presentation app*", "presentation tool*", "presentation program*",
             "slides software", "slideshow software", "slide show software", "slideshow app*", "keynote app",
             "prezi", "powerpoint alternative*", "alternative to powerpoint", "alternatives to powerpoint",
             "instead of powerpoint"],
     "answers": ["PowerPoint is the classic, Google Slides is free and great for building a deck together, Apple "
                 "Keynote is free on Macs with polished animations, and Canva is the quickest way to a "
                 "good-looking deck from templates. Prezi is an option if you want a zooming, less linear "
                 "style."]},
    {"id": "technology.software.slide_design",
     "any": ["powerpoint", "power point", "slide deck", "slideshow", "slide show", "google slides",
             "presentation slides", "my slides", "the slides", "slides for"],
     "also": [["tips", "design", "designing", "better", "engaging", "look good", "look professional",
               "how many", "font", "advice", "ideas", "improve", "make my", "make a good", "boring"]],
     "not": ["presentation software", "app", "apps", "program", "programs", "software", "tool", "tools",
             "playground", "water"],
     "answers": ["Keep one idea per slide with a short headline and a big image or chart instead of paragraphs, "
                 "use text of at least 24 points and two or three colors, and plan on roughly one slide per "
                 "minute of talking. Put the details in your speaker notes rather than on the slide, and end with "
                 "one clear takeaway people will remember."]},
    {"id": "technology.software.cross_platform_apps",
     "any": ["phone and computer", "phone and my computer", "phone and laptop", "phone and my laptop",
             "computer and phone", "computer and my phone", "laptop and phone", "laptop and my phone",
             "phone and pc", "pc and phone", "phone and tablet", "phone and ipad", "iphone and mac",
             "mac and iphone", "across devices", "across all my devices", "across my devices", "on all my devices",
             "between devices", "between my devices", "sync across", "syncs across", "sync between",
             "syncs between", "cross platform", "multiple devices", "different devices"],
     "also": [["app", "apps", "application", "applications", "software", "program", "programs", "tool", "tools",
               "service", "services"]],
     "not": ["charger*", "cable", "cables", "screen time", "kid", "kids", "child", "children", "password*",
             "netflix", "streaming", "stream", "hulu", "disney", "tv", "subscription", "family plan", "spotify"],
     "answers": ["Plenty of apps sync automatically between phone and computer once you sign in to the same "
                 "account: Google Drive, Dropbox or OneDrive for files, Google Docs or Microsoft 365 for "
                 "documents, Notion, Evernote or Google Keep for notes, Todoist for to-do lists, WhatsApp or "
                 "Telegram for messages, and Spotify for music. Most are free; install the phone app, then use the "
                 "desktop app or website on the computer."]},
    {"id": "technology.software.notes_apps",
     "any": ["notes app", "notes apps", "note app", "note apps", "onenote", "evernote", "goodnotes", "notability",
             "notion app", "obsidian app", "app for notes", "apps for notes", "note taking app*",
             "notetaking app*"],
     "answers": [NOTES_ANSWER]},
    {"id": "technology.software.digital_note_taking",
     "any": ["note taking", "notetaking", "taking notes", "take notes", "digital notes", "notes on my",
             "keep notes", "keeping notes", "organize my notes", "organizing my notes"],
     "also": [["app", "apps", "software", "tool", "tools", "program", "programs", "digital", "laptop", "tablet",
               "ipad", "computer", "phone", "online", "stylus"]],
     "not": ["cornell", "method", "methods", "handwrit*", "by hand", "paper", "notebook", "lecture*",
             "musical", "music", "piano", "fragrance", "perfume", "wine", "tasting"],
     "answers": [NOTES_ANSWER]},
    {"id": "technology.software.operating_systems",
     "any": ["operating system", "operating systems"],
     "answers": ["An operating system is the main software that runs a device: it manages the hardware, memory "
                 "and files and lets you open apps. On computers the big ones are Windows (most PCs), macOS "
                 "(Macs), ChromeOS (Chromebooks) and Linux (free, popular with programmers and on servers); on "
                 "phones and tablets it's Android and Apple's iOS and iPadOS."]},
    {"id": "technology.software.software_vs_hardware",
     "any": ["software and hardware", "hardware and software", "software vs hardware", "hardware vs software",
             "software versus hardware", "what is software", "what is hardware", "difference between software",
             "difference between hardware", "computer hardware", "what does software mean"],
     "answers": ["Hardware is the physical parts of a computer you can touch, like the screen, keyboard, "
                 "processor and memory; software is the programs that run on it, from the operating system such "
                 "as Windows or iOS to apps like Chrome or Spotify. A simple way to picture it: the hardware is "
                 "the piano, and the software is the music played on it."]},
    {"id": "technology.software.open_source",
     "any": ["open source"],
     "answers": ["Open-source software is software whose code is published for anyone to read, use, change and "
                 "share, usually for free. Well-known examples are Linux, Firefox, LibreOffice, VLC, WordPress and "
                 "the core of Android. It's built by communities and companies together, and because anyone can "
                 "inspect the code, security problems tend to be spotted and fixed quickly."]},
    {"id": "technology.software.updates",
     "any": ["update", "updates", "updating", "software update*", "system update*", "security update*",
             "firmware update*"],
     "also": [DEVICE + ["software", "app", "apps", "firmware", "operating system", "system", "browser",
                        "ios", "macos"]],
     "not": ["upgrade", "upgrading", "new phone", "new laptop", "new computer", "buy", "buying", "resume",
             "linkedin", "status", "news", "profile", "wardrobe", "kitchen", "bathroom", "house", "decor",
             "slow", "slower", "slowly", "battery", "after the update", "after an update", "after updating",
             "since the update", "since updating", "keep me updated", "weather"],
     "answers": ["Installing updates promptly is one of the best things you can do for your devices: most patch "
                 "security holes that attackers already know about, and they fix bugs too. Turn on automatic "
                 "updates for your phone, computer and apps, and let big system updates run overnight while the "
                 "device charges. They're under Settings > General > Software Update on an iPhone, Settings > "
                 "System on Android, and Settings > Windows Update on a PC."]},
    {"id": "technology.software.photo_editing",
     "any": ["photo editing", "photo editor*", "edit photos", "edit my photos", "editing photos", "edit pictures",
             "edit my pictures", "editing pictures", "picture editing", "image editing", "photo editing app*",
             "photoshop", "lightroom", "gimp", "edit a photo", "edit my photo"],
     "answers": ["Adobe Lightroom is the favorite for touching up lots of photos (exposure, color, cropping) and "
                 "Photoshop for heavier edits like removing objects, both by subscription. The free options are "
                 "very good too: Snapseed on phones, GIMP or Photopea for Photoshop-style work on a computer, and "
                 "Canva for quick social media graphics. Apple Photos and Google Photos also have solid built-in "
                 "editors."]},
    {"id": "technology.software.video_editing",
     "any": ["video editing", "video editor*", "edit videos", "edit my videos", "editing videos", "edit a video",
             "edit my video", "imovie", "premiere pro", "davinci resolve", "davinci", "capcut", "final cut",
             "editing software", "editing app*", "edit video"],
     "not": ["photo", "photos", "picture", "pictures"],
     "answers": ["For beginners, CapCut (free on phones and computers) and iMovie (free on Mac and iPhone) are the "
                 "easiest, and Clipchamp comes built into Windows. DaVinci Resolve is free and professional-grade "
                 "if you want room to grow, while Adobe Premiere Pro and Final Cut Pro are the paid industry "
                 "standards."]},
    {"id": "technology.software.messaging_apps",
     "any": ["messaging app*", "chat app*", "messenger app*", "texting app*", "message app*", "messaging service*",
             "whatsapp or", "or whatsapp", "telegram"],
     "not": ["dating"],
     "answers": ["WhatsApp is the most widely used worldwide, with free messages, calls and video over Wi-Fi or "
                 "data. Signal is the most private (end-to-end encrypted by default and collects almost no "
                 "data), Telegram is good for big groups and channels, and iMessage works automatically between "
                 "Apple devices. The best one is usually whichever your friends and family already use."]},
    {"id": "technology.software.video_call_apps",
     "any": VIDEO_CALL,
     "also": [["app", "apps", "software", "platform", "platforms", "service", "services", "tool", "tools",
               "program", "programs", "best", "popular", "options", "recommend*", "which", "free", "alternative*",
               "suggest*", "should i use", "good"]],
     "not": CALL_PROBLEMS + CALL_SECURITY + CAMERA_ZOOM + ["tips", "etiquette", "look", "lighting", "background",
                                                          "interview", "interviews"],
     "answers": ["Zoom is the most popular for meetings (free calls of up to 40 minutes with as many as 100 "
                 "people), Microsoft Teams is the standard at many workplaces, and Google Meet runs right in the "
                 "browser with a Google account. For friends and family, FaceTime on Apple devices and WhatsApp "
                 "are the easiest. For a group, go with whatever most people already have installed."]},
    {"id": "technology.software.video_call_tips",
     "any": VIDEO_CALL,
     "also": [["tips", "look", "appear", "professional", "etiquette", "lighting", "background", "presentable",
               "advice", "prepare", "best practices", "nervous", "good impression", "look good", "look better",
               "camera angle", "what should i wear"]],
     "not": CALL_PROBLEMS + CALL_SECURITY + CAMERA_ZOOM,
     "answers": ["Put the camera at eye level (a stack of books under a laptop works), sit facing a window or lamp "
                 "so your face is well lit, and wear headphones with a mic to avoid echo. Join a couple of "
                 "minutes early to test sound and video, mute when you're not talking, and look at the camera "
                 "rather than the screen when you speak so it feels like eye contact."]},
    {"id": "technology.software.screen_share",
     "any": ["share my screen", "share the screen", "screen share", "screen sharing", "sharing my screen",
             "present my screen", "share a screen", "share screen", "sharing the screen"],
     "not": ["screen time"],
     "answers": ["Click the Share Screen button in the meeting toolbar (it's called Share in Teams and Present now "
                 "in Google Meet), then pick the whole screen or just one window. Sharing a single window is "
                 "safer, since notifications and other tabs stay private. Tick \"share sound\" if you're playing "
                 "a video, and press the same button again to stop."]},
    {"id": "technology.software.record_call",
     "any": ["record a video call", "record a zoom", "record my zoom", "record the zoom", "record the meeting",
             "record a meeting", "record meetings", "record my meeting", "recording a meeting", "record calls",
             "record a call", "record the call", "record video calls", "record my calls", "recording calls",
             "recording video calls", "record facetime", "record a facetime", "record a teams",
             "record zoom", "record teams", "recording zoom", "recording the meeting", "record online meetings"],
     "answers": ["In Zoom, Teams and Google Meet, the host (or anyone they allow) clicks Record in the toolbar or the "
                 "More menu, and everyone sees a notice that recording has started; cloud recording usually needs "
                 "a paid or work plan, while Zoom's free plan saves to your computer. FaceTime and WhatsApp have no "
                 "record button, so use your device's screen recorder, and always ask everyone first, since "
                 "recording without consent is illegal in some places."]},
    {"id": "technology.software.call_background",
     "any": ["virtual background*", "blur my background", "blur the background", "background blur",
             "change my background", "zoom background*", "teams background*", "background on zoom",
             "background on teams", "messy background", "hide my background", "my background", "background effect*",
             "blurred background", "blur background"],
     "also": [VIDEO_CALL + ["call", "calls", "meeting", "meetings", "webcam", "camera", "video"]],
     "not": ["wallpaper", "lock screen", "home screen", "check", "criminal", "job", "photo", "photos", "picture"],
     "answers": ["Zoom, Teams and Google Meet all have it built in: look for Background effects in Teams and Meet, or "
                 "Backgrounds & effects under the arrow next to Stop Video in Zoom, where you can blur what's "
                 "behind you or pick an image. Blur looks the most natural, and a plain wall behind you with light "
                 "facing you makes any background look better."]},
    {"id": "technology.software.zoom_vs_teams",
     "any": ["zoom or", "or zoom", "zoom vs", "zoom versus", "microsoft teams or", "or microsoft teams", "teams vs",
             "zoom and microsoft teams", "zoom and teams", "teams and zoom", "between zoom and", "google meet or",
             "or google meet", "teams or slack", "slack or teams", "slack vs"],
     "also": [["zoom", "microsoft teams", "teams", "google meet", "slack", "meeting", "meetings", "call", "calls",
               "video", "remote", "work", "company", "team", "office", "colleagues"]],
     "not": CAMERA_ZOOM + ["sports", "soccer", "football", "basketball", "baseball", "hockey", "league",
                          "play", "players", "coach*", "fans"],
     "answers": ["Zoom is easier for meeting people outside your organization and has the smoothest video and "
                 "big-meeting features, while Microsoft Teams wins if you already use Microsoft 365, since chat, "
                 "files and Office documents live in one place. Google Meet is simplest for teams on Gmail and "
                 "Google Workspace. For a team that works together every day, Teams (or Slack plus Zoom) usually "
                 "fits better; for occasional client calls, Zoom."]},
    {"id": "technology.software.remote_work_tools",
     "any": ["working from home", "work from home", "remote work", "working remotely", "remote job",
             "remote jobs", "home office", "work remotely", "wfh"],
     "also": [["software", "apps", "app", "tools", "programs", "tech", "technology", "need to install",
               "online tools"]],
     "not": ["laptop", "desk", "chair", "monitor", "setup", "set up", "furniture", "lighting", "find", "finding",
             "get a", "jobs for", "job search", "apply", "hiring"],
     "answers": ["Most remote jobs run on a short list: a video call app (Zoom, Teams or Google Meet), a chat tool "
                 "(Slack or Teams), Microsoft 365 or Google Workspace for documents, and cloud storage such as "
                 "OneDrive or Google Drive. Add a password manager and, if your employer requires it, their VPN; "
                 "your company will usually tell you exactly which ones it uses and set up the accounts."]},
]
