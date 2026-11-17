"""Instruments music_arts.py and music_terms.py lack: instruments from around the world and the orchestra's
less famous members ("I'm interested in learning about African music. What's a djembe?", "What is a
sitar?"). These reached the 0.01 fallback or the instrument-families overview. Normalizing turns accented
letters into spaces, so "cajón" arrives as "caj n"."""

_MUSIC = ["music", "musical", "instrument", "instruments", "play", "playing", "played", "sound", "song", "songs",
          "band", "orchestra", "traditional", "folk"]

TERMS = [
    # ---- South and East Asia
    {"term": "sitar", "aka": ["sitars"],
     "def": "The sitar is a long-necked Indian string instrument with a gourd body, movable frets and extra strings "
            "that ring along in sympathy, giving it its shimmering, buzzing sound. Ravi Shankar made it famous "
            "worldwide, and George Harrison played it on Beatles songs."},
    {"term": "tabla", "aka": ["tablas"],
     "def": "The tabla is a pair of hand drums from India, a small wooden one and a larger metal one, played with "
            "the fingers and palms. It keeps the rhythm in Indian classical and devotional music and can bend its "
            "pitch under the player's hand."},
    {"term": "harmonium", "aka": ["harmoniums"],
     "def": "A harmonium is a small keyboard instrument that sounds when air from hand-pumped bellows passes over "
            "metal reeds. It's a staple of Indian and Pakistani music, from bhajans to qawwali."},
    {"term": "koto", "aka": ["kotos"],
     "def": "The koto is Japan's national instrument: a long wooden zither, about 6 feet (1.8 m), with 13 strings "
            "stretched over movable bridges and plucked with finger picks."},
    {"term": "shamisen", "aka": ["samisen"],
     "def": "The shamisen is a three-string Japanese lute with a square, skin-covered body, plucked with a large "
            "pick called a bachi. It's heard in kabuki theater, folk songs and the fast Tsugaru style."},
    {"term": "shakuhachi",
     "def": "The shakuhachi is a Japanese end-blown bamboo flute with four finger holes in front and one behind. "
            "Zen monks once played it as a form of meditation, and its breathy tone is used in many film scores."},
    {"term": "erhu", "aka": ["erhus"],
     "def": "The erhu is a two-string Chinese fiddle played with a bow that runs between the strings, with a small "
            "snakeskin-covered sound box. Its singing, voice-like tone makes it the best-known Chinese bowed "
            "instrument."},
    {"term": "gamelan", "aka": ["gamelans"],
     "def": "A gamelan is a traditional ensemble from Indonesia, especially Java and Bali, made up mostly of tuned "
            "bronze gongs, metallophones and drums played together in interlocking patterns."},
    # ---- Africa and the Middle East
    {"term": "djembe", "aka": ["djembes"],
     "def": "The djembe is a goblet-shaped hand drum from West Africa, carved from one piece of wood and topped with "
            "goatskin. Played with bare hands, it gives a deep bass in the center and sharp slaps at the edge."},
    {"term": "kalimba", "aka": ["kalimbas", "thumb piano", "thumb pianos", "mbira", "mbiras"],
     "def": "A kalimba, or thumb piano, is an African instrument with metal tines fixed to a wooden board or box "
            "that you pluck with your thumbs. Its gentle, bell-like notes make it easy and relaxing to learn; the "
            "mbira of Zimbabwe is its traditional ancestor."},
    {"term": "kora", "aka": ["koras"], "sense": _MUSIC + ["africa", "african", "mali", "harp", "strings"],
     "def": "The kora is a West African harp-lute with 21 strings stretched over a large calabash gourd covered in "
            "cowhide. Griots, the region's storytellers and musicians, play it to accompany songs and histories."},
    {"term": "oud", "aka": ["ouds"],
     "def": "The oud is a short-necked, fretless lute with a pear-shaped body, central to Arabic, Turkish and "
            "Persian music. It's the ancestor of the European lute, and its name comes from the Arabic for wood."},
    {"term": "bouzouki", "aka": ["bouzoukis"],
     "def": "The bouzouki is a long-necked Greek string instrument with a round back and metal strings played with a "
            "pick, giving the bright, ringing sound of Greek folk music; Irish folk bands use a flat-backed "
            "version."},
    # ---- Europe and the Americas
    {"term": "bagpipes", "aka": ["bagpipe", "bag pipes"],
     "def": "Bagpipes are wind instruments where the player blows into a bag that feeds air to reed pipes: a chanter "
            "for the melody and drones that hold steady notes. They're most associated with Scotland but are "
            "played across Europe, North Africa and the Middle East."},
    {"term": "didgeridoo", "aka": ["didgeridoos", "didjeridu"],
     "def": "The didgeridoo is a long wooden wind instrument made by Aboriginal Australians, traditionally from a "
            "eucalyptus branch hollowed out by termites. Players buzz their lips to make a deep drone and use "
            "circular breathing to keep it going."},
    {"term": "steel drum", "aka": ["steel drums", "steelpan", "steelpans", "steel pan", "steel pans"],
     "def": "The steel drum, or steelpan, is a tuned percussion instrument from Trinidad and Tobago made from an oil "
            "drum hammered into a bowl of dimpled note areas. Played with rubber-tipped sticks, it gives the bright "
            "sound of Caribbean music."},
    {"term": "cajon", "aka": ["cajons", "caj n", "caj ns"],
     "def": "A cajón is a box-shaped drum from Peru that you sit on and slap on the front face: the center gives a "
            "bass thump and the top edge a snare-like crack. It's portable and popular for acoustic sets and "
            "flamenco."},
    {"term": "bongos", "aka": ["bongo", "bongo drum", "bongo drums"],
     "def": "Bongos are a pair of small, open-bottomed hand drums joined together, one larger than the other, held "
            "between the knees and played with the fingers. They come from Cuba and are central to salsa and "
            "Latin music."},
    {"term": "congas", "aka": ["conga", "conga drum", "conga drums", "tumbadora"],
     "def": "Congas are tall, narrow Afro-Cuban hand drums played standing or seated, usually in sets of two or three "
            "tuned to different pitches. They drive the rhythm in salsa, rumba and Latin jazz."},
    {"term": "maracas", "aka": ["maraca"],
     "def": "Maracas are a pair of hand-held shakers, traditionally dried gourds filled with seeds or beans, from "
            "Latin America and the Caribbean. Shaking them adds a steady rhythmic swish to salsa, cumbia and pop."},
    {"term": "charango", "aka": ["charangos"],
     "def": "The charango is a small Andean string instrument with ten strings in five pairs, traditionally made "
            "with an armadillo shell as its back; today most are wood. It's central to the folk music of Bolivia "
            "and Peru."},
    {"term": "pan flute", "aka": ["pan flutes", "panpipes", "pan pipes", "panpipe"],
     "def": "The pan flute is a set of tubes of different lengths bound side by side, each open at the top and "
            "closed at the bottom, that you blow across to play a note. It's famous in Andean music and dates back "
            "thousands of years to ancient Greece and China."},
    {"term": "ocarina", "aka": ["ocarinas"],
     "def": "The ocarina is a small, egg-shaped wind instrument, usually made of ceramic, with finger holes and a "
            "mouthpiece. It's thousands of years old and was made famous again by the video game The Legend of "
            "Zelda: Ocarina of Time."},
    {"term": "balalaika", "aka": ["balalaikas"],
     "def": "The balalaika is a Russian string instrument with a triangular body and three strings, strummed or "
            "plucked for the quick, bright sound of Russian folk music."},
    {"term": "hurdy gurdy", "aka": ["hurdy gurdies", "hurdy gurdys"],
     "def": "The hurdy-gurdy is a medieval string instrument where turning a crank spins a rosined wheel that rubs "
            "the strings like an endless bow, while keys press the melody strings and drone strings buzz along."},
    {"term": "lute", "aka": ["lutes"], "sense": _MUSIC + ["renaissance", "medieval", "strings", "guitar"],
     "def": "The lute is a plucked string instrument with a deep, rounded back and a neck bent back at the pegbox. "
            "It was the most popular instrument of Renaissance Europe, before the guitar took its place."},
    {"term": "lyre", "aka": ["lyres"],
     "def": "The lyre is an ancient string instrument with strings stretched from a sound box to a crossbar held by "
            "two arms. The ancient Greeks played it to accompany poetry, and lyres from Ur in Iraq are about "
            "4,500 years old."},
    {"term": "zither", "aka": ["zithers"],
     "def": "A zither is a string instrument whose strings run along a flat sound box rather than a neck, plucked "
            "with the fingers or a pick. Alpine Europe has its own concert zither, and Asia's koto and guzheng are "
            "zithers too."},
    {"term": "dulcimer", "aka": ["dulcimers"],
     "def": "A dulcimer is a string instrument with strings over a long sound box: the Appalachian mountain dulcimer "
            "is plucked or strummed on the lap, while the hammered dulcimer is struck with small hammers."},
    # ---- orchestra and band members
    {"term": "timpani", "aka": ["kettle drum", "kettle drums", "kettledrum", "kettledrums", "timpano"],
     "def": "Timpani, or kettle drums, are large copper bowls covered with a drumhead and played with mallets. "
            "Unlike most drums they play definite notes, tuned with a foot pedal, and they're the main drums of "
            "the orchestra."},
    {"term": "marimba", "aka": ["marimbas"],
     "def": "A marimba is a percussion instrument with wooden bars arranged like a piano keyboard and resonator tubes "
            "underneath, struck with soft mallets. It's larger and warmer-sounding than a xylophone and comes from "
            "Africa and Central America."},
    {"term": "glockenspiel", "aka": ["glockenspiels"],
     "def": "A glockenspiel is a percussion instrument with tuned metal bars laid out like piano keys and struck "
            "with hard mallets, giving bright, bell-like notes; it's the highest-pitched instrument in the "
            "orchestra's percussion section."},
    {"term": "tambourine", "aka": ["tambourines"],
     "def": "A tambourine is a hand-held frame drum, or just a ring, with small metal jingles set into the frame. "
            "You shake it or strike it against your hand to add a jangling rhythm."},
    {"term": "cymbal", "aka": ["cymbals"],
     "def": "A cymbal is a thin, round plate of bronze that crashes or shimmers when struck with a stick or clashed "
            "against another. Drum kits use a hi-hat, a ride and crash cymbals, and orchestras use clash cymbals "
            "for big moments."},
    {"term": "gong", "aka": ["gongs"],
     "def": "A gong is a large, flat metal disc hung in a frame and struck with a padded mallet, giving a deep, long "
            "ring. It comes from East and Southeast Asia, and orchestras use a big one called a tam-tam."},
    {"term": "castanets", "aka": ["castanet"],
     "def": "Castanets are two small, shell-shaped pieces of hardwood joined by a cord and clicked together in the "
            "hand. They're the sound of Spanish flamenco dancing."},
    {"term": "harpsichord", "aka": ["harpsichords"],
     "def": "The harpsichord is a keyboard instrument that plucks its strings with small quills instead of striking "
            "them with hammers like a piano, so every note sounds at the same bright, crisp volume. It was the main "
            "keyboard of Baroque music, Bach's era."},
    {"term": "celesta", "aka": ["celeste", "celestas"], "sense": _MUSIC + ["keyboard", "tchaikovsky", "nutcracker"],
     "def": "The celesta is a small keyboard instrument whose hammers strike metal plates, giving a soft, bell-like "
            "sound. Tchaikovsky made it famous in the Dance of the Sugar Plum Fairy from The Nutcracker."},
    {"term": "bassoon", "aka": ["bassoons"],
     "def": "The bassoon is the low voice of the woodwinds: a tall wooden tube folded back on itself and played with "
            "a double reed, giving a warm, rich and sometimes comic sound."},
    {"term": "piccolo", "aka": ["piccolos"],
     "def": "The piccolo is a small flute, about half the size of a regular one, that plays an octave higher. It's "
            "the highest-pitched instrument in the orchestra and marching band."},
]
