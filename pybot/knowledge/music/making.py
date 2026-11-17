"""Making music at home beyond what hobby and technology entries answer: starting to produce,
whether you need an audio interface. Home recording is hobbies.music.home_recording, beat
software technology.apps.music_making, songwriting and DJing hobby_talk rows."""

ENTRIES = [
    {"id": "music.making.start_producing",
     "any": ["producing music", "produce music", "music production", "make music", "making music",
             "produce my own music", "producing my own music", "make my own music", "making my own music",
             "make beats", "making beats", "beat making", "beatmaking", "make my own beats", "making my own beats",
             "my own beats", "music producer"],
     "also": [["start*", "how do i", "how can i", "get into", "learn*", "where do i", "how to", "tips", "new to",
               "beginner*", "first steps"]],
     "not": ["what is", "what does", "app*", "software", "program*", "daw"],
     "ask": "What kind of music do you want to make?",
     "answers": ["Start with a free DAW like GarageBand (Mac and iPhone) or BandLab (any device), and learn it by "
                 "remaking a simple song you love: drums first, then bass, chords and melody. Add a small MIDI "
                 "keyboard (about $60 to $100) and decent headphones, and YouTube channels like Andrew Huang and In "
                 "The Mix teach the basics."]},
    {"id": "music.making.need_interface",
     "any": ["audio interface*", "recording interface*"],
     "also": [["need", "do i need", "necessary", "worth", "should i get", "without", "have to"]],
     "weight": 0.15,  # over hobby_talk's guitar gear pick (0.70), which 'do I need ... guitar' reaches
     "ask": "",
     "answers": ["You need an audio interface to record a microphone with an XLR cable or to plug in a guitar, and "
                 "it sounds far cleaner than a computer's built-in input. If you only use a USB mic or make music "
                 "entirely inside the computer, skip it; the Focusrite Scarlett Solo, about $130, is the usual first "
                 "one."]},
    {"id": "music.making.start_band",
     "any": ["start a band", "starting a band", "form a band", "forming a band", "band members", "find bandmates",
             "find band mates", "join a band", "joining a band", "put a band together", "musicians to play with",
             "people to jam with", "find a drummer", "find a bassist", "find a singer for"],
     "not": ["wedding band*", "rubber band*", "watch band*", "resistance band*", "hair band*", "band aid*"],
     "ask": "What instrument do you play?",
     "answers": ["Post in local musician Facebook groups and on apps like BandMix and Vampr, put flyers up at music "
                 "shops and rehearsal studios, and go to open mics and jam nights, the best place to meet players in "
                 "person. Agree early on the style, how often you'll rehearse and your goals, then learn a few covers "
                 "together before writing originals."]},
    {"id": "music.making.release",
     "any": ["get my music on", "put my music on", "upload my music", "release my music", "my song on spotify",
             "my songs on spotify", "my music on spotify", "distribute my music", "release a song", "release my song",
             "upload my songs", "get my songs on", "put my songs on", "release an album", "release my album",
             "upload a song to spotify", "get a song on spotify"],
     "ask": "",
     "answers": ["You can't upload straight to Spotify: a distributor like DistroKid (about $25 a year for unlimited "
                 "releases), TuneCore or CD Baby sends your songs to Spotify, Apple Music and the rest and collects "
                 "your royalties. Then claim your Spotify for Artists profile to add a photo and bio and pitch new "
                 "songs to playlist editors."]},
    {"id": "music.making.streaming_pay",
     "any": ["make money from streaming", "money from streaming", "pay per stream", "paid per stream", "per stream",
             "streaming royalties", "make money from spotify", "musicians make money", "artists make money",
             "artists get paid", "musicians get paid", "spotify pay artists", "spotify pays artists",
             "how much does spotify pay"],
     "ask": "",
     "answers": ["Streaming services pay roughly $0.003 to $0.005 per stream, split between the label, songwriters "
                 "and the artist, so a million streams earns about $3,000 to $5,000 in all. Most musicians earn far "
                 "more from concerts, merch, licensing songs to TV and ads, and fan support on Bandcamp and "
                 "Patreon."]},
]
