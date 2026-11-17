"""Music asks from angles the earlier twin rounds missed (task #652), most of which fell to a wrong
topic: when to get to a concert ("get there" took the commute row), filming a whole show and a missed
livestream (the school-play recording row), merch, a road-trip playlist (the road-trip prep tip),
whether pop stars write their own songs ("stars" took astronomy), greyed-out streaming songs, upright vs
grand pianos, the first synth players and what a synth's knobs do, what a first instrument costs (the
learning-time cell), the oldest song and the Grammy record."""

# Live music words. A bare "show" is as often a TV show, so it never counts alone.
_CONCERT = ["concert", "concerts", "gig", "gigs", "headliner", "opening act", "opener", "band", "bands", "singer",
            "rapper", "tour", "live music", "doors open", "mosh pit"]
# Screens, stages and games that share "show", "film", "record", "merch" and "the whole time" with concerts.
_SCREEN = ["tv", "television", "series", "episode*", "season", "seasons", "netflix", "hulu", "disney", "binge*",
           "sitcom*", "anime", "cartoon*", "movie*", "film festival*", "cinema", "screening*", "theater", "theatre",
           "broadway", "play", "game", "games", "gaming", "video game*", "youtuber*", "streamer*", "podcast*",
           "book", "books", "magic show*", "comedy", "stand up", "talk show*", "game show*", "reality show*",
           "awards", "wrestling", "sports", "match", "matches"]
# School and family performances are education.event.* (recording rules, nerves, costumes).
_SCHOOL = ["school", "recital", "recitals", "nativity", "school play", "the play", "musical", "assembly",
           "talent show", "kid's", "son's", "daughter's", "child's", "grandson*", "granddaughter*", "class",
           "classroom", "teacher*", "wedding", "graduation", "ballet", "church", "pta"]
_SYNTH = ["synth", "synths", "synthesizer", "synthesizers", "synthesiser", "synthesisers", "moog", "minimoog"]


def _budget(turn, ctx):
    padded = " %s " % turn.text
    for words, text in _BUDGET:
        if any((" %s " % w) in padded or (w.endswith("*") and (" %s" % w[:-1]) in padded) for w in words):
            return text
    return ("For most first instruments, about $150 to $300 buys one that plays well and stays in tune; below "
            "that, high strings, sticky keys or leaky pads make practice harder. Renting for $20 to $40 a month "
            "is a cheap way to find out whether it sticks.")


# First match wins, so "bass guitar" and "electric guitar" come before "guitar", "digital piano" before "piano".
_BUDGET = (
    (("bass guitar*", "bass"),
     "A first bass guitar plus a small practice amp costs about $250 to $400, for example a Squier or Yamaha bass "
     "with a 15- to 25-watt amp."),
    (("electric guitar*",),
     "A good first electric guitar plus a small practice amp costs about $200 to $350, for example a Squier "
     "Stratocaster or Epiphone Les Paul with a 10- to 20-watt amp."),
    (("acoustic guitar*", "guitar", "guitars"),
     "Plan on about $150 to $300 for a first acoustic guitar: a Yamaha FG800, Fender CD-60S or similar plays and "
     "stays in tune far better than sub-$100 ones, whose high strings hurt beginners' fingers."),
    (("ukulele*", "uke", "ukes"),
     "A good beginner ukulele costs about $50 to $100, such as a Kala KA-15S or Lanikai LU-21; $20 toy ones "
     "rarely stay in tune."),
    (("violin*", "fiddle*", "viola*", "cello*"),
     "Renting is the smart start for strings, about $15 to $40 a month and often credited toward buying. A decent "
     "beginner violin outfit costs about $200 to $500; under $100 they're usually hard to keep in tune."),
    (("digital piano*", "piano", "pianos"),
     "A digital piano with 88 weighted keys, like the Yamaha P-145 or Roland FP-10, costs about $450 to $700, and "
     "a good used upright piano about $1,000 to $3,000 plus moving and a tuning."),
    (("keyboard*",),
     "A 61-key beginner keyboard costs about $100 to $200; if proper lessons are the plan, spend about $450 to "
     "$700 on an 88-key digital piano with weighted keys instead."),
    (("electronic drum*", "e kit*", "drum kit*", "drum set*", "drums", "drum"),
     "A starter electronic kit with mesh heads, like the Alesis Nitro Max or Roland TD-02, costs about $300 to "
     "$500, and a complete beginner acoustic kit with cymbals about $400 to $700; add a stool, sticks and "
     "headphones or earplugs."),
    (("saxophone*", "sax"),
     "A reliable student alto saxophone from Yamaha or Jupiter costs about $1,000 to $2,000 new, so many families "
     "rent for $30 to $50 a month first; unbranded $300 horns tend to leak and need repairs."),
    (("trumpet*", "trombone*"),
     "A good student trumpet or trombone costs about $500 to $1,200 new from brands like Yamaha, Jupiter or Bach, "
     "or rent one for about $20 to $40 a month to start."),
    (("flute*", "clarinet*"),
     "A student flute or clarinet from Yamaha or Jupiter costs about $500 to $1,000 new, so renting for about $20 "
     "to $35 a month is a common first step; very cheap ones often have leaky pads."),
)
_INSTRUMENTS = ["instrument", "instruments", "guitar", "guitars", "electric guitar*", "acoustic guitar*", "bass guitar*",
                "ukulele*", "uke", "violin*", "fiddle*", "viola*", "cello*", "piano", "pianos", "digital piano*",
                "keyboard*", "drum kit*", "drum set*", "electronic drum*", "drums", "saxophone*", "sax", "trumpet*",
                "trombone*", "flute*", "clarinet*"]


def _oldest(turn, ctx):
    if any(w in turn.text for w in ("recorded", "recording", "recordings")):
        return ("The oldest known recording of a song is a snippet of the French folk song Au Clair de la Lune, "
                "captured in 1860 by Edouard-Leon Scott de Martinville on his phonautograph, 17 years before "
                "Edison's phonograph. It was only played back in 2008, when researchers turned the soot tracings "
                "into sound.")
    return ("The oldest known written song is the Hurrian Hymn No. 6, a hymn to the goddess Nikkal carved on clay "
            "tablets about 3,400 years ago in Ugarit, in today's Syria. The oldest complete song that survives with "
            "its melody is the Seikilos epitaph, a short Greek song engraved on a gravestone around the 1st century "
            "AD.")


ENTRIES = [
    {"id": "music.concert.arrive_time",
     "any": ["how early", "arrive", "arriving", "get there", "get to the venue", "get to the concert", "get to the show",
             "get to a concert", "get to a show", "show up", "be there", "get in"],
     "also": [_CONCERT,
              ["how early", "early", "what time", "when should", "how long before", "how soon", "before the show",
               "before doors", "before it starts", "before the start", "before the concert"]],
     # General admission spots are ent.outing_aspects.ga_arrival.
     "not": _SCHOOL + _SCREEN + ["general admission", "ga", "the pit", "floor ticket*", "standing ticket*", "airport",
                                 "flight*", "dog show*", "car show*", "trade show*", "job fair", "interview", "parking",
                                 "leave", "festival", "festivals"],
     "ask": "",
     "weight": 0.1,
     "answers": ["With a reserved seat, arriving 30 to 45 minutes before the start time is plenty, since an opening "
                 "act usually plays first and the headliner tends to come on an hour or more after doors open. For "
                 "standing room or a small club, get there around when doors open if you want to be near the "
                 "stage, and allow extra time for security lines and the merch stand."]},
    {"id": "music.concert.filming_etiquette",
     "any": ["film", "filming", "films", "record", "recording", "video", "videos", "videoing", "phone up", "phones up",
             "through my phone", "through a screen", "the whole concert", "the whole show", "the entire concert",
             "the entire show", "whole set", "the whole time", "every song"],
     "also": [_CONCERT,
              ["rude", "annoying", "annoy*", "okay", "ok", "acceptable", "etiquette", "bad manners", "inconsiderate",
               "bother*", "is it bad", "should i", "do people mind", "mind if", "frowned upon", "allowed", "the whole",
               "entire", "every song"]],
     # Camera settings are music.concert.photography, fixing a clip's sound music.concert.video_audio.
     "not": _SCHOOL + _SCREEN + ["camera settings", "lens", "shutter", "aperture", "iso", "blurry", "grainy", "edit", "editing",
                       "audio", "sound quality", "muffled", "distort*", "crackl*", "upload*", "copyright*", "sell",
                       "selling", "livestream*", "live stream*", "record deal*", "record label*", "my band", "our band"],
     "ask": "",
     "weight": 0.15,
     "answers": ["Filming a song or two is fine at most concerts, but holding your phone up for the whole show blocks "
                 "the view of everyone behind you, and you end up watching through a screen. Keep clips short, hold "
                 "the phone at chest height with the screen dimmed and no flash, then put it away; some artists run "
                 "phone-free shows with sealed pouches, so check the ticket rules."]},
    {"id": "music.concert.merch",
     "any": ["merch", "merchandise", "band shirt*", "band tee*", "band t shirt*", "tour shirt*", "tour tee*",
             "tour t shirt*", "concert shirt*", "concert tee*", "concert t shirt*", "merch stand*", "merch table*",
             "merch booth*", "merch line*"],
     "also": [["before", "after", "when", "buy", "buying", "get", "sell out", "sold out", "line", "lines", "queue*",
               "worth", "cost*", "price*", "how much", "cash", "card", "cards", "expensive", "online"],
              # Franchise merch (a film, a game, a cartoon) is shopping, not the merch stand.
              _CONCERT + ["merch stand*", "merch table*", "merch booth*", "merch line*", "venue", "encore",
                          "festival", "festivals"]],
     "not": _SCREEN + ["sell", "selling", "sells", "design*", "print*", "make merch", "making merch", "our merch",
                       "my band's", "company", "business", "brand", "swag", "etsy", "shopify", "wash*", "shrink*",
                       "frame", "quilt*", "team", "jersey*"],
     "ask": "",
     # The venues module's merch-stand answer (0.68) is about prices, not when to buy.
     "weight": 0.15,
     "answers": ["If there's something you really want, buy it before the show or while the opener plays: popular "
                 "sizes sell out, and the line after the encore can take ages. Expect about $40 to $60 for a tour "
                 "T-shirt and $70 or more for a hoodie, most stands take cards, and many tours sell the same items on "
                 "the artist's official store afterward, so you don't have to carry it all night."]},
    {"id": "music.concert.stream_replay",
     "any": ["missed", "miss", "replay", "replays", "rewatch", "re watch", "watch it later", "watch later",
             "watch it again", "on demand", "watch it after", "afterwards", "afterward", "catch up", "recording of it",
             "recorded", "could not make", "can not make", "could not watch", "was not able to watch", "too late",
             "time zone*", "at work during"],
     "also": [["livestream*", "live stream*", "streamed concert*", "virtual concert*", "online concert*",
               "streaming concert*", "concert stream*", "live streamed", "streamed live", "stream of the concert",
               "streamed show*", "virtual show*", "online show*"],
              ["concert", "concerts", "gig", "gigs", "band", "bands", "singer", "rapper", "artist", "artists", "festival",
               "festivals", "dj set*", "tour", "music", "musician*"]],
     "not": _SCHOOL + _SCREEN + ["lecture*", "webinar*", "classes", "sermon*", "service", "funeral*", "my stream",
                                 "my own stream"],
     "ask": "",
     "weight": 0.15,
     "answers": ["Often, yes. Most paid livestreams on platforms like Veeps, Nugs or Moment House stay on demand for "
                 "ticket holders for 24 to 72 hours, and some for weeks, so check your ticket email or the event "
                 "page. Free YouTube premieres usually stay up as a regular video unless the artist takes them down."]},
    {"id": "music.playlist.road_trip",
     "any": ["road trip*", "roadtrip*", "long drive*", "car ride*", "car journey*", "long car trip*", "drive across"],
     "also": [["playlist*", "songs", "song", "tunes", "music", "singalong*", "sing along*", "album*", "listen to"]],
     "not": ["podcast*", "audiobook*", "game", "games", "snack*", "pack*", "bluetooth", "aux", "speaker*",
             "radio station*", "distract*", "safe", "safety", "tired", "awake", "sleepy", "drowsy", "carsick*",
             "car sick*", "nausea", "kids songs", "children's songs", "nursery", "movie*", "tv", "show", "shows"],
     "ask": "",
     # A season or occasion in the message ("this summer") otherwise takes that occasion's song list (0.72).
     "weight": 0.2,
     "answers": ["Road-trip favorites: Life Is a Highway (Rascal Flatts), On the Road Again (Willie Nelson), Born to "
                 "Be Wild (Steppenwolf), Don't Stop Believin' (Journey), Mr. Brightside (The Killers), Fast Car "
                 "(Tracy Chapman) and Take Me Home, Country Roads (John Denver). Mix big singalongs with calmer "
                 "stretches, and download the playlist before you leave, since signal drops on long highways."]},
    {"id": "music.pop.songwriting",
     "any": ["write their own", "write his own", "write her own", "writes their own", "writes his own",
             "writes her own", "wrote their own", "wrote his own", "wrote her own", "write all their",
             "write all of their", "write so many", "write their songs", "write their music", "write their lyrics",
             "write the songs", "who writes", "write them themselves", "write it themselves", "songwriter",
             "songwriters", "ghostwrit*", "ghost writ*", "songwriting team*", "writing team*", "write hits",
             "write hit songs", "write their hits"],
     "also": [["pop star*", "pop singer*", "pop artist*", "pop act*", "pop song*", "pop music", "pop hits", "hit songs",
               "hits", "chart hits", "singer", "singers", "stars", "artists", "musicians", "taylor swift",
               "ariana grande", "dua lipa", "rihanna", "katy perry", "justin bieber", "britney spears",
               "sabrina carpenter", "olivia rodrigo", "billie eilish", "ed sheeran", "harry styles", "lady gaga",
               "adele", "bruno mars", "the weeknd", "selena gomez", "miley cyrus", "k pop"],
              ["song", "songs", "music", "lyrics", "hits", "hit", "album", "albums", "pop", "track", "tracks",
               "material"]],
     "not": ["book*", "novel*", "poem*", "essay*", "script*", "screenplay*", "code", "letter*", "speech*", "blog*",
             "my own song*", "write my own", "write a song", "learn*", "how do i write", "how can i write", "tips",
             "become a songwriter", "career", "job"],
     "ask": "",
     # "Does Taylor Swift write her own songs?" otherwise takes her best-known songs.
     "weight": 0.1,
     "answers": ["Many pop hits come from teams: the singer often co-writes with professional songwriters and "
                 "producers, and Max Martin alone has co-written more than 25 US No. 1 hits for acts like Britney "
                 "Spears, Katy Perry and The Weeknd. Others write most of their own material, like Taylor Swift, Ed "
                 "Sheeran, Lady Gaga, and Billie Eilish with her brother Finneas."]},
    {"id": "music.stream.greyed_out",
     "any": ["grey", "gray", "greyed", "grayed", "greyed out", "grayed out", "unavailable", "unplayable", "disappeared",
             "disappearing", "vanished", "missing from", "removed from", "gone from", "taken down", "no longer available",
             "not available"],
     "also": [["spotify", "apple music", "youtube music", "amazon music", "tidal", "deezer", "pandora", "playlist*",
               "liked songs", "library"],
              ["song", "songs", "track", "tracks", "album", "albums"]],
     "not": ["hair", "beard", "screen", "wallpaper", "podcast*"],
     "ask": "",
     "answers": ["Greyed-out or vanished songs usually aren't licensed in your country anymore: the label pulled them, "
                 "a licensing deal ran out, or the track was re-released as a new version. Search for the song "
                 "again, since the new version often plays fine and can be re-added; songs you added as local files "
                 "need Local Files switched on in settings."]},
    {"id": "music.piano.upright_vs_grand",
     "any": ["upright", "uprights", "upright piano*"],
     "also": [["grand", "grands", "baby grand*", "grand piano*"]],
     "not": ["vacuum*", "freezer*", "bass", "posture", "sit upright", "stand upright", "seat*"],
     "ask": "",
     "weight": 0.1,
     "answers": ["For most homes an upright is the better choice: it fits against a wall, costs about $4,000 to "
                 "$10,000 new (often under $2,000 used) and still has real hammers and strings. A grand sounds fuller "
                 "and its action repeats faster, since the strings lie flat, but even a baby grand needs about 5 by 5 "
                 "feet of floor and starts around $10,000 new."]},
    {"id": "music.synth.early_artists",
     "any": ["first musicians", "first musician", "first bands", "first band", "first artists", "first artist",
             "first to use", "first people to use", "first person to use", "early synth*", "pioneer*",
             "popularized", "popularised", "made synths popular", "made the synth popular", "made synthesizers popular",
             "made the synthesizer popular", "made them popular", "which bands", "what bands", "which artists",
             "what artists", "which musicians", "what musicians", "become popular",
             "became popular", "get popular", "got popular", "famous for", "known for", "who used", "bands that used",
             "artists that used", "songs that use", "songs with synth*", "synth heavy", "famous synth*"],
     "also": [_SYNTH],
     "not": ["buy", "buying", "beginner*", "should i", "budget", "cheap*", "worth it", "learn*", "app", "apps",
             "plugin*", "software", "synthwave", "synth pop", "synthpop"],
     "ask": "",
     "weight": 0.1,
     "answers": ["Wendy Carlos's Switched-On Bach (1968) made the Moog synthesizer famous, and in the 1970s Kraftwerk, "
                 "Stevie Wonder, Pink Floyd, Herbie Hancock and Giorgio Moroder, on Donna Summer's I Feel Love, "
                 "carried synths into pop, funk and disco. In the 1980s cheaper models like the Yamaha DX7 became the "
                 "sound of bands such as Depeche Mode and New Order."]},
    {"id": "music.synth.controls",
     "any": ["knob", "knobs", "dial", "dials", "controls", "sliders", "slider", "faders", "oscillator", "oscillators",
             "filter", "filters", "cutoff", "resonance", "envelope", "envelopes", "adsr", "lfo", "lfos"],
     "also": [_SYNTH + ["korg", "arturia", "minilogue", "microfreak"],
              ["what do", "what does", "what is", "what are", "how do", "how does", "explain", "mean", "means",
               "meaning", "work", "works", "understand", "confus*", "all the", "overwhelm*", "make sense",
               "figure out", "basics"]],
     "not": ["buy", "price", "cost*", "worth", "vocal*", "voice", "instagram", "snapchat", "photo*", "camera*"],
     "ask": "",
     "answers": ["Most synths follow the same chain. Oscillators make the raw tone (saw, square or sine waves), the "
                 "filter shapes it, with cutoff making it brighter or darker and resonance adding bite, and the "
                 "envelope (ADSR: attack, decay, sustain, release) sets how each note starts and fades. LFOs add "
                 "movement like wobble or vibrato; start from a preset and turn one knob at a time to hear it."]},
    {"id": "music.gear.first_budget",
     "any": ["how much should i spend", "how much to spend", "how much do i need to spend", "how much should we spend",
             "how much should i pay", "how much to pay", "how much should we pay", "how much does a good",
             "how much does a decent", "how much is a good", "how much is a decent", "how much does a beginner",
             "how much is a beginner", "what budget", "a good budget", "budget for", "how expensive", "spend on",
             "worth spending"],
     "also": [_INSTRUMENTS],
     "not": ["lesson*", "class", "classes", "teacher*", "tutor*", "tuition", "per hour", "an hour", "concert*",
             "ticket*", "repair*", "fix*", "restring*", "strings", "string", "tuning", "tune", "insurance", "case",
             "cases", "pick", "picks", "pedal*", "moving", "move", "gaming", "mechanical", "computer", "laptop", "pc",
             "typing", "mouse", "office", "wireless keyboard", "macbook", "ipad", "tablet"],
     "ask": "",
     "weight": 0.05,
     "answers": [_budget]},
    {"id": "music.oldest_song",
     "any": ["oldest song*", "oldest known song*", "oldest piece of music", "oldest music", "oldest melody",
             "oldest melodies", "oldest tune*", "first song ever", "first song in history", "first song ever written",
             "first ever song", "earliest song*", "earliest known song*", "earliest music", "oldest written music",
             "oldest recorded song*", "oldest recording*", "first recorded song*", "first recording of a song",
             "first song ever recorded"],
     "not": ["playlist*", "chart*", "billboard", "spotify", "album*", "on the radio"],
     "ask": "",
     "answers": [_oldest]},
    # music.listen.identify_song has no `also` group, so these looser wordings need a song word here.
    {"id": "music.listen.name_that_song",
     "any": ["find out what it is", "find out what it was", "what it is called", "what it was called",
             "find out the name", "figure out what song", "figure out the name", "find out which song",
             "know what song", "the name of it", "do not know the name", "can not remember the name",
             "know the name", "remember the name", "forgot the name", "forget the name", "which song it was",
             "what song it was", "what song it is", "who sings it", "who sang it"],
     "also": [["song", "songs", "tune", "track", "melody", "jingle"]],
     "not": _SCREEN + ["write a song", "sing a song", "learn a song", "play a song", "dedicate", "artist", "band name",
                       "film", "films", "show", "shows", "commercial*", "advert*"],
     "ask": "",
     "weight": 0.1,
     "answers": ["If it's still playing, Shazam or SoundHound names it in a few seconds, and Siri or Google Assistant "
                 "answer 'What song is this?'. Once it's over, hum it into the Google app's search-a-song feature, "
                 "or put a line you caught in quotation marks and search for it."]},
    {"id": "music.grammys.record",
     "any": ["most grammys", "most grammy*", "grammy record*", "record for the most grammy*", "record for most grammy*",
             "most wins at the grammys", "most grammy awards"],
     "ask": "",
     "answers": ["Beyonce has won more Grammys than anyone, 35 in all: she passed conductor Georg Solti's record of "
                 "31 in 2023 and won Album of the Year for Cowboy Carter in 2025. Among groups, U2 leads with 22."]},
]
