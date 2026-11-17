"""Lists of a kind with a qualifier: "good board games for adults", "popular open-world games", "shows with
short episodes", "superhero movies", "EDM festivals", "theme parks in Europe", "card games for two".
The plain lists (pybot/knowledge/lists/entertainment.py) answer the asks that name no qualifier, and the
hobby_talk first-board-games answer the beginner ones. Qualifiers other entries already answer are left
out: family and two-player board games and big groups' party games (games.py), games by platform, cozy and
retro games (picks.py, games.py), TV by genre (picks.py), films by decade, place or country (movie_lists.py).

Each entry needs its kind word and a list word, and its first matching row (most specific first) answers."""

# Words that make it a list or pick ask.
_LISTY = ["good", "best", "popular", "great", "top", "fun", "favorite*", "favourite*", "recommend*", "suggest*",
          "ideas", "some", "any", "which", "what are", "should i", "worth", "try", "famous", "biggest", "must see",
          "must watch", "must play", "options", "examples", "list", "classic", "new", "know", "what is a", "what is an",
          "can you recommend", "we can play", "to play", "to watch"]
# Asks about the kind, not for examples of it.
_NOT_ABOUT = ["good for you", "good for your", "good for the brain", "good for health", "good for mental", "bad for", "benefit*", "help with", "improve", "addict*", "too much", "how do i", "how to",
              "how can i", "learn", "teach", "history of", "why do", "why are", "difference between", "invented",
              "rules of", "near me", "tonight", "right now", "this weekend", "tickets", "on netflix", "on hulu",
              "on disney", "on prime", "on max", "on hbo"]

_BOARD = [
    (("cooperative", "co op", "coop", "work together", "team up"),
     "The best cooperative board games are Pandemic, Forbidden Island and The Crew, plus Spirit Island, Gloomhaven and "
     "Horrified for longer sessions; Hanabi and The Mind are quick card co-ops where the whole table wins or loses "
     "together."),
    (("legacy", "campaign"),
     "Legacy games change permanently as you play through a campaign: Pandemic Legacy: Season 1 is the most loved, "
     "with Gloomhaven, Risk Legacy, Betrayal Legacy and Clank! Legacy close behind."),
    (("deck building", "deckbuilding", "deck builder*"),
     "Top deck-building games are Dominion, which started the genre, Star Realms, Clank!, Ascension, Aeon's End and "
     "Dune: Imperium, which mixes in worker placement."),
    (("solo", "single player", "one player", "1 player", "by myself", "on my own", "alone"),
     "Great solo board games are Wingspan, Spirit Island, Terraforming Mars, Mage Knight, Arkham Horror: The Card "
     "Game and Under Falling Skies, and most co-op games play well solo too."),
    (("word game*", "word board game*", "spelling", "words"),
     "Great word games are Scrabble, Bananagrams, Boggle, Codenames, Upwords, Just One and Taboo, and Bananagrams "
     "travels well since it's just a pouch of tiles."),
    (("trivia",),
     "Popular trivia board games are Trivial Pursuit, Wits & Wagers, where you bet on the answers so nobody needs to "
     "know them, Timeline, Smart Ass and Cranium."),
    (("quick", "short", "fast", "filler", "15 minute*", "20 minute*", "30 minute*", "under an hour"),
     "Quick games that play in 15 to 30 minutes are Sushi Go!, Love Letter, Kingdomino, Coup, Skull, The Mind and "
     "Just One, and all of them teach in a few minutes."),
    (("strategy", "strategic", "heavy", "complex", "thinky", "challenging", "serious gamers"),
     "Catan and Ticket to Ride are the classic gateway strategy games, Splendor and Azul are light and quick, and "
     "Wingspan, Terraforming Mars, Scythe and Brass: Birmingham are the deeper favorites."),
    (("little kids", "young kids", "toddler*", "preschool*", "for kids", "for children", "kids", "children", "year old",
      "years old", "my son", "my daughter"),
     "For young kids (4 to 7), try Outfoxed!, Hoot Owl Hoot!, Spot It!, Rhino Hero and Dragomino, plus Candy Land and "
     "Chutes and Ladders; from about 8, Ticket to Ride: First Journey, Labyrinth, Sleeping Queens and Blokus are big "
     "hits."),
    (("for adults", "adults", "grown ups", "adult"),
     "For adults, try Wingspan, Terraforming Mars, Scythe or 7 Wonders for strategy, and Codenames, Wavelength or "
     "Decrypto for a lively group; Cards Against Humanity and Exploding Kittens are the cheeky party picks."),
    (("classic*", "old school", "traditional", "everyone knows"),
     "Classic board games everyone knows are Monopoly, Scrabble, Clue, Risk, chess, checkers, backgammon, Trivial "
     "Pursuit, Sorry! and The Game of Life, and Catan and Ticket to Ride are the modern classics."),
    (("large group*", "big group*", "lots of people", "many players", "10 people", "8 people", "party"),
     "For big groups, try Codenames, Wavelength, Just One, Telestrations, Decrypto and Monikers, which play 6 to 12 or "
     "more, and Werewolf or The Resistance: Avalon for social deduction with 5 to 10 players."),
]

_GAME_GENRES = [
    (("open world",),
     "The best open-world games are The Legend of Zelda: Breath of the Wild and Tears of the Kingdom, Elden Ring, Red "
     "Dead Redemption 2, The Witcher 3, Grand Theft Auto V, Ghost of Tsushima and Horizon Forbidden West."),
    (("battle royale*",),
     "Popular battle royales are Fortnite, Apex Legends, Call of Duty: Warzone, PUBG: Battlegrounds and Fall Guys for "
     "something sillier, and Fortnite, Apex and Warzone are free to play."),
    (("shooter*", "fps", "first person shooter*", "shooting game*", "gun game*"),
     "Popular shooters are Call of Duty, Fortnite and Apex Legends, Valorant and Counter-Strike 2 for tactical team "
     "play, Overwatch 2, Halo Infinite and Destiny 2, and Doom Eternal for a single-player blast."),
    (("mmo*", "mmorpg*", "massively multiplayer"),
     "The biggest MMOs are World of Warcraft, Final Fantasy XIV (with a generous free trial), The Elder Scrolls "
     "Online, Guild Wars 2, Old School RuneScape and Black Desert Online."),
    (("rpg", "rpgs", "role playing", "roleplaying", "jrpg*"),
     "Top role-playing games are Baldur's Gate 3, The Witcher 3, Elden Ring, Skyrim, Final Fantasy VII Remake and "
     "Rebirth, Persona 5, Mass Effect, and Pokémon for younger players."),
    (("platformer*", "platforming", "platform game*"),
     "The best platformers are Super Mario Odyssey and Super Mario Bros. Wonder, Celeste, Hollow Knight, Astro Bot, "
     "Rayman Legends, Ori and the Blind Forest, and the Crash Bandicoot N. Sane Trilogy."),
    (("roguelike*", "roguelite*", "rogue like*", "rogue lite*"),
     "Great roguelikes are Hades and Hades II, Slay the Spire, The Binding of Isaac, Dead Cells, Balatro, Vampire "
     "Survivors and Returnal."),
    (("indie", "indies", "indie game*"),
     "Much-loved indie games are Stardew Valley, Hades, Hollow Knight, Celeste, Undertale, Balatro, Among Us, "
     "Terraria, Cuphead and Outer Wilds."),
    (("fighting game*", "fighters", "fighting"),
     "Popular fighting games are Super Smash Bros. Ultimate, Street Fighter 6, Tekken 8, Mortal Kombat 1, Guilty Gear "
     "Strive and Dragon Ball FighterZ."),
    (("survival",),
     "Top survival games are Minecraft, Valheim, Subnautica, Sons of the Forest, Don't Starve Together, Rust, "
     "Grounded and 7 Days to Die."),
    (("sandbox", "building game*", "build things", "creative"),
     "Great sandbox and building games are Minecraft, Terraria, Roblox, No Man's Sky, Cities: Skylines and LEGO "
     "Fortnite."),
    (("simulation", "simulator*", "sim game*", "sims", "life sim*", "farming", "city builder*"),
     "Popular sims are The Sims 4, Stardew Valley and Animal Crossing for life and farming, Cities: Skylines for city "
     "building, Microsoft Flight Simulator, Euro Truck Simulator 2, Planet Zoo and PowerWash Simulator."),
]

# Qualifiers that only mean video games next to a video game word ("strategy" board games, "horror" films).
_GAME_AMBIGUOUS = [
    (("story", "stories", "storyline*", "narrative", "plot"),
     "Games with great stories are The Last of Us Parts I and II, Red Dead Redemption 2, God of War (2018), Mass "
     "Effect, The Witcher 3, Life Is Strange, Disco Elysium and Baldur's Gate 3."),
    (("horror", "scary", "creepy"),
     "Top horror games are Resident Evil 4 and Resident Evil Village, the Silent Hill 2 remake, Dead Space, Alan Wake "
     "2, Outlast, Five Nights at Freddy's, and Phasmophobia to play with friends."),
    (("racing", "driving", "car game*", "race"),
     "Great racing games are Mario Kart 8 Deluxe for fun with friends, Forza Horizon 5 for open-world driving, Gran "
     "Turismo 7 and Forza Motorsport for realism, and the yearly F1 games for Formula 1 fans."),
    (("strategy", "strategic", "tactics", "tactical", "rts"),
     "Top strategy games are Civilization VI and VII, Age of Empires II and IV, StarCraft II, XCOM 2, Crusader Kings "
     "III, Total War: Warhammer III and Into the Breach."),
    (("puzzle*", "brain game*", "logic"),
     "Great puzzle games are Portal 2, Tetris Effect, The Witness, Baba Is You, Monument Valley, Return of the Obra "
     "Dinn and the Professor Layton series."),
    (("online", "multiplayer", "with friends online", "play online"),
     "Popular online games are Fortnite, Minecraft, Roblox, Call of Duty, Apex Legends, Valorant, League of Legends, "
     "Rocket League and Among Us, and Fortnite, Apex, Valorant, League of Legends and Rocket League are free to play."),
    (("teen*", "13 year old*", "14 year old*", "15 year old*", "16 year old*"),
     "Teens love Fortnite, Minecraft, Roblox, Rocket League, Apex Legends, Marvel's Spider-Man 2, Mario Kart and EA "
     "Sports FC, and Rocket League and Mario Kart are rated E for Everyone."),
    (("for adults", "adults", "grown ups", "mature"),
     "Great games for adults are Red Dead Redemption 2, The Last of Us, God of War, Elden Ring, Baldur's Gate 3 and "
     "Cyberpunk 2077 for big stories, and Stardew Valley, It Takes Two and Mario Kart for something lighter."),
]

_TV = [
    (("short episode*", "short shows", "30 minute*", "half hour", "quick episode*", "20 minute*"),
     "Shows with short episodes of about 20 to 30 minutes are Abbott Elementary, Brooklyn Nine-Nine, Schitt's Creek, "
     "Fleabag, What We Do in the Shadows, Only Murders in the Building and The Bear, and Bluey episodes are just 7 "
     "minutes."),
    (("limited series", "mini series", "miniseries", "one season", "single season"),
     "Great limited series are Chernobyl, The Queen's Gambit, Band of Brothers, Mare of Easttown, Adolescence, Baby "
     "Reindeer, Normal People and Beef."),
    (("british", "uk shows", "english shows", "bbc"),
     "Great British shows are Fleabag, The Office (UK), Sherlock, Peaky Blinders, Doctor Who, Downton Abbey, Line of "
     "Duty, Slow Horses, The Crown and The Great British Bake Off."),
    (("whole family", "all ages", "the family", "family friendly", "with my family", "family"),
     "Shows the whole family can enjoy are Bluey (adults love it too), The Great British Bake Off, Avatar: The Last "
     "Airbender, Gravity Falls, The Mandalorian, Planet Earth and Percy Jackson and the Olympians."),
    (("teenager*", "teens", "teen", "for my teen*", "high school*"),
     "Popular shows with teens are Stranger Things, Wednesday, Heartstopper, Never Have I Ever, Outer Banks, The Summer "
     "I Turned Pretty, Avatar: The Last Airbender and One Piece, with Euphoria for older teens."),
    (("couple*", "my partner", "my boyfriend", "my girlfriend", "my husband", "my wife", "together"),
     "Shows couples love bingeing together are Ted Lasso, The White Lotus, Only Murders in the Building, Severance, The "
     "Good Place, Schitt's Creek, The Bear and Mr. & Mrs. Smith."),
]

_FILMS = [
    (("superhero*", "super hero*", "comic book*", "marvel", "dc movies", "dc films"),
     "The best superhero movies are The Dark Knight, Avengers: Endgame, Spider-Man: Into the Spider-Verse, Black "
     "Panther, Iron Man, Logan, Guardians of the Galaxy, Wonder Woman and The Incredibles."),
    (("mystery", "mysteries", "whodunit*", "detective*", "murder mystery"),
     "Great mystery movies are Knives Out and Glass Onion, Gone Girl, Zodiac, Se7en, Prisoners, Murder on the Orient "
     "Express, Chinatown, The Usual Suspects and Shutter Island."),
    (("fantasy",),
     "Top fantasy movies are The Lord of the Rings trilogy, the Harry Potter films, Pan's Labyrinth, The Princess "
     "Bride, Spirited Away, Stardust, The Wizard of Oz and Dungeons & Dragons: Honor Among Thieves."),
    (("animated", "animation", "cartoon*"),
     "The best animated movies are Spirited Away, Spider-Man: Into the Spider-Verse, Toy Story, Up, WALL-E, Coco, "
     "Inside Out, Your Name, The Lion King and How to Train Your Dragon."),
    (("western*", "cowboy*"),
     "Classic westerns include The Good, the Bad and the Ugly, Once Upon a Time in the West, Unforgiven, True Grit, "
     "The Searchers and High Noon, and modern favorites are Django Unchained and The Power of the Dog."),
    (("crime", "gangster*", "mafia", "mob"),
     "Great crime movies are The Godfather, Goodfellas, Pulp Fiction, The Departed, Heat, Scarface, No Country for Old "
     "Men and Reservoir Dogs."),
    (("based on book*", "based on a book", "based on novels", "book adaptation*", "from books", "adapted from"),
     "Great films based on books include The Lord of the Rings, Harry Potter, The Godfather, To Kill a Mockingbird, "
     "The Shawshank Redemption (from a Stephen King novella), Gone Girl, The Hunger Games, Dune and Little Women."),
    (("teenager*", "teens", "teen", "for my teen*", "high school*"),
     "Popular movies with teens are Spider-Man: Across the Spider-Verse, The Hunger Games, Mean Girls, The Breakfast "
     "Club, Top Gun: Maverick, Dune, Enola Holmes and the Marvel films."),
    (("franchise*", "film series", "movie series", "saga*", "trilog*"),
     "The biggest film franchises are the Marvel Cinematic Universe, Star Wars, Harry Potter, James Bond, Jurassic "
     "Park, Fast & Furious, The Lord of the Rings, Mission: Impossible, Toy Story and Despicable Me, and the MCU is "
     "the highest-grossing of all, at about $30 billion."),
]

_FESTIVALS = [
    (("edm", "electronic", "dance music", "techno", "house music", "rave*"),
     "The biggest electronic music festivals are Tomorrowland in Belgium, Electric Daisy Carnival (EDC) in Las Vegas, "
     "Ultra in Miami, Creamfields in England, Sónar in Barcelona and Awakenings in the Netherlands."),
    (("rock", "metal", "punk"),
     "Top rock and metal festivals are Download in England, Wacken Open Air in Germany, Hellfest in France, Rock in "
     "Rio in Brazil and Rock am Ring in Germany, and Louder Than Life and Aftershock in the US."),
    (("country",),
     "The biggest country music festivals are Stagecoach in California, CMA Fest in Nashville, Country Thunder in "
     "Arizona and Wisconsin, Watershed in Washington state and C2C: Country to Country in London."),
    (("jazz", "blues"),
     "Famous jazz festivals are the Montreux Jazz Festival in Switzerland, the New Orleans Jazz & Heritage Festival, "
     "the Newport Jazz Festival in Rhode Island, the Monterey Jazz Festival and North Sea Jazz in Rotterdam."),
    (("hip hop", "rap"),
     "Top hip-hop festivals are Rolling Loud in Miami and other cities, Wireless in London, Summer Smash in Chicago "
     "and Openair Frauenfeld in Switzerland, the biggest in Europe."),
    (("in europe", "european", "europe"),
     "Top European music festivals are Glastonbury in England, Tomorrowland in Belgium, Primavera Sound in Barcelona, "
     "Roskilde in Denmark, Sziget in Budapest, Rock Werchter in Belgium and Exit in Serbia."),
    (("in the uk", "in england", "uk", "british", "in britain"),
     "The UK's biggest music festivals are Glastonbury, Reading and Leeds, Download, Wireless, Isle of Wight, "
     "Creamfields and Boardmasters, and Glastonbury tickets sell out within an hour."),
    (("in the us", "in the usa", "in america", "american", "usa", "united states"),
     "The biggest US music festivals are Coachella and Stagecoach in California, Lollapalooza in Chicago, Bonnaroo in "
     "Tennessee, Austin City Limits, Governors Ball in New York, EDC Las Vegas and Milwaukee's Summerfest, the largest "
     "by attendance."),
]

_PARKS = [
    (("little kids", "young kids", "toddler*", "small kids", "young children", "preschool*", "little ones"),
     "For young kids, the Legoland parks, Disney's Magic Kingdom, Sesame Place, Peppa Pig Theme Park in Florida and "
     "Texas, Dollywood and Efteling in the Netherlands are favorites, with lots of gentle rides and shorter lines."),
    (("thrill*", "roller coaster*", "coasters", "adrenaline", "scary rides"),
     "For thrills, Cedar Point in Ohio, the Roller Coaster Capital of the World, Six Flags Magic Mountain in California, "
     "which has the most coasters, Kings Island, Busch Gardens, Carowinds, Europa-Park in Germany and Fuji-Q Highland "
     "in Japan top most lists."),
    (("in europe", "european", "europe"),
     "Top European theme parks are Disneyland Paris, Europa-Park in Germany, often voted the world's best, Efteling in "
     "the Netherlands, PortAventura in Spain, Gardaland in Italy, Tivoli Gardens in Copenhagen and Alton Towers in "
     "England."),
    (("in asia", "asia", "japan", "tokyo", "korea", "china"),
     "Asia's biggest theme parks are Tokyo Disneyland and DisneySea, Universal Studios Japan in Osaka with Super "
     "Nintendo World, Shanghai Disneyland, Hong Kong Disneyland, Everland and Lotte World in South Korea, and Universal "
     "Studios Singapore."),
    (("in florida", "florida", "orlando"),
     "Florida's big theme parks are Walt Disney World (Magic Kingdom, EPCOT, Hollywood Studios and Animal Kingdom) and "
     "Universal Orlando (Universal Studios, Islands of Adventure and Epic Universe), plus SeaWorld, Busch Gardens Tampa "
     "and Legoland Florida."),
    (("in california", "california", "los angeles", "socal"),
     "California's top theme parks are Disneyland and Disney California Adventure in Anaheim, Universal Studios "
     "Hollywood, Knott's Berry Farm, Six Flags Magic Mountain, Legoland California and SeaWorld San Diego."),
    (("in the us", "in the usa", "in america", "american", "united states"),
     "The most popular US theme parks are Disney's Magic Kingdom and EPCOT and Universal Orlando in Florida, Disneyland "
     "in California, Cedar Point in Ohio, Six Flags Magic Mountain, Busch Gardens, Dollywood and Knott's Berry Farm."),
]

_CARDS = [
    (("two player*", "2 player*", "for two", "two people", "2 people", "couple*", "my partner"),
     "Great two-player card games are Gin Rummy, Cribbage, Speed and War for classics, plus Lost Cities, Jaipur, Star "
     "Realms, The Fox in the Forest and Schotten Totten for modern picks."),
    (("solo", "one player", "by myself", "alone", "single player"),
     "For one player, there's Solitaire (Klondike), FreeCell, Spider Solitaire, Pyramid and Golf, or a modern solo "
     "card game like Friday or Onirim."),
    (("for kids", "kids", "children", "year old*", "family"),
     "Great card games for kids are Go Fish, Crazy Eights, Old Maid, War, Slapjack and Uno, plus Spot It!, Sleeping "
     "Queens and Exploding Kittens once they're a bit older."),
    (("for adults", "adults", "grown ups"),
     "For adults, try poker, Spades, Hearts, Euchre, bridge and rummy, or party picks like Cards Against Humanity, "
     "Exploding Kittens and The Game of Things."),
]

_ESPORTS = [
    (("players", "pros", "pro players", "gamers"),
     "Famous esports players include Faker (League of Legends), s1mple and ZywOo (Counter-Strike), N0tail (Dota 2, a "
     "two-time The International winner), Bugha (the 2019 Fortnite World Cup champion) and TenZ (Valorant)."),
    (("team", "teams", "organizations", "orgs"),
     "The best-known esports teams are T1, home of League of Legends legend Faker, Natus Vincere (NAVI), Team Vitality, "
     "G2 Esports, Fnatic, Team Liquid, FaZe Clan, Cloud9 and Team Spirit."),
]

_MUSICALS = [
    (("classic*", "old school", "golden age", "traditional", "timeless"),
     "Classic musicals include The Sound of Music, West Side Story, Les Misérables, The Phantom of the Opera, Chicago, "
     "Cats, Fiddler on the Roof, My Fair Lady, Oklahoma! and Grease."),
]


def _rows(table):
    return [p for phrases, _ in table for p in phrases]


def _answer(table):
    def answer(turn, ctx):
        from ..entertainment import _match_first
        return _match_first(turn, table)
    return answer


ENTRIES = [
    {"id": "ent.qualified.board_games",
     "any": _rows(_BOARD),
     "also": [["board game*", "boardgame*", "tabletop game*", "tabletop"], _LISTY],
     "not": _NOT_ABOUT + ["video game*", "two player*", "2 player*", "for two", "family", "families", "beginner*",
                          "first board game*", "new to", "card game*"],
     "weight": 0.05,
     "answers": [_answer(_BOARD)],
     "ask": "How many players are you usually?"},
    {"id": "ent.qualified.video_game_genres",
     "any": _rows(_GAME_GENRES),
     "also": [["game", "games", "gaming", "video game*", "videogame*"], _LISTY],
     "not": _NOT_ABOUT + ["board game*", "card game*", "tabletop", "party game*", "lawn game*", "drinking game*",
                          "sims 4 tips", "kids", "children", "year old", "toddler*"],
     "weight": 0.05,
     "answers": [_answer(_GAME_GENRES)],
     "ask": "Which console or platform do you play on?"},
    {"id": "ent.qualified.video_game_kinds",
     "any": _rows(_GAME_AMBIGUOUS),
     "also": [["video game*", "videogame*", "gaming", "gamer*", "console", "ps5", "playstation", "xbox", "switch",
               "pc game*", "steam", "game to play", "games to play", "new game"], _LISTY],
     "not": _NOT_ABOUT + ["board game*", "card game*", "tabletop", "party game*", "drinking game*", "kids", "children",
                          "toddler*", "movie*", "film*", "show*", "series", "book*", "podcast*"],
     "weight": 0.05,
     "answers": [_answer(_GAME_AMBIGUOUS)],
     "ask": "Which console or platform do you play on?"},
    {"id": "ent.qualified.tv",
     "any": _rows(_TV),
     "also": [["tv show*", "tv series", "shows", "show", "series", "sitcom*", "to binge", "binge watch*", "tv"], _LISTY],
     "not": _NOT_ABOUT + ["movie*", "film*", "book*", "podcast*", "game*", "talk show*", "game show*", "cooking show*",
                          "reality", "kids show*", "for kids", "toddler*", "car show*", "dog show*", "fashion show*",
                          "magic show*", "comedy show*", "stand up", "broadway", "musical*", "concert*"],
     "weight": 0.05,
     "answers": [_answer(_TV)],
     "ask": "Do you want something light or something gripping?"},
    {"id": "ent.qualified.films",
     "any": _rows(_FILMS),
     "also": [["movie", "movies", "film", "films", "flick*", "cinema"], _LISTY],
     "not": _NOT_ABOUT + ["tv show*", "series", "shows", "book club*", "game*", "podcast*", "kids", "children", "toddler*",
                          "family movie*", "director*", "actor*", "actress*", "soundtrack*", "quote*", "trivia", "order",
                          "movies like", "films like", "similar to"],
     "weight": 0.05,
     "answers": [_answer(_FILMS)],
     "ask": "What else do you enjoy watching?"},
    {"id": "ent.qualified.music_festivals",
     "any": _rows(_FESTIVALS),
     "also": [["festival", "festivals", "fest", "fests"], _LISTY],
     "not": _NOT_ABOUT + ["film festival*", "movie festival*", "food festival*", "beer festival*", "wine festival*",
                          "comedy festival*", "book festival*", "literary", "what to wear", "what to pack", "bring",
                          "pack", "camping tips"],
     "weight": 0.05,
     "answers": [_answer(_FESTIVALS)],
     "ask": "What kind of music are you into?"},
    {"id": "ent.qualified.theme_parks",
     "any": _rows(_PARKS),
     "also": [["theme park*", "amusement park*"], _LISTY],
     "not": _NOT_ABOUT + ["water park*", "height", "tall enough", "scared", "afraid", "fear*", "nervous", "safe",
                          "bring", "pack", "wear", "fast pass*", "express pass*"],
     "weight": 0.05,
     "answers": [_answer(_PARKS)],
     "ask": "Who's coming along on the trip?"},
    {"id": "ent.qualified.card_games",
     "any": _rows(_CARDS),
     "also": [["card game*", "cards", "deck of cards"], _LISTY],
     "not": _NOT_ABOUT + ["board game*", "trading card*", "pokemon card*", "credit card*", "gift card*", "cards against",
                          "birthday card*", "greeting card*", "tarot"],
     "weight": 0.2,
     "answers": [_answer(_CARDS)],
     "ask": "How many people will be playing?"},
    {"id": "ent.qualified.esports",
     "any": ["team", "teams", "organizations", "orgs", "players", "pros", "pro players", "gamers"],
     "also": [["esports", "e sports", "esport", "competitive gaming", "pro gaming"], _LISTY],
     "not": _NOT_ABOUT + ["join", "make a team", "start a team", "become", "tryout*", "try out"],
     "weight": 0.05,
     "answers": [_answer(_ESPORTS)],
     "ask": "Which games do you follow?"},
    {"id": "ent.qualified.drinking_games",
     "any": ["drinking game*", "beer pong", "flip cup", "games with alcohol", "games with drinks"],
     "also": [_LISTY],
     "not": ["how do i", "how to", "rules of", "safe", "kids", "children"],
     "answers": ["Popular drinking games are Kings (Ring of Fire), beer pong, flip cup, Never Have I Ever, Most Likely To, "
                 "quarters and Ride the Bus. Keep water and snacks around, and make sure nobody's driving home."],
     "ask": "How big is the group?"},
    {"id": "ent.qualified.musicals",
     "any": _rows(_MUSICALS),
     "also": [["musical", "musicals", "broadway show*", "west end show*", "broadway"], _LISTY],
     "not": _NOT_ABOUT + ["musical instrument*", "music"],
     "weight": 0.05,
     "answers": [_answer(_MUSICALS)],
     "ask": "Are you planning to see one live?"},
]
