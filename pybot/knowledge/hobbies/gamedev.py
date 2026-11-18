"""Game development as a hobby ("I'm interested in game development. <ask>?"), beyond the game_dev row
in arts.py (take, start, time, cost, code, class...): the math you need, Python for games, whether
the engines are free, software for game art and sound, game jams and publishing on Steam."""

_GAMEDEV = ["game development", "game dev", "gamedev", "game developer*", "game design*", "making games",
            "make games", "making a game", "make a game", "make my own game", "making my own game", "indie game*",
            "video game development", "game engine*", "develop games", "developing games", "my game", "a game",
            "games", "unity", "unreal", "godot"]

ENTRIES = [
    {"id": "hobbies.gamedev.math",
     "any": ["math", "maths", "mathematics", "algebra", "trigonometry", "trig", "calculus", "linear algebra",
             "physics"],
     "also": [_GAMEDEV],
     "not": ["math game*", "games for math", "math class", "teach math", "learn math with", "kids", "children",
             "homework", "board game*"],
     "answers": ["Less than you might think: basic algebra, coordinates and a little trigonometry and vectors cover most 2D "
                 "games, and engines like Unity and Godot handle physics and collisions for you. 3D games lean more on "
                 "vectors and matrices, but you can learn each piece when a project needs it, and Freya Holmér's free "
                 "Math for Game Devs videos explain them well."]},
    {"id": "hobbies.gamedev.python",
     "any": ["python", "pygame"],
     "also": [_GAMEDEV],
     "not": ["snake*", "pet", "monty python"],
     "answers": ["Python is a great way to learn: Pygame and Arcade let you make 2D games with simple code, and Godot's "
                 "GDScript feels very much like Python, so the skills carry over. For bigger or commercial games, most "
                 "developers move to C# with Unity or C++ with Unreal, since Python is slower and has fewer tools for "
                 "shipping games."]},
    {"id": "hobbies.gamedev.engine_free",
     "any": ["free to use", "is unity free", "is unreal free", "is godot free", "is unreal engine free", "free engine*",
             "engines free", "engine free", "cost anything", "cost money", "have to pay", "need to pay", "royalt*",
             "license fee*", "licensing"],
     "also": [["unity", "unreal", "godot", "game engine*", "engine", "engines", "gamemaker", "game maker"]],
     "not": ["car engine*", "search engine*", "jet engine*", "fire engine*", "unity in", "national unity"],
     "answers": ["Yes, the big ones are free to start: Godot is completely free and open source, Unity's Personal plan is "
                 "free until you earn $200,000 a year, and Unreal Engine is free to use, with a 5% royalty only after "
                 "a game makes $1 million. GameMaker is free for non-commercial projects."]},
    {"id": "hobbies.gamedev.art_software",
     "any": ["art", "artwork", "sprites", "sprite", "pixel art", "3d models", "3d modeling", "3d modelling",
             "graphics", "assets", "characters", "textures", "animation", "animations", "draw"],
     "also": [["game development", "game dev", "gamedev", "game developer*", "making games", "make games",
               "making a game", "make a game", "my game", "indie game*", "game art", "for games", "for my game",
               "for a game", "in games", "video game"],
              ["software", "program", "programs", "tool", "tools", "app", "apps", "what do i use", "what should i use",
               "how do i make", "how do i create", "make", "create", "draw", "learn"]],
     "not": ["concept art career", "art school", "degree", "job", "jobs", "career", "sell", "board game*",
             "art style*", "art history"],
     "answers": ["For pixel art, Aseprite (about $20) or free Piskel and LibreSprite are the favorites; for drawn 2D art, "
                 "Krita is free and Photoshop or Procreate are popular paid picks; and for 3D models, Blender is free and "
                 "does almost everything. Kenney.nl and itch.io have free asset packs to use while you learn."]},
    {"id": "hobbies.gamedev.sound",
     "any": ["sound effects", "sound", "sounds", "music", "soundtrack", "audio", "sfx"],
     "also": [["game development", "game dev", "gamedev", "making games", "making a game", "make a game", "my game",
               "indie game*", "for games", "for my game", "for a game", "game audio", "game music"],
              ["software", "program", "programs", "tool", "tools", "app", "apps", "what do i use", "what should i use",
               "how do i make", "how do i create", "make", "create", "where can i get", "where do i get", "find"]],
     "answers": ["Bfxr, jsfxr and ChipTone make retro sound effects for free, Audacity records and edits sounds, and "
                 "free LMMS or GarageBand, or paid FL Studio, are good for writing music. Freesound.org and the asset "
                 "packs on itch.io and Kenney.nl have free sounds to use while you learn."]},
    {"id": "hobbies.gamedev.game_jam",
     "any": ["game jam*", "gamejam*", "ludum dare", "global game jam", "gmtk jam"],
     "answers": ["A game jam is an event where people make a game from scratch in a short time, usually 48 hours to a "
                 "week, often around a theme announced at the start. Ludum Dare, the Global Game Jam, GMTK Game Jam and "
                 "the hundreds of jams on itch.io welcome beginners, and finishing one teaches you more than months of "
                 "tutorials."]},
    {"id": "hobbies.gamedev.publish",
     "any": ["steam", "itch io", "itch", "app store", "google play", "publish my game", "publish a game",
             "publishing my game", "publishing a game", "release my game", "release a game", "sell my game",
             "selling my game", "put my game", "upload my game", "share my game"],
     "also": [["game", "games", "my game", "indie"],
              ["publish*", "release*", "sell*", "put", "upload*", "get my game", "launch*", "share", "how do i",
               "how can i", "how much", "cost"]],
     "not": ["steam room", "steam iron", "steam clean*", "steamer", "steam cleaner", "sauna", "steam deck",
             "refund", "account", "hacked", "download", "sale", "summer sale", "wallet",
             # "ask the sports bar to put my game on a TV" is a match to watch, not a game to publish
             "tv", "tvs", "television", "bar", "pub", "channel", "watch", "watching", "screen", "stream it"],
     "answers": ["Itch.io is free and the easiest place to share a first game. For Steam, sign up for Steamworks, pay the "
                 "$100 Steam Direct fee per game (refunded once it earns $1,000), build a store page with screenshots "
                 "and a trailer, and put it up as 'coming soon' at least two weeks before launch so people can "
                 "wishlist it. Valve reviews each build before it goes live."]},
]
