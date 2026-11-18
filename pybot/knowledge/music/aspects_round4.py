"""Music asks from task #687 that fell to a wrong row or the fallback: the parts of a drum kit,
electronic vs acoustic kits, snare vs kick, a neighbour's late-night drumming (the theater etiquette
fallback), getting cheap or sold-out concert tickets and why they cost so much (the price row),
writing a first rap verse (the classic hip-hop albums), the easiest instrument for an adult (the
never-too-late row) and the subgenres of rock, hip-hop, metal, jazz and other genres (the
popular-artists list)."""

# Live music words. A bare "show" is as often a TV or Broadway show, so it never counts alone.
_CONCERT = ["concert", "concerts", "gig", "gigs", "band", "bands", "tour", "tours", "festival", "festivals",
            "singer", "artist", "artists", "live music", "stadium", "arena", "headliner", "ticketmaster"]
# Tickets that are not for live music.
_NOT_TICKETS = ["flight*", "plane", "airline*", "train", "trains", "bus", "movie*", "cinema", "film*", "broadway",
                "theater", "theatre", "musical", "musicals", "museum*", "theme park*", "disney*", "game", "games",
                "match", "matches", "nba", "nfl", "football", "baseball", "basketball", "hockey", "soccer",
                "sports", "lottery", "raffle", "parking", "speeding"]
_DRUM_KIT = ["drum kit*", "drum set*", "drumkit*", "drumset*", "drums kit*", "kit of drums"]

# Subgenres, first match wins. The genre words of the second entry must name music, since "types of
# rock" is geology and "types of metal" chemistry.
_SUBGENRES = (
    (("hip hop", "rap"),
     "Hip-hop's main styles are old-school rap (Grandmaster Flash, Run-DMC), boom bap with sampled drums (Nas, "
     "A Tribe Called Quest), gangsta rap (N.W.A, Tupac), conscious rap (Kendrick Lamar, Common), Southern rap and "
     "trap with booming 808s (OutKast, Migos, Future), drill (Chief Keef, Pop Smoke) and melodic or emo rap "
     "(Juice WRLD, Post Malone)."),
    (("heavy metal", "metal"),
     "Metal's main branches are classic heavy metal (Black Sabbath, Iron Maiden, Judas Priest), thrash "
     "(Metallica, Slayer, Megadeth), death metal (Death, Cannibal Corpse), black metal (Mayhem), doom (Candlemass), "
     "power metal (Helloween), nu metal (Linkin Park, Korn) and metalcore (Killswitch Engage, Bring Me the "
     "Horizon)."),
    (("punk",),
     "Punk's main branches are the original 1970s punk rock (the Ramones, the Sex Pistols, the Clash), hardcore "
     "(Black Flag, Bad Brains), post-punk (Joy Division, the Cure), pop punk (Green Day, Blink-182), ska punk "
     "(Rancid), emo (Jimmy Eat World, My Chemical Romance) and riot grrrl (Bikini Kill)."),
    (("jazz",),
     "Jazz's main styles are New Orleans or Dixieland (Louis Armstrong), swing and big band (Duke Ellington, Count "
     "Basie), bebop (Charlie Parker, Dizzy Gillespie), cool jazz (Chet Baker), hard bop (Art Blakey), modal jazz "
     "(Miles Davis's Kind of Blue), free jazz (Ornette Coleman), fusion (Herbie Hancock, Weather Report) and Latin "
     "jazz and bossa nova (Stan Getz, Antonio Carlos Jobim)."),
    (("country",),
     "Country's main styles are honky-tonk (Hank Williams), the polished Nashville sound (Patsy Cline), outlaw "
     "country (Willie Nelson, Waylon Jennings), bluegrass (Bill Monroe, Alison Krauss), Western swing (Bob Wills), "
     "country pop (Shania Twain, early Taylor Swift), Americana (Chris Stapleton, Jason Isbell) and today's "
     "Nashville hitmakers (Luke Bryan, Morgan Wallen)."),
    (("electronic", "edm", "techno", "house music"),
     "Electronic music's main styles are house (Frankie Knuckles, Daft Punk), techno (Detroit's Juan Atkins, "
     "Berlin's clubs), trance (Armin van Buuren, Tiesto), drum and bass (Goldie), dubstep (Skrillex), ambient "
     "(Brian Eno), synth-pop (Depeche Mode) and big-room EDM (David Guetta, Calvin Harris, Avicii)."),
    (("blues",),
     "The blues' main styles are Delta blues, raw and acoustic (Robert Johnson, Son House), Chicago blues, "
     "electric and harmonica-driven (Muddy Waters, Howlin' Wolf), Texas blues (T-Bone Walker, Stevie Ray Vaughan), "
     "jump blues (Louis Jordan) and British blues rock (Eric Clapton, early Fleetwood Mac)."),
    (("r b", "rnb", "rhythm and blues", "soul"),
     "R&B has moved through several styles: 1950s rhythm and blues (Ray Charles, Ruth Brown), Motown and soul "
     "(Aretha Franklin, Marvin Gaye), funk (James Brown), quiet storm (Luther Vandross), new jack swing (Bobby "
     "Brown), 90s R&B (TLC, Usher, Mary J. Blige), neo-soul (Erykah Badu, D'Angelo) and today's alternative R&B "
     "(Frank Ocean, SZA)."),
    (("classical",),
     "Classical music is usually split into periods: Medieval and Renaissance (before 1600), Baroque (1600 to "
     "1750: Bach, Vivaldi, Handel), Classical (1750 to 1820: Haydn, Mozart, Beethoven), Romantic (1820 to 1900: "
     "Chopin, Brahms, Tchaikovsky) and 20th-century and modern music (Debussy, Stravinsky, Philip Glass)."),
    (("pop",),
     "Pop's main styles include dance-pop (Madonna, Dua Lipa), teen pop (Britney Spears, the Jonas Brothers), "
     "synth-pop (a-ha, The Weeknd), electropop (Lady Gaga), indie pop (Lorde, Clairo), K-pop (BTS, Blackpink), "
     "Latin pop (Shakira, Ricky Martin) and pop rock (Kelly Clarkson, Olivia Rodrigo)."),
    (("rock",),
     "Rock's main branches are classic rock (Led Zeppelin, the Rolling Stones), hard rock and heavy metal (AC/DC, "
     "Black Sabbath, Metallica), punk (the Ramones, the Clash), progressive rock (Pink Floyd, Rush), alternative "
     "and grunge (Nirvana, Radiohead), indie rock (Arctic Monkeys, the Strokes) and pop rock (Coldplay, Imagine "
     "Dragons)."),
)
_GENRE_WORDS = [w for words, _ in _SUBGENRES for w in words]
# Genre names that can only mean music.
_GENRE_MUSIC = ["rock music", "rock band*", "rock songs", "rock genre*", "rock and roll", "rock n roll",
                "hip hop", "rap", "rap music", "heavy metal", "metal music", "metal band*", "metal genre*",
                "punk", "punk rock", "jazz", "country music", "country songs", "country genre*",
                "electronic music", "edm", "techno", "house music", "blues", "blues music", "r b", "rnb",
                "rhythm and blues", "soul music", "classical music", "pop music", "pop songs", "pop genre*"]
_SUB_NOT = ["instrument*", "learn*", "lesson*", "dance", "dances", "dancing", "dancer*", "shoe*", "outfit*",
            "clothes", "fashion", "hairstyle*", "tattoo*", "guitar*", "amp", "amps", "rocks", "geolog*",
            "mineral*", "stone*", "crystal*", "igneous", "sedimentary", "metamorphic", "festival*", "ticket*",
            "playlist*", "paint*", "color*", "colour*", "shade*"]


def _subgenres(turn, ctx):
    padded = " %s " % turn.text
    for words, text in _SUBGENRES:
        if any((" %s " % w) in padded for w in words):
            return text
    return _SUBGENRES[-1][1]


ENTRIES = [
    {"id": "music.drums.kit_parts",
     "any": _DRUM_KIT,
     "also": [["parts", "part", "pieces", "piece", "components", "what is in", "what comes in", "what comes with",
               "consist*", "made up of", "include", "includes", "each drum", "drums called", "cymbals called",
               "the names", "name of", "names of", "different drums", "how many drums", "what drums"]],
     "not": ["buy*", "cost*", "price*", "cheap*", "brand*", "electronic", "electric", "acoustic", "quiet*",
             "neighbor*", "neighbour*", "tune", "tuning", "clean*", "move", "moving", "pack", "packing", "sticks",
             "toy*"],
     "weight": 0.1,  # over the beginner-drum tips fallback that "drum kit" reaches
     "ask": "",
     "answers": ["A standard five-piece drum kit has a bass drum, or kick, played with a foot pedal, a snare drum, "
                 "the crisp-sounding one in the middle with metal wires underneath, two rack toms mounted above "
                 "the kick and a floor tom on legs. The cymbals are the hi-hat, a pair you close with your other "
                 "foot, a crash for accents and a ride for steady beats, and the drummer sits on a stool called "
                 "the throne."]},
    {"id": "music.drums.electronic_vs_acoustic",
     # "an electronic or acoustic drum kit" puts the drum word after "acoustic", so it is its own group.
     "any": ["electronic", "electric", "e kit*", "e drum*", "digital"],
     "also": [["drum", "drums", "drum kit*", "drum set*", "drumkit*", "drumset*", "kit", "kits"],
              ["acoustic", "real", "regular", "normal", "traditional", "vs", "versus", "or", "difference", "better",
               "compared", "compare", "pros and cons", "worth it", "should i get", "should i buy", "should we get",
               "should we buy"]],
     "not": ["drumstick*", "tuning", "tune", "toy*", "guitar*", "piano*", "keyboard*", "violin*", "bass guitar*",
             "car", "cars", "bike*", "scooter*", "stove*", "oven*", "toothbrush*", "drum machine*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["An electronic kit has rubber or mesh pads that trigger recorded drum sounds through a module, so "
                 "you can practice much more quietly on headphones, switch between hundreds of kit sounds and "
                 "record straight into a computer; a good starter kit costs about $300 to $600. An acoustic kit "
                 "is loud and needs space, but it has a richer sound, real cymbal feel and dynamics. Many "
                 "drummers practice on electronic at home and play acoustic at gigs."]},
    {"id": "music.drums.snare_vs_kick",
     "any": ["snare drum*", "snare", "snares"],
     "also": [["bass drum*", "kick drum*", "kick"]],
     "not": ["buy*", "price*", "cost*", "tune", "tuning", "brand*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["The snare drum sits in the middle of the kit and has metal wires, the snares, stretched under its "
                 "bottom head, which buzz to give its sharp crack, usually on beats 2 and 4. The bass drum, or "
                 "kick, is the big drum on the floor played with a foot pedal for the low thump, usually on beats "
                 "1 and 3. Together they make the backbeat of most rock and pop songs."]},
    {"id": "music.drums.neighbor_noise",
     "any": ["drum", "drums", "drumming", "drummer", "drum kit*", "drum set*"],
     "also": [["neighbor*", "neighbour*", "upstairs", "downstairs", "next door", "flatmate*", "roommate*",
               "housemate*"],
              ["loud", "noise", "noisy", "late", "night", "nights", "evening*", "midnight", "keep it down",
               "complain*", "annoy*", "bother*", "drive me crazy", "driving me crazy", "can not sleep",
               "too much", "nonstop", "non stop", "all day", "every day", "every night", "for hours",
               "what can i do", "what should i do", "how do i ask", "how can i ask", "ask them", "ask him",
               "ask her", "stop"]],
     # The family's own drummer is music.gear.quiet_drums.
     "not": ["my son", "my daughter", "my kid*", "my child", "our son", "our daughter", "our kid*", "i play",
             "i am learning", "i want to learn", "can i learn", "learn to play", "practice pad*", "electronic", "e kit*", "mesh", "can he practice",
             "can she practice", "can i practice", "quietly", "quiet drum*", "i drum", "i am a drummer"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Start with a friendly chat at a calm moment, not mid-session: drummers often don't realize how far "
                 "the sound carries. Ask for a cut-off time, like no drumming after 9 pm, and mention easy fixes "
                 "such as mesh heads, cymbal mutes, a practice pad or an electronic kit on headphones. If it keeps "
                 "happening, check your building's quiet hours or local noise rules and take it to the landlord, "
                 "HOA or council before calling the police."]},
    {"id": "music.tickets.cheap",
     "any": ["cheap", "cheaper", "cheapest", "affordable", "save money", "saving money", "save on", "discount*",
             "deal", "deals", "bargain*", "budget", "less money", "pay less", "paying less", "lower price*",
             "low cost", "inexpensive", "without paying", "for less", "good price*", "best price*"],
     "also": [["ticket", "tickets"], _CONCERT],
     "not": _NOT_TICKETS,
     "weight": 0.1,  # over the ticket price row (0.69), which "cheap" also reaches
     "ask": "",
     "answers": ["Sign up for the artist's and venue's presales and buy the minute they open, since face value is "
                 "usually the lowest a good seat will cost. Weeknight dates, smaller cities and upper-level or "
                 "lawn seats are cheaper, and buying at the venue box office skips some fees. If you can wait, "
                 "resale prices often drop in the last day or two before a show that hasn't sold out."]},
    {"id": "music.tickets.sold_out",
     "any": ["sell out", "sells out", "sold out", "selling out", "sellout*", "gone in seconds", "gone in minutes",
             "in seconds", "in minutes", "virtual queue", "waiting room", "the queue"],
     "also": [["ticket", "tickets"], _CONCERT],
     "not": _NOT_TICKETS + ["merch*", "shirt*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Register for every presale you can: the artist's fan list or Verified Fan sign-up, the venue's "
                 "newsletter and any credit card presale. On sale day, be logged in with your card saved 10 "
                 "minutes early, join the queue on one device and don't refresh. If it still sells out, keep "
                 "checking the official site, since extra seats are often released close to the date, and stick "
                 "to verified resale like Ticketmaster's or the venue's own exchange."]},
    {"id": "music.tickets.why_expensive",
     "any": ["expensive", "so much", "pricey", "overpriced", "cost so much", "costs so much", "high prices",
             "prices so high", "so high", "skyrocket*", "gone up"],
     "also": [["why", "how come", "what makes", "reason", "reasons"], ["ticket", "tickets", "ticketmaster"],
              _CONCERT],
     "not": _NOT_TICKETS,
     "weight": 0.1,
     "ask": "",
     "answers": ["A few things stack up: touring is now most artists' main income because streaming pays so little, "
                 "big stadium shows cost millions to stage, and dynamic pricing lets Ticketmaster raise prices in "
                 "real time when demand spikes. Service and facility fees often add 20 to 30% at checkout, and "
                 "resellers using bots snap up seats to flip them at a markup."]},
    {"id": "music.rap.write_verse",
     "any": ["rap", "raps", "rapping", "rap song*", "rap verse*", "rap lyric*", "hip hop song*", "hip hop lyric*",
             "freestyle rap*", "diss track*"],
     "also": [["write", "writing", "wrote", "written", "make up", "come up with", "lyrics", "verse", "verses",
               "bars", "rhymes", "rhyming", "freestyl*"]],
     # "Write me a rap about pizza" wants the rap itself, not how to write one.
     "not": ["write me", "make me", "listen*", "recommend*", "best rapper*", "greatest", "who is", "who was",
             "history", "origin*",
             "how did", "when did", "where did", "lyrics to", "lyrics of", "meaning", "mean", "means",
             "what does", "rap sheet"],
     "weight": 0.1,  # over the hip-hop album and history fallbacks
     "ask": "",
     "answers": ["Pick a beat you like and count it out: a standard rap verse is 16 bars, and each bar is four beats, "
                 "usually one line. Choose one topic or story, brainstorm words and rhymes around it, and write in "
                 "pairs of lines whose last words rhyme, adding rhymes inside the lines as it gets easier. Then rap "
                 "it out loud over the beat, cut extra syllables until it flows, and record it on a phone to hear "
                 "what works."]},
    {"id": "music.learn.easiest_adult",
     "any": ["easiest", "easy", "simplest", "quickest", "fastest", "least difficult", "not too hard",
             "beginner friendly"],
     "also": [["instrument", "instruments"],
              ["adult", "adults", "grown up", "grownup*", "older", "my age", "at my age", "30s", "40s", "50s", "60s",
               "70s", "retire*", "senior*", "late starter", "later in life", "at 30", "at 40", "at 50", "at 60"]],
     "not": ["kid", "kids", "child", "children", "son", "daughter", "toddler*", "grandson", "granddaughter",
             "students"],
     "weight": 0.05,  # over the never-too-late row (0.63), which "as an adult" also reaches
     "ask": "",
     "answers": ["For adults, the ukulele is the quickest win: four soft nylon strings, and three or four chords play "
                 "hundreds of songs within a few weeks. Keyboard is a close second, since the notes are laid out "
                 "in a line and you can play melody and chords early on, and harmonica, the cajon and acoustic "
                 "guitar are friendly starts too. Pick the one whose music you love, since that's what keeps "
                 "adults practicing."]},
    {"id": "music.genre.subgenres",
     "any": ["subgenre*", "sub genre*"],
     "also": [_GENRE_WORDS],
     "not": _SUB_NOT,
     "weight": 0.1,
     "ask": "",
     "answers": [_subgenres]},
    {"id": "music.genre.types_of",
     "any": ["types of", "kinds of", "styles of", "forms of", "branches of", "genres of", "categories of",
             "different types", "different kinds", "different styles", "main types", "main styles", "main kinds"],
     "also": [_GENRE_MUSIC],
     "not": _SUB_NOT,
     "weight": 0.05,  # over the popular-artists list row (0.52)
     "ask": "",
     "answers": [_subgenres]},
]
