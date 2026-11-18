"""Who a famous musician is and why they matter, for "Why is Taylor Swift so famous?", "Who was Bob
Marley?", "Why were the Beatles so influential?", "What is Elvis known for?", "Tell me about Mozart"
(task #687). Before this, all of these got the bare fallback.

One row per artist: (names, names that are also ordinary words, extra `not` words, answer). Names are
whole-word phrases of the normalized text, plus their possessives ("mozart's" is one word there).
Ordinary-word names (Queen, Prince, Nirvana, U2) need a music word as well, in their own entry.
An artist's songs are `artist_songs.py`, similar artists `modules/music_similar.py`, and tickets,
tours, relationships and deaths are other asks, so those words are in _NOT."""

# What a who-is or why-famous ask says. "the king" is for "Why is Elvis called the King?".
_FAME = ["famous", "fame", "popular", "popularity", "influential", "influence", "influenced", "important",
         "iconic", "icon", "legend", "legendary", "so big", "big deal", "special", "so great", "such a great",
         "great band", "best band", "so good",
         "genius", "known for", "remembered", "significance", "significant", "successful", "success", "impact",
         "changed music", "revolution*", "the hype", "hyped", "obsessed", "everyone loves", "everybody loves",
         "people love", "why do people love", "why does everyone love", "why do people like",
         "why does everyone like", "who is", "who was", "who were", "who are", "tell me about", "know about",
         "heard of", "greatest", "best ever", "of all time", "goat", "superstar", "household name",
         "rise to fame", "claim to fame", "the king", "a big deal", "so loved", "well known", "matter"]

_NOT = ["song", "songs", "album", "albums", "lyric*", "track", "tracks", "hits", "playlist*", "setlist*",
        "ticket*", "tour", "tours", "touring", "concert*", "similar", "sound like", "sounds like",
        "artists like", "bands like", "singers like", "music like", "more like", "like her", "like him",
        "like them", "who else", "net worth", "how rich", "so rich", "how old", "married", "marry", "wife",
        "husband", "boyfriend", "girlfriend", "dating", "divorc*", "pregnan*", "die", "died", "death", "dead",
        "killed", "murder*", "learn*", "chords", "tabs", "sheet music", "how to play", "cover", "covers",
        "karaoke", "costume*", "dress up", "dressed up", "outfit*", "halloween", "themed", "better", "vs",
        "versus", "compare*", "difference", "who influenced", "influenced by", "inspired by",
        "biggest influence", "influences", "break up", "broke up", "split up", "breakup", "reunion",
        "reunite*", "merch", "perfume", "tattoo*", "biopic", "documentary", "movie", "film", "poster*", "gift*",
        "present", "cake"]

# A second gate for names that are also ordinary words.
_MUSIC = ["band", "bands", "singer", "singers", "sing", "sings", "sang", "singing", "music", "musician",
          "musicians", "musical", "rock", "rapper", "rap", "artist", "pop star", "rock star", "popstar", "guitarist",
          "frontman", "lead singer", "freddie mercury", "purple rain", "bono", "kurt cobain", "grunge"]

_ROWS = [
    # ---- pop
    (["taylor swift"], [], [],
     "Taylor Swift is an American singer-songwriter, famous above all for writing her own songs, often about "
     "her own life, which makes fans feel they know her. She moved from country (Love Story) to pop (1989, "
     "Shake It Off) to indie folk (Folklore), is the only artist to win the Grammy for Album of the Year four "
     "times, and her Eras Tour was the first ever to gross over $2 billion."),
    (["michael jackson"], [], [],
     "Michael Jackson (1958-2009), the King of Pop, started as a child star in the Jackson 5 and went on to "
     "make Thriller (1982), the best-selling album of all time. His videos for Billie Jean, Beat It and "
     "Thriller turned music videos into short films, and his dancing, from the moonwalk to the Smooth "
     "Criminal lean, influenced generations of performers."),
    (["madonna"], [], ["virgin mary", "painting*", "statue*", "renaissance", "raphael", "church"],
     "Madonna is an American singer known as the Queen of Pop, famous for reinventing her look and sound in "
     "every era, from Like a Virgin and Material Girl to Vogue and Hung Up, with videos and shows that pushed "
     "boundaries. Guinness lists her as the best-selling female recording artist of all time."),
    (["beyonce", "beyonc"], [], [],
     "Beyonce is an American singer and performer who first found fame in Destiny's Child, then went solo "
     "with hits like Crazy in Love, Single Ladies and Halo. She's famous for powerhouse vocals, precisely "
     "choreographed live shows and visual albums like Lemonade, and she holds the record for the most Grammy "
     "wins of anyone."),
    (["whitney houston"], [], [],
     "Whitney Houston (1963-2012) was an American singer called The Voice, famous for soaring vocals on I "
     "Will Always Love You, I Wanna Dance with Somebody and Greatest Love of All. She had a record seven US "
     "number ones in a row, and The Bodyguard, her film, has one of the best-selling soundtracks ever."),
    (["mariah carey"], [], [],
     "Mariah Carey is an American singer famous for her five-octave range and whistle notes, with 19 US "
     "number-one singles, the most of any solo artist, from Vision of Love and Hero to We Belong Together. "
     "All I Want for Christmas Is You climbs back to the top of the charts almost every December."),
    (["rihanna"], [], [],
     "Rihanna is a singer from Barbados who became one of the best-selling artists of the 2000s and 2010s, "
     "with 14 US number ones like Umbrella, We Found Love, Diamonds and Work. Her Fenty Beauty makeup line, "
     "made for every skin tone, also turned her into a billionaire."),
    (["adele"], [], [],
     "Adele is an English singer famous for her powerful, soulful voice and heartbreak ballads like Someone "
     "Like You, Rolling in the Deep, Hello and Easy on Me. Her albums are named after her age when she made "
     "them (19, 21, 25 and 30), and 21 is one of the best-selling albums of the century."),
    (["ed sheeran"], [], [],
     "Ed Sheeran is an English singer-songwriter known for heartfelt pop like Shape of You, Perfect, Thinking "
     "Out Loud and The A Team, which he often plays alone on stage with an acoustic guitar and a loop pedal. "
     "His Divide Tour was the highest-grossing tour ever at the time, and his albums are named after maths "
     "symbols."),
    (["billie eilish"], [], [],
     "Billie Eilish is an American singer who became a star as a teenager with songs she made with her "
     "brother Finneas in their bedroom, like Ocean Eyes and Bad Guy. Her whispery vocals and dark, minimal "
     "pop made her the youngest artist to win all four main Grammys in one night, in 2020, and she has won "
     "two Oscars, for her Bond and Barbie songs."),
    (["lady gaga"], [], [],
     "Lady Gaga is an American singer and actress who broke out in 2008 with Just Dance and Poker Face, "
     "famous for bold costumes like the meat dress and theatrical shows. She's also a strong singer and "
     "pianist who recorded jazz with Tony Bennett and won an Oscar for Shallow from A Star Is Born."),
    (["ariana grande"], [], [],
     "Ariana Grande is an American singer and actress who started on Nickelodeon's Victorious and became a "
     "pop star thanks to her four-octave voice and hits like Problem, Thank U, Next and 7 Rings. She also "
     "played Glinda in the Wicked films."),
    (["justin bieber"], [], [],
     "Justin Bieber is a Canadian singer who was discovered at 13 through his YouTube cover videos and became "
     "a teen idol with Baby in 2010. He grew into an adult pop and R&B star with Sorry, Love Yourself and "
     "Peaches, and his fans call themselves Beliebers."),
    (["harry styles"], [], [],
     "Harry Styles is an English singer who found fame in One Direction, then went solo with a 70s-rock "
     "flavored sound and hits like Sign of the Times, Watermelon Sugar and As It Was, which spent 15 weeks at "
     "number one in the US. His playful, gender-fluid fashion also made him a style icon."),
    (["one direction"], [], [],
     "One Direction were the British-Irish boy band of Harry Styles, Niall Horan, Liam Payne, Louis "
     "Tomlinson and Zayn Malik, put together on The X Factor in 2010. What Makes You Beautiful and Story of "
     "My Life made them the biggest boy band of the 2010s before their 2016 break, and most of them went on "
     "to solo careers."),
    (["the weeknd"], [], [],
     "The Weeknd (Abel Tesfaye) is a Canadian singer known for dark, 80s-flavored R&B and pop, including "
     "Blinding Lights, the most-streamed song in Spotify history, plus Starboy, Can't Feel My Face and Save "
     "Your Tears. He headlined the 2021 Super Bowl halftime show."),
    (["celine dion"], [], [],
     "Celine Dion is a Canadian singer from Quebec with a famously powerful voice, best known for My Heart "
     "Will Go On from Titanic, The Power of Love and Because You Loved Me. She's one of the best-selling "
     "artists ever and ran two hugely successful Las Vegas residencies."),
    (["elton john"], [], [],
     "Elton John is an English singer, pianist and composer who, with lyricist Bernie Taupin, wrote hits like "
     "Your Song, Rocket Man, Tiny Dancer and Candle in the Wind. He's famous for his flamboyant glasses and "
     "costumes and piano showmanship, has sold over 300 million records, and his farewell tour was one of "
     "the highest-grossing ever."),
    (["abba"], [], [],
     "ABBA were the Swedish pop group of Agnetha, Bjorn, Benny and Anni-Frid, who won Eurovision in 1974 with "
     "Waterloo and went on to make perfectly crafted hits like Dancing Queen, Mamma Mia and The Winner Takes "
     "It All. Their music lives on in the Mamma Mia! musical and films and the ABBA Voyage avatar show in "
     "London."),
    (["bad bunny"], [], [],
     "Bad Bunny is a Puerto Rican rapper and singer who took reggaeton and Latin trap to the whole world "
     "while singing almost entirely in Spanish, with hits like Dakiti, Me Porto Bonito and Titi Me Pregunto. "
     "He was Spotify's most-streamed artist worldwide three years running, from 2020 to 2022."),
    # ---- rock
    (["beatles"], [], [],
     "The Beatles were the Liverpool band of John Lennon, Paul McCartney, George Harrison and Ringo Starr, "
     "and they changed pop music in just eight years, 1962 to 1970. They wrote their own songs, which was "
     "rare then, kept reinventing their sound from I Want to Hold Your Hand to the studio experiments of "
     "Revolver and Sgt. Pepper's, and set off Beatlemania and the British Invasion. They're still the "
     "best-selling band of all time."),
    (["john lennon"], [], [],
     "John Lennon (1940-1980) was a founder of the Beatles who wrote most of their songs with Paul "
     "McCartney, from Help! to Strawberry Fields Forever. On his own he wrote Imagine, and with Yoko Ono he "
     "became a famous campaigner for peace."),
    (["paul mccartney"], [], [],
     "Paul McCartney is the Beatles' bass player and, with John Lennon, their main songwriter: he wrote "
     "Yesterday, Hey Jude and Let It Be, then led Wings in the 1970s. Guinness calls him the most successful "
     "songwriter and recording artist in popular music, and he's still touring in his 80s."),
    (["elvis", "elvis presley"], [], ["costello"],
     "Elvis Presley (1935-1977) was the King of Rock and Roll: in the mid-1950s he blended rhythm and blues, "
     "country and gospel and brought rock and roll to mainstream America, with a voice and hip-shaking moves "
     "that thrilled teenagers and shocked their parents. Heartbreak Hotel, Hound Dog and Jailhouse Rock made "
     "him a superstar, and he's one of the best-selling solo artists in history."),
    (["rolling stones"], [], [],
     "The Rolling Stones are the English rock band of Mick Jagger and Keith Richards, formed in 1962 as the "
     "bluesy bad boys to the Beatles' clean-cut image, with (I Can't Get No) Satisfaction, Paint It Black "
     "and Start Me Up. More than 60 years on they still tour, one of the longest-running and highest-grossing "
     "live acts ever."),
    (["led zeppelin"], [], [],
     "Led Zeppelin were the English band of Robert Plant, Jimmy Page, John Paul Jones and John Bonham, who "
     "helped invent hard rock and heavy metal between 1968 and 1980 with blues-based guitar riffs, Plant's "
     "wailing vocals and Bonham's thunderous drums. Stairway to Heaven, Whole Lotta Love and Kashmir are "
     "rock classics."),
    (["pink floyd"], [], [],
     "Pink Floyd were the English band known for psychedelic and progressive rock concept albums, above all "
     "The Dark Side of the Moon (1973), which stayed on the Billboard 200 for more than 900 weeks, and The "
     "Wall. David Gilmour's guitar, Roger Waters' lyrics about madness, war and alienation, and their huge "
     "light shows made them one of the best-selling bands ever."),
    (["freddie mercury"], [], [],
     "Freddie Mercury (1946-1991) was the lead singer of Queen and one of rock's greatest voices and "
     "showmen, with a huge vocal range and a flamboyant stage presence. He wrote Bohemian Rhapsody, Somebody "
     "to Love, We Are the Champions and Don't Stop Me Now, and Queen's 1985 Live Aid set is often called the "
     "best live performance in rock history."),
    ([], ["queen"], ["elizabeth", "victoria", "england", "british", "royal*", "monarch*", "king", "chess", "bee",
                     "bees", "ant", "ants", "prom", "drama", "beauty", "of hearts", "of scots", "cleopatra"],
     "Queen were the British rock band of Freddie Mercury, Brian May, Roger Taylor and John Deacon, loved for "
     "Mercury's huge voice and showmanship and songs that still fill stadiums: Bohemian Rhapsody, We Will "
     "Rock You, We Are the Champions and Don't Stop Me Now. Their 20-minute set at Live Aid in 1985 is often "
     "called the greatest live performance in rock history."),
    # The Buddhist sense never comes with a fame word, but its own words keep it out anyway.
    (["nirvana", "kurt cobain"], [], ["buddhis*", "hindu*", "enlighten*", "meditat*", "karma", "religion*",
                                      "heaven", "reach", "achieve", "attain*", "state of"],
     "Nirvana were the Seattle grunge band of Kurt Cobain, Krist Novoselic and Dave Grohl, and their 1991 "
     "album Nevermind, with Smells Like Teen Spirit, pushed alternative rock into the mainstream almost "
     "overnight, knocking Michael Jackson off the top of the US album chart. Cobain's raw songs about "
     "alienation made him the voice of a generation."),
    ([], ["u2"], ["spy plane*", "aircraft", "plane", "planes", "rna"],
     "U2 are the Irish rock band of Bono, the Edge, Adam Clayton and Larry Mullen Jr., known for soaring "
     "anthems like With or Without You, One and Where the Streets Have No Name, the Edge's echoing guitar and "
     "Bono's activism. Their 360 tour was the highest-grossing tour ever at the time, and they've won 22 "
     "Grammys."),
    (["coldplay"], [], [],
     "Coldplay are the British band of singer Chris Martin, known for big, emotional piano and guitar anthems "
     "like Yellow, The Scientist, Fix You, Viva la Vida and A Sky Full of Stars. Their Music of the Spheres "
     "tour, where every fan gets a light-up wristband, is one of the biggest tours ever."),
    (["jimi hendrix"], [], [],
     "Jimi Hendrix (1942-1970) is often called the greatest rock guitarist of all time: he made feedback, "
     "distortion and the wah-wah pedal part of the music and played with his teeth or behind his back. "
     "Purple Haze, Voodoo Child and his All Along the Watchtower are classics, and his Star-Spangled Banner "
     "at Woodstock in 1969 is legendary, all from a career of only four years."),
    (["david bowie"], [], [],
     "David Bowie (1947-2016) was an English singer famous for constantly reinventing himself, from the "
     "astronaut Major Tom of Space Oddity to the glam-rock alien Ziggy Stardust and the dance hits Let's "
     "Dance and Under Pressure, with Queen. He mixed rock, soul and electronic music with art and fashion and "
     "inspired generations of artists."),
    (["bruce springsteen"], [], [],
     "Bruce Springsteen, the Boss, is a New Jersey rocker famous for songs about working-class American "
     "lives, like Born to Run, Thunder Road, Born in the U.S.A. and Dancing in the Dark. With the E Street "
     "Band he plays marathon three-hour concerts, and he has won 20 Grammys and an Oscar."),
    (["bob dylan"], [], [],
     "Bob Dylan is an American singer-songwriter who turned folk and rock lyrics into poetry, with protest "
     "songs like Blowin' in the Wind and The Times They Are a-Changin' and then Like a Rolling Stone. Going "
     "electric in 1965 shocked folk fans and reshaped rock, and in 2016 he became the first musician to win "
     "the Nobel Prize in Literature."),
    ([], ["prince"], ["harry", "william", "charles", "george", "louis", "philip", "andrew", "edward", "royal*",
                      "of wales", "little prince", "fresh prince", "prince charming", "persia", "egypt",
                      "machiavelli", "crown", "disney", "frog"],
     "Prince (1958-2016) was a singer, songwriter and virtuoso from Minneapolis who played most of the "
     "instruments on his own records. He blended funk, rock, pop and R&B into Purple Rain, When Doves Cry, "
     "Kiss and Little Red Corvette, and his flamboyant style and guitar playing, like his 2007 Super Bowl "
     "show in the pouring rain, are legendary."),
    # ---- soul, jazz, country, reggae
    (["bob marley"], [], [],
     "Bob Marley (1945-1981) was the Jamaican singer-songwriter who took reggae to the whole world, with "
     "songs like One Love, No Woman No Cry, Redemption Song and Three Little Birds. His messages of peace, "
     "unity and standing up to oppression, rooted in his Rastafarian faith, made him a global symbol of "
     "freedom, and his best-of album Legend is the best-selling reggae album ever."),
    (["aretha franklin"], [], [],
     "Aretha Franklin (1942-2018) was the Queen of Soul, a gospel-trained singer and pianist whose voice "
     "powered Respect, (You Make Me Feel Like) A Natural Woman and Chain of Fools. Respect became an anthem "
     "of the civil rights and women's movements, and in 1987 she was the first woman inducted into the Rock "
     "and Roll Hall of Fame."),
    (["stevie wonder"], [], [],
     "Stevie Wonder is an American singer, songwriter and multi-instrumentalist, blind since infancy, who "
     "signed to Motown at 11 and had his first number one at 13. His 1970s albums like Innervisions and Songs "
     "in the Key of Life gave the world Superstition, Sir Duke and Isn't She Lovely, and he has won 25 "
     "Grammys."),
    (["ray charles"], [], [],
     "Ray Charles (1930-2004) was a blind American singer and pianist, nicknamed the Genius, who helped "
     "create soul music by mixing gospel with rhythm and blues on I Got a Woman and What'd I Say. His "
     "versions of Georgia on My Mind and Hit the Road Jack and his country albums made him a star across "
     "genres."),
    (["louis armstrong"], [], [],
     "Louis Armstrong (1901-1971) was a New Orleans trumpeter and singer, nicknamed Satchmo, whose brilliant "
     "improvised solos in the 1920s made jazz a soloist's art. His gravelly voice and joyful style gave the "
     "world What a Wonderful World and Hello, Dolly!, and he made scat singing popular."),
    (["frank sinatra"], [], [],
     "Frank Sinatra (1915-1998) was an American singer and actor, nicknamed Ol' Blue Eyes, famous for his "
     "smooth, conversational way with standards like My Way, Fly Me to the Moon, New York, New York and "
     "Strangers in the Night. He was the first teen idol in the 1940s and won an Oscar for acting in From "
     "Here to Eternity."),
    (["johnny cash"], [], [],
     "Johnny Cash (1932-2003), the Man in Black, was a country singer with a deep baritone and songs about "
     "trains, prisons, love and redemption, like I Walk the Line, Ring of Fire and Folsom Prison Blues. His "
     "concerts inside Folsom and San Quentin prisons, his rebel image and his late cover of Hurt made him a "
     "hero to rock and country fans alike."),
    (["dolly parton"], [], [],
     "Dolly Parton is a country singer-songwriter from the Smoky Mountains of Tennessee, loved for her big "
     "voice, humor and songs like Jolene, 9 to 5 and Coat of Many Colors, and she wrote I Will Always Love "
     "You. Her Imagination Library has mailed more than 200 million free books to children, and she runs the "
     "Dollywood theme park."),
    # ---- hip-hop
    (["eminem", "slim shady", "marshall mathers"], [], [],
     "Eminem is a Detroit rapper famous for fast, intricate rhymes and dark, funny, confessional lyrics, "
     "often as his alter ego Slim Shady. Discovered by Dr. Dre, he became one of the best-selling artists of "
     "all time, and Lose Yourself, from his film 8 Mile, was the first rap song to win the Oscar for Best "
     "Original Song."),
    (["tupac", "2pac", "tupac shakur"], [], [],
     "Tupac Shakur (1971-1996) was a rapper and actor whose songs mixed street life with social commentary "
     "and tenderness, like Dear Mama, Changes, California Love and Keep Ya Head Up. He's one of the "
     "best-selling rappers ever, and losing him at 25, at the height of the East Coast vs West Coast feud, "
     "turned him into a legend."),
    (["biggie", "biggie smalls", "notorious b i g", "notorious big"], [], [],
     "The Notorious B.I.G., or Biggie Smalls (1972-1997), was a Brooklyn rapper famous for his effortless "
     "flow and vivid storytelling on Juicy, Big Poppa and Hypnotize. His album Ready to Die made Bad Boy "
     "Records the center of East Coast rap, and he's still ranked among the greatest rappers ever."),
    (["kendrick lamar"], [], [],
     "Kendrick Lamar is a rapper from Compton, California, widely seen as the best of his generation for "
     "dense, personal concept albums like good kid, m.A.A.d city, To Pimp a Butterfly and DAMN., which won "
     "the 2018 Pulitzer Prize for Music, a first for a non-classical, non-jazz work. His 2024 hit Not Like Us "
     "led to the 2025 Super Bowl halftime show."),
    (["drake"], [], ["francis", "duck*", "explorer", "sailor", "pirate*"],
     "Drake is a Canadian rapper and singer from Toronto who blends hip-hop with moody R&B, with hits like "
     "Hotline Bling, God's Plan and One Dance. He's one of the most-streamed artists in history and has more "
     "Billboard Hot 100 entries than anyone else."),
    # ---- classical
    (["mozart", "wolfgang amadeus mozart"], [], [],
     "Wolfgang Amadeus Mozart (1756-1791) was an Austrian composer and one of history's greatest child "
     "prodigies: he composed from age 5 and toured Europe's royal courts as a boy. In just 35 years he wrote "
     "more than 600 works, including the operas The Marriage of Figaro and The Magic Flute, 41 symphonies "
     "and Eine kleine Nachtmusik, loved for their perfect, singing melodies."),
    (["beethoven", "ludwig van beethoven"], [], [],
     "Ludwig van Beethoven (1770-1827) was a German composer who bridged the Classical and Romantic eras: "
     "his nine symphonies, like the Fifth with its da-da-da-DUM opening and the Ninth with the Ode to Joy, "
     "made music more personal and dramatic. Even more remarkable, he kept writing masterpieces after going "
     "almost completely deaf, and couldn't hear the crowd cheering at the Ninth's premiere in 1824."),
    (["bach", "johann sebastian bach"], [], [],
     "Johann Sebastian Bach (1685-1750) was a German Baroque composer and organist, revered as the master of "
     "counterpoint, weaving several melodies together at once. His Brandenburg Concertos, Toccata and Fugue "
     "in D minor, Goldberg Variations and St Matthew Passion are cornerstones of classical music, and "
     "composers from Mozart to Chopin studied him closely."),
    (["chopin"], [], [],
     "Frederic Chopin (1810-1849) was a Polish composer and pianist, called the poet of the piano: almost all "
     "his music is for solo piano, from nocturnes and waltzes to the Polish mazurkas and polonaises. His "
     "singing melodies and new ways of playing shaped Romantic piano music, and the Minute Waltz and the "
     "Nocturne in E-flat are still favorites."),
    (["tchaikovsky"], [], [],
     "Pyotr Ilyich Tchaikovsky (1840-1893) was a Russian composer famous for sweeping melodies and the "
     "ballets Swan Lake, The Sleeping Beauty and The Nutcracker, staged every Christmas around the world. He "
     "also wrote the 1812 Overture, with its cannon blasts, and was the first Russian composer to become "
     "famous abroad."),
    (["vivaldi"], [], [],
     "Antonio Vivaldi (1678-1741) was an Italian Baroque composer and violinist from Venice, best known for "
     "The Four Seasons, four violin concertos that paint spring, summer, autumn and winter in sound. He wrote "
     "around 500 concertos, many for the girls' orchestra of the Venice orphanage where he taught."),
]


def _triggers(names):
    return [n for name in names for n in (name, name + "'s")]


def _entry(slug, names, extra_also, extra_not, text):
    return {"id": "music.fame." + slug,
            "any": _triggers(names),
            "also": [_FAME] + extra_also,
            "not": _NOT + extra_not,
            "weight": 0.1,  # over the genre fallbacks (music.classical 0.05) and list rows (0.52)
            "ask": "",
            "answers": [text]}


def _build():
    out = []
    for names, plain_word_names, extra_not, text in _ROWS:
        slug = (names or plain_word_names)[0].replace(" ", "_")
        if names:
            out.append(_entry(slug, names, [], extra_not, text))
        if plain_word_names:
            out.append(_entry(slug + ".named", plain_word_names, [_MUSIC], extra_not, text))
    return out


ENTRIES = _build()
