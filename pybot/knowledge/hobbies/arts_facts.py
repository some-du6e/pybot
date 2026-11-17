"""Quick facts for painting and music as hobbies: how long paint takes to dry, the easiest kind of
painting to start with, whether you need to read music, and the best age to start an instrument.
Techniques are skills.py's and the hobby's facets (start, supplies, hard...) are arts.py's."""

_ART_PAINT = ["acrylic*", "oil paint*", "oil painting*", "oils", "watercolor*", "watercolour*", "gouache",
              "painting as a hobby", "my painting", "a painting", "paintings"]
_HOUSE = ["wall", "walls", "house", "ceiling", "fence", "deck", "car", "spray paint", "primer", "drywall", "furniture",
          "cabinet*", "door", "doors", "exterior", "interior", "room", "trim", "nail*", "hair", "laundry", "clothes"]
_INSTRUMENT = ["instrument*", "piano", "guitar", "violin", "drums", "ukulele", "cello", "flute", "saxophone",
               "trumpet", "clarinet", "keyboard", "music lessons", "lessons"]

ENTRIES = [
    {"id": "hobbies.painting.dry_time",
     "any": ["take to dry", "takes to dry", "how long to dry", "drying time", "dry time", "dry faster", "dry quicker",
             "dry quickly", "how fast does", "how quickly does", "dries", "to dry", "dry overnight", "touch dry"],
     "also": [_ART_PAINT],
     "not": _HOUSE + ["clay", "glue", "resin"],
     "answers": ["Acrylic paint dries to the touch in about 10 to 30 minutes in thin layers, an hour or two when thick, "
                 "and cures fully in a day or so. Watercolor dries in minutes, while oil paint takes from a day to two "
                 "weeks to be touch-dry and about six months before you can varnish it. A slow-drying medium or a mist "
                 "of water keeps acrylics workable longer."]},
    {"id": "hobbies.painting.easiest_kind",
     "any": ["easiest type of paint*", "easiest kind of paint*", "easiest paint", "easiest medium",
             "best medium for beginners", "best medium for a beginner", "easiest painting", "easiest type of painting",
             "easiest kind of painting", "which paint should i start with", "what paint should i start with",
             "what kind of paint should i start with", "what type of paint should i start with",
             "what type of painting should i", "what kind of painting should i", "type of painting is best",
             "kind of painting is best", "best type of painting for", "best kind of painting for",
             "type of painting for beginners", "kind of painting for beginners", "easiest to paint with",
             "medium should i start with", "easiest for beginners", "easiest for a beginner"],
     "also": [["paint", "paints", "painting", "painter*", "acrylic*", "oil*", "watercolor*", "watercolour*",
               "gouache"]],
     "not": _HOUSE,
     "answers": ["Acrylic is the easiest paint for most beginners: it's cheap, cleans up with water, dries in minutes and "
                 "covers mistakes, so you can simply paint over them. Watercolor is cheap and portable but less "
                 "forgiving, and oils blend beautifully but dry slowly and need solvents to clean up."]},
    {"id": "hobbies.music.read_music_needed",
     "any": ["need to read music", "need to learn to read music", "have to read music", "have to learn to read music",
             "need to read sheet music", "need to know how to read music", "necessary to read music",
             "without reading music", "without knowing how to read music", "without being able to read music",
             "learn to read music first", "important to read music", "important to learn to read music",
             "read music to play", "worth learning to read music", "should i learn to read music",
             "do i need to learn music theory", "need to know music theory", "play by ear"],
     "answers": ["No, plenty of great musicians play by ear, and guitar and ukulele players mostly use chord charts and "
                 "tabs. Reading music helps a lot on piano, in classical music, choirs and bands, though, and the basics "
                 "of the treble clef take only a few weeks, so it's worth picking up along the way."]},
    {"id": "hobbies.music.best_age",
     "any": ["best age to start", "best age to learn", "right age to start", "right age to learn", "good age to start",
             "good age to learn", "too old to learn", "too old to start", "too late to learn", "too late to start",
             "age to start learning", "what age should", "how old should", "ideal age", "am i too old",
             "start as an adult", "learn as an adult", "learning as an adult", "adult beginner*"],
     "also": [_INSTRUMENT + ["music", "musical", "singing", "sing"]],
     "not": ["school", "kindergarten", "potty", "swim*", "read*", "phone", "drive", "driving", "dating", "baby",
             "babies", "learn to paint", "learn to draw"],
     "answers": ["It's never too late: adults often progress fast at first thanks to focus and good practice habits, and "
                 "plenty of people start in their 40s, 60s or later and play happily for decades. For children, piano "
                 "and violin lessons usually start around 5 to 7, and guitar around 8, once their hands are big enough."]},
    {"id": "hobbies.music.home_recording",
     "any": ["record myself", "recording myself", "record my playing", "record my songs", "record music at home",
             "recording music at home", "record at home", "recording at home", "home recording", "home studio",
             "record my guitar", "record guitar", "record my voice", "record vocals", "record a song", "record songs",
             "equipment to record", "equipment do i need to record", "gear to record", "set up a home studio",
             "recording setup", "record music"],
     "also": [_INSTRUMENT + ["music", "musical", "song", "songs", "singing", "sing", "vocals", "voice", "band", "beats",
                             "playing", "record*", "studio"]],
     "not": ["video call*", "zoom", "screen", "tv show*", "lecture*", "meeting*", "class", "podcast*", "phone call*"],
     "answers": ["To start, just record on your phone with a free app like BandLab or GarageBand, held close to the "
                 "instrument in a quiet room with soft furnishings. For better sound, add a USB audio interface like the "
                 "Focusrite Scarlett Solo, a microphone such as a Shure SM57 for instruments or an Audio-Technica AT2020 "
                 "for vocals, closed-back headphones, and free software like Audacity or GarageBand."]},
    {"id": "hobbies.music.find_musicians",
     "any": ["people to play with", "musicians to play with", "play with other people", "play with others",
             "find other musicians", "meet other musicians", "other musicians", "find a band", "join a band",
             "jam with", "jam session*", "community band*", "community orchestra*", "community choir*",
             "collaborate with", "play music with", "make music with", "band mates", "bandmates"],
     "also": [_INSTRUMENT + ["music", "musician*", "musical", "band", "song*", "singing", "sing", "jam", "playing music"]],
     # How-to asks ("How can I find other musicians?") are the music.jam skill row's (skills.py).
     "not": ["game", "games", "gaming", "video games", "board games", "chess", "sports", "tennis", "golf", "soccer",
             "kids", "child", "children", "dog", "how can i", "how do i", "how should i", "how could i", "how to",
             "tips", "advice"],
     "answers": ["Check music shops' bulletin boards and local open mic and jam nights, join a community band, orchestra "
                 "or choir, and look for musicians on Meetup, Facebook groups and local classifieds. Online, BandLab "
                 "lets you record songs together with people anywhere, and Discord servers for your instrument are full "
                 "of people looking to jam."]},
]
