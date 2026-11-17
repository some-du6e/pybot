"""Albums when no genre is named: "Can you recommend a good album?" got the find-new-music tip (task
#185). A named genre or decade (music_genres.py) outranks this row, since those rows have an `also`
group; film soundtracks are ent.movie_lists.soundtracks."""

LISTS = [
    {"id": "music.albums",
     "any": ["album", "albums", "lp", "lps", "full album*"],
     "not": ["photo album*", "wedding album*", "scrapbook*", "baby album*", "best selling", "best seller*"],
     "answers": ["Albums almost everyone loves include the Beatles' Abbey Road, Fleetwood Mac's Rumours, Michael "
                 "Jackson's Thriller, Pink Floyd's The Dark Side of the Moon, Amy Winehouse's Back to Black, The "
                 "Miseducation of Lauryn Hill and Taylor Swift's 1989."],
     "now": "For this week's new releases, check Spotify's New Music Friday or Apple Music's New Music Daily."},
]
