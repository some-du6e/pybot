"""Round-5 Entertainment asks (task #848): aspects of the dev topics that fell back or got another topic's
answer on main. Board games (old games' value, how many a starter shelf needs, tracking a collection,
design software, crowdfunding, finding and behaving at tournaments), concerts (what roadies do, the best
arena seats, Fortnite-style in-game concerts), festivals (finding friends when a phone dies), movies
(practical effects vs CGI, CinemaScore, critics vs audiences, sci-fi for non-fans), music (theory for
kids, why K-pop is popular), social media (posting a friend's news, making Instagram private, free
analytics tools), TV (stopping at one episode, weekend-sized shows, Funko gifts, where to read reviews,
The Office US vs UK, game adaptations for non-players), theater (actor notes, standing ovations, how
Broadway musicals began, age guidance by show) and games (whether a game's story is worth it, story games
for people who are bad at games, how esports tournaments run). Each needs its own ask words, so a title
or topic word alone never fires."""

_BOARD = ["board game*", "boardgame*", "tabletop game*", "card game*", "catan", "monopoly", "scrabble",
          "ticket to ride", "carcassonne", "pandemic", "wingspan", "game collection", "games collection",
          "board gaming", "tabletop"]

_KID = ["kid", "kids", "child", "children", "son", "daughter", "toddler", "boy", "girl", "grandson",
        "granddaughter", "niece", "nephew", "year old", "years old", "student", "students", "teen", "teens",
        "teenager*", "preteen*", "tween*"]

_SCREEN = ["show", "shows", "series", "tv", "hbo", "netflix", "prime video", "watch", "watching", "episode*",
           "season*", "movie", "film"]


def _named(turn, rows):
    """The first row whose name is in the ask clause, else the first row named anywhere, else None."""
    ask = " " + (turn.focus or "") + " "
    for text in (ask, turn.padded):
        for row in rows:
            if any((" " + n + " ") in text or (" " + n + "'s ") in text for n in row[0]):
                return row
    return None


# (names, verdict) for "Is <game>'s story worth it?"
_GAME_STORY = [
    (("undertale",),
     "Yes, for most players: Undertale is a short RPG, about six hours, that's funny, odd and surprisingly "
     "moving, and its big idea is that you can spare every monster you meet. The story and characters react to "
     "how you play, and even remember what you did in earlier runs, so play it blind and try a no-kill run "
     "first."),
    (("the last of us",),
     "Yes: Joel and Ellie's journey across a ruined America is one of the most praised stories in games, about "
     "15 hours, with an ending people still argue about. The Part I remake has very easy difficulty settings "
     "and dozens of accessibility options, so you don't need to be good at shooters to enjoy it."),
    (("red dead redemption 2", "red dead redemption ii", "rdr2", "red dead 2", "red dead"),
     "Yes, if you like a slow burn: Arthur Morgan's story takes 50 or more hours and the first chapters move "
     "slowly, but the later acts are some of the best writing in games. Take your time with the side "
     "characters and camp conversations, since that's where much of the story lives."),
    (("disco elysium",),
     "Yes, if you enjoy reading: Disco Elysium is a detective RPG with almost no combat, where you solve a "
     "murder through dialogue and your own unruly thoughts. It's often called the best-written game ever made, "
     "and the Final Cut edition voices every line."),
    (("hollow knight",),
     "The story is good but hidden: like Dark Souls, Hollow Knight tells it through lore tablets, item notes "
     "and short talks with the few characters you meet. Play it for the exploration and boss fights, and read "
     "a lore summary afterward to see how much you pieced together."),
    (("bioshock",),
     "Yes: BioShock's underwater city, Rapture, and its famous 'Would you kindly' twist still hold up, and the "
     "whole game takes about 12 hours. Listen to the audio diaries you find, since they carry much of the "
     "story."),
    (("mass effect",),
     "Yes: the Mass Effect trilogy is a space opera where your choices and squadmates carry from one game to "
     "the next, and the Legendary Edition bundles all three. The ending of the third game divided fans, but the "
     "journey there is the point."),
    (("outer wilds",),
     "Yes, and go in knowing as little as possible: you explore a tiny solar system stuck in a 22-minute time "
     "loop and piece together what happened from clues alone. Many players call its ending one of the best in "
     "games."),
    (("final fantasy vii", "final fantasy 7", "ff7", "ffvii"),
     "Yes: Final Fantasy VII's story of Cloud, Aerith and the fight against Shinra is a classic. The 1997 "
     "original is about 40 hours, while the Remake series, Remake (2020) and Rebirth (2024), retells it across "
     "three much longer games."),
    (("life is strange",),
     "Yes: Life is Strange is a choice-driven teen mystery where Max can rewind time, about 15 hours across "
     "five episodes. It's emotional and easy to play, since there's no real way to fail, which makes it a good "
     "pick if you're not a big gamer."),
    (("firewatch",),
     "Yes, if you like short, character-driven stories: Firewatch takes about four hours, most of it spent "
     "talking over a walkie-talkie with your supervisor as a fire lookout in Wyoming. The writing is superb, "
     "though the ending divides people."),
    (("what remains of edith finch", "edith finch"),
     "Yes: it's a two-to-three-hour collection of short, inventive stories about a family's strange fate, with "
     "no combat at all, and it's one of the best picks for someone who isn't good at games."),
    (("baldur's gate 3", "baldur's gate iii", "bg3", "baldur's gate"),
     "Yes: Baldur's Gate 3 is a huge Dungeons & Dragons RPG, Game of the Year at The Game Awards in 2023, where "
     "nearly every choice changes the story and your companions are written with real depth. Expect 75 to 100 "
     "hours."),
    (("god of war",),
     "Yes: God of War (2018) turns Kratos into a grieving father traveling with his son Atreus, shot as one "
     "unbroken camera take, and God of War Ragnarok (2022) finishes their story. You don't need the older games "
     "first."),
    (("elden ring",),
     "Not mainly for the story: Elden Ring's world was co-written with George R. R. Martin, but its lore is "
     "cryptic and told through item descriptions and brief encounters. Play it for the exploration and the "
     "challenge, and look up the lore afterward."),
    (("cyberpunk 2077", "cyberpunk"),
     "Yes, today: after years of patches and the Phantom Liberty expansion (2023), Cyberpunk 2077's main story "
     "and characters, including Keanu Reeves as Johnny Silverhand, are widely praised. The story takes about 25 "
     "hours, or much longer with side jobs."),
    (("the witcher 3", "witcher 3"),
     "Yes: The Witcher 3 is famous for its writing, and even its side quests, like the Bloody Baron, are better "
     "than most games' main stories. You can start without playing the first two."),
    (("celeste",),
     "Yes: Celeste is a tough platformer with a heartfelt story about climbing a mountain while dealing with "
     "anxiety, about eight hours. Its Assist Mode lets you slow the game or skip hard parts, so anyone can see "
     "the story through."),
    (("hades",),
     "Yes, unusually for a roguelike: Hades tells its story a little at a time on every run, as Zagreus fights "
     "his way out of the underworld, with fully voiced, witty characters. It also has a God Mode that makes it "
     "easier each time you die."),
]


def _game_story(turn, ctx):
    row = _named(turn, _GAME_STORY)
    return row[1] if row else ""


# (names, verdict) for "Is the <game> show worth watching if I haven't played the game?"
_ADAPTATIONS = [
    (("the last of us",),
     "Yes: HBO's The Last of Us was made to work for people who've never played. It tells Joel and Ellie's "
     "journey across a ruined America from scratch, with Pedro Pascal and Bella Ramsey, and its first season won "
     "eight Emmys. The third episode, a love story expanded far beyond the game, is a highlight for everyone."),
    (("fallout",),
     "Yes: Prime Video's Fallout tells a new story set in the games' world, so you don't need to know anything "
     "going in. Ella Purnell plays a sheltered vault dweller thrown into a darkly funny, violent wasteland, with "
     "Walton Goggins as a gunslinging ghoul, and critics and fans both loved it."),
    (("arcane",),
     "Yes: Netflix's Arcane is a stunning animated drama about two sisters, Vi and Jinx, set in the world of "
     "League of Legends, and it needs no knowledge of the game. It won the Emmy for best animated program, and "
     "its two seasons tell a complete story."),
    (("witcher",),
     "Yes: Netflix's The Witcher is based on Andrzej Sapkowski's novels more than on the games, so you start on "
     "equal footing. Season 1 jumps between timelines years apart, so it helps to know that Geralt's, "
     "Yennefer's and Ciri's stories only meet later."),
    (("halo",),
     "It's the weakest of the big game adaptations: Paramount+'s Halo got mixed reviews, changed a lot from the "
     "games and was canceled after two seasons. You can follow it without playing, but The Last of Us, Fallout "
     "or Arcane are better bets."),
    (("castlevania",),
     "Yes: Netflix's animated Castlevania is a gory, witty vampire-hunting saga that needs no knowledge of the "
     "games, and its four seasons tell a full story."),
    (("edgerunners",),
     "Yes: Cyberpunk: Edgerunners is a self-contained 10-episode anime set in Night City, and it stands fully on "
     "its own; plenty of viewers picked up the game only after watching it."),
    (("mario",),
     "Yes: The Super Mario Bros. Movie is a bright, fast family comedy, and all you need going in is a vague "
     "idea of who Mario is."),
    (("sonic",),
     "Yes: the Sonic the Hedgehog movies are easy family fun, with Jim Carrey as Dr. Robotnik, and they explain "
     "everything you need to know."),
]


def _adaptation(turn, ctx):
    row = _named(turn, _ADAPTATIONS)
    if row:
        return row[1]
    return ("Usually yes, for the best ones: HBO's The Last of Us, Prime Video's Fallout and Netflix's Arcane "
            "all tell complete stories made for newcomers, and players mostly enjoy spotting the details. Weaker "
            "adaptations like Paramount+'s Halo lean more on knowing the games.")


# (names, guidance) for "Is <show> okay for my 9-year-old?"
_SHOW_AGES = [
    (("hamilton",),
     "Hamilton's own guidance is ages 10 and up, so a 10-year-old is right at the target, and many kids that "
     "age love it, especially if they know the cast album. Expect some swearing, a duel, battle deaths and an "
     "affair storyline, but nothing graphic; the Disney+ film is rated PG-13 for language and some suggestive "
     "material, so watching it first is a good test."),
    (("wicked",),
     "Wicked is recommended for ages 8 and up: it's funny and colorful, with a few dark moments but no "
     "swearing or real violence to worry about. Kids who've seen the movie or love the songs usually do great, "
     "and it runs about 2 hours 45 minutes with an intermission."),
    (("lion king",),
     "Disney recommends The Lion King musical for ages 6 and up, and children under 4 aren't admitted. It runs "
     "about 2 hours 30 minutes with an intermission, and the scariest moments, the stampede and Scar's hyenas, "
     "are fine for most kids."),
    (("aladdin",),
     "Disney's Aladdin is recommended for ages 6 and up, and children under 4 aren't admitted. It's bright, "
     "funny and about 2 hours 30 minutes with an intermission, with nothing scary to worry about."),
    (("book of mormon",),
     "Not for most kids: The Book of Mormon is a very crude satire full of swearing and sexual and religious "
     "jokes, and the show warns that it contains explicit language. It's best for older teens, around 16 and "
     "up, whose parents are fine with South Park-style humor."),
    (("cursed child",),
     "Harry Potter and the Cursed Child is recommended for ages 10 and up: it has scary moments with Dementors "
     "and dark magic, and on Broadway it runs about 3 hours 30 minutes with an intermission."),
]


def _show_age(turn, ctx):
    row = _named(turn, _SHOW_AGES)
    return row[1] if row else ""


ENTRIES = [
    # --- Board games ---
    {"id": "ent.r5.board_game_value",
     "any": ["worth any money", "worth anything", "worth money", "worth much", "worth a lot", "worth something",
             "valuable", "collectible", "collectibles", "resale value", "sell them", "sell it", "how much are",
             "how much is", "worth selling", "what are they worth", "what is it worth", "sell for",
             "how much could i get", "how much can i get"],
     "also": [["old", "vintage", "antique", "retro", "1970s", "1980s", "1990s", "70s", "80s", "90s", "my parents",
               "my grandparents", "attic", "original", "first edition*", "childhood"],
              _BOARD],
     "not": ["kickstarter", "design*", "publish*", "video game*"],
     "answers": ["Most old board games sell for only $5 to $30, but complete copies of sought-after ones, like "
                 "Milton Bradley's Dark Tower, HeroQuest or Fireball Island, can fetch $100 or more. Value depends "
                 "on rarity, completeness and condition, so count the pieces and check eBay's sold listings, not "
                 "asking prices, or BoardGameGeek's marketplace."],
     "ask": ""},
    {"id": "ent.r5.board_game_collection_size",
     "any": ["how many games", "how many board games", "how many do i need", "how many should i", "how many should we",
             "how many is enough", "how big should", "how many titles", "how many do i actually need"],
     "also": [_BOARD + ["collection", "game night*", "game shelf"]],
     "not": ["video game*", "console", "steam", "switch"],
     "answers": ["Six to ten good games cover almost any game night: a gateway strategy game like Catan or Ticket to "
                 "Ride, a party game like Codenames, a co-op like Pandemic, a two-player game like Patchwork, a "
                 "quick filler like Sushi Go! and a family game like Azul. Buy for the people you actually play "
                 "with, and add one game at a time."],
     "ask": "Who do you usually play with?"},
    {"id": "ent.r5.board_game_tracking",
     "any": ["keep track", "keeping track", "track my", "track the games", "track what", "tracking", "catalog*",
             "catalogue*", "log my",
             "log plays", "logging plays", "inventory", "list of my games", "spreadsheet", "organize my list"],
     "also": [_BOARD + ["games i own", "my games", "collection"]],
     "not": ["video game*", "console", "steam", "score sheet*"],
     "answers": ["BoardGameGeek is the standard: a free account lets you add every game you own to your "
                 "collection, mark wishlist and for-trade games, and log each play. For scores and stats, the BG "
                 "Stats app syncs with it, and a simple Google Sheet works if you just want a list to check "
                 "before you buy a duplicate."],
     "ask": ""},
    {"id": "ent.r5.board_game_design_software",
     "any": ["software", "program", "programs", "app", "apps", "tool", "tools", "make the cards", "make cards",
             "print the cards", "print cards", "printing cards", "design the cards", "card design", "prototype*",
             "lay out the cards"],
     "also": [["design*", "make my own", "making my own", "create*", "creating", "prototype*", "homemade",
               "my own", "invent*"],
              _BOARD + ["cards", "game board", "game pieces"]],
     "not": ["video game*", "app store", "track*", "catalog*", "log"],
     "answers": ["For prototypes, most designers start free: Canva or Google Slides for cards, and nanDECK or "
                 "Component Studio to build a whole deck from a spreadsheet. Tabletop Simulator, Tabletopia or "
                 "Screentop.gg let you playtest online, The Game Crafter prints small runs, and publishers lay out "
                 "final art in Adobe Illustrator and InDesign or Affinity."],
     "ask": ""},
    {"id": "ent.r5.board_game_crowdfunding",
     "any": ["kickstarter", "crowdfund*", "gamefound", "indiegogo", "backerkit"],
     "also": [_BOARD + ["my game", "game i designed", "game i made", "game i invented", "game i created"]],
     "not": ["video game*", "back a", "backed a", "pledge*", "delivered", "never arrived", "scam*"],
     "weight": 0.1,
     "answers": ["Crowdfunding works if you build an audience first: share the game online, gather a mailing list "
                 "of a few thousand interested people and get reviewers and playtesters talking before launch. "
                 "Price in manufacturing, shipping, which sinks many campaigns, and Kickstarter's 5% fee plus about "
                 "3 to 5% for payment processing, and set a modest goal you can hit in the first days."],
     "ask": ""},
    {"id": "ent.r5.board_game_tournament_find",
     "any": ["near me", "nearby", "in my area", "local", "around here", "around me", "find a tournament",
             "find tournaments", "find one", "where can i", "where do i", "how do i find", "how can i find",
             "how to find", "sign up for"],
     "also": [["tournament*", "championship*", "competition*", "competitive play", "qualifier*"],
              _BOARD + ["chess", "game store*"]],
     "not": ["esports", "video game*", "fortnite", "valorant", "league of legends", "golf", "tennis", "soccer",
             "basketball", "poker", "pickleball", "bowling", "darts", "pool"],
     "weight": 0.1,
     "answers": ["Start at your local game store, since many run tournaments and post them on Facebook, Discord or "
                 "Meetup. BoardGameGeek's regional forums and conventions like Gen Con, Origins and PAX Unplugged "
                 "list events too, and game-specific groups run qualifiers: Catan's national championships, NASPA "
                 "for Scrabble and the US Chess website for rated chess tournaments by state."],
     "ask": ""},
    {"id": "ent.r5.board_game_tournament_etiquette",
     "any": ["etiquette", "manners", "rude", "annoy*", "unwritten rules", "how to behave", "how should i behave",
             "faux pas", "polite", "good sport", "sportsmanship", "dos and don'ts", "do's and don'ts"],
     "also": [["tournament*", "championship*", "competition*", "competitive"], _BOARD + ["chess"]],
     "not": ["esports", "video game*", "golf", "tennis", "soccer", "basketball", "poker"],
     "answers": ["Arrive early, know the official rules and how the timer works, and shake hands before and after "
                 "each game. Don't coach, comment on or hover over other tables, call a judge for any dispute "
                 "instead of arguing it out, keep your phone away, report your result promptly and be gracious "
                 "whether you win or lose."],
     "ask": ""},

    # --- Concerts ---
    {"id": "ent.r5.roadie_jobs",
     "any": ["roadie", "roadies", "stage crew", "road crew", "tour crew", "crew do", "guitar tech*", "drum tech*",
             "backline", "load in", "load out"],
     "also": [["do", "does", "job", "jobs", "work", "behind the scenes", "role", "day", "set up", "before a show",
               "before the show", "after the show", "what is it like"],
              ["concert*", "tour", "tours", "touring", "band*", "gig*", "festival*", "arena*", "show", "shows",
               "roadie", "roadies", "musician*"]],
     "not": ["become", "becoming", "get a job", "get into", "start as", "break into", "pay", "paid", "salary",
             "theater", "theatre", "a play", "musical", "broadway", "school"],
     "answers": ["Roadies, the touring crew, put the whole show up and take it down every day: riggers hang the "
                 "lights and speakers in the morning, then lighting, sound and video crews build the stage and run "
                 "the cables. Backline techs set up, tune and restring the band's instruments and swap guitars "
                 "mid-show, and after the encore everyone packs it into the trucks, often past 2 a.m."],
     "ask": ""},
    {"id": "ent.r5.arena_best_seats",
     "any": ["best seats", "best seat", "best section*", "best place to sit", "best spot to sit", "where to sit",
             "where should i sit", "where should we sit", "good seats", "which seats", "which section*",
             "best view"],
     "also": [["arena*", "stadium*", "concert*", "tour", "amphitheater*", "amphitheatre*", "gig*"]],
     "not": ["theater", "theatre", "broadway", "movie*", "cinema*", "imax", "plane", "flight*", "train", "bus",
             "basketball", "hockey", "football", "baseball", "soccer", "nba", "nfl", "nhl", "game", "games",
             "match", "wedding", "orchestra", "symphony", "opera", "ballet"],
     "weight": 0.15,
     "answers": ["For most arena concerts, the lower-bowl side sections angled toward the stage give the best mix of "
                 "a clear view, good sound and a real seat. The front of the floor is closest but standing and "
                 "packed, the middle of the floor by the sound desk sounds best, and the upper level straight across "
                 "from the stage is the best cheap view of the whole production; avoid seats far beside or behind "
                 "the stage unless they're priced as limited view."],
     "ask": ""},
    {"id": "ent.r5.in_game_concerts",
     "any": ["fortnite concert*", "concert in fortnite", "concerts in fortnite", "roblox concert*",
             "concert in roblox", "concerts in roblox", "in game concert*", "game concert*",
             "concert in a game", "concerts in a game", "concerts in video games", "travis scott fortnite",
             "astronomical", "rift tour", "fortnite festival", "fortnite event*"],
     "also": [["how", "what", "work", "works", "worked", "watch*", "see", "join", "attend", "go to", "when",
               "where", "still", "replay*", "missed", "did", "like", "real"]],
     "weight": 0.2,
     "answers": ["Fortnite's concerts are free live events inside the game: at a set time, players log in and watch "
                 "a giant animated version of the artist perform as the world transforms around them. Marshmello "
                 "played the first in 2019, Travis Scott's Astronomical drew over 12 million players at once in "
                 "2020 and Ariana Grande's Rift Tour followed in 2021; replays are on YouTube, and Fortnite "
                 "Festival lets you play along to songs."],
     "ask": ""},

    # --- Festivals ---
    {"id": "ent.r5.festival_lost_friends",
     "any": ["phone dies", "phone died", "phone is dead", "phone dead", "dead phone", "phone runs out",
             "battery dies", "no signal", "no service", "no reception", "lose each other", "lose my friends",
             "lost my friends", "get separated", "gets separated", "got separated", "lose track of each other",
             "find each other", "find my friends", "find our friends", "find my group", "meeting spot",
             "meet up spot", "meeting point"],
     "also": [["festival*", "concert*", "coachella", "glastonbury", "bonnaroo", "lollapalooza", "crowd", "crowds",
               "gig*", "fair", "carnival"]],
     "not": ["kid", "kids", "child", "children", "son", "daughter", "toddler", "charge", "charger", "charging",
             "power bank", "battery life"],
     "answers": ["Agree on a meeting spot and a check-in time before you go in: pick a fixed landmark, like the sound "
                 "desk, a named sign or the medical tent, rather than 'the main stage', and a time, like the top of "
                 "every hour or right after the headliner. Write each other's numbers on your arms in marker, carry "
                 "a power bank, and if you're truly stuck, the info or welfare tent can help."],
     "ask": ""},

    # --- Movies ---
    {"id": "ent.r5.practical_vs_cgi",
     "any": ["practical effect*", "practical fx", "practical special effects", "practical stunts",
             "practical or cgi", "cgi or practical", "cgi vs", "vs cgi", "versus cgi", "than cgi"],
     "also": [["cgi", "computer*", "digital*", "vfx", "visual effects", "difference", "vs", "versus", "better",
               "what are", "what is", "mean", "means", "meaning", "examples", "prefer", "why"]],
     "answers": ["Practical effects are made physically and filmed on set: animatronics, puppets, prosthetic "
                 "makeup, miniatures, real stunts and explosions, like the T. rex in Jurassic Park or the creatures "
                 "in The Thing. CGI is built on computers afterward, so it can show things too big, dangerous or "
                 "impossible to film. Most films mix the two, and practical work often ages better because the "
                 "light and the actors' reactions are real."],
     "ask": ""},
    {"id": "ent.r5.cinemascore",
     "any": ["cinemascore", "cinema score"],
     "answers": ["CinemaScore polls moviegoers as they leave opening-night screenings in the US and grades the film "
                 "from A+ to F. Opening-night crowds are fans who chose the movie, so grades run high: an A or A+ is "
                 "typical for a crowd-pleasing blockbuster, an A- is good but a little soft for a big release, and "
                 "a B or lower usually signals weak word of mouth, though horror films often score lower."],
     "ask": ""},
    {"id": "ent.r5.critics_vs_audience",
     "any": ["critics or audience*", "critic or audience*", "critics or the audience", "critics vs audience*",
             "critics versus audience*", "critics or regular", "critics or fans", "trust critics",
             "trust the critics", "trust audience*", "audience reviews", "audience ratings", "critics and audience*",
             "critic reviews", "critics' reviews", "user reviews", "user ratings", "professional reviews"],
     "also": [["trust", "believe", "listen to", "rely on", "go by", "better", "more accurate", "more reliable",
               "which", "should i", "pay attention"],
              ["movie*", "film*", "rotten tomatoes", "imdb", "letterboxd", "metacritic", "cinema", "watch"]],
     "not": ["write", "writing", "tv show*", "series"],
     "answers": ["Use both for different things: critics are better judges of craft and originality, so trust them "
                 "for dramas, indies and awards films, while audience scores better predict whether a comedy, "
                 "horror film or franchise movie is fun. When they disagree sharply, read a couple of reviews to "
                 "see why, and over time follow a few critics or Letterboxd friends whose taste matches yours."],
     "ask": ""},
    {"id": "ent.r5.scifi_for_non_fans",
     "any": ["sci fi", "science fiction", "scifi"],
     "also": [["never liked", "don't like", "do not like", "not into", "not a fan", "not usually", "don't usually",
               "do not usually", "doesn't usually", "does not usually", "hate", "hates", "isn't into",
               "is not into", "doesn't like", "does not like", "never watch*", "beginner*", "gateway", "starter",
               "ease into", "get into", "newbie", "for someone who", "convert"]],
     "not": ["book*", "novel*", "read*", "tv show*", "series", "video game*"],
     "answers": ["Start with sci-fi that's really a human story: The Martian is a funny survival tale, Arrival is "
                 "an emotional mystery more than a space movie, and Back to the Future and E.T. are crowd-pleasers "
                 "almost everyone loves. Edge of Tomorrow plays like an action comedy, and Everything Everywhere "
                 "All at Once wraps the multiverse around a family drama."],
     "ask": ""},

    # --- Music ---
    {"id": "ent.r5.kids_music_theory",
     "any": ["music theory", "read music", "reading music", "note reading", "read notes", "reading notes",
             "sheet music"],
     "also": [_KID, ["interest*", "fun", "enjoy", "excite*", "motivat*", "engag*", "make it", "keep him",
                     "keep her", "keep them", "love", "like it", "boring", "bored", "hate*", "get him",
                     "get her", "get them", "encourage"]],
     "answers": ["Make it a game rather than a lesson: clap and stomp rhythms together, build tunes with free tools "
                 "like Chrome Music Lab's Song Maker, and play note-naming apps or flashcard races in short "
                 "10-minute bursts. Tie every idea to songs your child already loves, like finding a favorite "
                 "melody on a keyboard, and let them write a short song of their own, since making music is what "
                 "makes theory click."],
     "ask": ""},
    {"id": "ent.r5.kpop_popular",
     "any": ["k pop", "kpop"],
     "also": [["why is", "why are", "why do", "why does", "so popular", "so big", "huge", "obsessed", "appeal",
               "the hype", "what is it about", "what makes", "the deal with", "big deal", "so many fans",
               "love it", "into it"]],
     "weight": 0.1,
     "not": ["groups", "best group", "biggest group", "recommend*", "start with", "who are", "songs to",
             "demon hunters", "concert*", "tickets", "learn korean"],
     "answers": ["K-pop packs catchy, genre-mixing songs into a full show: idols train for years at agencies like "
                 "HYBE and SM, so the dance routines are razor sharp and the music videos look like blockbusters. "
                 "Groups also stay in constant touch with fans through apps, livestreams and variety shows, which "
                 "builds huge, loyal fandoms like BTS's ARMY, and YouTube and TikTok carried it worldwide, all the "
                 "way to BTS's 'Dynamite' topping the Billboard Hot 100."],
     "ask": ""},

    # --- Social media ---
    {"id": "ent.r5.post_friends_news",
     "any": ["before she announces", "before he announces", "before they announce", "before she has announced",
             "before they have announced", "before announcing", "before she posts", "before he posts",
             "before they post", "before she tells", "before they tell", "her news", "his news", "their news",
             "pregnancy news", "baby news", "engagement news", "share the news", "post about her",
             "post about his", "post about their", "post about a friend's", "post about my friend's",
             "announce it for", "announce their", "announce her"],
     "also": [["pregnan*", "baby", "engage*", "wedding", "married", "new job", "promotion", "divorce", "breakup",
               "passed away", "diagnos*", "gender", "news"],
              ["post*", "share*", "social media", "facebook", "instagram", "online", "tag*", "comment*"]],
     "not": ["how do i announce", "how should i announce", "my pregnancy", "our pregnancy", "my news", "our news",
             "my engagement", "our engagement", "ideas"],
     "answers": ["Wait until your friend announces it first: a pregnancy, engagement or any big news belongs to the "
                 "person living it, and many people hold off for medical or family reasons you may not know about. "
                 "Once they've posted, share or comment on their post, and until then keep it off social media "
                 "entirely, including hints in comments and tagged photos."],
     "ask": ""},
    {"id": "ent.r5.instagram_private",
     "any": ["account private", "profile private", "instagram private", "private account", "private profile",
             "private on instagram", "to private", "go private", "lock my account", "make it private"],
     "also": [["instagram", "insta", "ig"], ["how", "make", "set", "switch", "change", "turn"]],
     "not": ["teen*", "son", "daughter", "kid", "kids", "child", "should i", "is it", "worth", "pros", "cons"],
     "answers": ["Tap your profile picture, open the menu (the three lines) and go to Settings and privacy, then "
                 "Account privacy, and switch on Private account. From then on only followers you approve see your "
                 "posts and stories, but people who already follow you stay, so remove any you don't want. Business "
                 "and creator accounts can't be private, so switch back to a personal account first."],
     "ask": ""},
    {"id": "ent.r5.free_analytics_tools",
     "any": ["free tool*", "free analytics", "free app*", "built in", "insights", "paid tool*", "paid analytics",
             "pay for", "worth paying", "sprout social", "hootsuite", "analytics tool*", "analytics app*",
             "good enough", "free version"],
     "also": [["analytics", "metrics", "insights", "stats", "statistics", "data", "track*", "measure*",
               "performance"],
              ["social media", "instagram", "facebook", "tiktok", "social", "posts", "account*", "page*"]],
     "not": ["website builder*", "seo", "crm", "accounting", "fitness", "steps", "sleep", "health", "spy",
             "child", "kid*", "teen*"],
     "answers": ["For a small business the free built-in tools are usually enough: Instagram and Facebook Insights "
                 "(or Meta Business Suite), TikTok's analytics and Google Analytics for your website show reach, "
                 "engagement, clicks and follower growth. Paid tools like Sprout Social, Hootsuite or Later mostly "
                 "add scheduling, competitor tracking and combined reports, so they pay off once you juggle several "
                 "accounts."],
     "ask": ""},

    # --- TV ---
    {"id": "ent.r5.stop_one_more_episode",
     "any": ["one more episode", "just one more", "another episode", "stop binge*", "stop bingeing",
             "stop binging", "stop watching", "quit binge*", "can't stop watching", "cannot stop watching",
             "keep watching", "stop myself", "control my binge*", "limit my binge*", "limit my watching",
             "limit how much"],
     "also": [["episode*", "show*", "series", "netflix", "binge*", "watch*", "tv", "season*", "streaming"]],
     "not": ["sleep", "bed", "bedtime", "tired", "drained", "exhausted", "how many episodes", "how long",
             "which episode", "watch order", "spoil*", "kid", "kids", "child", "son", "daughter", "teen*",
             "worth", "should i keep", "keep watching it", "does it get better", "get good"],
     "answers": ["Decide how many episodes you'll watch before you press play, and turn off autoplay so the next "
                 "one doesn't start on its own. Stop partway through an episode instead of at the cliffhanger "
                 "ending, set a phone alarm for your cut-off time, and leave the remote across the room, so carrying "
                 "on takes a deliberate choice."],
     "ask": ""},
    {"id": "ent.r5.weekend_binge",
     "any": ["in a weekend", "over a weekend", "in one weekend", "single weekend", "in a day", "in two days",
             "in one day", "short show*", "short series", "shorter show*", "short tv show*", "few episodes",
             "quick binge", "finish in a", "miniseries", "mini series", "short season*", "one season"],
     "also": [["binge*", "series", "tv show*", "tv series", "shows", "show to", "show i can", "show we can",
               "netflix", "hbo", "streaming", "something short"],
              ["recommend*", "suggest*", "what", "any", "good", "something", "ideas", "worth", "which"]],
     "not": ["difference", "vs", "versus", "what is a", "mean", "how long does it take", "how long would it take",
             "how many hours", "how long to binge", "kid*", "child*", "family", "anime", "documentar*",
             "comedy", "true crime", "horror", "reality"],
     "answers": ["Short, complete series fit a weekend best: Chernobyl (5 episodes), Adolescence (4), The Queen's "
                 "Gambit (7), Baby Reindeer (7) and Mare of Easttown (7), or for laughs Fleabag, 12 half-hour "
                 "episodes in all. Each tells one finished story, so you won't be left waiting for another season."],
     "ask": ""},
    {"id": "ent.r5.funko_gift",
     "any": ["funko*", "funko pop*", "pop vinyl*", "pop figure*", "vinyl figure*"],
     "also": [["gift*", "present*", "birthday", "christmas", "good idea", "worth", "fan", "fans", "buy"]],
     "not": ["worth money", "worth anything", "value", "sell", "selling", "resale", "display", "store them",
             "storing", "organize", "dust"],
     "answers": ["Usually yes: Funko Pops cost about $12 to $15, exist for almost every show and character, and look "
                 "great on a shelf or desk, so they're an easy win for a fan who likes collectibles. Pick their "
                 "favorite character or a funny scene version, check they don't already own it, and look for store "
                 "or convention exclusives for something rarer; if they don't collect figures, a mug, shirt or LEGO "
                 "set may land better."],
     "ask": ""},
    {"id": "ent.r5.tv_review_sources",
     "any": ["reviews", "review", "ratings", "critics"],
     "also": [["where", "which site*", "what site*", "website", "websites", "sources", "source", "reliable",
               "trustworthy", "trust", "best place", "good place", "app", "apps"],
              ["tv", "tv show*", "series", "season*", "episode*", "television", "shows"]],
     "not": ["movie*", "film*", "restaurant*", "product*", "hotel*", "amazon", "yelp", "write", "writing",
             "leave a", "video game*", "board game*", "book*", "employee", "performance review", "car", "cars",
             "phone*", "laptop*", "headphone*"],
     "answers": ["For critics, check Rotten Tomatoes and Metacritic, which pool reviews season by season so you can "
                 "see whether a show holds up, and outlets like Vulture, The A.V. Club and The Guardian that review "
                 "and recap episodes. For viewers' opinions, IMDb rates every episode, apps like TV Time and "
                 "Serializd track what fans think, and a show's subreddit is great once you've caught up."],
     "ask": ""},
    {"id": "ent.r5.office_us_vs_uk",
     "any": ["the office"],
     "also": [["uk", "british", "us version", "american version", "us one", "uk one", "us or", "uk or",
               "original", "ricky gervais", "gervais", "david brent", "remake", "which version", "versions",
               "better version", "english version"]],
     "not": ["office party", "office supplies", "my office", "the office desk", "work", "boss", "coworker*"],
     "answers": ["It depends on your taste: the British original (2001 to 2003), with Ricky Gervais as David Brent, "
                 "is just 14 episodes of sharp, painfully awkward comedy, while the American version (2005 to 2013) "
                 "with Steve Carell runs 201 warmer, sillier episodes with romance like Jim and Pam's. Many fans "
                 "find the UK one better written and the US one the more lovable rewatch, and the US show finds its "
                 "feet in season 2."],
     "ask": ""},
    {"id": "ent.r5.shows_based_on_games",
     "any": ["based on video game*", "based on a video game", "based on games", "based on a game",
             "based on the game", "video game adaptation*", "game adaptation*", "adaptations of video games",
             "adapted from video game*", "adapted from a video game", "adapted from games"],
     "also": [["show*", "series", "tv", "movie*", "film*", "watch", "anime"]],
     "not": ["board game*", "card game*"],
     "answers": ["Yes, and the best are great TV even if you've never played: HBO's The Last of Us, Prime Video's "
                 "Fallout and Netflix's animated Arcane, from League of Legends, which won an Emmy, are the "
                 "standouts. Castlevania and Cyberpunk: Edgerunners are excellent animated picks, and The Super "
                 "Mario Bros. Movie is a fun family watch."],
     "ask": ""},
    {"id": "ent.r5.adaptation_without_playing",
     "any": ["haven't played", "never played", "not played", "without playing", "don't play", "not a gamer",
             "not into games", "not into video games", "didn't play", "never touched the game*",
             "know nothing about the game*", "don't know the game*", "new to the game*",
             "unfamiliar with the game*", "not a video game"],
     "also": [["show", "series", "tv", "hbo", "netflix", "prime video", "paramount", "episode*", "season*", "movie",
               "film", "anime", "adaptation"]],
     "not": ["board game*", "card game*", "kid*", "son", "daughter", "child*"],
     "weight": 0.2,
     "answers": [_adaptation],
     "ask": ""},

    # --- Theater ---
    {"id": "ent.r5.actor_notes",
     "any": ["give notes", "giving notes", "give actors notes", "give the actors notes", "give the cast notes",
             "notes to actors", "notes to the actors", "notes to the cast", "give feedback", "giving feedback",
             "critique", "criticize", "correct an actor", "tell an actor", "tell actors", "notes session*",
             "notes without"],
     "also": [["actor*", "actress*", "cast", "performers", "rehearsal*", "director", "directing", "play", "show",
               "scene*", "musical", "theater", "theatre"]],
     "not": ["student*", "teacher", "employee*", "coworker*", "boss", "class", "lecture", "study", "studying",
             "essay", "writing", "manager", "team", "partner", "husband", "wife", "friend"],
     "answers": ["Be specific, brief and focused on the result you want: instead of 'be sadder', try 'take a beat "
                 "before you answer him', or give an action to play, like 'you're trying to make her stay'. Give "
                 "notes after a run, in a quick session or in writing, start with what's working, keep personal or "
                 "sensitive notes one-on-one, and give each actor only the two or three that matter most."],
     "ask": ""},
    {"id": "ent.r5.standing_ovation",
     "any": ["standing ovation*", "stand up and clap", "stand and clap", "should i stand", "do i stand",
             "do you stand", "do people stand", "everyone stands", "everyone stood", "stand at the end",
             "stand up at the end", "standing at the end"],
     "also": [["theater", "theatre", "play", "musical", "broadway", "show", "concert", "opera", "ballet",
               "performance", "when", "should", "supposed", "etiquette", "rude", "always", "every"]],
     "weight": 0.15,
     "answers": ["Stand at the curtain call, once the final bows begin, if the show truly moved you; that's the only "
                 "time it's expected. On Broadway standing ovations are so common that much of the audience rises "
                 "at most shows, but you're never obliged, and staying seated while clapping warmly is fine. In "
                 "London and at the opera they're rarer, so they mean more."],
     "ask": ""},
    {"id": "ent.r5.broadway_musicals_history",
     "any": ["first musical", "first musicals", "first broadway musical*", "musicals start*", "musicals begin",
             "musicals began", "musicals first", "history of musicals", "history of broadway",
             "history of musical theater", "history of musical theatre", "origin of musicals",
             "origins of musical*", "musical theater start*", "musical theatre start*", "broadway start*",
             "start on broadway", "begin on broadway", "first start", "first appear*", "first came",
             "broadway begin", "broadway began", "when did broadway", "golden age of broadway", "oldest musical*",
             "earliest musical*"],
     "also": [["when", "how", "history", "first", "start*", "begin*", "began", "origin*", "oldest", "earliest",
               "who"]],
     "not": ["my first musical", "first time", "first broadway show", "seeing", "see", "tickets", "tonight"],
     "weight": 0.2,
     "answers": ["Broadway musicals grew out of 1800s variety shows, operettas and vaudeville, and The Black Crook "
                 "(1866) is often called the first American musical. Show Boat (1927) was the first to tell a "
                 "serious story through its songs, and Rodgers and Hammerstein's Oklahoma! (1943) made song and "
                 "dance drive the plot, starting a golden age of shows like South Pacific, West Side Story and The "
                 "Sound of Music."],
     "ask": ""},
    {"id": "ent.r5.show_age_guide",
     "any": [v for names, _ in _SHOW_AGES for n in names for v in (n, n + "'s")],
     "also": [_KID + ["age", "ages", "appropriate", "too young", "old enough", "suitable", "family friendly",
                      "okay for", "ok for", "good for", "too scary", "too mature", "inappropriate", "my 6",
                      "my 7", "my 8", "my 9", "my 10", "my 11", "my 12"],
              ["musical", "broadway", "show", "west end", "theater", "theatre", "see", "tickets", "stage",
               "hamilton", "wicked", "book of mormon", "cursed child", "aladdin"]],
     "not": ["movie", "film", "rated", "disney plus", "stream*", "book", "books", "read", "reading", "novel"],
     "weight": 0.15,
     "answers": [_show_age],
     "ask": ""},

    # --- Video games ---
    {"id": "ent.r5.game_story_worth",
     "any": ["story", "plot", "storyline", "writing", "narrative", "lore", "ending"],
     "also": [["worth", "good", "that good", "really good", "overrated", "hype", "great", "should i play",
               "worth playing", "live up", "masterpiece", "best"],
              [v for names, _ in _GAME_STORY for n in names for v in (n, n + "'s")]],
     "not": ["show", "series", "hbo", "tv", "episode*", "season*", "movie", "film", "anime", "book*", "novel*",
             "explain", "what happens", "summary", "summarize", "spoil*", "dark souls"],
     "weight": 0.1,
     "answers": [_game_story],
     "ask": ""},
    {"id": "ent.r5.story_games_for_beginners",
     "any": ["bad at games", "bad at video games", "not good at games", "not good at video games",
             "not very good at games", "terrible at games", "not a gamer", "never play games", "don't play games",
             "new to gaming", "new to video games", "beginner gamer", "non gamer*", "casual gamer", "easy mode",
             "story mode", "easy difficulty", "suck at games", "suck at video games", "not much of a gamer",
             "not great at games"],
     "also": [["story", "stories", "story driven", "plot", "narrative", "story rich"]],
     "not": ["show", "series", "hbo", "tv", "movie", "film", "board game*"],
     "weight": 0.15,
     "answers": ["Pick a game built around its story with gentle controls: What Remains of Edith Finch and Firewatch "
                 "are short walk-and-explore stories with no combat, and Life is Strange is a choice-driven mystery "
                 "you can't really fail. If you want The Last of Us, the Part I remake has very easy difficulty and "
                 "dozens of accessibility options, so you can enjoy the story without being good at shooting."],
     "ask": ""},
    {"id": "ent.r5.esports_tournament_format",
     "any": ["esports tournament*", "esport tournament*", "esports event*", "esports competition*",
             "tournaments work", "tournament work", "tournament works", "bracket*", "how does worlds work",
             "qualify for worlds", "how do teams qualify"],
     "also": [["how do", "how does", "how", "work", "works", "format", "structure", "explain", "what happens",
               "qualify", "qualif*", "bracket*"],
              ["esports", "esport", "league of legends", "valorant", "counter strike", "cs2", "dota", "overwatch",
               "fortnite", "rocket league", "call of duty", "pro gaming", "gaming", "worlds"]],
     "not": ["watch", "stream", "where can i", "biggest", "prize money", "how much", "salary", "become", "get into",
             "board game*", "chess", "catan", "scrabble"],
     "answers": ["Most esports tournaments run like sports playoffs: teams qualify through regional leagues or open "
                 "online qualifiers, then play a group stage, often round-robin or Swiss format, before a knockout "
                 "bracket, usually double elimination, of best-of-three or best-of-five series. The finals are "
                 "played live in an arena and streamed free on Twitch and YouTube, with prize money from organizers "
                 "and sponsors."],
     "ask": ""},
]
