"""More music aspects that fell to the fallback or a wrong topic: Tidal,
collaborative playlists, piano and drum tuning, drumstick sizes, a first instrument for a young
child, ABBA Voyage and "hologram" shows, recording concert audio on a phone, Indian classical
instruments, why rock bands smash guitars and why pop singers use Auto-Tune."""

# Listening offline is technology.apps_aspects.offline_music.
_SERVICES = ["spotify", "apple music", "youtube music", "amazon music", "tidal", "deezer", "pandora",
             "music app*", "streaming app*"]
# "tune" alone is also a melody ("a nice tune to play on piano").
_TUNE = ["tune my", "tune the", "tune a", "tune an", "tune his", "tune her", "tune their", "tune our", "tune it",
         "tune them", "how to tune", "tuning", "tuned", "tuner", "tuners"]
_DRUMS = ["drum", "drums", "drummer", "drumming", "percussion", "drumstick*", "snare", "drum kit*", "drum set*",
          "drumkit*"]

ENTRIES = [
    {"id": "music.one_hit_wonders",
     "any": ["one hit wonder*"],
     "also": [["examples", "example", "name", "famous", "best", "biggest", "greatest", "some", "list", "songs",
               "who", "which", "favorite", "few"]],
     "ask": "",
     "answers": ["Famous one-hit wonders include Los del Rio (Macarena), Vanilla Ice (Ice Ice Baby), Toni Basil "
                 "(Mickey), Dexys Midnight Runners (Come On Eileen), Gotye (Somebody That I Used to Know), Chumbawamba "
                 "(Tubthumping) and Carl Douglas (Kung Fu Fighting)."]},
    {"id": "music.stream.tidal",
     "any": ["tidal"],
     "also": [["worth", "good", "better", "why", "should i", "switch*", "vs", "versus", "or", "pros"]],
     "not": ["energy", "power", "wave*", "tide", "tides", "ocean", "sea", "moon", "flood*", "pool*", "river*",
             "basin", "lock", "locks", "zone*", "marsh*", "estuar*"],
     "ask": "",
     "answers": ["Tidal is worth it mainly if sound quality matters to you: about $11 a month buys lossless and hi-res "
                 "audio, and it pays artists a little more per stream than most. Spotify is stronger for playlists "
                 "and recommendations, and Apple Music includes lossless at a similar price."]},
    {"id": "music.stream.collab_playlist",
     "any": ["collaborative playlist*", "shared playlist*", "share a playlist", "share my playlist", "joint playlist*",
             "group playlist*", "playlist together", "add songs to my playlist", "add to my playlist",
             "invite* collaborators"],
     "also": [_SERVICES + ["friend*", "together", "group", "party", "partner", "family"]],
     "ask": "",
     "answers": ["On Spotify, open the playlist, tap the add-person icon or the three dots, choose Invite "
                 "collaborators and send the link: everyone who joins can add, remove and reorder songs. Apple Music "
                 "has the same option under Collaborate, and Spotify's Blend mixes two or more people's tastes into "
                 "one playlist automatically."]},
    {"id": "music.gear.piano_tuning",
     "any": _TUNE,
     "also": [["piano", "pianos"],
              ["how often", "how many times", "how much", "cost*", "when", "need", "often", "every", "year", "yearly",
               "should"]],
     "not": ["guitar*", "violin*", "ukulele*", "app", "apps", "radio", "tv", "stay tuned"],
     "ask": "",
     "answers": ["Have a piano tuned once or twice a year, ideally as the seasons change, since swings in humidity pull "
                 "the strings out of pitch; a new piano needs about four tunings in its first year. A tuning usually "
                 "costs about $100 to $200, more if it has gone years without one."]},
    {"id": "music.gear.drumsticks",
     "any": ["drumstick*", "drum stick*", "sticks", "5a", "7a", "5b", "2b"],
     "also": [_DRUMS,
              ["size", "sizes", "which", "what kind", "what type", "best", "beginner*", "weight", "thick*", "thin*",
               "light*", "heavy", "buy", "get", "difference"]],
     "not": ["chicken", "turkey", "bake*", "baking", "cook*", "fry", "fried", "grill*", "oven", "recipe*", "marinade",
             "air fryer", "roast*", "bbq", "hockey", "lacrosse", "chopstick*", "glue", "incense", "celery"],
     "ask": "",
     "answers": ["Most beginners start with 5A sticks, the medium all-rounder. 7A are thinner and lighter, good for "
                 "kids, jazz or smaller hands, while 5B and 2B are thicker for rock and building strength. Wood tips "
                 "are standard; nylon tips last longer and sound brighter on cymbals."]},
    {"id": "music.gear.drum_tuning",
     "any": _TUNE + ["tension rod*", "drum key"],
     "also": [_DRUMS + ["toms", "tom", "bass drum", "kick drum", "drum head*", "drumhead*"]],
     "not": ["steel drum*", "ear*", "eardrum*", "stay tuned", "song", "songs", "playlist*", "app"],
     "ask": "",
     "answers": ["Tighten each tension rod a little at a time in a star pattern, like the nuts on a car wheel, so the "
                 "head stays even, and tap an inch in front of each rod to check they match. Tune the snare high and "
                 "crisp, the toms from high to low across the kit, and the bass drum just past wrinkle-free for a "
                 "deep thud; a drum key is all you need."]},
    {"id": "music.gear.kid_first_instrument",
     "any": ["3 year old", "4 year old", "5 year old", "6 year old", "three year old", "four year old",
             "five year old", "six year old", "preschooler*", "kindergartner*", "kindergarten", "toddler*",
             "young child", "young children", "little one*", "young kid*", "small child", "little kid*"],
     "also": [["instrument*", "piano", "violin", "guitar", "ukulele", "keyboard", "drums", "recorder"],
              ["first", "start*", "best", "good", "which", "what", "begin*", "too young", "old enough"]],
     "not": ["toy*", "song*", "lullab*", "concert*", "class", "classes"],
     "ask": "",
     "answers": ["Around 5, piano or keyboard is the classic first instrument, since the notes are laid out clearly "
                 "and nothing hurts to play, and violin works too in tiny fractional sizes, often through the Suzuki "
                 "method. Ukulele suits small fingers, while guitar, woodwinds and brass usually wait until about 7 "
                 "to 10."]},
    {"id": "music.concert.abba_voyage",
     "any": ["abba voyage", "abbatar*", "abba avatar*", "abba hologram*", "hologram concert*", "hologram show*",
             "hologram*", "holographic"],
     "also": [["abba", "concert*", "show", "shows", "tour", "singer*", "band*", "tupac", "performer*", "music",
               "stage", "artist*"]],
     "ask": "",
     "answers": ["ABBA Voyage, in its own London arena since 2022, isn't really holograms: Industrial Light & Magic "
                 "built digital 'ABBAtars' from weeks of motion capture of the four members, shown on a giant screen "
                 "next to a live 10-piece band. Older hologram shows, like Tupac at Coachella in 2012, used a stage "
                 "illusion called Pepper's ghost."]},
    {"id": "music.concert.video_audio",
     "any": ["distort*", "crackl*", "muffled", "blown out", "clipping", "audio quality", "sound quality",
             "sounds terrible", "sounds bad", "sound terrible", "sound bad", "better audio"],
     "also": [["video", "videos", "record*", "film*", "clip", "clips"],
              ["concert*", "gig", "gigs", "show", "shows", "festival*", "live music", "band"]],
     "not": ["school", "recital", "nativity", "zoom", "call*", "podcast*", "tv", "television", "headphone*"],
     "ask": "",
     "answers": ["Phone mics overload at concert volume, which causes the crackle. Stand away from the speakers, try a "
                 "camera app with manual audio gain set low, or plug in a small external mic made for loud sources; "
                 "turning off wind-noise reduction helps too. Short clips of the loudest moments usually sound worst, "
                 "so pick quieter songs to film."]},
    {"id": "music.world.indian_instruments",
     "any": ["indian classical", "indian music", "carnatic", "hindustani", "bollywood music", "raga", "ragas"],
     "also": [["instrument*", "sitar", "tabla", "what is played", "played with", "played on"]],
     "ask": "",
     "answers": ["North Indian classical music centers on the sitar and sarod (plucked strings), the bowed sarangi, the "
                 "bansuri bamboo flute and the tabla drums, while South Indian Carnatic music uses the veena, violin, "
                 "mridangam drum and ghatam clay pot. A droning tanpura sits underneath both."]},
    {"id": "music.rock.guitar_smashing",
     "any": ["smash*", "break their guitar*", "break guitars", "breaking guitars", "destroy* their guitar*",
             "destroy* guitars", "burn* their guitar*", "set their guitar* on fire"],
     "also": [["guitar", "guitars", "instrument*"], ["band*", "rock*", "musician*", "stage", "concert*", "why"]],
     "not": ["phone", "screen", "window*", "car", "pumpkin*"],
     "ask": "",
     "answers": ["It started as theater: Pete Townshend of The Who broke his first guitar by accident on a low ceiling "
                 "in 1964, the crowd went wild, and it became part of the act; Jimi Hendrix set his on fire at "
                 "Monterey in 1967. It's a show of raw energy and rebellion, and bands often smash cheaper stand-ins, "
                 "not their best guitars."]},
    {"id": "music.pop.autotune_why",
     "any": ["auto tune", "autotune"],
     "also": [["why", "how come", "so many", "everyone", "all use", "use it", "uses it", "rely", "cheating", "fake",
               "bad", "good singers", "can they sing", "do they"]],
     "ask": "",
     "answers": ["Auto-Tune nudges off-key notes to the nearest correct pitch. Most singers use a light touch to "
                 "polish recordings fast and keep live vocals steady through dancing, while artists like T-Pain, and "
                 "Cher on Believe, push it hard on purpose for that robotic sound now all over trap and pop."]},
]
