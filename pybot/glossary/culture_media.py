"""Culture and media concepts: film and TV terms, music practice and styles, hobbies and
crafts, sports culture, and weather terms not covered in earth_space."""

TERMS = [
    # film and TV
    {"term": "k drama", "aka": ["k-drama", "kdrama", "korean drama", "korean dramas", "k dramas"],
     "def": "A K-drama is a Korean TV series, usually a single season of about 12 to 20 episodes, known for romance, "
            "emotional storytelling and polished production. Crash Landing on You and Squid Game are global hits."},
    {"term": "bollywood",
     "def": "Bollywood is the Hindi-language film industry based in Mumbai, India, one of the largest in the world, "
            "famous for colorful musicals with song-and-dance numbers, romance and drama."},
    {"term": "nollywood",
     "def": "Nollywood is Nigeria's film industry, one of the world's most prolific, producing thousands of films a "
            "year, many now streaming globally."},
    {"term": "indie film", "aka": ["independent film", "indie films", "independent films", "indie movie"],
     "def": "An indie (independent) film is made outside the big Hollywood studios, usually on a smaller budget, often "
            "with more personal or experimental stories, and shown at festivals like Sundance."},
    {"term": "film noir",
     "def": "Film noir is a style of dark, moody crime drama from 1940s and 1950s Hollywood, with cynical detectives, "
            "femmes fatales, shadowy black-and-white cinematography and rain-slicked city streets."},
    {"term": "spoiler", "aka": ["spoilers"],
     "def": "A spoiler is information that reveals important plot points of a movie, show, book or game, like the "
            "ending or a big twist, before someone has seen it. People often add a spoiler warning first."},
    {"term": "cliffhanger",
     "def": "A cliffhanger is an ending that leaves the story unresolved at a moment of suspense, like a character in "
            "danger, so the audience is desperate to see the next episode or book."},
    {"term": "plot twist",
     "def": "A plot twist is an unexpected turn in a story that changes how you understand what came before, like the "
            "famous reveal in The Sixth Sense."},
    {"term": "easter egg", "sense": ["movie", "movies", "film", "game", "games", "video", "show", "hidden", "secret",
                                      "software", "app", "marvel", "reference"],
     "def": "In movies, games and software, an Easter egg is a hidden joke, message or reference tucked in for fans to "
            "find, like cameos and in-jokes in Marvel films."},
    {"term": "fandom", "aka": ["fan base", "fanbase"],
     "def": "A fandom is the community of passionate fans of a show, band, book series or game, who share fan art, fan "
            "fiction, theories and meetups, like Swifties or Potterheads."},
    {"term": "immersive theater", "aka": ["immersive theatre", "immersive experience"],
     "def": "Immersive theater lets the audience move through the performance space and sometimes interact with "
            "actors, rather than sitting in seats, like Sleep No More in New York."},
    {"term": "trivia night", "aka": ["pub quiz", "quiz night"],
     "def": "Trivia night, or a pub quiz, is a social game where teams answer general-knowledge questions in rounds, "
            "usually at a bar or restaurant, for prizes and bragging rights."},
    {"term": "murder mystery party", "aka": ["murder mystery game", "murder mystery dinner"],
     "def": "A murder mystery party is a game where guests play characters from a scripted story and try to work out "
            "who the culprit is from clues revealed during the evening, often over dinner."},
    # music practice and styles
    {"term": "music therapy",
     "def": "Music therapy is the use of music by a trained therapist to support health and wellbeing, through "
            "listening, singing, playing instruments or songwriting. It helps with stress, anxiety, pain, dementia, "
            "autism and recovery from strokes."},
    {"term": "music theory",
     "def": "Music theory is the study of how music works: notes, scales, chords, keys, rhythm and how they fit "
            "together. Knowing the basics helps you read music, improvise and write songs."},
    {"term": "ear training",
     "def": "Ear training is practice that helps musicians recognize notes, intervals, chords and rhythms just by "
            "listening. Apps and singing along with a piano make it easier to play by ear."},
    {"term": "perfect pitch", "aka": ["absolute pitch"],
     "def": "Perfect (absolute) pitch is the rare ability to name or sing any musical note without a reference note, "
            "found in roughly 1 in 10,000 people. Relative pitch, recognizing notes in relation to each other, can be "
            "learned by anyone."},
    {"term": "sight reading", "aka": ["sight-reading", "sight read"],
     "def": "Sight-reading is playing or singing a piece of written music you've never seen before, at first glance. "
            "Practicing a few minutes of new, easy music every day is the way to get better at it."},
    {"term": "daw", "aka": ["digital audio workstation"],
     "def": "A DAW (digital audio workstation) is software for recording, editing and producing music on a computer, "
            "like GarageBand, Ableton Live, FL Studio or Logic Pro."},
    {"term": "home recording", "aka": ["home studio", "home recording studio"],
     "def": "Home recording means making music recordings in your own space, usually with a computer and DAW, an audio "
            "interface, a microphone and headphones. Soft furnishings help tame room echo."},
    {"term": "sampling", "sense": ["music", "song", "songs", "hip", "hop", "beat", "beats", "producer", "record",
                                   "track", "rap"],
     "def": "In music, sampling is taking a piece of an existing recording, like a drum beat or vocal line, and reusing "
            "it in a new track, a cornerstone of hip-hop and electronic music."},
    {"term": "auto tune", "aka": ["autotune", "auto-tune"],
     "def": "Auto-Tune is audio software that corrects singers' pitch; pushed to extremes, it creates the robotic vocal "
            "effect heard in songs by T-Pain and Cher's Believe."},
    {"term": "ambient music", "aka": ["ambient"],
     "def": "Ambient music is atmospheric, slowly unfolding music focused on mood and texture rather than beat or "
            "melody, often used for relaxing or focusing. Brian Eno coined the term in the 1970s."},
    {"term": "world music",
     "def": "World music is a broad label for traditional and popular music from around the globe, especially outside "
            "the English-speaking mainstream, like Afrobeat, flamenco, qawwali and bossa nova."},
    {"term": "afrobeats",
     "def": "Afrobeats is a pop music style from West Africa, especially Nigeria and Ghana, mixing local rhythms with "
            "hip-hop, dancehall and R&B, with stars like Burna Boy and Wizkid."},
    # Not the same genre as afrobeats, which took its name decades later.
    {"term": "afrobeat", "no_plural": True,  # "afrobeats" is the newer genre's own row
     "def": "Afrobeat is a 1970s style from Nigeria, created by Fela Kuti, that mixes West African highlife and "
            "Yoruba rhythms with jazz and funk in long, horn-driven grooves, often with political lyrics. Tony "
            "Allen, its drummer, shaped the beat."},
    {"term": "flamenco",
     "def": "Flamenco is a passionate art form from southern Spain combining guitar, singing, rhythmic hand clapping "
            "and dramatic dance with stamping footwork."},
    {"term": "mariachi",
     "def": "Mariachi is traditional Mexican music played by groups with trumpets, violins, guitars and the guitarrón, "
            "wearing charro suits, often at celebrations."},
    {"term": "bluegrass",
     "def": "Bluegrass is American roots music from Appalachia, played on acoustic instruments like banjo, fiddle, "
            "mandolin, guitar and upright bass, with fast picking and high harmonies."},
    {"term": "punk rock", "aka": ["punk"],
     "def": "Punk rock is a fast, loud, raw style of rock that emerged in the mid-1970s with bands like the Ramones and "
            "the Sex Pistols, known for short songs, simple chords and a rebellious, do-it-yourself attitude."},
    {"term": "indie music", "aka": ["indie rock", "indie pop"],
     "def": "Indie music originally meant music released on independent labels, and now describes a broad alternative "
            "rock and pop style with a DIY spirit, from bands like Arctic Monkeys and Vampire Weekend."},
    {"term": "grunge",
     "def": "Grunge is a 1990s rock style from Seattle, with heavy, distorted guitars and angsty lyrics, led by Nirvana, "
            "Pearl Jam and Soundgarden, plus a flannel-and-ripped-jeans fashion."},
    {"term": "motown",
     "def": "Motown is the Detroit record label founded by Berry Gordy in 1959 and its soulful, catchy sound, with "
            "artists like Stevie Wonder, the Supremes, Marvin Gaye and the Jackson 5."},
    {"term": "disco",
     "def": "Disco is upbeat dance music from the 1970s with a steady four-on-the-floor beat, lush strings and soulful "
            "vocals, like the Bee Gees and Donna Summer, made for dancing at clubs."},
    {"term": "house music", "aka": ["techno", "techno music"],
     "def": "House music is electronic dance music born in Chicago in the early 1980s, with a steady four-beat kick "
            "drum around 120 to 130 BPM; techno, from Detroit, is its darker, more mechanical cousin."},
    {"term": "jazz improvisation", "aka": ["improvising", "musical improvisation"],
     "def": "Improvisation in music is making up melodies and solos on the spot, usually over a song's chords, a "
            "central part of jazz and blues."},
    # hobbies and crafts
    {"term": "macrame", "aka": ["macramé"],
     "def": "Macramé is a craft of knotting cord or rope into decorative patterns, used for plant hangers, wall "
            "hangings and keychains. You only need a few basic knots, like the square knot, to start."},
    {"term": "quilting",
     "def": "Quilting is sewing layers of fabric together, a decorative pieced top, a soft batting middle and a "
            "backing, often in geometric patterns, to make warm blankets and wall art."},
    {"term": "sewing",
     "def": "Sewing is joining fabric with stitches by hand or with a sewing machine, to make or repair clothes, bags "
            "and home items. Hemming pants and sewing on buttons are good first skills."},
    {"term": "cross stitch", "aka": ["cross-stitch", "counted cross stitch"],
     "def": "Cross-stitch is a form of embroidery where X-shaped stitches are sewn on a grid fabric, following a "
            "pattern chart, to build up a picture. It's relaxing and easy to learn."},
    {"term": "needlepoint",
     "def": "Needlepoint is embroidery worked on a stiff open-weave canvas, covering it completely with yarn stitches, "
            "often used for cushions and ornaments."},
    {"term": "candle making",
     "def": "Candle making is melting wax, like soy or beeswax, adding fragrance and color, and pouring it into "
            "containers around a wick to set. It's an easy, fun craft for gifts."},
    {"term": "soap making", "aka": ["melt and pour soap", "cold process soap"],
     "def": "Soap making is crafting your own soap, either by melting and pouring a ready-made soap base with scents "
            "and colors, or by the cold-process method, which mixes oils with lye and needs careful safety gear."},
    {"term": "resin art", "aka": ["epoxy resin art"],
     "def": "Resin art uses clear epoxy resin, often tinted with pigments, poured into molds or over surfaces to make "
            "coasters, jewelry, trays and glossy artwork. Wear gloves and work in a ventilated space."},
    {"term": "diamond painting",
     "def": "Diamond painting is a craft where you stick tiny resin rhinestones onto a sticky, color-coded canvas, a "
            "bit like paint by numbers, to make a sparkling picture."},
    {"term": "paint by numbers", "aka": ["paint by number"],
     "def": "Paint by numbers is a kit with a canvas divided into numbered sections and matching numbered paints, so "
            "anyone can fill in a complete picture."},
    {"term": "urban sketching",
     "def": "Urban sketching is drawing scenes from life on location, like streets, cafés and buildings, often in a "
            "small sketchbook with pen and watercolor, to capture everyday places."},
    {"term": "digital art", "aka": ["digital painting", "digital drawing", "digital illustration"],
     "def": "Digital art is art made with digital tools, like drawing on a tablet with an app such as Procreate or "
            "Photoshop, 3D modeling or pixel art."},
    {"term": "metal detecting",
     "def": "Metal detecting is searching for buried coins, jewelry and relics with a handheld detector, on beaches, "
            "parks and fields. Get permission and check local laws first."},
    {"term": "coin collecting", "aka": ["numismatics"],
     "def": "Coin collecting, or numismatics, is collecting and studying coins and banknotes, often by country, year "
            "or theme. Condition and rarity decide a coin's value."},
    {"term": "model building", "aka": ["scale models", "model kits", "model making"],
     "def": "Model building is assembling detailed small-scale replicas of planes, cars, ships, trains or buildings "
            "from kits, then painting them. It builds patience and fine motor skills."},
    {"term": "larp", "aka": ["live action role playing", "live action role play", "larping"],
     "def": "LARP (live-action role-playing) is a game where players physically act out their characters in costume, "
            "often in fantasy or sci-fi stories, over hours or whole weekends."},
    {"term": "tabletop games", "aka": ["tabletop gaming", "tabletop game"], "no_plural": True,
     "def": "Tabletop games are games played on a table: board games, card games, miniature war games and role-playing "
            "games like Dungeons & Dragons."},
    {"term": "beekeeping", "aka": ["apiculture"],
     "def": "Beekeeping is keeping colonies of honey bees in hives to collect honey and beeswax and to help pollinate "
            "plants. Beginners usually start with one or two hives and a local mentor."},
    {"term": "homebrewing", "aka": ["home brewing", "homebrew"],
     "def": "Homebrewing is making your own beer, cider or kombucha at home with a basic kit: fermenting a sugary "
            "liquid with yeast, then bottling it."},
    {"term": "foraging",
     "def": "Foraging is gathering wild food, like berries, mushrooms, nuts and greens, from nature. Only eat what you "
            "can identify with complete certainty, since some look-alikes are poisonous."},
    {"term": "stargazing", "aka": ["amateur astronomy"],
     "def": "Stargazing is observing the night sky, the Moon, planets, stars and meteor showers, with your eyes, "
            "binoculars or a telescope. Dark spots away from city lights and a sky-map app make it easy to start."},
    {"term": "ham radio", "aka": ["amateur radio"],
     "def": "Ham (amateur) radio is a hobby of talking to people around the world over radio, using licensed "
            "frequencies. You need to pass a short test to get a license, and hams also help in emergencies."},
    {"term": "kite flying",
     "def": "Kite flying is flying a light frame covered in fabric or paper on a long string, using the wind. Open "
            "spaces away from trees and power lines and a steady breeze of about 10 to 25 km/h are ideal."},
    {"term": "juggling",
     "def": "Juggling is keeping several objects, like balls or clubs, in the air by throwing and catching them in a "
            "pattern. Most people learn the basic three-ball cascade within a few weeks of practice."},
    # sports culture
    {"term": "sportsmanship", "aka": ["good sportsmanship", "fair play"],
     "def": "Sportsmanship is playing fairly and respectfully: following the rules, shaking hands, winning without "
            "gloating, losing without blaming others and respecting referees and opponents."},
    {"term": "doping", "aka": ["performance enhancing drugs", "peds"],
     "def": "Doping is using banned substances, like steroids or EPO, to boost athletic performance. Anti-doping "
            "agencies test athletes, and positive tests lead to bans and stripped medals."},
    {"term": "adaptive sports", "aka": ["adapted sports", "parasports", "para sports", "disability sports"],
     "def": "Adaptive sports are sports modified so people with disabilities can play, like wheelchair basketball, "
            "sitting volleyball, blind soccer and para swimming, from local clubs up to the Paralympics."},
    {"term": "wheelchair basketball",
     "def": "Wheelchair basketball is basketball played by athletes in specially designed sports wheelchairs, on a "
            "regular court with the same hoop height. It's a Paralympic sport played in about 100 countries."},
    {"term": "extreme sports", "aka": ["action sports", "extreme sport"], "no_plural": True,
     "def": "Extreme sports are high-adrenaline activities with speed, height or risk, like skydiving, BMX, "
            "snowboarding, rock climbing, surfing big waves and base jumping."},
    {"term": "ultimate frisbee", "aka": ["ultimate"],
     "def": "Ultimate frisbee is a fast, non-contact team sport where players pass a flying disc down the field and "
            "score by catching it in the end zone; you can't run with the disc, and players referee themselves."},
    {"term": "disc golf", "aka": ["frisbee golf", "frolf"],
     "def": "Disc golf is played like golf, but you throw a flying disc at a metal basket target in as few throws as "
            "possible. Many parks have free courses."},
    {"term": "padel", "aka": ["padel tennis"],
     "def": "Padel is a racket sport mixing tennis and squash, played in doubles on a small enclosed court with glass "
            "walls you can bounce the ball off, using solid paddles. It's easy to pick up and very social."},
    {"term": "spikeball", "aka": ["roundnet"],
     "def": "Spikeball (roundnet) is a two-on-two game where teams hit a small ball down onto a round, trampoline-like "
            "net so the other team can't return it, with up to three touches per side."},
    {"term": "skateboarding",
     "def": "Skateboarding is riding and doing tricks on a skateboard, from cruising to ollies, kickflips and grinds at "
            "skate parks. It became an Olympic sport in 2021; wear a helmet and pads when starting."},
    {"term": "surfing",
     "def": "Surfing is riding ocean waves standing on a surfboard. Beginners do best on a big foam board in small, "
            "gentle waves, ideally with a lesson."},
    {"term": "snowboarding",
     "def": "Snowboarding is sliding down snowy slopes standing sideways on a single board, with both feet strapped in. "
            "Most beginners can link turns after two or three days with lessons."},
    {"term": "kayaking", "aka": ["kayak"],
     "def": "Kayaking is paddling a small, narrow boat with a double-bladed paddle, on lakes, rivers or the sea. "
            "Sit-on-top kayaks are stable and great for beginners; always wear a life jacket."},
    # weather terms
    {"term": "atmospheric river",
     "def": "An atmospheric river is a long, narrow band of moisture flowing through the sky, like a river of water "
            "vapor, that can dump heavy rain and snow when it hits land, as often happens on the US West Coast."},
    {"term": "derecho",
     "def": "A derecho is a long-lived, fast-moving line of severe thunderstorms with damaging straight-line winds, "
            "often over 90 km/h, that can travel hundreds of kilometers."},
    {"term": "heat dome",
     "def": "A heat dome forms when a strong area of high pressure parks over a region and traps hot air beneath it, "
            "like a lid on a pot, causing a long, intense heat wave."},
    {"term": "dust storm", "aka": ["sandstorm", "sand storm", "haboob"],
     "def": "A dust storm or sandstorm is strong wind lifting huge amounts of dust or sand into the air, cutting "
            "visibility sharply, common in deserts. If you're driving in one, pull off the road and turn off your "
            "lights."},
    {"term": "black ice",
     "def": "Black ice is a thin, nearly invisible layer of ice on roads, bridges and sidewalks that looks like wet "
            "pavement, extremely slippery and most common at night and early morning near freezing."},
    {"term": "freezing rain",
     "def": "Freezing rain falls as liquid but freezes on contact with cold surfaces, coating roads, trees and power "
            "lines in a glaze of ice. Heavy freezing rain makes an ice storm."},
    {"term": "drizzle",
     "def": "Drizzle is light rain made of very fine drops, smaller than about half a millimeter, falling gently from "
            "low clouds."},
    {"term": "overcast",
     "def": "Overcast means the sky is completely covered by clouds, so the Sun isn't visible, giving a gray, dull "
            "day."},
    {"term": "partly cloudy", "aka": ["partly sunny", "mostly cloudy", "mostly sunny"],
     "def": "Partly cloudy means clouds cover about a third to a half of the sky, with sunny spells in between; mostly "
            "cloudy means clouds cover most of it."},
    {"term": "chance of rain", "aka": ["percent chance of rain", "probability of precipitation", "chance of showers"],
     "def": "The chance of rain in a forecast is the likelihood that at least a trace of rain falls at a given spot "
            "during that period. A 40% chance means rain would fall on about 4 of 10 days with similar conditions."},
    {"term": "weather radar", "aka": ["doppler radar", "radar map"],
     "def": "Weather radar sends out radio waves that bounce off raindrops, snow and hail, showing where precipitation "
            "is and how heavy it is; Doppler radar also detects wind movement, which helps spot tornadoes."},
    {"term": "squall", "aka": ["squall line"],
     "def": "A squall is a sudden, strong burst of wind, often with rain or snow, that lasts a few minutes. A squall "
            "line is a row of thunderstorms moving together."},
    {"term": "gale", "aka": ["gale force winds", "gale warning"],
     "def": "A gale is a very strong wind, about 62 to 88 km/h (39 to 54 mph), strong enough to break twigs and make "
            "walking hard. Sailors take gale warnings seriously."},
    {"term": "la nina", "aka": ["la niña"],
     "def": "La Niña is a natural climate pattern in which the central and eastern tropical Pacific cools below normal. "
            "It's the opposite of El Niño and often brings drier winters to the southern US and wetter ones further "
            "north."},

    {"term": "easter egg",
     "def": "An Easter egg is a decorated egg, either a real dyed or painted egg or a chocolate one, given as a gift "
            "and hidden for egg hunts at Easter. Eggs have long been a symbol of spring and new life."},
]
