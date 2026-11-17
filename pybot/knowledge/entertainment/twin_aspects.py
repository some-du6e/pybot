"""Entertainment asks that the dev-shaped entries miss when people word them another way: getting a photo or
video of yourself taken down (social_music_aspects.untag_photo answers "is it rude to ask?"), what theaters were
like in Shakespeare's day (outing_aspects.globe_theatre answers the building's history), and why mockumentary
characters look at the camera (film_tv_aspects.mockumentary answers what the genre is)."""

ENTRIES = [
    {"id": "ent.twin.photo_takedown",
     "any": ["take it down", "take down", "taken down", "take that down", "take them down", "delete it", "remove it",
             "delete the video", "remove the video", "take the video down", "delete that video", "delete the post",
             "remove the post", "embarrassing photo*", "embarrassing picture*", "embarrassing pic*",
             "embarrassing video*", "posted a video of me", "posted a photo of me", "posted a picture of me",
             "posted a pic of me", "posted photos of me", "posted pictures of me", "shared a photo of me",
             "shared a picture of me", "shared a video of me", "posted me", "photo of me", "picture of me",
             "video of me", "pic of me"],
     "also": [["photo", "photos", "picture", "pictures", "pic", "pics", "video", "videos", "post", "posted",
               "story", "reel", "reels", "instagram", "facebook", "tiktok", "snapchat", "online", "shared"],
              ["delete", "remove", "take it down", "take down", "taken down", "take that down", "take them down",
               "get rid of", "untag*", "make them", "make her", "make him", "ask her", "ask him", "ask them"]],
     # "Is it rude to ask?" is social_music_aspects.untag_photo's.
     "not": ["rude", "okay to ask", "ok to ask", "awkward", "weird to ask", "my own", "my account", "i posted", "i shared", "recover*", "restore*", "deleted by accident",
             "accidentally deleted", "revenge", "nude*", "explicit", "blackmail*", "police", "lawyer*"],
     "answers": ["Ask them privately first; a short, friendly message like 'Hey, could you take down that photo of "
                 "me? I'm not comfortable with it being up' works most of the time. You can untag yourself from "
                 "the post's menu straight away, and if they won't remove it, Instagram, Facebook and TikTok let "
                 "you report posts that show you without your consent."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.twin.elizabethan_theater",
     "any": ["shakespeare's time", "shakespeares time", "shakespeare s time", "time of shakespeare",
             "shakespeare's day", "shakespeares day", "shakespeare's era", "shakespeare era", "elizabethan theat*",
             "elizabethan stage", "elizabethan play*", "elizabethan audience*", "shakespearean theat*",
             "shakespearean audience*", "groundling*", "in shakespeare's", "back in shakespeare*"],
     "also": [["theater", "theaters", "theatre", "theatres", "play", "plays", "playhouse*", "stage", "audience*",
               "actor", "actors", "performance*", "show", "shows", "watch*", "groundling*", "like", "go to"]],
     "not": ["burn*", "fire", "still standing", "rebuilt", "reconstruct*"],
     "answers": ["Playhouses like the Globe were open-air wooden rings: 'groundlings' paid a penny to stand in the "
                 "yard around the stage, while wealthier people paid more to sit in the covered galleries. Plays "
                 "ran in the afternoon by daylight with little scenery, boys played the women's roles, and crowds "
                 "ate, drank and heckled through the show."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.twin.mockumentary_camera",
     "any": ["look at the camera", "looks at the camera", "looking at the camera", "look into the camera",
             "looks into the camera", "talk to the camera", "talks to the camera", "talking to the camera",
             "stare at the camera", "stares at the camera", "staring at the camera", "glance at the camera",
             "glances at the camera", "camera glance*", "talking head*", "confessional*", "camera crew",
             "documentary crew", "film crew"],
     "also": [["the office", "parks and rec*", "modern family", "abbott elementary", "what we do in the shadows",
               "superstore", "jim", "dwight", "michael scott", "characters", "sitcom", "sitcoms", "mockumentar*",
               "show", "shows"]],
     "not": ["photo*", "selfie*", "zoom", "video call*", "webcam*", "interview*", "baby", "toddler", "dog", "cat"],
     "answers": ["The Office is shot as a mockumentary, as if a documentary crew were filming the staff, so the "
                 "characters glance at the camera and sit down for talking-head interviews with that crew. Those "
                 "looks, like Jim's deadpan stares after something absurd, let you in on the joke; Parks and "
                 "Recreation, Modern Family and Abbott Elementary use the same trick."],
     "ask": "",
     "weight": 0.15},
]
