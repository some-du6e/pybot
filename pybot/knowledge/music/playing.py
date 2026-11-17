"""Playing an instrument, the asks the hobby_talk instrument rows (take, start, first songs, time,
practice routine, lessons, cost) leave open: chord trouble, motivation, quiet practice per
instrument, learning from videos, and buying a keyboard, violin, drum kit or used guitar."""

_INSTRUMENTS = ["guitar*", "piano*", "drum*", "ukulele*", "uke", "violin*", "keyboard*", "instrument*", "cello*",
                "bass", "saxophone*", "sax", "flute*", "trumpet*", "clarinet*"]
_QUIET = ["quiet*", "quietly", "silent*", "without bothering", "without disturbing", "bother the neighbors",
          "bothering the neighbors", "bothering my neighbors", "disturb the neighbors", "neighbors", "neighbours",
          "apartment", "noise", "noisy", "too loud", "at night", "late at night", "mute", "headphones"]
_PRACTICE = ["practic*", "practis*", "play*"]
# The quiet-practice entries carry weight 0.05: two `also` groups score 0.67, just under hobby_talk's
# practice-routine cell (0.68), which "How can I practice drums without bothering the neighbors?" also reaches.

ENTRIES = [
    {"id": "music.play.chord_trouble",
     "any": ["chord*"],
     "also": [["trouble", "hard", "struggl*", "difficult", "can not", "cannot", "keep messing", "slow", "fast enough",
               "faster", "smooth*", "buzz*", "muted", "frustrat*", "impossible"],
              ["guitar*", "ukulele*", "uke", "change*", "changing", "switch*", "transition*", "fingers", "learn*"]],
     "not": ["piano", "keyboard", "what is a chord", "music theory"],
     "ask": "Which chords are giving you trouble?",
     "answers": ["Chord changes are the hardest part at first. Practice switching between just two chords for one "
                 "minute and count the changes, then try to beat your score; lift your fingers together and keep them "
                 "close to the strings. Press just behind the frets with arched fingertips, and leave hard ones like F "
                 "for later."]},
    {"id": "music.play.motivation",
     "any": ["motivat*", "keep practicing", "keep practising", "stick with it", "lose interest", "losing interest",
             "lost interest", "bored of practicing", "hate practicing", "do not feel like practicing",
             "can not make myself practice", "make myself practice", "stay consistent", "keep up with"],
     "also": [["practic*", "practis*", "piano", "guitar", "violin", "drums", "instrument", "ukulele", "cello",
               "flute", "saxophone", "music lessons"]],
     "not": ["gym", "workout*", "exercise*", "diet", "study*", "homework", "work"],
     "ask": "What are you working on right now?",
     "weight": 0.05,
     "answers": ["Make practice small and regular: 15 minutes at the same time every day, with the instrument out on "
                 "a stand so it's easy to pick up. Learn songs you actually love, not just exercises, record yourself "
                 "once a month to hear how far you've come, and find a teacher, friend or online challenge to keep "
                 "you accountable."]},
    {"id": "music.play.quiet_drums",
     "any": ["drum*", "drum kit", "drum set"],
     "also": [_QUIET, _PRACTICE],
     "not": ["ear drum*", "eardrum*", "drum brake*", "washing machine", "dryer", "rain", "roof", "my neighbor",
             "my neighbour", "neighbor plays", "neighbors play", "neighbour plays", "next door", "upstairs",
             "downstairs", "complain*", "can not sleep", "cannot sleep", "keeps me up"],
     "ask": "",
     "weight": 0.05,
     "answers": ["An electronic kit with mesh heads, played through headphones, is the quietest way to practice drums; "
                 "on an acoustic kit, use a practice pad for sticking and low-volume mesh heads and cymbals. Put the "
                 "kit on a rug or a riser on tennis balls to cut the thumps that travel through floors."]},
    {"id": "music.play.quiet_electric_guitar",
     "any": ["electric guitar*", "electric bass", "bass guitar*"],
     "also": [_QUIET, _PRACTICE],
     "ask": "",
     "weight": 0.05,
     "answers": ["Electric guitar is easy to keep quiet: plug headphones into a tiny headphone amp like the Fender "
                 "Mustang Micro or Vox amPlug, or into an audio interface with amp software on your computer. "
                 "Unplugged, an electric is barely louder than talking."]},
    {"id": "music.play.quiet_guitar",
     "any": ["guitar", "guitars", "acoustic guitar*", "classical guitar*"],
     "also": [_QUIET, _PRACTICE],
     "not": ["electric"],
     "ask": "",
     "weight": 0.05,
     "answers": ["Play with your fingers instead of a pick, use a soundhole cover, or practice on a silent guitar like "
                 "the Yamaha SLG200S, which you hear through headphones. An electric guitar with a headphone amp is "
                 "quieter still."]},
    {"id": "music.play.quiet_violin",
     "any": ["violin*", "viola*", "cello*", "fiddle"],
     "also": [_QUIET, _PRACTICE],
     "ask": "",
     "weight": 0.05,
     "answers": ["Use a practice mute, a heavy rubber or metal mute that slips onto the bridge and cuts the volume a "
                 "lot, or play a silent electric model like the Yamaha YSV104 violin through headphones."]},
    {"id": "music.play.quiet_piano",
     "any": ["piano*", "keyboard*"],
     "also": [_QUIET, _PRACTICE],
     "not": ["computer", "laptop", "typing", "type"],
     "ask": "",
     "weight": 0.05,
     "answers": ["A digital piano with weighted keys, played through headphones, is silent to everyone else. On an "
                 "acoustic upright, many models have a middle practice pedal that lowers a felt strip to soften the "
                 "sound."]},
    {"id": "music.play.quiet_brass",
     "any": ["trumpet*", "trombone*", "saxophone*", "sax", "tuba*", "french horn*", "horn"],
     "also": [_QUIET, _PRACTICE],
     "ask": "",
     "weight": 0.05,
     "answers": ["Use a practice mute like the Yamaha Silent Brass system or a Best Brass mute for trumpet and "
                 "trombone; they cut the volume a lot while keeping the feel of playing. Saxophonists can use a "
                 "padded mute bag or practice at a rehearsal studio."]},
    {"id": "music.play.learn_online",
     "any": ["youtube", "youtube videos", "online videos", "videos", "online lessons", "online", "by myself",
             "on my own", "teach myself", "self taught"],
     "also": [["learn*", "teach"], _INSTRUMENTS],
     "not": ["sell", "selling", "buy*", "app", "apps", "teacher*", "tutor*", "instructor*", "classes", "lessons or",
             "or lessons", "or take lessons"],
     "ask": "",
     "answers": ["Yes, plenty of people do: free structured courses like JustinGuitar for guitar, Pianote for piano, "
                 "Drumeo for drums and Andy Guitar for ukulele take you step by step. Follow one course in order "
                 "rather than random videos, practice daily, and take a lesson or two early so a teacher can catch bad "
                 "habits."]},
    {"id": "music.play.find_teacher",
     "any": ["music teacher*", "piano teacher*", "guitar teacher*", "violin teacher*", "voice teacher*",
             "singing teacher*", "vocal coach*", "drum teacher*", "music tutor*", "piano tutor*", "guitar tutor*",
             "music instructor*", "guitar instructor*"],
     "also": [["looking for", "find", "finding", "choose", "choosing", "pick", "good", "how do i", "where",
               "what to look for", "recommend*", "best", "right"]],
     "not": ["become a", "becoming a", "be a", "job", "salary", "career", "gift*", "thank*"],
     "ask": "What instrument is it for?",
     "answers": ["Ask local music shops, schools and community music centers, or search sites like TakeLessons and "
                 "Lessonface, and book a trial lesson before you commit. A good teacher is patient, sets clear weekly "
                 "practice goals and uses music the student enjoys; 30-minute lessons usually run about $30 to $60."]},
    {"id": "music.buy.keyboard_keys",
     "any": ["how many keys do i need", "how many keys should", "how many keys does a beginner", "61 keys", "61 key",
             "76 keys", "76 key", "88 keys or", "88 key or", "88 keys vs", "need 88 keys", "need all 88",
             "full size keys"],
     "also": [["keyboard*", "piano*", "digital piano*", "beginner*", "learn*", "need", "should", "buy*", "get"]],
     "not": ["typing", "computer", "laptop", "mechanical", "car", "house", "lock*"],
     "ask": "",
     "answers": ["For a beginner, 61 keys covers most songs and early lessons, but 88 keys, the full piano range, is "
                 "best if you want to play classical pieces or move to a real piano later. Make sure the keys are "
                 "full size and touch-sensitive, and weighted if piano is the goal."]},
    {"id": "music.buy.keyboard_vs_digital_piano",
     "any": ["keyboard", "keyboards"],
     "also": [["digital piano*", "electric piano*"]],
     "not": ["computer", "typing", "laptop"],
     "ask": "",
     "answers": ["A digital piano is built to feel like an acoustic one: 88 weighted keys, real piano sound and usually "
                 "a stand and pedals, for about $400 to $1,000. A keyboard is lighter and cheaper, often 61 unweighted "
                 "keys with hundreds of sounds and rhythms, great for fun and songwriting but not for building piano "
                 "technique."]},
    {"id": "music.buy.keyboard_for_lessons",
     "any": ["keyboard*", "digital piano*"],
     "also": [["look for", "buy*", "get", "choose", "recommend*", "best", "good", "which", "what kind"],
              ["beginner*", "lessons", "learn*", "starting", "start", "kid*", "child*", "daughter", "son", "first"]],
     "not": ["computer", "typing", "laptop", "mechanical", "gaming", "mouse"],
     "ask": "",
     "answers": ["For lessons, look for 88 full-size, weighted, touch-sensitive keys and a sustain pedal: the Yamaha "
                 "P-145, Casio CDP-S110 or Roland FP-10 cost about $400 to $600. A 61-key keyboard like the Yamaha "
                 "PSR-E373, about $200, is fine for a young child's first year."]},
    {"id": "music.buy.violin_cost",
     "any": ["violin*"],
     "also": [["cost", "costs", "price", "how much", "expensive", "cheap", "budget", "spend", "afford"]],
     "not": ["lesson*", "teacher*", "class*", "tutor*", "repair*", "insurance"],
     "weight": 0.15,  # over hobby_talk's time cell (0.68), which 'how much should I spend' reaches
     "ask": "",
     "answers": ["A decent beginner violin outfit (violin, bow and case) costs about $150 to $400, like the Yamaha V3 "
                 "or Eastman VL80; avoid ones under $100, which are hard to play in tune. Renting for $15 to $30 a "
                 "month is common for children, who need new sizes as they grow."]},
    {"id": "music.buy.violin_size",
     "any": ["violin size*", "size violin", "size of violin", "what size violin", "sized violin", "1 2 size",
             "3 4 size", "4 4 size", "1 4 size", "full size violin", "half size violin", "violin sizes",
             "size of a violin", "what size of violin"],
     "ask": "",
     "answers": ["Violin size goes by arm length, not just age: with the violin under the chin and the arm stretched "
                 "along it, the scroll should sit in the palm. Roughly, ages 5 to 7 play a 1/4, 7 to 9 a 1/2, 9 to "
                 "12 a 3/4, and most kids from 11 or 12 and adults a full-size 4/4; a teacher or shop can measure."]},
    {"id": "music.buy.electronic_drums",
     "any": ["electronic drum*", "electric drum*", "e kit", "digital drum*", "electronic kit", "e drums"],
     "also": [["acoustic", "real drums", "or", "vs", "better", "should i", "worth", "good"]],
     "ask": "",
     "answers": ["Electronic kits are quieter, since you play through headphones, smaller, and come with built-in "
                 "sounds and a metronome, so they suit apartments; starters like the Alesis Nitro Max or Roland TD-02 "
                 "cost $300 to $600. Acoustic kits feel and sound more alive and teach dynamics better, but they're "
                 "loud, so they need a house or garage."]},
    {"id": "music.buy.guitar_what_to_look_for",
     "any": ["guitar", "guitars", "new guitar", "first guitar", "acoustic guitar", "electric guitar"],
     "also": [["look for", "what to look", "what should i look", "things to check", "what to check", "choosing a",
               "choose a", "pick out", "shopping for", "tips for buying", "before buying", "before i buy"]],
     "not": ["used", "second hand", "secondhand", "strings", "picks", "case", "amp*", "pedal*", "capo", "lessons",
             "teacher*"],
     "ask": "",
     "answers": ["Decide on acoustic or electric first, then try a few in a shop: the neck should feel comfortable, the "
                 "strings should sit low enough to press easily, and every fret should ring without buzzing. A "
                 "$150 to $300 beginner guitar like the Yamaha FG800, or a Squier or Epiphone electric, plays far "
                 "better than the cheapest ones, and a store setup makes any guitar easier to play."]},
    {"id": "music.buy.used_guitar",
     "any": ["used guitar*", "second hand guitar*", "secondhand guitar*", "pre owned guitar*", "guitar used"],
     "ask": "",
     "answers": ["A used guitar is often a great deal, since good ones hold their value. Check that the neck is "
                 "straight, the frets aren't badly worn, nothing rattles and the strings aren't high above the "
                 "fretboard near the body, play every fret if you can, and budget about $50 for a setup."]},
]
