"""Picks inside gaming and game-making: which engine a beginner should start with, making a game without
coding, and telling whether game reviews (Steam user reviews and the like) can be trusted. Engine
comparisons ("Unity or Godot?") are pybot/compare/hobbies.py's; publishing a game is gamedev.py's. Also C#
or C++ for games and how long a first game takes. Also getting better at a competitive video game."""

_GAME = ["game", "games", "game dev", "gamedev", "game development", "game developer", "game design", "unity",
         "unreal", "godot", "indie"]

ENTRIES = [
    {"id": "hobbies.games.engine_pick",
     "any": ["game engine*", "engine", "engines", "gamemaker", "game maker", "godot", "unity", "unreal",
             "what software", "which software", "what program", "which program", "what tool", "which tool"],
     "also": [["easiest", "easy", "beginner*", "first", "start with", "start out", "starting out", "new to",
               "never used", "best", "which one", "which engine", "what engine", "recommend*", "simple", "2d",
               "learn first", "learn on", "should i use", "should i start"],
              ["make a game", "make games", "making games", "making a game", "build a game", "building a game",
               "create a game", "creating a game", "design a game", "designing games", "code a game", "coding a game",
               "program a game", "first game", "my game", "2d game*", "3d game*", "platformer*", "indie game*",
               "gamedev", "game dev", "game development", "game engine*", "engine", "engines"]],
     "not": ["car", "cars", "search engine*", "jet", "fire engine*", "motor*", "train", "unity in", "national unity",
             "vs", "versus", "or unity", "or godot", "or unreal", "or gamemaker", "unity or", "godot or",
             "unreal or", "compared", "free to use", "royalt*", "laptop*", "graphics card", "gpu", "3d print*", "printer", "pixel art",
             "stream*", "obs", "twitch", "video editing", "game night", "board game*", "card game*"],
     "answers": ["For a first 2D game, start with Godot: it costs nothing, runs well on modest laptops and uses "
                 "GDScript, which reads a lot like Python, with plenty of beginner tutorials. GameMaker is also made "
                 "for 2D and very beginner-friendly, and if you want to try 3D later, Unity has the biggest library "
                 "of courses. Make something tiny first, like Pong or a one-level platformer."],
     "ask": ""},
    {"id": "hobbies.games.no_code",
     "any": ["without coding", "without code", "without programming", "no coding", "no code", "no programming",
             "can not code", "cannot code", "do not know how to code", "do not know how to program",
             "do not know coding", "do not know programming", "never coded", "never programmed",
             "need to know how to code", "need to know how to program", "need to code", "need to learn to code",
             "need to learn coding", "need to learn programming", "have to code", "have to learn to code",
             "have to know how to code", "need coding", "need programming", "without knowing how to code"],
     "also": [["game", "games", "game engine*", "gamedev", "game dev", "videogame*", "video game*"]],
     "not": ["website", "app", "apps", "board game*", "card game*"],
     "answers": ["You can start without coding: Scratch is free and perfect for simple games, GDevelop and Construct "
                 "let you build 2D games from drag-and-drop events, and RPG Maker handles classic role-playing "
                 "games. Learning a little code later opens up more, and Godot's GDScript is one of the gentlest "
                 "places to start."],
     "ask": ""},
    {"id": "hobbies.games.review_trust",
     "any": ["steam review*", "game review*", "reviews on steam", "user reviews", "player reviews", "reviews for games",
             "reviews of games", "mixed reviews", "review bomb*", "trust reviews", "trust the reviews",
             "reviews trustworthy", "review trustworthy", "review is trustworthy", "reviews are trustworthy",
             "trust a review", "fake reviews", "reviews are fake", "reviews fake", "reviews reliable",
             "review is reliable", "reviews are reliable", "reliable reviews", "trust metacritic", "trust ign",
             "believe the reviews", "believe reviews"],
     "also": [["game", "games", "steam", "gaming", "metacritic", "opencritic", "ign", "playstation", "xbox",
               "nintendo", "switch game*"]],
     "not": ["my game", "our game", "get reviews", "get more reviews", "leave a review", "write a review",
             "amazon", "restaurant*", "hotel*", "yelp", "product*", "airbnb", "doctor*", "contractor*", "app store"],
     "answers": ["Trust reviews from players with many hours logged (Steam shows playtime on each one) that explain "
                 "what's good and bad about the gameplay, bugs and performance, and skim past one-line jokes and "
                 "angry rants. Switch to 'Recent reviews' to see whether patches fixed things, ignore review bombs "
                 "about drama outside the game, and compare OpenCritic scores or a YouTuber who shows real footage. "
                 "Steam refunds games played under two hours within 14 days."],
     "ask": ""},

    {"id": "hobbies.gamedev.csharp_cpp",
     # C# and C++ both normalize to a bare "c", so the phrases name the ask around it.
     "any": ["c or c", "c vs c", "c versus c", "c and c", "learn c", "learning c", "c first", "is c good", "is c hard",
             "is c easier", "is c easy", "c harder", "c easier", "c for game*", "c for unity", "c with unity",
             "c in unity", "c or python", "python or c", "c sharp", "c plus plus", "c programming"],
     "also": [_GAME],
     "not": ["salary", "pay", "jobs at", "web", "website", "backend", "embedded", "arduino", "microcontroller*",
             "music", "piano", "note", "chord*", "guitar"],
     "answers": ["Start with C#: it's easier to learn, it's what Unity uses, and Godot supports it too, so you can make "
                 "games quickly. C++ is harder because you manage memory yourself, but it runs Unreal Engine and most "
                 "big studio games, so it's worth learning later if you want AAA jobs or Unreal. Skills from one carry "
                 "over well to the other."],
     "ask": ""},
    {"id": "hobbies.gamedev.how_long",
     "any": ["how long does it take", "how long will it take", "how long would it take", "how long to make",
             "how long to build", "how long to develop", "how long to finish", "how much time", "how many months",
             "how many years", "how many hours", "take long"],
     "also": [["make a game", "making a game", "make my first game", "making my first game", "build a game",
               "building a game", "develop a game", "developing a game", "finish a game", "simple game*",
               "small game*", "video game*", "indie game*", "my game", "first game", "2d game*", "3d game*",
               "a game", "games"]],
     "not": ["play", "playing", "beat", "beating", "complete the game", "download*", "install*", "load", "loading",
             "update", "charge", "level up", "grind", "board game*", "card game*", "learn to code", "learn coding",
             "learn programming", "kid", "kids", "child", "children", "son", "daughter", "teen*", "screen time",
             "per day", "a day", "spend", "spending", "limit"],
     "answers": ["A tiny game like Pong or Flappy Bird takes a weekend to a couple of weeks with tutorials, and a small, "
                 "polished platformer with a few levels usually takes three to six months of evenings. Small indie "
                 "games sold on Steam often take one to three years. Start tiny and finish it: a game jam gives you a "
                 "48-hour deadline."],
     "ask": ""},
    {"id": "hobbies.games.get_better",
     "any": ["get better at", "getting better at", "improve at", "improve my", "improving at", "better at", "git gud",
             "get good at", "stop losing", "keep losing", "win more"],
     "also": [["fortnite", "valorant", "league of legends", "overwatch", "apex", "apex legends", "call of duty",
               "warzone", "rocket league", "counter strike", "cs2", "smash bros", "smash", "street fighter",
               "tekken", "minecraft pvp", "fps", "shooters", "shooter games", "video game*", "competitive game*",
               "ranked"]],
     "not": ["chess", "poker", "golf", "tennis", "board game*", "my kid*", "my son", "my daughter", "addict*",
             "too much", "screen time"],
     "answers": ["Warm up for 10 minutes in a practice mode before ranked, and work on one skill at a time, like aim, "
                 "building or positioning, instead of just grinding matches. Watch replays of your losses to spot "
                 "repeated mistakes, learn from a good player on YouTube or Twitch who explains their choices, and "
                 "set your sensitivity once and stick with it so your muscle memory can build."],
     "ask": "Which game are you playing?"},
]
