"""Music: genres, artists, instruments, services and dance."""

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
     "also": [["workout*", "gym", "running", "run", "exercise*", "lifting", "cardio"]],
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
                 "instrument."]},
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
                 "acoustic guitar."]},
    {"id": "music.streaming",
     "any": ["streaming service*", "streaming app*", "streaming platform*", "streaming site*",
             "music service*", "music app*", "music platform*", "music subscription*", "streaming"],
     "also": [["music", "song*", "playlist*", "album*", "listen*", "spotify", "podcast*"]],
     "answers": ["The main music streaming services are Spotify (great playlists and a free tier), Apple Music "
                 "(best for iPhone users), Amazon Music, YouTube Music, Tidal (high-fidelity sound) and "
                 "Deezer. Most offer a free trial, so try a couple and keep the one whose recommendations you "
                 "like."]},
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
    {"id": "music.classic_rock",
     "any": ["rock band*", "rock artist*", "rock music", "rock song*", "classic rock", "rock group*", "rock and roll"],
     "answers": ["Classic rock bands everyone should hear are the Beatles, the Rolling Stones, Led Zeppelin, Pink "
                 "Floyd, Queen, the Who, AC/DC, Fleetwood Mac and the Eagles. Great starting albums are Queen's "
                 "Greatest Hits, Pink Floyd's The Dark Side of the Moon and Fleetwood Mac's Rumours."]},
]
