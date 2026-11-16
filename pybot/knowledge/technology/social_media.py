"""Social media: analytics, the main platforms, privacy settings, growing an audience, spending
less time scrolling, cyberbullying, influencers and hashtags. Children's screen time belongs to
Family, so those entries skip messages about kids."""

SOCIAL = ["social media", "facebook", "instagram", "tiktok", "twitter", "snapchat", "linkedin", "pinterest",
          "youtube", "threads", "reddit", "social network*", "socials"]
KIDS = ["kid", "kids", "kid's", "child", "children", "child's", "toddler*", "son", "daughter", "teen", "teens",
        "teenager*", "baby", "year old", "students"]

ENTRIES = [
    {"id": "technology.social.analytics",
     "any": ["social media analytics", "analytics", "instagram insights", "metrics"],
     "also": [SOCIAL + ["analytics", "social", "followers", "engagement", "posts", "campaign*", "marketing",
                        "audience", "content"]],
     "not": ["career", "job", "jobs", "degree", "course", "courses", "salary", "sports", "fitness"],
     "answers": ["Social media analytics means collecting and reading the numbers behind your accounts, such as "
                 "reach, impressions, engagement (likes, comments, shares and saves), follower growth and link "
                 "clicks, to learn what your audience responds to and when they're online. Free built-in tools "
                 "like Instagram Insights, TikTok Analytics and Meta Business Suite cover the basics, and tools "
                 "such as Hootsuite or Sprout Social combine several platforms in one place."]},
    {"id": "technology.social.platforms",
     "any": ["social media platform*", "social media site*", "social media app*", "social network*",
             "social media", "social apps", "social platform*"],
     "also": [["popular", "best", "most used", "biggest", "which", "what are", "options", "common", "join",
               "should i use", "start with", "new", "types", "kinds", "different", "main", "most popular"]],
     "not": KIDS + ["privacy", "private", "safe", "safety", "secure", "security", "analytics", "addict*",
                    "detox", "break from", "too much time", "followers", "grow", "marketing", "career", "job",
                    "jobs", "news", "harass*", "bully*"],
     "answers": ["The biggest are YouTube and Facebook (each with well over 2 billion users), Instagram, WhatsApp "
                 "and TikTok, followed by Snapchat, X (formerly Twitter), Pinterest, Reddit and LinkedIn. Each has "
                 "its own style: Instagram and TikTok for photos and short videos, LinkedIn for careers, Reddit "
                 "for discussion communities, and Pinterest for ideas and inspiration."]},
    {"id": "technology.social.privacy",
     "any": ["privacy", "private", "personal information", "personal info", "safe", "safety", "secure", "security",
             "protect myself", "protect my", "stalk*", "who can see", "strangers"],
     "also": [SOCIAL + ["profile", "profiles", "posts", "posting"]],
     "not": KIDS + ["marketing", "analytics", "followers"],
     "answers": ["Set your accounts to private or friends-only, then go through each app's privacy settings: who "
                 "can see your posts, tag you and find you by phone number or email, and turn off location on "
                 "posts. Think twice before sharing your address, birthday, travel plans or kids' school, use a "
                 "strong unique password with two-factor authentication, and remove old apps connected to your "
                 "account."]},
    {"id": "technology.social.grow_audience",
     "any": ["followers", "grow my account", "grow my instagram", "grow my tiktok", "grow my channel",
             "grow my page", "grow my following", "build a following", "build an audience", "grow an audience",
             "more views", "more likes", "go viral", "subscribers", "engagement", "get noticed", "more followers",
             "grow on"],
     "also": [SOCIAL + ["channel", "account", "page", "posts", "content", "online", "influencer", "creator"]],
     "not": KIDS + ["privacy", "private", "safe", "safety"],
     "answers": ["Post consistently, three to five times a week, around one clear niche, and put most of your "
                 "effort into short vertical video, which every platform pushes hardest. Hook viewers in the first "
                 "two seconds, reply to comments, use a few specific hashtags rather than many generic ones, and "
                 "check your analytics to repeat what worked. Collaborating with similar creators is one of the "
                 "fastest ways to reach new people."]},
    {"id": "technology.social.less_scrolling",
     "any": ["digital detox", "too much time on my phone", "addicted to my phone", "phone addiction",
             "social media addiction", "addicted to social media", "stop scrolling", "doomscroll*",
             "too much time on social media", "spending too much time on", "cut down on social media",
             "less time on my phone", "less time on social media", "use my phone less", "screen time",
             "break from social media", "quit social media", "time on my phone", "always on my phone",
             "glued to my phone", "spend less time on", "endless scrolling", "mindless scrolling"],
     "not": KIDS + ["sleep", "bed", "bedtime", "eyes", "eye strain"],
     "answers": ["Start by turning on your phone's own tracker (Screen Time on iPhone, Digital Wellbeing on "
                 "Android) to see where the hours go, then set daily limits for the worst apps. Turn off all "
                 "non-essential notifications, move social apps off the home screen, and charge the phone outside "
                 "the bedroom with a real alarm clock. Replacing scrolling with a specific habit, like a book or a "
                 "walk, works better than willpower alone."]},
    {"id": "technology.social.cyberbullying",
     "any": ["cyberbully*", "cyber bully*", "bullied online", "online bully*", "online bullying",
             "online harassment", "harassed online", "harassing me online", "trolls", "trolling", "mean comments",
             "hate comments", "nasty comments"],
     "answers": ["Don't reply or retaliate, since a reaction is what bullies want. Screenshot the messages as "
                 "evidence, then block the person and report the posts or account to the platform, which can "
                 "remove them. If it's a child, involve the school as well, and go to the police if there are "
                 "threats or explicit images. Most of all, tell someone you trust so you're not dealing with it "
                 "alone."]},
    {"id": "technology.social.influencer",
     "any": ["influencer", "influencers", "content creator", "content creators"],
     "also": [["what is", "what does", "what do", "mean", "how do", "how does", "make money", "earn", "paid",
               "become", "becoming", "start"]],
     "answers": ["An influencer is someone with a large, engaged following on social media, like YouTube, "
                 "Instagram or TikTok, whose recommendations sway what their audience buys or tries. Most earn "
                 "money from brand sponsorships, affiliate links, platform ad revenue and their own products, and "
                 "they usually start by posting consistently in one niche, such as fitness, cooking or gaming, "
                 "until brands come to them."]},
    {"id": "technology.social.hashtags",
     "any": ["hashtag", "hashtags"],
     "answers": ["A hashtag is a word or phrase after a # sign, like #travel or #bookclub, that groups posts on "
                 "the same topic so people can find them. On Instagram and TikTok, three to five specific hashtags "
                 "that match your post (#sourdoughbaking rather than #food) work better than a long list of "
                 "generic ones."]},
]
