"""Movie and TV asks that fell back or got the wrong facet in the round-4 sweep (task #669):
Metacritic against Rotten Tomatoes, writing a review, review bombing, cinema subscriptions, babies at
the movies, how effects are made (green screen, motion capture, stunts, why CGI looks fake), watching
together online, TV formats (anthology, multi-camera, laugh tracks, dramedy), buying official or
spotting fake merch, and whether a show gets better (the three-episode rule, The Wire, The Office).
Each needs its own ask words, so a show or film name alone never fires."""

_SCREEN = ["show", "shows", "series", "season*", "episode*", "tv", "sitcom*", "drama*", "netflix", "hbo", "hulu",
           "streaming"]

ENTRIES = [
    {"id": "ent.screen_asks.metacritic",
     "any": ["metacritic", "metascore", "meta critic", "rotten tomatoes", "tomatometer", "imdb"],
     "also": [["metacritic", "metascore", "meta critic"]],
     "weight": 0.2,
     "answers": ["Rotten Tomatoes counts how many critics liked a film at all, so 85% means 85% gave it a positive "
                 "review, even a mild one. Metacritic averages how much they liked it, turning each review into a 0 to "
                 "100 score and weighting well-known critics more, so it separates good from great better: a "
                 "crowd-pleaser can be 90% on Rotten Tomatoes but only 70 on Metacritic. A Metascore above 80 usually "
                 "means a standout."],
     "ask": ""},
    {"id": "ent.screen_asks.write_review",
     "any": ["write a review", "write reviews", "write movie reviews", "write film reviews", "writing reviews",
             "writing movie reviews", "writing film reviews", "writing a review", "write a movie review",
             "write a film review", "review writing", "structure a review", "structure my review", "structure one",
             "good review", "start writing reviews", "my first review"],
     "also": [["movie*", "film*", "cinema", "show*", "tv", "letterboxd"]],
     "not": ["restaurant*", "product*", "amazon", "yelp", "google review*", "book review*", "employee*",
             "performance review*", "app store", "hotel*"],
     "weight": 0.2,
     "answers": ["Open with your verdict and a hook, then set up the premise in two or three sentences without spoiling "
                 "anything past the first act. Spend most of the review on why it works or doesn't, the acting, "
                 "writing, direction, look and sound, using one or two specific scenes as evidence, and end with who'd "
                 "enjoy it. Around 400 to 800 words is plenty, and cross-posting to Letterboxd helps you find readers."],
     "ask": ""},
    {"id": "ent.screen_asks.review_bombing",
     "any": ["review bomb*", "review bombed", "review bombing", "bombed with reviews", "brigading", "brigaded"],
     "weight": 0.2,
     "answers": ["Review bombing is when large numbers of people flood a film, show or game with negative user ratings at "
                 "once, often without having seen it, to protest something like a casting choice, a creator's comments "
                 "or a business decision. It drags down audience scores on Rotten Tomatoes, IMDb, Metacritic and Steam, "
                 "so critics' reviews, or Rotten Tomatoes' verified audience score, which only counts people who bought "
                 "tickets, are a better guide."],
     "ask": ""},
    {"id": "ent.screen_asks.movie_subscription",
     "any": ["amc a list", "stubs a list", "a list membership", "a list subscription", "regal unlimited",
             "cinemark movie club", "moviepass", "movie pass", "movie subscription*", "cinema subscription*",
             "theater subscription*", "theatre subscription*", "unlimited card", "odeon limitless",
             "cineworld unlimited", "movie club membership"],
     "also": [["worth", "deal", "cost*", "price", "how much", "save", "money", "pay", "month*", "good", "is it",
               "should i", "how does", "how do", "what is", "benefit*", "subscription*", "membership"]],
     "weight": 0.2,
     "answers": ["It pays off at about two films a month: AMC Stubs A-List costs roughly $20 to $25 a month, depending on "
                 "your state, and covers up to three movies a week, including IMAX and Dolby, with reserved seats. "
                 "Regal Unlimited works the same way at Regal, Cinemark Movie Club is about $10 a month for one ticket "
                 "plus snack discounts, and MoviePass is back with cheaper credit plans. At under two visits a month, "
                 "discount Tuesdays are cheaper."],
     "ask": ""},
    {"id": "ent.screen_asks.baby_at_movies",
     "any": ["baby", "babies", "infant*", "newborn*", "month old", "lap child", "lap baby"],
     "also": [["movie theater*", "movie theatre*", "cinema*", "the movies", "theater", "theatre", "screening*", "amc",
               "regal", "cinemark"],
              ["bring", "take", "taking", "okay", "ok", "allowed", "can i", "can we", "should i", "rude", "free"]],
     "not": ["birth", "movie about", "film about", "baby driver", "boss baby", "baby shark", "screen time", "tv",
             "netflix", "cartoon*", "pregnan*", "broadway", "musical", "play"],
     "weight": 0.2,
     "answers": ["Yes, especially at a parent-and-baby screening: many cinemas run them on weekday mornings with the "
                 "lights partly up, the volume lower and nobody minding a crying baby, like Alamo Drafthouse's Baby Day "
                 "or Picturehouse's Big Scream in the UK. At a regular showing, babies under two often get in free on "
                 "your lap; pick a quiet daytime show, sit on an aisle near the exit, and bring baby ear defenders, "
                 "since cinemas are loud."],
     "ask": ""},
    {"id": "ent.screen_asks.green_screen",
     "any": ["green screen*", "greenscreen*", "chroma key*", "chromakey"],
     "not": ["zoom", "teams", "stream*", "twitch", "obs", "tiktok", "video call*", "photo booth", "buy", "best green",
             "cheap", "kit", "my videos", "my youtube"],
     "weight": 0.2,
     "answers": ["Actors perform in front of an evenly lit, bright green or blue backdrop, and software removes every pixel "
                 "of that exact color, a process called chroma keying, so artists can drop in a digital set, a location "
                 "or effects behind them. Green is used because it's far from any skin tone and cameras pick it up "
                 "cleanly; blue suits night scenes or shots with something green in them. Many big productions now use "
                 "giant LED walls instead, like The Mandalorian's StageCraft, which show the background live on set."],
     "ask": ""},
    {"id": "ent.screen_asks.motion_capture",
     "any": ["motion capture", "mocap", "mo cap", "performance capture", "gollum", "andy serkis", "thanos",
             "dots on their face", "suits with dots", "suit with dots", "balls on their suits"],
     "also": [["how", "made", "make", "work*", "done", "do they", "actor", "actors", "real", "cgi", "animated",
               "effect*", "played"]],
     "not": ["costume*", "cosplay", "halloween", "comic*", "snap", "infinity stones", "sports", "gait", "physical therapy"],
     "weight": 0.2,
     "answers": ["Motion capture records a real actor's performance and transfers it to a digital character: the actor "
                 "wears a tight suit covered in reflective markers while dozens of cameras track them, and animators map "
                 "the movement onto the CGI model. Gollum was the breakthrough, with Andy Serkis acting every scene on "
                 "set and again in the capture suit, and today head-mounted cameras film actors' faces too, as with "
                 "Caesar in Planet of the Apes, Thanos and the Na'vi in Avatar."],
     "ask": ""},
    {"id": "ent.screen_asks.cgi_looks_fake",
     "any": ["cgi", "vfx", "visual effects", "special effects", "computer graphics", "computer generated"],
     "also": [["fake", "bad", "worse", "cheap", "cheaper", "unrealistic", "unconvincing", "weird", "rushed", "awful",
               "terrible", "plastic", "like a video game", "off"],
              ["why", "how come", "what makes", "reason"]],
     "weight": 0.1,
     "answers": ["Mostly time and money: studios lock release dates early and keep changing scenes late, so effects houses "
                 "work to rushed deadlines without enough time to get lighting, weight and texture right. CGI also "
                 "looks fake when nothing real was filmed, since the light doesn't match the set and actors are "
                 "reacting to a tennis ball. The best-looking films, like Mad Max: Fury Road or Top Gun: Maverick, start "
                 "from real footage and use CGI to extend it."],
     "ask": ""},
    {"id": "ent.screen_asks.stunts",
     "any": ["stunt*", "stuntman", "stuntmen", "stuntwoman", "stunt double*", "stunt performer*"],
     "also": [["how", "safe", "safely", "do they", "done", "dangerous", "hurt", "injur*", "real"]],
     "not": ["bike*", "bmx", "skate*", "scooter*", "trampoline", "parkour", "tiktok", "dirt bike*", "become",
             "career", "school"],
     "weight": 0.2,
     "answers": ["Stunts are planned and rehearsed for weeks by a stunt coordinator: falls land on hidden pads, airbags or "
                 "stacked boxes, jumps use wires and harnesses that are erased later, and breakaway glass, bottles and "
                 "furniture are made of resin, sugar or balsa. Car crashes use reinforced cars with roll cages, racing "
                 "seats and fire-safe fuel tanks, sometimes steered by a hidden pod driver, and camera angles make it "
                 "all look closer and faster than it was."],
     "ask": ""},
    {"id": "ent.screen_asks.watch_together",
     "any": ["watch together", "watch it together", "watch shows together", "watch movies together",
             "watch a movie together", "watch a show together", "watch something together", "watch party",
             "teleparty", "netflix party", "groupwatch", "shareplay", "same time"],
     "also": [["online", "long distance", "another state", "another city", "far away", "different state*",
               "different cit*", "different countr*", "remote*", "apart", "virtual*", "over video", "facetime",
               "discord", "zoom", "sync*", "teleparty", "watch party", "netflix party", "shareplay"]],
     "weight": 0.2,
     "answers": ["Use a watch-party tool: Teleparty is a free browser extension that syncs Netflix, Disney+, Hulu, Max and "
                 "Prime Video on computers and adds a chat, and if you both have Apple devices, SharePlay over FaceTime "
                 "keeps the show in sync while you see and hear each other. You each need your own subscription; "
                 "otherwise, one of you can share a screen on a Discord call."],
     "ask": ""},
    {"id": "ent.screen_asks.anthology",
     "any": ["anthology", "anthologies"],
     "also": [_SCREEN],
     "not": ["book*", "poem*", "poetry", "short stories", "comic*"],
     "weight": 0.15,
     "answers": ["An anthology series tells a new, self-contained story each season or each episode, usually with a new "
                 "cast and setting, so you can start anywhere. Black Mirror and The Twilight Zone change stories every "
                 "episode, while True Detective, Fargo, American Horror Story and The White Lotus start fresh each "
                 "season, often bringing actors back in new roles."],
     "ask": ""},
    {"id": "ent.screen_asks.multi_camera",
     "any": ["multi camera", "multicamera", "multi cam", "multicam", "single camera", "single cam", "three camera"],
     "also": [["sitcom*", "show*", "comedy", "comedies", "tv", "series", "filmed", "shot"]],
     "not": ["security", "dashcam", "phone", "doorbell", "webcam*"],
     "weight": 0.2,
     "answers": ["A multi-camera sitcom, like Friends, Seinfeld or The Big Bang Theory, is staged on sets in front of a "
                 "live studio audience with three or four cameras rolling at once, so you hear real laughter and the "
                 "look is bright, stagey and joke-driven. A single-camera comedy, like The Office, Parks and Recreation "
                 "or Abbott Elementary, is filmed shot by shot like a movie, often on location, with no laugh track and "
                 "a quicker, more natural style."],
     "ask": ""},
    {"id": "ent.screen_asks.laugh_track",
     "any": ["laugh track*", "canned laughter", "canned laugh*", "fake laugh*", "laughing in the background",
             "studio audience", "live audience laugh*"],
     "also": [["sitcom*", "show*", "tv", "comedy", "comedies", "friends", "big bang theory", "seinfeld", "why", "real",
               "fake"]],
     "weight": 0.2,
     "answers": ["Laugh tracks began in 1950s TV, when producers found people laughed more at home when they heard others "
                 "laughing. Many classic sitcoms, like Friends and Seinfeld, were taped in front of a live studio "
                 "audience, with the real laughs evened out later, while canned laughter filled in for shows without "
                 "one. Most modern single-camera comedies, like The Office, dropped it for a more natural feel."],
     "ask": ""},
    {"id": "ent.screen_asks.dramedy",
     "any": ["dramedy", "dramedies", "comedy drama*", "comedic drama*", "dramatic comed*", "sadcom*"],
     "weight": 0.2,
     "answers": ["A dramedy mixes comedy and drama in roughly equal parts: real laughs alongside serious, emotional "
                 "storylines, usually without a laugh track. Ted Lasso, The Bear, Shrinking, Orange Is the New Black "
                 "and Gilmore Girls are well-known TV examples, and films like Little Miss Sunshine and Lady Bird work "
                 "the same way."],
     "ask": ""},
    {"id": "ent.screen_asks.official_merch",
     "any": ["merch", "merchandise", "official merch*", "licensed merch*", "show merch", "fan merch"],
     "also": [["where", "buy", "shop", "store", "stores", "website", "official", "find"],
              _SCREEN + ["the office", "friends", "stranger things", "wednesday", "game of thrones", "grey's anatomy",
                         "gilmore girls", "supernatural", "seinfeld", "the simpsons", "breaking bad", "bluey",
                         "favorite show"]],
     "not": ["band", "concert*", "tour", "sell*", "make merch", "design merch", "fake", "counterfeit", "knockoff*",
             "bootleg*", "anime"],
     "weight": 0.1,
     "answers": ["The show's official store is the safest bet: the NBC Store has The Office and Parks and Rec, the "
                 "Netflix Shop covers Stranger Things, Wednesday and other Netflix series, the HBO Shop has Game of "
                 "Thrones and other HBO shows, and shopDisney has Disney, Marvel and Star Wars. Hot Topic, BoxLunch and "
                 "Target also sell licensed merch, and Etsy is good for fan-made pieces."],
     "ask": ""},
    {"id": "ent.screen_asks.fake_merch",
     "any": ["fake", "counterfeit", "knockoff*", "knock off*", "bootleg*", "legit", "real or fake", "genuine",
             "authentic", "official or not"],
     "also": [["merch", "merchandise", "funko*", "collectible*", "figure*", "figurine*", "shirt*", "t shirt*",
               "hoodie*", "poster*", "plush*"]],
     "not": ["shoes", "sneakers", "bag*", "handbag*", "designer", "watch*", "jewelry", "airpods", "ticket*",
             "reviews", "money", "id", "followers"],
     "weight": 0.2,
     "answers": ["Look for the licensing marks: real merch carries a copyright line and the studio's logo on the tag, box "
                 "or print, like '© Netflix' or '™ & © Warner Bros.', with crisp printing and correct spelling. Red "
                 "flags are prices far below retail, blurry or stock photos, misspelled names, new sellers with no "
                 "reviews and slow overseas shipping. Buying from the show's official shop or big licensed retailers "
                 "like Hot Topic, BoxLunch or Target avoids the risk."],
     "ask": ""},
    {"id": "ent.screen_asks.give_a_show_time",
     "any": ["how many episodes should i", "how many episodes do i", "how many episodes before",
             "how many episodes to give", "how many episodes until", "how many episodes does it take",
             "give up on a show", "give up on it", "give up on a series", "give a show", "give a new show",
             "three episode rule", "3 episode rule", "before i give up", "before giving up", "before i quit",
             "before quitting", "drop a show", "stop watching a show", "gets good", "get good", "gets better",
             "get better", "worth sticking with", "stick with it", "stick with a show", "slow start"],
     "also": [_SCREEN],
     "not": ["the office", "the wire", "relationship*", "my grades", "my health", "sleep", "skin", "anxiety",
             "depression", "pain", "injur*", "game*", "book*", "novel*"],
     "weight": 0.1,
     "answers": ["Most people give a new show three episodes: pilots are often clunky, and by the third episode the "
                 "characters and tone have usually settled, so if you still don't care what happens next, it's fine to "
                 "drop it. Some shows famously take longer: Parks and Recreation and The Good Place get much better "
                 "after season 1, and Star Trek: The Next Generation finds its feet in season 3, so check whether fans "
                 "say it gets better and when."],
     "ask": ""},
    {"id": "ent.screen_asks.the_wire",
     "any": ["the wire"],
     "also": [["worth", "watch*", "good", "best show", "overrated", "start", "should i", "binge", "season*",
               "episode*", "hbo", "show", "series"]],
     "not": ["charger", "cable", "electric*", "fence", "outlet", "plug", "headphone*", "earbud*", "transfer", "money",
             "bank", "copper", "live wire", "ground wire", "hanger", "bra", "braces", "wreath", "craft*"],
     "weight": 0.2,
     "answers": ["Yes, if you like slow, novel-like drama: The Wire follows Baltimore's drug war through the police, the "
                 "dealers, the docks, City Hall, the schools and the newspaper over five seasons, and many critics call "
                 "it the best TV show ever made. It starts slowly, with dense slang and a big cast, so give it four or "
                 "five episodes and turn on subtitles; season 4, about four schoolboys, is often called its peak."],
     "ask": ""},
    {"id": "ent.screen_asks.office_season_one",
     "any": ["the office"],
     "also": [["season 1", "first season", "season one", "get better", "gets better", "get good", "gets good", "skip",
               "worth", "pilot", "first few episodes", "start with", "where to start", "where should i start"]],
     "not": ["back to the office", "at the office", "in the office", "to the office", "office chair*",
             "office party", "office job", "home office", "office supplies", "office space", "post office",
             "doctor's office"],
     "weight": 0.2,
     "answers": ["Yes, a lot: season 1 is only six episodes and copies the British original's awkward, bleak tone, but "
                 "from season 2 Michael becomes more lovable, Jim and Pam's story takes off and the show finds its own "
                 "heart. Many fans suggest starting with season 2 and going back to season 1 later; seasons 2 to 5 are "
                 "usually called its best."],
     "ask": ""},
]
