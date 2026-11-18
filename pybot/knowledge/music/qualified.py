"""Music lists with a qualifier (task #418): performers by role ("Who are some good female singers?",
"Who's the greatest drummer ever?") and songs by occasion, decade or language ("songs for a rainy day",
"Can you recommend some songs from the 80s?", "father daughter dance songs").

Same shape as pybot/knowledge/entertainment/qualified.py: each entry needs a qualifier phrase from its
table plus a list word, and the first matching row (most specific first) answers. Rows other entries
already answer are left out: genres and their people (genre_listen.py, genre_who.py), artists by decade
(lists/music_genres.py), and workout, party, sleep, sad, upbeat, wedding, love, Christmas, karaoke and
road trip songs (listening.py, lists/music.py). A genre word sends the ask back to those genre rows."""

from ..lists.music_genres import GENRE_WORDS

# Words that make it a list or pick ask.
_LISTY = ["good", "best", "popular", "great", "greatest", "top", "fun", "favorite*", "favourite*", "recommend*",
          "suggest*", "ideas", "some", "any", "which", "what are", "should i", "worth", "try", "famous", "biggest",
          "options", "examples", "list", "classic", "know", "all time", "legendary", "iconic", "must hear",
          "check out", "can you recommend", "to play", "name a few", "name some"]
_LISTY_SONGS = _LISTY + ["songs for", "song for", "music for", "playlist for", "songs about", "songs to",
                         "music to", "what songs", "which songs", "what music", "need", "want", "looking for",
                         "appropriate", "play at", "played at"]
# Asks about the thing, not for examples of it.
_NOT_ABOUT = ["how do i", "how to", "how can i", "learn", "lesson*", "teach*", "class", "classes", "music school*",
              "school of music", "school band*", "practic*", "camp", "camps", "good for you", "good for your",
              "good for the brain", "good for health", "good for mental", "good for babies", "good for a baby",
              "bad for", "benefit*",
              "help with", "improve", "addict*", "too much", "effect*", "affect*", "brain*", "development", "history of", "why do", "why are", "why is", "difference between", "invented",
              "near me", "right now", "this week", "tickets", "hire", "hiring", "book a", "booking", "cost",
              "price*", "salary", "earn", "become", "career", "job", "jobs", "join", "festival*", "concert*",
              "app", "apps", "speaker*", "headphone*", "earbuds", "radio*", "gift*", "present", "presents",
              "movie*", "film*", "show", "shows", "tv show*", "talent show*", "series", "game", "games",
              "live music", "costume*", "video game*", "book", "books", "selling", "sold", "sales",
              "grammy*", "award*", "billboard", "chart*", "streamed", "richest"]
# Genre asks belong to the genre rows, except the genres and decades these tables answer themselves.
_GENRES_PEOPLE = [w for w in GENRE_WORDS if w not in ("pop", "dance", "dance music", "rap", "rapper*", "hip hop",
                                                      "rock", "jazz", "classical")]
_GENRES_SONGS = [w for w in GENRE_WORDS if w not in ("pop", "dance", "dance music", "60s", "70s", "80s", "90s")]

_PERFORMERS = [
    (("female rapper*", "women rapper*", "woman rapper*", "female mc*", "female hip hop artist*"),
     "Top female rappers include Nicki Minaj, Missy Elliott, Lauryn Hill, Cardi B, Megan Thee Stallion, Doja Cat "
     "and Queen Latifah, with Lil' Kim, Ice Spice and Doechii also worth a listen."),
    (("female singer*", "female artist*", "female vocalist*", "female musician*", "female voice*",
      "female pop star*", "female pop singer*", "women singer*", "woman singer*", "women artist*",
      "lady singer*"),
     "For great female singers, start with big voices like Adele, Beyoncé, Ariana Grande and Kelly Clarkson; "
     "Taylor Swift, Billie Eilish, Dua Lipa, SZA and Sabrina Carpenter lead pop today, and Whitney Houston, Aretha "
     "Franklin, Mariah Carey and Celine Dion are the all-time greats."),
    (("male singer*", "male artist*", "male vocalist*", "male musician*", "male voice*", "male pop star*",
      "male pop singer*"),
     "Great male singers include legends like Freddie Mercury, Elvis Presley, Frank Sinatra, Stevie Wonder, "
     "Michael Jackson and Marvin Gaye, and today's stars Bruno Mars, Ed Sheeran, Harry Styles, The Weeknd, "
     "Hozier and Chris Stapleton."),
    (("jazz guitarist*", "jazz guitar player*"),
     "Great jazz guitarists are Wes Montgomery, Django Reinhardt, Charlie Christian, Joe Pass, Jim Hall, George "
     "Benson and Pat Metheny, and Wes Montgomery's The Incredible Jazz Guitar is a classic first album."),
    (("classical guitarist*", "classical guitar player*", "flamenco guitarist*"),
     "Famous classical guitarists are Andrés Segovia, who made the guitar a concert instrument, John Williams, "
     "Julian Bream, Paco de Lucía for flamenco, Christopher Parkening, Sharon Isbin and Ana Vidović."),
    (("rock guitarist*", "guitarist*", "guitar player*", "guitar god*", "guitar legend*"),
     "Jimi Hendrix tops most lists of the greatest guitarists, followed by Eric Clapton, Jimmy Page, Eddie Van "
     "Halen, Chuck Berry, B.B. King, Stevie Ray Vaughan, Carlos Santana and David Gilmour; John Mayer and Tom "
     "Morello are favorites among more recent players."),
    (("rock drummer*", "jazz drummer*", "drummer*", "drum player*"),
     "John Bonham of Led Zeppelin is usually named the greatest rock drummer, alongside Neil Peart (Rush), Keith "
     "Moon (The Who), Ginger Baker (Cream), Ringo Starr, Dave Grohl and Travis Barker; Buddy Rich and Art Blakey "
     "are the jazz legends."),
    (("rock bassist*", "jazz bassist*", "bassist*", "bass player*", "bass guitarist*"),
     "Famous bass players include James Jamerson, who played on most Motown hits, Jaco Pastorius, Paul "
     "McCartney, John Entwistle (The Who), Flea (Red Hot Chili Peppers), Geddy Lee (Rush), Victor Wooten and "
     "Thundercat."),
    (("jazz pianist*", "classical pianist*", "concert pianist*", "pianist*", "piano player*"),
     "Famous pianists include classical greats Vladimir Horowitz, Arthur Rubinstein, Glenn Gould, Martha Argerich "
     "and Lang Lang, jazz legends Bill Evans, Thelonious Monk, Oscar Peterson and Herbie Hancock, and singer-"
     "pianists Elton John, Billy Joel, Ray Charles and Alicia Keys."),
    (("classical violinist*", "violinist*", "violin player*", "fiddle player*"),
     "Famous violinists include Itzhak Perlman, Jascha Heifetz, Hilary Hahn, Joshua Bell, Anne-Sophie Mutter and "
     "Yehudi Menuhin, with Niccolò Paganini as the legendary virtuoso of the past and Lindsey Stirling for violin "
     "pop."),
    (("jazz saxophonist*", "jazz sax player*", "saxophonist*", "sax player*", "saxophone player*"),
     "Legendary saxophonists are Charlie Parker, John Coltrane, Sonny Rollins, Stan Getz, Coleman Hawkins and "
     "Cannonball Adderley in jazz, plus Clarence Clemons of Bruce Springsteen's E Street Band, Kenny G for smooth "
     "jazz and Kamasi Washington today."),
    (("famous dj*", "best dj*", "top dj*", "popular dj*", "biggest dj*", "greatest dj*", "good dj*", "dj* in the world"),
     "The biggest DJs are Calvin Harris, David Guetta, Martin Garrix, Tiësto, Marshmello, Skrillex, Diplo, Fred "
     "again.. and Peggy Gou, and Avicii's hits are still dance floor staples."),
    (("film composer*", "movie composer*", "soundtrack composer*", "film score composer*", "composers for film*"),
     "The best-known film composers are John Williams (Star Wars, Jaws, Harry Potter), Hans Zimmer (The Lion "
     "King, Inception, Dune), Ennio Morricone (The Good, the Bad and the Ugly), Howard Shore (The Lord of the "
     "Rings), Danny Elfman, Ludwig Göransson (Oppenheimer) and Joe Hisaishi (the Studio Ghibli films)."),
    (("singer songwriter*", "songwriter*", "lyricist*"),
     "Great songwriters include Bob Dylan, who won the Nobel Prize in Literature, John Lennon and Paul McCartney, "
     "Joni Mitchell, Carole King, Bruce Springsteen, Stevie Wonder, Dolly Parton, Prince and Leonard Cohen, with "
     "Taylor Swift among today's best."),
    (("music producer*", "record producer*", "hip hop producer*", "beatmaker*", "beat maker*"),
     "Famous music producers include Quincy Jones (Michael Jackson's Thriller), George Martin (the Beatles), Rick "
     "Rubin, Dr. Dre, Max Martin, who has co-written more than 25 US number-one hits, Timbaland, Pharrell "
     "Williams, Mark Ronson and Jack Antonoff."),
    (("boy band*", "boyband*"),
     "The biggest boy bands are the Backstreet Boys, the best-selling boy band ever, *NSYNC, One Direction, New "
     "Kids on the Block, Boyz II Men, Take That, Westlife, the Jonas Brothers and BTS, with the Jackson 5 as the "
     "classic."),
    (("girl group*", "girl band*", "female band*", "all female band*"),
     "The best-known girl groups are the Spice Girls, the best-selling girl group of all time, the Supremes, "
     "Destiny's Child, TLC, the Go-Go's, the Bangles, Little Mix, Fifth Harmony and BLACKPINK, with the Ronettes "
     "and the Shirelles from the 60s."),
    (("music duo*", "musical duo*", "singing duo*", "duos in music", "two piece band*"),
     "Famous music duos include Simon & Garfunkel, Hall & Oates, the Everly Brothers, the Carpenters, Eurythmics, "
     "OutKast, Daft Punk, the White Stripes, the Chainsmokers and Twenty One Pilots."),
    (("singers of all time", "greatest singer*", "best singer*", "best vocalist*", "greatest vocalist*",
      "best singing voice*", "greatest singing voice*", "best voices in music", "greatest voices in music",
      "singers ever"),
     "Aretha Franklin tops Rolling Stone's list of the greatest singers, and Whitney Houston, Freddie Mercury, "
     "Elvis Presley, Mariah Carey, Frank Sinatra, Stevie Wonder, Ray Charles and Celine Dion are the voices most "
     "often named with her."),
    (("bands of all time", "greatest band*", "best band* ever", "best band* of all time", "bands ever"),
     "The Beatles are the band most often named the greatest of all time, with the Rolling Stones, Led Zeppelin, "
     "Queen, Pink Floyd, The Who, Nirvana, U2, Radiohead and Fleetwood Mac close behind."),
]

_SONGS = [
    (("father daughter", "father and daughter", "dad and daughter", "daddy daughter"),
     "Favorite father-daughter dance songs are My Girl (The Temptations), Isn't She Lovely (Stevie Wonder), "
     "Butterfly Kisses (Bob Carlisle), My Little Girl (Tim McGraw), I Loved Her First (Heartland), Daughters "
     "(John Mayer) and What a Wonderful World (Louis Armstrong)."),
    (("mother son", "mother and son", "mom and son", "mom son"),
     "Favorite mother-son dance songs are A Song for Mama (Boyz II Men), You Raise Me Up (Josh Groban), Simple Man "
     "(Lynyrd Skynyrd), My Wish (Rascal Flatts), I Hope You Dance (Lee Ann Womack) and What a Wonderful World "
     "(Louis Armstrong)."),
    (("funeral*", "memorial*", "celebration of life", "grief", "grieving", "passed away", "in memory"),
     "Songs often chosen for funerals are Tears in Heaven (Eric Clapton), Wind Beneath My Wings (Bette Midler), "
     "Supermarket Flowers (Ed Sheeran), Hallelujah (Leonard Cohen or Jeff Buckley), Over the Rainbow (Israel "
     "Kamakawiwo'ole), Time to Say Goodbye (Andrea Bocelli), My Way (Frank Sinatra) and Amazing Grace."),
    (("graduation", "graduat*", "commencement", "senior year"),
     "Graduation favorites are Good Riddance (Time of Your Life) by Green Day, I Hope You Dance (Lee Ann Womack), "
     "Unwritten (Natasha Bedingfield), Forever Young (Alphaville), See You Again (Wiz Khalifa and Charlie Puth) "
     "and Graduation (Friends Forever) by Vitamin C, with Pomp and Circumstance for the walk."),
    (("halloween", "spooky", "scary", "creepy"),
     "Halloween essentials are Thriller (Michael Jackson), Monster Mash (Bobby Pickett), Ghostbusters (Ray Parker "
     "Jr.), Somebody's Watching Me (Rockwell), This Is Halloween (The Nightmare Before Christmas), Time Warp "
     "(The Rocky Horror Picture Show), Bad Moon Rising (Creedence Clearwater Revival) and Disturbia (Rihanna)."),
    (("for kids", "for children", "for toddler*", "kids songs", "kid songs", "childrens", "kid friendly",
      "family friendly", "for my son", "for my daughter", "year old", "preschool*", "nursery", "little ones"),
     "Kids love Baby Shark, Let It Go (Frozen), How Far I'll Go (Moana), We Don't Talk About Bruno (Encanto), "
     "Can't Stop the Feeling! (Justin Timberlake) and Happy (Pharrell Williams), plus the Wiggles and Raffi's "
     "Baby Beluga for little ones; Kidz Bop does clean versions of current hits."),
    (("anniversary", "anniversaries", "vow renewal*", "renew their vows", "renewing their vows", "renew our vows"),
     "Anniversary favorites are At Last (Etta James), Can't Help Falling in Love (Elvis Presley), The Way You Look "
     "Tonight (Frank Sinatra), Unchained Melody (The Righteous Brothers), Let's Stay Together (Al Green) and Endless "
     "Love (Lionel Richie and Diana Ross), with Perfect (Ed Sheeran) and All of Me (John Legend) as newer picks. Add "
     "the couple's first-dance song and hits from the year they married."),
    (("retirement", "retiring", "retiree*"),
     "Fun retirement party songs are Celebration (Kool & the Gang), 9 to 5 (Dolly Parton), Take This Job and Shove "
     "It (Johnny Paycheck) for a laugh, Good Riddance (Time of Your Life) (Green Day), I Gotta Feeling (Black Eyed "
     "Peas), Don't Stop Believin' (Journey) and My Way (Frank Sinatra) to close the night."),
    (("birthday*", "bday"),
     "Great birthday songs besides Happy Birthday are Birthday (The Beatles), Celebration (Kool & the Gang), 22 "
     "(Taylor Swift), In da Club (50 Cent), Birthday (Katy Perry), Happy (Pharrell Williams) and Dancing Queen "
     "(ABBA) to get everyone up."),
    (("rainy day*", "rainy", "when it rains", "in the rain", "about rain"),
     "Rainy-day favorites are Riders on the Storm (The Doors), Have You Ever Seen the Rain (Creedence Clearwater "
     "Revival), Purple Rain (Prince), Set Fire to the Rain (Adele), November Rain (Guns N' Roses), Here Comes "
     "the Rain Again (Eurythmics) and Banana Pancakes (Jack Johnson), a song about staying in when it pours."),
    (("in the shower", "shower", "sing along*", "singalong*", "belt out", "to belt", "scream along"),
     "Great songs to belt out are Bohemian Rhapsody (Queen), Don't Stop Believin' (Journey), Livin' on a Prayer "
     "(Bon Jovi), I Wanna Dance with Somebody (Whitney Houston), Total Eclipse of the Heart (Bonnie Tyler), "
     "Shallow (Lady Gaga and Bradley Cooper) and Mr. Brightside (The Killers)."),
    (("summer*", "pool party", "sunny day*", "sunshine"),
     "Summer anthems include Summertime (DJ Jazzy Jeff & The Fresh Prince), Walking on Sunshine (Katrina and the "
     "Waves), Good Vibrations (The Beach Boys), Summer of '69 (Bryan Adams), California Gurls (Katy Perry), "
     "Watermelon Sugar (Harry Styles), Cruel Summer (Taylor Swift) and Island in the Sun (Weezer)."),
    (("getting over", "get over", "moving on", "move on", "after a breakup", "break up", "breakup*",
      "heartbreak", "heartbroken", "my ex"),
     "For moving on after a breakup, try Since U Been Gone (Kelly Clarkson), thank u, next (Ariana Grande), "
     "Flowers (Miley Cyrus), I Will Survive (Gloria Gaynor), Irreplaceable (Beyoncé) and good 4 u (Olivia "
     "Rodrigo); Someone Like You (Adele) and drivers license are there for the crying stage."),
    (("motivat*", "inspirational", "inspiring", "empower*", "uplifting", "confidence", "pump me up",
      "get pumped", "hype me up", "never give up", "keep going"),
     "Motivational songs that never miss are Eye of the Tiger (Survivor), Lose Yourself (Eminem), Stronger (Kelly "
     "Clarkson), Hall of Fame (The Script and will.i.am), Roar (Katy Perry), Fight Song (Rachel Platten), "
     "Survivor (Destiny's Child) and Unwritten (Natasha Bedingfield)."),
    (("friendship", "about friends", "about friendship", "best friend*", "bff*"),
     "Songs about friendship include Lean on Me (Bill Withers), You've Got a Friend (Carole King, or James "
     "Taylor's version), Count on Me (Bruno Mars), With a Little Help from My Friends (The Beatles), Stand by Me "
     "(Ben E. King), You've Got a Friend in Me (Toy Story) and I'll Be There for You, the Friends theme."),
    (("to run to", "for running", "while running", "while jogging", "when running", "when i run", "while i run",
      "on my run*", "running", "jogging", "for a run", "marathon*", "5k"),
     "Great running songs are Born to Run (Bruce Springsteen), Run the World (Girls) (Beyoncé), Can't Hold Us "
     "(Macklemore & Ryan Lewis), Lose Yourself (Eminem), Titanium (David Guetta and Sia), Mr. Brightside (The "
     "Killers) and Don't Stop Me Now (Queen). Songs around 160 to 180 beats per minute match a typical running "
     "stride."),
    (("cleaning", "clean the house", "clean my house", "chores", "housework", "tidying"),
     "Upbeat songs that make cleaning fly by are Dancing Queen (ABBA), Walking on Sunshine (Katrina and the "
     "Waves), Uptown Funk (Mark Ronson and Bruno Mars), Shake It Off (Taylor Swift), Mr. Blue Sky (Electric Light "
     "Orchestra), Hey Ya! (OutKast) and Don't Stop Me Now (Queen)."),
    (("chill", "chilled", "mellow", "laid back", "lazy sunday", "sunday morning", "coffee shop"),
     "For something chill, try Banana Pancakes (Jack Johnson), Riptide (Vance Joy), Put Your Records On (Corinne "
     "Bailey Rae), Sunday Morning (Maroon 5), Ho Hey (The Lumineers), Come Away With Me (Norah Jones), Redbone "
     "(Childish Gambino) and anything by Khruangbin."),
    (("cover song*", "cover version*", "covers of songs", "song covers", "best covers",
      "better than the original"),
     "Famous covers that rival the original are Hallelujah (Jeff Buckley, of Leonard Cohen), All Along the "
     "Watchtower (Jimi Hendrix, of Bob Dylan), I Will Always Love You (Whitney Houston, of Dolly Parton), Respect "
     "(Aretha Franklin, of Otis Redding), Hurt (Johnny Cash, of Nine Inch Nails) and Nothing Compares 2 U "
     "(Sinéad O'Connor, of Prince)."),
    (("in spanish", "spanish"),
     "Popular songs in Spanish include Despacito (Luis Fonsi and Daddy Yankee), Bailando (Enrique Iglesias), La "
     "Bamba (Ritchie Valens), Gasolina (Daddy Yankee), La Camisa Negra (Juanes), Vivir Mi Vida (Marc Anthony) and "
     "Tití Me Preguntó (Bad Bunny)."),
    (("in french", "french"),
     "Beloved French songs are La Vie en rose and Non, je ne regrette rien (Édith Piaf), Ne me quitte pas "
     "(Jacques Brel), Les Champs-Élysées (Joe Dassin), Alors on danse and Papaoutai (Stromae), Dernière danse "
     "(Indila) and Je veux (Zaz)."),
    (("50s", "1950s", "fifties"),
     "Classic 50s songs are Rock Around the Clock (Bill Haley & His Comets), Hound Dog and Jailhouse Rock (Elvis "
     "Presley), Johnny B. Goode (Chuck Berry), Tutti Frutti (Little Richard), Great Balls of Fire (Jerry Lee "
     "Lewis), Peggy Sue (Buddy Holly), La Bamba (Ritchie Valens) and Unforgettable (Nat King Cole)."),
    (("60s", "1960s", "sixties"),
     "Classic 60s songs are Hey Jude (The Beatles), (I Can't Get No) Satisfaction (The Rolling Stones), Respect "
     "(Aretha Franklin), Good Vibrations (The Beach Boys), Like a Rolling Stone (Bob Dylan), My Girl (The "
     "Temptations), Stand by Me (Ben E. King) and What a Wonderful World (Louis Armstrong)."),
    (("70s", "1970s", "seventies"),
     "Classic 70s songs are Bohemian Rhapsody (Queen), Hotel California (Eagles), Stayin' Alive (Bee Gees), "
     "Dancing Queen (ABBA), Stairway to Heaven (Led Zeppelin), Superstition (Stevie Wonder), Dreams (Fleetwood "
     "Mac), September (Earth, Wind & Fire) and I Will Survive (Gloria Gaynor)."),
    (("80s", "1980s", "eighties"),
     "Classic 80s songs are Billie Jean (Michael Jackson), Take On Me (a-ha), Sweet Child o' Mine (Guns N' Roses), "
     "Livin' on a Prayer (Bon Jovi), Like a Prayer (Madonna), Don't Stop Believin' (Journey), Every Breath You "
     "Take (The Police), Girls Just Want to Have Fun (Cyndi Lauper) and Africa (Toto)."),
    (("90s", "1990s", "nineties"),
     "Classic 90s songs are Smells Like Teen Spirit (Nirvana), Wonderwall (Oasis), I Will Always Love You (Whitney "
     "Houston), Waterfalls (TLC), ...Baby One More Time (Britney Spears), Wannabe (Spice Girls), I Want It That "
     "Way (Backstreet Boys) and Gangsta's Paradise (Coolio)."),
    (("2000s", "two thousands", "noughties", "early 2000s"),
     "Big 2000s songs are Crazy in Love (Beyoncé), Hey Ya! (OutKast), Mr. Brightside (The Killers), Umbrella "
     "(Rihanna), In da Club (50 Cent), Toxic (Britney Spears), Seven Nation Army (The White Stripes), Rehab (Amy "
     "Winehouse) and Poker Face (Lady Gaga)."),
    (("2010s", "twenty tens"),
     "Big 2010s songs are Rolling in the Deep (Adele), Somebody That I Used to Know (Gotye), Call Me Maybe (Carly "
     "Rae Jepsen), Happy (Pharrell Williams), Uptown Funk (Mark Ronson and Bruno Mars), Shake It Off (Taylor "
     "Swift), Shape of You (Ed Sheeran), Despacito (Luis Fonsi and Daddy Yankee) and Old Town Road (Lil Nas X)."),
]


def _rows(table):
    return [p for phrases, _ in table for p in phrases]


def _answer(table):
    def answer(turn, ctx):
        from ..entertainment import _match_first
        return _match_first(turn, table)
    return answer


ENTRIES = [
    {"id": "music.qualified.performers",
     "any": _rows(_PERFORMERS),
     "also": [_LISTY],
     "not": [w for w in _NOT_ABOUT if w not in ("movie*", "film*")] + _GENRES_PEOPLE + ["wedding*", "party", "for my band", "in my band", "for our band",
                                           "find a", "looking for a", "need a", "lead singer of", "drummer of",
                                           "drummer for", "guitarist of", "guitarist for", "gps", "assistant*",
                                           "siri", "alexa", "narrat*", "audiobook*", "voice over*", "voiceover*",
                                           "classical guitar", "classical guitars"],
     "weight": 0.15,
     "ask": "",
     "answers": [_answer(_PERFORMERS)]},
    {"id": "music.qualified.world_genres",
     "any": ["world music", "world music genre*", "music from around the world", "music from other countries",
             "music from different countries", "music from other cultures", "international music", "global music",
             "music genres from around the world", "genres from around the world", "genres from other countries",
             "traditional music from"],
     "also": [_LISTY_SONGS + ["genre*", "style*", "kinds", "types", "explore", "discover"]],
     "not": _NOT_ABOUT + ["world music day"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Great world music genres to explore are reggae from Jamaica, samba and bossa nova from Brazil, "
                 "Afrobeat and Afrobeats from West Africa, flamenco from Spain, salsa from Cuba, fado from Portugal, "
                 "K-pop from Korea and Bollywood and bhangra from India. Bob Marley, Fela Kuti and Buena Vista Social "
                 "Club are great places to start."]},
    {"id": "music.qualified.songs",
     "any": _rows(_SONGS),
     "also": [["song", "songs", "tune", "tunes", "track", "tracks", "music", "playlist*", "hits", "anthem*",
               "jams"], _LISTY_SONGS],
     "not": _NOT_ABOUT + _GENRES_SONGS + ["lullab*", "karaoke", "instrument*", "piano", "guitar", "ukulele",
                                          "recorder", "violin", "horn*", "sing to my baby", "toy*", "museum*",
                                          "album cover*", "memorial day", "activit*", "things to do", "panel*"],
     "weight": 0.05,
     "ask": "",
     "answers": [_answer(_SONGS)]},
]
