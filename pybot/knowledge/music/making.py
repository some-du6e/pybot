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
]
