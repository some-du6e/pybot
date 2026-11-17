"""Music genres music_arts.py and music_terms.py lack: Latin and Caribbean styles, electronic
subgenres, rock and jazz offshoots, and world folk styles. Each answers "What is X?" with what it
sounds like, where and when it came from, and the names to hear. Words with other meanings (trap,
grime, trance, swing, dub, new wave, Americana) carry a `sense` list, so they answer only when the
message is about music; the rest answer bare."""

_MUSIC = ["music", "musical", "song", "songs", "band", "bands", "genre", "genres", "listen", "listening", "album",
          "albums", "artist", "artists", "singer", "singers", "rapper", "rappers", "beat", "beats", "playlist",
          "concert", "radio", "style", "sound", "dj", "djs", "hip hop", "rap", "rock", "jazz", "dance", "club",
          "rave", "festival", "producer", "track", "tracks"]

TERMS = [
    # Latin and Caribbean
    {"term": "reggaeton", "aka": ["reggaeton music"],
     "def": "Reggaeton is Latin dance music from Puerto Rico, built on the dembow beat borrowed from Jamaican "
            "dancehall, with rapping and singing in Spanish. Daddy Yankee's Gasolina took it worldwide in 2004, "
            "and Bad Bunny, J Balvin and Karol G are its biggest stars today."},
    {"term": "bachata", "aka": ["bachata music"],
     "def": "Bachata is romantic guitar music from the Dominican Republic, born in the 1960s, with a four-beat "
            "rhythm, bright lead guitar and songs about love and heartbreak; it's also a close partner dance. Juan "
            "Luis Guerra, Aventura and Romeo Santos made it popular worldwide."},
    {"term": "merengue", "aka": ["merengue music"],
     "def": "Merengue is fast, joyful dance music from the Dominican Republic, played on accordion, the two-headed "
            "tambora drum and a metal scraper called the guira, over a steady two-step beat. It's the country's "
            "national music and dance, and Juan Luis Guerra and Elvis Crespo are famous names."},
    {"term": "cumbia", "aka": ["cumbia music"],
     "def": "Cumbia is dance music from Colombia's Caribbean coast that blends African, Indigenous and Spanish "
            "roots, with a rolling, shuffling rhythm. It spread across Latin America, with each country adding its "
            "own style, and Selena's cumbias made it popular in the US."},
    {"term": "bossa nova", "aka": ["bossa nova music"],
     "def": "Bossa nova is a soft, jazzy style of Brazilian music from Rio de Janeiro in the late 1950s, blending "
            "samba rhythms with cool jazz harmonies and quiet, intimate singing. Joao Gilberto and Antonio Carlos "
            "Jobim created it, and The Girl from Ipanema made it famous worldwide."},
    {"term": "latin music", "aka": ["latin american music"],
     "def": "Latin music covers the styles of Latin America and the Spanish-speaking Caribbean, including salsa, "
            "merengue, bachata, cumbia, reggaeton, bossa nova, tango and mariachi. Bad Bunny, Shakira, Karol G "
            "and J Balvin are its biggest global stars today."},
    {"term": "ska", "aka": ["ska music", "ska punk"],
     "def": "Ska is upbeat Jamaican music from the late 1950s that mixed calypso with American R&B, with guitar "
            "chops on the offbeat and bright horns. It led to rocksteady and reggae, then came back with Britain's "
            "2 Tone bands like The Specials and Madness and as 90s ska punk from No Doubt and Reel Big Fish."},
    {"term": "dancehall", "aka": ["dancehall music"],
     "def": "Dancehall is Jamaican music that grew out of reggae in the late 1970s, faster and more digital, with "
            "DJs chanting and toasting over riddims. Yellowman, Shabba Ranks, Beenie Man and Sean Paul took it "
            "worldwide, and its beat later shaped reggaeton and Afrobeats."},
    {"term": "dub music", "aka": ["dub reggae", "dub"], "sense": _MUSIC + ["reggae", "jamaica", "jamaican"],
     "def": "Dub is a Jamaican style of reggae remixing from the late 1960s and 70s: producers strip songs down to "
            "drums and bass and add echo, reverb and dropouts. King Tubby and Lee 'Scratch' Perry pioneered it, and "
            "its studio tricks shaped hip-hop, dubstep and remix culture."},
    {"term": "calypso", "aka": ["calypso music"],
     "def": "Calypso is Afro-Caribbean music from Trinidad and Tobago, with witty, often political lyrics over "
            "lively rhythms, and it's the heart of Carnival. Lord Kitchener and the Mighty Sparrow are its legends, "
            "Harry Belafonte's Day-O made it famous worldwide, and it later sped up into soca."},
    {"term": "soca", "aka": ["soca music"],
     "def": "Soca, short for 'soul of calypso', is fast, high-energy party music from Trinidad and Tobago, created "
            "by Lord Shorty in the 1970s by mixing calypso with Indian rhythms. It's the soundtrack of Caribbean "
            "Carnival, with stars like Machel Montano and Kes."},
    {"term": "zouk", "aka": ["zouk music"],
     "def": "Zouk is fast carnival dance music from the French Caribbean islands of Guadeloupe and Martinique, made "
            "famous by the band Kassav' in the 1980s. It has a strong, bouncy beat, and a slower, romantic version "
            "helped inspire kizomba in Angola."},
    {"term": "zydeco", "aka": ["zydeco music"],
     "def": "Zydeco is dance music from the Creole communities of southwest Louisiana, led by accordion and a metal "
            "rubboard, mixing blues, R&B and Cajun music. Clifton Chenier, the King of Zydeco, made it famous, and "
            "it's still played at dances and festivals across Louisiana."},
    # electronic
    {"term": "dubstep", "aka": ["dubstep music"],
     "def": "Dubstep is electronic dance music from South London in the early 2000s, with a half-time beat around "
            "140 BPM, heavy sub-bass and wobbling bass lines. Skream, Benga and Burial shaped the original sound, "
            "and Skrillex made a louder, harder version a global hit around 2010."},
    {"term": "drum and bass", "aka": ["drum n bass", "dnb", "d and b", "drum and bass music"],
     "def": "Drum and bass is fast electronic dance music from 1990s Britain, with chopped-up breakbeats around 170 "
            "to 180 BPM over deep, rolling bass lines. It grew out of the UK rave and jungle scenes, and Goldie, "
            "Roni Size, Pendulum and Chase & Status are well-known names."},
    {"term": "trance music", "aka": ["trance"], "sense": _MUSIC + ["edm", "electronic"],
     "def": "Trance is electronic dance music from early-1990s Germany, around 130 to 140 BPM, built on hypnotic "
            "repeating melodies, long build-ups and euphoric breakdowns. Armin van Buuren, Tiesto, Paul van Dyk "
            "and Above & Beyond are its best-known DJs."},
    {"term": "synthwave", "aka": ["retrowave", "synthwave music", "outrun music"],
     "def": "Synthwave is electronic music inspired by 1980s movie soundtracks, video games and synth-pop, full of "
            "analog synths, drum machines and neon nostalgia. It grew online in the late 2000s with Kavinsky, The "
            "Midnight and Gunship, and the Drive and Stranger Things soundtracks brought it to a wide audience."},
    {"term": "chillwave", "aka": ["chillwave music"],
     "def": "Chillwave is hazy, nostalgic electronic pop from around 2009, with washed-out vocals, lo-fi synths and "
            "a dreamy, summery feel. Washed Out, Toro y Moi and Neon Indian were its main artists."},
    {"term": "vaporwave", "aka": ["vaporwave music"],
     "def": "Vaporwave is an internet music and art style from the early 2010s that slows down and loops 1980s and "
            "90s elevator music, smooth jazz and ads into dreamy, ironic tracks. Macintosh Plus's Floral Shoppe is "
            "its best-known album, and its pastel, retro-computer look became a meme aesthetic."},
    {"term": "hyperpop", "aka": ["hyperpop music", "hyper pop"],
     "def": "Hyperpop is an exaggerated, glitchy kind of pop from the 2010s, with pitched-up vocals, distorted bass "
            "and sugary, maximal production. The PC Music label, SOPHIE, Charli XCX and 100 gecs shaped it, and it "
            "spread fast on SoundCloud and TikTok."},
    {"term": "industrial music", "aka": ["industrial rock", "industrial metal"],
     "def": "Industrial music is harsh electronic and rock music built on machine noise, distorted vocals and "
            "pounding rhythms, started by Throbbing Gristle in 1970s Britain. Nine Inch Nails, Ministry and "
            "Rammstein brought it to big audiences in the 1990s."},
    # hip-hop, rock and pop offshoots
    {"term": "trap music", "aka": ["trap"], "sense": _MUSIC + ["808", "808s", "atlanta"],
     "def": "Trap is a style of hip-hop from the US South, especially Atlanta, in the early 2000s, known for booming "
            "808 bass, rapid-fire hi-hats and dark synths. T.I., Gucci Mane and Young Jeezy pioneered it, and its "
            "sound now runs through most chart rap, from Migos and Future to Travis Scott."},
    {"term": "drill music", "aka": ["drill rap", "uk drill", "chicago drill", "brooklyn drill", "ny drill"],
     "def": "Drill is a dark, menacing style of rap that started in Chicago around 2011 with Chief Keef, then spread "
            "to London, where UK drill added sliding 808 bass lines, and to Brooklyn with Pop Smoke. Its violent "
            "lyrics often refer to real gang rivalries, which is why police have pushed to take some videos down."},
    {"term": "grime music", "aka": ["grime"], "sense": _MUSIC + ["mc", "mcs", "london", "uk"],
     "def": "Grime is British electronic rap from East London in the early 2000s, with fast 140 BPM beats, raw "
            "synth sounds and rapid-fire MCing. Wiley and Dizzee Rascal pioneered it, and Skepta and Stormzy later "
            "took it to the top of the UK charts."},
    {"term": "emo music", "aka": ["emo", "emo rock"],
     "def": "Emo is an emotional, confessional style of rock that grew out of the mid-1980s Washington, D.C. "
            "hardcore punk scene, with personal lyrics about heartbreak and alienation. It peaked in the 2000s with "
            "My Chemical Romance, Fall Out Boy, Paramore and Dashboard Confessional."},
    {"term": "metalcore", "aka": ["metalcore music"],
     "def": "Metalcore mixes heavy metal and hardcore punk: crushing breakdowns, screamed verses and often clean, "
            "melodic choruses. It peaked in the 2000s with Killswitch Engage, As I Lay Dying and Bullet for My "
            "Valentine, and Bring Me the Horizon and Architects lead it today."},
    {"term": "post punk", "aka": ["postpunk", "post punk music"],
     "def": "Post-punk is the darker, more experimental music that came right after punk in the late 1970s, keeping "
            "its energy but adding synths, angular guitars and arty lyrics. Joy Division, The Cure, Siouxsie and "
            "the Banshees, Talking Heads and Gang of Four are key bands."},
    {"term": "new wave music", "aka": ["new wave"], "sense": _MUSIC + ["80s", "1980s", "eighties", "synth"],
     "def": "New wave is the catchier, synth-driven pop and rock that followed punk in the late 1970s and 1980s, "
            "with an arty, stylish edge. Blondie, Talking Heads, The Cars, Duran Duran, Depeche Mode and the Pet "
            "Shop Boys are classic new wave acts."},
    {"term": "shoegaze", "aka": ["shoegaze music", "shoegazing"],
     "def": "Shoegaze is dreamy British rock from the late 1980s, with walls of distorted, effect-soaked guitars and "
            "soft, buried vocals; the name comes from guitarists staring down at their pedals on stage. My Bloody "
            "Valentine's Loveless, Slowdive and Ride are the classics."},
    {"term": "britpop", "aka": ["brit pop", "britpop music"],
     "def": "Britpop is the guitar-driven British rock of the mid-1990s, catchy and confident and inspired by 1960s "
            "bands like the Beatles and the Kinks. Oasis and Blur led it, with their famous 1995 chart battle, "
            "alongside Pulp, Suede and Elastica."},
    {"term": "j pop", "aka": ["jpop", "japanese pop", "japanese pop music"],
     "def": "J-pop is Japanese pop music, from idol groups like AKB48 and Arashi to solo stars like Utada Hikaru, "
            "Kenshi Yonezu and YOASOBI. Many anime theme songs are J-pop, which is how lots of fans outside Japan "
            "discover it."},
    {"term": "city pop", "aka": ["japanese city pop"],
     "def": "City pop is polished Japanese pop from the late 1970s and 1980s, mixing funk, soft rock, jazz and disco "
            "into a glossy, urban sound. Tatsuro Yamashita, Mariya Takeuchi and Anri are its stars, and Takeuchi's "
            "Plastic Love went viral on YouTube decades later."},
    # soul, jazz and vocal styles
    {"term": "funk", "aka": ["funk music"],
     "def": "Funk is groove-heavy dance music born in the US in the mid-1960s, built on syncopated bass lines, "
            "choppy rhythm guitar, tight drums and horn stabs, with the weight on the first beat of each bar. James "
            "Brown pioneered it, and Sly and the Family Stone, Parliament-Funkadelic and Earth, Wind & Fire made it "
            "huge."},
    {"term": "neo soul", "aka": ["neosoul", "neo soul music"],
     "def": "Neo-soul is 1990s soul music mixed with hip-hop, jazz and funk, warm and organic, with live instruments "
            "and personal lyrics. D'Angelo, Erykah Badu, Lauryn Hill, Maxwell and Jill Scott defined it, and H.E.R. "
            "and Daniel Caesar carry it on."},
    {"term": "swing music", "aka": ["swing", "swing jazz"], "sense": _MUSIC + ["lindy hop", "big band", "1930s", "1940s"],
     "def": "Swing is the big-band jazz of the 1930s and 1940s, made for dancing, with a bouncy rhythm that "
            "lengthens the first note of each pair. Duke Ellington, Count Basie, Benny Goodman and Glenn Miller led "
            "the famous bands, and dancers did the Lindy Hop and jitterbug to it."},
    {"term": "big band", "aka": ["big band music", "big bands", "big band jazz"],
     "def": "A big band is a jazz ensemble of about 15 to 20 musicians in sections of saxophones, trumpets, "
            "trombones and a rhythm section, playing written arrangements with room for solos. Big bands ruled the "
            "1930s and 40s swing era under leaders like Duke Ellington, Count Basie and Glenn Miller."},
    {"term": "bebop", "aka": ["bop jazz", "bebop jazz"],
     "def": "Bebop is fast, complex jazz from 1940s New York, made for listening rather than dancing, with rapid "
            "melodies, advanced harmonies and long improvised solos. Charlie Parker, Dizzy Gillespie, Thelonious "
            "Monk and Bud Powell created it, and it's the foundation of modern jazz."},
    {"term": "smooth jazz",
     "def": "Smooth jazz is a mellow, polished blend of jazz, R&B, funk and pop, built on easy grooves and melodic "
            "solos, often on saxophone. It was a radio staple from the 1980s, with Kenny G, George Benson, Grover "
            "Washington Jr. and Dave Koz among its biggest names."},
    {"term": "doo wop", "aka": ["doowop", "doo wop music"],
     "def": "Doo-wop is vocal group R&B from 1940s and 1950s America, where singers built harmonies behind a lead "
            "using nonsense syllables like 'doo-wop' and 'sh-boom'. The Platters, The Drifters, The Penguins' Earth "
            "Angel and Frankie Lymon and the Teenagers are classics."},
    {"term": "barbershop music", "aka": ["barbershop quartet", "barbershop quartets", "barbershop singing",
                                         "barbershop harmony"],
     "def": "Barbershop is unaccompanied four-part close harmony, usually sung by a quartet: the lead takes the "
            "melody, a tenor harmonizes above, and the baritone and bass fill in below to make chords that 'ring'. "
            "It began among African American quartets in the late 1800s and is still sung in clubs and contests."},
    {"term": "gregorian chant", "aka": ["gregorian chants", "plainchant", "plainsong"],
     "def": "Gregorian chant is the plainsong of the Roman Catholic Church: a single melody sung in Latin, with no "
            "instruments or harmony, in a free, flowing rhythm. It took shape around the 9th and 10th centuries, is "
            "named after Pope Gregory I, and its notation led to modern sheet music."},
    # folk and roots
    {"term": "americana", "aka": ["americana music"], "sense": _MUSIC + ["folk", "country", "bluegrass"],
     "def": "Americana is roots music that blends country, folk, blues, bluegrass and rock, with acoustic "
            "instruments and storytelling lyrics. Jason Isbell, Brandi Carlile, Gillian Welch and The Avett "
            "Brothers define the sound, which grew in the 1990s as an alternative to mainstream country."},
    {"term": "bhangra", "aka": ["bhangra music"],
     "def": "Bhangra is energetic folk music and dance from the Punjab region of India and Pakistan, driven by the "
            "big dhol drum and first danced at harvest festivals. British Punjabis mixed it with pop and hip-hop in "
            "the 1980s, and Panjabi MC's Mundian To Bach Ke made it a global hit."},
    {"term": "klezmer", "aka": ["klezmer music"],
     "def": "Klezmer is the instrumental folk music of Eastern European Jews, played at weddings and celebrations, "
            "with the clarinet and violin often imitating crying or laughing voices. It came to the US with "
            "immigrants and had a big revival from the 1970s with bands like the Klezmatics."},
    {"term": "polka", "aka": ["polka music"],
     "def": "Polka is a lively dance and music style from 1830s Bohemia, now part of the Czech Republic, in quick "
            "2/4 time with a little hop step. Accordions, clarinets and brass carry the tunes, and it stays popular "
            "at Polish, German and Czech festivals, Oktoberfest included."},
    {"term": "highlife", "aka": ["highlife music"],
     "def": "Highlife is guitar and horn dance music from Ghana and Nigeria, born in the early 1900s, mixing West "
            "African rhythms with jazz, brass bands and hymns. E.T. Mensah and Victor Olaiya were its big stars, and "
            "it fed into Fela Kuti's Afrobeat and today's Afrobeats."},
    {"term": "mumble rap",
     "def": "Mumble rap is a nickname, often a put-down, for 2010s hip-hop that puts melody, flow and mood ahead of "
            "clear, wordy bars, with slurred or half-sung vocals over trap beats. Future, Young Thug, Lil Uzi Vert "
            "and Lil Yachty are the names most linked to it."},
]
