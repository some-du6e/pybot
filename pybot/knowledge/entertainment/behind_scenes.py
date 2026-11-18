"""How entertainment works behind the scenes, for asks that used to fall back: band riders, moving a tour from
city to city, touring without burning out, how esports teams practice, esports at the Olympics, how long a
game takes to make, narrative designers, why Greek actors wore masks, who played women in Shakespeare's
day, board game conventions, and two social media asks (a teen's private account, location tags)."""

_MUSICIANS = ["band", "bands", "artist*", "musician*", "singer*", "rapper*", "performer*", "pop star*", "rock star*",
              "rockstar*", "celebrit*", "dj", "djs", "comedian*"]
_ESPORTS = ["esports", "e sports", "pro gamer*", "professional gamer*", "gaming team*", "league of legends", "valorant",
            "counter strike", "cs2", "csgo", "dota*", "overwatch league", "competitive gaming", "fortnite pros"]

ENTRIES = [
    {"id": "ent.behind_scenes.rider",
     "any": ["rider", "riders", "tour rider*", "hospitality rider*", "technical rider*", "concert rider*"],
     "also": [_MUSICIANS + ["tour", "tours", "touring", "concert*", "backstage", "dressing room*", "gig", "gigs",
                            "contract*", "green room*", "m and m*", "m&m*", "venue*", "promoter*"]],
     "not": ["insurance", "policy", "policies", "bike*", "bicycle*", "horse*", "ghost", "easy rider", "switch", "swap",
             "uber", "lyft", "bus", "train", "subway", "motorcycl*", "dirt bike*", "bull rider*", "single rider*",
             "rough rider*", "knight rider", "legislation", "bill", "congress", "senate", "ride share*", "rideshare*"],
     "answers": ["A rider is the part of a performer's contract that lists what the venue or promoter has to provide. "
                 "The technical rider covers the stage, sound and lighting gear and crew, and the hospitality rider "
                 "covers the dressing room, food, drinks and towels. Van Halen famously asked for a bowl of M&Ms with "
                 "the brown ones removed, as a quick test of whether the promoter had read the safety details."],
     "ask": ""},
    {"id": "ent.behind_scenes.tour_logistics",
     "any": ["city to city", "one city to the next", "between cities", "between shows", "show to show",
             "venue to venue", "transport*", "move", "moves", "moving", "haul*", "truck*", "tour bus*", "tour buses",
             "get around", "get from"],
     "also": [_MUSICIANS + ["tour", "tours", "touring", "stadium show*", "world tour*", "concert tour*"],
              ["gear", "equipment", "instruments", "stage", "stages", "set", "sets", "lights", "lighting", "sound",
               "amps", "drums", "everything", "it all", "trucks", "buses", "bus", "travel", "the show"],
              ["how do", "how does", "how did", "how are", "how is", "how they", "how bands", "how artists", "how"]],
     "not": ["moving on", "move on", "dance move*", "stage move*", "move forward", "move to", "moving to", "moved to",
             "house", "home", "apartment", "job"],
     "answers": ["Big tours move their gear in fleets of semi-trucks, often a few dozen for a stadium show, and many "
                 "carry two or three identical stage sets that leapfrog ahead, so one is being built in the next city "
                 "while the band plays. The band and crew ride tour buses overnight or fly, and overseas legs ship "
                 "gear by air freight or sea containers. Smaller bands pack everything into a van and trailer."],
     "ask": ""},
    {"id": "ent.behind_scenes.tour_burnout",
     "any": ["burn out", "burnout", "burning out", "burned out", "burnt out", "exhausted", "exhausting", "tired",
             "stay healthy", "stay sane", "cope", "keep up the energy", "keep their energy", "keep up", "survive",
             "rest", "lose their voice", "voice"],
     "also": [["tour", "tours", "touring", "on the road"],
              _MUSICIANS],
     "not": ["walking tour*", "guided tour*", "bus tour*", "tour guide*", "campus tour*", "house tour*", "virtual tour*",
             "tour de france", "golf*", "tennis", "pga"],
     "answers": ["They plan rest into the schedule: days off every few shows, sleeping on the bus while it drives "
                 "overnight, and breaks of a few weeks between legs. Singers protect their voices with warm-ups, steam "
                 "and quiet days, and many artists keep fit, eat on a routine, skip the parties and bring family or a "
                 "therapist on the road. More stars now shorten or postpone tours to protect their mental health."],
     "ask": ""},
    {"id": "ent.behind_scenes.esports_practice",
     "any": ["practice*", "practise*", "train", "trains", "training", "scrim*", "prepare*", "schedule", "routine",
             "day in the life", "typical day", "hours a day"],
     "also": [_ESPORTS],
     "not": ["olympic*", "money", "salary", "salaries", "earn*", "paid", "noticed", "scouted", "recruit*", "go pro",
             "going pro", "turn pro", "become a pro", "get signed", "join a team", "make it"],
     "weight": 0.15,
     "answers": ["Pro esports teams train like sports teams, often 8 to 12 hours a day. Most of it is scrims, practice "
                 "matches against other pro teams, plus reviewing recordings of their own and rivals' games with "
                 "coaches and analysts, and solo ranked play to keep individual skills sharp. Many teams also build in "
                 "exercise, sleep routines and sports psychologists to avoid burnout."],
     "ask": ""},
    {"id": "ent.behind_scenes.esports_olympics",
     "any": ["olympic*"],
     "also": [_ESPORTS + ["video game*", "gaming", "gamers"]],
     "not": ["special olympics", "weightlift*", "lifting"],
     "weight": 0.1,
     "answers": ["Not as a regular Olympic sport yet. The IOC held its first Olympic Esports Week in Singapore in 2023 "
                 "and has been working on a separate Olympic Esports Games, but no video game is part of the Summer or "
                 "Winter program. Esports were already medal events at the 2022 Asian Games in Hangzhou, with titles "
                 "like League of Legends, Dota 2 and EA Sports FC Online."],
     "ask": ""},
    {"id": "ent.behind_scenes.game_dev_time",
     "any": ["how long", "how many years", "how much time", "take to make", "take to develop", "take to build",
             "years to make", "years to develop"],
     "also": [["video game*", "game", "games", "indie game*", "mobile game*"],
              ["make", "made", "making", "develop", "developed", "developing", "development", "build", "built",
               "create", "created", "creating", "design", "designed", "program", "programmed", "code", "coded"]],
     "not": ["play", "playing", "beat", "finish", "complete", "load*", "download*", "install*", "update*",
             "board game*", "card game*", "football", "soccer", "basketball", "baseball", "hockey", "match", "tennis",
             "golf", "learn*", "course*", "degree*", "school"],
     "answers": ["A big-budget game usually takes three to five years with a team of hundreds, and the biggest, like "
                 "Red Dead Redemption 2, take around eight. Indie games often take one to four years with a handful of "
                 "people (Stardew Valley's creator made it alone in about four and a half), while a simple mobile game "
                 "can be built in a few months."],
     "ask": ""},
    {"id": "ent.behind_scenes.narrative_designer",
     "any": ["narrative designer*", "narrative design", "game writer*", "video game writer*", "writers for video games",
             "write for video games", "writing for video games", "writing for games"],
     "answers": ["A narrative designer shapes how a game tells its story. Working with the writers and level designers, "
                 "they plan the plot and characters, then decide how the story reaches the player, through quests, "
                 "dialogue choices, cutscenes and the world itself, so that what you do in the game fits the story "
                 "it's telling."],
     "ask": ""},
    {"id": "ent.behind_scenes.greek_masks",
     "any": ["mask", "masks"],
     "also": [["greek*", "greece", "ancient", "athens", "athenian*", "sophocles", "aeschylus", "euripides"],
              ["actor*", "theater", "theatre", "play", "plays", "drama", "tragedy", "tragedies", "comedy", "comedies",
               "stage", "perform*", "wear", "wore", "worn", "chorus"]],
     "not": ["covid", "face mask*", "surgical", "n95", "halloween", "costume*", "skin*", "sheet mask*", "clay mask*",
             "hair mask*", "gas mask*", "egypt*", "tutankhamun", "pharaoh*", "noh", "kabuki", "venetian", "carnival"],
     "answers": ["Greek actors wore masks so that everyone in huge open-air theaters, some seating over 15,000 people, "
                 "could see from far away who each character was and how they felt. Only three actors played all the "
                 "speaking roles in a tragedy, so swapping masks let one man play several parts, women included. The "
                 "smiling and frowning masks of comedy and tragedy are still theater's symbol."],
     "ask": ""},
    {"id": "ent.behind_scenes.women_on_stage",
     "any": ["women", "woman", "female", "females", "girls", "actress*", "female roles", "women's roles",
             "female parts", "women's parts"],
     "also": [["shakespeare*", "elizabethan", "the globe", "globe theatre", "globe theater", "1500s", "1600s",
               "16th century", "17th century", "renaissance"],
              ["act", "acted", "acting", "actor*", "actress*", "allowed", "perform*", "on stage", "onstage",
               "played by", "play the", "played the", "boy actors", "boys"]],
     "not": ["playwright*", "writer*", "write", "wrote", "author*", "poet*", "wife", "daughter*", "queen",
             "characters"],
     "answers": ["No. In Shakespeare's England only men and boys acted on the public stage, so teenage boys played the "
                 "women's parts, like Juliet, Ophelia and Lady Macbeth. Women first acted professionally on the English "
                 "stage in 1660, when Charles II reopened the theaters after the Puritans closed them, though "
                 "actresses were already performing in Italy, Spain and France by then."],
     "ask": ""},
    {"id": "ent.behind_scenes.board_game_convention",
     "any": ["convention*", "expo", "expos", "gen con", "spiel essen", "essen spiel", "pax unplugged", "game fair*",
             "game festival*"],
     "also": [["board game*", "boardgame*", "tabletop", "card game*", "dungeons and dragons", "dnd", "warhammer",
               "magic the gathering", "catan", "gen con", "spiel essen", "essen spiel", "pax unplugged"]],
     "not": ["comic con", "anime", "cosplay*", "tattoo*", "wedding*", "geneva convention*", "naming convention*",
             "video game*"],
     "answers": ["Picture a huge hall full of tables where thousands of people play games all day: you can borrow "
                 "titles from a free game library, try new releases at publishers' demo tables, join tournaments and "
                 "pick up games, often at a discount. The biggest are Spiel in Essen, Germany, with about 200,000 "
                 "visitors, and Gen Con in Indianapolis, and going alone is easy, since people happily invite you to "
                 "a table."],
     "ask": ""},
    {"id": "ent.behind_scenes.teen_private_account",
     "any": ["private", "privacy", "public"],
     "also": [["instagram", "insta", "tiktok", "snapchat", "account", "accounts", "profile*", "social media",
               "youtube channel*"],
              ["daughter*", "son", "sons", "teen", "teens", "teenager*", "teenage", "kid", "kids", "child", "children",
               "tween*", "12 year old*", "13 year old*", "14 year old*", "15 year old*", "16 year old*",
               "stepdaughter*", "stepson*", "niece*", "nephew*"]],
     "not": ["private school*", "public school*", "private tutor*", "public speaking", "in public", "public transport*",
             "bank account*", "savings account*", "college account*", "529"],
     "answers": ["Yes, for a young teen a private account is the safer choice: only followers they approve can see "
                 "their posts, and strangers can't reach them as easily. Instagram and TikTok already make accounts "
                 "for under-16s private by default, and Instagram needs a parent's OK to change that. Go through the "
                 "settings together, turn off location sharing, and agree they only accept people they know in real "
                 "life."],
     "ask": ""},
    {"id": "ent.behind_scenes.location_tagging",
     "any": ["location tag*", "geotag*", "tag my location", "tag the location", "tagging my location",
             "tag where i am", "share my location", "sharing my location", "location on my posts", "location services",
             "location sharing", "post my location", "posting my location", "tag locations", "tagging locations"],
     "also": [["post", "posts", "posting", "photo*", "picture*", "pics", "instagram", "facebook", "tiktok", "snapchat",
               "snap map", "social media", "story", "stories", "online", "vacation*", "holiday*", "trip"]],
     "not": ["find my", "life360", "parents", "boyfriend", "girlfriend", "husband", "wife", "partner", "my son",
             "my daughter", "uber", "google maps", "battery"],
     "answers": ["Usually yes, at least while you're still there: tagging where you are in real time tells people where "
                 "to find you and when your home is empty, so post locations after you've left, and never tag your "
                 "home, your kids' school or your workplace. In your phone's settings, turn off location access for "
                 "the camera and social apps too, which keeps GPS data out of your photos."],
     "ask": ""},
]
