"""Aspects of game topics beyond "what's popular": designing your own board game, storing a collection,
preparing for a tournament, Catan strategy, going pro in esports and how big it is, why some games hide their
story, and what genre labels mean (roguelike, metroidvania, soulslike, battle royale, MOBA, MMO, cozy games).
Lists of games are games.py's and qualified.py's; these answer the question asked about the topic."""

_OWN_GAME = ["own board game", "own card game", "own tabletop game", "board game design*", "game design*",
             "design a board game", "designing a board game", "design my board game", "make a board game",
             "making a board game", "create a board game", "creating a board game", "invent a board game",
             "inventing a board game", "invented a board game", "made a board game", "my board game prototype",
             "playtest*", "design a card game", "make a card game", "making a card game", "designed a board game",
             "homemade board game", "homemade card game", "homemade game", "home made board game",
             "game i made", "game i am making", "game i invented", "game i designed", "game i am designing"]
_GENRE_ASK = ["what is", "what are", "what does", "what makes", "what exactly", "mean", "means", "meaning",
              "definition", "define", "count as", "counts as", "considered", "difference", "explain", "no idea",
              "what kind", "actually", "exactly"]
_ESPORTS = ["esports", "e sports", "esport", "competitive gaming", "pro gamer", "pro gamers", "professional gamer*",
            "valorant", "league of legends", "counter strike", "cs2", "csgo", "cs go", "fortnite", "overwatch",
            "rocket league", "dota", "dota 2", "apex legends", "call of duty", "street fighter", "smash bros",
            "gaming"]

ENTRIES = [
    {"id": "ent.game_aspects.board_game_balance",
     "any": _OWN_GAME + ["balance my game", "balanced game", "game balance", "game balanced", "made up a game",
                         "made up a card game", "made up a board game", "homemade game", "homemade card game",
                         "homemade board game", "invented a game", "invented a card game", "made a card game",
                         "make a card game", "making a card game", "design a card game", "designing a card game",
                         "created a game", "created a card game", "our own game", "my own game"],
     "also": [["balance*", "fair", "unfair", "always win*", "always wins", "overpowered", "first player",
               "advantage", "one player", "runaway leader", "same person", "every time", "keeps winning",
               "keep winning", "always winning", "one person", "same player"]],
     "answers": ["Run lots of playtests with different groups and note who wins and how: if one strategy, resource or "
                 "the first seat keeps coming out on top, raise its cost or cut its reward until several paths can "
                 "win. Common fixes are a small bonus for later players, a catch-up mechanic for whoever's behind, and"
                 " a cap on how many points one move can earn."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.game_aspects.board_game_design",
     "any": _OWN_GAME,
     "answers": ["Start with the one thing players do each turn and make that fun, then build a rough prototype "
                 "from index cards, paper and coins rather than polished art. Play it yourself, then with "
                 "friends, and cut whatever drags or confuses; most published games go through dozens of "
                 "playtests. When it works, print-on-demand sites like The Game Crafter can make a proper copy."],
     "ask": "What kind of game is it?",
     "weight": 0.05},
    {"id": "ent.game_aspects.publish_board_game",
     "any": ["publish*", "published", "kickstarter", "sell my game", "pitch my game", "pitch it"],
     "also": [_OWN_GAME + ["my board game", "my card game", "board game", "card game"]],
     "answers": ["There are two routes: pitch it to publishers, who take submissions through their websites and "
                 "meet designers at conventions like Gen Con and Essen Spiel, or self-publish, usually through a "
                 "Kickstarter campaign with a printer such as Panda or LongPack. Either way, a well-playtested "
                 "prototype, a one-page sell sheet and a short gameplay video matter more than finished art."],
     "ask": ""},
    {"id": "ent.game_aspects.board_game_storage",
     "any": ["board game*", "game boxes", "game box", "games collection", "game collection", "tabletop games",
             "game shelf", "game shelves"],
     "also": [["store", "storing", "storage", "organize*", "organise*", "shelf", "shelves", "shelving", "crushed",
               "crush", "space", "closet", "outgrow*", "messy", "keep them"]],
     "answers": ["Cube shelves like IKEA's Kallax fit most big-box games, and standing boxes on their side like "
                 "books stops heavy games crushing small ones underneath. Bag the pieces in small zip bags or "
                 "add an organizer insert so nothing rattles loose, and loop a rubber band or box strap around "
                 "upright boxes so the lids stay on."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.game_aspects.catan_strategy",
     "any": ["catan", "settlers of catan"],
     "also": [["win", "winning", "strategy", "strategies", "tips", "better", "good at", "tournament*", "prepare",
               "practice", "beat", "embarrass*", "improve"]],
     "answers": ["Start on spots touching a spread of resources and high-probability numbers, the 6s and 8s, and "
                 "lean on ore and wheat, since cities and development cards win most games. Build toward a port "
                 "that matches what you produce, trade often but never with the leader, and keep an eye on "
                 "longest road and largest army. For a tournament, quick online games on Colonist.io speed up "
                 "your decisions, and learn the event's rules on timers and trading."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.game_aspects.tournament_prep",
     "any": ["tournament", "tournaments", "championship*", "competition", "competitive event*"],
     "also": [["board game*", "card game*", "carcassonne", "ticket to ride", "scrabble", "monopoly",
               "magic the gathering", "pokemon cards", "warhammer", "game store", "tabletop"],
              ["prepare", "prep", "practice", "tips", "first", "embarrass*", "ready", "nervous", "improve",
               "get better", "advice", "expect"]],
     "answers": ["Read the event's rules first, including time limits and tie-breaks, then play as many games as "
                 "you can beforehand, online or at a game store's league night, to sharpen your openings and "
                 "speed. On the day, arrive early, keep score honestly and ask questions; tournament players "
                 "are usually welcoming to newcomers, and losing to stronger players is the fastest way to "
                 "improve."],
     "ask": ""},

    # Esports
    {"id": "ent.game_aspects.esports_go_pro",
     "any": _ESPORTS,
     "also": [["go pro", "become a pro", "turn pro", "become pro", "be a pro", "get noticed", "noticed", "scouted",
               "scout", "scouts", "recruit*", "get signed", "join a team", "join an esports team",
               "esports career", "gaming career", "career in esports", "for a living", "go professional",
               "turn professional", "become professional", "pro player", "pro team", "pro scene"]],
     "not": ["watch*", "streaming service*"],
     "answers": ["Young players usually get noticed by climbing into the top ranks of their game's ranked ladder, "
                 "entering amateur and open online tournaments, and streaming their matches or sharing highlight "
                 "videos. Joining a community, school or college team gets them in front of scouts, and many colleges "
                 "now offer esports scholarships. Pro leagues set minimum ages in the mid to late teens, so school "
                 "stays the backup plan."],
     "ask": "",
     "weight": 0.15},
    {"id": "ent.game_aspects.esports_pay",
     "any": ["esports", "e sports", "esport", "pro gamer", "pro gamers", "professional gamer*", "pro player*",
             "professional player*", "competitive gaming", "esports player*", "esports pro*"],
     "also": [["earn", "earns", "make", "paid", "pay", "salary", "salaries", "money", "income", "prize money",
               "how much"]],
     "not": ["make friends", "pay to win", "in game", "v bucks", "robux", "skins", "subscription*", "price",
             "cost", "buy"],
     "answers": ["Top esports pros earn a team salary plus prize money and sponsor and streaming income, and stars "
                 "in leagues like the LCK, LCS or Valorant Champions Tour can make several hundred thousand "
                 "dollars a year or more. Most players in lower tiers earn far less, often a modest salary or "
                 "just prize winnings, which is why streaming matters so much."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.game_aspects.esports_biggest_events",
     "any": ["esports", "e sports", "esport"],
     "also": [["biggest", "largest", "major", "majors", "best", "top", "famous", "important", "world championship*",
               "tournament*", "events", "event", "prize pool*", "watched"]],
     "not": ["go pro", "become a pro", "noticed", "career", "salary", "earn"],
     "answers": ["The biggest esports events are the League of Legends World Championship, Dota 2's The "
                 "International, Valorant Champions, the Counter-Strike Majors and the Esports World Cup in "
                 "Riyadh. The International's prize pool passed $40 million in 2021, and Worlds finals draw "
                 "millions of live viewers."],
     "ask": ""},

    # Game stories
    {"id": "ent.game_aspects.environmental_storytelling",
     "any": ["item description*", "environmental storytelling", "fragmented storytelling", "lore", "dark souls",
             "elden ring", "fromsoftware", "from software", "bloodborne", "hollow knight", "souls games",
             "hide their story", "hidden story", "hide the story", "cryptic"],
     "also": [["story", "stories", "plot", "lore", "narrative", "storytelling", "understand*", "explain*", "why",
               "make sense"]],
     "answers": ["That's environmental or fragmented storytelling: instead of cutscenes, the story is scattered "
                 "through item descriptions, ruined places and cryptic lines from characters. FromSoftware uses "
                 "it in Dark Souls and Elden Ring so curious players piece the lore together themselves, which "
                 "turns discovery into part of the game and leaves room for fan theories. Lore videos by "
                 "VaatiVidya on YouTube fill in what you missed."],
     "ask": "",
     "weight": 0.15},

    # What genre labels mean
    {"id": "ent.game_aspects.roguelike",
     "any": ["roguelike", "roguelikes", "rogue like", "rogue likes", "roguelite", "roguelites", "rogue lite",
             "rogue lites"],
     "also": [_GENRE_ASK + ["called", "call it", "calls it", "why is", "why are"]],
     "answers": ["A roguelike is a game where each run uses randomly generated levels and death is permanent, so "
                 "you start over every time and no two runs play the same. Roguelites, like Hades, The Binding of "
                 "Isaac and Dead Cells, let you keep some upgrades between runs so you slowly get stronger. The "
                 "name comes from Rogue, a 1980 dungeon crawler."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.game_aspects.metroidvania",
     "any": ["metroidvania", "metroidvanias"],
     "answers": ["A metroidvania is a 2D action game set in one big interconnected map, where new abilities, like "
                 "a double jump or dash, open paths you couldn't reach before, so you keep backtracking and "
                 "uncovering more. The name blends Metroid and Castlevania; Hollow Knight, Ori and the Blind "
                 "Forest and Dead Cells are great modern ones."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.game_aspects.soulslike",
     "any": ["soulslike", "soulslikes", "souls like", "souls likes", "souls game", "souls games"],
     "also": [_GENRE_ASK],
     "answers": ["A soulslike is a hard action RPG modeled on Dark Souls: tough, deliberate combat built on "
                 "stamina and dodging, bosses you learn by dying, checkpoints that respawn enemies, and lost "
                 "currency you must recover from where you died. Elden Ring, Sekiro, Lies of P and Hollow Knight "
                 "are well-loved examples."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.game_aspects.battle_royale",
     "any": ["battle royale", "battle royales"],
     "also": [_GENRE_ASK],
     "answers": ["A battle royale drops dozens of players, often 100, onto a map with no gear; they scavenge "
                 "weapons while a shrinking zone forces them together, and the last player or squad standing "
                 "wins. Fortnite, PUBG, Apex Legends and Call of Duty: Warzone made the genre huge."],
     "ask": ""},
    {"id": "ent.game_aspects.moba",
     "any": ["moba", "mobas"],
     "answers": ["MOBA stands for multiplayer online battle arena: two teams of five each control one hero with "
                 "special abilities, push down lanes guarded by towers, and try to destroy the other team's base. "
                 "League of Legends and Dota 2 are the giants, and both are major esports."],
     "ask": "",
     "weight": 0.2},
    {"id": "ent.game_aspects.mmorpg",
     "any": ["mmo", "mmos", "mmorpg", "mmorpgs"],
     "also": [_GENRE_ASK],
     "answers": ["An MMO, or massively multiplayer online game, is a persistent online world shared by thousands "
                 "of players at once; MMORPGs add role-playing, so you build a character, quest, join guilds "
                 "and team up for raids. World of Warcraft, Final Fantasy XIV and RuneScape are the best known."],
     "ask": ""},
    {"id": "ent.game_aspects.cozy_games",
     "any": ["cozy game", "cozy games", "cosy game", "cosy games", "wholesome games", "cozy gaming", "cosy gaming"],
     "also": [_GENRE_ASK],
     "answers": ["Cozy games are relaxing, low-pressure games about farming, crafting, decorating or befriending "
                 "neighbors, with no harsh fail states or timers pushing you. Stardew Valley, Animal Crossing, "
                 "Unpacking and A Short Hike are favorites."],
     "ask": ""},
    # More game asks
    {"id": "ent.game_aspects.multiple_endings",
     "any": ["multiple endings", "different endings", "alternate endings", "alternative endings", "branching",
             "true ending", "good ending", "bad ending", "secret ending", "best ending", "endings"],
     "also": [["game", "games", "gaming", "rpg", "rpgs", "playthrough*", "replay*", "mass effect", "witcher",
               "undertale", "detroit", "nier", "fallout", "baldur s gate", "choices", "choose your own"]],
     "not": ["movie*", "film*", "book*", "novel*", "show", "series", "nerve*", "pipe*", "plumb*"],
     "answers": ["Multiple endings make your choices matter: when the story branches on what you did, who you saved "
                 "or which side you took, the ending feels earned and gives you a reason to replay. Mass Effect, The "
                 "Witcher 3, Undertale, Detroit: Become Human and Baldur's Gate 3 are famous for it, and some games, "
                 "like NieR: Automata, hide a true ending you only reach after several playthroughs."],
     "ask": ""},
    {"id": "ent.game_aspects.card_sleeves",
     "any": ["sleeve", "sleeves", "sleeving", "sleeved", "card protector*", "toploader*", "top loader*"],
     "also": [["card", "cards", "deck", "decks", "board game*", "game", "games", "pokemon", "magic", "mtg",
               "yugioh", "yu gi oh", "trading card*", "tcg", "ccg", "collectible*"]],
     "not": ["shirt*", "dress*", "sweater*", "jacket*", "arm", "arms", "tattoo*", "record*", "vinyl", "album*",
             "laptop*", "phone*", "short sleeve*", "long sleeve*", "sleeveless", "coat*", "blouse*", "hoodie*"],
     "answers": ["Card sleeves are thin plastic covers that protect cards from shuffling wear, scuffs, spills and "
                 "bent corners, which matters most for games you shuffle a lot, like deck-builders, and for valuable "
                 "Pokemon or Magic cards. Check your game's card size first, since standard cards are about 63 x 88 "
                 "mm but many board games use smaller ones, and pick matte sleeves for easier shuffling; rigid "
                 "toploaders are for storing your best cards."],
     "ask": "",
     "weight": 0.1},
    {"id": "ent.game_aspects.teach_chess_kids",
     "any": ["chess"],
     "also": [["teach", "teaching", "learn", "learning", "start", "introduce", "get into", "how to play",
               "get started"],
              ["kid", "kids", "child", "children", "son", "daughter", "my boy", "my girl", "year old", "year olds",
               "grandkid*", "grandson", "granddaughter", "students", "nephew", "niece", "toddler*", "little one*"]],
     "answers": ["Teach one piece at a time with mini-games: start with pawn wars, just pawns, where the first to "
                 "reach the far side wins, then add a new piece each session until you can play a full game. Keep "
                 "games short, talk through your own moves out loud, and let them win sometimes. Most kids can learn "
                 "the moves around age 5 or 6, and free apps like ChessKid or Lichess add puzzles to keep it fun."],
     "ask": "How old are they?",
     "weight": 0.1},
    {"id": "ent.game_aspects.monopoly_strategy",
     "any": ["monopoly"],
     "also": [["strategy", "strategies", "win", "winning", "beat", "tactic*", "trick*", "best properties",
               "which properties", "best property", "which property", "best set", "best color*", "good at",
               "better at", "always win", "secret"]],
     "not": ["monopoly money", "antitrust", "company", "companies", "business*", "market*", "economics"],
     "answers": ["Grab the orange set, St. James Place, Tennessee and New York Avenues: it's landed on more than "
                 "almost any other because players leaving jail roll straight into it. Build to three houses on a "
                 "set as fast as you can, since the third house brings the biggest jump in rent, trade hard to "
                 "complete sets, and late in the game sit in jail to avoid paying rent."],
     "ask": "",
     "weight": 0.2},
]
