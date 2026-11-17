"""Games: video games by age, first games, co-op, relaxing and retro picks, record sellers, ratings
of the games kids ask about, VR, pro gamers' pay; board games for two, big groups and chess fans,
how the classics play and how long they take; trivia and game nights."""

_VIDEO = ["video game*", "videogame*", "gaming", "game console*", "games console*", "nintendo switch", "switch game*",
          "nintendo", "playstation", "ps5", "xbox", "pc game*", "computer game*", "mobile game*", "ipad game*",
          "tablet game*", "app game*", "console game*"]
_KID = ["year old", "years old", "kid", "kids", "child", "children", "son", "daughter", "toddler*", "preschool*",
        "little one*", "grandson", "granddaughter", "nephew", "niece"]
_SAFE = ["year old", "years old", "kid", "kids", "child", "children", "son", "daughter", "safe", "appropriate",
         "okay for", "ok for", "age", "too young", "old enough", "suitable", "allowed", "let my", "should i let"]
_BOARD = ["board game*", "card game*", "tabletop game*", "tabletop"]
_NOT_BOARD = ["board game*", "card game*", "tabletop", "dice", "puzzle*", "jigsaw*"]
_HOW_PLAY = ["how do you play", "how to play", "how do i play", "how does", "rules", "how do we play", "explain",
             "objective", "how do you win", "how does it work", "learn to play", "teach"]

ENTRIES = [
    # ---- video games for an age, a player or a mood ----
    {"id": "ent.games.young_kids",
     "any": _VIDEO,
     "also": [_KID],
     "not": _NOT_BOARD + ["screen time", "too much", "all day", "addict*", "limit*", "stop", "violent", "teen*",
                          "12 year old", "13 year old", "14 year old", "15 year old", "16 year old", "fortnite",
                          "roblox", "minecraft", "call of duty", "gta", "grand theft auto", "outdoor", "party",
                          "car", "road trip", "birthday", "learn*", "educational", "math*", "reading", "sport*",
                          "soccer", "football", "basketball", "baseball", "tennis", "game night", "family"],
     "answers": ["Great picks for young kids are Mario Kart 8 Deluxe with smart steering on, Super Mario Bros. Wonder, "
                 "Kirby and the Forgotten Land, Animal Crossing, the Lego games and Minecraft in creative mode. Look "
                 "for an E (Everyone) rating, and co-op games let you play right alongside them."],
     "ask": "Which console do you have?"},
    {"id": "ent.games.fortnite_age",
     "any": ["fortnite"],
     "also": [_SAFE],
     "answers": ["Fortnite is rated T (Teen) by the ESRB and 12 by PEGI: the violence is cartoonish with no blood, but "
                 "there's voice chat with strangers and steady pressure to buy V-Bucks. Many parents let 9 or "
                 "10-year-olds play with Epic's parental controls on, voice chat set to friends only and a spending "
                 "limit."]},
    {"id": "ent.games.roblox_age",
     "any": ["roblox"],
     "also": [_SAFE],
     "answers": ["Roblox is fine for most kids from about 8 with the parental controls on. The games are made by "
                 "other users, so quality varies, and chat with strangers and pressure to buy Robux are the main "
                 "risks. Set up a parent account, limit chat and spending, and play together at first."]},
    {"id": "ent.games.minecraft_age",
     "any": ["minecraft"],
     "also": [_SAFE + ["good for"]],
     "not": ["server*", "mod", "mods"],
     "answers": ["Yes, Minecraft is one of the best games for kids: it's rated E10+ by the ESRB and 7 by PEGI, and "
                 "creative mode lets them build freely with nothing to fight. The main risk is public servers with "
                 "strangers, so stick to single player or a friends-only Realm for younger kids."]},
    {"id": "ent.games.call_of_duty_age",
     "any": ["call of duty", "cod", "gta", "grand theft auto"],
     "also": [_SAFE],
     "answers": [lambda turn, ctx: (
         "Grand Theft Auto is rated M (17+) by the ESRB and 18 by PEGI for graphic violence, sex, drugs and constant "
         "swearing, so it isn't made for kids. Racing games like Forza Horizon or Mario Kart give the driving fun "
         "without the content."
         if turn.wordset & {"gta", "grand"} else
         "Call of Duty is rated M (17+) by the ESRB and 18 by PEGI for realistic blood, intense violence and strong "
         "language, and online lobbies have unfiltered voice chat. Most parents wait until about 15 or older; "
         "Fortnite or Splatoon are good shooters for younger kids.")]},
    {"id": "ent.games.first_game",
     "any": ["never played video games", "never played a video game", "first video game to", "new to gaming",
             "new to video games", "non gamer*", "never gamed", "start gaming", "getting into gaming",
             "get into gaming", "get into video games", "beginner video game*", "video games for beginners",
             "video game for beginners", "not a gamer", "first console"],
     "also": [["game", "games", "gaming", "gamer", "video game*", "console*"]],
     "not": _NOT_BOARD + ["what was the first", "first ever", "first video game ever", "invented", "history", "kid*",
                          "child*", "son", "daughter", "chess"],
     "answers": ["Start with something forgiving and fun: Mario Kart 8 Deluxe or Animal Crossing on the Switch, "
                 "Stardew Valley, Minecraft, or a short, lovely game like Unpacking or Journey. Puzzle games like "
                 "Tetris Effect and Portal 2 are great first picks too, and the Switch is the easiest console to "
                 "start on."],
     "ask": "Do you have a console, or would you play on a phone or PC?"},
    {"id": "ent.games.coop",
     "any": ["co op", "coop", "cooperative game*", "couch co op", "split screen", "games to play with my partner",
             "games to play with my boyfriend", "games to play with my girlfriend", "play with my partner",
             "play with my wife", "play with my husband", "play with my boyfriend", "play with my girlfriend",
             "games to play together", "game to play together", "multiplayer game*", "two player video game*",
             "2 player video game*", "games for couples", "game for couples"],
     "also": [["game", "games", "gaming", "video game*"]],
     "not": _NOT_BOARD,
     "answers": ["The best co-op games for two are It Takes Two and Split Fiction, which are built for pairs, plus "
                 "Overcooked 2, Stardew Valley, Unravel Two, Portal 2's co-op mode and Minecraft. For something "
                 "cozy, try Animal Crossing or the Lego games; for a challenge, Cuphead."],
     "ask": "Do you play on the same console or online?"},
    {"id": "ent.games.best_selling",
     "any": ["best selling", "best seller", "most sold", "sold the most", "most copies", "biggest selling",
             "top selling", "most popular game of all time", "most popular video game of all time",
             "most played game", "most played video game"],
     "also": [["game", "games", "video game*", "console", "consoles"]],
     "not": _NOT_BOARD,
     "answers": ["Minecraft is the best-selling video game of all time, with over 300 million copies sold, followed by "
                 "Grand Theft Auto V at around 220 million, then Tetris, Wii Sports and Mario Kart 8. The best-selling "
                 "console ever is the PlayStation 2, at about 160 million."]},
    {"id": "ent.games.retro",
     "any": ["retro gaming", "retro game*", "old games", "old school games", "retro console*", "vintage games",
             "older games", "emulat*", "classic video game*", "classic console*", "nes", "snes", "n64",
             "sega genesis", "game boy"],
     "also": [["start", "starting", "get into", "begin*", "where", "how", "best", "recommend*", "collect*", "play",
               "interested"]],
     "not": _NOT_BOARD,
     "answers": ["The easiest start is a mini console like the SNES Classic or Sega Genesis Mini, or Nintendo Switch "
                 "Online, which includes NES, SNES, N64 and Game Boy libraries. Must-plays are Super Mario World, "
                 "Zelda: A Link to the Past, Sonic 2, Super Metroid and Street Fighter II, and original cartridges "
                 "are fun to collect, though prices have climbed."],
     "ask": "Which era or console do you remember most?"},
    {"id": "ent.games.relaxing",
     "any": ["relaxing game*", "relaxing video game*", "cozy game*", "cosy game*", "chill game*", "calming game*",
             "peaceful game*", "wholesome game*", "low stress game*", "stress free game*", "games to relax",
             "game to relax", "games to unwind", "game to unwind", "laid back game*", "cozy video game*"],
     "not": _NOT_BOARD + ["watch*"],
     "weight": 0.1,
     "answers": ["Top relaxing games are Stardew Valley, Animal Crossing: New Horizons, Unpacking, A Short Hike, "
                 "Spiritfarer, PowerWash Simulator and Minecraft in creative mode. They have no timers or fail "
                 "states, so you can play at your own pace."],
     "ask": "Which console or platform do you play on?"},
    {"id": "ent.games.mario",
     "any": ["mario", "super mario"],
     "also": [["how old", "age", "first game", "first appear*", "created", "invented", "who made", "who created",
               "when was", "last name", "real name", "birthday", "plumber"]],
     "not": ["mario kart", "mario party"],
     "answers": ["Mario first appeared in Donkey Kong in 1981, created by Shigeru Miyamoto, so the character is over "
                 "40 years old, though Nintendo has said Mario himself is meant to be about 24 or 25. His full name, "
                 "the 2023 movie confirms, is Mario Mario."]},
    {"id": "ent.games.pro_gamer_pay",
     "any": ["pro gamer*", "professional gamer*", "esports player*", "esport player*", "esports", "esport",
             "e sports", "gamers", "streamers"],
     "also": [["money", "paid", "earn", "earns", "salary", "salaries", "income", "make a living", "pay", "rich"]],
     "weight": 0.2,
     "answers": ["Pro gamers earn from team salaries (top League of Legends and Counter-Strike players make six "
                 "figures or more), tournament prize money, sponsorships, and streaming on Twitch or YouTube, which "
                 "is often the biggest earner. Only a tiny fraction make a living, and most are signed in their late "
                 "teens."]},
    {"id": "ent.games.vr_headset",
     "any": ["vr", "virtual reality", "vr headset*", "meta quest", "oculus", "quest 3"],
     "also": [["headset*", "which", "what should i get", "buy", "best", "get started", "recommend*", "start*",
               "worth it", "worth"]],
     "answers": ["For most people the Meta Quest 3, or the cheaper Quest 3S, is the best start: it's wireless, needs no "
                 "PC, and has the biggest library, from Beat Saber to Walkabout Mini Golf. PlayStation VR2 suits PS5 "
                 "owners, and Apple Vision Pro is a premium headset more for movies and apps than games."]},
    # ---- board, card and party games ----
    {"id": "ent.games.family_games",
     "any": ["game", "games"],
     "also": [["family", "families", "all ages", "kids and adults", "whole family", "adults and kids",
               "grandparents and kids", "family game night"]],
     "not": _VIDEO + ["video", "online", "app", "apps", "phone", "ipad", "tablet", "sport*", "soccer", "football",
                      "basketball", "baseball", "watch", "watching", "outdoor*", "backyard", "yard", "lawn",
                      "road trip", "car", "beach", "pool", "reunion"],
     "weight": 0.1,
     "answers": ["Family favorites that work from about age 6 to grandparents are Uno, Ticket to Ride: First Journey, "
                 "Sushi Go!, Dixit, Jenga, Pictionary and Guess Who?, and older kids love Codenames, Ticket to Ride "
                 "and Exploding Kittens. Charades needs nothing at all."],
     "ask": "How old are the youngest players?"},
    {"id": "ent.games.two_player_board",
     "any": ["two player*", "2 player*", "for two", "for 2", "two people", "for a couple", "couples",
             "me and my partner", "for two players", "just the two of us", "two of us"],
     "also": [_BOARD],
     "answers": ["Great two-player board games are Patchwork, 7 Wonders Duel, Jaipur, Lost Cities, Codenames: Duet, "
                 "Splendor and the co-op Sky Team, plus classics like chess, Scrabble and backgammon. Carcassonne and "
                 "Ticket to Ride also play brilliantly with just two."],
     "ask": "Do you like strategy or something lighter?"},
    {"id": "ent.games.big_group",
     "any": ["big group", "large group", "lots of people", "many people", "group of adults", "group of friends",
             "10 people", "12 people", "15 people", "20 people", "a crowd", "big crowd", "group of 10",
             "group of people"],
     "also": [["game", "games"]],
     "not": _VIDEO + ["sport*", "soccer", "football", "basketball", "outdoor*", "kids", "children", "team building",
                      "icebreaker*", "work", "office", "coworkers"],
     "answers": ["For a big group of adults, try Codenames, Wavelength, Telestrations, Werewolf or Mafia, Just One, "
                 "Cards Against Humanity, or a Jackbox Party Pack that everyone plays on their phones. Charades and "
                 "Two Truths and a Lie need nothing at all."]},
    {"id": "ent.games.like_chess",
     "any": ["like chess", "likes chess", "love chess", "loves chess", "similar to chess", "chess fan*",
             "chess player*", "games like chess", "alternative to chess", "alternatives to chess", "besides chess",
             "other than chess", "enjoy chess", "enjoys chess"],
     "answers": ["If you love chess, try Go, the ancient game of surrounding territory, or modern abstract games like "
                 "Hive, Santorini, Onitama and Azul. Shogi, Japanese chess where captured pieces switch sides, and "
                 "Twilight Struggle, a tense two-player Cold War game, are deeper picks."]},
    {"id": "ent.games.catan",
     "any": ["catan", "settlers of catan"],
     "also": [_HOW_PLAY + ["how long", "worth", "good for", "what is"]],
     "answers": ["In Catan, 3 or 4 players build settlements on an island of hex tiles; each dice roll gives wood, "
                 "brick, sheep, wheat or ore to anyone whose settlement touches that number, and you trade and spend "
                 "them on roads, settlements and cities. First to 10 victory points wins, in about 60 to 90 minutes."]},
    {"id": "ent.games.monopoly",
     "any": ["monopoly"],
     "also": [_HOW_PLAY + ["how long", "last", "take", "hours", "end", "finish", "forever"]],
     "not": ["antitrust", "economics", "market", "company", "companies", "business"],
     "answers": [lambda turn, ctx: (
         "A game of Monopoly usually takes two to four hours, and house rules like cash on Free Parking or skipping "
         "the auctions are what drag it out. Play by the official rules, or set a timer and count up everyone's "
         "money and property at the end, and it fits in about 90 minutes."
         if turn.wordset & {"long", "last", "lasts", "take", "takes", "hours", "forever", "end", "finish"} else
         "In Monopoly you roll two dice to move around the board, buy the properties you land on and charge rent "
         "to anyone who lands there. Own a full color set to build houses and hotels, collect $200 each time you "
         "pass Go, and the last player who isn't bankrupt wins.")]},
    {"id": "ent.games.uno",
     "any": ["uno"],
     "also": [_HOW_PLAY],
     "answers": ["In Uno, each player starts with 7 cards and plays one that matches the top card of the discard pile "
                 "by color or number, or an action card like Skip, Reverse, Draw Two or a Wild. If you can't play, "
                 "draw a card; shout \"Uno!\" when you're down to one, and the first to empty their hand wins."]},
    {"id": "ent.games.scrabble",
     "any": ["scrabble"],
     "also": [_HOW_PLAY + ["score*", "points"]],
     "answers": ["In Scrabble, each player draws 7 letter tiles and takes turns building words that connect to those "
                 "already on the board, crossword style. Each letter has a point value, colored squares double or "
                 "triple a letter or word, and using all 7 tiles in one turn earns a 50-point bonus. Highest score "
                 "when the tiles run out wins."]},
    {"id": "ent.games.clue",
     "any": ["clue board game", "game of clue", "play clue", "playing clue", "cluedo", "the game clue",
             "clue the board game", "rules of clue", "rules for clue", "board game clue"],
     "answers": ["In Clue (Cluedo), one suspect, weapon and room card are hidden in an envelope, and players move "
                 "from room to room making suggestions like \"Colonel Mustard in the library with the rope.\" Other "
                 "players secretly show a card that disproves it, and the first to name all three correctly wins."]},
    {"id": "ent.games.risk",
     "any": ["risk board game", "game of risk", "play risk", "playing risk", "risk the board game", "board game risk",
             "rules of risk", "rules for risk", "the game risk"],
     "answers": ["In Risk, 2 to 6 players spread armies across a world map of 42 territories, then take turns adding "
                 "troops, attacking neighboring territories with dice rolls and moving forces. Holding a whole "
                 "continent earns extra armies each turn, and the goal is to conquer the world, which can take "
                 "several hours."]},
    {"id": "ent.games.ticket_to_ride",
     "any": ["ticket to ride"],
     "also": [_HOW_PLAY + ["how long", "worth", "good for", "what is"]],
     "answers": ["In Ticket to Ride, 2 to 5 players collect colored train cards and spend them to claim railway routes "
                 "between cities on a map, scoring points for each route and for completing secret destination "
                 "tickets. It's easy to learn, takes about 45 to 60 minutes, and is one of the best gateway board "
                 "games."]},
    {"id": "ent.games.codenames",
     "any": ["codenames", "code names"],
     "also": [_HOW_PLAY + ["how long", "worth", "good for", "what is"]],
     "answers": ["In Codenames, two teams face a grid of 25 word cards; each team's spymaster gives one-word clues with "
                 "a number, like \"ocean, 2\", to get teammates to pick their team's secret words while avoiding the "
                 "other team's words and the assassin. It plays 4 to 8 or more in about 15 minutes."]},
    # ---- trivia and game nights ----
    {"id": "ent.games.trivia_night",
     "any": ["trivia night*", "trivia party", "quiz night*", "pub quiz*", "host trivia", "hosting trivia",
             "host a quiz", "hosting a quiz", "trivia game night", "trivia contest*", "run a quiz", "host a trivia",
             "hosting a trivia", "trivia evening", "quiz evening", "family quiz", "trivia at home", "quiz at home"],
     "not": ["categor*", "topics", "round ideas", "questions for"],
     "answers": ["Plan five or six rounds of ten questions on mixed themes (general knowledge, music, movies, "
                 "geography, a picture round), and keep teams to four to six people. Write questions with one clear "
                 "answer, mix easy and hard, have a tiebreaker ready, and offer a small prize or just bragging "
                 "rights."],
     "ask": "How many people are you expecting?"},
    {"id": "ent.games.trivia_categories",
     "any": ["trivia categor*", "quiz categor*", "trivia topics", "quiz rounds", "trivia rounds", "quiz topics",
             "categories for a quiz", "categories for trivia", "trivia round ideas", "quiz round ideas",
             "categories for a pub quiz", "categories for a trivia night", "good trivia categor*"],
     "answers": ["Crowd-pleasing categories are general knowledge, movies and TV, music (name that tune), geography, "
                 "history, science, sports, food and drink, famous faces as a picture round, and a themed round for "
                 "the occasion. Mixing easy and hard rounds keeps every team in the game."]},
    {"id": "ent.games.game_night_plan",
     "any": ["game night*", "games night*", "board game night*", "board game party"],
     "also": [["plan", "planning", "host", "hosting", "organize", "organise", "throw", "tips", "how do i", "set up",
               "run", "ideas"]],
     "not": ["family", "kids", "children", "all ages", "snack*", "food", "eat", "serve", "drinks"],
     "answers": ["Pick two or three games of different lengths, like a quick party game such as Codenames to warm up "
                 "and a longer one like Catan, and learn the rules beforehand so you can teach each in five minutes. "
                 "Keep snacks easy and not greasy, and plan for six to eight people around one table."],
     "ask": "How many people are coming?"},
    {"id": "ent.games.game_night_snacks",
     "any": ["game night*", "games night*", "board game night*", "board game party", "poker night*", "trivia night*"],
     "also": [["snack*", "food", "eat", "serve", "drinks", "menu", "nibbles"]],
     "answers": ["Pick snacks you can eat one-handed that won't grease the cards: popcorn, pretzels, veggies and dip, "
                 "sliders, pigs in a blanket, a cheese and charcuterie board, and cookies or brownies. Set them on a "
                 "side table so the game stays clear."]},
]
