"""App asks beyond picking one (apps.py): downloading music or shows to play offline, and whether
Google Docs and the rest of Google's office apps are free."""

TRAVEL_OFFLINE = ["offline", "download", "downloads", "downloading", "without internet", "without wifi",
                  "without wi fi", "without data", "without signal", "on a plane", "on the plane", "airplane mode",
                  "plane mode", "no signal", "no internet", "no wifi", "no wi fi", "during my flight", "on my flight",
                  "on the flight"]

ENTRIES = [
    {"id": "technology.apps_aspects.offline_music",
     "any": TRAVEL_OFFLINE,
     "also": [["spotify", "apple music", "youtube music", "amazon music", "tidal", "deezer", "pandora", "music app",
               "music streaming", "playlist", "playlists", "songs", "my music", "podcast", "podcasts", "albums"]],
     "not": ["illegal", "free mp3", "for free", "pirate", "youtube to mp3", "convert"],
     "answers": ["Yes, with a paid plan: Spotify Premium, Apple Music, YouTube Music Premium and Amazon Music "
                 "Unlimited let you download playlists, albums and podcasts. Tap the download arrow while you're on "
                 "Wi-Fi and they'll play in airplane mode; Spotify keeps them as long as you go online once every "
                 "30 days. On free Spotify you can download podcasts but not music."],
     "ask": ""},
    {"id": "technology.apps_aspects.offline_video",
     "any": TRAVEL_OFFLINE,
     "also": [["netflix", "disney", "disney plus", "prime video", "amazon prime", "hulu", "max", "hbo max",
               "youtube premium", "apple tv", "paramount", "shows", "tv shows", "episodes", "movies", "films"]],
     "not": ["illegal", "for free", "pirate", "torrent", "convert", "music", "songs", "spotify", "playlist",
             "playlists", "theater", "cinema", "in flight entertainment", "seatback"],
     "answers": ["Yes: Netflix, Disney+, Prime Video, Max and YouTube Premium let you download many shows and movies "
                 "in their phone, tablet or Windows apps; tap the download arrow next to a title. Do it on Wi-Fi "
                 "before you leave, since downloads can take a while, and note that some titles expire 48 hours "
                 "after you start them or count toward a download limit."],
     "ask": ""},
    {"id": "technology.apps_aspects.google_docs_free",
     "any": ["google docs", "google sheets", "google slides", "google drive", "google forms", "google workspace"],
     "also": [["free", "cost", "costs", "pay", "paid", "price", "how much", "subscription", "charge", "money"]],
     "not": ["storage full", "out of storage", "free up", "freeing up", "for free online"],
     "answers": ["Yes: Google Docs, Sheets, Slides and Forms are free with any Google account, and you get 15 GB of "
                 "storage shared across Gmail, Drive and Photos. You only pay for more space, through Google One "
                 "(from about $2 a month for 100 GB), or for business features like a custom email address with "
                 "Google Workspace."],
     "ask": ""},
]
