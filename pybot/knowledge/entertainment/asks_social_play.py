"""Social media and game asks that fell back or got the wrong facet in the round-4 sweep (task #669):
posting trip photos while away, apps tracking your location, getting personal info out of search
results, engagement rate, a sudden drop in reach, unfollowing or muting a friend, a friend request
from the boss, a mean comment, posting a friend's wedding photos, being left on read; board game
collections (culling, selling, missing pieces) and design (prototypes, rulebooks, playtesting), Swiss
tournaments, school esports teams, where to watch esports, whether game choices matter, ludonarrative
dissonance, games as art and writing a game's story. Each needs its own ask words, so a platform or
game name alone never fires."""

_SOCIAL = ["instagram", "insta", "facebook", "tiktok", "snapchat", "twitter", "x", "threads", "social media",
           "youtube", "reels", "online", "posts", "post", "account", "page", "story", "stories"]
_BOARD = ["board game*", "boardgame*", "tabletop game*", "card game*", "my game", "the game", "tabletop"]
_NOT_VIDEO = ["video game*", "videogame*", "steam", "xbox", "playstation", "ps4", "ps5", "nintendo", "switch",
              "app", "apps", "roblox", "minecraft", "fortnite", "unity", "unreal"]

ENTRIES = [
    {"id": "ent.social_asks.trip_photos_timing",
     "any": ["vacation photo*", "vacation pic*", "vacation picture*", "holiday photo*", "holiday pic*", "trip photo*",
             "trip pic*", "travel photo*", "travel pic*", "post photos", "post pictures", "post pics", "posting photos",
             "posting pictures", "post my vacation", "post about my vacation", "post about my trip",
             "post that i am away", "post while", "posting while", "share photos while", "post in real time",
             "posting in real time"],
     "also": [["while i am", "while we are", "still away", "still on", "wait until", "wait till", "when i get home",
               "when we get home", "when i am back", "when we are back", "after i get back", "after we get back",
               "until i am home", "until we are home", "real time", "during", "away", "out of town", "empty",
               "burglar*", "safe", "safer"]],
     "not": ["edit*", "filter*", "camera", "lighting", "best spots", "golden hour", "instagrammable", "caption*",
             "my kid*", "my child*", "my son", "my daughter", "geotag*", "location tag*"],
     "weight": 0.2,
     "answers": ["Waiting until you're home is the safer habit: posting in real time tells people your house is empty and "
                 "exactly where you are, and burglars do watch social media. If you want to share as you go, keep your "
                 "account private and limited to people you know, post each place after you've left it, skip location "
                 "tags, and don't announce your travel dates beforehand."],
     "ask": ""},
    {"id": "ent.social_asks.app_location_tracking",
     "any": ["track my location", "tracking my location", "tracks my location", "location tracking",
             "track where i am", "tracking where i am", "location permission*", "location access", "stop tracking",
             "stop apps from tracking", "apps from tracking", "track me", "tracking me", "know where i am",
             "my location"],
     "also": [["app", "apps", "phone", "iphone", "android", "instagram", "facebook", "tiktok", "snapchat", "google",
               "settings"],
              ["stop", "turn off", "disable", "block", "prevent", "how do i", "how can i", "keep", "limit", "hide"]],
     "not": ["life360", "find my", "my kid*", "my child*", "my son", "my daughter", "partner", "husband", "wife",
             "boyfriend", "girlfriend", "lost phone", "stolen", "uber", "maps", "share my location with"],
     "weight": 0.2,
     "answers": ["On an iPhone, open Settings > Privacy & Security > Location Services and set each app to Never or While "
                 "Using, and switch off Precise Location for apps that don't need your exact spot; Settings > Privacy & "
                 "Security > Tracking also blocks apps from tracking you across other apps. On Android, go to Settings > "
                 "Location > App location permissions and do the same, and delete apps you no longer use."],
     "ask": ""},
    {"id": "ent.social_asks.remove_from_search",
     "any": ["remove my", "remove personal", "delete my", "take down my", "get my", "remove information", "remove info",
             "remove results", "erase my", "scrub my", "opt out"],
     "also": [["personal info*", "personal information", "personal details", "my info", "my information",
               "my address", "home address", "phone number", "my name", "my details", "my data", "people search"],
              ["google", "search result*", "search engine*", "the internet", "online", "people search*", "whitepages",
               "spokeo", "websites"]],
     "not": ["delete my account", "facebook account", "instagram account", "my account", "credit card", "bank"],
     "weight": 0.15,
     "answers": ["Partly, yes. Google's free 'Results about you' tool, in the Google app or your Google account, lets you "
                 "ask it to remove search results showing your phone number, home address or email, and it can alert "
                 "you when new ones appear. That hides the links but not the pages, so also opt out of people-search "
                 "sites like Whitepages, Spokeo and BeenVerified one by one, or pay a service like DeleteMe or Incogni "
                 "to do it for you."],
     "ask": ""},
    {"id": "ent.social_asks.engagement_rate",
     "any": ["engagement rate*", "calculate engagement", "calculate my engagement", "measure engagement",
             "measure my engagement", "engagement percentage", "good engagement"],
     "weight": 0.2,
     "answers": ["Add up a post's likes, comments, shares and saves, divide by your follower count, or better by the "
                 "post's reach, and multiply by 100. For example, 150 interactions on a post that reached 3,000 people "
                 "is a 5% engagement rate. On Instagram, about 1% to 3% by followers is typical and above 3% is strong, "
                 "and smaller accounts usually score higher than big ones."],
     "ask": ""},
    {"id": "ent.social_asks.reach_dropped",
     "any": ["reach dropped", "reach has dropped", "reach drop*", "reach went down", "reach is down", "reach suddenly",
             "views dropped", "views have dropped", "views went down", "views are down", "engagement dropped",
             "engagement has dropped", "engagement went down", "engagement is down", "likes dropped",
             "likes went down", "fewer likes", "fewer views", "less views", "less likes", "nobody sees my posts",
             "no one sees my posts", "shadowban*", "shadow ban*", "shadow banned", "not getting views",
             "views suddenly"],
     "also": [["instagram", "insta", "tiktok", "facebook", "youtube", "reels", "posts", "post", "account", "page",
               "social media", "algorithm", "twitter", "threads", "videos"]],
     "weight": 0.2,
     "answers": ["It's usually the algorithm rather than a ban: apps show posts first to people who interacted with you "
                 "recently, so posting less often, switching formats or a few posts people scroll past can cut reach "
                 "quickly, and the apps keep reshuffling what they favor, lately Reels, original content and posts "
                 "people share or save. On Instagram, check Settings > Account Status for any restrictions, then post "
                 "consistently and use your insights to repeat what still works."],
     "ask": ""},
    {"id": "ent.social_asks.unfollow_or_mute",
     "any": ["unfollow*", "unfriend*", "mute their", "mute them", "mute her", "mute him", "mute my", "mute someone",
             "mute a friend", "mute people", "muting", "hide their posts",
             "hide her posts", "hide his posts", "snooze"],
     "also": [["friend*", "family", "cousin*", "aunt*", "uncle*", "coworker*", "relative*", "people", "someone",
               "sister", "brother", "mom", "dad", "ex", "classmate*"]],
     "not": ["alarm", "how many people unfollowed", "who unfollowed", "mass unfollow"],
     "weight": 0.15,
     "answers": ["It isn't rude, but they might notice, so muting is the gentler choice: on Instagram you can mute "
                 "someone's posts and stories, and on Facebook you can unfollow or snooze a friend while staying "
                 "friends, and they're never told. You stay connected without seeing what bugs you, and if you do "
                 "unfollow, don't make it a big deal; most people never check who follows them."],
     "ask": ""},
    {"id": "ent.social_asks.boss_friend_request",
     "any": ["friend request*", "follow request*", "add me", "added me", "follow me", "followed me", "wants to follow",
             "wants to be friends", "connect on facebook", "accept"],
     "also": [["boss", "manager", "supervisor", "coworker*", "co worker*", "colleague*", "my teacher", "my professor",
               "employer", "client*"],
              ["facebook", "instagram", "insta", "social media", "tiktok", "snapchat", "friend request*",
               "follow request*"]],
     "weight": 0.2,
     "answers": ["You don't have to accept, and many people keep work contacts to LinkedIn: you can leave the request "
                 "pending, or say, 'I keep Facebook for family, but let's connect on LinkedIn!' If you'd rather accept, "
                 "add them to Facebook's Restricted list, or a custom list, so they only see your public posts, and "
                 "check your profile and old photos first."],
     "ask": ""},
    {"id": "ent.social_asks.mean_comment",
     "any": ["mean comment*", "rude comment*", "nasty comment*", "negative comment*", "hateful comment*",
             "insulting comment*", "bad comment*", "rude reply", "mean reply", "troll comment*"],
     "also": [["respond", "reply", "answer", "delete", "ignore", "remove", "hide", "what do i do", "what should i do",
               "how do i", "how should i", "handle", "deal with", "react"], _SOCIAL + ["photo*", "video*", "pic*"]],
     "not": ["employee*", "review*", "yelp"],
     "weight": 0.2,
     "answers": ["Usually don't reply: a calm response rarely changes a troll's mind and often starts a public "
                 "back-and-forth. If it's just a rude opinion, ignore it or delete it, since it's your page; if it's "
                 "from someone you know, a private message works better than a public fight. For insults or "
                 "harassment, delete it, then block or restrict the person and report it."],
     "ask": ""},
    {"id": "ent.social_asks.wedding_photos",
     "any": ["post*", "share*", "upload*", "instagram", "facebook", "social media"],
     "also": [["wedding*"], ["photo*", "picture*", "pics", "pic", "video*"],
              ["before the couple", "before they do", "before the bride", "before them", "before they post",
               "okay", "ok", "rude", "allowed", "etiquette", "should i", "can i", "when"]],
     "not": ["my wedding", "our wedding", "my own wedding", "photographer*", "hashtag ideas", "caption*"],
     "weight": 0.15,
     "answers": ["It's kindest to wait: let the couple share the first photos, since many want their photographer's shots "
                 "to be what people see first, and some weddings are 'unplugged' and ask guests not to post at all. "
                 "Once they've posted, or after a day or two, it's fine to share your favorites, tag them and use their "
                 "wedding hashtag, and if you're unsure, just ask them."],
     "ask": ""},
    {"id": "ent.social_asks.left_on_read",
     "any": ["on read", "left on read", "leave on read", "leaving on read", "left me on read", "read receipt*",
             "seen my message", "saw my message and", "seen and no reply", "reads my messages and"],
     "not": ["work email*", "boss"],
     "weight": 0.2,
     "answers": ["Not really: people open messages when they're busy, driving or not sure what to say yet, and fully mean "
                 "to reply later. If you can't answer properly, a quick 'Saw this, will reply tonight!' is kind. If read "
                 "receipts stress you out, you can turn them off in WhatsApp, iMessage and Instagram settings; it only "
                 "says something if it happens every single time with someone."],
     "ask": ""},
    {"id": "ent.play_asks.cull_collection",
     "any": ["get rid of", "declutter*", "cull*", "downsize", "too many board games", "too many games", "which to keep",
             "which ones to keep", "what to keep", "trim my collection", "trim down", "thin out", "purge"],
     "also": [["board game*", "boardgame*", "tabletop game*", "games collection", "game collection"]],
     "not": _NOT_VIDEO + ["toys", "books", "clothes"],
     "weight": 0.2,
     "answers": ["Keep what you'd happily play next week and let the rest go: games nobody has asked for in a year, ones "
                 "that only work at a player count you never get, and games another one in your collection does "
                 "better. If you're torn, play it once more or put it in a 'maybe' box for three months. Sell or trade "
                 "the rest on BoardGameGeek's marketplace or a local Facebook group, or donate them to a library, "
                 "school or game cafe."],
     "ask": ""},
    {"id": "ent.play_asks.sell_board_games",
     "any": ["sell", "selling", "resell", "trade in", "trade them", "sell them", "get money for"],
     "also": [["board game*", "boardgame*", "tabletop game*"]],
     "not": _NOT_VIDEO + ["my own game", "i designed", "i invented", "i created", "i made", "publish*",
                          "kickstarter", "crowdfund*", "best selling", "best sellers", "bestselling"],
     "weight": 0.2,
     "answers": ["BoardGameGeek's marketplace and local board game Facebook groups usually get the best prices, since "
                 "buyers there know what games are worth; eBay reaches more people but takes about 13% in fees, and "
                 "some local game stores buy games or give trade credit. Look up recent sold prices on BoardGameGeek or "
                 "eBay, count every piece and describe the condition honestly, and bundle the less popular games "
                 "together."],
     "ask": ""},
    {"id": "ent.play_asks.missing_pieces",
     "any": ["missing piece*", "missing a piece", "missing a few pieces", "missing some pieces", "missing parts",
             "lost piece*", "lost a piece", "lost some pieces", "lost the pieces", "replacement piece*",
             "replacement part*", "replace pieces", "replace the pieces", "replace missing", "pieces are missing",
             "parts are missing", "pieces missing", "missing cards", "lost cards", "lost some of the"],
     "also": [["board game*", "game", "games", "boardgame*", "catan", "monopoly", "scrabble", "chess", "ticket to ride",
               "risk", "clue", "pieces"]],
     "not": ["puzzle*", "jigsaw", "lego", "video game*", "furniture", "ikea"],
     "weight": 0.2,
     "answers": ["Contact the publisher first: Hasbro, Asmodee, Ravensburger and most others have a replacement-parts "
                 "form on their website and often send pieces free or for a small fee, even for older games. Otherwise, "
                 "BoardGameGeek's forums and marketplace, eBay listings of the same game and thrift stores are good "
                 "sources, and coins, beads, generic meeples or a 3D-printed piece work as stand-ins meanwhile."],
     "ask": ""},
    {"id": "ent.play_asks.board_game_prototype",
     "any": ["prototype*", "mock up", "mockup", "make the cards", "make cards for", "print the cards", "print cards",
             "make the pieces", "make pieces", "components", "materials"],
     "also": [_BOARD + ["game i designed", "game i made", "game i am designing", "game i am making", "my own game"]],
     "not": _NOT_VIDEO + ["phone", "website", "3d printer"],
     "weight": 0.2,
     "answers": ["Keep the first version cheap and ugly: index cards, cardstock, a printer, markers and pieces borrowed "
                 "from old games are all you need, and printed paper slid into card sleeves in front of old playing "
                 "cards shuffles like the real thing. Blank dice, meeples and tokens are cheap from The Game Crafter or "
                 "Amazon, and once the rules settle, The Game Crafter or a print-on-demand service can make a polished "
                 "copy."],
     "ask": ""},
    {"id": "ent.play_asks.write_rulebook",
     "any": ["rulebook*", "rule book*", "write the rules", "writing the rules", "write rules", "writing rules",
             "write my rules", "rules for my game", "rules for my board game", "instructions for my game",
             "write instructions", "writing instructions", "write the instructions", "rules so people",
             "rules easy to understand", "rules clear"],
     "also": [_BOARD + ["game"]],
     "not": _NOT_VIDEO + ["house rules", "teach*", "learn the rules", "explain the rules to"],
     "weight": 0.2,
     "answers": ["Start with the goal and how you win, then setup, what happens on a turn, step by step, and how the game "
                 "ends, with a photo or diagram of the setup and worked examples of tricky moves. Use one name for each "
                 "thing throughout, bold key terms, and add a one-page reference sheet. Then do a blind test: give the "
                 "rules to people who've never played and watch without helping; every question they ask is something "
                 "to fix."],
     "ask": ""},
    {"id": "ent.play_asks.playtest",
     "any": ["playtest*", "play test*", "test my game", "test the game", "testing my game", "testing the game",
             "test it", "testers", "test my board game"],
     "also": [_BOARD + ["prototype*", "game i designed", "game i made"]],
     "not": _NOT_VIDEO + ["beta", "software"],
     "weight": 0.2,
     "answers": ["Play it solo first, running every seat yourself to catch broken rules, then with friends, then with "
                 "strangers, since friends are too polite. Watch quietly while they play, note where people get "
                 "confused, bored or stuck, and ask what they'd change; track how long games last and who wins from "
                 "which seat. Change one thing at a time between sessions, and look for local game-design meetups or "
                 "online playtest groups like Break My Game."],
     "ask": ""},
    {"id": "ent.play_asks.swiss_format",
     "any": ["swiss"],
     "also": [["tournament*", "format", "system", "pairing*", "rounds", "bracket*", "chess", "event"]],
     "not": ["cheese", "army knife", "chocolate", "alps", "switzerland", "bank*", "francs", "watch*", "chard",
             "roll", "steak", "fondue", "train*", "ski*", "passport"],
     "weight": 0.2,
     "answers": ["In a Swiss-system tournament nobody is knocked out: everyone plays every round, and each round you're "
                 "paired with someone on the same or a similar score, so winners meet winners and you never face the "
                 "same opponent twice. After a set number of rounds, often four to seven, the player with the most "
                 "points wins, usually 1 for a win and a half for a draw in chess, with tiebreaks like Buchholz, the "
                 "total of your opponents' scores, settling ties."],
     "ask": ""},
    {"id": "ent.play_asks.school_esports_team",
     "any": ["esports team", "esports club", "esports program*", "e sports team", "e sports club", "gaming club",
             "gaming team", "esports league", "varsity esports"],
     "also": [["school", "high school", "middle school", "students", "student", "my daughter's", "my son's", "join",
               "joining", "starting", "start", "coach"]],
     "not": ["scholarship*", "go pro", "pro team", "professional", "college", "university"],
     "weight": 0.2,
     "answers": ["A school esports team works like any other club: students play team games such as Rocket League, "
                 "Overwatch 2, League of Legends or Super Smash Bros. against other schools, usually through leagues "
                 "like PlayVS or the North America Scholastic Esports Federation, with weekly matches online and a "
                 "teacher as coach. Practice means scrimmages, replay reviews and teamwork drills a few times a week, "
                 "and it can lead to college esports scholarships."],
     "ask": ""},
    {"id": "ent.play_asks.watch_esports",
     "any": ["watch", "stream*", "livestream*", "follow"],
     "also": [["esports", "e sports", "league of legends worlds", "lol worlds", "valorant champions", "pro matches",
               "pro games", "counter strike major", "cs2 major", "the international", "overwatch league", "lck",
               "lec", "lcs", "vct"],
              ["where", "how", "which channel", "what channel", "what app", "website", "can i", "can you"]],
     "not": ["my kid", "my son", "too much", "screen time", "addict*", "bet*", "gambl*"],
     "weight": 0.2,
     "answers": ["Almost all esports stream free on Twitch and YouTube: Riot's official channels show League of Legends "
                 "and Valorant, while ESL, BLAST and PGL stream Counter-Strike and Dota 2, and lolesports.com and "
                 "valorantesports.com have schedules and replays. Liquipedia lists every tournament's dates and "
                 "brackets, and big finals sell arena tickets if you want to watch in person."],
     "ask": ""},
    {"id": "ent.play_asks.choices_matter",
     "any": ["choices", "choice", "decisions", "branching", "multiple endings", "different endings"],
     "also": [["game", "games", "mass effect", "the witcher", "witcher", "baldur's gate", "baldurs gate",
               "detroit become human", "until dawn", "telltale", "the walking dead game", "rpg*", "video game*"],
              ["matter", "change", "changes", "affect*", "really", "actually", "make a difference", "impact"]],
     "not": ["board game*", "parenting", "career", "life choices", "college", "school"],
     "weight": 0.2,
     "answers": ["Partly: games like Mass Effect, The Witcher 3 and Baldur's Gate 3 really do track your decisions, "
                 "changing who lives, which allies stay and which ending you get, but most bend back toward the same "
                 "main story so it stays finishable. Telltale-style games like The Walking Dead mostly change scenes and "
                 "dialogue, while Detroit: Become Human and Until Dawn branch hard, with very different endings."],
     "ask": ""},
    {"id": "ent.play_asks.ludonarrative",
     "any": ["ludonarrative*", "ludo narrative*"],
     "weight": 0.2,
     "answers": ["Ludonarrative dissonance is when what a game makes you do clashes with the story it tells: the classic "
                 "example is Uncharted's Nathan Drake, a charming, likable hero in cutscenes who kills hundreds of "
                 "people in play. Designer Clint Hocking coined the term in 2007 in a critique of BioShock. Games avoid "
                 "it by letting the mechanics carry the story, the way Papers, Please makes you feel the pressure of "
                 "its border guard's job."],
     "ask": ""},
    {"id": "ent.play_asks.games_as_art",
     "any": ["art", "art form", "artform", "artistic", "works of art", "work of art"],
     "also": [["video game*", "videogame*", "games", "gaming"],
              ["considered", "count", "counts", "real art", "be art", "is art", "are art", "really", "as art",
               "an art"]],
     "not": ["concept art", "pixel art", "art style", "game art", "draw*", "art school", "career", "job*", "make art",
             "art supplies", "nft*", "board game*", "art games for kids", "cover art"],
     "weight": 0.1,
     "answers": ["Many people now say yes: games combine writing, visual art, music and acting, and add something no "
                 "other art form has, the player's own choices. The Smithsonian American Art Museum ran an exhibition "
                 "called The Art of Video Games in 2012, the same year MoMA added games like Pac-Man and Tetris to its "
                 "collection, and Journey, Shadow of the Colossus, Disco Elysium and The Last of Us are often held up as "
                 "proof."],
     "ask": ""},
    {"id": "ent.play_asks.write_game_story",
     "any": ["write the story", "writing the story", "write a story", "story for my game", "story for a game",
             "story for a video game", "game story", "game's story", "narrative for my game", "plot for my game",
             "write my game", "writing my game", "game writing", "narrative design*", "story for the game"],
     "also": [["game", "games", "video game*", "rpg", "my game"]],
     "not": ["board game*", "card game*", "tabletop", "dnd", "d&d", "dungeons"],
     "weight": 0.2,
     "answers": ["Start from what the player does, not the plot: decide what they'll spend the game doing and feeling, "
                 "then build a story that gives those actions meaning. Write a one-line premise, a hero with a clear "
                 "goal and an obstacle, and a short outline of beginning, middle and end, then tell as much as you can "
                 "through levels, items and dialogue, keeping cutscenes short. Twine and Ink are free tools for "
                 "drafting branching dialogue."],
     "ask": ""},
]
