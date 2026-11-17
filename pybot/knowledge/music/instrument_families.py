"""Instrument families x aspect: "I'm interested in learning about percussion instruments. What's a common
one?", "What's the largest string instrument?", "Which brass instrument is easiest to play?", "What's the
oldest wind instrument?", plus orchestra superlatives ("Which instrument has the lowest sound in an
orchestra?"). These reached the beginner-instruments list or a fallback row.

One entry per family; the first table row whose phrase is in the message answers, and the first row (what the
family is and its common members) answers when no aspect matches. Comparisons between families belong to the
compare module, and "What is percussion?" to the glossary."""

_INSTRUMENT_WORDS = ["instrument*", "family", "families", "section", "orchestra*", "band", "bands", "play*",
                     "music*", "symphony"]
# Comparisons and asks about one named instrument's mechanics answer elsewhere.
_NOT = ["difference", "different from", "compare*", "vs", "versus", "similar", "repair*", "fix", "clean*", "cost",
        "price*", "buy", "rent", "brand*", "polish*"]

_PERCUSSION = [
    (("common", "example*", "what are", "kinds of", "types of", "list", "name some", "popular"),
     "The drum is the most common percussion instrument. The family also includes cymbals, the tambourine, "
     "triangle, xylophone, marimba, timpani, bongos, congas and maracas: anything you strike, shake or scrape to "
     "make a sound."),
    (("piano",),
     "Partly: the piano is often counted as a percussion instrument because its keys make felt hammers strike the "
     "strings, but it's also a string instrument, and most people simply call it a keyboard instrument."),
    (("largest", "biggest", "lowest", "deepest", "loudest"),
     "The timpani, or kettle drums, and the big bass drum are the largest and deepest percussion instruments in an "
     "orchestra, with the gong and the tam-tam close behind for sheer volume."),
    (("smallest", "highest", "quietest"),
     "The triangle and the small finger cymbals are among the smallest percussion instruments, and the "
     "glockenspiel, with its metal bars, plays the highest notes of the section."),
    (("oldest", "first", "ancient", "history"),
     "Percussion is the oldest kind of music: people clapped, stamped and struck rocks, sticks and hollow logs "
     "long before other instruments existed, and drums go back more than 7,000 years."),
    (("easiest", "beginner*", "start with", "to learn", "for kids", "children"),
     "The easiest percussion instruments to start on are hand drums like the cajón and bongos, the tambourine "
     "and shakers. For a drum kit, begin with a practice pad and a metronome and learn a basic rock beat first."),
    (("how do", "how does", "make sound", "makes sound", "make a sound", "work", "pitched", "unpitched"),
     "Percussion instruments make sound when they're struck, shaken or scraped, which makes a drumhead, a bar or a "
     "piece of metal vibrate. Pitched ones like the xylophone and timpani play notes; unpitched ones like the snare "
     "drum and cymbals keep the rhythm."),
]

_STRINGS = [
    (("common", "example*", "what are", "kinds of", "types of", "list", "name some", "popular"),
     "The guitar is the most common string instrument. The family also includes the violin, viola, cello and "
     "double bass of the orchestra, plus the harp, ukulele, banjo, mandolin and sitar, all played by plucking, "
     "bowing or strumming strings."),
    (("largest", "biggest", "lowest", "deepest"),
     "The double bass is the largest string instrument in the orchestra, about 6 feet (1.8 m) tall, and it plays "
     "the lowest notes; the rare octobass is even bigger, at nearly 12 feet."),
    (("smallest", "highest"),
     "The violin is the smallest string instrument in the orchestra and plays the highest notes, followed by the "
     "viola, cello and double bass; outside the orchestra, the ukulele and mandolin are small too."),
    (("oldest", "first", "ancient", "history"),
     "The harp and the lyre are among the oldest string instruments, played in ancient Mesopotamia and Egypt about "
     "5,000 years ago, and the simple musical bow may be older still."),
    (("easiest", "beginner*", "start with", "to learn", "for kids", "children"),
     "The ukulele is the easiest string instrument to start: four soft nylon strings and simple chord shapes get "
     "you playing songs within weeks. Guitar comes next, while violin and cello take longer because there are no "
     "frets to guide your fingers."),
    (("how do", "how does", "make sound", "makes sound", "make a sound", "work"),
     "String instruments make sound when a string vibrates after being plucked (guitar, harp), bowed (violin, "
     "cello) or struck (piano). The hollow body makes the vibration louder, and a shorter or tighter string plays a "
     "higher note."),
]

_WOODWIND = [
    (("common", "example*", "what are", "kinds of", "types of", "list", "name some", "popular"),
     "Common woodwind instruments are the flute, clarinet, oboe, bassoon, saxophone, piccolo and recorder. They "
     "make sound from air vibrating in a tube, blown across an edge like the flute or through a reed like the "
     "clarinet and oboe."),
    (("saxophone", "sax"),
     "The saxophone is a woodwind even though it's made of brass, because its sound comes from a single reed, like "
     "the clarinet's. Adolphe Sax invented it in the 1840s."),
    (("largest", "biggest", "lowest", "deepest"),
     "The contrabassoon is the largest and lowest woodwind in the orchestra, with more than 16 feet of tubing "
     "folded up; the bassoon is the usual low voice of the section."),
    (("smallest", "highest"),
     "The piccolo is the smallest woodwind and plays the highest notes in the orchestra, about an octave above the "
     "flute."),
    (("oldest", "first", "ancient", "history"),
     "The flute is the oldest known instrument of all: flutes carved from bird bone and mammoth ivory found in "
     "caves in Germany are about 40,000 years old."),
    (("easiest", "beginner*", "start with", "to learn", "for kids", "children"),
     "The recorder is the easiest woodwind to start, which is why schools use it. Among band instruments, the "
     "flute, clarinet and saxophone are good first choices, and the oboe and bassoon are usually harder."),
    (("how do", "how does", "make sound", "makes sound", "make a sound", "work", "reed*"),
     "Woodwinds make sound from a vibrating column of air: you blow across an edge (flute), against a single reed "
     "(clarinet, saxophone) or through a double reed (oboe, bassoon), and covering holes or pressing keys changes "
     "the note."),
]

_BRASS = [
    (("common", "example*", "what are", "kinds of", "types of", "list", "name some", "popular"),
     "The trumpet is the most common brass instrument. The family also includes the trombone, French horn, tuba, "
     "euphonium, cornet and flugelhorn; players buzz their lips into a mouthpiece, and valves or a slide change "
     "the note."),
    (("largest", "biggest", "lowest", "deepest"),
     "The tuba is the largest and lowest brass instrument, with about 18 feet (5.5 m) of coiled tubing; the "
     "sousaphone is a tuba shaped to wrap around a marching player."),
    (("smallest", "highest"),
     "The trumpet is the smallest and highest common brass instrument, and the piccolo trumpet is smaller and "
     "higher still; the cornet is its shorter, mellower cousin."),
    (("oldest", "first", "ancient", "history"),
     "Brass instruments grew out of animal horns and conch shells, and the oldest surviving metal ones are the two "
     "trumpets found in Tutankhamun's tomb, about 3,300 years old."),
    (("easiest", "beginner*", "start with", "to learn", "for kids", "children"),
     "The trumpet, trombone and baritone horn are good first brass instruments, and the trombone's slide shows you "
     "where each note is. The French horn is usually called the hardest to master."),
    (("how do", "how does", "make sound", "makes sound", "make a sound", "work", "valve*"),
     "Brass players make the sound by buzzing their lips into a cup-shaped mouthpiece. Valves (trumpet, tuba) or a "
     "slide (trombone) change the length of tubing the air travels through, which changes the note."),
]

_WIND = [
    (("common", "example*", "what are", "kinds of", "types of", "list", "name some", "popular"),
     "Wind instruments come in two groups: woodwinds like the flute, clarinet, oboe, bassoon and saxophone, and "
     "brass like the trumpet, trombone, French horn and tuba. Both make sound from a vibrating column of air."),
    (("oldest", "first", "ancient", "history"),
     "The flute is the oldest known wind instrument, and the oldest instrument of any kind: bone and ivory flutes "
     "found in German caves are about 40,000 years old."),
    (("largest", "biggest", "lowest", "deepest"),
     "The tuba and the contrabassoon are the largest and lowest wind instruments in the orchestra, and the pipe "
     "organ, technically a wind instrument too, is the biggest of all."),
    (("smallest", "highest"),
     "The piccolo is the smallest wind instrument in the orchestra and plays the highest notes, while the tin "
     "whistle and harmonica are pocket-sized favorites."),
    (("easiest", "beginner*", "start with", "to learn", "for kids", "children"),
     "The recorder and the harmonica are the easiest wind instruments to start, and among band instruments the "
     "flute, clarinet, saxophone and trumpet are good first choices."),
]

_KEYBOARD = [
    (("common", "example*", "what are", "kinds of", "types of", "list", "name some", "popular"),
     "Common keyboard instruments are the piano, organ, harpsichord, electronic keyboard and synthesizer, plus the "
     "accordion and celesta. The piano is the most popular, and its hammers striking strings make it part string, "
     "part percussion."),
    (("oldest", "first", "ancient", "history"),
     "The organ is the oldest keyboard instrument: the hydraulis, a water-powered organ, was invented in ancient "
     "Greece in the 3rd century BC. The harpsichord came in the 1400s and the piano around 1700."),
    (("easiest", "beginner*", "start with", "to learn", "for kids", "children"),
     "An electronic keyboard is the easiest and cheapest way to start, and a digital piano with 88 weighted keys "
     "is the better choice if you want to move on to real piano."),
]

_ORCHESTRA = [
    (("lowest", "deepest"),
     "The double bass, the tuba and the contrabassoon play the lowest notes in an orchestra, one each from the "
     "strings, the brass and the woodwinds."),
    (("highest",),
     "The piccolo plays the highest notes in the orchestra, with the violin as the highest string instrument and "
     "the glockenspiel as the highest of the percussion."),
    (("largest", "biggest"),
     "The double bass is the largest instrument most orchestras carry, with the harp, the timpani and the tuba not "
     "far behind; a concert hall's pipe organ, if it has one, dwarfs them all."),
    (("smallest",),
     "The piccolo is the smallest instrument in most orchestras, about half the length of a flute, along with "
     "the triangle in the percussion section."),
    (("loudest",),
     "The brass and percussion are the loudest sections, and the trumpets, trombones, timpani and bass drum can "
     "easily cut through the whole orchestra."),
    (("most common", "most players", "most numerous", "most of"),
     "Violins are the most numerous instruments in a symphony orchestra, usually about 30 split between first and "
     "second violins, which is why the strings are the biggest section."),
    (("most important",),
     "No one instrument is most important, but the first violins carry many melodies and their leader, the "
     "concertmaster, leads the strings; the oboe plays the A the whole orchestra tunes to."),
]


def _answer(table):
    def answer(turn, ctx):
        from ..entertainment import _match_first
        return _match_first(turn, table)
    return answer


def _family(fid, words, table, also=None, not_=()):
    return {"id": "music.family." + fid, "any": words, "also": [also or _INSTRUMENT_WORDS],
            "not": _NOT + list(not_), "weight": 0.1, "ask": "", "answers": [_answer(table)]}


ENTRIES = [
    _family("percussion", ["percussion", "percussion instrument*", "percussion family", "percussion section"],
            _PERCUSSION, not_=["massage*", "massager*", "gun", "guns", "cap", "caps", "drill*"]),
    _family("strings", ["string instrument*", "stringed instrument*", "string family", "string section",
                        "strings section", "bowed instrument*"], _STRINGS),
    _family("woodwind", ["woodwind", "woodwinds", "woodwind instrument*", "woodwind family", "woodwind section"],
            _WOODWIND),
    _family("brass", ["brass", "brass instrument*", "brass family", "brass section", "brass band*"], _BRASS),
    _family("wind", ["wind instrument*", "wind family", "wind section"], _WIND),
    _family("keyboard", ["keyboard instrument*", "keyboard family", "keyboard instruments"], _KEYBOARD),
    {"id": "music.family.orchestra_superlatives",
     "any": ["lowest", "deepest", "highest", "largest", "biggest", "smallest", "loudest", "most common",
             "most players", "most numerous", "most important"],
     "also": [["orchestra", "orchestras", "orchestral", "symphony"],
              ["instrument", "instruments", "section", "sound", "sounds", "note", "notes", "pitch", "plays"]],
     "not": _NOT + ["brass", "woodwind*", "string instrument*", "strings", "percussion", "largest orchestra*",
                    "biggest orchestra*", "best orchestra*", "famous orchestra*", "oldest orchestra*"],
     "weight": 0.1, "ask": "", "answers": [_answer(_ORCHESTRA)]},
]
