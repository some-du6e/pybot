"""Music: genres, artists, instruments, services and dance."""

from .music_genres import GENRE_WORDS

LISTS = [
    {"id": "music.genres",
     "any": ["genre*", "type of music", "types of music", "kinds of music", "kind of music", "styles of music",
             "music genre*", "music style*", "musical genre*", "musical style*"],
     "also": [["music*", "song*", "listen*"]],
     "answers": ["The most popular music genres are pop, hip-hop and rap, rock, R&B, country, electronic "
                 "dance music (EDM), Latin (reggaeton, salsa), jazz, classical and K-pop. Pop and hip-hop "
                 "top the charts, while jazz and classical are lovely for relaxing or focusing."]},
    {"id": "music.artists",
     "any": ["music", "artist*", "singer*", "musician*", "band", "bands", "rapper*"],
     "not": ["resistance", "rubber", "hair", "watch band*", "wrist*", "genre*", "festival*", "streaming", "instrument*", "class*", "lesson*", "teacher*", "school*",
             "app*", "theory", "classical", "therapy", "relax*", "sleep*", "study*", "focus*", "workout*",
             "wedding*", "party", "makeup", "nail*", "martial", "art", "arts"],
     "answers": ["Artists with huge, lasting followings include Taylor Swift, The Weeknd, Beyonce, Ed Sheeran, "
                 "Billie Eilish, Drake, Bad Bunny and BTS, plus timeless bands like the Beatles and Queen. "
                 "Tell me a song you love and I can suggest artists with a similar sound."],
     "now": "For this week's biggest hits, check the Billboard Hot 100 or Spotify's Today's Top Hits playlist."},
    {"id": "music.songs",
     "any": ["song", "songs", "hit song*", "music hits", "chart hits", "tune", "tunes"],
     "not": ["genre*", "karaoke", "wedding*", "lullab*", "kids", "children", "birthday", "workout*",
             "christmas", "road trip*"],
     "answers": ["Songs that became huge hits and are still everywhere include Blinding Lights by The Weeknd, "
                 "Shape of You by Ed Sheeran, Bad Guy by Billie Eilish, Anti-Hero by Taylor Swift, Flowers by "
                 "Miley Cyrus, Uptown Funk by Mark Ronson and Bruno Mars, and As It Was by Harry Styles."],
     "now": "For this week's biggest songs, check the Billboard Hot 100 or Spotify's Top 50 playlist."},
    {"id": "music.workout_songs",
     "any": ["song*", "music", "playlist*"],
     "also": [["workout*", "work out", "working out", "gym", "running", "run", "exercise*", "lifting", "cardio"]],
     "answers": ["Great workout songs include Eye of the Tiger by Survivor, Lose Yourself by Eminem, Stronger "
                 "by Kanye West, Can't Hold Us by Macklemore, Till I Collapse by Eminem, Titanium by David "
                 "Guetta and Sia, and Don't Stop Me Now by Queen. Songs around 120 to 140 beats per minute "
                 "suit running and cardio."]},
    {"id": "music.road_trip_songs",
     "any": ["song*", "music", "playlist*"],
     "also": [["road trip*", "drive", "driving", "car ride*"]],
     "answers": ["Classic road trip songs include Life Is a Highway (Tom Cochrane or Rascal Flatts), Don't Stop "
                 "Believin' by Journey, Born to Run by Bruce Springsteen, Mr. Brightside by the Killers, "
                 "Bohemian Rhapsody by Queen, Shut Up and Drive by Rihanna and Fast Car by Tracy Chapman."]},
    {"id": "music.karaoke",
     "any": ["karaoke*"],
     "answers": ["Karaoke favorites that get everyone singing are Don't Stop Believin' (Journey), Bohemian "
                 "Rhapsody (Queen), I Will Survive (Gloria Gaynor), Sweet Caroline (Neil Diamond), Livin' on a "
                 "Prayer (Bon Jovi), Dancing Queen (ABBA) and Shallow (Lady Gaga and Bradley Cooper)."]},
    {"id": "music.relaxing",
     "any": ["music", "song*", "playlist*"],
     "also": [["relax*", "calm*", "sleep*", "study*", "studying", "focus*", "chill", "stress"]],
     "answers": ["Good music for relaxing or focusing includes lo-fi hip-hop playlists, classical pieces like "
                 "Debussy's Clair de Lune and Satie's Gymnopedies, ambient artists like Brian Eno, film "
                 "scores by Hans Zimmer or Joe Hisaishi, and acoustic or jazz piano. Songs without lyrics are "
                 "best for studying."]},
    {"id": "music.classical_composers",
     "any": ["composer*", "classical music", "classical piece*", "classical artist*", "classical"],
     "answers": ["The most famous classical composers include Bach, Mozart, Beethoven, Chopin, Tchaikovsky, "
                 "Vivaldi, Debussy and Brahms. Great first listens are Vivaldi's Four Seasons, Beethoven's "
                 "Fifth Symphony, Mozart's Eine kleine Nachtmusik and Tchaikovsky's Nutcracker."]},
    {"id": "music.instruments",
     "any": ["instrument*", "musical instrument*"],
     "not": ["weather", "science", "scientific", "lab", "medical", "surgical", "measur*"],
     "answers": ["Good instruments for beginners are the ukulele (four soft nylon strings), keyboard or piano, "
                 "acoustic guitar, drums or a cajon, recorder, and violin if you're patient. The ukulele and "
                 "keyboard sound good fastest, and piano teaches music theory that helps with every other "
                 "instrument."],
     "pick": "If you just want to start playing quickly, the ukulele or a keyboard is the easiest choice."},
    {"id": "music.instrument_families",
     "any": ["instrument famil*", "families of instrument*", "family of instrument*", "sections of the orchestra",
             "sections of an orchestra", "orchestra section*", "instrument group*", "groups of instrument*",
             "families of musical instrument*", "musical instrument famil*", "orchestra famil*"],
     "answers": ["Orchestra instruments come in four families: strings (violin, viola, cello, double bass, "
                 "harp), woodwinds (flute, clarinet, oboe, bassoon), brass (trumpet, trombone, French horn, "
                 "tuba) and percussion (drums, timpani, xylophone, cymbals). Keyboards like the piano are "
                 "often counted as a fifth group."]},
    {"id": "music.guitars",
     "any": ["guitar*"],
     "not": ["song*", "chord*", "tune*", "lesson*"],
     "answers": ["The main types of guitar are the classical guitar (soft nylon strings), the acoustic "
                 "steel-string guitar (bright and loud, great for pop and folk), the electric guitar (needs an "
                 "amp, for rock and blues) and the bass guitar. Beginners often start on a classical or "
                 "acoustic guitar."],
     "pick": "For a first guitar, an acoustic is the most versatile choice, or a classical one if you want softer strings."},
    {"id": "music.streaming",
     "any": ["streaming service*", "streaming app*", "streaming platform*", "streaming site*",
             "music service*", "music app*", "music platform*", "music subscription*", "streaming"],
     "also": [["music", "song*", "playlist*", "album*", "listen*", "spotify", "podcast*"]],
     "answers": ["The main music streaming services are Spotify (great playlists and a free tier), Apple Music "
                 "(best for iPhone users), Amazon Music, YouTube Music, Tidal (high-fidelity sound) and "
                 "Deezer. Most offer a free trial, so try a couple and keep the one whose recommendations you "
                 "like."],
     "pick": "Spotify is the best all-rounder for playlists and discovery, and Apple Music is great if you use an iPhone."},
    {"id": "music.dance_styles",
     "any": ["dance*", "dancing", "dance style*", "dance form*", "style of dance", "styles of dance",
             "types of dance", "kinds of dance", "forms of dance"],
     "not": ["school dance*", "prom", "dance class* near"],
     "answers": ["Popular dance styles include ballet, hip-hop, jazz, contemporary, tap, salsa, ballroom "
                 "(waltz, tango, foxtrot), swing and Bollywood. Hip-hop and salsa are fun, social places to "
                 "start, while ballet builds the technique many other styles use."]},
    {"id": "music.concert_essentials",
     "any": ["thing*", "item*", "essential*"],
     "also": [["concert*", "gig", "music festival*"]],
     "answers": ["Good things to bring to a concert are your ticket (on your phone, fully charged), ID, "
                 "earplugs, a small portable charger, some cash or a card, and comfortable shoes. Check the "
                 "venue's bag policy first, since many only allow small clear bags."]},
    {"id": "music.guitar_songs",
     "any": ["song*", "tune*", "pieces"],
     "also": [["guitar*", "chords"]],
     "answers": ["Easy guitar songs for beginners are Knockin' on Heaven's Door (Bob Dylan), Horse with No Name "
                 "(America, just two chords), Wonderwall (Oasis), Three Little Birds (Bob Marley), Riptide (Vance "
                 "Joy), Stand by Me and Sweet Home Alabama. Most use the same few chords: G, C, D, E minor and A "
                 "minor."]},
    {"id": "music.piano_songs",
     "any": ["song*", "tune*", "pieces"],
     "also": [["piano*", "keyboard*"]],
     "answers": ["Easy piano pieces for beginners are Ode to Joy, Heart and Soul, Chopsticks, the opening of Fur "
                 "Elise, Let It Be (the Beatles), Someone Like You (Adele), Hallelujah and River Flows in You by "
                 "Yiruma. Learning the right hand melody first, then adding simple chords, makes them easier."]},
    # ---- artists by genre ("I like pop music, what should I listen to?")
    {"id": "music.rock",
     "any": ["rock band*", "rock artist*", "rock music", "rock song*", "classic rock", "rock group*", "rock and roll",
             "rock"],
     "also": [["music", "band*", "song*", "listen*", "artist*", "album*", "rock band*", "rock music", "classic rock",
               "rock and roll"]],
     "not": ["climbing", "rock types", "types of rock*", "igneous", "geolog*"],
     "answers": ["If you like rock, try modern favorites like Foo Fighters, Arctic Monkeys, The Black Keys, The "
                 "Killers, Muse and Greta Van Fleet, plus the classics everyone should hear: Queen, Led Zeppelin, "
                 "Pink Floyd, the Rolling Stones and Fleetwood Mac. Pink Floyd's The Dark Side of the Moon is a "
                 "great album to start with."]},
    {"id": "music.pop",
     "any": ["music", "artist*", "singer*", "song*", "band*", "album*", "musician*", "group*", "listen to",
             "recommendation*", "suggestion*"],
     "also": [["pop", "pop music", "pop songs"]],
     "not": ["k pop", "kpop", "popcorn"],
     "answers": ["If you like pop, check out Taylor Swift, Dua Lipa, Harry Styles, Olivia Rodrigo, Sabrina "
                 "Carpenter, The Weeknd, Ariana Grande and Ed Sheeran. For something a little different, try "
                 "indie pop like Lorde, Maggie Rogers or Clairo, and Spotify's Pop Rising playlist is great for "
                 "new names."]},
    {"id": "music.hip_hop",
     "any": ["music", "artist*", "rapper*", "song*", "album*", "musician*", "band*", "group*", "listen to",
             "recommendation*", "suggestion*"],
     "also": [["hip hop", "rap", "rapper*"]],
     "answers": ["If you like hip-hop, try Kendrick Lamar, Drake, J. Cole, Travis Scott, Doja Cat, Tyler, the "
                 "Creator and Megan Thee Stallion, plus classics like OutKast, Nas, Lauryn Hill and Tupac. Kendrick "
                 "Lamar's good kid, m.A.A.d city is a great album to start with."]},
    {"id": "music.country",
     "any": ["music", "artist*", "singer*", "song*", "band*", "album*", "musician*", "group*", "listen to",
             "recommendation*", "suggestion*"],
     "also": [["country"]],
     "not": ["countries", "country music festival*", "which country", "in the country", "other country"],
     "answers": ["Popular country artists are Luke Combs, Morgan Wallen, Chris Stapleton, Kacey Musgraves, Zach "
                 "Bryan, Carrie Underwood and Lainey Wilson, with Dolly Parton, Johnny Cash and Willie Nelson for "
                 "the classics. Chris Stapleton is a great start if you like soulful vocals."]},
    {"id": "music.jazz",
     "any": ["music", "artist*", "album*", "musician*", "song*", "record*", "band*", "group*", "listen to",
             "recommendation*", "suggestion*"],
     "also": [["jazz"]],
     "answers": ["Great jazz to start with is Miles Davis's Kind of Blue, John Coltrane's A Love Supreme, Dave "
                 "Brubeck's Time Out, Ella Fitzgerald, Louis Armstrong and Billie Holiday, and modern artists like "
                 "Kamasi Washington, Norah Jones and Robert Glasper. Kind of Blue is the classic first album."]},
    {"id": "music.electronic",
     "any": ["music", "artist*", "dj*", "song*", "album*", "musician*", "band*", "group*", "listen to",
             "recommendation*", "suggestion*"],
     "also": [["edm", "electronic", "techno", "house music", "dance music"]],
     "answers": ["Popular electronic artists are Calvin Harris, David Guetta, Daft Punk, Avicii, Disclosure, Fred "
                 "again.., Skrillex, Kygo and Swedish House Mafia. For something more chilled, try ODESZA, Bonobo "
                 "or Tycho."]},
    {"id": "music.rnb",
     "any": ["music", "artist*", "singer*", "song*", "album*", "musician*", "band*", "group*", "listen to",
             "recommendation*", "suggestion*"],
     "also": [["r b", "r&b", "rnb", "soul"]],
     "answers": ["Popular R&B and soul artists are SZA, Frank Ocean, The Weeknd, Beyonce, Daniel Caesar, H.E.R., "
                 "Usher and Alicia Keys, with Marvin Gaye, Stevie Wonder, Aretha Franklin and Whitney Houston for "
                 "the classics. SZA's SOS is a great modern album to start with."]},
    {"id": "music.kpop",
     "any": ["music", "artist*", "group*", "band*", "song*", "singer*", "idol*", "listen to", "recommendation*",
             "suggestion*"],
     "also": [["k pop", "kpop", "korean pop", "korean music"]],
     "answers": ["Popular K-pop acts are BTS, BLACKPINK, Stray Kids, TWICE, SEVENTEEN, NewJeans, aespa, IVE and "
                 "EXO. BTS and BLACKPINK are the usual gateways, and their music videos are half the fun."]},
    {"id": "music.latin",
     "any": ["music", "artist*", "singer*", "song*", "album*", "musician*", "band*", "group*", "listen to",
             "recommendation*", "suggestion*"],
     "also": [["latin", "reggaeton", "spanish music", "salsa music", "spanish songs"]],
     "answers": ["Popular Latin artists are Bad Bunny, Shakira, Karol G, J Balvin, Daddy Yankee, Rosalia, Peso "
                 "Pluma and Marc Anthony for salsa. Bad Bunny's albums are the biggest gateway into reggaeton."]},
    {"id": "music.indie",
     "any": ["music", "artist*", "band*", "song*", "album*", "musician*", "group*", "listen to", "recommendation*",
             "suggestion*"],
     "also": [["indie", "alternative"]],
     "answers": ["Great indie and alternative artists are Arctic Monkeys, Phoebe Bridgers, Tame Impala, The 1975, "
                 "Vampire Weekend, Mitski, Bon Iver, Hozier and Florence + the Machine. Tame Impala's Currents is "
                 "a great album to start with."]},
    {"id": "music.metal",
     "any": ["music", "artist*", "band*", "song*", "album*", "musician*", "group*", "listen to", "recommendation*",
             "suggestion*"],
     "also": [["metal", "heavy metal"]],
     "not": ["metal detector*", "metals"],
     "answers": ["Essential metal bands are Metallica, Iron Maiden, Black Sabbath, Judas Priest, Slipknot, System "
                 "of a Down, Tool, Ghost and Gojira. Metallica's Master of Puppets and Iron Maiden's The Number of "
                 "the Beast are classic first albums."]},
    {"id": "music.learning_apps",
     "any": ["app*", "website*", "resource*", "course*", "lesson*", "ways to learn"],
     "also": [["guitar*", "piano*", "instrument*", "music theory", "singing", "ukulele*", "drum*", "learn music"]],
     "answers": ["Popular apps for learning an instrument are Simply Piano and Flowkey for piano, Fender Play and "
                 "Yousician for guitar, Justin Guitar (free online lessons), Melodics for drums and keys, and "
                 "Musictheory.net for theory. A few lessons with a real teacher early on help you avoid bad "
                 "habits."]},
    {"id": "music.production_software",
     "any": ["software", "app*", "program*", "daw*", "tools"],
     # Music words only: a bare "recording" app is a screen or voice recorder (technology/recording.py).
     "also": [["music production", "produce music", "make music", "making music", "beat*", "record music",
               "recording music", "record songs", "recording songs", "record my songs", "home studio",
               "recording studio", "record vocals", "recording vocals", "record my band", "mixing"]],
     "answers": ["Popular music production software includes GarageBand (free on Apple devices), FL Studio "
                 "(loved for beats), Ableton Live, Logic Pro (Mac), Pro Tools, Reaper (cheap and powerful) and free "
                 "BandLab in your browser. GarageBand or BandLab are the easiest starts."]},
    {"id": "music.christmas_songs",
     "any": ["song*", "music", "carol*", "playlist*"],
     "also": [["christmas", "xmas", "holiday"]],
     "answers": ["Favorite Christmas songs are All I Want for Christmas Is You (Mariah Carey), Last Christmas (Wham!), "
                 "Jingle Bell Rock, Rockin' Around the Christmas Tree, White Christmas (Bing Crosby), It's Beginning "
                 "to Look a Lot Like Christmas, Feliz Navidad and Silent Night."]},
    {"id": "music.wedding_songs",
     "any": ["song*", "music", "playlist*"],
     "also": [["wedding*", "first dance", "reception", "bride", "groom"]],
     "answers": ["Popular first dance songs are Perfect (Ed Sheeran), At Last (Etta James), Thinking Out Loud (Ed "
                 "Sheeran), All of Me (John Legend), Can't Help Falling in Love (Elvis Presley), A Thousand Years "
                 "(Christina Perri) and Make You Feel My Love (Adele). For the dance floor, Uptown Funk and "
                 "September never fail."]},
    {"id": "music.love_songs",
     "any": ["song*", "music", "playlist*"],
     "also": [["love", "romantic", "valentine*"]],
     "not": ["wedding*", "first dance", "i love", "we love", "love to", "love listening"],
     "answers": ["Classic love songs are Can't Help Falling in Love (Elvis Presley), Your Song (Elton John), "
                 "Wonderful Tonight (Eric Clapton), At Last (Etta James), I Will Always Love You (Whitney Houston), "
                 "Perfect (Ed Sheeran) and Lover (Taylor Swift)."]},
    {"id": "music.famous_musicians",
     "any": ["musician*", "singer*", "artist*", "band*"],
     "also": [["famous", "greatest", "all time", "best", "legendary", "influential", "history"]],
     "not": ["painter*", "paint*", "art", "makeup", "tattoo*", "martial"] + GENRE_WORDS,
     "answers": ["Some of the most influential musicians of all time are the Beatles, Michael Jackson, Elvis "
                 "Presley, Bob Dylan, Aretha Franklin, Queen, Beyonce, Mozart and Beethoven, Louis Armstrong, Bob "
                 "Marley and Taylor Swift."]},
    {"id": "music.speakers",
     "any": ["speaker*", "bluetooth speaker*", "sound system*", "soundbar*"],
     "not": ["public speak*", "guest speaker*", "motivational"],
     "answers": ["Popular Bluetooth speakers are the JBL Flip and Charge, Bose SoundLink Flex, UE Boom, Sonos Roam "
                 "and Anker Soundcore for budget picks. For home sound, Sonos speakers and soundbars from Sonos, "
                 "Bose or Samsung are favorites."]},
    {"id": "music.record_players",
     "any": ["record player*", "turntable*", "vinyl player*"],
     "answers": ["Popular record players for beginners are the Audio-Technica AT-LP60X and AT-LP120X, the Fluance "
                 "RT81, the U-Turn Orbit and the Pro-Ject Debut Carbon. Avoid cheap suitcase players, which can wear "
                 "out records, and pair the turntable with decent powered speakers."]},
]
