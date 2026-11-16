"""Leisure pairs: film, TV, books and theater, music genres and instruments, music theory,
sports and rules, hobbies, clothing, fabrics, jewelry and beauty."""

PAIRS = [
    {"id": "film.movie_film",
     "sides": [["movie", "movies"], ["film", "films"]],
     "not": ["camera", "cameras", "photography", "photo", "photos", "plastic", "wrap", "cling"],
     "answer": "They mean the same thing. 'Movie' is more common in American English and everyday "
               "talk, while 'film' is more common in British English and tends to sound more "
               "artistic or formal, as in film festival or film studies. Some people keep 'film' for "
               "serious or arthouse work and 'movie' for popcorn entertainment."},
    {"id": "film.anime_cartoon",
     "sides": [["anime"], ["cartoon", "cartoons", "western animation", "animation"]],
     "answer": "Anime is animation from Japan, with a recognizable style of expressive eyes, detailed "
               "backgrounds and dramatic action, and it spans every genre and age group, including "
               "serious adult stories. 'Cartoons' usually means Western animation, like Disney, "
               "Pixar or The Simpsons, traditionally aimed more at kids and comedy. Both are "
               "animation; the difference is origin and style."},
    {"id": "books.manga_comics",
     "sides": [["manga"], ["comic", "comics", "comic book", "comic books"], ["graphic novel", "graphic novels"]],
     "answer": "Manga are Japanese comics, usually black and white, read right to left, published in "
               "long-running series and covering every genre from romance to horror. Western comics "
               "are often full color, read left to right, and dominated by Marvel and DC superheroes. "
               "A graphic novel is a longer, book-length comic telling a complete story."},
    {"id": "genre.scifi_fantasy",
     "sides": [["sci fi", "science fiction", "scifi"], ["fantasy"]],
     "not": ["football", "league", "draft"],
     "answer": "Science fiction imagines things that could be possible through science and "
               "technology, like space travel, time machines, robots or future societies, as in Dune "
               "or The Martian. Fantasy runs on magic and the impossible, like wizards, dragons and "
               "invented worlds, as in Harry Potter or The Lord of the Rings. Put simply: sci-fi "
               "explains, fantasy enchants."},
    {"id": "genre.horror_thriller_mystery",
     "sides": [["horror"], ["thriller", "thrillers"], ["mystery", "mysteries", "whodunit", "whodunnit"],
               ["suspense"]],
     "answer": "Horror aims to frighten and disturb, often with something monstrous or supernatural, "
               "like It or The Exorcist. A thriller aims for suspense and tension, usually a race "
               "against danger from a killer, spy or conspiracy, like Gone Girl. A mystery centers "
               "on solving a puzzle, typically a crime, with clues for the reader, like Sherlock "
               "Holmes or Agatha Christie."},
    {"id": "theater.musical_play_opera",
     "sides": [["musical", "musicals"], ["play", "plays", "straight play", "stage play"], ["opera", "operas"]],
     "not": ["instrument", "instruments", "guitar", "piano", "game", "games", "video", "sports", "playing"],
     "answer": "A play tells its story mainly through spoken dialogue, with little or no singing. A "
               "musical mixes spoken scenes with songs and often dance that move the story along, "
               "like Hamilton or Wicked. An opera is sung almost all the way through, usually to "
               "classical music with an orchestra and trained voices, like Carmen or La Bohème."},
    {"id": "theater.broadway_off_west_end",
     "sides": [["broadway"], ["off broadway", "off off broadway"], ["west end"]],
     "answer": "Broadway means the 41 large professional theaters, with 500 seats or more, mostly in "
               "Manhattan's Theater District. Off-Broadway theaters are smaller, 100 to 499 seats, "
               "with cheaper tickets and often more experimental shows, some of which later move to "
               "Broadway. London's West End is Britain's equivalent of Broadway."},
    {"id": "comedy.standup_improv",
     "sides": [["stand up", "standup", "stand up comedy"], ["improv", "improvisation", "improv comedy", "sketch"]],
     "also": [["comedy", "comedian", "comedians", "comic", "improv", "standup", "show", "class", "classes"]],
     "answer": "Stand-up is one comedian alone on stage performing material they've written and "
               "polished, often over months. Improv is unscripted comedy made up on the spot, "
               "usually by a team, building scenes from audience suggestions. Stand-up rewards "
               "writing and timing; improv rewards listening and saying 'yes, and'."},
    {"id": "comics.marvel_dc",
     "sides": [["marvel"], ["dc", "dc comics"]],
     "answer": "Both are the giants of American superhero comics. Marvel, home of Spider-Man, Iron Man "
               "and the X-Men, built its heroes as flawed, relatable people in real cities, and its "
               "connected film universe dominates the box office. DC, home of Superman, Batman and "
               "Wonder Woman, leans toward mythic, larger-than-life icons and darker storytelling."},
    {"id": "cinema.imax_regular_3d",
     "sides": [["imax"], ["regular", "standard", "normal", "regular screen", "standard screening"], ["3d"],
               ["dolby", "dolby cinema"]],
     "answer": "IMAX uses a much bigger, taller screen, brighter projection and a powerful sound "
               "system, so action and nature films feel more immersive, though tickets cost a few "
               "dollars more. A standard screening is cheaper and fine for dialogue-driven films. 3D "
               "adds depth through glasses and works in either format, though some people find it "
               "dims the picture."},
    {"id": "books.audio_ebook_print",
     "sides": [["audiobook", "audiobooks", "audio book", "audio books", "audible"],
               ["ebook", "ebooks", "e book", "e books", "kindle", "e reader"],
               ["print", "physical book", "physical books", "paper book", "paper books", "paperback",
                "paperbacks", "hardcover", "printed book", "real book", "real books"]],
     "answer": "Audiobooks let you 'read' while driving, exercising or doing chores, and a good "
               "narrator brings stories alive, though it's easier to drift off. E-books are light, "
               "cheap, adjustable in font size and carry a library in your pocket. Print books are "
               "easiest on the eyes, best for remembering details and flipping back, and many "
               "people simply love the feel."},
    {"id": "film.prequel_sequel",
     "sides": [["prequel", "prequels"], ["sequel", "sequels"]],
     "answer": "A sequel continues the story after the original, like Toy Story 2 following Toy "
               "Story. A prequel is made later but tells what happened before the original, like "
               "Star Wars episodes I to III showing how Darth Vader came to be."},
    {"id": "film.remake_reboot",
     "sides": [["remake", "remakes"], ["reboot", "reboots"]],
     "answer": "A remake retells the same story as an earlier film, often with new actors and "
               "updated effects, like the 2019 Lion King. A reboot restarts a whole franchise from "
               "scratch, throwing out the old timeline to build a new series, like the several "
               "Spider-Man film series with different actors. Remakes revisit one story; reboots "
               "reset a series."},
    {"id": "media.podcast_radio",
     "sides": [["podcast", "podcasts"], ["radio", "radio show", "radio shows"]],
     "answer": "Radio is broadcast live on a schedule, so you catch it as it airs, often with music, "
               "news, ads and call-ins. Podcasts are recorded episodes you stream or download "
               "whenever you like, usually on one topic or story, and you can pause, replay or "
               "binge them. Many radio shows now release their episodes as podcasts too."},
    {"id": "music.pop_rock",
     "sides": [["pop", "pop music"], ["rock", "rock music", "rock and roll", "rock n roll"]],
     "not": ["corn", "popcorn", "soda", "rocks", "geology"],
     "answer": "Pop is built for broad appeal: catchy hooks, polished production and verse-chorus "
               "songs about love and life, often centered on a singer and made with synths and "
               "beats, like Taylor Swift or Dua Lipa. Rock is driven by electric guitars, bass and "
               "live drums, with a rawer, louder sound and a band identity, like the Rolling Stones "
               "or Foo Fighters. Plenty of artists blend the two."},
    {"id": "music.rock_metal",
     "sides": [["rock", "rock music", "classic rock"], ["metal", "heavy metal", "metal music"]],
     "not": ["rocks", "metals", "minerals", "mineral", "geology", "element", "elements", "chemistry", "detector"],
     "answer": "Heavy metal grew out of rock in the late 1960s and turned everything up: heavily "
               "distorted guitars, fast or crushing riffs, powerful drumming and often darker "
               "themes, like Black Sabbath, Metallica or Iron Maiden. Rock is the broader family, "
               "from classic rock to indie and punk, usually less aggressive and more melodic, like "
               "the Beatles, Queen or Foo Fighters."},
    {"id": "music.jazz_blues",
     "sides": [["jazz"], ["blues"]],
     "answer": "Blues came first, from African American communities in the Deep South, with a simple, "
               "often 12-bar structure, expressive vocals and guitar, and songs about hardship and "
               "heartache, like B.B. King. Jazz grew out of blues and ragtime in New Orleans, with "
               "richer harmonies, swing rhythms and lots of improvisation, often led by horns and "
               "piano, like Louis Armstrong or Miles Davis."},
    {"id": "music.rnb_soul",
     "sides": [["r&b", "r b", "rnb", "rhythm and blues", "are b"], ["soul", "soul music"]],
     "answer": "Soul grew out of 1950s R&B and gospel, with raw, emotional vocals and church-style "
               "call and response, like Aretha Franklin or Otis Redding. Modern R&B is smoother and "
               "more produced, blending soul with hip-hop and pop beats, like Beyoncé, Usher or SZA. "
               "Older 'rhythm and blues' meant 1940s and 50s Black popular music that also fed into "
               "rock 'n' roll."},
    {"id": "music.hiphop_rap",
     "sides": [["hip hop", "hiphop"], ["rap", "rapping", "rap music"]],
     "answer": "Rap is the vocal technique: rhythmic, rhyming speech over a beat. Hip-hop is the whole "
               "culture it grew from in 1970s New York, including rapping (MCing), DJing, "
               "breakdancing and graffiti, and also the music genre built on beats and samples. So "
               "rap is part of hip-hop, and most hip-hop songs feature rap."},
    {"id": "music.country_folk",
     "sides": [["country", "country music"], ["folk", "folk music"], ["bluegrass"]],
     "also": [["music", "song", "songs", "genre", "genres", "singer", "singers", "band", "bands", "folk",
               "bluegrass", "listen", "guitar"]],
     "answer": "Folk music is rooted in traditional songs passed down in communities, usually "
               "acoustic and centered on storytelling and social themes, like Bob Dylan or Joni "
               "Mitchell. Country grew from Southern US folk, blues and gospel into a commercial "
               "genre with twangy vocals, steel guitar and fiddle, singing about home, love and "
               "heartbreak, like Dolly Parton. Bluegrass is fast, acoustic and banjo-led."},
    {"id": "music.edm_house_techno",
     "sides": [["edm", "electronic dance music"], ["house", "house music"], ["techno"], ["trance"], ["dubstep"]],
     "answer": "EDM is the umbrella term for electronic dance music, often meaning big-room festival "
               "styles with huge drops. House, born in 1980s Chicago, has a steady four-on-the-floor "
               "beat around 120 to 128 BPM with warm, soulful grooves and vocals. Techno, from "
               "Detroit, is usually a bit faster, darker and more mechanical, built for long, "
               "hypnotic sets. Trance is melodic and euphoric; dubstep is half-time and bass-heavy."},
    {"id": "music.classical_baroque_romantic",
     "sides": [["baroque"], ["classical period", "classical era"], ["romantic", "romantic period", "romantic era"]],
     "also": [["music", "composer", "composers", "period", "periods", "era", "eras", "baroque"]],
     "answer": "Baroque music (about 1600 to 1750) is ornate and busy, with interweaving melodies, like "
               "Bach and Vivaldi. The Classical period (about 1750 to 1820) is cleaner and more "
               "balanced, with clear melodies and forms like the symphony, like Mozart and Haydn. "
               "Romantic music (about 1820 to 1900) is bigger and more emotional, like Chopin and "
               "Tchaikovsky. People often call all of it 'classical'."},
    {"id": "guitar.acoustic_electric_classical",
     "sides": [["acoustic", "acoustic guitar", "acoustic guitars"], ["electric", "electric guitar", "electric guitars"],
               ["classical", "classical guitar", "nylon string", "nylon", "classical guitars"]],
     "also": [["guitar", "guitars"]],
     "answer": "An acoustic guitar has a hollow body that projects sound on its own, with steel strings "
               "that are tougher on beginners' fingers. An electric guitar has a solid body and needs "
               "an amp, but its lighter strings and lower action make chords easier to press, and it "
               "suits rock and blues. Classical guitars use soft nylon strings, the gentlest on "
               "fingertips, for classical and folk."},
    {"id": "guitar.bass_guitar",
     "sides": [["bass", "bass guitar", "bass guitars"],
               ["guitar", "guitars", "regular guitar", "electric guitar", "lead guitar", "six string"]],
     "not": ["fish", "fishing", "clef", "treble", "speaker", "speakers", "subwoofer", "eq"],
     "answer": "A standard guitar has six strings and plays chords and melodies across a wide range. "
               "A bass guitar usually has four thicker strings tuned an octave lower, and mostly "
               "plays single notes that lock in with the drums to anchor the rhythm and harmony. "
               "Bass is often quicker to start playing in a band, though mastering either takes "
               "years."},
    {"id": "keys.piano_keyboard",
     "sides": [["piano", "pianos", "acoustic piano", "real piano", "upright piano", "grand piano"],
               ["keyboard", "keyboards", "digital piano", "digital pianos", "electric piano", "synthesizer",
                "synth", "electronic keyboard"]],
     "not": ["computer", "typing", "mechanical", "laptop", "membrane", "gaming", "type"],
     "answer": "An acoustic piano makes sound with hammers striking strings, giving the richest tone "
               "and touch, but it's big, expensive and needs tuning. A digital piano copies that "
               "with 88 weighted keys and sampled sound, plus volume control and headphones. A basic "
               "keyboard is cheaper and portable, with lighter, unweighted keys, often 61 of them, "
               "and many built-in sounds. Future pianists should get weighted keys."},
    {"id": "strings.violin_viola_cello",
     "sides": [["violin", "violins"], ["viola", "violas"], ["fiddle", "fiddles"], ["cello", "cellos"],
               ["double bass", "upright bass", "contrabass"]],
     "answer": "A violin and a fiddle are the same instrument; 'fiddle' just means folk, country or "
               "bluegrass playing. The viola is slightly bigger than the violin, tuned five notes "
               "lower, with a darker, mellower tone. The cello is much larger, played sitting down "
               "an octave below the viola, and the double bass is the biggest and deepest of all."},
    {"id": "winds.clarinet_saxophone",
     "sides": [["clarinet", "clarinets"], ["saxophone", "saxophones", "sax", "saxes"]],
     "answer": "Both use a single reed, but the clarinet is a straight wooden or plastic tube with a "
               "darker, smoother tone and a very wide range, central to orchestras and bands. The "
               "saxophone is a curved brass instrument (still a woodwind, thanks to the reed) with a "
               "bigger, brassier, more expressive sound, the star of jazz. Many players start on "
               "clarinet and switch easily."},
    {"id": "winds.flute_piccolo_recorder",
     "sides": [["flute", "flutes"], ["piccolo", "piccolos"], ["recorder", "recorders"]],
     "answer": "The flute is a metal side-blown instrument with a sweet, silvery tone and keys "
               "covering three octaves. The piccolo is a half-size flute that plays an octave higher, "
               "piercing over a whole orchestra. The recorder is blown from the end through a "
               "mouthpiece, with finger holes instead of keys, which makes it cheap and easy for "
               "beginners."},
    {"id": "brass.trumpet_trombone",
     "sides": [["trumpet", "trumpets"], ["trombone", "trombones"], ["cornet", "cornets"], ["tuba", "tubas"],
               ["french horn", "horn"]],
     "also": [["trumpet", "trumpets", "trombone", "trombones", "cornet", "tuba", "brass", "instrument",
               "instruments", "band"]],
     "answer": "The trumpet is the highest-pitched common brass instrument, changing notes with three "
               "valves, bright and bold. The trombone plays about an octave lower and changes notes "
               "with a sliding tube instead of valves, giving a warm sound and smooth glides. The "
               "cornet is a mellower, more compact trumpet, and the tuba is the biggest and deepest "
               "of the brass family."},
    {"id": "theory.major_minor",
     "sides": [["major", "major key", "major chord", "major scale", "major chords", "major keys"],
               ["minor", "minor key", "minor chord", "minor scale", "minor chords", "minor keys"]],
     "also": [["key", "keys", "chord", "chords", "scale", "scales", "music", "song", "songs", "sound", "sounds",
               "piano", "guitar", "note", "notes"]],
     "answer": "Major keys and chords usually sound bright, happy or triumphant, like 'Happy Birthday', "
               "while minor ones sound sadder, darker or more emotional, like many ballads and film "
               "scores. The difference is a single note: a minor chord lowers the middle note (the "
               "third) by a half step, so C major is C-E-G and C minor is C-E♭-G."},
    {"id": "theory.sharp_flat",
     "sides": [["sharp", "sharps"], ["flat", "flats"]],
     "also": [["note", "notes", "music", "key", "keys", "piano", "symbol", "symbols", "sheet music", "scale"]],
     "answer": "A sharp (♯) raises a note by a half step, the smallest step on a piano, and a flat (♭) "
               "lowers it by a half step. So the black key between C and D can be called C♯ or D♭: "
               "the same pitch with two names, depending on the key you're playing in."},
    {"id": "theory.tempo_rhythm_beat",
     "sides": [["tempo", "tempos"], ["rhythm", "rhythms"], ["beat", "beats"], ["meter", "time signature"]],
     "also": [["music", "song", "songs", "musical", "tempo", "rhythm", "drum", "drums", "dance", "band", "bpm"]],
     "answer": "The beat is the steady pulse you tap your foot to. Tempo is how fast that beat goes, "
               "in beats per minute: around 60 BPM is slow, 120 is upbeat. Rhythm is the pattern of "
               "long and short notes and silences played over the beat. Two songs can share a tempo "
               "but have completely different rhythms."},
    {"id": "theory.melody_harmony",
     "sides": [["melody", "melodies"], ["harmony", "harmonies"]],
     "answer": "Melody is the tune: one line of notes in a row that you can hum or sing, usually the "
               "part you remember. Harmony is other notes played or sung at the same time to "
               "support it, like the chords on a guitar or backing singers. A solo singer gives you "
               "melody; add a choir singing chords underneath and you get harmony."},
    {"id": "theory.treble_bass_clef",
     "sides": [["treble", "treble clef"], ["bass", "bass clef"], ["alto clef"]],
     "also": [["clef", "clefs", "staff", "notes", "sheet music", "music"]],
     "answer": "The treble clef is used for higher notes, like the right hand on piano, violin, flute "
               "and most singers; its curl circles the G line. The bass clef is for lower notes, "
               "like the left hand on piano, cello, bass guitar and tuba; its two dots sit around "
               "the F line. Treble lines read E-G-B-D-F from the bottom; bass lines read G-B-D-F-A."},
    {"id": "voice.voice_types",
     "sides": [["soprano", "sopranos"], ["alto", "altos", "mezzo", "mezzo soprano"], ["tenor", "tenors"],
               ["baritone", "baritones"], ["bass", "basses"]],
     "also": [["voice", "voices", "singer", "singers", "singing", "choir", "sing", "vocal", "vocals", "range",
               "soprano", "tenor", "alto", "baritone"]],
     "answer": "They're voice types from highest to lowest. Soprano is the highest, usually women and "
               "children; alto (and mezzo-soprano) is the lower female range; tenor is the higher "
               "male voice; baritone sits in the middle; and bass is the lowest male voice. Choirs "
               "often sing in four parts, SATB, each covering a different range."},
    {"id": "music.vinyl_cd_streaming",
     "sides": [["vinyl", "vinyl records", "records", "record player", "turntable", "lp", "lps"],
               ["cd", "cds", "compact disc", "compact discs"], ["streaming", "spotify", "apple music", "stream"]],
     "also": [["music", "album", "albums", "song", "songs", "listen", "listening", "sound", "audio",
               "vinyl", "cd", "cds"]],
     "answer": "Streaming gives you almost every song ever for a monthly fee, perfect for discovery. "
               "CDs give full lossless quality and you own them outright. Vinyl's appeal is its warm "
               "sound, big artwork and the ritual of playing a record, though it isn't technically "
               "higher fidelity than a CD. Many fans stream day to day and buy vinyl of albums they "
               "love."},
    {"id": "music.mp3_flac",
     "sides": [["mp3", "mp3s", "aac", "lossy"], ["flac", "lossless", "wav", "alac", "hi res", "hi fi"]],
     "answer": "MP3 and AAC are 'lossy' formats: they throw away sound detail most ears won't notice, "
               "so files are around a tenth of the size. FLAC and other lossless formats keep every "
               "bit of the original recording, so they sound identical to the CD but take much more "
               "space. With good headphones you may hear a slight difference; on earbuds or a phone "
               "speaker, hardly any."},
    {"id": "music.album_ep_single",
     "sides": [["album", "albums", "lp", "lps"], ["ep", "eps", "extended play"], ["single", "singles"],
               ["mixtape", "mixtapes"]],
     "also": [["album", "albums", "ep", "eps", "song", "songs", "release", "releases", "music", "band",
               "artist", "artists", "track", "tracks", "record"]],
     "answer": "A single is one song, sometimes with a B-side or remix. An EP (extended play) is a "
               "short collection, usually 3 to 6 songs and under about 30 minutes. An album (LP) is a "
               "full-length release, usually 8 or more songs and over 30 minutes. Artists often drop "
               "singles first to build buzz for an album."},
    {"id": "music.band_orchestra",
     "sides": [["band", "bands", "concert band", "marching band", "school band"],
               ["orchestra", "orchestras", "symphony orchestra"]],
     "answer": "An orchestra is built around a big string section, violins, violas, cellos and "
               "basses, plus woodwinds, brass and percussion, and usually plays classical music. A "
               "concert or marching band has no strings; it's woodwinds, brass and percussion. Rock "
               "and pop bands are smaller groups, typically guitars, bass, drums and vocals."},
    {"id": "music.symphony_philharmonic",
     "sides": [["symphony", "symphony orchestra"], ["philharmonic", "philharmonic orchestra", "philharmonia"]],
     "answer": "There's no real musical difference: both are full-size orchestras playing the same "
               "kind of repertoire. The names are just tradition, often used to tell apart two "
               "orchestras in one city, like the London Symphony Orchestra and the London "
               "Philharmonic. 'Symphony' is also the name of a long orchestral piece, usually in "
               "four movements."},
    {"id": "music.concerto_symphony_sonata",
     "sides": [["concerto", "concertos"], ["symphony", "symphonies"], ["sonata", "sonatas"]],
     "answer": "A symphony is a large piece for the full orchestra, usually in four movements, with no "
               "single star. A concerto features a soloist, like a pianist or violinist, playing "
               "with and against the orchestra, usually in three movements. A sonata is a piece for "
               "one instrument or a small group, often solo piano or violin with piano."},
    {"id": "music.choir_chorus",
     "sides": [["choir", "choirs"], ["chorus", "choruses"]],
     "not": ["verse", "verses", "song", "songs", "bridge", "lyrics"],
     "answer": "In everyday use they're nearly the same: a group of people singing together. 'Choir' "
               "often suggests a church or school group singing sacred or classical music, while "
               "'chorus' is used for large groups in opera, musicals or community ensembles. (A "
               "chorus is also the repeated section of a song.)"},
    {"id": "song.verse_chorus",
     "sides": [["verse", "verses"], ["chorus", "choruses", "refrain", "hook"], ["bridge"]],
     "also": [["song", "songs", "lyrics", "music", "songwriting", "write", "writing"]],
     "answer": "Verses tell the story of a song, with new lyrics each time over the same melody. The "
               "chorus is the catchy part that repeats with the same words, carrying the main "
               "message and usually the title. A bridge appears once, often after the second "
               "chorus, with a different melody to add contrast before the final chorus."},
    {"id": "music.dj_producer",
     "sides": [["dj", "djs", "disc jockey", "djing"], ["producer", "producers", "music producer", "producing"]],
     "answer": "A DJ plays and mixes existing tracks live, reading the crowd and blending songs at "
               "clubs, parties or on the radio. A producer creates the music itself in a studio: "
               "writing beats, arranging, recording and mixing tracks. Many electronic artists do "
               "both, producing their own songs and playing them in DJ sets."},
    {"id": "soccer.442_433",
     "sides": [["4 4 2", "442"], ["4 3 3", "433"], ["3 5 2", "352"], ["4 2 3 1", "4231"]],
     "answer": "A 4-4-2 uses two strikers and a flat four-man midfield, so it's simple, compact and "
               "balanced, good for direct play and defending in two solid banks of four. A 4-3-3 uses one "
               "central striker flanked by two wingers, with three central midfielders behind them, "
               "so it controls possession, presses high and stretches the pitch, but needs fit, "
               "technical midfielders and quick wide players."},
    {"id": "sport.soccer_football",
     "sides": [["soccer"], ["football", "american football"]],
     "answer": "Most of the world calls the game played with a round ball and mostly feet 'football', "
               "while Americans, Canadians and Australians call it soccer. American football is a "
               "different sport, played with an oval ball that's mostly carried and thrown, with "
               "helmets, pads and downs. Soccer is the world's most popular sport; American football "
               "is the most watched in the US."},
    {"id": "sport.rugby_american_football",
     "sides": [["rugby"], ["american football", "football", "nfl"]],
     "answer": "In rugby, play flows almost continuously, the ball can only be passed backward or "
               "sideways, and players wear little padding and no helmets. In American football, "
               "play stops after every down, forward passes are central, and players wear helmets "
               "and heavy pads, with separate offense and defense squads. Rugby rewards endurance; "
               "American football relies on set plays and specialists."},
    {"id": "sport.rugby_union_league",
     "sides": [["union", "rugby union"], ["league", "rugby league"]],
     "also": [["rugby"]],
     "answer": "Rugby union has 15 players a side, contested rucks, mauls and lineouts, and long "
               "phases of play. Rugby league has 13 players, no lineouts and fewer contests for the "
               "ball, and each team gets six tackles before handing over possession, so it's faster "
               "and more open. Union is played worldwide; league is strongest in northern England, "
               "Australia and the Pacific."},
    {"id": "sport.baseball_softball",
     "sides": [["baseball"], ["softball"], ["cricket"]],
     "answer": "Softball uses a bigger ball, about 12 inches around against 9 for baseball, a smaller "
               "field, and pitches thrown underhand, while baseball pitchers throw overhand. Softball "
               "games usually last seven innings instead of nine. Cricket is a cousin with a flat "
               "bat, a bowler instead of a pitcher, and matches lasting from three hours to five "
               "days."},
    {"id": "sport.racket_sports",
     "sides": [["tennis", "lawn tennis"], ["badminton"], ["squash"], ["pickleball"], ["padel"],
               ["table tennis", "ping pong"]],
     "answer": "Tennis uses strung rackets and a bouncing felt ball on a big court. Badminton uses "
               "light rackets and a feathered shuttlecock that must not touch the ground, so it's all "
               "speed and reflexes. Squash is indoors, hitting a small rubber ball off walls. "
               "Pickleball uses solid paddles and a plastic ball on a small court, so it's the "
               "easiest for beginners. Padel is doubles tennis inside glass walls."},
    {"id": "sport.table_tennis_ping_pong",
     "sides": [["table tennis"], ["ping pong", "pingpong"]],
     "answer": "They're the same sport. 'Ping-pong' began as a trademarked brand name in the early "
               "1900s, while 'table tennis' is the official name used in competition, including the "
               "Olympics. Some people say ping-pong for casual basement games and table tennis for "
               "the fast, serious version."},
    {"id": "golf.clubs",
     "sides": [["driver", "drivers", "wood", "woods", "fairway wood", "fairway woods"], ["iron", "irons"],
               ["hybrid", "hybrids"], ["wedge", "wedges"], ["putter", "putters"]],
     "also": [["golf", "club", "clubs"]],
     "answer": "Woods, including the driver, have big rounded heads and long shafts for maximum "
               "distance, mostly off the tee. Irons have flatter, angled faces for accurate approach "
               "shots, and lower numbers hit farther. Hybrids mix the two and are easier to hit than "
               "long irons. Wedges are high-lofted irons for short, high shots and bunkers, and the "
               "putter rolls the ball on the green."},
    {"id": "sport.zone_man_defense",
     "sides": [["zone", "zone defense", "zone defence"], ["man to man", "man marking", "man defense", "man to man defense"]],
     "also": [["defense", "defence", "defending", "basketball", "soccer", "football", "coach", "team"]],
     "answer": "In man-to-man defense each player guards one opponent wherever they go, which brings "
               "pressure but is tiring and exposes mismatches. In a zone defense each player covers "
               "an area, which protects the paint, hides weaker defenders and saves energy, but "
               "leaves gaps for good outside shooters. Many teams switch between them during a "
               "game."},
    {"id": "running.race_distances",
     "sides": [["marathon", "marathons", "full marathon"], ["half marathon", "half marathons", "half"],
               ["5k", "5 k", "5km"], ["10k", "10 k", "10km"], ["ultra", "ultramarathon", "ultra marathon"]],
     "also": [["marathon", "marathons", "race", "races", "run", "running", "5k", "10k", "training"]],
     "answer": "A 5K is 5 km (3.1 miles), a great first race. A 10K is 6.2 miles. A half marathon is "
               "21.1 km (13.1 miles), and a full marathon is 42.2 km (26.2 miles). Beginners usually "
               "train about 8 weeks for a 5K, 12 for a half and 16 to 20 for a marathon. Anything "
               "longer than a marathon is an ultra."},
    {"id": "cycling.bike_types",
     "sides": [["road bike", "road bikes", "road"], ["mountain bike", "mountain bikes", "mtb", "mountain"],
               ["hybrid", "hybrid bike", "hybrid bikes"], ["gravel bike", "gravel bikes", "gravel"],
               ["cruiser", "beach cruiser"]],
     "also": [["bike", "bikes", "bicycle", "bicycles", "cycling", "mtb"]],
     "answer": "Road bikes are light, with skinny tires and drop handlebars, built for speed on "
               "pavement. Mountain bikes have wide knobby tires, suspension and flat bars for rough "
               "trails, but feel slow on roads. Hybrids sit in between, with an upright position and "
               "medium tires, ideal for commuting and casual rides. Gravel bikes are road-style "
               "bikes with wider tires for mixed surfaces."},
    {"id": "swim.strokes",
     "sides": [["freestyle", "front crawl", "crawl"], ["breaststroke", "breast stroke"],
               ["backstroke", "back stroke"], ["butterfly", "butterfly stroke"]],
     "not": ["moth", "moths", "caterpillar", "insect", "insects"],
     "answer": "Freestyle (front crawl) is the fastest, most efficient stroke, with alternating arm "
               "pulls and a flutter kick, breathing to the side. Breaststroke is the slowest: a "
               "sweeping arm pull and frog kick with your head up to breathe, so it's relaxed and "
               "popular with beginners. Backstroke is crawl on your back. Butterfly is the hardest, "
               "both arms together with a dolphin kick."},
    {"id": "winter.ski_snowboard",
     "sides": [["skiing", "ski", "skis", "skier"], ["snowboarding", "snowboard", "snowboards", "snowboarder"]],
     "answer": "Skiing uses two separate skis and poles, facing downhill, so most beginners find the "
               "first few days easier and getting on lifts and across flats simpler. Snowboarding "
               "straps both feet to one board, standing sideways, so the start brings more falls, "
               "but many people progress faster once it clicks. Skiing is easier on wrists; "
               "snowboarding is easier on knees."},
    {"id": "martial.karate_taekwondo_judo",
     "sides": [["karate"], ["taekwondo", "tae kwon do"], ["judo"], ["jiu jitsu", "bjj", "brazilian jiu jitsu",
                                                                     "jujitsu", "jujutsu"]],
     "answer": "Karate, from Japan, balances strong punches, kicks and blocks. Taekwondo, from Korea, "
               "is famous for high, fast, spinning kicks and is an Olympic sport. Judo, also "
               "Japanese, is about throws and pins rather than strikes. Brazilian jiu-jitsu focuses "
               "on ground fighting, chokes and joint locks, letting smaller people beat bigger ones "
               "with leverage."},
    {"id": "martial.boxing_kickboxing_mma",
     "sides": [["boxing", "boxer"], ["kickboxing", "kick boxing", "muay thai"], ["mma", "mixed martial arts", "ufc"]],
     "answer": "Boxing uses only punches above the waist, so it hones footwork, head movement and hand "
               "speed. Kickboxing adds kicks and sometimes knees, and Muay Thai also allows elbows "
               "and clinching. MMA (mixed martial arts) combines striking with wrestling, takedowns "
               "and ground fighting like jiu-jitsu, the most complete but also the most complex to "
               "learn."},
    {"id": "motorsport.f1_nascar_indycar",
     "sides": [["f1", "formula 1", "formula one"], ["nascar"], ["indycar", "indy car", "indy"]],
     "answer": "Formula 1 is a global series of high-tech, open-wheel cars racing mostly on twisting "
               "road and street circuits in about 24 countries, where engineering matters as much as "
               "driving. NASCAR is American stock-car racing with heavier, closed-body cars, mostly "
               "on ovals, with close pack racing and lots of bumping. IndyCar is America's "
               "open-wheel series, mixing ovals and road courses, including the Indy 500."},
    {"id": "soccer.yellow_red_card",
     "sides": [["yellow card", "yellow cards", "yellow"], ["red card", "red cards", "red"]],
     "also": [["card", "cards", "soccer", "football", "referee", "ref"]],
     "answer": "A yellow card is a caution for things like a reckless foul, time-wasting or arguing "
               "with the referee, and the player stays on. A red card sends the player off at once, "
               "so their team plays a player short for the rest of the match; two yellows in one "
               "game also make a red. A red usually brings a ban from the next game or more."},
    {"id": "soccer.penalty_free_kick",
     "sides": [["penalty", "penalty kick", "penalties", "penalty kicks", "pk"],
               ["free kick", "free kicks", "direct free kick", "indirect free kick"]],
     "answer": "A free kick is awarded for a foul anywhere on the pitch; defenders must stand at least "
               "9.15 m (10 yards) away, and it can be direct (shoot straight at goal) or indirect "
               "(needs a second touch). A penalty is given when a defender commits a direct-kick "
               "foul inside their own penalty area: a one-on-one shot from 12 yards with only the "
               "goalkeeper to beat."},
    {"id": "cricket.formats",
     "sides": [["test", "test cricket", "test match", "tests"], ["odi", "odis", "one day", "one day international",
                                                                   "50 over"], ["t20", "t20s", "twenty20", "20 over"]],
     "also": [["cricket", "match", "matches", "format", "formats", "odi", "t20"]],
     "answer": "Test cricket is the original long form: up to five days, two innings per side and no "
               "over limit, rewarding patience and endurance. One-day internationals (ODIs) give each "
               "side one innings of 50 overs, finishing in a day. T20 is the shortest, 20 overs a "
               "side in about three hours, built for big hitting and fast entertainment, as in the "
               "IPL."},
    {"id": "hockey.ice_field",
     "sides": [["ice hockey", "ice"], ["field hockey", "field"]],
     "also": [["hockey"]],
     "answer": "Ice hockey is played on ice with skates, a flat rubber puck and sticks with a curved "
               "blade, and body checking is allowed in men's pro leagues. Field hockey is played on "
               "grass or turf with a hard ball and sticks with a flat face, which is the only side "
               "you may use, and contact is limited. In most of the world 'hockey' means field "
               "hockey; in North America, ice hockey."},
    {"id": "volleyball.indoor_beach",
     "sides": [["indoor volleyball", "indoor", "volleyball"], ["beach volleyball", "beach", "sand volleyball"]],
     "also": [["volleyball"]],
     "answer": "Indoor volleyball has six players a side on a hard court, with set positions, "
               "rotations and specialists like the libero. Beach volleyball has two players a side "
               "on sand and a slightly smaller court, so each player does everything, and the ball is "
               "a bit larger and softer. Sand slows movement, so rallies are more about placement "
               "than power."},
    {"id": "sport.professional_amateur",
     "sides": [["professional", "pro", "pros", "professionals"], ["amateur", "amateurs"]],
     "also": [["athlete", "athletes", "sport", "sports", "player", "players", "golf", "boxing", "tennis",
               "football", "soccer", "league", "level", "boxer", "golfer", "photographer", "photography"]],
     "answer": "Professionals are paid to compete or perform and usually train full time, while "
               "amateurs take part for the love of it and earn no wages from the sport, fitting "
               "training around work or school. The line once mattered hugely: the Olympics were "
               "officially amateur-only until the 1980s, which is why NBA stars first played there "
               "in 1992."},
    {"id": "art.acrylic_oil_watercolor",
     "sides": [["acrylic", "acrylics", "acrylic paint", "acrylic paints"],
               ["oil", "oils", "oil paint", "oil paints", "oil painting"],
               ["watercolor", "watercolors", "watercolour", "watercolours", "watercolor paint"],
               ["gouache"]],
     "also": [["paint", "paints", "painting", "paintings", "canvas", "art", "artist", "watercolor", "watercolour",
               "acrylics", "gouache"]],
     "not": ["wall", "walls", "house", "room", "ceiling", "trim", "cabinets", "nails", "nail"],
     "answer": "Acrylics dry in minutes, clean up with water and are cheap and forgiving, which makes "
               "them ideal for beginners. Oils dry slowly over days, so you can blend and rework them "
               "for rich, glowing results, but they need solvents and patience. Watercolors are "
               "transparent and flowing, great for loose, light paintings, but hard to correct once "
               "dry. Gouache is an opaque, matte watercolor."},
    {"id": "craft.knitting_crochet",
     "sides": [["knitting", "knit", "knits"], ["crochet", "crocheting", "crocheted"]],
     "answer": "Knitting uses two needles and keeps many live loops on the needle at once, making a "
               "smooth, stretchy, V-patterned fabric ideal for sweaters and socks. Crochet uses one "
               "hook and works a single loop at a time, making a thicker, more textured fabric; "
               "mistakes are easier to fix and it's great for toys, blankets and baskets. Many find "
               "crochet quicker to learn."},
    {"id": "outdoor.hiking_trekking_backpacking",
     "sides": [["hiking", "hike", "hikes"], ["trekking", "trek", "treks"], ["backpacking"]],
     "answer": "Hiking usually means walking trails for a day or less, from an easy loop to a summit "
               "climb. Trekking is a longer, multi-day journey on foot, often through remote or "
               "mountainous country, sometimes staying in lodges or villages, like Everest Base "
               "Camp. Backpacking means carrying everything you need, tent and food included, to "
               "camp along the way."},
    {"id": "outdoor.camping_glamping",
     "sides": [["camping", "camp"], ["glamping"]],
     "answer": "Camping means sleeping outdoors in a tent or under the stars, bringing your own gear "
               "and cooking on a stove or fire, which is cheap and close to nature. Glamping "
               "('glamorous camping') puts you in ready-made tents, yurts, cabins or treehouses with "
               "real beds and often electricity, bathrooms and meals, so you get the scenery "
               "without the setup."},
    {"id": "games.chess_checkers",
     "sides": [["chess"], ["checkers", "draughts"]],
     "answer": "Both are played on an 8 by 8 board, but checkers (draughts) has one kind of piece that "
               "moves diagonally and captures by jumping, with pieces crowned as kings when they "
               "reach the far side. Chess has six kinds of pieces, each moving differently, and you "
               "win by checkmating the king, so it has far more strategy and variety."},
    {"id": "dress.dress_codes",
     "sides": [["business casual"], ["business formal", "business professional", "formal", "business attire"],
               ["smart casual"], ["casual"]],
     "also": [["dress", "dressing", "attire", "outfit", "outfits", "wear", "wearing", "clothes", "dress code",
               "office", "work", "interview", "clothing"]],
     "answer": "Business formal means a dark suit and tie, or a suit or tailored dress, with dress "
               "shoes. Business casual drops the tie and often the jacket: chinos or dress trousers "
               "with a collared shirt, blouse, sweater or knee-length skirt, plus loafers or flats. "
               "Smart casual is a step more relaxed, like dark jeans with a blazer. Casual allows "
               "T-shirts, jeans and sneakers."},
    {"id": "dress.black_white_tie_cocktail",
     "sides": [["black tie"], ["white tie"], ["cocktail", "cocktail attire", "cocktail dress"]],
     "also": [["tie", "dress", "attire", "dress code", "event", "wedding", "party", "gala", "wear", "cocktail"]],
     "answer": "White tie is the most formal dress code: a black tailcoat, white bow tie and "
               "waistcoat, or a floor-length gown, rare outside state dinners and some galas. Black "
               "tie means a tuxedo with a black bow tie, or a long gown or elegant cocktail dress. "
               "Cocktail attire is a step down: a suit and tie, or a knee-length or midi dress."},
    {"id": "dress.tuxedo_suit",
     "sides": [["tuxedo", "tuxedos", "tux", "tuxes", "dinner jacket"], ["suit", "suits"]],
     "answer": "A tuxedo has satin or silk details on the lapels, buttons and a stripe down the "
               "trousers, and is worn with a bow tie and formal shirt for black-tie evenings. A suit "
               "uses the same fabric throughout with no satin trim and is worn with a regular tie "
               "for work, interviews, weddings and most occasions. If the invitation doesn't say "
               "black tie, a dark suit is right."},
    {"id": "dress.blazer_sport_coat_suit_jacket",
     "sides": [["blazer", "blazers"], ["sport coat", "sports coat", "sport jacket", "sports jacket"],
               ["suit jacket", "suit jackets"]],
     "answer": "A suit jacket is made to match its trousers in the same fabric and looks odd worn "
               "alone with jeans. A blazer is a solid-colored jacket, classically navy, often with "
               "metal buttons, meant for contrasting trousers. A sport coat is the most casual, "
               "usually in textured or patterned fabrics like tweed or check, great with chinos or "
               "jeans."},
    {"id": "clothes.hoodie_sweatshirt",
     "sides": [["hoodie", "hoodies"], ["sweatshirt", "sweatshirts", "crewneck", "crewnecks"], ["sweater", "sweaters",
                                                                                               "jumper", "jumpers"]],
     "answer": "A hoodie has a hood, and often a front pouch pocket or zip, while a sweatshirt is the "
               "same cozy cotton fleece top without a hood, usually with a crew neck. A sweater (a "
               "jumper in the UK) is knitted, from wool, cotton or acrylic, and looks dressier. "
               "Hoodies are the most casual of the three."},
    {"id": "clothes.jean_fits",
     "sides": [["skinny", "skinny jeans", "skinny fit"], ["slim", "slim fit", "slim jeans"],
               ["straight", "straight leg", "straight fit"], ["bootcut", "boot cut"], ["relaxed", "relaxed fit", "loose fit"],
               ["wide leg"]],
     "also": [["jeans", "fit", "fits", "pants", "trousers", "leg", "denim"]],
     "answer": "Skinny jeans hug the leg all the way to a narrow ankle. Slim fit is close-fitting with "
               "a little more room, tapering gently. Straight leg keeps the same width from knee to "
               "hem, a classic that suits most builds. Bootcut flares slightly below the knee to fit "
               "over boots, while relaxed and wide-leg fits are roomy through the thigh."},
    {"id": "clothes.chinos_khakis",
     "sides": [["chinos", "chino"], ["khakis", "khaki"]],
     "answer": "Today the terms mostly overlap. Chinos are lightweight cotton twill trousers, usually "
               "slimmer with a cleaner, dressier finish and in many colors. Khakis originally meant "
               "chinos in a tan color, and the name still suggests a looser, more casual cut. Either "
               "works for business casual."},
    {"id": "clothes.leggings_yoga_pants",
     "sides": [["leggings"], ["yoga pants", "yoga trousers"], ["joggers", "sweatpants"]],
     "answer": "Leggings are thin, tight and stretchy all the way down, often in cotton blends, for "
               "casual wear or under dresses. Yoga pants are made of thicker, moisture-wicking "
               "performance fabric with a supportive waistband, designed for exercise, sometimes "
               "flared at the bottom. Joggers and sweatpants are looser, with cuffed or elastic "
               "ankles."},
    {"id": "shoes.oxford_derby",
     "sides": [["oxford", "oxfords"], ["derby", "derbies", "derby shoes", "blucher", "bluchers"], ["brogue", "brogues"]],
     "answer": "The difference is the lacing. On Oxfords the eyelet tabs are stitched under the front "
               "of the shoe ('closed lacing'), giving a sleek, formal look for suits. On Derbies the "
               "tabs sit on top ('open lacing'), so they're roomier for wide feet and high arches and "
               "more versatile with casual outfits. Brogue just means decorative punched holes, on "
               "either style."},
    {"id": "shoes.sneakers_trainers",
     "sides": [["sneakers", "sneaker"], ["trainers", "runners", "tennis shoes", "running shoes"]],
     "not": ["personal", "gym", "coach", "coaches", "dog", "trainer"],
     "answer": "They're the same thing: athletic or casual shoes with rubber soles. 'Sneakers' is the "
               "American and Canadian word, while 'trainers' is British and Irish, and Australians "
               "often say 'runners'. Proper running shoes, though, are built with extra cushioning "
               "and support for running specifically."},
    {"id": "fabric.cotton_polyester",
     "sides": [["cotton"], ["polyester", "poly", "nylon", "synthetic", "synthetics"]],
     "answer": "Cotton is a natural fiber that's soft, breathable and absorbent, so it's comfortable "
               "in heat and kind to sensitive skin, but it wrinkles, can shrink and stays wet once "
               "sweaty. Polyester is a synthetic plastic fiber that's durable, wrinkle-resistant, "
               "quick-drying and cheap, which suits sportswear, but it breathes less, holds odors and "
               "sheds microplastics."},
    {"id": "fabric.linen_cotton",
     "sides": [["linen", "linens"], ["cotton"]],
     "answer": "Linen, made from flax, is cooler, more breathable and quicker-drying than cotton, "
               "which makes it ideal for hot weather, and it softens with every wash, but it "
               "wrinkles easily and costs more. Cotton is softer from the start, cheaper, wrinkles "
               "less and is easier to care for, the everyday all-rounder."},
    {"id": "fabric.wool_cashmere_merino",
     "sides": [["wool", "regular wool", "lambswool", "sheep wool"], ["cashmere"], ["merino", "merino wool"],
               ["alpaca"]],
     "answer": "Cashmere comes from the soft undercoat of cashmere goats; it's much finer, softer and "
               "lighter than regular wool while being warmer for its weight, but it's pricey and "
               "pills. Regular sheep's wool is sturdier, cheaper and more durable, if sometimes "
               "itchy. Merino is a fine sheep's wool that's soft and itch-free, great for base "
               "layers and socks."},
    {"id": "fabric.silk_satin",
     "sides": [["silk"], ["satin"]],
     "answer": "Silk is a natural fiber made by silkworms, while satin is a weave with a glossy face "
               "and dull back that can be made from silk or from cheaper polyester. Silk breathes "
               "better, regulates temperature and feels luxurious, but it's delicate and expensive. "
               "Polyester satin gives the shine for less but feels warmer and less soft, though "
               "both are kind to hair as pillowcases."},
    {"id": "fabric.leather_faux",
     "sides": [["leather", "real leather", "genuine leather"], ["faux leather", "fake leather", "vegan leather",
                                                                 "pleather", "pu leather", "synthetic leather"]],
     "answer": "Real leather is animal hide, so it's breathable, very durable and develops a rich "
               "patina over the years, but it's expensive and needs conditioning. Faux (vegan) "
               "leather is usually PU or PVC plastic on fabric, so it's cheaper, animal-free, easy to "
               "clean and comes in any color, but it doesn't breathe and tends to crack or peel "
               "within a few years."},
    {"id": "jewelry.solid_plated_gold",
     "sides": [["gold plated", "plated", "gold filled", "vermeil", "gold plating"], ["solid gold", "real gold", "solid"]],
     "also": [["gold", "jewelry", "jewellery", "ring", "rings", "necklace", "bracelet", "earrings", "chain"]],
     "answer": "Solid gold jewelry is gold alloy all the way through, so it lasts a lifetime and "
               "holds its value. Gold-plated pieces have a very thin layer of gold over a cheaper "
               "metal like brass, so they're affordable but can wear off and tarnish within months "
               "to a few years. Gold-filled sits in between, with a much thicker gold layer that "
               "lasts for years."},
    {"id": "jewelry.carat_karat",
     "sides": [["carat", "carats"], ["karat", "karats"]],
     "answer": "Karat (K) measures gold purity: 24K is pure gold, 18K is 75% gold and 14K is about "
               "58%. Carat (ct) measures the weight of gemstones like diamonds: one carat is 0.2 "
               "grams. In British English 'carat' is used for both, which adds to the confusion."},
    {"id": "jewelry.lab_natural_diamond",
     "sides": [["lab grown", "lab created", "lab made", "synthetic", "man made", "lab"],
               ["natural", "mined", "real", "earth mined", "natural diamonds"]],
     "also": [["diamond", "diamonds"]],
     "answer": "Lab-grown diamonds are real diamonds, chemically and physically identical to mined "
               "ones, but grown in weeks in a lab instead of over billions of years underground. They "
               "usually cost far less for the same size and quality. Natural diamonds hold resale "
               "value better and appeal to people who want rarity. Even jewelers need special "
               "equipment to tell them apart."},
    {"id": "jewelry.sterling_plated_silver",
     "sides": [["sterling silver", "sterling", "925"], ["silver plated", "plated", "silver plate"]],
     "also": [["silver", "sterling", "jewelry", "jewellery"]],
     "answer": "Sterling silver is 92.5% pure silver mixed with copper for strength, often stamped "
               "'925', and it lasts for generations, though it tarnishes and needs polishing. "
               "Silver-plated items have only a thin coating of silver over a base metal, so they're "
               "cheaper but can wear through to the metal underneath."},
    {"id": "fashion.fast_slow",
     "sides": [["fast fashion"], ["slow fashion", "sustainable fashion", "ethical fashion"]],
     "answer": "Fast fashion means cheap, trendy clothes made quickly in huge volumes by brands like "
               "Shein, Zara or H&M, so styles change weekly, but quality is low and the waste and "
               "labor costs are high. Slow fashion means buying fewer, better-made pieces from "
               "ethical or local makers, secondhand, or timeless basics, and wearing them for years."},
    {"id": "fashion.vintage_thrift",
     "sides": [["vintage"], ["thrift", "thrifted", "thrifting", "secondhand", "second hand", "used", "pre loved",
                             "thrift store"]],
     "also": [["clothes", "clothing", "store", "stores", "shop", "shops", "shopping", "fashion", "dress",
               "jacket", "furniture", "vintage", "thrift", "thrifting"]],
     "answer": "Secondhand or thrifted just means previously owned, of any age, usually sold cheaply "
               "in charity shops, thrift stores or resale apps. Vintage means items at least 20 years "
               "old that capture their era's style, carefully picked and often pricier. Everything "
               "vintage is secondhand, but a two-year-old fast-fashion top isn't vintage."},
    {"id": "fashion.couture_ready_to_wear",
     "sides": [["haute couture", "couture"], ["ready to wear", "pret a porter", "off the rack", "off the peg"]],
     "answer": "Haute couture means made-to-measure garments sewn largely by hand for individual "
               "clients by houses officially recognized in Paris, like Chanel or Dior; one piece can "
               "take hundreds of hours and cost tens of thousands. Ready-to-wear is made in standard "
               "sizes and sold in stores in larger numbers, even when it carries a designer label."},
    {"id": "fragrance.concentrations",
     "sides": [["eau de parfum", "edp", "parfum", "perfume", "perfumes"], ["eau de toilette", "edt", "toilette"],
               ["cologne", "colognes", "eau de cologne", "body spray", "body mist"]],
     "answer": "The difference is concentration. Parfum, the strongest, has about 20 to 30% fragrance "
               "oil and can last all day. Eau de parfum has about 15 to 20% and lasts 6 to 8 hours. "
               "Eau de toilette has about 5 to 15%, lighter and fresher, for 3 to 5 hours, and "
               "cologne about 2 to 5%. 'Cologne' is also used loosely for any men's fragrance."},
    {"id": "makeup.foundation_concealer",
     "sides": [["foundation", "foundations"], ["concealer", "concealers"], ["bb cream", "tinted moisturizer",
                                                                             "cc cream"]],
     "not": ["house", "home", "building", "crack", "cracks", "concrete", "charity"],
     "answer": "Foundation evens out your skin tone across the whole face, from sheer to full "
               "coverage. Concealer is thicker and more pigmented, used in small amounts to hide "
               "specific spots like dark circles, blemishes or redness, and it usually goes on after "
               "foundation. BB creams and tinted moisturizers are lighter, skincare-style versions "
               "of foundation."},
    {"id": "beauty.undertones",
     "sides": [["warm", "warm undertones"], ["cool", "cool undertones"], ["neutral", "neutral undertones"]],
     "also": [["undertone", "undertones", "skin tone", "skin", "complexion"]],
     "answer": "Look at the veins on your wrist in daylight: greenish suggests warm undertones, blue "
               "or purple suggests cool, and a mix suggests neutral. Warm undertones tend to suit "
               "gold jewelry and earthy shades like olive, rust and cream; cool undertones suit "
               "silver and jewel tones like sapphire, emerald and pure white. Neutrals can wear "
               "both."},
    {"id": "music.live_virtual_concert",
     "sides": [["virtual concert", "virtual concerts", "virtual", "livestream", "live stream", "online concert",
                "streamed concert", "online"],
               ["live concert", "live concerts", "in person", "live", "in person concert", "real concert"]],
     "also": [["concert", "concerts", "show", "shows", "gig", "gigs", "festival", "performance", "music"]],
     "answer": "A live concert gives you the real sound system, the crowd's energy and the shared "
               "moment of seeing the artist in person, but costs more and involves travel, crowds "
               "and standing. A virtual concert or livestream is cheap or free, watched from your "
               "couch anywhere in the world, often with close-up camera angles, but it can't match "
               "the atmosphere."},
    {"id": "games.board_video",
     "sides": [["board game", "board games", "tabletop games", "card games"], ["video game", "video games",
                                                                                "videogames", "gaming"]],
     "answer": "Board games bring people face to face around a table, build turn-taking, strategy and "
               "conversation, and need no screens, which makes them great for family nights. Video "
               "games offer immersive worlds, quick reflex challenges and online play with friends "
               "anywhere. Both can teach problem-solving; board games tend to be more social in the "
               "room."},
    {"id": "bags.tote_crossbody_clutch",
     "sides": [["tote", "totes", "tote bag", "tote bags"], ["crossbody", "cross body", "crossbody bag",
                                                             "crossbody bags"],
               ["clutch", "clutches"], ["backpack", "backpacks"], ["shoulder bag", "shoulder bags", "satchel"]],
     "also": [["bag", "bags", "purse", "purses", "handbag", "handbags", "tote", "crossbody", "clutch", "carry"]],
     "answer": "A tote is a big open bag with two handles, great for work, the beach or carrying a "
               "laptop, but things slide around inside. A crossbody bag hangs across your body on a "
               "long strap, keeping your hands free and your belongings secure, ideal for travel and "
               "busy days. A clutch is a small strapless bag for evenings and events, holding only "
               "the essentials."},
    {"id": "clothing.base_mid_outer_layer",
     "sides": [["base layer", "base layers"], ["mid layer", "mid layers", "middle layer", "insulating layer"],
               ["outer layer", "outer layers", "shell", "outer shell"]],
     "answer": "The base layer sits against your skin and wicks sweat away, so choose merino or "
               "synthetic, not cotton. The mid layer traps warmth, like fleece, a light down jacket "
               "or a wool sweater. The outer layer, or shell, blocks wind, rain and snow, ideally "
               "waterproof but breathable. Adding or removing layers lets you adjust as you warm up "
               "or the weather turns."},
    {"id": "clothing.waterproof_resistant",
     "sides": [["waterproof"], ["water resistant", "water repellent", "showerproof"]],
     "answer": "Water-resistant or water-repellent gear sheds light rain and splashes for a while, "
               "thanks to a tight weave or coating, but soaks through in a downpour. Waterproof gear "
               "has a membrane or sealed coating, plus taped seams, that keeps water out even in "
               "heavy, steady rain. For hiking or rainy climates, go waterproof but breathable, like "
               "Gore-Tex."},
    {"id": "clothing.down_synthetic_insulation",
     "sides": [["down", "down jacket", "goose down", "down jackets", "duck down"], ["synthetic", "synthetic jacket",
                                                                                    "primaloft", "synthetic insulation"]],
     "also": [["jacket", "jackets", "coat", "coats", "insulation", "puffer", "puffy", "sleeping bag", "parka"]],
     "answer": "Down is the warmest for its weight and packs down tiny, so it's ideal for cold, dry "
               "weather, but it loses most of its warmth when wet and costs more. Synthetic "
               "insulation is cheaper, keeps you warm even when damp and dries fast, making it "
               "better for wet climates and sweaty activity, though it's a bit heavier and bulkier."},
    {"id": "entertainment.amusement_theme_park",
     "sides": [["amusement park", "amusement parks"], ["theme park", "theme parks"], ["water park", "water parks"]],
     "answer": "An amusement park is a collection of rides and games, like roller coasters, Ferris "
               "wheels and arcades, without one unifying story. A theme park builds its rides, "
               "shows and lands around themes or characters, like Disney World or Universal "
               "Studios, with more immersive scenery and higher prices. A water park focuses on "
               "slides, wave pools and lazy rivers."},
    {"id": "tickets.season_pass_day_ticket",
     "sides": [["season pass", "annual pass", "season passes", "annual passes", "season ticket", "season tickets"],
               ["day ticket", "single day", "daily ticket", "one day ticket", "day pass", "single ticket", "single tickets"]],
     "answer": "A season or annual pass costs more upfront but usually pays for itself after two or "
               "three visits, and often adds perks like parking, discounts or early entry. A single "
               "day ticket is cheaper if you'll only go once or twice. Check blackout dates: cheaper "
               "passes often exclude the busiest weekends and holidays."},
    {"id": "photo.portrait_landscape",
     "sides": [["portrait", "portrait mode", "portrait orientation"], ["landscape", "landscape mode",
                                                                     "landscape orientation"]],
     "also": [["photo", "photos", "picture", "pictures", "orientation", "mode", "print", "printing", "page",
               "camera", "video", "shot"]],
     "answer": "Portrait orientation is taller than it is wide, like a standard page or phone held "
               "upright, which suits single people, buildings and phone stories. Landscape is wider "
               "than tall, like a TV, which suits scenery, groups and most videos. On many phones, "
               "'portrait mode' also means the effect that blurs the background behind a person."},
]
