"""Apps by purpose for media and pastimes: podcasts, streaming films and TV, news, radio, naming a
song, tuners, printing photos, drawing, chess and fantasy sports. Same three-part match as apps.py:
an app word, the purpose and a recommendation ask."""

from .apps import APP, APP_TROUBLE, KIDS, LIST_ASK, OTHER_SOFTWARE, answer

_SITES = ["website", "websites", "site", "sites"]
_LANGUAGES = ["language", "languages", "spanish", "french", "german", "italian", "japanese", "korean", "chinese",
              "mandarin", "portuguese", "english"]
# Making media rather than finding it: software.py and the hobby entries answer those.
_MAKING = ["start a", "starting a", "my own", "make a", "making a", "create a", "creating a", "record*", "host*",
           "microphone*", "mic", "equipment", "launch*", "grow my", "monetiz*", "sponsor*"]

_STREAMING = ("Netflix has the biggest mix of original series and films, Disney+ covers Disney, Pixar, Marvel and "
              "Star Wars, HBO Max has HBO's acclaimed dramas, and Prime Video comes with Amazon Prime; Hulu, "
              "Peacock, Paramount+ and Apple TV round out the big names. Most offer a cheaper plan with ads, and "
              "you can switch month to month to follow the shows you want.")

ENTRIES = [
    {"id": "technology.apps.podcasts",
     "any": APP,
     "also": [["podcast", "podcasts"], LIST_ASK + ["listen to", "listening to"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + _LANGUAGES + _MAKING,
     "ask": "What kinds of shows do you like?",
     "answers": [answer("Spotify and Apple Podcasts (built into iPhones) are the most popular and free, and YouTube "
                        "carries many video podcasts too. Pocket Casts is the favorite of heavy listeners on iPhone "
                        "and Android, with great speed controls and syncing, Overcast is a polished free iPhone app "
                        "that trims silences, and Castbox is a good free pick on Android.")]},
    {"id": "technology.apps.video_streaming",
     "any": APP + ["streaming service", "streaming services", "streaming platform", "streaming platforms",
                   "streaming site", "streaming sites", "streaming subscription*", "service", "services",
                   "platform", "platforms", "subscription", "subscriptions"],
     "also": [["movie", "movies", "film", "films", "tv shows", "tv series", "watch tv", "watching tv", "series",
               "television", "documentaries", "documentary"],
              LIST_ASK + ["stream", "streaming", "watch", "watching", "binge", "should i get", "sign up"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + KIDS + [
         "music", "song*", "podcast*", "game*", "gaming", "twitch", "stream my", "streaming my", "live stream*",
         "my own", "obs", "sports", "football", "soccer", "nba", "nfl", "anime", "free", "theater*", "theatre*",
         "cinema*", "tickets", "showtimes", "make a movie", "make movies", "video editing", "subtitles",
         "workout*", "fitness", "remote", "antenna", "live tv", "control", "cast", "casting", "mirror*",
         "photography", "camera*"],
     "ask": "What kinds of shows do you like?",
     "answers": [answer(_STREAMING)]},
    # "news" must come in a phrase about getting the news: "I got good news! Is there an app to plan a
    # party?" is not a news ask.
    {"id": "technology.apps.news",
     "any": ["news app", "news apps", "news website", "news websites", "news site", "news sites", "news source",
             "news sources", "news outlet", "news outlets", "news aggregator", "news aggregators", "app for news",
             "apps for news", "sites for news", "websites for news", "keep up with the news",
             "keeping up with the news", "follow the news", "following the news", "read the news",
             "reading the news", "get my news", "get the news", "headlines", "current events"],
     "also": [APP + _SITES + ["source", "sources", "outlet", "outlets", "aggregator", "aggregators"],
              LIST_ASK + ["keep up", "stay informed", "stay up to date", "follow", "unbiased", "reliable",
                          "trustworthy"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + KIDS + [
         "bad news", "sad news", "exciting news", "news anchor*",
         "reporter*", "fake news", "write", "writing", "start a", "sports news", "sport news", "weather",
         "stock*", "crypto*", "tech news", "celebrity", "gossip", "newsletter*"],
     "ask": "",
     "answers": [answer("Apple News (on iPhones) and Google News gather stories from thousands of outlets into one "
                        "feed tuned to what you follow, and Ground News shows how outlets across the political "
                        "spectrum cover the same story. For a single trusted source, the free AP News, Reuters and "
                        "BBC News apps are straightforward, and Flipboard turns your interests into a "
                        "magazine-style feed.")]},
    {"id": "technology.apps.radio",
     "any": APP,
     "also": [["radio", "radio station", "radio stations", "fm", "am radio"],
              LIST_ASK + ["listen", "listening", "stream"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["ham radio", "two way radio*", "walkie*", "car radio", "radio frequency",
                                            "radiation", "radio host*", "dj", "podcast*", "spotify", "playlist*",
                                            "make a radio", "start a radio"],
     "ask": "",
     "answers": [answer("TuneIn and iHeartRadio stream thousands of live AM, FM and internet stations for free, "
                        "Radio Garden lets you spin a globe and listen to stations anywhere in the world, and most "
                        "broadcasters have their own apps, like BBC Sounds in the UK and NPR in the US.")]},
    {"id": "technology.apps.song_id",
     "any": APP,
     "also": [["song", "songs", "music", "tune", "track", "lyrics"],
              ["identify", "identifies", "identifying", "name of", "what song", "which song", "recognize",
               "recognise", "recognizes", "tell me the name", "find out what", "is playing", "song playing",
               "music playing", "hum", "humming", "figure out what"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["learn", "learning", "write", "writing", "make", "making", "produce",
                                            "producing", "download*", "free music", "ringtone*", "karaoke", "bird*",
                                            "plant*", "flower*"],
     "ask": "",
     "answers": [answer("Shazam is the quickest: tap once and it names a song from a few seconds of music, and on an "
                        "iPhone it's built into Control Center. SoundHound and the Google app can identify a song "
                        "even when you hum or sing it, and Musixmatch shows the lyrics in sync as it plays.")]},
    {"id": "technology.apps.tuner",
     "any": APP,
     "also": [["tune", "tuning", "tuner", "tuners", "metronome", "metronomes", "keep time", "tempo"],
              ["guitar", "guitars", "ukulele", "violin", "viola", "cello", "bass", "banjo", "mandolin", "harp",
               "instrument", "instruments", "drums", "drumming", "practice", "practicing", "practise", "music",
               "musician", "band", "piano"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["tune up", "car", "bike", "engine", "fine tune", "tune in", "tv",
                                            "piano tuner*", "identify", "what song", "name of"],
     "ask": "",
     "answers": [answer("GuitarTuna is the most popular free tuner for guitar, ukulele and bass, and Fender Tune and "
                        "the BOSS Tuner app are free and accurate too; for violin, cello or anything else, Pano Tuner "
                        "or Soundcorset handle any pitch and include a metronome. A clip-on tuner (about $10 to $15) "
                        "works better than a phone in a noisy room.")]},
    {"id": "technology.apps.photo_prints",
     "any": APP + _SITES + ["service", "services", "company", "companies", "place", "places", "store", "stores"],
     "also": [["print", "prints", "printing", "printed", "photo book", "photo books", "photobook", "photobooks",
               "canvas print*"],
              ["photo", "photos", "pictures", "picture", "pics", "photographs", "snaps"],
              LIST_ASK + ["where", "where can i", "help me"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["printer", "printers", "ink", "3d", "fingerprint*", "screen", "document*",
                                            "pdf", "label*", "t shirt*", "shirt*", "mug*", "passport"],
     "ask": "",
     "answers": [answer("For quick prints, the Walgreens, CVS and Walmart photo apps let you order from your phone and "
                        "pick up the same day. For mail-order prints, photo books and canvases, Shutterfly, Snapfish "
                        "and Mixbook are the big names, with frequent sales, FreePrints sends a batch of prints free "
                        "(you pay shipping), and Google Photos can order prints straight from your library.")]},
    {"id": "technology.apps.drawing",
     "any": APP + ["software", "program", "programs"],
     "also": [["drawing", "draw", "sketch", "sketching", "digital art", "illustration", "illustrations",
               "illustrate", "digital painting", "doodle", "doodling", "comics", "manga"],
              LIST_ASK + ["beginner", "beginners", "learn", "learning", "start", "use"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + KIDS + [
         "floor plan*", "house", "room", "contract*", "raffle", "lottery", "prize", "blood", "tattoo*", "logo*",
         "graphic design", "cad", "architect*", "photo*", "ipad", "tablet", "tablets", "read", "reading",
         "draw up", "draw attention"],
     "ask": "",
     "answers": [answer("Ibis Paint X and Sketchbook are free and great for beginners on phones and tablets, and "
                        "Procreate is the favorite on iPad for a one-time $12.99. On a computer, Krita is a free, "
                        "full-featured painting program, and Clip Studio Paint is the go-to for comics and manga. "
                        "A stylus makes the biggest difference, even a budget drawing tablet from XP-Pen or "
                        "Wacom.")]},
    {"id": "technology.apps.chess",
     "any": APP + _SITES,
     "also": [["chess"], LIST_ASK + ["learn", "learning", "play", "playing", "practice", "improve", "puzzles"]],
     "not": APP_TROUBLE + ["chess set*", "chess board*", "chessboard*", "chess club*", "near me"],
     "ask": "",
     "answers": [answer("Chess.com is the most popular, with games against people or bots at your level, daily "
                        "puzzles and lessons, and Lichess is completely free with no ads. ChessKid is a safe version "
                        "for children, and YouTube channels like GothamChess explain openings and famous games in a "
                        "fun way.")]},
    {"id": "technology.apps.fantasy_sports",
     "any": APP + _SITES + ["platform", "platforms"],
     "also": [["fantasy"],
              ["football", "basketball", "baseball", "hockey", "sports", "league", "leagues", "nfl", "nba", "mlb",
               "nhl", "premier league", "soccer", "draft"],
              LIST_ASK],
     "not": APP_TROUBLE + ["book*", "novel*", "movie*", "film*", "game of thrones", "final fantasy", "read*",
                           "bet", "betting", "gambl*"],
     "ask": "",
     "answers": [answer("ESPN Fantasy, Yahoo Fantasy and Sleeper are the most popular free apps for season-long "
                        "leagues, with live scoring, trade tools and league chat, and Sleeper is a favorite for "
                        "leagues with friends. NFL Fantasy and CBS Sports are solid too, and for soccer, the official "
                        "Fantasy Premier League app is the biggest game of its kind.")]},
]
