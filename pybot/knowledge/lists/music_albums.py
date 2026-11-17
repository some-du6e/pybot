"""Two music picks the genre rows (music_genres.py) don't cover: film scores and soundtracks, and albums
when no genre is named ("Can you recommend a good album?", which got the find-new-music tip, task #185).
A named genre or decade outranks music.albums: those rows have an `also` group."""

_MUSIC = ["music", "artist*", "singer*", "song*", "band*", "album*", "musician*", "group*"]

LISTS = [
    {"id": "music.film_scores",
     "any": _MUSIC + ["soundtrack*", "score*"],
     "also": [["film score*", "movie score*", "soundtrack*", "film music", "movie music", "orchestral music",
               "cinematic music", "epic music"]],
     "not": ["video game*", "workout*", "wedding*", "musical", "musicals", "broadway", "show tune*", "cast album*"],
     "answers": ["Great film scores to start with are John Williams's Star Wars and Jurassic Park, Hans Zimmer's "
                 "Interstellar and Inception, Howard Shore's The Lord of the Rings, Ennio Morricone's The Good, the "
                 "Bad and the Ugly and Ludwig Goransson's Oppenheimer."]},
    {"id": "music.albums",
     "any": ["album", "albums", "lp", "lps", "full album*"],
     "not": ["photo album*", "wedding album*", "scrapbook*", "baby album*", "best selling", "best seller*"],
     "answers": ["Albums almost everyone loves include the Beatles' Abbey Road, Fleetwood Mac's Rumours, Michael "
                 "Jackson's Thriller, Pink Floyd's The Dark Side of the Moon, Amy Winehouse's Back to Black, The "
                 "Miseducation of Lauryn Hill and Taylor Swift's 1989."],
     "now": "For this week's new releases, check Spotify's New Music Friday or Apple Music's New Music Daily."},
]
