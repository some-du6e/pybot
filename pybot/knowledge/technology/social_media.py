"""Social media: analytics, the main platforms, privacy settings, growing an audience, spending
less time scrolling, cyberbullying, influencers and hashtags. Children's screen time belongs to
Family, so those entries skip messages about kids."""

SOCIAL = ["social media", "facebook", "instagram", "tiktok", "twitter", "snapchat", "linkedin", "pinterest",
          "youtube", "threads", "reddit", "social network*", "socials"]
KIDS = ["kid", "kids", "kid's", "child", "children", "child's", "toddler*", "son", "daughter", "teen", "teens",
        "teenager*", "baby", "year old", "students"]

_GET_STARTED = (
    ("tiktok", "Start by watching for a few days: TikTok's For You feed learns what you like from what you watch "
               "and skip, so follow a few creators in your interests. When you post, keep videos short (15 to 60 "
               "seconds), hook people in the first two seconds, use trending sounds and three to five specific "
               "hashtags, and check Settings > Privacy to choose who can see and comment on your videos."),
    ("", "Set up your profile with a clear photo and a short bio, then follow friends and a handful of accounts "
         "in your interests so your feed and Explore page fill with things you like. Post a few photos or a short "
         "video to start, use three to five specific hashtags, and decide in Settings > Privacy whether your "
         "account is public or private. Stories, which vanish after 24 hours, are a low-pressure way to share "
         "everyday moments."),
)


def get_started_answer(turn, ctx):
    for name, text in _GET_STARTED:
        if not name or turn.has(name):
            return text
    return _GET_STARTED[-1][1]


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
    {"id": "technology.social.pros_cons",
     "any": ["benefits of social media", "advantages of social media", "pros and cons", "good for", "bad for",
             "good things about", "positive effects", "negative effects", "effects of social media",
             "impact of social media", "affect*", "healthy", "unhealthy", "mental health", "good or bad",
             "benefits", "advantages", "disadvantages", "downsides", "harmful", "toxic"],
     "also": [["social media", "facebook", "instagram", "tiktok", "twitter", "snapchat", "social network*",
               "socials", "social apps"]],
     "not": KIDS + ["privacy", "private", "analytics", "followers", "business", "marketing", "post", "posting",
                    "algorithm*", "career", "job", "jobs", "marketplace"],
     "answers": ["Social media is great for keeping up with faraway friends and family, finding communities around "
                 "your interests, and discovering news, ideas and job openings. The downsides come with heavy use: "
                 "comparing yourself with other people's highlight reels, scrolling that eats into sleep and time "
                 "with people, and misinformation. Curating who you follow and setting daily time limits keeps "
                 "most of the good with less of the bad."]},
    {"id": "technology.social.delete_account",
     "any": ["delete my account", "delete my facebook", "delete my instagram", "delete my tiktok",
             "delete my twitter", "delete facebook", "delete instagram", "deactivate my", "deactivate facebook",
             "deactivate instagram", "close my account", "remove my account", "delete my snapchat",
             "delete social media", "quit facebook", "leave facebook", "deleting my account", "delete my profile",
             "deactivating my"],
     "also": [SOCIAL + ["account", "profile"]],
     "not": ["bank", "email account", "gmail", "netflix", "amazon", "subscription"],
     "answers": ["It's in each app's settings: on Facebook and Instagram go to Settings > Accounts Center > Personal "
                 "details > Account ownership and control, on TikTok to Settings > Account > Deactivate or delete "
                 "account, and on X to Settings > Your account > Deactivate. Download your photos and data from the "
                 "same menu first; deactivating just hides your profile until you log back in, while deletion "
                 "becomes final after about 30 days."]},
    {"id": "technology.social.when_to_post",
     "any": ["best time to post", "when should i post", "when to post", "what time to post", "how often should i post",
             "how often to post", "posting schedule", "best day to post", "best times to post", "times to post"],
     "answers": ["Weekday mornings around 8 to 11 a.m. and evenings around 6 to 9 p.m. in your audience's time zone "
                 "are good starting points on most platforms, and LinkedIn does best on weekday mornings. Your own "
                 "analytics (Instagram Insights, TikTok Analytics) show when your followers are actually online, "
                 "so test a few slots for two weeks and stick with what works; posting consistently matters more "
                 "than the exact hour."]},
    {"id": "technology.social.for_business",
     "any": ["social media for my business", "social media for business", "social media for a business",
             "social media for my small business", "promote my business", "market my business",
             "marketing my business", "grow my business online", "social media marketing", "promote my small business",
             "promoting my business", "social media strategy", "instagram for my business",
             "facebook for my business", "tiktok for my business", "business on social media",
             "business on instagram", "promote my shop", "promote my bakery", "promote my store"],
     "not": ["career", "job", "jobs", "degree", "course", "salary"],
     "answers": ["Pick one or two platforms where your customers already are (Instagram and Facebook for local "
                 "shops, LinkedIn for business clients, TikTok for younger buyers), set up a free business profile, "
                 "and post consistently: behind-the-scenes clips, customer stories and short how-to videos beat "
                 "sales pitches. Reply to comments and messages quickly, and keep your hours and contact details "
                 "current, including on your Google Business Profile."]},
    {"id": "technology.social.get_started",
     "any": ["new to instagram", "new to tiktok", "new to facebook", "new to twitter", "start using instagram",
             "start using tiktok", "get started on instagram", "get started with instagram", "get started on tiktok",
             "get started with tiktok", "how to use instagram", "how do i use instagram", "how to use tiktok",
             "how do i use tiktok", "how does instagram work", "how does tiktok work", "just joined instagram",
             "just joined tiktok", "beginner on instagram", "beginner on tiktok", "just made an instagram",
             "just made a tiktok", "just created an instagram", "joined instagram", "joined tiktok",
             "first time on instagram", "first time on tiktok", "start an instagram", "start a tiktok"],
     "not": KIDS + ["business", "followers", "privacy"],
     "answers": [get_started_answer]},
]
