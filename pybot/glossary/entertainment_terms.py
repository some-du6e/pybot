"""Entertainment jargon people ask about ("What does breaking the fourth wall mean?", "What's a meeple?"):
storytelling and screen terms, video game terms, board game styles and theater words. Genre labels for
music are music_genres.py's; jobs are entertainment_jobs.py's."""

_GAMES = ["game", "games", "gaming", "gamer", "gamers", "video game", "video games", "rpg", "mmo", "online",
          "steam", "console", "patch", "character", "characters", "level", "levels", "xp", "fortnite", "league",
          "overwatch", "valorant", "wow"]
_STAGE = ["theater", "theaters", "theatre", "theatres", "broadway", "west end", "musical", "musicals", "play",
          "plays", "stage", "show", "production", "opera"]
_STORY = ["show", "shows", "series", "story", "stories", "book", "books", "movie", "movies", "film", "films",
          "fan", "fans", "fandom", "character", "characters", "official", "game", "games", "anime", "manga",
          "comic", "comics", "star wars", "marvel", "harry potter", "universe", "lore", "headcanon"]

TERMS = [
    # storytelling, film and TV
    {"term": "macguffin", "aka": ["mcguffin"],
     "def": "A MacGuffin is the object or goal that drives a plot but matters little in itself, like the glowing "
            "briefcase in Pulp Fiction or the Ark in Raiders of the Lost Ark. Alfred Hitchcock made the term "
            "famous."},
    {"term": "fourth wall", "aka": ["breaking the fourth wall", "break the fourth wall", "breaks the fourth wall",
                                    "broke the fourth wall", "4th wall", "breaking the 4th wall"], "no_plural": True,
     "def": "The fourth wall is the imaginary wall between a story and its audience, so breaking the fourth wall "
            "means a character talks or looks straight at the viewers, as Deadpool, Ferris Bueller and Fleabag "
            "do."},
    {"term": "jump scare", "aka": ["jumpscare", "jump scares"],
     "def": "A jump scare is a sudden shock in a horror film or game, usually a loud noise or something leaping "
            "into frame after a quiet build-up, timed to make you jump. Insidious and the Five Nights at "
            "Freddy's games are famous for them."},
    {"term": "cult classic", "aka": ["cult film", "cult movie", "cult following"],
     "def": "A cult classic is a film, show or book that may have flopped at first but built a small, devoted "
            "fan base that rewatches, quotes and celebrates it, like The Rocky Horror Picture Show, The Big "
            "Lebowski or Donnie Darko."},
    {"term": "jump the shark", "aka": ["jumped the shark", "jumping the shark", "jumps the shark"], "no_plural": True,
     "def": "A show jumps the shark when it tries an absurd stunt to stay fresh and it marks the start of its "
            "decline. The phrase comes from a 1977 Happy Days episode where Fonzie jumps over a shark on water "
            "skis."},
    {"term": "sleeper hit", "aka": ["sleeper hits"],
     "def": "A sleeper hit is a film, show, song or game that opens quietly with little marketing and grows into "
            "a big success through word of mouth, like My Big Fat Greek Wedding, which kept climbing the box "
            "office for months in 2002."},
    {"term": "cozy mystery", "aka": ["cosy mystery", "cozy mysteries", "cosy mysteries", "cozy mystery books"],
     "def": "A cozy mystery is a gentle whodunit, usually set in a small town, where an amateur sleuth like Miss "
            "Marple or Jessica Fletcher in Murder, She Wrote solves the crime, with little violence or gore on "
            "the page."},
    {"term": "red herring",
     "def": "A red herring is a false clue that points you away from the truth, like a shifty character in a "
            "mystery who turns out to be innocent. Agatha Christie novels and whodunits like Knives Out are full "
            "of them."},
    {"term": "cameo", "aka": ["cameo appearance", "cameo role"],
     "def": "A cameo is a brief appearance by a famous person in a film or show, often as themselves, like Stan "
            "Lee's walk-ons in almost every Marvel movie. In jewelry, a cameo is a portrait carved in relief on a "
            "contrasting background."},
    {"term": "b movie", "aka": ["b-movie", "b film", "b grade movie"],
     "def": "A B movie is a low-budget genre film, originally the cheaper second feature of a 1930s to 50s double "
            "bill, often horror, sci-fi or westerns. Today it means any cheap, schlocky film, like Sharknado or "
            "the films of Roger Corman."},
    {"term": "box office bomb", "aka": ["box office flop", "box office failure", "box office disaster"],
     "def": "A box office bomb is a film that earns far less in cinemas than it cost to make and market, like John "
            "Carter or The Flash. A rough rule is that a film needs about two and a half times its production "
            "budget worldwide to break even."},
    {"term": "arthouse film", "aka": ["art house film", "art film", "arthouse movie", "art house movie",
                                      "arthouse cinema", "art house cinema", "arthouse"],
     "def": "An arthouse film is an independent or foreign film made more as personal art than mass "
            "entertainment, often slower, more experimental or open-ended, and shown in small independent "
            "cinemas. Wong Kar-wai, Ingmar Bergman and Celine Sciamma are arthouse favorites."},
    {"term": "slow burn", "aka": ["slow burner", "slow burn romance", "slow burn show"],
     "def": "A slow burn is a story that builds its tension or romance gradually and saves the big payoff for "
            "late on, like Better Call Saul, the horror film Hereditary, or a romance where the leads take "
            "seasons to get together."},
    {"term": "police procedural", "aka": ["procedural show", "procedural drama", "crime procedural",
                                          "procedural tv show", "cop procedural"],
     "def": "A police procedural is a crime show or novel that follows how detectives solve a case step by step, "
            "usually one case per episode, like Law & Order, CSI or Brooklyn Nine-Nine."},
    {"term": "pilot episode", "aka": ["tv pilot", "television pilot", "pilot of a show", "pilot of a tv show"],
     "def": "A pilot episode is the first episode of a TV series, made to sell the show to a network or "
            "streamer; if it's picked up, the rest of the season gets made. Pilots are sometimes reshot or "
            "recast, like The Big Bang Theory's unaired pilot."},
    {"term": "filler episode", "aka": ["filler episodes", "filler arc", "filler arcs", "anime filler"],
     "def": "A filler episode is one that doesn't move the main story forward, common in long anime like Naruto "
            "and One Piece, where it gives the manga time to stay ahead. You can usually skip them using a "
            "filler list online."},
    {"term": "bottle episode", "aka": ["bottle episodes"],
     "def": "A bottle episode is a TV episode set almost entirely in one place with only the main cast, made to "
            "save money for bigger episodes, like Breaking Bad's 'Fly' or Community's 'Cooperative "
            "Calligraphy'."},
    {"term": "retcon", "aka": ["retroactive continuity", "retconned", "retconning", "retcons"],
     "def": "A retcon, short for retroactive continuity, is when a later story changes facts set up earlier in a "
            "series, like a character who died turning out to have survived. Comic books and soap operas do it "
            "often."},
    {"term": "canon", "aka": ["canonical", "non canon", "noncanon"], "sense": _STORY,
     "def": "In fiction, canon is the official story as set by the original creators, as opposed to fan "
            "theories or fan fiction. Disney, for example, declared most older Star Wars books non-canon in "
            "2014 and renamed them Legends."},
    {"term": "fan service", "aka": ["fanservice"], "no_plural": True,
     "def": "Fan service is anything put into a show, film or game mainly to please its fans, like cameos, "
            "callbacks to old catchphrases or a favorite character's return, rather than to move the story. In "
            "anime it also means gratuitous sexy shots."},
    {"term": "deus ex machina",
     "def": "A deus ex machina is a sudden, unlikely event that solves a story's problem out of nowhere, like the "
            "eagles swooping in to save Frodo and Sam. The Latin means 'god from the machine', from Greek plays "
            "where a crane lowered a god onto the stage."},
    {"term": "chekhov s gun", "aka": ["chekhovs gun", "chekhov gun", "chekov s gun", "chekovs gun"], "no_plural": True,
     "def": "Chekhov's gun is the storytelling rule that every important detail should pay off: if a gun hangs on "
            "the wall in the first act, it should go off by the last. The Russian playwright Anton Chekhov gave "
            "the advice."},
    {"term": "unreliable narrator", "aka": ["unreliable narrators"],
     "def": "An unreliable narrator is a storyteller you can't fully trust, because they lie, are confused or "
            "don't know the whole truth, as in Gone Girl, Fight Club or Life of Pi."},
    {"term": "montage", "aka": ["training montage", "montages"],
     "def": "A montage is a run of short shots edited together to show time passing or a lot happening fast, "
            "like the training montage in Rocky. In photography, a montage combines several images into one."},
    {"term": "auteur", "aka": ["auteur theory", "auteurs", "auteur director"],
     "def": "An auteur is a director whose personal style and vision are so strong that they're seen as the true "
            "author of their films, like Alfred Hitchcock, Stanley Kubrick, Wes Anderson or Quentin Tarantino."},
    {"term": "mumblecore", "no_plural": True,
     "def": "Mumblecore is a style of low-budget indie film from the mid-2000s with natural, often improvised "
            "dialogue about the relationships of twenty-somethings, like the Duplass brothers' The Puffy Chair "
            "and Greta Gerwig's early films."},

    # video games
    {"term": "npc", "aka": ["non player character", "non playable character", "npcs"],
     "def": "An NPC, or non-player character, is any character in a game that the computer controls rather than a "
            "player, like shopkeepers, quest givers and villagers. Online, calling someone an NPC jokingly means "
            "they act like they're on autopilot."},
    {"term": "dlc", "aka": ["downloadable content", "dlcs"],
     "def": "DLC, short for downloadable content, is extra material you add to a game after release, like new "
            "levels, story expansions, characters or outfits, either free or paid. The Witcher 3's Blood and Wine "
            "is a famous big expansion."},
    {"term": "battle pass", "aka": ["battle passes", "battlepass"],
     "def": "A battle pass is a seasonal reward track in games like Fortnite, Call of Duty and Apex Legends: you "
            "buy it, usually for about $10, then unlock skins, emotes and currency tier by tier as you play that "
            "season, which lasts a couple of months."},
    {"term": "loot box", "aka": ["loot boxes", "loot crate", "loot crates", "card packs in games"],
     "def": "A loot box is a virtual item in a game that gives random rewards when opened, like skins or the "
            "player packs in EA Sports FC, often bought with real money. Because it works like gambling, Belgium "
            "has banned paid ones."},
    {"term": "gacha game", "aka": ["gacha", "gacha games"],
     "def": "A gacha game is a free-to-play game where you spend in-game currency, often bought with real money, "
            "on random pulls for characters or items, named after Japanese capsule-toy machines. Genshin Impact "
            "and Honkai: Star Rail are popular examples."},
    {"term": "microtransaction", "aka": ["microtransactions", "micro transaction", "micro transactions",
                                         "in game purchase", "in game purchases"],
     "def": "Microtransactions are small in-game purchases with real money, like skins, extra lives, currency or "
            "loot boxes, common in free-to-play games such as Fortnite and Candy Crush. Consoles and phones let "
            "you require a password for them or switch them off for kids."},
    {"term": "early access", "sense": _GAMES + ["indie"], "no_plural": True,
     "def": "Early access is when a video game is sold while it's still being made, so players can play and "
            "give feedback as updates arrive, usually on Steam. Hades, Baldur's Gate 3 and Minecraft all started "
            "out that way."},
    {"term": "aaa game", "aka": ["triple a game", "aaa games", "triple a games", "aaa title"],
     "def": "A triple-A (AAA) game is a big-budget title from a major publisher, made by hundreds of developers "
            "with huge marketing, like Call of Duty, Grand Theft Auto or The Last of Us. Small independent ones "
            "are called indie games."},
    {"term": "jrpg", "aka": ["japanese rpg", "japanese role playing game", "jrpgs"],
     "def": "A JRPG is a Japanese-style role-playing game, usually with a set party of characters, a long story, "
            "turn-based battles and anime-style art, like Final Fantasy, Dragon Quest, Persona and Pokemon."},
    {"term": "first person shooter", "aka": ["fps game", "fps games", "first person shooters", "fps shooter"],
     "def": "A first-person shooter, or FPS, is a game where you see through your character's eyes and fight "
            "mainly with guns, like Call of Duty, Halo, Doom and Valorant."},
    {"term": "real time strategy", "aka": ["rts", "rts game", "rts games", "real time strategy game",
                                           "real time strategy games"],
     "def": "A real-time strategy, or RTS, game has you gather resources, build a base and command armies while "
            "everything happens live rather than in turns, like StarCraft, Age of Empires and Command & "
            "Conquer."},
    {"term": "permadeath", "aka": ["perma death", "permanent death"], "no_plural": True,
     "def": "Permadeath means that when your character dies in a game, they're gone for good and you lose your "
            "progress instead of reloading a save. It's the core of roguelikes like Spelunky and of hardcore "
            "modes in Diablo and Minecraft."},
    {"term": "grinding", "aka": ["grind", "grinding in games"], "sense": _GAMES, "no_plural": True,
     "def": "In games, grinding means repeating the same tasks, like beating easy enemies or farming items, over "
            "and over to earn experience, money or loot. It's common in RPGs and MMOs such as Final Fantasy and "
            "World of Warcraft."},
    {"term": "nerf", "aka": ["nerfed", "nerfs", "nerfing"], "sense": _GAMES,
     "def": "In games, a nerf is an update that makes a weapon, character or strategy weaker because it was too "
            "strong, while a buff makes something stronger. The word comes from soft Nerf foam toys."},
    {"term": "buff", "aka": ["buffed", "buffs"], "sense": _GAMES,
     "def": "In games, a buff is a change or effect that makes a character, weapon or ability stronger, like a "
            "patch raising a gun's damage or a spell that boosts your defense. The opposite is a nerf."},
    {"term": "meta", "aka": ["the meta", "metagame", "meta game"], "sense": _GAMES + ["deck", "decks", "build", "builds"],
     "def": "In gaming, the meta is the set of strategies, characters and builds most players currently consider "
            "strongest, short for 'metagame'. Every patch that buffs or nerfs something shifts the meta."},
    {"term": "hitbox", "aka": ["hit box", "hitboxes", "hit boxes"],
     "def": "A hitbox is the invisible shape around a character or object that a game uses to detect hits, so an "
            "attack only counts if it touches that area. Hitboxes that don't match what you see cause those "
            "'that shouldn't have hit me' moments."},
    {"term": "frame rate", "aka": ["framerate", "frames per second", "frame rates"],
     "def": "Frame rate is how many images a game or video shows per second, measured in fps. Films run at 24 "
            "fps, most console games aim for 30 or 60, and competitive PC players chase 144 or more for smoother, "
            "more responsive play."},
    {"term": "crossplay", "aka": ["cross play", "cross platform play", "cross platform multiplayer"],
     "no_plural": True,
     "def": "Crossplay lets people on different systems, like PlayStation, Xbox, Switch and PC, play together "
            "online in the same game, as in Fortnite, Minecraft, Rocket League and Call of Duty."},
    {"term": "remaster", "aka": ["remastered", "remasters", "remastered version", "remastered edition"],
     "def": "A remaster is an older game, film or album cleaned up with sharper visuals or sound but the same "
            "content underneath, like Halo: The Master Chief Collection, while a remake rebuilds it from "
            "scratch, like the Resident Evil 2 remake."},
    {"term": "new game plus", "aka": ["new game+", "ng+", "new game plus mode"], "no_plural": True,
     "def": "New Game Plus is a mode that lets you replay a game after finishing it while keeping your level, gear "
            "or abilities, often against tougher enemies, as in Chrono Trigger, which named it, Elden Ring and "
            "Ghost of Tsushima."},
    {"term": "side quest", "aka": ["side quests", "side mission", "side missions", "sidequest", "sidequests"],
     "def": "A side quest is an optional mission in a game, separate from the main story, that offers extra "
            "rewards, lore or characters; The Witcher 3 is famous for side quests as good as its main plot. "
            "People also use it for a fun detour in real life."},
    {"term": "skill tree", "aka": ["skill trees", "talent tree", "talent trees"],
     "def": "A skill tree is a branching menu of abilities in a game that you unlock with points as you level up, "
            "where picking one branch shapes how your character plays, as in Skyrim, Diablo and Borderlands."},

    # board game styles and words
    {"term": "worker placement", "aka": ["worker placement game", "worker placement games",
                                         "worker placement board game"], "no_plural": True,
     "def": "A worker placement game gives each player a few pieces, or workers, to put on spaces that each grant "
            "an action, like gathering wood or building, and a taken space is blocked for everyone else. "
            "Agricola, Lords of Waterdeep and Everdell are classics."},
    {"term": "deck building game", "aka": ["deck builder", "deckbuilder", "deck builders", "deckbuilders",
                                           "deckbuilding", "deck building games",
                                           "deckbuilding game", "deck building card game"],
     "def": "A deck-building game starts everyone with a small, weak deck of cards and has you buy better cards "
            "as you play to build a stronger deck, as in Dominion, Clank! and the video game Slay the Spire."},
    {"term": "eurogame", "aka": ["euro game", "euro games", "eurogames", "euro style game", "german style game",
                                 "german style board game"],
     "def": "A eurogame is a German-style strategy board game built around building, trading and scoring points, "
            "with little luck or direct conflict and nobody knocked out, like Catan, Carcassonne, Agricola and "
            "Terraforming Mars."},
    {"term": "meeple", "aka": ["meeples"],
     "def": "A meeple is the little person-shaped wooden playing piece used in board games. The word, a blend of "
            "'my people', was coined in 2000 for the workers in Carcassonne."},
    {"term": "roll and write", "aka": ["roll and write game", "roll and write games", "roll and writes",
                                       "flip and write", "flip and write game"],
     "def": "A roll-and-write is a game where you roll dice and mark the results on your own score sheet, like "
            "Yahtzee, Qwixx or Railroad Ink; flip-and-writes like Cartographers use cards instead. They're quick, "
            "cheap and work for big groups."},
    {"term": "area control", "aka": ["area control game", "area control games", "area majority",
                                     "area majority game"], "no_plural": True,
     "def": "An area control game has players compete to hold the most pieces or territory in regions of the "
            "board, scoring for majorities, like Risk, El Grande, Blood Rage and Small World."},
    {"term": "engine building", "aka": ["engine builder", "engine building game", "engine building games",
                                        "engine builders"], "no_plural": True,
     "def": "An engine-building game has you combine cards or upgrades that produce more resources or points each "
            "turn, so small early choices snowball, as in Wingspan, Splendor and Terraforming Mars."},
    {"term": "social deduction game", "aka": ["social deduction", "social deduction games", "hidden role game",
                                              "hidden role games", "hidden role"],
     "def": "A social deduction game hides some players' secret roles, like traitors or werewolves, and everyone "
            "talks, bluffs and votes to work out who's lying, as in Werewolf, The Resistance, Secret Hitler and "
            "the video game Among Us."},
    {"term": "kingmaking", "aka": ["kingmaker", "kingmaker problem", "king making"], "sense": _GAMES + [
        "board game", "board games", "player", "players", "risk", "diplomacy", "catan"], "no_plural": True,
     "def": "Kingmaking is when a player who can't win any more still decides who does, by choosing whom to "
            "attack or help near the end of a board game. It's common in multiplayer games like Risk and "
            "Diplomacy."},
    {"term": "analysis paralysis", "no_plural": True,
     "def": "Analysis paralysis is overthinking a decision so much that you never make it, from picking a "
            "restaurant to a big career move. In board games it means a player taking forever on a turn, which a "
            "sand timer or planning during others' turns fixes."},
    {"term": "dungeon master", "aka": ["dungeon masters", "game master", "game masters"],
     "def": "A Dungeon Master runs a game of Dungeons & Dragons: they describe the world, play every character "
            "the heroes meet, set the challenges and apply the rules, while each player controls one hero. Other "
            "tabletop RPGs call the role game master."},

    # music lessons
    {"term": "suzuki method", "aka": ["suzuki", "suzuki lessons", "suzuki violin", "suzuki piano"],
     "sense": ["method", "music", "lesson", "lessons", "violin", "piano", "cello", "teach", "teaching", "kid",
               "kids", "child", "children", "instrument"], "no_plural": True,
     "def": "The Suzuki method is a way of teaching music to young children, created by Japanese violinist Shinichi "
            "Suzuki, that starts with listening and playing by ear, the way kids learn to talk, before reading "
            "notes. Parents join the lessons and practice at home, and children often start at 3 or 4 on violin, "
            "cello or piano."},

    # theater
    {"term": "jukebox musical", "aka": ["jukebox musicals"],
     "def": "A jukebox musical is a stage show built around existing pop songs instead of an original score, "
            "often one artist's hits, like Mamma Mia! with ABBA's songs, Jersey Boys and MJ the Musical."},
    {"term": "curtain call", "aka": ["curtain calls"],
     "def": "A curtain call is when the cast comes back on stage at the end of a show to bow to the audience's "
            "applause, with the leads usually last; it's the moment for cheering and standing ovations."},
    {"term": "standing ovation", "aka": ["standing ovations"],
     "def": "A standing ovation is when an audience stands while applauding to show it loved a performance. On "
            "Broadway they've become so common that many crowds stand at nearly every curtain call."},
    {"term": "revival", "aka": ["revivals", "broadway revival"], "sense": _STAGE,
     "def": "In theater, a revival is a new production of a play or musical that has been staged before, often "
            "with fresh casting and design, like the 2019 Broadway revival of Oklahoma!, which won the Tony for "
            "Best Revival."},
    {"term": "dress rehearsal", "aka": ["dress rehearsals", "final dress"],
     "def": "A dress rehearsal is the last run-through before a show opens, done exactly like a real performance "
            "with full costumes, makeup, lights and sound so final problems show up. Theater lore says a rough "
            "dress means a good opening night."},
    {"term": "tech week", "aka": ["tech rehearsal", "tech rehearsals", "technical rehearsal", "hell week"],
     "no_plural": True, "sense": _STAGE + ["rehearsal", "rehearsals", "cast", "crew", "actor", "actors"],
     "def": "Tech week is the run of long rehearsals just before a show opens, when lighting, sound, sets and "
            "costume changes are added and timed with the actors. Theater people sometimes call it 'hell week'."},
    {"term": "previews", "aka": ["preview performance", "preview performances", "preview shows"],
     "sense": _STAGE, "no_plural": True,
     "def": "Previews are a show's first public performances before its official opening night, while the "
            "creative team is still tweaking scenes and songs; critics usually review only after opening, and "
            "preview tickets are sometimes cheaper."},
    {"term": "black box theater", "aka": ["black box theatre", "black box theaters", "black box stage"],
     "def": "A black box theater is a simple, flexible performance space: a plain room with black walls and floor, "
            "no fixed stage, and movable seats arranged differently for each show. They're common in colleges "
            "and fringe theaters."},
    {"term": "proscenium", "aka": ["proscenium stage", "proscenium arch", "proscenium theater",
                                   "proscenium theatre"],
     "def": "A proscenium stage is the classic theater layout where the audience faces the stage through a large "
            "framing arch, like a picture frame, as in most Broadway and West End houses. A thrust stage juts out "
            "into the audience instead."},

    # online video
    {"term": "asmr", "aka": ["asmr videos", "autonomous sensory meridian response"], "no_plural": True,
     "def": "ASMR, short for autonomous sensory meridian response, is the tingly, relaxing feeling some people get "
            "from soft sounds like whispering, tapping or pages turning, and the YouTube and TikTok videos made "
            "to trigger it, often watched to fall asleep."},
    {"term": "livestream", "aka": ["live stream", "livestreaming", "live streaming", "livestreams"],
     "def": "A livestream is video broadcast over the internet as it happens, so viewers watch and chat in real "
            "time, like a gamer streaming on Twitch, a concert on YouTube or an Instagram Live."},
]
