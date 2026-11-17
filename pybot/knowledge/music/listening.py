"""Listening asks by purpose and format: one pick, the greatest album, party and dance music,
sleep, dinner, first dances, sad songs, Spotify and Apple Music, playlists and vinyl. Album picks
with no genre are knowledge/lists/music_albums.py. Genre picks are the examples
module's rows (knowledge/lists/music.py, music_genres.py) and they keep genre asks: entries here
skip messages that name a genre."""

from ..lists.music_genres import GENRE_WORDS

_RECOMMEND = ["recommend*", "suggest*", "good", "great", "best", "new", "listen*", "favorite", "must hear",
              "classic", "essential", "top", "worth", "any ideas", "ideas"]

ENTRIES = [
    {"id": "music.listen.one_song",
     "any": ["what is a good song", "a good song to listen to", "what song should i listen to",
             "which song should i listen to", "song should i listen to", "what is a song i should", "a song to listen to",
             "what is one song", "one song i should hear"],
     "not": GENRE_WORDS + ["karaoke", "wedding*", "dance", "dancing", "party", "workout*", "gym", "run", "running",
                           "sleep*", "study*", "funeral*", "birthday", "christmas", "road trip*", "lullab*", "kids",
                           "children", "baby", "guitar", "piano", "ukulele", "sing", "learn*", "play*"],
     "ask": "What kind of music do you usually like?",
     "answers": ["Try Mr. Brightside by The Killers: a huge, singalong rock anthem almost everyone loves. For "
                 "something calmer, Here Comes the Sun by the Beatles is a perfect feel-good song."]},
    {"id": "music.listen.one_artist",
     "any": ["what is a good band", "who is a good band", "a good band to listen to", "what band should i listen to",
             "which band should i listen to", "who is a good artist", "what is a good artist", "a good artist to listen to",
             "who is a good singer", "a good singer to listen to", "what artist should i listen to",
             "which artist should i listen to", "who should i listen to", "what should i listen to"],
     "not": GENRE_WORDS + ["podcast*", "audiobook*", "karaoke", "wedding*", "party", "workout*", "gym", "sleep*",
                           "study*", "kids", "children", "baby", "like"],
     "ask": "What kind of music do you usually like?",
     "answers": ["Try Fleetwood Mac: their album Rumours is full of timeless songs like Dreams and Go Your Own Way, and "
                 "it's easy to love on a first listen. For something newer, Arctic Monkeys and Tame Impala are great "
                 "places to start."]},
    {"id": "music.listen.upbeat",
     "any": ["something upbeat", "upbeat songs", "upbeat music", "happy songs", "happy music", "feel good songs",
             "feel good music", "songs to cheer me up", "music to cheer me up", "songs that make you happy",
             "songs to lift my mood", "music to lift my mood", "mood booster*", "cheerful songs", "cheerful music"],
     "not": ["party", "dance", "dancing", "wedding*", "kids", "children", "workout*", "gym"],
     "weight": 0.1,  # one two-word phrase scores 0.49, under the generic artists list (0.52)
     "ask": "",
     "answers": ["For an instant mood lift, try Walking on Sunshine (Katrina and the Waves), Happy (Pharrell "
                 "Williams), Don't Stop Me Now (Queen), Mr. Blue Sky (Electric Light Orchestra), Good as Hell (Lizzo) "
                 "and Shake It Off (Taylor Swift)."]},
    {"id": "music.listen.commute",
     "any": ["commute", "commuting", "drive to work", "train ride", "bus ride", "my drive"],
     "also": [["music", "songs", "playlist*", "listen to", "albums"]],
     "not": ["podcast*", "audiobook*", "road trip*", "car seat", "safe", "cost", "traffic"],
     "ask": "",
     "answers": ["For a commute, try something you can settle into: Spotify's Daily Mix playlists built from your "
                 "favorites, a classic album you've never heard all the way through, or mellow, steady artists like "
                 "Khruangbin, Tame Impala and Fleetwood Mac. Save the big singalongs for the drive home."]},
    {"id": "music.listen.identify_song",
     "any": ["find a song", "identify a song", "name of a song", "name of the song", "name of this song",
             "what song is", "what song was", "song i heard", "heard a song", "remember the name of",
             "remember part of the lyrics", "only remember the", "hum a song", "humming a song", "hum the song",
             "song that goes", "what is this song", "identify music", "recognize a song", "find out what song",
             "what song is playing", "song playing in", "song from a commercial", "song from a movie",
             "song in a commercial", "song in a movie", "song from tiktok", "song on tiktok", "song in a tiktok",
             "song in a video", "find the song", "identify the song", "shazam", "remember what it is called",
             "what the song is called", "what this song is called", "song is called", "remember the title",
             "heard a great song", "heard a good song", "heard a cool song", "heard an amazing song",
             "heard a catchy song", "heard a beautiful song", "heard this song", "heard that song", "song title",
             "title of a song", "title of the song", "title of that song", "name of that song"],
     "not": ["write a song", "sing a song", "learn a song", "play a song", "dedicate"],
     "ask": "",
     "weight": 0.1,
     "answers": ["Shazam names a song that's playing in seconds: just hold your phone near it. If you only remember a "
                 "bit, hum or sing it into Google's search (tap the mic and say 'What's this song?') or SoundHound, "
                 "or type the lyrics you recall in quotes into Google; for a TikTok, tap the sound name at the bottom "
                 "of the video, and Tunefind lists the songs in films and shows."]},
    {"id": "music.listen.greatest_album",
     "any": ["best album of all time", "greatest album of all time", "best album ever", "greatest album ever",
             "best albums of all time", "greatest albums of all time", "best albums ever", "greatest albums ever",
             "best album ever made", "greatest album ever made", "top albums of all time"],
     "not": GENRE_WORDS,
     "ask": "",
     "answers": ["Rolling Stone's 2020 list of the 500 greatest albums put Marvin Gaye's What's Going On at number "
                 "one, ahead of the Beach Boys' Pet Sounds and Joni Mitchell's Blue. Michael Jackson's Thriller is "
                 "the best-selling album ever, at around 70 million copies."]},
    {"id": "music.listen.party",
     "any": ["party music", "party songs", "party playlist*", "songs for a party", "music for a party",
             "music for my party", "songs for my party", "songs to dance to", "song to dance to", "music to dance to",
             "dance songs", "dance party", "dance playlist*", "get people dancing", "upbeat songs", "upbeat music",
             "feel good songs", "feel good music", "songs that get everyone dancing"],
     "not": ["kids", "children", "child", "toddler*", "wedding*", "christmas", "halloween", "first dance"],
     "weight": 0.1,  # one two-word phrase scores 0.49, under the generic hit-songs list (0.52)
     "ask": "What kind of party is it?",
     "answers": ["Crowd-pleasers that get people dancing: Uptown Funk (Mark Ronson and Bruno Mars), September "
                 "(Earth, Wind & Fire), Dancing Queen (ABBA), Mr. Brightside (The Killers), Levitating (Dua Lipa), "
                 "Hey Ya! (OutKast) and I Wanna Dance with Somebody (Whitney Houston). Start mellow while people "
                 "arrive and save the big singalongs for later."]},
    {"id": "music.listen.workout",
     "any": ["workout playlist*", "workout songs", "workout music", "gym playlist*", "gym music", "gym songs",
             "running playlist*", "running songs", "running music", "music to work out to", "songs to work out to",
             "music for working out", "music for the gym", "songs for the gym", "songs for running",
             "music for running", "lifting music", "cardio playlist*", "music to run to", "songs to run to",
             "music while working out", "music when i work out", "spin class playlist*"],
     "ask": "",
     "answers": ["High-energy picks for a workout: Eye of the Tiger (Survivor), Lose Yourself and Till I Collapse "
                 "(Eminem), Can't Hold Us (Macklemore & Ryan Lewis), Titanium (David Guetta and Sia), Stronger (Kanye "
                 "West) and Don't Stop Me Now (Queen). Aim for 120 to 140 beats per minute for cardio, and save the "
                 "heaviest tracks for your hardest sets."]},
    {"id": "music.listen.sleep",
     "any": ["music to help me sleep", "music to help you sleep", "music for sleep", "music for sleeping",
             "music to sleep to", "songs to sleep to", "sleep music", "music to fall asleep", "songs to fall asleep",
             "fall asleep to", "sleep playlist*", "sleeping music", "bedtime music", "music for bedtime",
             "relaxing music for sleep", "music to help me fall asleep", "help me sleep", "helps me sleep",
             "help me fall asleep", "helps me fall asleep"],
     "also": [["music", "song", "songs", "listen*", "playlist*", "tracks", "album*"]],
     "not": ["baby", "babies", "toddler*", "lullab*", "kids", "child", "podcast*", "audiobook*", "white noise",
             "brown noise", "pink noise", "rain sounds", "nature sounds", "medication*", "melatonin", "pill*", "tea"],
     "ask": "",
     "answers": ["For sleep, choose slow, steady music with no lyrics, around 60 to 80 beats per minute: Marconi "
                 "Union's Weightless, Max Richter's Sleep, Debussy's Clair de Lune, Brian Eno's ambient albums or "
                 "Spotify's Deep Sleep playlist. Keep the volume low and set a sleep timer for 30 to 45 minutes."]},
    {"id": "music.listen.music_helps_sleep",
     "any": ["music help me sleep", "music help you sleep", "music helps you sleep", "music helps me sleep",
             "music help with sleep", "music before bed", "listening to music before bed", "sleep with music",
             "sleeping with music", "music while sleeping", "music while i sleep", "fall asleep with music",
             "fall asleep listening", "sleep with headphones", "sleep with earbuds", "sleeping with headphones",
             "sleeping with earbuds", "music on while i sleep", "music on all night"],
     "not": ["baby", "babies", "toddler*", "lullab*"],
     "ask": "",
     "answers": ["Yes, for many people: slow, calm music lowers your heart rate and helps you wind down, and studies "
                 "find people sleep better after 30 to 45 minutes of relaxing music at bedtime. Keep it quiet, use a "
                 "sleep timer, and choose a speaker or soft sleep headphones over earbuds all night."]},
    {"id": "music.listen.dinner_party",
     "any": ["dinner party music", "music for a dinner party", "music for dinner", "dinner music",
             "background music for dinner", "dinner playlist*", "music while we eat", "music for a dinner",
             "dinner party playlist*", "music should i play at dinner"],
     "weight": 0.1,  # one two-word phrase scores 0.49, under the generic artists list (0.52)
     "ask": "",
     "answers": ["For a dinner party, keep it warm and low-key so people can talk: jazz like Chet Baker, Norah Jones "
                 "and the Bill Evans Trio, bossa nova like Stan Getz and Joao Gilberto's Getz/Gilberto, or soul like "
                 "Al Green and Sade. Spotify's Dinner with Friends playlist is an easy pick."]},
    {"id": "music.listen.dinner_party_hosting",
     "any": ["dinner party", "hosting dinner", "having people over for dinner", "having friends over for dinner"],
     "also": [["music", "songs", "playlist*", "play"]],
     "not": ["play a game", "games"],
     "ask": "",
     "answers": ["For a dinner party, keep the music warm and low enough to talk over: jazz like Chet Baker, Norah "
                 "Jones and the Bill Evans Trio, bossa nova like Getz/Gilberto, or soul like Al Green and Sade. "
                 "Spotify's Dinner with Friends playlist is an easy pick."]},
    {"id": "music.listen.first_dance",
     "any": ["first dance"],
     "also": [["song*", "music", "wedding*", "play", "pick", "choose"]],
     "ask": "",
     "answers": ["Popular first dance songs are Perfect by Ed Sheeran, At Last by Etta James, Can't Help Falling in "
                 "Love by Elvis Presley, All of Me by John Legend and Thinking Out Loud by Ed Sheeran. Pick one that "
                 "means something to you both, and fade it out after about two minutes if you're shy."]},
    {"id": "music.listen.sad_songs_why",
     "any": ["sad songs", "sad music", "sad song", "melancholy music", "depressing songs", "depressing music",
             "breakup songs"],
     "also": [["why", "enjoy", "healthy", "normal", "bad for", "good for", "make me feel", "feel better",
               "how come"]],
     "not": ["recommend*", "suggest*", "playlist*", "some", "list", "best", "good sad"],
     "ask": "",
     "answers": ["Sad songs can actually feel good: they let you feel an emotion safely, without a real loss, and "
                 "many people come away feeling understood and calmer. Some researchers think the brain also "
                 "releases comforting hormones like prolactin, which is why we reach for them after a breakup."]},
    {"id": "music.listen.sad_songs",
     "any": ["sad songs", "sad music", "sad song", "breakup songs", "songs to cry to", "songs for crying",
             "heartbreak songs", "emotional songs"],
     "also": [["recommend*", "suggest*", "playlist*", "some", "good", "best", "any", "list"]],
     "ask": "",
     "answers": ["For a good cry: Someone Like You (Adele), Fix You (Coldplay), Hurt (Johnny Cash), Skinny Love (Bon "
                 "Iver), The Night We Met (Lord Huron), Liability (Lorde) and drivers license (Olivia Rodrigo)."]},
    {"id": "music.listen.spotify_vs_apple",
     "any": ["spotify"],
     "also": [["apple music"], ["difference", "different", "better", "vs", "versus", "or", "compare*", "which",
                                "switch*", "pros and cons"]],
     # Moving a library across is music.stream.transfer_playlists.
     "not": ["release*", "upload*", "my song*", "my music", "distribut*", "royalt*", "paid", "pay artists",
             "transfer*", "migrate", "import*", "export*", "move my", "bring over", "my playlists"],
     "ask": "",
     "answers": ["Spotify has the best playlists and recommendations, a free tier with ads, and podcasts and "
                 "audiobooks in the same app; Apple Music has no free tier but includes lossless and spatial audio "
                 "and fits best with iPhones, Siri and HomePod. Both cost about $11 to $12 a month with over 100 "
                 "million songs, so try each one's free trial."]},
    {"id": "music.listen.spotify_premium",
     "any": ["spotify premium", "premium spotify", "pay for spotify", "paying for spotify", "spotify free"],
     "also": [["worth*", "should i", "need", "benefit*", "difference", "free", "pay", "paying", "cost", "price",
               "get", "upgrade"]],
     "not": ["apple music"],
     "ask": "",
     "answers": ["Spotify Premium is worth it if you listen most days: for about $12 a month in the US it removes "
                 "ads, lets you play any song on demand and download music for offline listening. The free tier is "
                 "fine for casual listening on shuffle, and Student, Duo and Family plans cut the cost per person."]},
    {"id": "music.listen.make_playlist_app",
     "any": ["make a playlist", "create a playlist", "making a playlist", "build a playlist", "start a playlist",
             "add songs to a playlist", "add songs to my playlist", "share a playlist", "share my playlist",
             "make playlists", "create playlists"],
     "also": [["spotify", "apple music", "youtube music", "app", "phone", "iphone", "android"]],
     "ask": "",
     "answers": ["In the Spotify app, tap Your Library, then the + button and Playlist, give it a name, then add songs "
                 "from any track's three-dot menu with Add to playlist. In Apple Music it's Library, Playlists, New "
                 "Playlist, and either app lets you share the playlist with a link."]},
    {"id": "music.listen.good_playlist",
     "any": ["good playlist", "great playlist", "perfect playlist", "playlist tips", "the best playlist",
             "make a playlist", "making a playlist", "build a playlist", "put together a playlist",
             "create a playlist", "curate a playlist"],
     "also": [["how", "tips", "good", "great", "perfect", "best", "advice", "ideas", "help"]],
     "not": ["spotify", "apple music", "youtube music", "app", "workout*", "gym", "running", "road trip*",
             "wedding*", "party", "dinner*", "sleep*", "study*"],
     "ask": "What's the playlist for?",
     "answers": ["Pick one mood or purpose first, open with a song everyone knows, then build and vary the energy so "
                 "it never drags, with no more than two songs in a row by the same artist. Twenty to 30 songs makes "
                 "a good hour and a half, and a strong last track is worth choosing on purpose."]},
    {"id": "music.listen.vinyl_comeback",
     "any": ["vinyl", "vinyls", "records", "record"],
     "also": [["popular again", "comeback", "coming back", "back in style", "resurgence", "revival", "trend*",
               "so popular", "still popular", "why do people", "why are people", "why is vinyl", "why are vinyl",
               "making a come back", "back in fashion"]],
     "not": ["world record*", "medical record*", "criminal record*", "track record*", "guinness", "fastest"],
     "ask": "",
     "answers": ["Vinyl has made a big comeback: US record sales have grown every year since the mid-2000s and now "
                 "outsell CDs. People love the warm sound, the big artwork and the ritual of playing a whole album, "
                 "and record collecting is a hobby in itself."]},
    {"id": "music.listen.vinyl_sound",
     "any": ["vinyl", "vinyls", "records", "record player*", "turntable*", "lp", "lps"],
     "also": [["sound better", "sounds better", "better sound", "sound quality", "audio quality", "better quality",
               "higher quality", "better than digital", "better than streaming", "better than cd*", "warmer",
               "sound different", "sound warmer", "fidelity", "vs digital", "versus digital", "or digital",
               "or streaming"]],
     "not": ["record a", "recording", "world record*", "medical", "dental", "tax*", "paper", "files", "documents",
             "school", "bank*", "receipt*", "keep records", "store", "storing", "scan*", "backup*", "back up"],
     "ask": "",
     "answers": ["Not in pure fidelity: CDs and lossless streaming capture more detail with no surface noise, and "
                 "vinyl has some crackle and less range in the deep bass. What people love is the warm sound that "
                 "comes from how records are mastered and played, plus the big artwork and the ritual of listening "
                 "to a whole side."]},
    {"id": "music.listen.record_player_worth",
     "any": ["record player*", "turntable*", "vinyl player*", "get into vinyl", "collecting vinyl", "buying vinyl",
             "vinyl collection", "vinyl worth"],
     "also": [["worth*", "should i", "is it", "good idea", "get one", "buy one", "start", "starting"]],
     "ask": "",
     "answers": ["A record player is worth it if you enjoy sitting down with whole albums and like collecting: vinyl "
                 "sounds warm and the artwork is part of the fun. A decent turntable like the Audio-Technica AT-LP60X "
                 "or AT-LP120X costs about $100 to $300 plus speakers, and new records run $25 to $35, so for "
                 "convenience alone, streaming wins."]},
]
