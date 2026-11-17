"""Where music genres and instruments came from: "Where did reggae come from?", "What's the
history of hip hop?", "Who invented rock and roll?", "How did punk start?", "Who is the father of
the blues?", "Who invented the piano?". "What is X?" stays with the glossary (0.78), which
these entries never match: each needs an origin word.

Origin words leave out learning and trouble phrases ("get started", "begin", "began", "first",
"developed", "created"): "Where should I begin with jazz?", "my first jazz concert", "I've
developed wrist pain playing piano" and "How old is my piano?" are not history asks. Ambiguous
names are qualified ("country music", "salsa music", "trap music", "rock music"): "Where does
salsa come from?" is the dip and "Where does rock salt come from?" is geology.
"""

_ORIGIN = ["come from", "comes from", "came from", "originate*", "origin", "origins", "invent*", "birthplace", "beginnings", "how it began", "how it started", "how did", "when did", "where did",
           "who started", "was started", "who created", "was created", "founded", "founder*", "father of",
           "mother of", "godfather of", "godmother of", "pioneer*", "evolve*", "get its name", "got its name",
           "get their name", "why is it called", "named after", "how old is", "where was", "when was", "who made",
           "who came up with", "birth of"]
_MADE = ["invent*", "origin", "origins", "come from", "came from", "comes from", "first made",
         "who created", "was created", "who made", "oldest", "who came up with", "first electric", "first ever"]


def _about(names):
    """"history" and "roots" only next to the name: "a history of heart problems" is not music history."""
    out = []
    for n in names:
        out += ["history of " + n, "history of the " + n, n + " history", "history behind " + n,
                "history behind the " + n, "roots of " + n, "roots of the " + n, n + " roots"]
    return out


def _genre(key, names, text, extra=(), not_=()):
    return {"id": "music.origins." + key, "any": names, "also": [_ORIGIN + _about(names) + list(extra)],
            "not": list(not_), "ask": "", "answers": [text]}


def _title(key, names, text):
    """"Who is the King of Pop?": the title outranks the genre's origin entry, which "father of" also reaches."""
    return {"id": "music.titles." + key, "any": names, "ask": "", "weight": 0.15, "answers": [text]}


def _instrument(key, names, text, not_=()):
    return {"id": "music.origins." + key, "any": names, "also": [_MADE + _about(names)], "not": list(not_),
            "ask": "", "answers": [text]}


ENTRIES = [
    _genre("rock_and_roll", ["rock and roll", "rock n roll", "rock roll", "rockabilly"],
           "Rock and roll grew out of African American rhythm and blues, gospel and boogie-woogie in the US in the "
           "late 1940s and early 1950s, mixed with country. Jackie Brenston's Rocket 88 (1951) is often called the "
           "first rock and roll record, DJ Alan Freed popularized the name, and Chuck Berry, Little Richard and "
           "Elvis Presley, the King of Rock and Roll, made it a craze."),
    _genre("rock", ["rock music", "rock band*", "classic rock", "rock genre", "history of rock", "rock bands",
                    "alternative rock", "hard rock"],
           "Rock grew out of 1950s rock and roll. In the 1960s the Beatles and the Rolling Stones led the British "
           "Invasion while Jimi Hendrix and psychedelic rock pushed it further; the 1970s brought hard rock, heavy "
           "metal and punk, and the early 1990s the grunge and alternative wave led by Nirvana."),
    _genre("jazz", ["jazz"],
           "Jazz was born in New Orleans in the early 1900s in African American communities, blending blues, "
           "ragtime, brass-band marches and spirituals with improvisation. Louis Armstrong carried it to Chicago and "
           "New York in the 1920s, then came swing in the 1930s, bebop with Charlie Parker in the 1940s and the cool, "
           "modal sound of Miles Davis's Kind of Blue (1959).", not_=["jazz club*", "jazz hands"]),
    _genre("blues", ["blues", "delta blues", "the blues"],
           "The blues grew from the work songs, field hollers and spirituals of African Americans in the Deep South, "
           "especially the Mississippi Delta, around 1900. W. C. Handy, the 'Father of the Blues', published some of "
           "the first blues songs in 1912, and later Muddy Waters took it electric in Chicago, laying the ground for "
           "rock and roll.", not_=["rhythm and blues", "rhythm blues", "baby blues", "winter blues", "monday blues"]),
    _genre("hip_hop", ["hip hop", "rap music", "rap", "rapping", "breakdancing", "breakdance", "b boying"],
           "Hip-hop began at block parties in the Bronx, New York, in the 1970s. DJ Kool Herc's party at 1520 "
           "Sedgwick Avenue on August 11, 1973 is called its birthday: he looped the drum breaks of funk records "
           "while MCs rhymed over them. Grandmaster Flash and Afrika Bambaataa built on it, and the Sugarhill "
           "Gang's Rapper's Delight (1979) was the first big rap hit.", not_=["rap sheet*"]),
    _genre("country", ["country music", "country songs", "country genre", "country singers", "country western"],
           "Country music came from the rural South of the US, especially Appalachia, in the 1920s, mixing British "
           "and Irish folk ballads and fiddle tunes with blues and gospel. The 1927 Bristol Sessions recorded its "
           "first stars, Jimmie Rodgers and the Carter Family, and the Grand Ole Opry radio show, on the air since "
           "1925, made Nashville its capital."),
    _genre("reggae", ["reggae"],
           "Reggae came from Jamaica in the late 1960s, growing out of ska and rocksteady with a slower beat, a "
           "heavy bass line and the offbeat guitar 'skank'. Toots and the Maytals' Do the Reggay (1968) gave it its "
           "name, and Bob Marley and the Wailers made it famous worldwide in the 1970s.", not_=["roots reggae"]),
    _genre("ska", ["ska", "ska music", "rocksteady"],
           "Ska started in Jamaica in the late 1950s, mixing Caribbean mento and calypso with American rhythm and "
           "blues and jazz, with the guitar hitting the offbeat. The Skatalites and Prince Buster defined it, it "
           "slowed into rocksteady and then reggae, and England's 2 Tone bands like The Specials revived it around "
           "1979."),
    _genre("punk", ["punk", "punk rock", "punk music", "pop punk"],
           "Punk rock started in the mid-1970s in New York, with the Ramones at the club CBGB, and in London, with "
           "the Sex Pistols and The Clash. It was a fast, loud, stripped-down reaction against the long, polished "
           "rock of the time, with a do-it-yourself attitude: anyone could start a band with three chords."),
    _genre("metal", ["heavy metal", "metal music", "metal bands", "metal genre", "thrash metal"],
           "Heavy metal came out of Birmingham, England, around 1970, when Black Sabbath's first album made blues "
           "rock darker, louder and heavier, with Led Zeppelin and Deep Purple pushing the same way. Judas Priest "
           "and Iron Maiden shaped its sound in the late 1970s, and Metallica led the faster thrash metal of the "
           "1980s."),
    _genre("pop", ["pop music", "pop songs", "pop genre"],
           "Pop music, short for popular music, took its modern shape in the 1950s and 60s with rock and roll, "
           "Motown and the Beatles: songs built on catchy hooks and verse-chorus structure for radio and the "
           "charts. Michael Jackson, the King of Pop, and Madonna, the Queen of Pop, defined it in the 1980s."),
    _genre("rnb", ["rhythm and blues", "rhythm blues", "are b", "rnb", "r and b"],
           "Rhythm and blues was the name Billboard magazine gave African American popular music in 1949, replacing "
           "the old 'race records' label: jump blues, gospel-style vocals and a strong backbeat. It fed straight "
           "into rock and roll and soul, and modern R&B took shape in the 1980s and 90s with Whitney Houston, Boyz "
           "II Men and Mary J. Blige."),
    _genre("soul", ["soul music", "soul songs", "soul singers", "soul genre", "motown sound"],
           "Soul music grew out of gospel and rhythm and blues in the late 1950s and 60s, when Ray Charles and Sam "
           "Cooke brought church-style singing to secular songs. Detroit's Motown and Memphis's Stax were its great "
           "labels, with James Brown, Otis Redding and Aretha Franklin, the Queen of Soul, as its stars."),
    _genre("funk", ["funk", "funk music"],
           "Funk was born in the mid-1960s when James Brown put the stress on the first beat of the bar, 'the one', "
           "with tight, syncopated bass, guitar and horns, as on Papa's Got a Brand New Bag (1965). Sly and the "
           "Family Stone and George Clinton's Parliament-Funkadelic took it further in the 1970s, and hip-hop later "
           "sampled it endlessly."),
    _genre("disco", ["disco", "disco music"],
           "Disco began in New York nightclubs in the early 1970s, especially in Black, Latino and gay communities, "
           "with a steady four-on-the-floor beat around 120 BPM, lush strings and soulful vocals. Donna Summer and "
           "the Bee Gees, whose Saturday Night Fever soundtrack (1977) took it mainstream, were its biggest stars.",
           not_=["disco ball*"]),
    _genre("house", ["house music"],
           "House music started in Chicago in the early 1980s, named after the Warehouse club where DJ Frankie "
           "Knuckles mixed disco, soul and electronic beats. Producers used drum machines like the Roland TR-808 and "
           "909 for its steady four-on-the-floor pulse, and it spread to Europe's clubs by the late 1980s."),
    _genre("techno", ["techno", "techno music"],
           "Techno was created in Detroit in the mid-1980s by three friends known as the Belleville Three, Juan "
           "Atkins, Derrick May and Kevin Saunderson, who mixed electronic funk, European synth-pop like Kraftwerk "
           "and the city's industrial feel into machine-made dance music."),
    _genre("edm", ["edm", "electronic dance music", "electronic music", "dance music", "rave music", "raves"],
           "Electronic music goes back to synthesizer pioneers like Kraftwerk and Giorgio Moroder in the 1970s. "
           "Dance music grew from disco, Chicago house and Detroit techno in the 1980s, exploded with the UK rave "
           "scene around 1988, and the 'EDM' label took off in the US in the early 2010s with festival DJs like "
           "Avicii, David Guetta and Skrillex."),
    _genre("classical", ["classical music", "classical period", "classical era"],
           "Classical music, the tradition of Western art music, runs from medieval church chant to today and is "
           "usually split into periods: Baroque (1600 to 1750: Bach, Vivaldi, Handel), Classical (1750 to 1820: "
           "Haydn, Mozart, early Beethoven), Romantic (1820 to 1900: Chopin, Tchaikovsky, Brahms) and modern "
           "(Debussy, Stravinsky).", extra=["counts as", "count as", "periods", "eras", "time periods"]),
    _genre("opera", ["opera", "operas"],
           "Opera began in Florence, Italy, around 1600, when a group of musicians and poets tried to revive the "
           "sung drama of ancient Greece. Jacopo Peri's Dafne (1598) is the first known opera, and Monteverdi's "
           "L'Orfeo (1607) is the oldest still regularly performed.",
           not_=["opera house*", "browser", "soap opera*", "opera gx"]),
    _genre("gospel", ["gospel", "gospel music", "spirituals", "negro spirituals"],
           "Gospel music grew from African American spirituals, hymns and the call-and-response singing of Black "
           "churches in the American South. Thomas A. Dorsey, the 'Father of Gospel Music', blended it with the "
           "blues in Chicago in the 1930s, and Mahalia Jackson made it famous worldwide.",
           not_=["gospel of", "gospels", "the gospel truth"]),
    _genre("folk", ["folk music", "folk songs", "folk singers", "folk genre", "folk rock", "folk revival"],
           "Folk music is the traditional music of ordinary people, passed down by ear for generations, so every "
           "culture has its own. In the US, Woody Guthrie and Lead Belly shaped modern folk in the 1930s and 40s, "
           "and Pete Seeger, Joan Baez and Bob Dylan led the 1960s folk revival."),
    _genre("bluegrass", ["bluegrass", "bluegrass music"],
           "Bluegrass was born in the 1940s from Appalachian old-time music, when Kentucky-born mandolinist Bill "
           "Monroe and his band the Blue Grass Boys, named for the Bluegrass State, added fast tempos and solos. "
           "Earl Scruggs's three-finger banjo picking, after he joined in 1945, defined its sound."),
    _genre("kpop", ["k pop", "kpop", "korean pop"],
           "K-pop took shape in South Korea in the early 1990s, when Seo Taiji and Boys' 1992 debut mixed Korean pop "
           "with hip-hop and rock. Agencies like SM, YG and JYP then built the trainee idol system, and Psy's Gangnam "
           "Style (2012), BTS and BLACKPINK made it a global phenomenon."),
    _genre("salsa", ["salsa music", "salsa songs"],
           "Salsa music took shape in New York City in the 1960s and 70s, when Cuban and Puerto Rican musicians "
           "mixed Cuban son and mambo with jazz. The Fania Records label made it famous with stars like Celia Cruz, "
           "Hector Lavoe and Willie Colon, and Tito Puente was a key figure too."),
    _genre("reggaeton", ["reggaeton"],
           "Reggaeton was born in Puerto Rico in the 1990s, building on the Spanish-language reggae of Panama and "
           "Jamaican dancehall's dembow rhythm. Daddy Yankee's Gasolina (2004) took it worldwide, and Bad Bunny, J "
           "Balvin and Karol G lead it today."),
    _genre("grunge", ["grunge"],
           "Grunge came out of Seattle in the late 1980s, mixing punk's rawness with heavy metal's sludgy guitars. "
           "The local Sub Pop label signed early bands like Mudhoney and Soundgarden, and Nirvana's Nevermind (1991) "
           "and Pearl Jam's Ten made it the sound of the early 90s."),
    _genre("emo", ["emo", "emo music"],
           "Emo began in the Washington, D.C. hardcore punk scene in the mid-1980s with bands like Rites of Spring, "
           "whose more emotional songs earned the name 'emotional hardcore'. It went mainstream in the 2000s with "
           "Dashboard Confessional, My Chemical Romance and Fall Out Boy."),
    _genre("motown", ["motown"],
           "Motown is the Detroit record label Berry Gordy founded in 1959 with an $800 family loan. Its polished, "
           "catchy soul, billed as the Sound of Young America, gave the world the Supremes, Stevie Wonder, Marvin "
           "Gaye, the Temptations and the Jackson 5."),
    _genre("swing", ["swing music", "swing era", "big band music", "big band era", "big bands"],
           "Swing grew out of jazz in the early 1930s and ruled American popular music from about 1935 to 1945, "
           "played by big bands led by Benny Goodman, the King of Swing, Duke Ellington, Count Basie and Glenn "
           "Miller, with a bouncy, danceable beat for the jitterbug and Lindy Hop."),
    _genre("bossa_nova", ["bossa nova"],
           "Bossa nova was born in Rio de Janeiro in the late 1950s, when Joao Gilberto and Antonio Carlos Jobim "
           "slowed samba down and blended it with cool jazz. The Girl from Ipanema (1962) made it a worldwide hit."),
    _genre("samba", ["samba", "samba music"],
           "Samba developed in Rio de Janeiro in the early 1900s from the music and dance of Afro-Brazilian "
           "communities with roots in West Africa. Pelo Telefone (1917) was the first recorded samba, and it became "
           "the heartbeat of Rio's Carnival."),
    _genre("flamenco", ["flamenco"],
           "Flamenco comes from Andalusia in southern Spain, shaped over centuries by the Gitano (Romani) people "
           "with Moorish, Jewish and Andalusian influences. It combines singing (cante), guitar (toque), dance "
           "(baile) and handclaps (palmas), and UNESCO lists it as world heritage."),
    _genre("afrobeat", ["afrobeat", "afrobeats", "afro beats"],
           "Afrobeat was created in Nigeria in the late 1960s by Fela Kuti, who blended West African highlife and "
           "Yoruba rhythms with American funk and jazz. Afrobeats, with an s, is the newer West African pop of the "
           "2000s and 2010s led by Wizkid, Davido and Burna Boy."),
    _genre("dubstep", ["dubstep", "dub step"],
           "Dubstep came from south London in the early 2000s, growing out of UK garage, drum and bass and Jamaican "
           "dub, with half-time beats around 140 BPM and deep wobbling bass. Skrillex brought a heavier, louder "
           "version to the US around 2010."),
    _genre("trap", ["trap music", "trap beats", "trap rap", "trap genre"],
           "Trap came from the Southern US, especially Atlanta, in the early 2000s; a 'trap' was slang for a drug "
           "house. T.I., Gucci Mane and Young Jeezy made it, and its booming 808 bass and rapid hi-hats now shape "
           "much of pop and hip-hop."),
    _genre("calypso", ["calypso"],
           "Calypso began in Trinidad and Tobago in the early 1900s, rooted in the songs of enslaved West Africans "
           "and sung in Carnival tents as witty social commentary. Harry Belafonte's 1956 album Calypso was the "
           "first LP to sell a million copies."),
    _genre("mariachi", ["mariachi", "mariachis"],
           "Mariachi comes from western Mexico, especially Jalisco, in the 1800s: violins, trumpets, guitars, the "
           "deep guitarron and the vihuela, played in charro suits. UNESCO listed it as world heritage in 2011."),
    _genre("doo_wop", ["doo wop"],
           "Doo-wop came from African American vocal groups singing on street corners in cities like New York and "
           "Philadelphia in the 1940s and 50s, with smooth harmonies and nonsense syllables like 'doo-wop'. The "
           "Platters, the Drifters and Frankie Lymon and the Teenagers were its stars."),
    _genre("lofi", ["lo fi", "lofi", "lo fi hip hop", "chillhop"],
           "Lo-fi hip-hop took off on YouTube in the 2010s with nonstop study streams like Lofi Girl, built on the "
           "jazzy, dusty beats of producers like Nujabes and J Dilla."),
    # ---- where to start
    {"id": "music.origins.history_start",
     "any": ["music history", "history of music", "musical history"],
     "also": [["start", "begin", "learn*", "interested", "where", "books", "course*", "resources", "overview",
               "tell me", "explain", "summary", "introduction"]],
     "ask": "",
     "weight": 0.12,  # over hobby_talk's start-an-instrument cell (0.68), which "where should I start" reaches
     "answers": ["A good way in is to follow the big eras: medieval chant, then Baroque (Bach, Vivaldi), Classical "
                 "(Haydn, Mozart), Romantic (Beethoven, Chopin, Tchaikovsky) and the 20th century's jazz, blues, rock "
                 "and roll, hip-hop and electronic music. Listen to one famous piece from each, and Ted Gioia's book "
                 "Music: A Subversive History tells the whole story."]},
    # ---- counting notes
    {"id": "music.theory.octave_notes",
     "any": ["octave", "octaves", "notes in music", "musical notes", "music notes", "musical alphabet",
             "notes are there", "different notes"],
     "also": [["how many"]],
     "not": ["piano have", "piano has", "keys on a piano", "keys does a piano"],
     "ask": "",
     "answers": ["An octave holds 12 different notes, the seven white and five black keys on a piano, before the "
                 "pattern repeats. Their letter names are just A to G, with sharps and flats in between, and a major "
                 "scale uses eight of them counting the top note, which is where 'octave' (eighth) comes from."]},
    # ---- titles
    _title("king_of_pop", ["king of pop"],
           "Michael Jackson is the King of Pop. His Thriller (1982) is the best-selling album of all time, and the "
           "moonwalk and videos like Billie Jean changed pop for good."),
    _title("queen_of_pop", ["queen of pop"],
           "Madonna is the Queen of Pop: since her 1983 debut she has sold over 300 million records, with hits like "
           "Like a Virgin, Vogue and Hung Up."),
    _title("king_of_rock_and_roll", ["king of rock and roll", "king of rock n roll", "king of rock roll",
                                     "king of rock"],
           "Elvis Presley is the King of Rock and Roll. From Heartbreak Hotel in 1956, his hip-shaking shows and hits "
           "like Hound Dog and Jailhouse Rock made rock and roll a worldwide craze."),
    _title("father_of_rock_and_roll", ["father of rock and roll", "father of rock n roll", "father of rock roll"],
           "Chuck Berry is often called the father of rock and roll: Maybellene (1955) and Johnny B. Goode set its "
           "guitar sound and teenage themes. Sister Rosetta Tharpe is called its godmother."),
    _title("godmother_of_rock_and_roll", ["godmother of rock and roll", "godmother of rock n roll",
                                          "godmother of rock"],
           "Sister Rosetta Tharpe is the Godmother of Rock and Roll: in the 1930s and 40s her distorted electric "
           "guitar on gospel songs like Strange Things Happening Every Day inspired Elvis, Chuck Berry and Little "
           "Richard."),
    _title("queen_of_soul", ["queen of soul"],
           "Aretha Franklin is the Queen of Soul, famous for Respect (1967), Natural Woman and Think. In 1987 she "
           "became the first woman inducted into the Rock and Roll Hall of Fame."),
    _title("godfather_of_soul", ["godfather of soul"],
           "James Brown is the Godfather of Soul. From the late 1950s to the 70s, with hits like Papa's Got a Brand "
           "New Bag and I Got You (I Feel Good), he shaped soul and funk and laid the rhythmic ground hip-hop later "
           "sampled."),
    _title("father_of_the_blues", ["father of the blues", "father of blues"],
           "W. C. Handy is known as the Father of the Blues. He didn't invent the style, but he published some of the "
           "first blues songs, The Memphis Blues (1912) and St. Louis Blues (1914), and made them famous."),
    _title("king_of_the_blues", ["king of the blues", "king of blues"],
           "B.B. King is the King of the Blues, known for the singing tone of his guitar, Lucille, and hits like The "
           "Thrill Is Gone (1969)."),
    _title("king_of_reggae", ["king of reggae"],
           "Bob Marley is the King of Reggae. With the Wailers he took reggae worldwide with songs like No Woman, No "
           "Cry, One Love and Redemption Song, and his Legend is the best-selling reggae album ever."),
    _title("father_of_hip_hop", ["father of hip hop"],
           "DJ Kool Herc is called the father of hip-hop: at a Bronx block party on August 11, 1973 he looped the "
           "drum breaks of funk records, the beat MCs began rapping over."),
    _title("king_of_swing", ["king of swing"],
           "Benny Goodman, the clarinetist and bandleader, was the King of Swing; his 1938 Carnegie Hall concert "
           "helped bring jazz into the concert hall."),
    _title("queen_of_jazz", ["queen of jazz", "first lady of song"],
           "Ella Fitzgerald, the First Lady of Song and Queen of Jazz, is famous for her pure tone and scat singing, "
           "and she won 13 Grammy Awards."),
    _title("queen_of_disco", ["queen of disco"],
           "Donna Summer is the Queen of Disco, with hits like I Feel Love (1977), Hot Stuff and Last Dance."),
    _title("father_of_country", ["father of country music", "father of country"],
           "Jimmie Rodgers is called the Father of Country Music: recorded at the 1927 Bristol Sessions, his blue "
           "yodels made him its first star."),
    _title("king_of_country", ["king of country", "king of country music"],
           "George Strait is known as the King of Country, with 60 number-one hits, more than any other artist in "
           "any genre."),
    _title("father_of_bluegrass", ["father of bluegrass"],
           "Bill Monroe is the Father of Bluegrass: his band, the Blue Grass Boys, named for his home state of "
           "Kentucky, gave the style its name in the 1940s."),
    _title("father_of_gospel", ["father of gospel", "father of gospel music"],
           "Thomas A. Dorsey is the Father of Gospel Music: in 1930s Chicago he blended the blues with church music "
           "and wrote Take My Hand, Precious Lord."),
    _title("queen_of_salsa", ["queen of salsa"],
           "Celia Cruz is the Queen of Salsa, the Cuban singer famous for her cry of 'Azucar!' and hits like La Vida "
           "Es Un Carnaval."),
    _title("godfather_of_punk", ["godfather of punk"],
           "Iggy Pop is called the Godfather of Punk: his wild shows with the Stooges in the late 1960s, on songs like "
           "I Wanna Be Your Dog, inspired the Ramones and the Sex Pistols."),
    _title("waltz_king", ["waltz king", "king of the waltz", "king of waltz"],
           "Johann Strauss II, the Waltz King, wrote over 500 dance pieces in 19th-century Vienna, including The Blue "
           "Danube."),
    _title("father_of_the_symphony", ["father of the symphony"],
           "Joseph Haydn is called the Father of the Symphony: he wrote 104 of them and shaped the four-movement form "
           "Mozart and Beethoven built on."),
    # ---- instruments
    _instrument("piano", ["piano", "pianos", "pianoforte"],
                "The piano was invented by Bartolomeo Cristofori in Florence, Italy, around 1700. He called it the "
                "gravicembalo col piano e forte, a harpsichord that could play soft and loud, because its hammers "
                "strike the strings instead of plucking them."),
    _instrument("violin", ["violin", "violins", "fiddle"],
                "The violin appeared in northern Italy in the early 1500s, and Andrea Amati of Cremona made the "
                "earliest ones that survive, from the 1560s. Later Cremona makers, Antonio Stradivari and Giuseppe "
                "Guarneri, perfected it around 1700."),
    _instrument("electric_guitar", ["electric guitar", "electric guitars"],
                "The first commercial electric guitar was the 'Frying Pan', a lap steel George Beauchamp and Adolph "
                "Rickenbacker built in 1931 and 1932. Leo Fender's Telecaster, launched in 1950 as the Broadcaster, "
                "was the first mass-produced solid body, followed by the Gibson Les Paul (1952) and the Fender "
                "Stratocaster (1954)."),
    _instrument("guitar", ["guitar", "guitars", "acoustic guitar", "classical guitar"],
                "The guitar descends from older plucked instruments like the lute, the vihuela and the baroque "
                "guitar of 15th to 17th-century Spain. Spanish maker Antonio de Torres gave the classical guitar its "
                "modern shape in the 1850s, and steel-string acoustics took off in the US in the early 1900s.",
                not_=["electric", "bass guitar*"]),
    _instrument("saxophone", ["saxophone", "saxophones", "sax"],
                "Belgian instrument maker Adolphe Sax invented the saxophone in the early 1840s and patented it in "
                "1846. It's made of brass but counts as a woodwind because it uses a reed."),
    _instrument("drums", ["drum kit", "drum set", "drums", "drum"],
                "Drums are among the oldest instruments, dating back at least 6,000 years. The modern drum kit came "
                "together in New Orleans and other US cities around 1900, when one drummer began playing bass drum, "
                "snare and cymbals at once, and William F. Ludwig's bass drum pedal (1909) made it practical.",
                not_=["ear", "ears", "ear drum*", "eardrum*", "oil drum*", "drum brake*"]),
    _instrument("ukulele", ["ukulele", "ukuleles", "uke"],
                "The ukulele was developed in Hawaii in the 1880s from the machete, a small guitar Portuguese "
                "immigrants brought from Madeira in 1879. Cabinet makers Manuel Nunes, Augusto Dias and Jose do "
                "Espirito Santo built the first ones, and King Kalakaua made it popular."),
    _instrument("synthesizer", ["synthesizer", "synthesizers", "synth", "synths", "moog"],
                "Robert Moog introduced the first commercial modular synthesizer in 1964, and his portable Minimoog "
                "(1970) put synths on stage; earlier electronic instruments like the theremin (1920) came first. The "
                "Yamaha DX7 (1983) made digital synths everywhere."),
    _instrument("trumpet", ["trumpet", "trumpets"],
                "Trumpets are ancient: two were found in Tutankhamun's tomb, about 3,300 years old. The modern valved "
                "trumpet came in the 1810s, when Heinrich Stolzel and Friedrich Bluhmel in Germany added valves so it "
                "could play every note."),
    _instrument("clarinet", ["clarinet", "clarinets"],
                "The clarinet was invented by Johann Christoph Denner in Nuremberg, Germany, around 1700, by "
                "improving an earlier single-reed instrument called the chalumeau."),
    _instrument("cello", ["cello", "cellos"],
                "The cello emerged in northern Italy in the early 1500s alongside the violin; Andrea Amati of "
                "Cremona built some of the earliest, and Stradivari settled its modern size around 1700."),
    _instrument("harmonica", ["harmonica", "harmonicas"],
                "The harmonica was invented in Germany in the early 1820s, usually credited to Christian Friedrich "
                "Buschmann, and clockmaker Matthias Hohner began mass-producing it in 1857, which made it cheap and "
                "popular worldwide."),
    _instrument("accordion", ["accordion", "accordions"],
                "The accordion was patented by Cyrill Demian in Vienna in 1829, building on earlier free-reed "
                "instruments, and it spread quickly through European folk music."),
    _instrument("flute", ["flute", "flutes"],
                "Flutes are the oldest known instruments: ones carved from bird bone and mammoth ivory found in caves "
                "in southern Germany are about 40,000 years old. The modern metal flute with keys was designed by "
                "Theobald Boehm in the 1840s.", not_=["champagne flute*"]),
    _instrument("harp", ["harp", "harps"],
                "Harps are among the oldest instruments, pictured in Mesopotamian and Egyptian art from about 3000 "
                "BC. The modern pedal harp, which can play in every key, was developed in France in the early 1800s "
                "by Sebastien Erard."),
    _instrument("banjo", ["banjo", "banjos"],
                "The banjo came from West African gourd lutes brought to the Americas by enslaved Africans in the "
                "1600s and 1700s, and it became a staple of American folk, old-time and bluegrass music."),
]
