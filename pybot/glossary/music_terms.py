"""Music terms music_arts.py lacks: theory and notation, voice types, performance, recording
gear and listening formats. Words with other meanings (sharp, flat, staff, bar, rest, single,
amp) carry a `sense` list, so they answer only when the message is about music; EP, riff and capo
are music first, so they answer bare."""

# Context words for the sense lists. None holds a term's own word: "flat" in the list for "flat" let
# "What is a flat in London?" through.
_NOTATION = ["music", "musical", "note", "notes", "sheet", "piano", "keyboard", "guitar", "violin", "song", "songs",
             "clef", "scale", "scales", "key", "keys", "chord", "chords", "theory", "play", "playing", "read",
             "reading", "beat", "beats", "rhythm", "melody", "symbol", "sign", "lesson", "lessons", "instrument"]
_ACCIDENTALS = ["sharp", "sharps", "flat", "flats"]
_VOICE = ["voice", "voices", "sing", "singing", "singer", "singers", "choir", "vocal", "vocals", "range", "opera",
          "harmony", "part", "parts"]
_SONG = ["song", "songs", "music", "chorus", "verse", "songwriting", "lyrics", "track", "melody", "tune"]
_GEAR = ["guitar", "bass", "music", "speaker", "speakers", "sound", "band", "pedal", "pedals", "electric",
         "recording", "studio", "vocals", "microphone", "mic", "audio", "instrument"]
_RELEASE = ["song", "songs", "music", "release", "released", "artist", "band", "singer", "track", "tracks",
            "chart", "charts", "record", "vinyl", "spotify", "rapper"]
_STUDIO = ["music", "song", "songs", "track", "tracks", "recording", "record", "audio", "vocals", "producer",
           "studio", "beat", "beats", "daw"]
_FOUR_FOUR = ("4/4 time means four beats in every measure, with the quarter note getting one beat: count 1, 2, 3, 4. "
              "It's so common it's called common time and written as a C, and most pop, rock and hip-hop songs "
              "use it.")
_THREE_FOUR = ("3/4 time means three quarter-note beats per measure, counted ONE-two-three with the stress on the "
               "first beat. It's the time of waltzes, like The Blue Danube, and of songs like Happy Birthday.")
_SIX_EIGHT = ("6/8 time has six eighth notes per measure, felt as two big beats of three (ONE-two-three FOUR-five-"
              "six), which gives a lilting, rolling feel, as in House of the Rising Sun or Nothing Else Matters.")

TERMS = [
    # ---- tempo and rhythm
    {"term": "bpm", "aka": ["beats per minute", "bpms"],
     "def": "BPM means beats per minute, the speed of a piece of music. Ballads sit around 60 to 80 BPM, most pop "
            "songs 100 to 130 and house and dance tracks about 120 to 130; a metronome at 60 clicks once a second."},
    {"term": "4 4 time", "aka": ["four four time", "common time", "4 4 time signature"], "def": _FOUR_FOUR},
    {"term": "4 4", "sense": _NOTATION + ["time", "mean", "signature"], "def": _FOUR_FOUR},
    {"term": "3 4 time", "aka": ["three four time", "waltz time", "3 4 time signature"], "def": _THREE_FOUR},
    {"term": "3 4", "sense": _NOTATION + ["time", "signature", "waltz"], "def": _THREE_FOUR},
    {"term": "6 8 time", "aka": ["six eight time", "6 8 time signature"], "def": _SIX_EIGHT},
    {"term": "6 8", "sense": _NOTATION + ["time", "signature"], "def": _SIX_EIGHT},
    {"term": "syncopation", "aka": ["syncopated rhythm", "syncopated"],
     "def": "Syncopation is rhythm that stresses the off-beats or weak beats instead of the main ones, giving music "
            "a catchy, surprising push. It's at the heart of jazz, funk, reggae and ragtime."},
    {"term": "downbeat", "sense": _NOTATION + ["conductor", "count"],
     "def": "The downbeat is the first and strongest beat of a measure, the 'one' a conductor marks with a downward "
            "stroke of the baton."},
    {"term": "measure", "aka": ["bar", "bars", "measures", "bar line", "bar lines"],
     "sense": _NOTATION + ["time signature", "staff", "rest", "rests"],
     "def": "A measure, or bar, is one short section of music between two vertical bar lines, holding the number of "
            "beats the time signature gives: in 4/4 time each measure has four quarter-note beats."},
    {"term": "rest", "aka": ["rests"], "sense": _NOTATION,
     "def": "In music, a rest is a symbol for silence: it tells you not to play for a set length, just as a note "
            "tells you how long to play. There are whole, half, quarter and eighth rests, matching the note values."},
    {"term": "waltz",
     "def": "A waltz is a graceful dance, and the music for it, in 3/4 time, counted ONE-two-three. It was made "
            "famous in 19th-century Vienna by Johann Strauss II, whose The Blue Danube is the best-known waltz."},
    # ---- pitch, scales and keys
    {"term": "musical scale", "aka": ["music scale", "musical scales", "music scales"],
     "def": "A musical scale is a set of notes in order of pitch, going up or down, that melodies and keys are built "
            "from. The C major scale is C, D, E, F, G, A, B and C, all the white keys on a piano."},
    {"term": "key signature", "aka": ["key signatures"],
     "def": "A key signature is the group of sharps or flats at the start of each line of sheet music, telling you "
            "which notes to play sharp or flat all the way through. One sharp (F sharp) means G major or E minor; "
            "none at all means C major or A minor."},
    {"term": "sharps and flats", "aka": ["sharp and flat", "flats and sharps", "sharps flats"],
     "def": "Sharps and flats move a note by a half step: a sharp (#) raises it and a flat (b) lowers it. On a "
            "piano they're mostly the black keys, so C sharp and D flat are the same key."},
    {"term": "sharp", "aka": ["sharps", "sharp note", "sharp notes", "sharp sign"],
     "sense": _NOTATION + ["flat", "flats"],
     "def": "In music, a sharp (#) raises a note by a half step, to the very next key up on a piano: C sharp is the "
            "black key just right of C."},
    {"term": "flat", "aka": ["flats", "flat note", "flat notes", "flat sign"],
     "sense": _NOTATION + ["sharp", "sharps"],
     "def": "In music, a flat (b) lowers a note by a half step, to the very next key down on a piano: B flat is the "
            "black key just left of B."},
    {"term": "natural", "aka": ["natural sign"], "sense": ["sharp", "flat", "sharps", "flats", "sheet", "clef", "staff",
                                                         "accidental", "note", "notes"],
     "def": "In music, a natural sign cancels a sharp or flat, so the note goes back to its plain pitch, like F "
            "natural after an F sharp."},
    {"term": "accidental", "aka": ["accidentals"], "sense": _NOTATION + _ACCIDENTALS,
     "def": "An accidental is a sharp, flat or natural sign written in front of a note that isn't in the key "
            "signature; it changes that note until the end of the measure."},
    {"term": "semitone", "aka": ["semitones", "half step", "half steps", "half tone", "half tones"],
     "def": "A semitone, or half step, is the smallest distance between two notes in Western music, like moving "
            "from one piano key to the very next, black or white. Two semitones make a whole step, and an octave "
            "has 12 of them."},
    {"term": "whole step", "aka": ["whole steps", "whole tone", "whole tones"],
     "def": "A whole step, or whole tone, is two half steps, like C to D on a piano with a black key between. The "
            "major scale's pattern is whole, whole, half, whole, whole, whole, half."},
    {"term": "interval", "aka": ["intervals"], "sense": _NOTATION + ["third", "fifth", "octave", "pitch"],
     "def": "In music, an interval is the distance in pitch between two notes, named by counting letter names: C up "
            "to E is a third, C to G a fifth and C to the next C an octave. Melodies and chords are built from "
            "intervals."},
    {"term": "circle of fifths", "aka": ["circle of 5ths", "cycle of fifths", "circle of fourths"],
     "def": "The circle of fifths arranges the 12 keys like a clock, each a fifth apart: C at the top, then G, D, A "
            "and E clockwise, each adding one sharp, while F, B flat and E flat counterclockwise add flats. It shows "
            "key signatures at a glance and which chords sound good together."},
    {"term": "major scale", "aka": ["major scales"],
     "def": "A major scale is the seven-note scale with the bright sound of do-re-mi, built from whole, whole, half, "
            "whole, whole, whole, half steps. C major is all the white keys from C to C."},
    {"term": "minor scale", "aka": ["minor scales", "natural minor"],
     "def": "A minor scale is a seven-note scale with a darker, sadder sound than major. The natural minor follows "
            "whole, half, whole, whole, half, whole, whole steps; A minor is all the white keys from A to A."},
    {"term": "pentatonic scale", "aka": ["pentatonic", "pentatonic scales", "minor pentatonic", "major pentatonic"],
     "def": "A pentatonic scale has five notes, like C, D, E, G and A. With no half steps it's hard to sound wrong, "
            "which is why it's the go-to scale for guitar solos, blues and rock, and folk tunes the world over."},
    {"term": "chromatic scale", "aka": ["chromatic scales"],
     "def": "The chromatic scale is all 12 notes in order, each a half step apart: every white and black key on a "
            "piano from one C to the next."},
    {"term": "relative minor", "aka": ["relative major", "relative minors", "relative key"],
     "def": "A relative minor is the minor key that shares a major key's key signature, starting three half steps "
            "lower: A minor is the relative minor of C major, and E minor of G major."},
    {"term": "tonic", "sense": _NOTATION + ["home"],
     "def": "The tonic is the first note of a scale and the home note of a key, where a melody feels finished: in "
            "C major the tonic is C."},
    {"term": "transpose", "aka": ["transposing", "transposition"], "sense": _NOTATION + ["singer", "sing", "range"],
     "def": "To transpose music is to move it into a different key, raising or lowering every note by the same "
            "interval, usually so it suits a singer's range or another instrument."},
    {"term": "solfege", "aka": ["solfeggio", "do re mi", "solfa", "sol fa", "tonic sol fa"],
     "def": "Solfege is singing the notes of a scale with syllables: do, re, mi, fa, sol, la, ti, do. It trains your "
            "ear to hear how notes relate, and it's how The Sound of Music's Do-Re-Mi teaches the scale."},
    # ---- chords and harmony
    {"term": "triad", "aka": ["triads"], "sense": _NOTATION + ["third", "fifth", "root"],
     "def": "A triad is a three-note chord made of a root, a third and a fifth. C major is C, E and G; C minor is C, "
            "E flat and G."},
    {"term": "chord progression", "aka": ["chord progressions"],
     "def": "A chord progression is the series of chords a song moves through, its harmonic backbone. The I-V-vi-IV "
            "progression, C, G, A minor and F in C major, powers hundreds of pop hits, from Let It Be to Someone "
            "Like You."},
    {"term": "arpeggio", "aka": ["arpeggios", "broken chord", "broken chords"],
     "def": "An arpeggio is a chord played one note at a time instead of all at once, like C, E, G, C going up. "
            "Pianists and guitarists practice them for finger skill, and they fill many accompaniments."},
    {"term": "power chord", "aka": ["power chords", "5 chord"],
     "def": "A power chord is a two-note guitar chord, the root and the fifth (often with the octave), written like "
            "E5. It's neither major nor minor, so it sounds huge with distortion: the backbone of rock and punk."},
    {"term": "barre chord", "aka": ["barre chords", "bar chord", "bar chords"],
     "def": "A barre chord is a guitar chord where one finger, usually the index, presses all the strings across a "
            "fret, so one shape slides up the neck to play any key. F major at the first fret is the famous hard "
            "one beginners learn first."},
    {"term": "cadence", "aka": ["cadences"], "sense": _NOTATION + ["phrase", "piece", "ending"],
     "def": "In music, a cadence is the chord move that ends a phrase, like punctuation. A perfect cadence (V to I, "
            "G to C in C major) sounds final, while a half cadence ending on V sounds like a question."},
    # ---- notation and expression
    {"term": "staff", "aka": ["stave", "staves", "musical staff", "music staff"],
     "sense": _NOTATION + _ACCIDENTALS + ["lines", "clef"],
     "def": "The staff, or stave, is the set of five lines and four spaces music is written on. Each line and space "
            "stands for a pitch, and the clef at the start says which."},
    {"term": "clef", "aka": ["clefs", "alto clef", "tenor clef"],
     "def": "A clef is the symbol at the start of a staff that tells you which notes the lines and spaces stand for: "
            "the treble clef for higher notes, the bass clef for lower ones, and the alto clef for viola."},
    {"term": "ledger line", "aka": ["ledger lines", "leger lines"],
     "def": "Ledger lines are short extra lines above or below the staff for notes too high or low to fit on its "
            "five lines, like middle C just below the treble staff."},
    {"term": "dynamics", "aka": ["musical dynamics", "dynamic markings"], "sense": _NOTATION + ["loud", "soft"],
     "def": "Dynamics are how loud or soft music is played, marked in Italian: piano (p) means soft, forte (f) loud, "
            "mezzo-forte medium-loud, and crescendo means getting gradually louder."},
    {"term": "forte", "aka": ["fortissimo"], "sense": _NOTATION + ["loud", "soft", "dynamics", "piano"],
     "def": "Forte (f) is the Italian marking for playing loudly; fortissimo (ff) means very loud, and piano (p) is "
            "its opposite, soft."},
    {"term": "crescendo", "aka": ["crescendos", "decrescendo", "diminuendo"],
     "def": "A crescendo is a gradual increase in volume, marked cresc. or with a widening hairpin sign; getting "
            "gradually quieter is a decrescendo or diminuendo."},
    {"term": "fermata", "aka": ["fermatas"],
     "def": "A fermata is a sign like an eye, a dot under an arc, over a note or rest: hold it longer than its "
            "written length, as long as the performer or conductor chooses."},
    {"term": "legato",
     "def": "Legato means playing notes smoothly and connected, with no gaps, and is marked with a curved slur; its "
            "opposite is staccato."},
    {"term": "staccato",
     "def": "Staccato means playing notes short and detached, marked with a dot above or below each note; its "
            "opposite is legato, smooth and connected."},
    {"term": "timbre", "aka": ["tone color", "tone colour"],
     "def": "Timbre, or tone color, is what makes two sounds at the same pitch and volume sound different, like a "
            "flute and a violin playing the same note. It comes from each instrument's mix of overtones."},
    {"term": "vibrato",
     "def": "Vibrato is a slight, regular wobble in pitch that singers and string players add to a held note to make "
            "it warmer and more expressive."},
    # ---- voices
    {"term": "soprano", "aka": ["sopranos"],
     "def": "A soprano is the highest singing voice, usually a woman's or a child's, reaching about two octaves up "
            "from middle C. From high to low the main voice types are soprano, mezzo-soprano, alto, tenor, "
            "baritone and bass."},
    {"term": "mezzo soprano", "aka": ["mezzo", "mezzo sopranos"],
     "def": "A mezzo-soprano is the female voice between soprano and alto, warm and rich in the middle range; Bizet's "
            "Carmen is the famous mezzo role."},
    {"term": "alto", "aka": ["altos"], "sense": _VOICE + ["soprano", "tenor"],
     "def": "An alto is the lowest female singing voice, below soprano and mezzo-soprano. In a choir the altos "
            "usually sing the harmony just under the melody."},
    {"term": "tenor", "aka": ["tenors"], "sense": _VOICE + ["soprano", "baritone", "alto"],
     "def": "A tenor is the highest common male singing voice, roughly from the C below middle C to the C above it; "
            "Luciano Pavarotti and Andrea Bocelli are famous tenors."},
    {"term": "baritone", "aka": ["baritones"], "sense": _VOICE + ["tenor", "bass"],
     "def": "A baritone is the middle male singing voice, between tenor and bass, and the range most men speak and "
            "sing in."},
    {"term": "bass voice", "aka": ["bass singer", "bass singers", "basso"],
     "def": "A bass is the lowest singing voice, usually reaching down to about the E two octaves below middle C."},
    {"term": "falsetto",
     "def": "Falsetto is a light, airy voice above your normal range, made by vibrating only the edges of the vocal "
            "folds. Barry Gibb of the Bee Gees, Prince and Frank Ocean are famous for it."},
    {"term": "head voice", "aka": ["chest voice", "head and chest voice", "chest and head voice", "mixed voice",
                                  "mix voice"],
     "def": "Head voice is the lighter, higher part of your singing range that resonates in your head; chest voice "
            "is the fuller, lower sound you speak in. Blending the two, a mixed voice, is how singers reach high "
            "notes without straining."},
    {"term": "vocal range", "aka": ["singing range", "voice range"],
     "def": "Your vocal range is the span of notes you can sing, lowest to highest. Most untrained voices cover about "
            "one and a half to two octaves; slide down and up from a comfortable note with a piano or tuner app to "
            "find yours."},
    {"term": "tone deaf", "aka": ["tone deafness", "amusia"],
     "def": "Being truly tone deaf (amusia) means not hearing differences in pitch, and it's rare, only about 1 to 4% "
            "of people. Most people who think they're tone deaf just haven't trained their voice yet."},
    # ---- forms and performance
    {"term": "orchestra conductor", "aka": ["music conductor", "choir conductor", "symphony conductor",
                                           "orchestral conductor", "band conductor"],
     "def": "An orchestra conductor leads the musicians with a baton and gestures, setting the tempo, cueing "
            "entrances and shaping the volume and mood; in rehearsals they decide how the piece should sound."},
    {"term": "riff", "aka": ["riffs", "guitar riff", "guitar riffs"],
     "def": "A riff is a short, repeated musical phrase, often on guitar, that a song is built around, like the "
            "openings of Smoke on the Water or Seven Nation Army."},
    {"term": "bridge", "aka": ["bridge of a song", "bridge of the song", "song bridge", "bridge in a song"],
     "sense": ["song", "songs", "chorus", "verse", "songwriting", "lyrics"],
     "def": "In a song, the bridge is a contrasting section, usually after the second chorus, with new chords or "
            "melody that builds tension before the final chorus."},
    {"term": "refrain", "aka": ["refrains"], "sense": _SONG + ["poem", "poetry", "lines"],
     "def": "A refrain is a line or group of lines repeated through a song or poem, often at the end of each verse; "
            "in pop songs the chorus does that job."},
    {"term": "coda", "sense": _NOTATION + ["piece", "ending", "end"],
     "def": "A coda is the closing passage of a piece of music, added after the main part to wrap it up; coda is "
            "Italian for 'tail'."},
    {"term": "motif", "aka": ["motifs", "musical motif"], "sense": _NOTATION + ["symphony", "theme"],
     "def": "In music, a motif is a short musical idea that keeps returning, like the four-note da-da-da-DUM that "
            "opens Beethoven's Fifth Symphony."},
    {"term": "ostinato",
     "def": "An ostinato is a short musical pattern repeated over and over, like the snare rhythm of Ravel's Bolero "
            "or the two-note Jaws theme."},
    {"term": "polyphony", "aka": ["polyphonic"],
     "def": "Polyphony is music with two or more independent melodies at once, like a round or a Bach fugue."},
    {"term": "unison", "sense": _NOTATION + _VOICE,
     "def": "In music, unison means two or more people singing or playing the same note or melody at the same "
            "time."},
    {"term": "composer", "aka": ["composers", "music composer", "film composer"],
     "def": "A composer is someone who writes music, creating the melodies, harmonies and rhythms for anything from "
            "symphonies and operas to film scores, video games and songs. Bach, Mozart and Beethoven are famous "
            "classical composers, and John Williams and Hans Zimmer are known for film."},
    {"term": "overture", "aka": ["overtures"],
     "def": "An overture is the instrumental piece that opens an opera, musical or ballet, often previewing its main "
            "tunes, like Rossini's William Tell Overture; some, like Tchaikovsky's 1812 Overture, stand alone."},
    {"term": "sonata", "aka": ["sonatas"],
     "def": "A sonata is a piece for one or two instruments, usually in three or four movements, like Beethoven's "
            "Moonlight Sonata for piano."},
    {"term": "movement", "aka": ["movements"], "sense": ["symphony", "sonata", "concerto", "orchestra", "classical",
                                                        "piece", "composer", "suite", "quartet"],
     "def": "In music, a movement is a self-contained section of a larger work such as a symphony or concerto, often "
            "with its own tempo; a symphony usually has four."},
    {"term": "aria", "aka": ["arias"],
     "def": "An aria is a solo song in an opera where a character pours out their feelings, like Puccini's Nessun "
            "dorma."},
    {"term": "libretto", "aka": ["librettos", "libretti"],
     "def": "A libretto is the text of an opera or musical, all the words that are sung or spoken, written by a "
            "librettist."},
    {"term": "encore", "aka": ["encores"],
     "def": "An encore is an extra song an artist plays after the planned end of a show because the audience keeps "
            "cheering; it's French for 'again'."},
    {"term": "setlist", "aka": ["set list", "setlists", "set lists"],
     "def": "A setlist is the list of songs a band plays at a show, in order; fans check setlist.fm to see what an "
            "artist has been playing on tour."},
    {"term": "headliner", "aka": ["headliners", "headline act", "headlining act"],
     "def": "The headliner is the main act at a concert or festival, who plays last and longest, usually 90 minutes "
            "to two hours after the opening acts."},
    {"term": "opening act", "aka": ["opening acts", "support act", "support acts", "supporting act"],
     "def": "An opening act, or support act, plays before the headliner, usually a 30 to 45 minute set to warm up "
            "the crowd."},
    {"term": "mosh pit", "aka": ["mosh pits", "moshing"],
     "def": "A mosh pit is the area near the stage at rock, punk and metal shows where fans jump and shove into each "
            "other. If you'd rather not, stand toward the sides or back, and if someone falls, help them up."},
    # ---- recording and gear
    {"term": "audio interface", "aka": ["audio interfaces", "recording interface"],
     "def": "An audio interface is a small box that connects microphones and instruments to your computer and turns "
            "their signal into clean digital audio, far better than a built-in input. The Focusrite Scarlett Solo, "
            "about $130, is a popular first one."},
    {"term": "condenser microphone", "aka": ["condenser mic", "condenser mics", "condenser microphones"],
     "def": "A condenser microphone is a sensitive studio mic that captures detail and high frequencies, great for "
            "vocals and acoustic instruments, and it needs 48V phantom power. Dynamic mics like the Shure SM58 are "
            "tougher and suit loud stages."},
    {"term": "midi", "aka": ["midi keyboard", "midi controller", "midi controllers", "midi keyboards"],
     "def": "MIDI (Musical Instrument Digital Interface) is a 1983 standard that lets keyboards and computers send "
            "note data, which keys were pressed, how hard and for how long, rather than sound. A MIDI keyboard plays "
            "the instruments inside music software."},
    {"term": "amplifier", "aka": ["amp", "amps", "amplifiers", "guitar amp", "guitar amps"], "sense": _GEAR,
     "def": "An amplifier, or amp, makes a weak signal from a guitar, microphone or player strong enough to drive "
            "speakers. Guitar amps also shape the tone, from clean and warm to crunchy distortion."},
    {"term": "pickup", "aka": ["pickups", "humbucker", "humbuckers", "single coil pickups"],
     "sense": ["guitar", "guitars", "bass", "electric", "strings", "amp"],
     "def": "A pickup is the magnet-and-coil device under the strings of an electric guitar that turns string "
            "vibrations into a signal for the amp. Single coils sound bright, humbuckers warmer and thicker."},
    {"term": "distortion", "sense": ["guitar", "amp", "pedal", "pedals", "rock", "metal", "music", "sound", "tone"],
     "def": "Distortion is the gritty, crunchy guitar sound made by pushing an amp or effects pedal past its clean "
            "limit, the sound of most rock and metal."},
    {"term": "reverb", "sense": ["music", "sound", "vocals", "voice", "guitar", "recording", "song", "pedal", "mix",
                                 "audio"],
     "def": "Reverb is the natural echo of sound reflecting off a room's surfaces. In recording it's added "
            "electronically to make vocals and instruments sound fuller, from a small room to a cathedral."},
    {"term": "sample", "aka": ["samples", "sampled"], "sense": ["music", "song", "songs", "beat", "beats", "producer",
                                                              "hip hop", "track", "rap", "record"],
     "def": "In music, a sample is a piece of an existing recording reused in a new track, like a drum break or a "
            "vocal line; hip-hop producers built the genre on samples."},
    {"term": "mixing", "aka": ["mixing and mastering"], "sense": _STUDIO + ["mastering"],
     "def": "Mixing is balancing a song's separate tracks, vocals, drums and guitars, with volume, EQ and effects so "
            "they fit together. Mastering comes after, polishing the final mix so it sounds loud, clear and "
            "consistent on every speaker."},
    {"term": "mastering", "sense": _STUDIO + ["mixing"],
     "def": "Mastering is the last step in making a record: polishing the finished mix with EQ, compression and "
            "limiting so it sounds loud, clear and consistent on any speaker, from earbuds to a club system."},
    {"term": "tuner", "aka": ["tuners", "guitar tuner", "clip on tuner"],
     "sense": ["guitar", "instrument", "tune", "tuning", "strings", "violin", "ukulele", "music", "bass"],
     "def": "A tuner is a device or app that shows whether each note you play is in tune. Clip-on tuners read "
            "vibrations through the headstock, and free apps like GuitarTuna listen through your phone's "
            "microphone."},
    {"term": "tuning fork", "aka": ["tuning forks"],
     "def": "A tuning fork is a two-pronged metal fork that rings at one exact pitch when struck, most often A at "
            "440 Hz, used to tune instruments and to test hearing."},
    # ---- listening formats
    {"term": "ep", "aka": ["eps", "extended play"],
     "def": "An EP, or extended play, is a release longer than a single but shorter than an album, usually three to "
            "six songs and under 30 minutes; new artists often start with one."},
    {"term": "lp", "aka": ["lps", "long play", "long playing record"], "sense": _RELEASE + ["turntable"],
     "def": "An LP, or long-playing record, is a 12-inch vinyl album that plays at 33 1/3 rpm, about 20 minutes a "
            "side; Columbia introduced it in 1948."},
    {"term": "single", "aka": ["singles"], "sense": _RELEASE,
     "def": "A single is one song released on its own, usually ahead of an album, to get radio and streaming play."},
    {"term": "album", "aka": ["albums", "music album"], "sense": _RELEASE + ["listen", "listening"],
     "def": "An album is a collection of songs released together as one work, usually 8 to 15 tracks and 30 to 60 "
            "minutes long."},
    {"term": "mixtape", "aka": ["mixtapes", "mix tape", "mix tapes"],
     "def": "A mixtape was a compilation of songs recorded onto a cassette, often for a friend. In hip-hop it now "
            "means a free or informal album an artist releases between official ones."},
    # ---- music and the brain
    {"term": "earworm", "aka": ["earworms", "ear worm", "ear worms"],
     "def": "An earworm is a catchy bit of a song, usually the chorus, that gets stuck looping in your head. Chewing "
            "gum, a puzzle that takes focus or listening to the whole song through usually breaks the loop."},
    {"term": "frisson", "aka": ["music chills", "musical chills", "chills from music"],
     "def": "Frisson is the chills or goosebumps music can give you, usually at a surprise like a key change or a big "
            "entrance, when the brain's reward system releases dopamine."},
    {"term": "mozart effect",
     "def": "The Mozart effect is the idea that listening to Mozart makes you smarter. A 1993 study found a small "
            "boost on one spatial task that faded in about 15 minutes, and later research found no lasting effect; "
            "learning to play music has better evidence."},
    {"term": "capo", "aka": ["capos"],
     "def": "A capo is a clamp across a guitar's fretboard that raises the pitch of every string, so you can play a "
            "song in a higher key with the same easy chord shapes."},
    {"term": "music video", "aka": ["music videos"],
     "def": "A music video is a short film made to go with a song, usually to promote it, mixing performance with "
            "a story or striking visuals. MTV made them central to pop from 1981, with Michael Jackson's Thriller "
            "and a-ha's Take On Me among the most famous, and today they live mostly on YouTube."},
    {"term": "sound engineer", "aka": ["sound engineers", "audio engineer", "audio engineers", "sound tech",
                                       "sound technician", "live sound engineer", "front of house engineer"],
     "def": "A sound engineer runs the audio: at a concert they mix every microphone and instrument at the desk in "
            "the crowd so the room hears a balanced sound, while a monitor engineer sets what the band hears on "
            "stage. In a studio, they record, mix and master the tracks."},
    {"term": "one hit wonder", "aka": ["one hit wonders"],
     "def": "A one-hit wonder is an artist remembered for a single big hit and little else, like Macarena by Los del "
            "Rio, Ice Ice Baby by Vanilla Ice, Mickey by Toni Basil, Come On Eileen by Dexys Midnight Runners and "
            "Somebody That I Used to Know by Gotye."},
    {"term": "diss track", "aka": ["diss song", "diss record"],
     "def": "A diss track is a song written to insult another artist, a staple of rap feuds: Tupac's Hit 'Em Up "
            "went after Biggie, Jay-Z's Takeover and Nas's Ether traded shots in 2001, and Kendrick Lamar's Not Like "
            "Us, aimed at Drake, won five Grammys in 2025."},
]
