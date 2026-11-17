"""Fallback topics: music subtopics, one instrument, genre or aspect each.

The broad music topics (practice, theory, singing, streaming, finding new music) live in
leisure.py; there is no area default, since its find-new-music tip answered no other ask. A slot there that named one thing ("ukulele and piano are the
easiest to start") was the reply to every instrument ask, from tuning a guitar to the keys on
a piano; that text now sits in music.instrument_choice, and each instrument here answers its
own asks. Facts sit in separate sentences so answer_first can lead with the one asked for.
Format in pybot/topics/__init__.py."""

from .verdicts.leisure import YESNO as _LEISURE_CELLS

STRINGED = ["guitar", "guitars", "ukulele*", "violin*", "cello*", "bass", "banjo*", "mandolin*", "instrument*"]
INSTRUMENTS = ["instrument*", "guitar*", "piano*", "ukulele*", "violin*", "drum", "drums", "keyboard*", "saxophone*",
               "flute*", "cello*", "trumpet*", "clarinet*", "bass", "music", "musical"]

GUITAR_FACTS = ("A standard guitar has six strings, tuned E, A, D, G, B and E from the thickest string to the "
                "thinnest. Its main parts are the headstock with the tuning pegs, the neck and fretboard with metal "
                "frets, and the body with the bridge, plus a sound hole on an acoustic or pickups on an electric.")

TOPICS = [
    {"id": "music.instrument_choice",
     "any": ["which instrument", "what instrument", "first instrument", "good instrument", "best instrument*",
             "easiest instrument*", "easy instrument*", "instrument to learn", "instrument to start",
             "learn an instrument", "learning an instrument", "learn a musical instrument",
             "learning a musical instrument", "learn to play an instrument", "learning to play an instrument",
             "choose an instrument", "pick an instrument", "which one to choose", "easier than", "harder than",
             "easier to learn", "hardest instrument*"],
     "also": [INSTRUMENTS],
     "not": ["oldest", "ever made", "ever invented", "invented", "history", "ancient", "earliest"],
     "tip": "The ukulele and keyboard or piano are the easiest instruments to start: you can play recognizable songs within weeks, and piano teaches music theory clearly. Guitar is very versatile for pop and rock, though fingertips need a few weeks to toughen up; practice 15 to 20 minutes a day.",
     "ask": "What kind of music do you want to play?"},
    {"id": "music.guitar",
     "any": ["guitar", "guitars", "guitarist*", "acoustic guitar*", "electric guitar*", "classical guitar*",
             "fretboard", "capo", "capos"],
     "not": ["bass guitar*", "air guitar"],
     "tip": "Start with four or five open chords, like G, C, D, E minor and A minor, and practice switching between them for 15 minutes a day, strumming along to songs you like. Your fingertips will be sore for two or three weeks, then calluses form and it gets easier.",
     "fact": GUITAR_FACTS,
     "list": GUITAR_FACTS,
     "ask": "What kind of music do you want to play?"},
    {"id": "music.bass_guitar",
     "any": ["bass guitar*", "electric bass", "bassist*", "bass player*", "play bass", "playing bass", "learn bass",
             "learning bass", "bass lesson*"],
     "tip": "On bass, lock in with the drummer: start by playing root notes on the beat, alternate two fingers on your plucking hand, and practice with a metronome or drum track every time. A short-scale bass is easier if you have smaller hands.",
     "fact": "A standard bass guitar has four strings, tuned E, A, D and G, an octave lower than the bottom four strings of a guitar, and five-string basses add a low B. The bass links the rhythm of the drums with the harmony of the chords, which is why it's called the backbone of a band.",
     "ask": "What kind of music do you want to play?"},
    {"id": "music.piano",
     "any": ["piano", "pianos", "pianist*", "digital piano*", "grand piano*", "upright piano*", "piano lesson*",
             "piano key*"],
     "tip": "Start with a few lessons or an app like Simply Piano, learn where middle C is and how to read the treble and bass clefs, and practice hands separately before putting them together. Ten to twenty minutes a day on scales and a piece you love works best.",
     "fact": "A standard piano has 88 keys, 52 white and 36 black, and pressing a key makes a felt hammer strike strings inside. Bartolomeo Cristofori invented the piano in Italy around 1700, and an acoustic piano needs tuning by a professional once or twice a year.",
     "ask": "What kind of music do you want to play?"},
    {"id": "music.piano_care",
     "any": ["clean*", "dust*", "care for", "take care of", "tune", "tuning", "tuner*", "humidity", "move a piano",
             "moving a piano", "maintenance", "maintain*", "sticky key*", "sticking key*"],
     "also": [["piano", "pianos", "piano key*"]],
     "tip": "Wipe the keys with a soft cloth barely dampened with water and a drop of mild soap, one key at a time, then dry them; never spray cleaner on the keys. Keep the piano away from windows, heaters and vents, and have an acoustic piano tuned by a professional once or twice a year.",
     "ask": "What kind of music do you want to play?"},
    {"id": "music.drums",
     "any": ["drum", "drums", "drummer*", "drum kit*", "drum set*", "drumming", "drum lesson*", "snare drum*"],
     "tip": "Start with 5A sticks, a practice pad and a metronome: learn a basic rock beat (kick on 1 and 3, snare on 2 and 4, eighth notes on the hi-hat) and practice single and double strokes slowly. An electronic kit with headphones keeps the peace at home.",
     "fact": "A standard drum kit has a bass drum played with a foot pedal, a snare drum, two or three toms, a hi-hat worked by the other foot, and crash and ride cymbals. Drums are among the oldest instruments, used for thousands of years in ceremonies, signaling and dance.",
     "ask": "What kind of music do you want to play?"},
    {"id": "music.ukulele",
     "any": ["ukulele*", "uke", "ukes"],
     "tip": "Start with a soprano or concert ukulele and learn C, A minor, F and G, which together play hundreds of songs, strumming down, down, up, up, down, up along to simple tunes. The soft nylon strings let most beginners play a whole song within two weeks.",
     "fact": "A ukulele has four nylon strings, usually tuned G, C, E and A, and comes in four sizes: soprano, concert, tenor and baritone. It was developed in Hawaii in the 1880s from a small guitar that Portuguese immigrants brought from Madeira.",
     "ask": "What kind of music do you want to play?"},
    {"id": "music.wind",
     "any": ["saxophone*", "sax", "flute*", "clarinet*", "trumpet*", "trombone*", "oboe*", "french horn*", "tuba*",
             "wind instrument*", "brass instrument*", "woodwind*", "recorder lesson*"],
     "tip": "Start by breathing from the diaphragm and forming a steady embouchure, the mouth shape on the mouthpiece, and play long, even notes before scales and songs. Rent a student instrument first and take a few lessons, since breath and mouth habits are hard to undo.",
     "fact": "The saxophone was invented by Adolphe Sax in the 1840s and is a woodwind, since its sound comes from a reed, though it's made of brass. The flute is a woodwind played by blowing across a hole, while the trumpet and trombone are brass, played by buzzing the lips into a mouthpiece.",
     "ask": "What kind of music do you want to play?"},
    {"id": "music.tuning",
     "any": ["tune", "tuning", "tuner*", "out of tune", "in tune", "retune*"],
     "also": [STRINGED + ["string", "strings"]],
     "not": ["piano*", "car", "bike*", "radio", "tune in", "tune out", "tune up"],
     "tip": "Use a clip-on tuner or a free app like GuitarTuna: pluck each open string and turn its peg until the tuner shows the right note (E, A, D, G, B, E on a guitar; G, C, E, A on a ukulele), tuning up to it. If it keeps slipping, stretch new strings and avoid heat and damp.",
     "ask": "What kind of music do you want to play?"},
    {"id": "music.strings",
     "any": ["change strings", "change the strings", "change my strings", "changing strings", "changing the strings",
             "new strings", "restring*", "replace the strings", "replace my strings", "string change*", "old strings",
             "strings"],
     "also": [["guitar*", "ukulele*", "violin*", "bass", "cello*", "banjo*", "mandolin*"]],
     "not": ["how many strings", "tune", "tuning", "tuner*"],
     "tip": "Change guitar strings every two to three months if you play regularly, or sooner when they sound dull, feel rough or won't stay in tune. Swap them one at a time to keep tension on the neck, wind a few neat turns around each peg, then stretch and retune them.",
     "fact": "Change guitar strings every two to three months if you play regularly, or when they sound dull or won't stay in tune. Steel strings, on acoustic and electric guitars, sound bright, while nylon strings, on classical guitars and ukuleles, are softer on the fingers and sound warmer.",
     "ask": "What kind of music do you want to play?"},
    {"id": "music.history",
     "any": ["oldest instrument*", "oldest musical instrument*", "first instrument ever", "first instruments",
             "earliest instrument*", "earliest musical instrument*", "history of music", "music history",
             "origin of music", "invented music", "first music", "ancient instrument*", "ancient music"],
     "also": [["instrument*", "music", "musical", "song*"]],
     "tip": "The oldest known musical instruments are flutes carved from bird bone and mammoth ivory, found in caves in southern Germany and more than 40,000 years old. People were almost certainly singing, clapping and drumming even earlier, but those left no trace.",
     "ask": ""},
    {"id": "music.classical",
     "any": ["classical music", "classical composer*", "composer*", "mozart", "beethoven", "bach", "chopin",
             "vivaldi", "tchaikovsky", "handel", "haydn", "debussy", "moonlight sonata", "fur elise", "symphon*"],
     "tip": "Good ways into classical music are Vivaldi's Four Seasons, Mozart's Eine kleine Nachtmusik, Beethoven's Fifth Symphony, Debussy's Clair de Lune and Tchaikovsky's Nutcracker. A 'classical essentials' playlist or film scores by John Williams are an easy start too.",
     "fact": "Mozart (1756-1791) was an Austrian composer who wrote over 600 works, including The Magic Flute, and composed from the age of five. Beethoven (1770-1827) wrote the Moonlight Sonata, Fur Elise and nine symphonies, the last ones while almost deaf. Bach (1685-1750) was the great Baroque master.",
     "ask": "Any mood you're after?"},
    {"id": "music.jazz",
     "any": ["jazz", "bebop"],
     "tip": "Great jazz to start with: Miles Davis's Kind of Blue, Louis Armstrong, Ella Fitzgerald, Duke Ellington, John Coltrane's A Love Supreme, Dave Brubeck's Take Five and Billie Holiday. For modern jazz, try Kamasi Washington, Esperanza Spalding or Robert Glasper.",
     "fact": "Jazz was born in New Orleans in the early 1900s in African American communities, mixing blues, ragtime and brass bands, and it's built on swing and improvisation. Its giants include Louis Armstrong, Duke Ellington, Charlie Parker and Miles Davis, whose Kind of Blue is the best-selling jazz album.",
     "ask": "Do you like it mellow or upbeat?"},
    {"id": "music.hip_hop",
     "any": ["hip hop", "hiphop", "rap", "rapper*", "rapping", "rap music"],
     "tip": "Classic hip-hop albums to start with include Nas's Illmatic, The Notorious B.I.G.'s Ready to Die, Lauryn Hill's The Miseducation of Lauryn Hill, OutKast's Aquemini, Jay-Z's The Blueprint and Kendrick Lamar's To Pimp a Butterfly.",
     "fact": "Hip-hop began at block parties in the Bronx, New York, in the 1970s, when DJs like Kool Herc looped drum breaks for MCs to rap over, alongside breakdancing and graffiti. Rappers often named the greatest include Tupac, The Notorious B.I.G., Jay-Z, Nas, Eminem and Kendrick Lamar.",
     "ask": "Do you like older or newer hip-hop?"},
    {"id": "music.hearing",
     "any": ["hearing", "ear plug*", "earplug*", "tinnitus", "ringing ears", "ears ringing", "ears are ringing",
             "ears were ringing", "protect my ears", "hearing damage", "hearing loss"],
     "also": [["concert*", "gig", "gigs", "festival*", "music", "headphone*", "earbud*", "airpods", "club*", "band*",
               "speaker*"]],
     "tip": "Wear musicians' earplugs, like Loop or Etymotic, which cut the volume by 15 to 20 decibels without muffling the music, stand away from the speakers and take quiet breaks. Ringing ears afterward are a warning sign; with headphones, keep to 60% volume for 60 minutes.",
     "ask": "Concerts or headphones?"},
    {"id": "music.choir",
     "any": ["choir*", "chorus", "a cappella", "acapella", "barbershop quartet*"],
     "tip": "Most community choirs welcome beginners and many don't audition: you'll sing soprano, alto, tenor or bass, rehearse once a week, and learn warm-ups, breathing and reading music as you go. Nobody expects a solo voice, just turning up and listening to your section.",
     "fact": "A choir is a group of singers, usually split into soprano, alto, tenor and bass parts, who sing together in harmony. A cappella means singing with voices only, no instruments, from the Italian for 'in the chapel style', as barbershop quartets and groups like Pentatonix do.",
     "ask": "Have you sung in a group before?"},
    {"id": "music.earworm",
     "any": ["stuck in my head", "stuck in your head", "stuck in our heads", "stuck in my brain", "earworm*",
             "song stuck", "songs stuck", "catchy"],
     "tip": "A song gets stuck in your head, an earworm, when a catchy, repetitive hook keeps looping in your auditory memory, especially if you only heard part of it. Listening to the whole song, chewing gum or doing an absorbing task like a puzzle usually breaks the loop.",
     "ask": ""},
    {"id": "music.recording",
     "any": ["microphone*", "mic", "mics", "audio interface*", "home studio*", "recording studio*", "record vocals",
             "recording vocals", "record my voice", "record myself", "record a song", "recording a song",
             "record songs", "record my songs"],
     "also": [["music", "song", "songs", "vocal*", "singing", "sing", "voice", "recording", "record", "instrument*",
               "guitar*", "studio"]],
     "not": ["podcast*", "zoom", "meeting*", "webcam*", "gaming", "stream*"],
     "tip": "For vocals at home, a USB mic like the Shure MV7 or Audio-Technica AT2020USB is the simplest start; for more control, a Rode NT1 condenser mic into a Focusrite Scarlett Solo interface costs about $300. Record close to the mic with a pop filter, in a soft-furnished room.",
     "ask": "Vocals, instruments or both?"},
]

YESNO = {
    # "Is it too late to learn an instrument?" names the choice topic's phrase; same answers.
    "music.instrument_choice": _LEISURE_CELLS["music.instrument"],
    "music.guitar": {
        "hard": "Not really: most beginners strum simple songs within a couple of months. The first few weeks are "
                "the hardest, while your fingertips toughen up and chord changes get smoother.",
        "late": "No, adults learn guitar very well: 15 to 20 minutes a day gets most beginners playing simple songs "
                "within a few months, at any age.",
    },
    "music.piano": {
        "hard": "Not at first: most beginners play simple pieces with both hands within a few months. Reading music "
                "and moving the hands independently take longer, so practice a little every day.",
        "late": "No, adults learn piano very well: you practice with more focus than kids, and 15 to 20 minutes a "
                "day gets most beginners playing simple pieces within a few months.",
    },
    "music.drums": {
        "hard": "Not to start: most beginners play a basic rock beat within a few weeks. Coordinating all four "
                "limbs and keeping steady time take longer, so practice slowly with a metronome.",
        "late": "No, it's never too late to learn drums: adults pick up basic beats within weeks, and an electronic "
                "kit with headphones makes practice at home easy.",
    },
    "music.ukulele": {
        "hard": "No, the ukulele is one of the easiest instruments to learn: four soft nylon strings and a few "
                "simple chords let most beginners play a whole song within a couple of weeks.",
    },
}
