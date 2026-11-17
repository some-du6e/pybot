"""Music, entertainment and hobby terms: instruments, music theory, genres, performance,
film, TV and games, and crafts and pastimes."""

_MUSIC = ["music", "musical", "song", "songs", "band", "bands", "genre", "genres", "listen", "listening", "album",
          "artist", "artists", "guitar", "sound", "singer", "playlist", "concert", "radio", "style"]
_THEORY = ["music", "musical", "song", "songs", "notes", "note", "piano", "guitar", "play", "playing", "learn",
           "learning", "chords", "chord", "instrument", "theory", "sing", "singing", "major", "minor", "keyboard"]

TERMS = [
    # instruments
    {"term": "musical instrument", "aka": ["instrument"],
     "sense": ["music", "musical", "play", "playing", "learn", "learning", "orchestra", "band", "sound", "lessons"],
     "def": "A musical instrument is anything made or used to produce music. They're grouped into strings (violin, "
            "guitar), woodwinds (flute, clarinet), brass (trumpet, trombone), percussion (drums, xylophone) and "
            "keyboards (piano), plus electronic ones like the synthesizer."},
    {"term": "violin", "aka": ["fiddle"],
     "def": "The violin is a small wooden string instrument with four strings tuned G, D, A and E, played by drawing a "
            "bow across the strings or plucking them. It's the highest-pitched member of the violin family (with the "
            "viola, cello and double bass) and leads the orchestra."},
    {"term": "viola",
     "def": "The viola is a string instrument a little larger than a violin with a deeper, warmer tone, tuned five "
            "notes lower (C, G, D, A). It plays the middle harmonies in orchestras and string quartets."},
    {"term": "cello", "aka": ["violoncello"],
     "def": "The cello is a large string instrument played sitting down, held between the knees and resting on an end "
            "pin, and played with a bow. Its rich, deep voice is often said to be the closest to the human voice."},
    {"term": "double bass", "aka": ["upright bass", "contrabass", "string bass"],
     "def": "The double bass is the largest and lowest-pitched string instrument in the orchestra, taller than most "
            "adults. It's played with a bow in classical music and plucked in jazz."},
    {"term": "guitar",
     "def": "The guitar is a string instrument, usually with six strings, played by strumming or plucking while your "
            "other hand presses the strings on the frets to change notes. Acoustic guitars are hollow and loud on "
            "their own, while electric guitars need an amplifier."},
    {"term": "acoustic guitar",
     "def": "An acoustic guitar has a hollow wooden body that amplifies the strings' sound naturally, with no "
            "electricity needed. Steel-string ones are bright and used in folk and pop, and nylon-string classical "
            "guitars are softer and easier on beginners' fingers."},
    {"term": "electric guitar",
     "def": "An electric guitar has magnetic pickups that turn string vibrations into an electrical signal, which an "
            "amplifier makes loud. It usually has a solid body, lighter strings than an acoustic, and pedals can "
            "change its sound."},
    {"term": "bass guitar", "aka": ["electric bass"],
     "def": "A bass guitar usually has four thick strings tuned an octave below a guitar's lowest four. It holds down "
            "the low end and locks in with the drums to drive the rhythm of a band."},
    {"term": "bass", "sense": _MUSIC + ["guitar", "notes", "low", "player", "drum", "drums"],
     "def": "In music, the bass is the lowest part of the sound, and also the instruments that play it, like the bass "
            "guitar and double bass. The bass line gives a song its groove and holds the harmony together."},
    {"term": "ukulele", "aka": ["uke"],
     "def": "The ukulele is a small four-string instrument from Hawaii, related to the guitar. It's cheap, light and "
            "easy to learn, with nylon strings that are kind to your fingers, so many people can strum simple songs "
            "within a week."},
    {"term": "banjo",
     "def": "The banjo is a string instrument with a round, drum-like body covered by a tight skin, giving it a bright, "
            "twangy sound. It's central to bluegrass, country and folk music."},
    {"term": "mandolin",
     "def": "The mandolin is a small, pear-shaped string instrument with eight strings in four pairs, played with a "
            "pick. Its bright, ringing sound is popular in bluegrass, folk and Italian music."},
    {"term": "harp",
     "def": "The harp is a tall string instrument with strings stretched across a triangular frame, plucked with the "
            "fingers. A concert harp has 47 strings and pedals that change their pitch."},
    {"term": "piano",
     "def": "The piano is a keyboard instrument with 88 black and white keys. Pressing a key makes a felt hammer strike "
            "a string inside, so it's both a string and a percussion instrument, and it can play melody and harmony "
            "at once."},
    {"term": "keyboard", "sense": _THEORY + ["electronic", "digital", "keys", "piano", "synth"],
     "def": "In music, a keyboard is an electronic instrument with piano-style keys that can sound like a piano or many "
            "other instruments. A digital piano or keyboard with 61 to 88 weighted keys is a good, affordable way to "
            "start."},
    {"term": "synthesizer", "aka": ["synth", "synths"],
     "def": "A synthesizer is an electronic instrument, usually played with a keyboard, that creates sounds by "
            "generating and shaping electrical signals. It can imitate real instruments or make completely new "
            "tones, and it's behind the sound of much pop, hip-hop, film and electronic music; the Moog and "
            "Yamaha DX7 are classics."},
    {"term": "organ", "sense": ["church", "pipe", "pipes", "music", "musical", "keyboard", "play", "hammond",
                                "instrument"],
     "def": "The organ is a keyboard instrument that makes sound by pushing air through pipes (a pipe organ) or "
            "electronically. Pipe organs can have thousands of pipes and are often found in churches and concert "
            "halls."},
    {"term": "accordion",
     "def": "The accordion is a box-shaped instrument you squeeze in and out to push air through metal reeds, pressing "
            "keys or buttons to choose the notes. It's at the heart of polka, tango and French café music."},
    {"term": "harmonica", "aka": ["mouth organ"],
     "def": "The harmonica is a small, pocket-sized instrument you play by blowing and drawing air through holes over "
            "metal reeds. It's a staple of blues, folk and rock."},
    {"term": "flute",
     "def": "The flute is a woodwind instrument held sideways that you play by blowing across a hole near one end, "
            "pressing keys to change the notes. Despite being metal, it's a woodwind, and it has a bright, airy "
            "sound."},
    {"term": "clarinet",
     "def": "The clarinet is a woodwind instrument with a single reed attached to its mouthpiece. It has a warm, "
            "smooth tone and a wide range, and it's used in orchestras, concert bands and jazz."},
    {"term": "saxophone", "aka": ["sax"],
     "def": "The saxophone is a curved metal instrument played with a single reed, so it counts as a woodwind even "
            "though it's made of brass. Adolphe Sax invented it in the 1840s, and it's iconic in jazz."},
    {"term": "oboe",
     "def": "The oboe is a woodwind instrument played with a double reed, with a clear, slightly nasal tone. The "
            "orchestra tunes to the oboe's A before every concert."},
    {"term": "recorder", "sense": ["music", "musical", "play", "playing", "school", "instrument", "flute", "notes",
                                   "learn", "recorders"],
     "def": "The recorder is a simple wooden or plastic woodwind instrument you blow into from the end, covering holes "
            "with your fingers to change the notes. It's often the first instrument kids learn at school."},
    {"term": "trumpet",
     "def": "The trumpet is the highest-pitched brass instrument. You buzz your lips into a cup-shaped mouthpiece and "
            "press three valves to change notes, and it's prominent in jazz, orchestras and marching bands."},
    {"term": "trombone",
     "def": "The trombone is a brass instrument that changes pitch with a long sliding tube instead of valves. It has a "
            "big, warm sound and plays in jazz bands, orchestras and brass bands."},
    {"term": "tuba",
     "def": "The tuba is the largest and lowest-pitched brass instrument, providing the deep bass in bands and "
            "orchestras."},
    {"term": "french horn", "aka": ["horn"],
     "sense": ["music", "brass", "orchestra", "instrument", "play", "playing", "band", "french"],
     "def": "The French horn is a brass instrument made of about 3.7 meters of coiled tubing ending in a wide bell, "
            "played with the hand inside the bell. It has a mellow, rich sound in orchestras and film scores."},
    {"term": "drum kit", "aka": ["drum set", "drums"],
     "def": "A drum kit is a set of drums and cymbals played by one drummer: usually a bass drum played with a pedal, "
            "a snare drum, toms, a hi-hat and crash and ride cymbals. It keeps the beat in rock, pop and jazz."},
    {"term": "drum", "sense": _MUSIC + ["beat", "rhythm", "percussion", "play", "playing", "instrument", "sticks"],
     "def": "A drum is a percussion instrument made of a skin or membrane stretched over a hollow frame, played by "
            "hitting it with sticks or hands. Drums are among the oldest instruments and keep the beat in most "
            "music."},
    {"term": "xylophone",
     "def": "A xylophone is a percussion instrument with wooden bars of different lengths arranged like piano keys and "
            "struck with mallets. Shorter bars make higher notes; a similar instrument with metal bars is a "
            "glockenspiel."},
    {"term": "percussion", "aka": ["percussion instruments", "percussion instrument"],
     "def": "Percussion instruments make sound when you hit, shake or scrape them, like drums, cymbals, tambourines, "
            "xylophones and maracas. They usually keep the rhythm of the music."},
    {"term": "woodwind", "aka": ["woodwinds", "woodwind instruments", "woodwind instrument"], "no_plural": True,
     "def": "Woodwind instruments make sound when you blow air across an edge or through a reed, like the flute, "
            "clarinet, oboe, bassoon and saxophone. You change notes by covering holes or pressing keys."},
    {"term": "brass instruments", "aka": ["brass instrument", "brass section"], "no_plural": True,
     "def": "Brass instruments are played by buzzing your lips into a cup-shaped mouthpiece, like the trumpet, "
            "trombone, French horn and tuba. Valves or a slide change the length of the tube to make different "
            "notes."},
    {"term": "string instruments", "aka": ["string instrument", "stringed instrument", "stringed instruments",
                                           "strings"], "no_plural": True,
     "def": "String instruments make sound from vibrating strings that are bowed, plucked or strummed, like the "
            "violin, viola, cello, double bass, guitar and harp. The string family is the largest section of an "
            "orchestra."},
    # theory and performance
    {"term": "tempo",
     "def": "Tempo is the speed of a piece of music, measured in beats per minute (BPM). A slow ballad might be around "
            "60 BPM and a dance track around 120 to 130 BPM; Italian terms like adagio (slow) and allegro (fast) "
            "describe it in sheet music."},
    {"term": "rhythm",
     "def": "Rhythm is the pattern of long and short sounds and silences in music, the part you tap your foot or clap "
            "along to. Drums and bass usually drive it, and it's what makes a song feel like a waltz, a march or "
            "a groove."},
    {"term": "beat", "sense": _THEORY + ["rhythm", "tempo", "drums", "dance", "clap", "tap", "bpm"],
     "def": "The beat is the steady pulse you feel in music and tap your foot to. Beats are grouped into measures; "
            "most pop songs have four beats per measure."},
    {"term": "melody",
     "def": "A melody is the main tune of a song, a sequence of notes that you'd hum or sing along to. In \"Happy "
            "Birthday,\" the melody is the tune everyone sings."},
    {"term": "harmony", "sense": _THEORY + ["melody", "voices", "singers", "choir", "notes"],
     "def": "Harmony is when different notes are played or sung at the same time to support the melody, like backup "
            "singers or the chords a guitarist strums under a tune."},
    {"term": "chord",
     "def": "A chord is three or more notes played together. The C major chord is C, E and G; major chords sound "
            "bright and minor chords sound sadder, and most pop songs use just a handful of chords."},
    {"term": "scale", "sense": _THEORY,
     "def": "In music, a scale is a set of notes in order of pitch, going up or down. The C major scale is C D E F G A "
            "B C, all the white keys on a piano, and practicing scales builds finger skill and an ear for keys."},
    {"term": "octave",
     "def": "An octave is the distance between one note and the next note with the same name, higher or lower, like "
            "from one C to the next C. The higher note vibrates exactly twice as fast."},
    {"term": "key", "sense": _THEORY + ["signature", "minor"],
     "def": "In music, the key is the main group of notes and chords a piece is built on, named after its home note. "
            "A song in C major centers on C and mostly uses the white keys of a piano."},
    {"term": "major and minor", "aka": ["major key", "minor key", "major and minor keys"],
     "def": "Major and minor are the two main kinds of key or chord in Western music. Major sounds bright and happy "
            "(like \"Happy Birthday\"), while minor sounds darker or sadder, because its third note is a half step "
            "lower."},
    {"term": "note", "sense": ["music", "musical", "pitch", "sheet", "piano", "scale", "play", "sing",
                               "staff"],
     "def": "In music, a note is a single sound with a particular pitch and length, and also the symbol that writes it "
            "on sheet music. Western music names notes with the letters A to G."},
    {"term": "sheet music", "aka": ["musical notation", "music notation"],
     "def": "Sheet music is music written down on paper with symbols: notes placed on a five-line staff show the pitch, "
            "their shapes show how long to hold them, and a clef at the start shows the range."},
    {"term": "treble clef", "aka": ["g clef"],
     "def": "The treble clef is the swirly symbol at the start of a staff that marks the higher notes, used for "
            "instruments like the violin, flute and the right hand on piano. Its curl circles the line for G."},
    {"term": "bass clef", "aka": ["f clef"],
     "def": "The bass clef is the symbol on a staff for lower notes, used for the cello, tuba, bass and the left hand "
            "on piano. Its two dots sit on either side of the line for F."},
    {"term": "metronome",
     "def": "A metronome is a device or app that clicks a steady beat at a chosen tempo, in beats per minute. "
            "Practicing with one helps musicians keep steady time."},
    {"term": "time signature",
     "def": "A time signature is the pair of numbers at the start of a piece that shows how many beats are in each "
            "measure and which note gets one beat. 4/4 has four quarter-note beats per bar; 3/4 is a waltz."},
    {"term": "lyrics",
     "def": "Lyrics are the words of a song. They're often arranged in verses, which tell the story, and a repeated "
            "chorus that carries the main message."},
    {"term": "chorus", "sense": ["song", "songs", "verse", "verses", "lyrics", "music", "sing", "repeat", "bridge"],
     "def": "The chorus is the repeated part of a song, usually the catchiest, with the same words and melody each "
            "time, between the verses."},
    {"term": "verse", "sense": ["song", "songs", "chorus", "lyrics", "music", "sing", "rap"],
     "def": "In a song, a verse is a section with new lyrics each time that tells the story, usually followed by the "
            "chorus."},
    {"term": "acoustic", "sense": ["music", "guitar", "song", "songs", "version", "band", "concert", "unplugged",
                                   "sound", "set"],
     "def": "In music, acoustic means played on instruments that make sound naturally, without electric amplification, "
            "like an acoustic guitar or piano. An acoustic version of a song is usually softer and stripped back."},
    {"term": "a cappella", "aka": ["acapella", "a capella"],
     "def": "A cappella means singing without any instruments, just voices. Groups like Pentatonix even recreate the "
            "drums and bass with their mouths."},
    {"term": "orchestra",
     "def": "An orchestra is a large group of musicians playing classical instruments together, led by a conductor. "
            "It has four sections, strings, woodwinds, brass and percussion, and a full symphony orchestra has about "
            "80 to 100 players."},
    {"term": "symphony",
     "def": "A symphony is a long piece of classical music for a full orchestra, usually in four movements. "
            "Beethoven's Fifth, with its famous da-da-da-DUM opening, is one of the best known."},
    {"term": "conductor", "sense": ["orchestra", "orchestras", "orchestral", "music", "musical", "choir", "choirs",
                                    "band", "bands", "baton", "symphony", "symphonies", "concert", "concerts",
                                    "musician", "musicians", "opera", "classical", "philharmonic", "ensemble"],
     "def": "A conductor leads an orchestra or choir, using a baton and gestures to set the tempo, cue players and "
            "shape the music's mood and volume."},
    {"term": "opera",
     "def": "Opera is a dramatic art form where a story is told entirely or mostly through singing, with an orchestra, "
            "costumes and sets. Famous operas include Mozart's The Magic Flute and Puccini's La Bohème."},
    {"term": "musical",
     "def": "A musical is a stage show or film that tells a story through songs, spoken dialogue and dance, like "
            "Hamilton, The Lion King or Wicked."},
    {"term": "choir", "aka": ["chorus group"],
     "def": "A choir is a group of singers who perform together, usually split into parts like soprano, alto, tenor "
            "and bass. Church, school and community choirs welcome beginners."},
    {"term": "karaoke",
     "def": "Karaoke is singing along to the instrumental track of a popular song while the lyrics show on a screen. "
            "It started in Japan in the 1970s and is now a party staple worldwide."},
    {"term": "dj", "aka": ["disc jockey", "deejay"],
     "def": "A DJ (disc jockey) plays and mixes recorded music for an audience, at clubs, parties, weddings or on the "
            "radio, blending tracks together and reading the crowd to keep people dancing."},
    {"term": "music producer", "aka": ["record producer"],
     "def": "A music producer oversees how a song or album is recorded, shaping its sound, arrangement and "
            "performances, and often writing beats and mixing tracks too."},
    {"term": "playlist",
     "def": "A playlist is a list of songs or videos grouped together to play in order or on shuffle, like a workout "
            "mix or a road-trip list on Spotify or YouTube."},
    # genres
    {"term": "music genre", "aka": ["music genres", "genre of music", "genres of music"], "no_plural": True,
     "def": "A music genre is a category of music with a shared style, like pop, rock, hip-hop, jazz, classical, "
            "country, R&B, electronic and reggae. Many songs blend several genres."},
    {"term": "jazz",
     "def": "Jazz is a music genre that started in New Orleans in the early 1900s, rooted in blues and ragtime. It's "
            "known for swing rhythms, rich chords and improvisation, with legends like Louis Armstrong, Duke "
            "Ellington and Miles Davis."},
    {"term": "blues",
     "def": "The blues is a genre that grew from African American work songs and spirituals in the American South in "
            "the late 1800s. It often uses a 12-bar pattern and expresses hardship and heartache, and it shaped "
            "jazz, rock and R&B. B.B. King, Muddy Waters and Robert Johnson are blues legends."},
    {"term": "rock music", "aka": ["rock and roll", "rock n roll", "rock"],
     "sense": _MUSIC,
     "def": "Rock is a genre built on electric guitar, bass and drums that grew out of 1950s rock and roll. It ranges "
            "from the Beatles and Led Zeppelin to punk, metal and indie, and it usually has a strong backbeat."},
    {"term": "pop music", "aka": ["pop"], "sense": _MUSIC,
     "def": "Pop music is popular, mainstream music made to appeal to a wide audience, with catchy melodies, memorable "
            "choruses and songs of around three minutes. Taylor Swift, Michael Jackson and Dua Lipa are pop stars."},
    {"term": "hip hop", "aka": ["hip-hop", "hiphop", "rap", "rap music"],
     "def": "Hip-hop is a music and culture that started in the Bronx, New York, in the 1970s. The music centers on "
            "rapping (rhythmic, rhyming lyrics) over beats, and the culture also includes DJing, breakdancing and "
            "graffiti. Kendrick Lamar, Drake, Jay-Z, Tupac and Cardi B are some of its biggest names."},
    {"term": "r&b", "aka": ["r and b", "rhythm and blues", "rnb"],
     "def": "R&B (rhythm and blues) is a genre that began in African American communities in the 1940s, mixing blues, "
            "gospel and jazz. Modern R&B features smooth vocals and grooves, from artists like Beyoncé, Usher and SZA."},
    {"term": "country music", "aka": ["country"], "sense": _MUSIC,
     "def": "Country music comes from the rural American South, with roots in folk and blues. It's known for "
            "storytelling lyrics, guitars, fiddles and steel guitar; Nashville is its capital, and Dolly Parton and "
            "Johnny Cash are legends."},
    {"term": "classical music",
     "def": "Classical music is the tradition of Western art music, usually played by orchestras, choirs and soloists, "
            "from composers like Bach, Mozart, Beethoven and Tchaikovsky. It includes symphonies, concertos, operas "
            "and chamber music."},
    {"term": "electronic music", "aka": ["edm", "electronic dance music"],
     "def": "Electronic music is made mainly with synthesizers, drum machines and computers. EDM (electronic dance "
            "music) covers dance styles like house, techno, trance and dubstep, played by DJs at clubs and festivals. "
            "Daft Punk, Calvin Harris and Avicii are some of its best-known artists."},
    {"term": "reggae",
     "def": "Reggae is a music genre from Jamaica in the late 1960s, with a relaxed offbeat rhythm and a heavy bass "
            "line. Bob Marley made it famous worldwide, and its lyrics often speak about love, peace and justice."},
    {"term": "k pop", "aka": ["kpop", "k-pop", "korean pop"],
     "def": "K-pop is popular music from South Korea, known for catchy songs, slick choreography and polished visuals. "
            "Groups like BTS, BLACKPINK and Stray Kids have huge global fan bases."},
    {"term": "folk music", "aka": ["folk"], "sense": _MUSIC,
     "def": "Folk music is traditional music passed down through generations in a community, often played on acoustic "
            "instruments and telling stories about everyday life. Modern folk singers include Bob Dylan and Joni "
            "Mitchell."},
    {"term": "heavy metal", "aka": ["metal music", "metal"], "sense": _MUSIC,
     "def": "Heavy metal is a loud, intense rock genre with distorted guitars, powerful drums and strong vocals, born "
            "in the late 1960s with bands like Black Sabbath. Metallica and Iron Maiden are famous metal bands."},
    {"term": "gospel music", "aka": ["gospel"], "sense": _MUSIC + ["church", "choir"],
     "def": "Gospel music is Christian music rooted in African American churches, known for powerful choir vocals, "
            "call-and-response singing and joyful energy. It shaped soul and R&B, and Mahalia Jackson and Kirk "
            "Franklin are gospel stars."},
    {"term": "soul music", "aka": ["soul"], "sense": _MUSIC,
     "def": "Soul music blends gospel and R&B, born in 1950s and 1960s America, with emotional vocals and grooves. "
            "Aretha Franklin, Ray Charles and Otis Redding are soul legends."},
    {"term": "lo fi", "aka": ["lofi", "lo-fi", "lo fi music"],
     "def": "Lo-fi is mellow, low-key music with a warm, slightly imperfect sound, like vinyl crackle and soft beats. "
            "\"Lo-fi beats to study to\" playlists are popular background music for work and homework."},
    # film, TV and games
    {"term": "documentary",
     "def": "A documentary is a nonfiction film or show about real people, events or the natural world, like Planet "
            "Earth or My Octopus Teacher."},
    {"term": "sitcom", "aka": ["situation comedy"],
     "def": "A sitcom (situation comedy) is a TV comedy series that follows the same characters in a regular setting, "
            "like a home or workplace, with episodes of around 20 to 30 minutes. Friends, The Office and Brooklyn "
            "Nine-Nine are classics."},
    {"term": "reality tv", "aka": ["reality show", "reality television", "reality shows"],
     "def": "Reality TV is unscripted television that follows real people in real or set-up situations, like cooking "
            "competitions, dating shows and survival challenges. Survivor, The Great British Bake Off and Love Island "
            "are popular examples."},
    {"term": "binge watching", "aka": ["binge-watching", "binge watch", "bingeing"],
     "def": "Binge-watching is watching several episodes of a TV series in one sitting, made easy by streaming "
            "services that release whole seasons at once."},
    {"term": "anime",
     "def": "Anime is animation from Japan, known for its distinctive art style and huge range of stories, from action "
            "and fantasy to romance. Studio Ghibli films like Spirited Away and series like One Piece and Naruto are "
            "famous."},
    {"term": "manga",
     "def": "Manga are Japanese comics and graphic novels, read from right to left, covering every genre. Many popular "
            "anime, like Demon Slayer and One Piece, started as manga."},
    {"term": "graphic novel",
     "def": "A graphic novel is a book-length story told in comic-strip form, with panels of art and text. Maus and "
            "Persepolis are celebrated examples."},
    {"term": "video game",
     "def": "A video game is an interactive electronic game played on a console, computer or phone, where you control "
            "what happens on screen. Popular genres include action, adventure, puzzle, sports and role-playing."},
    {"term": "rpg", "aka": ["role playing game", "role-playing game"],
     "def": "An RPG (role-playing game) is a game where you play a character, make choices and grow stronger as the "
            "story unfolds, like The Legend of Zelda, Final Fantasy or the tabletop game Dungeons & Dragons."},
    {"term": "open world game", "aka": ["open world", "sandbox game"],
     "def": "An open-world game lets you roam freely around a big map and choose what to do, instead of following "
            "fixed levels. The Legend of Zelda: Breath of the Wild, Minecraft and Grand Theft Auto are examples."},
    {"term": "board game",
     "def": "A board game is a tabletop game played by moving pieces on a board, often with dice or cards, like chess, "
            "Monopoly, Scrabble, Catan and Ticket to Ride."},
    {"term": "escape room",
     "def": "An escape room is a game where a small group is locked in a themed room and has to find clues and solve "
            "puzzles to get out, usually within 60 minutes."},
    {"term": "cosplay",
     "def": "Cosplay (costume play) is dressing up as a character from a movie, anime, comic or game, often with "
            "homemade costumes, and showing it off at fan conventions."},
    {"term": "stand up comedy", "aka": ["stand-up comedy", "standup comedy"],
     "def": "Stand-up comedy is a performance where a comedian talks directly to a live audience, telling jokes and "
            "funny stories, usually alone with a microphone."},
    {"term": "improv", "aka": ["improv comedy", "improv theater", "improv theatre"],
     "def": "Improv is theater or comedy made up on the spot, with no script, often based on audience suggestions. "
            "Its golden rule is \"yes, and\": accept what your scene partner offers and build on it."},
    # hobbies and crafts
    {"term": "knitting",
     "def": "Knitting is making fabric by looping yarn with two needles, used for scarves, hats, sweaters and "
            "blankets. A beginner can learn the basic knit and purl stitches in an afternoon."},
    {"term": "crochet", "aka": ["crocheting"],
     "def": "Crochet is making fabric from yarn using a single hook to pull loops through other loops. It's great for "
            "blankets, amigurumi toys and granny squares, and it's quick to learn."},
    {"term": "embroidery",
     "def": "Embroidery is decorating fabric with designs stitched in thread using a needle, often stretched tight in a "
            "hoop. Simple stitches like backstitch and French knots are enough to start."},
    {"term": "scrapbooking",
     "def": "Scrapbooking is preserving photos and memories in a decorated album, with captions, stickers, paper and "
            "keepsakes like tickets."},
    {"term": "calligraphy pen", "aka": ["brush pen"],
     "def": "A calligraphy or brush pen has a flexible tip that makes thick lines when you press hard and thin ones "
            "when you press lightly, which is the secret to hand lettering."},
    {"term": "bullet journal", "aka": ["bullet journaling", "bujo"],
     "def": "A bullet journal is a do-it-yourself planner in a blank notebook, using quick bullet symbols for tasks, "
            "events and notes, plus your own monthly calendars and trackers."},
    {"term": "geocaching",
     "def": "Geocaching is a real-world treasure hunt where you use GPS coordinates on an app to find hidden "
            "containers (caches), sign the logbook and sometimes swap small trinkets. There are millions hidden "
            "around the world."},
    {"term": "birdwatching", "aka": ["bird watching", "birding"],
     "def": "Birdwatching, or birding, is observing wild birds in nature and identifying them by sight and sound. All "
            "you need is binoculars and a field guide or an app like Merlin."},
    {"term": "bonsai",
     "def": "Bonsai is the Japanese art of growing miniature trees in pots, shaping them by pruning and wiring to look "
            "like full-size old trees. Junipers and ficus are good beginner choices."},
    {"term": "pottery", "aka": ["ceramics"],
     "def": "Pottery is making objects like bowls, mugs and vases from clay, shaped by hand or on a spinning wheel and "
            "then fired in a kiln to harden."},
    {"term": "woodworking",
     "def": "Woodworking is making things from wood, like furniture, shelves, bowls and carvings, using hand tools or "
            "power tools."},
    {"term": "photography",
     "def": "Photography is creating images by capturing light with a camera. Learning the basics of composition, like "
            "the rule of thirds, and how light, shutter speed and aperture work makes the biggest difference."},
    {"term": "rule of thirds",
     "def": "The rule of thirds is a composition guideline: imagine a tic-tac-toe grid over your photo or drawing and "
            "place the subject along the lines or where they cross, rather than dead center, for a more balanced, "
            "interesting image."},
    {"term": "aperture",
     "def": "Aperture is the opening in a camera lens that lets light in, measured in f-stops. A wide aperture like "
            "f/1.8 lets in more light and blurs the background, while a narrow one like f/16 keeps more in focus."},
    {"term": "shutter speed",
     "def": "Shutter speed is how long a camera's shutter stays open, like 1/1000 of a second. Fast speeds freeze "
            "motion, and slow speeds blur it, which is how you get silky waterfalls."},
    {"term": "dslr", "aka": ["dslr camera"],
     "def": "A DSLR is a digital camera with interchangeable lenses that uses a mirror to show the scene through an "
            "optical viewfinder. Mirrorless cameras now do the same job in a smaller body."},
    {"term": "mirrorless camera", "aka": ["mirrorless"],
     "def": "A mirrorless camera takes interchangeable lenses like a DSLR but has no internal mirror, so it's smaller "
            "and lighter, with an electronic viewfinder or screen instead."},
    {"term": "astrophotography",
     "def": "Astrophotography is photographing the night sky, from the Milky Way and star trails to the Moon and "
            "planets. It needs a dark spot, a tripod and long exposures."},
    {"term": "stamp collecting", "aka": ["philately"],
     "def": "Stamp collecting, or philately, is collecting and studying postage stamps, often by country, theme or era. "
            "Rare stamps can be very valuable."},
    {"term": "jigsaw puzzle",
     "def": "A jigsaw puzzle is a picture cut into many interlocking pieces that you fit back together. Start with the "
            "edge pieces, then sort by color; 500 to 1,000 pieces is a typical adult puzzle."},
    {"term": "sudoku",
     "def": "Sudoku is a number puzzle on a 9 × 9 grid where you fill each row, column and 3 × 3 box with the digits 1 "
            "to 9, each exactly once."},
    {"term": "chess",
     "def": "Chess is a two-player strategy board game on an 8 × 8 board, where each side has 16 pieces: a king, a "
            "queen, two rooks, two bishops, two knights and eight pawns. The goal is checkmate, trapping the "
            "opponent's king."},
    {"term": "dungeons and dragons", "aka": ["dungeons & dragons", "d&d", "dnd", "d and d"],
     "def": "Dungeons & Dragons is a tabletop role-playing game where players create characters and go on adventures "
            "together, guided by a Dungeon Master who tells the story; dice rolls decide what happens."},
    {"term": "gardening",
     "def": "Gardening is growing plants, flowers, fruit, vegetables or herbs, in a yard, on a balcony or in pots. "
            "Easy starters include herbs like basil and mint, tomatoes and sunflowers."},
    {"term": "composting", "aka": ["compost"],
     "def": "Composting is turning food scraps and garden waste into rich, crumbly soil called compost. Mix \"greens\" "
            "(vegetable peels, coffee grounds, grass) with \"browns\" (dry leaves, cardboard), keep it damp and turn "
            "it every week or two; it's ready in about 2 to 6 months."},

    # awards, shows and screen terms
    {"term": "oscars", "aka": ["the oscars", "academy awards", "oscar", "academy award"],
     "def": "The Oscars, or Academy Awards, are the most famous film awards, given every year in Los Angeles since 1929 "
            "for achievements like Best Picture, Best Actor and Best Director."},
    {"term": "emmys", "aka": ["emmy", "emmy awards", "emmy award"],
     "def": "The Emmys are the top American awards for television, honoring the best shows, actors and production work "
            "each year."},
    {"term": "grammys", "aka": ["grammy", "grammy awards", "grammy award"],
     "def": "The Grammys are the biggest awards in the music industry, given each year by the Recording Academy for "
            "categories like Album of the Year, Record of the Year and Best New Artist."},
    {"term": "broadway",
     "def": "Broadway is the theater district in Midtown Manhattan, New York, with 41 large professional theaters "
            "staging famous musicals and plays like Hamilton, Wicked and The Lion King. London's equivalent is the "
            "West End."},
    {"term": "west end",
     "def": "The West End is London's main theater district, home to long-running musicals and plays like Les "
            "Misérables and The Phantom of the Opera."},
    {"term": "film festival",
     "def": "A film festival is an event where new movies are screened, often before release, with premieres, awards "
            "and talks. Cannes, Venice, Toronto and Sundance are among the most famous."},
    {"term": "blockbuster",
     "def": "A blockbuster is a big-budget movie that's hugely popular and earns a fortune at the box office, like "
            "Avatar or the Avengers films, often released in summer."},
    {"term": "box office",
     "def": "The box office is the ticket sales a movie or show earns, and the booth where tickets are sold. Box "
            "office numbers are how films are ranked by commercial success."},
    {"term": "sequel", "aka": ["prequel"],
     "def": "A sequel is a movie, book or show that continues the story of an earlier one, like Toy Story 2. A prequel "
            "tells what happened before the original story."},
    {"term": "spin off", "aka": ["spin-off", "spinoff"],
     "def": "A spin-off is a new show or movie built around characters or a world from an existing one, like Better "
            "Call Saul from Breaking Bad."},
    {"term": "reboot", "aka": ["remake"],
     "sense": ["movie", "movies", "film", "films", "show", "series", "tv", "franchise", "original", "version"],
     "def": "A reboot or remake is a new version of an existing film, show or series that starts the story fresh, often "
            "with a new cast, like the many Spider-Man reboots."},
    {"term": "cameo", "sense": ["movie", "movies", "film", "show", "actor", "actress", "appearance", "celebrity",
                                "tv", "marvel", "role"],
     "def": "A cameo is a brief appearance by a well-known person in a film or show, often as themselves, like Stan "
            "Lee's quick appearances in Marvel movies."},
    {"term": "miniseries", "aka": ["mini series", "limited series"],
     "def": "A miniseries (or limited series) is a TV show that tells one complete story over a set number of episodes, "
            "usually 3 to 10, with no further seasons planned."},
    {"term": "mockumentary",
     "def": "A mockumentary is a comedy filmed like a documentary, with fake interviews and handheld cameras, like The "
            "Office, Parks and Recreation and This Is Spinal Tap."},
    {"term": "true crime",
     "def": "True crime is a genre of books, podcasts, documentaries and shows about real crimes, investigations and "
            "trials, like the podcast Serial or the series Making a Murderer."},
    {"term": "rom com", "aka": ["romcom", "rom-com", "romantic comedy"],
     "def": "A rom-com (romantic comedy) is a light, funny movie or show about two people falling in love, usually with "
            "a happy ending, like When Harry Met Sally or Crazy Rich Asians."},
    {"term": "thriller", "aka": ["thrillers", "thriller movie"],
     "def": "A thriller is a suspenseful story, in a book or film, built on tension, danger and twists, often involving "
            "crime, spies or a race against time."},
    {"term": "science fiction", "aka": ["sci fi", "sci-fi", "scifi"],
     "def": "Science fiction (sci-fi) is a genre of stories about imagined science and technology, space travel, time "
            "travel, robots or the future, like Star Wars, Dune and The Martian."},
    {"term": "fantasy", "sense": ["book", "books", "genre", "novel", "novels", "movie", "movies", "story", "stories",
                                  "magic", "dragons", "read", "reading", "fiction", "series"],
     "def": "Fantasy is a genre of stories set in imaginary worlds with magic, mythical creatures and quests, like The "
            "Lord of the Rings, Harry Potter and A Song of Ice and Fire."},
    {"term": "horror", "sense": ["movie", "movies", "film", "films", "genre", "book", "books", "scary", "watch",
                                 "story", "stories"],
     "def": "Horror is a genre of films and books made to frighten and unsettle, with monsters, ghosts, killers or "
            "creeping dread, like The Shining or Get Out."},
    {"term": "superhero movie", "aka": ["superhero movies", "superhero film", "superhero films"], "no_plural": True,
     "def": "A superhero movie follows characters with extraordinary powers or skills who fight villains, often based "
            "on Marvel or DC comics, like Black Panther, Spider-Man and The Dark Knight."},
    {"term": "marvel cinematic universe", "aka": ["mcu"],
     "def": "The Marvel Cinematic Universe (MCU) is a connected series of superhero movies and shows from Marvel "
            "Studios, starting with Iron Man in 2008, including the Avengers films, with characters crossing over "
            "between stories."},
    {"term": "audiobook", "aka": ["audiobooks", "audio book"],
     "def": "An audiobook is a recording of a book read aloud, often by a professional narrator or the author. Apps "
            "like Audible, Libby (free with a library card) and Spotify let you listen while commuting or exercising."},
    {"term": "comic con", "aka": ["comic-con", "comiccon"],
     "def": "Comic-Con is a big fan convention celebrating comics, movies, TV, games and pop culture, with panels, "
            "celebrity guests, merchandise and cosplay. San Diego Comic-Con is the most famous."},
    {"term": "fan fiction", "aka": ["fanfiction", "fanfic"],
     "def": "Fan fiction is stories written by fans using characters and worlds from existing books, movies, shows or "
            "games, often shared online on sites like Archive of Our Own."},
    {"term": "meme", "aka": ["memes", "internet meme"],
     "def": "A meme is an idea, joke or image that spreads quickly online, usually a picture or video with a caption "
            "that people remix and share, like the distracted boyfriend photo."},
    {"term": "going viral", "aka": ["viral", "went viral", "go viral"],
     "def": "Going viral means a post, video or meme spreads rapidly online as huge numbers of people share it, reaching "
            "millions of views in days."},
    {"term": "music festival", "aka": ["music festivals"],
     "def": "A music festival is an event, often over a weekend and outdoors, where many artists perform on several "
            "stages, like Coachella, Glastonbury and Lollapalooza."},
    {"term": "vinyl", "aka": ["vinyl record", "vinyl records", "record player", "turntable"],
     "sense": ["music", "record", "records", "album", "albums", "listen", "listening", "collect", "collecting",
               "player", "sound"],
     "def": "Vinyl records are discs with a spiral groove that a turntable's needle reads to play music. They've made a "
            "big comeback for their warm sound, large artwork and the ritual of playing a whole album."},
    {"term": "concerto",
     "def": "A concerto is a piece of classical music for a solo instrument, like piano or violin, accompanied by an "
            "orchestra, usually in three movements."},
    {"term": "duet",
     "def": "A duet is a piece of music performed by two singers or players, or the performance itself."},
    {"term": "open mic", "aka": ["open mic night", "open mike"],
     "def": "An open mic is an event, often at a bar or café, where anyone can sign up to perform music, comedy or "
            "poetry for a few minutes, a friendly way to try performing."},
    {"term": "cover song", "aka": ["cover"],
     "sense": ["song", "songs", "music", "band", "artist", "sing", "singing", "version", "original", "play"],
     "def": "A cover song is a new performance or recording of a song originally made by someone else, like Whitney "
            "Houston's version of Dolly Parton's I Will Always Love You."},
    {"term": "remix",
     "def": "A remix is a new version of a song made by rearranging or adding to the original recording, such as "
            "changing the beat or tempo, often for dance clubs."},
    {"term": "busking", "aka": ["busker", "street performer", "street performance"],
     "def": "Busking is performing music or other entertainment in public places, like streets and subway stations, "
            "for tips from passers-by."},
    {"term": "marching band",
     "def": "A marching band is a group of musicians who play while marching in formation, at parades, football games "
            "and competitions, with brass, woodwinds, drums and often a color guard."},
]
