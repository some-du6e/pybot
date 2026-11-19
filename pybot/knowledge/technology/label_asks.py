"""Everyday asks on Technology labels that had no entry (task #860): what a LAN is, FTP, how an
email travels, sponsored review videos, writing a product review, "verified purchase", editing
Reels and TikToks, making videos without showing your face, gear for work calls, telling someone
they're unmuted, talking over people on calls, muting shopping-app notifications and app-only
deals. App store reviews live in owner_asks.py, other video-call etiquette in video_calls.py."""

from .software import VIDEO_CALL
from .video_calls import REMOTE

ENTRIES = [
    {"id": "technology.labels.lan",
     "any": ["lan", "lans", "local area network*"],
     "also": [["what", "mean", "means", "meaning", "difference", "different", "explain", "vs", "versus",
               "stand for", "stands for", "same thing", "same as", "the same", "compare*", "how is", "how does"]],
     "not": ["lan cable*", "lan port*", "lan party", "lan parties"],
     "answers": ["A LAN (local area network) is the private network inside a home, office or school: your router "
                 "links the laptops, phones, printer and TV so they can talk to each other directly. The internet "
                 "is the huge public network of networks outside it, and your router connects your LAN to it "
                 "through your provider, which is why you can still print or share files when the internet is "
                 "down."],
     "ask": ""},
    {"id": "technology.labels.ftp",
     "any": ["ftp", "sftp", "ftps", "file transfer protocol"],
     # FTP is also a cyclist's functional threshold power.
     "not": ["cycling", "cyclist*", "bike", "bikes", "watts", "threshold", "zwift", "peloton", "power zone*",
             "training zone*"],
     "answers": ["FTP (File Transfer Protocol) is one of the oldest ways to move files between a computer and a "
                 "server, and web developers and some businesses still use it, mostly as SFTP or FTPS, since plain "
                 "FTP sends passwords unencrypted. FileZilla and WinSCP are the free apps most people use. For "
                 "everyday sharing, a Google Drive, Dropbox or WeTransfer link is far easier."],
     "ask": ""},
    {"id": "technology.labels.email_route",
     "any": ["how does email work", "how do emails work", "how does an email get", "how do emails get",
             "how does email get", "how email works", "how emails work", "smtp", "imap", "pop3",
             "email travel*", "emails travel*", "email get delivered", "emails get delivered", "email actually get",
             "emails actually get", "email actually work", "how is email sent", "how are emails sent",
             "how does sending an email work", "how does an email reach", "how do emails reach",
             "how does an email travel", "where do emails go"],
     "answers": ["When you hit send, your email app hands the message to your provider's outgoing server using a "
                 "protocol called SMTP. That server looks up the recipient's domain, the part after the @, in DNS "
                 "to find their mail server and passes the message across the internet, usually within seconds. "
                 "Their provider stores it, and their app fetches it with IMAP, which keeps it in sync on every "
                 "device."],
     "ask": ""},
    {"id": "technology.labels.sponsored_reviews",
     "any": ["sponsored", "paid to review", "paid reviews", "paid review", "paid by the brand*", "paid by brand*",
             "paid by the company", "paid by companies", "review videos", "review video", "youtube review*",
             "youtuber review*", "youtubers review*", "influencer review*", "tech reviewer*",
             "reviewers on youtube", "free products", "free product", "sent free", "affiliate link*"],
     "also": [["review", "reviews", "reviewer", "reviewers", "reviewing", "trust", "trustworthy", "honest",
               "biased", "bias", "reliable", "believe", "legit"]],
     "not": ["get sponsored", "getting sponsored", "sponsor me", "sponsorship*", "become", "make money", "earn",
             "monetiz*", "my channel", "my videos", "athlete*", "sponsored post*", "boost*", "app", "apps"],
     "answers": ["Many are honest, but check the disclosure: in the US, creators must say when a video is "
                 "sponsored or the product was free, usually up front or in the description. Trust reviewers who "
                 "point out flaws, compare rivals and revisit products months later, and cross-check with outlets "
                 "that buy their own test units, like RTINGS or Consumer Reports. Be wary of videos packed with "
                 "discount codes and affiliate links that never mention a downside."],
     "ask": ""},
    {"id": "technology.labels.write_review",
     "any": ["write a review", "writing a review", "leave a review", "leaving a review", "write reviews",
             "writing reviews", "post a review", "posting a review", "write an honest review", "helpful review",
             "useful review", "write a product review", "review that helps", "review that actually helps",
             "reviews that help"],
     "also": [["how", "tips", "what should", "what to", "should i", "include", "say", "mention", "write", "make"]],
     "not": ["app", "apps", "restaurant*", "book", "books", "movie*", "film", "films", "employee*",
             "performance review*", "annual review*", "yelp", "google maps", "hotel*", "airbnb", "doctor*",
             "teacher*", "paper", "essay*", "literature review*", "peer review*", "business", "customers",
             "manager", "boss", "coworker*", "self review", "game", "games", "podcast*"],
     "answers": ["Say how you used it and for how long, then be specific: what worked, what failed and when (\"the "
                 "handle cracked after five weeks of daily use\"), plus anything the listing left out, like noise, "
                 "size or setup. Add a photo of the problem, give an honest star rating, and update the review if "
                 "the seller fixes or replaces it, since that helps the next buyer too."],
     "ask": ""},
    {"id": "technology.labels.verified_purchase",
     "any": ["verified purchase", "verified purchases", "verified purchaser*", "verified buyer*",
             "verified review*"],
     "answers": ["It means the store confirmed the reviewer actually bought the item through that site, usually at "
                 "a normal price, rather than just posting a review. On Amazon, the Verified Purchase badge makes a "
                 "review more trustworthy, but it isn't proof: some sellers refund buyers in exchange for five-star "
                 "reviews, so still read the detailed and the critical ones."],
     "ask": ""},
    {"id": "technology.labels.short_video_editor",
     "any": ["edit reels", "editing reels", "edit my reels", "edit instagram reels", "edit a reel", "edit my reel",
             "reels editing", "reel editing", "reels editor", "reel editor", "edit tiktoks", "edit my tiktoks",
             "edit tiktok videos", "edit a tiktok", "editing tiktoks", "editing tiktok videos", "tiktok editing",
             "edit youtube shorts", "edit my shorts", "editing shorts", "edit short videos",
             "editing short videos", "edit my short videos"],
     "not": ["photo", "photos", "picture", "pictures"],
     "answers": ["CapCut is the favorite free editor for Reels, TikToks and Shorts, with templates, auto captions and "
                 "trending effects, and InShot and VN are simple free alternatives. Instagram's and TikTok's own "
                 "editors handle quick trims, text and music right in the app, and iMovie covers basic cuts on an "
                 "iPhone. Export vertical 9:16 at 1080p so it looks sharp."],
     "ask": ""},
    {"id": "technology.labels.faceless_content",
     "any": ["faceless", "without showing my face", "without showing your face", "not show my face",
             "not showing my face", "not want to show my face", "show my face", "showing my face",
             "without my face", "camera shy", "shy on camera", "nervous on camera", "nervous about being on camera",
             "nervous about showing", "hate being on camera", "afraid of being on camera", "scared to be on camera",
             "scared of being on camera", "do not want to be on camera", "not comfortable on camera",
             "uncomfortable on camera", "uncomfortable being on camera"],
     "also": [["content", "channel", "youtube", "tiktok", "instagram", "videos", "video", "creator", "creators",
               "post", "posting", "vlog", "vlogs", "reels", "followers", "audience", "subscribers"]],
     "not": ["interview*", "meeting*", "zoom", "teams", "class", "classes", "call", "calls", "work",
             "mannequin*", "doll", "dolls", "dating", "profile picture"],
     "answers": ["Absolutely: plenty of successful channels never show a face. Try voiceover with screen recordings, "
                 "hands-only shots for cooking, crafts or unboxings, animation, slideshows, or pets and scenery, and "
                 "add captions so videos work on mute. Many creators start this way and get comfortable on camera "
                 "later; clear audio and a strong first few seconds matter far more than your face."],
     "ask": ""},
    {"id": "technology.labels.call_gear",
     "any": ["look and sound better", "look better", "sound better", "look more professional",
             "sound more professional", "look professional", "sound professional", "home office setup",
             "video call setup", "zoom setup", "meeting setup", "equipment", "gear"],
     "also": [VIDEO_CALL + ["call", "calls", "meeting", "meetings", "webinar*", "conference call*"],
              ["equipment", "gear", "buy", "get", "invest", "upgrade", "setup", "set up", "need", "recommend",
               "should i"]],
     "not": ["echo*", "freez*", "frozen", "lag", "lags", "lagging", "laggy", "drop", "drops", "dropping",
             "not working", "keeps", "robotic", "cutting out", "can not hear", "cannot hear", "outfit*", "wear",
             "wearing", "clothes", "makeup", "hair"],
     "answers": ["The biggest upgrades, in order: a headset or a USB mic like the Rode NT-USB Mini or Shure MV7, "
                 "since clear sound matters more than video; light in front of you, such as a ring light or a lamp "
                 "behind the screen; and a 1080p webcam like the Logitech C920 at eye level instead of the laptop's "
                 "built-in one. Plug into ethernet if your Wi-Fi drops, and keep the background plain and tidy."],
     "ask": ""},
    {"id": "technology.labels.tell_unmuted",
     "any": ["unmuted", "not muted", "forgot to mute", "forgets to mute", "forget to mute", "forgetting to mute",
             "never mutes", "does not mute", "left their mic on", "left his mic on", "left her mic on",
             "leaves their mic on", "leaves his mic on", "leaves her mic on", "hot mic"],
     "also": [["coworker*", "colleague*", "someone", "somebody", "person", "people", "boss", "client*",
               "classmate*", "teammate*", "they", "them", "he", "she", "tell", "politely", "polite", "say"]],
     "not": ["i am unmuted", "i was unmuted", "how do i unmute", "how do i mute", "my mic", "myself",
             "i forgot to mute", "i forget to mute", "i keep forgetting"],
     "answers": ["Keep it light and private: a quick chat message like \"Hey, I think you might be unmuted\" is the "
                 "kindest, and most people are grateful rather than embarrassed. If you're the host, you can mute "
                 "them yourself in Zoom, Teams or Meet. If it keeps happening, ask everyone at the start to stay "
                 "muted unless they're speaking, so no one feels singled out."],
     "ask": ""},
    {"id": "technology.labels.talking_over_people",
     "any": ["talking over people", "talk over people", "talking over others", "talk over others",
             "talking over everyone", "talk over everyone", "talking over my coworkers", "talk over my coworkers",
             "talking over colleagues", "talk over colleagues", "talking over my colleagues",
             "interrupting people", "interrupt people", "interrupting others", "interrupt others",
             "accidentally interrupt", "accidentally interrupting", "cut people off", "cutting people off",
             "keep interrupting"],
     "also": [REMOTE],
     "not": ["podcast*", "radio"],
     "answers": ["The small lag on calls makes it easy to collide, so give it a beat: wait a second after someone "
                 "finishes before you speak, use the raise-hand button or the chat in a big meeting, and stay muted "
                 "until you're ready to talk. If you do clash, a quick \"Sorry, go ahead\" and letting them finish "
                 "is all it takes; it happens to everyone."],
     "ask": ""},
    {"id": "technology.labels.shopping_app_alerts",
     "any": ["notifications", "notification", "push alerts", "alerts", "spamming me", "spam me", "spams me",
             "pinging me"],
     "also": [["shopping app*", "store app*", "retail app*", "amazon", "temu", "shein", "target app", "walmart app",
               "shopping"],
              ["turn off", "turn them off", "turn it off", "stop", "disable", "mute", "silence", "get rid",
               "too many", "keep sending", "spamming", "spam", "annoying", "constant"]],
     "answers": ["On an iPhone, go to Settings > Notifications, tap the app and switch off Allow Notifications; on "
                 "Android, press and hold one of its notifications and tap Turn off, or go to Settings > Apps > the "
                 "app > Notifications. Most shopping apps also let you keep order and delivery updates while "
                 "muting deals and reminders in their own settings, under Notifications or Communication "
                 "preferences."],
     "ask": ""},
    {"id": "technology.labels.app_deals",
     "any": ["app only", "app exclusive", "app exclusives", "app deals", "app discount*", "app prices", "app price",
             "cheaper on the app", "cheaper in the app", "cheaper on the website", "cheaper than the app",
             "deals on the app", "deals in the app", "better deals than the website", "better prices on the app",
             "cheaper than the website", "app or the website", "app or website", "app vs website",
             "app versus website", "apps or websites", "apps vs websites"],
     "also": [["deal", "deals", "price", "prices", "cheaper", "discount*", "coupon*", "save", "savings", "sale",
               "sales"]],
     "answers": ["Sometimes: many stores give app users extra coupons, early access to sales, a first-order discount "
                 "or bigger loyalty rewards, and some save their lowest prices for the app. The listed price of the "
                 "same item is usually identical, though, so check both before you buy, and switch off the deal "
                 "notifications if they tempt you to spend more."],
     "ask": ""},
]
