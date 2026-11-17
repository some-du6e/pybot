"""Learning an instrument, singing aside (that row is in arts.py): the bot's take and starter
cells per instrument (format in __init__.py). Pair questions ("guitar or piano?") are the
compare module's, and "which instrument is easiest?" the examples list's."""

_LESSONS = ("Both work: a teacher fixes bad habits early and keeps you motivated, while free video lessons and apps "
            "suit self-starters. Many people mix them, with a few lessons to start and online lessons at home in "
            "between.")
_PRACTICE = ("A good 30-minute routine is 5 minutes of warm-ups or scales, 10 minutes on one skill like chord changes "
             "or a tricky passage, 10 minutes on a song you're learning and 5 minutes playing for fun. Go slowly with "
             "a metronome, and practice a little every day.")
_NOT_GEAR = ["fishing", "fish", "speaker", "speakers", "subwoofer", "boost", "lake", "catch", "eardrum", "ear drum"]

HOBBIES = [
    {"id": "guitar",
     "names": ["guitar", "guitars", "the guitar", "acoustic guitar", "electric guitar", "guitarist", "classical guitar"],
     "take": "The guitar is a great instrument to learn: it's portable, works for almost any style, and a few chords let "
             "you play thousands of songs. Expect sore fingertips for the first couple of weeks; they toughen up fast.",
     "start": "Get a well set-up guitar, a clip-on tuner and a few picks, then learn the open chords G, C, D, E minor "
              "and A minor and a simple strumming pattern. Free lessons from JustinGuitar or an app like Fender Play "
              "take you step by step; 15 minutes a day beats an hour once a week.",
     "first": "Start with the open chords E minor, G, C, D and A minor, which cover thousands of songs. Practice "
              "switching between two at a time, slowly, then play songs like Horse with No Name (two chords), "
              "Knockin' on Heaven's Door (G, D, A minor, C) or Wonderwall.",
     "hard": "It's challenging at first: sore fingertips and clean chord changes take a few weeks, but with 15 to 30 "
             "minutes a day most people play simple songs within a month or two. Light strings and a good setup "
             "make it easier.",
     "time": "With 15 to 30 minutes of practice most days, you can play simple songs in one to three months, strum "
             "confidently in six months to a year, and feel at home on the instrument in a couple of years.",
     "class": _LESSONS, "practice": _PRACTICE,
     "cost": "A good beginner acoustic like the Yamaha FG800 costs about $200, and an electric starter "
             "pack with a small amp, like a Squier or Yamaha Pacifica kit, about $200 to $300. Add a "
             "tuner, picks and a capo for $20, and learn free with JustinGuitar on YouTube.",
     "improve": "Practice 15 to 30 minutes a day: warm up with chord changes, work on one new skill at a "
                "time, like barre chords or a strumming pattern, and play along with songs and a "
                "metronome. Learn the major scale and some theory, record yourself, and play with others;"
                " JustinGuitar's courses give a clear path.",
     "ask": "Do you have an acoustic or an electric?"},
    {"id": "piano",
     "names": ["piano", "pianos", "the piano", "pianist", "digital piano"],
     "loose": ["keyboard"],
     "take": "The piano is a wonderful instrument to learn: every note is laid out in front of you, so it teaches music "
             "theory clearly, and you can play melody and harmony at once. A digital piano with weighted keys is a "
             "great, affordable start.",
     "start": "Start on a keyboard or digital piano with weighted keys, learn where middle C is and the names of the "
              "white keys, and practice simple five-finger pieces with each hand, then both. An app like Simply Piano "
              "or Flowkey, or a teacher, keeps you on track; 15 to 20 minutes a day is plenty.",
     "hard": "Piano is one of the easier instruments to start: you can play simple melodies within days. Using both "
             "hands independently takes a few months of steady practice, and reading music comes with it.",
     "time": "With daily practice, most beginners play simple pieces with both hands in three to six months and "
             "intermediate pieces after about two years.",
     "class": _LESSONS, "practice": _PRACTICE,
     "cost": "A 61-key keyboard costs about $100 to $200, and a digital piano with 88 weighted keys, like"
             " the Yamaha P-145 or Roland FP-10, about $400 to $600. Apps like Simply Piano or Flowkey "
             "cost about $10 to $20 a month, and private lessons usually run $30 to $60 per half hour.",
     "improve": "Practice a little every day, hands separately first and then together, slowly with a "
                "metronome. Learn scales and chords in a few keys, sight-read a simple piece daily, "
                "record yourself, and pick pieces just above your level; a teacher, even once a month, "
                "keeps your technique on track.",
     "ask": "Do you have a piano or keyboard at home?"},
    {"id": "ukulele",
     "names": ["ukulele", "ukuleles", "uke", "the ukulele"],
     "take": "The ukulele is a great first instrument: it's small, cheap and has four soft nylon strings, so you can "
             "strum real songs within a week or two. Its happy sound makes practice fun.",
     "start": "Get a soprano or concert ukulele and a clip-on tuner, tune it G, C, E, A, and learn four chords: C, A "
              "minor, F and G. Strum simple songs right away, using free lessons from Andy Guitar or Ukulele "
              "Underground on YouTube.",
     "first": "Learn C, A minor, F and G first: together they play hundreds of songs. Good first songs are Riptide by "
              "Vance Joy, I'm Yours by Jason Mraz, Somewhere Over the Rainbow, Let It Be and Can't Help Falling in "
              "Love.",
     "hard": "No, the ukulele is one of the easiest instruments: four soft nylon strings and simple chord shapes, so "
             "most people play songs within a week or two.",
     "time": "Most people play simple songs in their first week or two, and strum and change chords comfortably "
             "within a couple of months of regular practice.",
     "class": _LESSONS, "practice": _PRACTICE,
     "ask": ""},
    {"id": "drums",
     "names": ["drums", "drumming", "drum kit", "drum set", "drummer", "the drums", "play drums", "drum lessons"],
     "not": ["ear drum", "eardrum", "oil drum", "drum roll please"],
     "take": "Drums are a great instrument to learn: they're physical, a great stress reliever and the heartbeat of any "
             "band. Start with sticks and a practice pad, and an electronic kit with headphones keeps the neighbors "
             "happy.",
     "start": "Get a pair of 5A sticks and a practice pad, learn the basic rock beat (hi-hat on eighth notes, kick on 1 "
              "and 3, snare on 2 and 4) and single and double stroke rolls, and always practice with a metronome. A "
              "few lessons help a lot with technique.",
     "supplies": "To start you need a pair of 5A sticks, a practice pad and a metronome app. When you want a kit at "
                 "home, an electronic kit like the Alesis Nitro or Roland TD-02 with headphones is quiet; an acoustic "
                 "kit is louder and needs space. Earplugs are a must on a real kit.",
     "hard": "Not to start: basic rock beats come within a few weeks, but coordinating all four limbs and keeping "
             "steady time takes practice. Practice slowly with a metronome and speed up gradually.",
     "time": "With regular practice you can play basic beats in a few weeks and keep up with simple songs in a few "
             "months; smooth fills and independence take a year or two.",
     "class": _LESSONS, "practice": _PRACTICE,
     "ask": ""},
    {"id": "violin",
     "names": ["violin", "violins", "fiddle", "the violin", "violinist"],
     "take": "The violin is a beautiful, expressive instrument, and it opens the door to orchestras and folk music. "
             "It's harder to start than most, since there are no frets and bowing takes time, so lessons help a lot.",
     "start": "Rent a violin in your size from a music shop and take lessons if you can, since posture, bow hold and "
              "playing in tune are hard to learn alone. Practice open strings and long bows, then simple tunes like "
              "Twinkle, Twinkle, with a tuner app and finger tapes to find the notes.",
     "hard": "Yes, violin is one of the harder instruments to start: there are no frets, so playing in tune takes "
             "careful listening, and a smooth bow sound takes months. With a teacher and daily practice, most "
             "beginners sound pleasant within six months to a year.",
     "time": "Expect six months to a year before it sounds pleasant, and two to three years of regular practice to play "
             "intermediate pieces well.",
     "class": "Lessons are strongly recommended for violin: posture, bow hold and intonation are hard to fix once bad "
              "habits form. Even a few months with a teacher, then online lessons, makes a big difference.",
     "practice": _PRACTICE,
     "ask": ""},
    {"id": "cello",
     "names": ["cello", "cellos", "the cello", "cellist"],
     "take": "The cello is a lovely instrument to learn: its warm voice is close to the human voice, and you play it "
             "sitting down, which many adults find comfortable. Rent one in the right size and take lessons, since "
             "bowing and intonation need guidance.",
     "hard": "It's challenging at first, like the violin: there are no frets, so playing in tune takes careful "
             "practice, and a good bow sound takes months. It's comfortable to hold, though, and adult beginners do "
             "very well with lessons.",
     "class": "Lessons are strongly recommended for cello: posture, bow hold and intonation are hard to learn alone. A "
              "few months with a teacher, then online lessons, works well.",
     "practice": _PRACTICE,
     "ask": ""},
    {"id": "bass_guitar",
     "names": ["bass guitar", "electric bass", "bass player", "bassist", "playing bass", "play bass", "learn bass",
               "learning bass"],
     "not": _NOT_GEAR,
     "take": "The bass guitar is a great instrument to learn: you mostly play one note at a time, so you can join simple "
             "songs within weeks, and bands always need bass players. Locking in with the drums is incredibly fun.",
     "start": "Get a bass with a small practice amp or headphone amp, learn the notes on the E and A strings, and "
              "practice root notes along with songs. Then add scales, simple walking lines and fingerstyle "
              "technique, always with a metronome or drum track.",
     "hard": "Bass is one of the easier instruments to start, since you mostly play single notes, so you can join simple "
             "songs within weeks. Playing tight, steady grooves takes longer to master.",
     "class": _LESSONS, "practice": _PRACTICE,
     "ask": ""},
    {"id": "saxophone",
     "names": ["saxophone", "saxophones", "sax", "alto sax", "tenor sax", "the saxophone"],
     "take": "The saxophone is a great instrument to learn: its rich, vocal sound fits jazz, pop, funk and rock, and "
             "you can play simple tunes within weeks. Start on an alto sax with a soft reed, and lessons help with "
             "breathing and tone.",
     "start": "Start on an alto saxophone, the easiest size, with a 2 or 2.5 strength reed, and take a few lessons for "
              "embouchure and breathing. Practice long tones every day, then simple scales and tunes.",
     "hard": "It's fairly easy to start: you can play simple tunes within weeks. A good tone, smooth breath control "
             "and the high and low notes take months of practice.",
     "class": _LESSONS, "practice": _PRACTICE,
     "ask": ""},
    {"id": "flute",
     "names": ["flute", "flutes", "the flute", "flutist", "flautist"],
     "not": ["champagne", "glass", "glasses", "wine"],
     "take": "The flute is a lovely instrument to learn: it's light, portable and fits classical, folk and pop. Making "
             "the first sound takes a little practice, but simple tunes come within a few weeks.",
     "hard": "Making the first sound is the hardest part, since you blow across the hole rather than into it, but most "
             "beginners play simple tunes within a few weeks. Breath control and high notes take practice.",
     "class": _LESSONS, "practice": _PRACTICE,
     "ask": ""},
    {"id": "trumpet",
     "names": ["trumpet", "trumpets", "the trumpet", "cornet"],
     "take": "The trumpet is a bright, exciting instrument for jazz, brass bands and orchestras. It's tricky at first, "
             "since your lips do much of the work, so short daily practice and a few lessons go a long way.",
     "hard": "It's tricky at first: you change notes with your lips (your embouchure) as much as the valves, so building "
             "endurance and range takes months of short daily practice.",
     "class": _LESSONS, "practice": _PRACTICE,
     "ask": ""},
    {"id": "dj",
     "names": ["dj", "djing", "dj ing", "to dj", "deejay", "deejaying", "dj controller", "dj equipment", "mixing music"],
     "not": ["hire", "hiring", "book a dj", "booking a dj", "for my party", "for our party", "for the party"],
     "take": "DJing is a fun creative hobby: you learn to read a crowd and blend songs into a set. It's affordable to "
             "start with a two-channel controller and free software, and practicing transitions at home is half the "
             "fun.",
     "start": "Start with an entry-level two-channel controller like the Pioneer DDJ-FLX4 and free software such as "
              "rekordbox or Serato DJ Lite, plus closed-back headphones. Learn to beatmatch, count phrases of 8 and 16 "
              "beats, and practice smooth transitions between songs of similar tempo.",
     "supplies": "To start DJing you need a laptop, a two-channel DJ controller like the Pioneer DDJ-FLX4 or Numark "
                 "Mixtrack, free software such as rekordbox or Serato DJ Lite, and closed-back headphones. Add powered "
                 "speakers when you want to play for friends.",
     "hard": "It's easy to start: sync buttons on modern controllers help, and you can mix two songs on your first day. "
             "Beatmatching by ear, reading a crowd and building a great set take months of practice.",
     "ask": "What kind of music would you like to play?"},
    {"id": "music_theory",
     "names": ["music theory", "musical theory"],
     "take": "Music theory is well worth learning: it explains why songs work, so you learn pieces faster, improvise "
             "and write your own music. You only need the basics, scales, intervals and chords, to get a lot from it.",
     "start": "Start with note names and the major scale, then intervals and how major and minor chords are built from "
              "it. Free lessons on musictheory.net and apps like Tenuto make it practical, and applying each idea on "
              "an instrument makes it stick.",
     "hard": "Not really, if you take it step by step: note names, the major scale and basic chords take a few weeks. "
             "Applying each idea on an instrument right away makes it click.",
     "class": "Free resources are excellent: musictheory.net has short interactive lessons, and YouTube channels and "
              "beginner books cover the basics well. A teacher helps you apply theory on your instrument.",
     "ask": ""},
]
