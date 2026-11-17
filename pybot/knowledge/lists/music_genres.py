"""Music picks by genre, decade and style, for "I like reggae, any recommendations?" and "I'm
looking for some new music to listen to. I love 80s music." Without a row the generic
music.artists list (Taylor Swift, The Weeknd...) answered every one of these. Genres with rows
in music.py (rock, pop, hip-hop, country, jazz, R&B and soul, electronic, K-pop, Latin, indie,
metal, classical) stay there. Each answer names the essential acts and one first album or song.
"""

# Genre and style words: generic music and art rows (famous musicians, famous painters) step aside
# for them, so "famous opera singers" or "I'm into reggae, suggest some artists" reach the genre row.
GENRE_WORDS = ["reggae", "jazz", "rock", "pop", "country", "blues", "punk", "metal", "folk", "indie", "edm", "techno",
               "house music", "soul", "funk", "disco", "gospel", "k pop", "kpop", "latin", "opera", "grunge", "emo",
               "lo fi", "lofi", "bluegrass", "afrobeats", "reggaeton", "hip hop", "rap", "rapper*", "are b", "rnb",
               "classical", "electronic", "christian", "worship", "oldies", "broadway", "musicals", "60s", "70s",
               "80s", "90s", "ska", "swing", "celtic", "bollywood", "j pop", "salsa", "trap", "dance", "dance music"]

# Category nouns for the genre rows. "listen to" is one: "I'm into reggae. Who should I listen to?" names no
# other, and the row's genre `also` group keeps it from answering a bare "What should I listen to?".
_PICKS = ["music", "artist*", "band*", "song*", "album*", "musician*", "singer*", "record*", "track*",
          "recommendation*", "suggestion*", "playlist*", "group*", "listen to"]

LISTS = [
    {"id": "music.reggae",
     "any": _PICKS,
     "also": [["reggae", "dancehall", "roots reggae", "dub"]],
     "not": ["dub step", "dubstep"],
     "answers": ["Start with Bob Marley and the Wailers, whose Legend is the classic first album, then Peter Tosh, "
                 "Toots and the Maytals, Jimmy Cliff and Burning Spear. For newer reggae, try Chronixx, Protoje, "
                 "Koffee and Damian Marley."]},
    {"id": "music.blues",
     "any": _PICKS,
     "also": [["blues", "delta blues", "chicago blues"]],
     "not": ["rhythm and blues", "baby blues", "winter blues", "monday blues", "the blues about"],
     "answers": ["Blues essentials are B.B. King, Muddy Waters, Howlin' Wolf, Etta James and Robert Johnson, plus "
                 "Stevie Ray Vaughan and Buddy Guy. For newer blues, try Gary Clark Jr., Joe Bonamassa and "
                 "Christone 'Kingfish' Ingram; B.B. King's Live at the Regal is a great first album."]},
    {"id": "music.folk",
     "any": _PICKS,
     "also": [["folk", "americana", "folk rock", "indie folk"]],
     "not": ["folk tale*", "folklore", "folk art", "folk dance*", "folk remed*"],
     "answers": ["Great folk to start with: Bob Dylan, Joni Mitchell, Simon & Garfunkel, Nick Drake and Joan Baez, "
                 "plus modern folk like Bon Iver, Fleet Foxes, The Lumineers, Iron & Wine and Noah Kahan. Fleet "
                 "Foxes' first album is a lovely way in."]},
    {"id": "music.punk",
     "any": _PICKS,
     "also": [["punk", "pop punk", "punk rock", "hardcore punk"]],
     "answers": ["Start with the Ramones, the Sex Pistols, The Clash and the Buzzcocks, then Black Flag and Bad "
                 "Religion for hardcore, and Green Day, The Offspring, Blink-182 and Paramore for pop-punk. The "
                 "Clash's London Calling is the classic album."]},
    {"id": "music.funk",
     "any": _PICKS,
     "also": [["funk", "funky"]],
     "answers": ["Classic funk starts with James Brown, Parliament-Funkadelic, Sly and the Family Stone, Earth, "
                 "Wind & Fire, The Meters and Chic, and Prince carried it into the 80s. For newer funk, try "
                 "Vulfpeck, Bruno Mars and Anderson .Paak."]},
    {"id": "music.disco",
     "any": _PICKS,
     "also": [["disco", "nu disco"]],
     "not": ["disco ball*"],
     "answers": ["Disco essentials are Donna Summer, the Bee Gees, Chic, Gloria Gaynor, Earth, Wind & Fire, ABBA "
                 "and Kool & the Gang. For modern disco, try Dua Lipa's Future Nostalgia, Daft Punk's Random Access "
                 "Memories and Jessie Ware."]},
    {"id": "music.lofi",
     "any": _PICKS + ["beats", "stream*", "channel*"],
     "also": [["lo fi", "lofi", "chillhop"]],
     "answers": ["For lo-fi, try the Lofi Girl stream on YouTube, plus Nujabes, J Dilla, Jinsang, Idealism and "
                 "Kupla. The Chillhop Music and College Music channels have endless playlists for studying or "
                 "unwinding."]},
    {"id": "music.gospel",
     "any": _PICKS,
     "also": [["gospel", "christian music", "christian songs", "christian artists", "christian bands",
               "worship music", "worship songs", "praise and worship", "christian rock", "christian rap"]],
     "answers": ["For gospel, start with Mahalia Jackson, Kirk Franklin, CeCe Winans, Tasha Cobbs Leonard and "
                 "Maverick City Music. For contemporary Christian and worship music, try Hillsong Worship, "
                 "Elevation Worship, Lauren Daigle, Chris Tomlin and for KING & COUNTRY."]},
    {"id": "music.bluegrass",
     "any": _PICKS,
     "also": [["bluegrass", "banjo music", "old time music", "appalachian music"]],
     "answers": ["Bluegrass greats include Bill Monroe, Flatt & Scruggs, Ralph Stanley and Doc Watson, plus modern "
                 "players like Alison Krauss, Billy Strings, Molly Tuttle, Sierra Hull and the Punch Brothers. The "
                 "O Brother, Where Art Thou? soundtrack is a great introduction."]},
    {"id": "music.afrobeats",
     "any": _PICKS,
     "also": [["afrobeats", "afrobeat", "afro beats", "afropop", "amapiano", "african music", "nigerian music"]],
     "answers": ["Top Afrobeats artists are Burna Boy, Wizkid, Davido, Tems, Rema, Ayra Starr and Asake; Wizkid's "
                 "Essence and Rema's Calm Down are great first songs. For the 1970s Afrobeat that inspired it, "
                 "listen to Fela Kuti."]},
    {"id": "music.grunge",
     "any": _PICKS,
     "also": [["grunge", "seattle sound"]],
     "answers": ["Grunge essentials are Nirvana, Pearl Jam, Soundgarden, Alice in Chains and Stone Temple Pilots, "
                 "plus Mudhoney and Screaming Trees. Nirvana's Nevermind and Pearl Jam's Ten are the classic "
                 "albums, and Foo Fighters carried the sound forward."]},
    {"id": "music.ambient",
     "any": _PICKS,
     "also": [["ambient", "drone music", "soundscapes"]],
     "not": ["ambient temperature", "ambient light*", "ambient noise"],
     "answers": ["Ambient classics are Brian Eno's Music for Airports, Aphex Twin's Selected Ambient Works, Stars of "
                 "the Lid, Harold Budd and Tim Hecker. Newer favorites include Hammock, Grouper and Hiroshi "
                 "Yoshimura's Green, lovely for calm focus."]},
    {"id": "music.sixties",
     "any": _PICKS + ["hits", "classics"],
     "also": [["60s", "60's", "1960s", "sixties"]],
     "answers": ["The 60s gave us the Beatles, the Rolling Stones, the Beach Boys, Bob Dylan, Aretha Franklin, the "
                 "Supremes, Jimi Hendrix, Simon & Garfunkel and the Doors. The Beatles' Abbey Road and the Beach "
                 "Boys' Pet Sounds are must-hear albums."]},
    {"id": "music.seventies",
     "any": _PICKS + ["hits", "classics"],
     "also": [["70s", "70's", "1970s", "seventies"]],
     "answers": ["70s essentials are Led Zeppelin, Pink Floyd, Fleetwood Mac, Queen, David Bowie, Stevie Wonder, "
                 "ABBA, the Eagles, Elton John and the Bee Gees. Fleetwood Mac's Rumours and Pink Floyd's The Dark "
                 "Side of the Moon are perfect starts."]},
    {"id": "music.eighties",
     "any": _PICKS + ["hits", "classics"],
     "also": [["80s", "80's", "1980s", "eighties"]],
     "answers": ["80s classics are Michael Jackson, Madonna, Prince, Whitney Houston, Queen, Bon Jovi, Duran Duran, "
                 "Tears for Fears, a-ha, Cyndi Lauper and Guns N' Roses. Michael Jackson's Thriller is the obvious "
                 "first album, and Spotify's All Out 80s playlist covers the rest."]},
    {"id": "music.nineties",
     "any": _PICKS + ["hits", "classics"],
     "also": [["90s", "90's", "1990s", "nineties"]],
     "answers": ["90s favorites are Nirvana, Oasis, Radiohead, TLC, Mariah Carey, Whitney Houston, the Backstreet "
                 "Boys, the Spice Girls, Tupac, Lauryn Hill, No Doubt and the Red Hot Chili Peppers. The "
                 "Miseducation of Lauryn Hill is one of the decade's best albums."]},
    {"id": "music.two_thousands",
     "any": _PICKS + ["hits", "classics"],
     "also": [["2000s", "2000's", "noughties", "early 2000s", "y2k"]],
     "answers": ["2000s hits came from Beyonce, Usher, Britney Spears, Eminem, OutKast, Coldplay, The Killers, "
                 "Linkin Park, Amy Winehouse, Kanye West and Green Day. Amy Winehouse's Back to Black and The "
                 "Killers' Hot Fuss still hold up beautifully."]},
    {"id": "music.oldies",
     "any": _PICKS + ["hits", "classics"],
     "also": [["oldies", "golden oldies", "50s", "50's", "1950s", "fifties", "doo wop", "motown"]],
     "answers": ["Great oldies come from Elvis Presley, Chuck Berry, Buddy Holly, Ray Charles, Sam Cooke, the "
                 "Everly Brothers, the Ronettes, the Supremes, the Temptations and Marvin Gaye: 1950s and 60s rock "
                 "'n' roll, doo-wop and Motown. Motown's Number 1 hits collections are a great start."]},
    {"id": "music.opera",
     "any": _PICKS + ["opera*", "aria*"],
     "also": [["opera", "operas", "aria", "arias"]],
     "not": ["opera browser", "soap opera*", "opera house*", "opera gx"],
     "answers": ["For a first taste of opera, listen to Puccini's La Boheme and Madama Butterfly, Verdi's La "
                 "Traviata, Mozart's The Magic Flute and Bizet's Carmen, sung by Luciano Pavarotti, Maria Callas or "
                 "Renee Fleming. Nessun dorma and the Flower Duet are lovely places to start."]},
    {"id": "music.musicals",
     "any": _PICKS + ["soundtrack*", "cast album*"],
     "also": [["musicals", "musical theater", "musical theatre", "broadway", "show tunes", "cast recording*"]],
     "answers": ["Great musical soundtracks are Hamilton, Les Miserables, Wicked, The Phantom of the Opera, "
                 "Hadestown, Dear Evan Hansen, Six and The Greatest Showman. Hamilton's cast album is the most "
                 "popular place to start."]},
    {"id": "music.emo",
     "any": _PICKS,
     "also": [["emo", "post hardcore"]],
     "answers": ["Emo essentials are My Chemical Romance, Fall Out Boy, Paramore, Dashboard Confessional, Taking "
                 "Back Sunday, Jimmy Eat World and Brand New, plus early bands like Sunny Day Real Estate and "
                 "American Football. My Chemical Romance's The Black Parade is the classic album."]},
    {"id": "music.ska",
     "any": _PICKS,
     "also": [["ska", "ska punk", "two tone"]],
     "answers": ["Start with the Skatalites, Desmond Dekker and Prince Buster for Jamaican ska, The Specials and "
                 "Madness for 2 Tone, and No Doubt, Reel Big Fish and the Mighty Mighty Bosstones for 90s ska "
                 "punk."]},
    {"id": "music.swing",
     "any": _PICKS,
     "also": [["swing", "big band", "big bands", "crooners", "crooner"]],
     "not": ["golf", "swing set*", "swings", "mood swing*", "baseball", "tennis"],
     "answers": ["Swing and big band greats are Duke Ellington, Count Basie, Benny Goodman, Glenn Miller and Ella "
                 "Fitzgerald, with crooners like Frank Sinatra and Nat King Cole; In the Mood is a classic first "
                 "track. For a modern take, try Michael Buble or Postmodern Jukebox."]},
    {"id": "music.singer_songwriter",
     "any": _PICKS,
     "also": [["singer songwriter*", "acoustic music", "acoustic songs", "acoustic artists", "acoustic covers",
               "acoustic pop"]],
     "answers": ["Great acoustic singer-songwriters include Ed Sheeran, John Mayer, Jack Johnson, Ben Howard, Jose "
                 "Gonzalez, Damien Rice, Passenger and Gregory Alan Isakov, plus classics like James Taylor and "
                 "Joni Mitchell."]},
    {"id": "music.celtic",
     "any": _PICKS,
     "also": [["celtic", "irish music", "irish songs", "irish folk", "scottish music", "irish bands"]],
     "answers": ["For Irish and Celtic music, try The Chieftains, The Dubliners, Clannad, Enya, Altan, Planxty and "
                 "Loreena McKennitt, plus folk-rock bands like the Pogues, Flogging Molly and Dropkick Murphys."]},
    {"id": "music.bollywood",
     "any": _PICKS,
     "also": [["bollywood", "hindi songs", "hindi music", "indian music", "punjabi music", "punjabi songs"]],
     "answers": ["Popular Bollywood singers and composers are Arijit Singh, Shreya Ghoshal, A. R. Rahman, Lata "
                 "Mangeshkar, Kishore Kumar, Sonu Nigam and Pritam. A. R. Rahman's soundtracks, like Dil Se and "
                 "Slumdog Millionaire, are a great way in."]},
    {"id": "music.jpop",
     "any": _PICKS,
     "also": [["j pop", "jpop", "japanese music", "japanese songs", "anime music", "anime songs", "anime openings",
               "city pop"]],
     "answers": ["Popular J-pop artists are YOASOBI, Kenshi Yonezu, Ado, Official HIGE DANdism, King Gnu, Utada "
                 "Hikaru and Perfume; YOASOBI's Idol and Kenshi Yonezu's Lemon are huge hits. For 80s city pop, "
                 "try Mariya Takeuchi's Plastic Love."]},
    {"id": "music.synthwave",
     "any": _PICKS,
     "also": [["synthwave", "retrowave", "synth pop", "synthpop"]],
     "answers": ["Synthwave and synth-pop favorites are The Midnight, FM-84, Gunship, Kavinsky (Nightcall) and "
                 "Timecop1983, built on 80s pioneers like Depeche Mode, New Order, Tears for Fears and Pet Shop "
                 "Boys. The Weeknd's After Hours borrows the same sound."]},
    {"id": "music.video_game",
     "any": _PICKS + ["soundtrack*", "score*", "ost"],
     "also": [["video game music", "game music", "video game soundtracks", "game soundtracks", "gaming music",
               "video game songs"]],
     "answers": ["Great video game soundtracks include Nobuo Uematsu's Final Fantasy music, Koji Kondo's Mario and "
                 "Zelda themes, C418's Minecraft, Toby Fox's Undertale, Austin Wintory's Journey and Darren Korb's "
                 "Hades."]},
    {"id": "music.instrumental_piano",
     "any": _PICKS + ["pieces"],
     "also": [["instrumental", "piano music", "solo piano", "neoclassical", "piano songs", "piano pieces"]],
     "not": ["learn*", "play*", "beginner*", "lesson*", "easy"],
     "answers": ["For beautiful instrumental and piano music, try Ludovico Einaudi, Yiruma (River Flows in You), "
                 "Max Richter, Olafur Arnalds, Nils Frahm, Joe Hisaishi and Erik Satie's Gymnopedies."]},
]
