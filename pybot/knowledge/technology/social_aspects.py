"""Social media asks beyond the primers in social_media.py: how often to post, how long videos should
be, getting views, paid ads, engagement rates and which metrics matter for creators and small shops;
comparing yourself with others, opening apps on autopilot, and taking a break."""

from .social_media import KIDS, SOCIAL

VIDEO = ["youtube", "youtube channel", "my channel", "channel", "tiktok", "tiktoks", "reels", "reel", "shorts",
         "video", "videos", "vlog", "vlogs"]
FEED = SOCIAL + ["scroll", "scrolling", "feed", "feeds", "influencers", "posts"]

ENTRIES = [
    {"id": "technology.social_aspects.posting_frequency",
     "any": ["how often", "how many times", "how frequently", "posting frequency", "post every day", "post daily",
             "post more often", "how many posts", "how many videos", "upload schedule", "how often to upload",
             "upload more", "post more", "posting more"],
     "also": [["post", "posts", "posting", "upload", "uploads", "uploading", "videos", "reels", "content"],
              SOCIAL + ["channel", "account", "page", "followers", "reels", "shorts"]],
     "not": ["check", "checking", "delete", "change my password", "kid", "kids", "teen"],
     "answers": ["On TikTok and Instagram Reels, aim for three to five posts a week, or daily if you can keep the "
                 "quality up; on YouTube, one solid video a week beats several rushed ones. Consistency matters "
                 "more than volume, so pick a schedule you can keep for months, post when your followers are "
                 "online (your analytics show this), and hook viewers in the first two seconds."],
     "ask": "What kind of content do you post?"},
    {"id": "technology.social_aspects.video_length",
     "any": ["how long should my video", "how long should my videos", "how long should a youtube video",
             "how long should youtube videos", "how long should videos be", "how long should my youtube",
             "how long should my tiktok", "how long should my tiktoks", "how long should my reels",
             "how long should a video be", "best length", "ideal length", "video length", "right length",
             "how many minutes long", "too long for youtube", "too long for tiktok"],
     "also": [VIDEO],
     "answers": ["Make it as long as the content needs and cut every slow bit. On YouTube, 8 to 15 minutes works "
                 "well for tutorials and vlogs (and from 8 minutes you can add mid-roll ads), while TikTok, Reels "
                 "and Shorts do best at about 15 to 60 seconds. YouTube Studio's retention graph shows where "
                 "viewers drop off, so trim there."],
     "ask": ""},
    {"id": "technology.social_aspects.get_views",
     "any": ["views", "viewers", "nobody watches", "no one watches", "barely anyone", "nobody sees", "no one sees",
             "get found", "get discovered", "more people to see", "more people to find", "reach more people",
             "nobody is watching", "no one is watching"],
     "also": [VIDEO],
     "not": ["how often", "how many times", "how long should", "views on", "point of view", "views about",
             "political", "opinion*", "watch history", "viewing history", "ads", "money", "paid", "pay",
             "monetiz*", "kid", "kids", "teen"],
     "answers": ["Most small channels grow through search and thumbnails: put the words people would type, like "
                 "\"easy sourdough for beginners\", in the title, use a bright, readable thumbnail with a face or the "
                 "finished result, and hook viewers in the first ten seconds. Post on a steady schedule, cut short "
                 "clips for Shorts, Reels or TikTok that point to the full videos, and make more of whatever keeps "
                 "people watching longest."],
     "ask": "What are your videos about?"},
    {"id": "technology.social_aspects.paid_ads",
     "any": ["ads", "advertising", "advertise", "advert", "adverts", "boost a post", "boost my post", "boost posts",
             "boosting posts", "boosted post", "boosted posts", "boost button", "promote a post", "promoted post", "promoted posts", "sponsored post", "sponsored posts", "paid ads",
             "pay for ads", "ad budget"],
     "also": [SOCIAL + ["meta"],
              ["worth", "should i", "how much", "budget", "small business", "my business", "my shop", "my store",
               "my bakery", "my brand", "my company", "work", "effective", "spend", "start"]],
     "not": ["block", "blocker", "blocking", "get rid", "stop seeing", "too many ads", "remove ads", "ad free",
             "why do i see", "annoying", "turn off", "hide ads", "skip ads", "kid", "kids", "earn", "earns", "earning", "make money",
             "youtuber", "youtubers", "creator fund", "monetiz*", "ad revenue"],
     "answers": ["They can be, if you start small: boost a post that's already doing well, or run an ad at $5 to "
                 "$10 a day for a week aimed at people near your shop, and judge it by clicks, messages and sales "
                 "rather than likes. If a test brings in more than it costs, keep it going; if not, put the money "
                 "into better photos and regular posting instead."],
     "ask": "What does your business sell?"},
    {"id": "technology.social_aspects.engagement_rate",
     "any": ["engagement rate", "engagement rates", "good engagement", "engagement is low", "low engagement",
             "engagement dropped", "engagement has dropped", "engagement is down", "engagement went down"],
     "weight": 0.15,
     "answers": ["Engagement rate is likes, comments, shares and saves divided by followers (or by reach), times "
                 "100. On Instagram about 1 to 3% is typical and over 3% is good, while TikTok runs higher, often "
                 "4 to 8%, and small accounts usually beat big ones. Comments, shares and saves count most, so ask "
                 "a question in your captions and reply to every comment."],
     "ask": ""},
    {"id": "technology.social_aspects.which_metrics",
     "any": ["metrics", "numbers", "stats", "statistics", "insights", "analytics", "kpi", "kpis"],
     "also": [SOCIAL + ["posts", "account", "page", "channel"],
              ["which metrics", "what metrics", "which numbers", "what numbers", "which stats", "what stats",
               "pay attention to", "focus on", "matter most", "most important", "should i track", "should i look at",
               "keep an eye on", "which ones matter", "worth tracking", "should i watch",
               "should i check", "what to look at", "what to track", "what should i look"]],
     "answers": ["Focus on reach (how many people saw a post), engagement rate, and saves and shares, which show "
                 "content people value, plus profile visits and website or link taps, which show real interest in "
                 "your business. Follower count and likes alone say little; compare each post with your own "
                 "average to see what to make more of."],
     "ask": ""},
    {"id": "technology.social_aspects.comparison",
     "any": ["comparing myself", "compare myself", "comparing my life", "compare my life", "comparison trap",
             "jealous", "envy", "envious", "feel like a failure", "feeling like a failure", "feel inadequate",
             "not good enough", "everyone else is", "everyone is doing better", "fomo", "fear of missing out",
             "feel left out", "feel worse about myself", "feel bad about myself", "feel insecure", "feeling insecure",
             "makes me insecure", "self esteem",
             "body image", "hate my body", "perfect lives", "perfect life"],
     "also": [FEED],
     "not": KIDS + ["partner", "boyfriend", "girlfriend", "husband", "wife", "ex", "price", "prices", "product"],
     "answers": ["Remember that feeds are everyone's highlight reel, picked and filtered, so you're comparing your "
                 "everyday life with their best moments. Unfollow or mute accounts that leave you feeling worse, "
                 "follow ones that teach or inspire you, and set a daily limit in your phone settings. Noticing "
                 "the feeling (\"I'm comparing again\") and closing the app right then helps more than you'd think."],
     "ask": ""},
    {"id": "technology.social_aspects.autopilot",
     "any": ["autopilot", "auto pilot", "without thinking", "without even thinking", "mindlessly", "mindless",
             "reflex", "reflexively", "out of habit", "habit of checking", "habit of opening", "habit of scrolling",
             "scrolling habit", "phone habit", "break the habit", "break this habit", "break that habit", "compulsively", "compulsive", "keep checking", "constantly checking", "keep opening", "keeps opening",
             "can not stop checking", "can not stop opening", "reach for my phone", "picking up my phone",
             "pick up my phone"],
     "also": [SOCIAL + ["phone", "apps", "app", "scrolling", "scroll", "feed"]],
     "not": KIDS + ["driving", "nail", "nails", "smoking", "vaping", "drinking", "eating", "snacking", "email",
                    "emails", "bank", "weather", "anxious", "anxiety", "panic", "by itself", "on its own", "crash", "crashes",
                    "crashing", "randomly"],
     "answers": ["Add a little friction: move the app off your home screen into a folder, log out after each use, "
                 "and set an app limit in Screen Time or Digital Wellbeing so a pause screen pops up. Turning off "
                 "its notifications and keeping the phone in another room during work and meals removes the cue, "
                 "and grayscale mode makes the feed far less tempting."],
     "ask": ""},
    {"id": "technology.social_aspects.take_break",
     "any": ["break from", "a break", "time off", "month off", "week off", "detox", "quit", "quitting", "delete the apps", "deleting the apps", "delete the app", "log off", "step away",
             "stepping away", "unplug"],
     "also": [SOCIAL],
     "not": KIDS + ["delete my account", "account", "smoking", "drinking", "job", "work"],
     "answers": ["Most people do feel better: studies that had people quit or cut social media to about 30 "
                 "minutes a day found less loneliness, anxiety and low mood within a few weeks, along with better "
                 "sleep. Delete the apps from your phone rather than relying on willpower, tell friends how to "
                 "reach you, and plan what you'll do with the spare time. Afterward, add back only what you missed."],
     "ask": ""},
]
