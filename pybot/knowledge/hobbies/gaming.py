"""Video gaming as a hobby ("I'm interested in gaming. <ask>?"), beyond the video_games row in
pastimes.py (take, start, supplies, first, improve): finding people to play with, streaming, how much
to play, keeping it healthy, headsets, and one pick for a singular "good open world game" ask.
Consoles, PCs and mice are pybot/knowledge/technology/devices/'s."""

_GAMING = ["gaming", "gamer", "gamers", "video game*", "game", "games", "online", "multiplayer", "xbox",
           "playstation", "ps5", "nintendo", "switch", "pc", "steam", "console*", "fortnite", "minecraft"]

ENTRIES = [
    {"id": "hobbies.gaming.find_players",
     "any": ["people to play with", "find people to play", "friends to play with", "find friends to play",
             "find other players", "meet other gamers", "find other gamers", "gaming friends", "gaming community",
             "gaming communities", "play with others", "play with other people", "find a group", "find a team",
             "join a guild", "join a clan", "looking for group", "squad to play with"],
     "also": [_GAMING],
     "not": ["music", "band", "instrument*", "guitar", "piano", "board game*", "tennis", "chess", "pickleball", "sports",
             "soccer", "basketball", "kids", "child", "children", "son", "daughter"],
     "answers": ["Join your favorite game's official Discord server or subreddit, where people post looking-for-group "
                 "messages, and try in-game clubs, guilds or clans. Turning on voice chat in matchmaking, adding "
                 "friendly players you meet, and showing up at the same times each week is how most online gaming "
                 "friendships start."]},
    {"id": "hobbies.gaming.streaming",
     "any": ["streaming my games", "stream my games", "start streaming", "streaming on twitch", "stream on twitch",
             "twitch streamer", "become a streamer", "stream games", "streaming games", "stream my gameplay",
             "streaming my gameplay", "start a twitch", "live stream my", "livestream my", "streaming setup"],
     "also": [_GAMING + ["twitch", "youtube", "gameplay", "stream", "streaming", "streamer"]],
     "not": ["netflix", "movie*", "tv show*", "music streaming", "spotify", "watch"],
     "answers": ["Make a free Twitch or YouTube account, download free OBS Studio, and stream from a PC with an upload "
                 "speed of at least 5 to 10 Mbps; a PS5 or Xbox can also stream to Twitch straight from the console. "
                 "Stick to games you love, keep a regular schedule, chat with viewers, and add a webcam and a USB mic "
                 "when you can."]},
    {"id": "hobbies.gaming.how_much",
     "any": ["how much time should i spend", "how many hours should i", "how much gaming", "how long should i play",
             "how much is too much", "too much time gaming", "too much gaming", "hours a day", "healthy amount",
             "screen time"],
     "also": [["gaming", "game", "games", "video game*", "play", "playing"]],
     "not": ["kids", "child", "children", "son", "daughter", "toddler*", "teen*", "baby", "dog", "cat", "work",
             "study", "studying", "homework", "phone", "social media", "tv"],
     "answers": ["There's no magic number for adults: gaming is healthy as long as it isn't crowding out sleep, exercise, "
                 "work, school or time with people. Many people aim for an hour or two on weekdays and more on "
                 "weekends, take a 5 to 10 minute break every hour to rest their eyes and stretch, and stop an hour "
                 "before bed."]},
    {"id": "hobbies.gaming.addiction",
     "any": ["addicted", "addiction", "addictive", "play less", "cut back", "stop playing so much", "gaming too much",
             "spend too much time", "can not stop playing", "obsessed", "hooked", "balance gaming", "balance my gaming"],
     "also": [["gaming", "game", "games", "video game*", "playing", "fortnite", "minecraft"]],
     "not": ["kids", "child", "children", "son", "daughter", "toddler*", "teen*", "husband", "wife", "boyfriend",
             "girlfriend", "partner", "gambling", "casino", "phone", "social media", "board game*"],
     "answers": ["Set a limit before you start, like a timer or a set number of matches, and play after work, school and "
                 "chores rather than before. Turn off notifications, skip games built around endless loot boxes, keep "
                 "the console out of the bedroom, and make sure you still sleep, exercise and see friends. If you can't "
                 "cut back on your own, a doctor or counselor can help."]},
    {"id": "hobbies.gaming.headset",
     "any": ["gaming headset*", "headset for gaming", "headsets for gaming", "gaming headphones", "headphones for gaming",
             "headset should i get", "headset should i buy", "good headset", "best headset", "headset"],
     "also": [_GAMING],
     "not": ["vr", "virtual reality", "quest", "work", "working from home", "calls", "meetings", "office", "zoom",
             "teams", "running", "gym", "sleep"],
     "weight": 0.06,  # over the devices module's general headphone picks (0.74), which are not gaming headsets
     "answers": ["Great gaming headsets include the HyperX Cloud III for comfort and value, the SteelSeries Arctis Nova "
                 "series, and the Logitech G Pro X; for wireless, the SteelSeries Arctis Nova 7 and Razer BlackShark V2 "
                 "Pro are favorites. Look for a comfortable fit for long sessions, a clear mic, and support for your "
                 "console or PC."]},
    {"id": "hobbies.gaming.pick_open_world",
     "any": ["open world game", "open world", "sandbox game", "exploration game"],
     "also": [["game", "games", "gaming", "play", "playing", "video game*"]],
     "not": ["list", "some", "a few", "kids", "children", "top 10", "top ten"],
     "answers": ["Try The Legend of Zelda: Breath of the Wild or Tears of the Kingdom on Switch: you can climb anything and "
                 "go anywhere, and exploring feels magical. On PC, PlayStation or Xbox, Red Dead Redemption 2, The "
                 "Witcher 3 and Elden Ring are the classics, and Minecraft is the endless sandbox."]},
]
