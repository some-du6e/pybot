"""Aspects of social media and listening topics beyond privacy settings and genre lists: which numbers show
that people care about your posts, asking a friend to untag a photo, whether "fun" profile quizzes are safe,
what lo-fi hip hop is and why it helps focus, and learning to read music as an adult."""

_SOCIAL = ["instagram", "insta", "tiktok", "facebook", "youtube", "linkedin", "twitter", "threads", "social media",
           "post", "posts", "followers", "content", "reels", "account", "page", "channel"]

ENTRIES = [
    {"id": "ent.social_aspects.engagement_metric",
     "any": ["engagement", "engagement rate", "metric", "metrics", "which number*", "vanity metric*", "likes but",
             "barely any comments", "no comments", "saves and shares"],
     "also": [_SOCIAL],
     "not": ["main purpose", "purpose of", "what is social media analytics", "employee engagement",
             "engagement ring*", "engaged", "fiance*", "wedding*"],
     "answers": ["Engagement rate tells you more than likes: add up comments, shares and saves, divide by the "
                 "number of people who saw the post (its reach), and watch that number over time. Saves and "
                 "shares are the strongest signs people care, since nobody keeps or passes on a post they didn't "
                 "value. On Instagram, roughly 1 to 3% is typical and anything above that is strong."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.social_aspects.reach_vs_impressions",
     "any": ["impressions"],
     "also": [["reach"]],
     "answers": ["Reach is the number of different people who saw your post, while impressions count every time it "
                 "was shown, so one person scrolling past it three times is 1 reach and 3 impressions. Reach shows "
                 "how far a post spread; lots more impressions than reach means the same people kept seeing it."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.social_aspects.untag_photo",
     "any": ["untag*", "take it down", "take down", "taken down", "remove the photo", "delete the photo",
             "take the photo down", "remove the picture", "delete the picture", "unflattering", "tagged me",
             "delete a photo", "remove a photo", "delete a picture", "remove a picture", "delete a pic", "delete that photo",
             "remove that photo", "delete that picture", "take a photo down", "take that photo down",
             "tag me", "look awful", "look terrible", "look bad"],
     "also": [["photo", "photos", "picture", "pictures", "pic", "pics", "post", "posted", "instagram", "facebook",
               "tagged", "group shot"],
              ["friend", "friends", "rude", "ask her", "ask him", "ask them", "awkward", "okay to ask", "ok to ask"]],
     "answers": ["It isn't rude at all; asking privately and kindly is completely normal. Send a quick message like "
                 "'Hey, would you mind swapping that one out or untagging me? I'm not loving how I look in it.' You "
                 "can also remove the tag yourself from the photo's menu, and most people will swap it without a "
                 "second thought."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.social_aspects.quiz_security",
     "any": ["quiz", "quizzes", "questionnaire*", "chain post*", "get to know me post*", "first pet",
             "childhood street", "street you grew up", "mother's maiden name", "mothers maiden name", "maiden name"],
     "also": [["facebook", "instagram", "social media", "online", "post", "posts", "share", "sharing"],
              ["safe", "dangerous", "risk", "risky", "scam", "scams", "answer", "answering", "password", "passwords",
               "security", "harmless", "hack*", "careful", "worry"]],
     "answers": ["It's safest to skip them. Questions like your first pet's name, the street you grew up on or "
                 "your mother's maiden name are the same ones banks and email providers use as security "
                 "questions, and scammers collect the answers to reset or guess your passwords. If you've already "
                 "answered some, change any security answers that match, or use made-up answers kept in a "
                 "password manager."],
     "ask": "",
     "weight": 0.15},

    # Listening
    {"id": "ent.music_aspects.lofi",
     "any": ["lo fi", "lofi", "low fi", "chillhop", "lofi girl"],
     "also": [["music", "beats", "hip hop", "playlist*", "study", "studying", "focus", "work", "what is", "why",
               "mean", "genre", "songs", "stream"]],
     "not": ["photo*", "video quality", "audio quality", "recording quality"],
     "answers": ["Lo-fi hip hop is laid-back instrumental music built on soft, jazzy piano or guitar samples, slow "
                 "drum loops and a deliberately fuzzy, vinyl-crackle sound. It helps people focus because the beat is "
                 "steady and predictable, there are no lyrics competing with your thoughts, and nothing sudden pulls "
                 "your attention; the Lofi Girl stream on YouTube made it famous."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.music_aspects.adult_learn_read_music",
     "any": ["sheet music", "read music", "reading music", "music reading", "read notes", "reading notes",
             "musical notation", "music notation", "read sheet music", "read the notes"],
     "also": [["too late", "too old", "adult", "adults", "my age", "at my age", "start", "starting", "learn",
               "learning", "begin", "beginner", "where", "how do i", "how can i", "i am 3*", "i am 4*",
               "i am 5*", "i am 6*", "i am 7*", "retired"]],
     "not": ["kid*", "child*", "son", "daughter", "student*", "toddler*"],
     "answers": ["Not at all, and adults often learn to read music faster than kids because they practice more "
                 "deliberately. Start with the treble clef, using 'Every Good Boy Does Fine' for the lines and FACE "
                 "for the spaces, then add note lengths and simple rhythms with free lessons on musictheory.net or a "
                 "beginner method book. Ten to fifteen minutes a day reading easy melodies on a keyboard builds it "
                 "quickly."],
     "ask": "Do you play an instrument already?",
     "weight": 0.1},
]
