"""Internet and pop culture asks that used to get the ask-for-details reply or a loose fallback tip: where memes
come from, what going viral means, selfie tips, why people follow celebrities, how comedians write jokes,
whether influencer marketing works, how many people use Netflix, what age kids can join social media,
whether to quit Facebook and how to start a YouTube channel. How feeds rank posts, creator pay, cutting back
on scrolling and growing an audience are screen.py's, insider.py's and technology/social's."""

_KIDS = ["kid", "kids", "child", "children", "son", "daughter", "teen", "teens", "teenager", "teenagers", "tween",
         "tweens", "year old", "grandson", "granddaughter"]

ENTRIES = [
    {"id": "ent.culture.meme_origins",
     "any": ["meme", "memes"],
     "also": [["where do", "come from", "comes from", "origin", "origins", "history", "who invented", "who made",
               "first meme", "how did", "started", "begin", "began", "invented", "coined", "came up with",
               "come up with", "who started", "who created", "in the first place"]],
     "not": ["make a meme", "make memes", "meme generator*", "app", "apps", "stock*", "coin*", "crypto*"],
     "weight": 0.1,
     "answers": ["The word 'meme' was coined by biologist Richard Dawkins in his 1976 book The Selfish Gene, for an "
                 "idea that spreads from person to person. Internet memes grew from early viral jokes like the "
                 "Dancing Baby in 1996 and took off on 4chan, Reddit and Tumblr; today most start on TikTok, X or "
                 "Reddit and spread as people remix them."],
     "ask": ""},
    {"id": "ent.culture.going_viral",
     "any": ["go viral", "goes viral", "went viral", "going viral", "gone viral", "viral video*", "viral post*",
             "viral content", "viral"],
     "also": [["what does", "mean", "means", "meaning", "what is", "how do", "how does", "why do", "why does",
               "what makes", "how can i", "how to", "what is it"]],
     "not": ["virus", "viruses", "infection*", "sick", "illness", "viral load", "antiviral*", "fever", "flu", "cold",
             "doctor", "vaccine*"],
     "weight": 0.1,
     "answers": ["Going viral means a post or video spreads so fast, shared by so many people, that it reaches "
                 "millions within days, far beyond the creator's own followers. It usually happens when something "
                 "is funny, surprising, moving or easy to relate to and gets an early push from shares and the app's "
                 "algorithm, and most viral hits are hard to predict."],
     "ask": ""},
    {"id": "ent.culture.selfies",
     "any": ["selfie", "selfies"],
     "also": [["tips", "tip", "advice", "how do i", "how to", "how can i", "better", "good", "look good",
               "take", "taking", "best way", "angle*", "lighting"]],
     "not": ["selfie stick*", "stick", "museum*", "camera phone* to buy", "buy"],
     "weight": 0.1,
     "answers": ["Face a window or soft daylight, hold the phone a little above eye level and tilt your chin slightly "
                 "down and forward, which flatters most faces. Wipe the lens, use the timer or a volume-button tap "
                 "for sharper shots, and try a few angles instead of shooting straight on."]},
    {"id": "ent.culture.celebrity_obsession",
     "any": ["celebrity", "celebrities", "celeb", "celebs", "famous people", "celebrity culture", "fame"],
     "also": [["obsessed", "obsession", "obsess", "fascinated", "fascination", "care about", "care so much",
               "why do people", "why are people", "why do we", "why are we", "worship", "interested in"]],
     "not": ["become famous", "get famous", "meet", "autograph*", "crush"],
     "weight": 0.1,
     "answers": ["Celebrities feel like people we know: seeing them often creates one-sided 'parasocial' bonds that "
                 "work a bit like friendships, and following their lives gives us shared gossip to talk about. Fame "
                 "also mixes beauty, success and drama that are fun to watch, and social media makes stars feel "
                 "closer than ever."],
     "ask": ""},
    {"id": "ent.culture.comedians_writing",
     "any": ["write jokes", "writing jokes", "write a joke", "write their jokes", "write their material",
             "comedians write", "come up with jokes", "come up with their jokes", "joke writing", "comedy writing",
             "write stand up", "write material", "writing material", "write comedy", "write a stand up"],
     "also": [["comedian*", "comedy", "stand up", "joke", "jokes", "comic", "comics", "funny"]],
     "not": ["birthday card*", "speech", "toast", "wedding"],
     "weight": 0.1,
     "answers": ["Most comedians start from real life: they jot down anything that annoyed, embarrassed or surprised "
                 "them, then shape it into a setup and a punchline with a twist. They test new bits at open mics, "
                 "keep what gets laughs, cut what doesn't, and polish a tight five-minute set over months; an "
                 "hour-long special can take a year or more."],
     "ask": ""},
    {"id": "ent.culture.influencer_marketing",
     "any": ["influencer marketing", "influencer campaign*", "sponsored post*", "brand deal*", "influencer ad*",
             "influencer partnership*", "influencer collab*"],
     "also": [["effective", "work", "works", "worth", "is it", "does it", "how does", "what is", "roi", "good idea",
               "pay off", "really"]],
     "not": ["become an influencer", "how do i get"],
     "weight": 0.1,
     "answers": ["It often works: people trust recommendations from creators they follow more than ads, so brands pay "
                 "influencers to feature products, usually with discount codes or links that track sales. Smaller "
                 "micro-influencers, with about 10,000 to 100,000 followers, often get more engagement for the money "
                 "than celebrities; what matters most is a real fit between the creator, their audience and the "
                 "product."],
     "ask": ""},
    {"id": "ent.culture.netflix_users",
     "any": ["how many people", "how many users", "how many subscribers", "how many members", "how many accounts",
             "number of subscribers", "number of users", "subscriber count", "user base"],
     "also": [["netflix", "streaming service", "streaming services", "streamers"]],
     "not": ["spotify", "youtube", "employees", "work at", "work for", "shows", "movies", "titles"],
     "weight": 0.1,
     "answers": ["Netflix has more than 300 million paid memberships worldwide, the most of any streaming service, and "
                 "since a household shares one account, far more people actually watch it. Amazon Prime Video and "
                 "Disney+ are the next biggest."],
     "ask": ""},
    {"id": "ent.culture.kids_social_media_age",
     "any": ["social media", "instagram", "tiktok", "snapchat", "facebook", "youtube", "social apps"],
     "also": [["what age", "how old", "old enough", "right age", "minimum age", "age limit", "age requirement*",
               "too young", "allowed to join", "allowed to have", "start using", "get an account", "have an account",
               "own account"], _KIDS],
     "not": ["youtube kids", "video ideas"],
     "weight": 0.1,
     "answers": ["Instagram, TikTok, Snapchat and Facebook all require users to be at least 13, and many experts "
                 "suggest waiting until 14 to 16 for full social media. When they start, keep the account private, "
                 "turn on the app's parental or family controls, agree on time limits, and keep phones out of the "
                 "bedroom at night."],
     "ask": ""},
    {"id": "ent.culture.quit_social_media",
     "any": ["delete facebook", "deleting facebook", "quit facebook", "quitting facebook", "delete my facebook",
             "deactivate facebook", "deactivating facebook", "leave facebook", "leaving facebook",
             "delete instagram", "deleting instagram", "quit instagram", "delete my instagram",
             "quit social media", "quitting social media", "delete social media", "deleting social media",
             "delete my social media", "leave social media", "leaving social media", "social media detox",
             "break from social media", "delete tiktok", "deleting tiktok", "quit tiktok", "get off social media",
             "getting off social media"],
     "also": [["worth", "should i", "is it", "good idea", "benefit*", "will i", "what happens", "thinking", "considering",
               "pros and cons", "healthier", "happier"]],
     "weight": 0.1,
     "answers": ["For many people, yes: in a large study, people who deactivated Facebook for four weeks were a bit "
                 "happier and less anxious and got back about an hour a day. If you'd miss groups, events or photos, "
                 "try deactivating first, download your data, and keep a messaging app for staying in touch."],
     "ask": ""},
    {"id": "ent.culture.start_youtube_channel",
     "any": ["youtube channel", "youtuber", "youtube"],
     "also": [["start", "starting", "begin", "become", "becoming", "get started", "create", "creating", "launch",
               "set up", "make my own", "my own channel"]],
     "not": ["watch", "watching", "recommend*", "suggest*", "learn", "subscribe to", "favorite", "best channel*",
             "kids", "child", "children", "son", "daughter", "premium", "tv", "music"],
     "weight": 0.1,
     "answers": ["Pick a niche you could make 50 videos about, then just start: a modern phone, a cheap clip-on mic "
                 "and window light are enough at first. Upload on a steady schedule and work on clear titles and "
                 "thumbnails, since those decide who clicks. Earning from ads through the Partner Program takes "
                 "1,000 subscribers and 4,000 watch hours in a year."]},
]
