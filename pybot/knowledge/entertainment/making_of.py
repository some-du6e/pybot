"""How famous films and shows were made: "I just watched X. How did they film...?", "Was it real or
CGI?". One entry per film, gated on a how-it-was-made word, plus the general making-of asks (flying
superheroes, own stunts, crying on cue, Foley, voice acting, de-aging, one-take shots, car chases,
fight scenes, Broadway voices). Titles that are also everyday words (Titanic, Gravity, Avatar, Dune,
Interstellar, Oppenheimer, Jaws, Barbie) also need a screen word, so history and science asks stay out.
"""

# How-it-was-made words: the ask is about the making, not the plot, the cast or where to stream it.
_HOW = ["how did they", "how do they", "how were", "how was it", "filmed", "film it",
        "film that", "film the", "film those", "film this", "film these", "filming", "shot", "shoot", "shooting",
        "made", "make", "making", "created", "done", "pull off", "pulled off", "real",
        "cgi", "computer", "computers", "digital", "effects", "special effects", "visual effects", "practical",
        "fake", "behind the scenes", "built", "build", "animatronic*", "green screen", "puppet*", "model",
        "models", "miniature*"]

# Screen context for titles that are also everyday words.
_SCREEN = ["movie", "movies", "film", "films", "filmed", "filming", "watched", "watching", "rewatched",
           "rewatching", "saw", "seen", "cinema", "imax", "scene", "scenes", "cgi", "special effects",
           "visual effects", "director", "directed", "actor", "actors", "actress", "on set", "the set",
           "behind the scenes"]

# Film words for titles that are also everyday words, plus "watched X", "X movie" and the like.
_FILM = ["movie", "film", "filmed", "filming", "scene", "scenes"]
_FILM_FX = _FILM + ["imax", "on set", "cgi", "special effects", "visual effects"]


def _seen(title):
    return [v % title for v in ("watched %s", "rewatched %s", "saw %s", "seen %s", "watching %s", "%s movie",
                                "%s film")]


# Asks about the film as a product, which these answers do not cover.
_NOT = ["box office", "money", "gross*", "earn*", "cost", "costs", "budget", "where can i watch",
        "where to watch", "stream*", "netflix", "hulu", "disney plus", "rated", "sequel*", "soundtrack", "song",
        "songs", "watch order", "in order", "worth watching", "worth it", "should i watch", "cry", "crying",
        "true story", "real story", "based on", "party", "birthday", "costume", "costumes", "halloween", "cake",
        "recipe", "recipes", "gift", "gifts"]

ENTRIES = [
    {"id": "ent.making_of.avatar_underwater",
     "any": ["way of water", "avatar", "avatar 2"],
     "also": [["underwater", "under water", "water", "ocean", "sea", "swim*", "tank", "breath", "dive", "diving",
               "free dive*", "freediv*"], _HOW],
     "not": _NOT + ["profile*", "account*", "airbender", "aang", "korra", "pfp", "discord", "roblox", "game", "games",
                    "gaming", "vr", "app", "apps", "my avatar", "your avatar", "their avatar"],
     "weight": 0.2,
     "answers": ["James Cameron's team invented underwater performance capture for it: the actors played their "
                 "scenes in a 900,000-gallon tank in California, with markers on their suits and cameras above and "
                 "below the surface. They trained as free divers to hold their breath, so no scuba bubbles spoiled "
                 "the capture, and Kate Winslet held hers for over seven minutes; Weta FX then turned the data into "
                 "the Na'vi and the ocean."],
     "ask": ""},
    {"id": "ent.making_of.avatar",
     "any": ["avatar", "na'vi", "na vi", "pandora"],
     "also": [_FILM_FX + _seen("avatar") + ["blue people", "blue aliens", "cameron", "way of water", "3d", "na'vi",
                                             "na vi"], _HOW],
     "not": _NOT + ["profile*", "account*", "airbender", "aang", "korra", "pfp", "discord", "roblox", "game", "games",
                    "gaming", "vr", "app", "apps", "my avatar", "your avatar", "their avatar", "jewelry",
                    "bracelet*", "charm*", "music", "radio", "playlist*", "box"],
     "weight": 0.15,
     "answers": ["The Na'vi are performance capture: the actors wore marker suits and head-mounted cameras that "
                 "recorded every facial twitch, and Weta turned that into the blue characters, while James Cameron "
                 "watched a rough version of Pandora live through a 'virtual camera' as he directed. The 2009 film "
                 "was also shot in 3D with camera rigs Cameron helped design, which is why it looked so different "
                 "from anything before it."],
     "ask": ""},
    {"id": "ent.making_of.lotr_hobbits",
     "any": ["lord of the rings", "lotr", "hobbit", "hobbits", "frodo", "bilbo", "gandalf", "middle earth",
             "fellowship of the ring"],
     "also": [["small", "short", "tiny", "little", "size", "sized", "height", "tall", "shorter", "smaller", "big",
               "bigger", "giant", "forced perspective"], _HOW],
     "not": _NOT + ["book", "books", "read", "food", "second breakfast"],
     "weight": 0.2,
     "answers": ["Mostly with forced perspective: Elijah Wood and Ian McKellen stood at different distances from the "
                 "camera, so a hobbit a few feet farther back looked half Gandalf's size, and sets like Bag End were "
                 "built twice, in two scales. Short and tall body doubles filled in wide shots, and for moving shots "
                 "Weta built rigs that slid actors and set pieces as the camera moved, so the illusion held."],
     "ask": ""},
    {"id": "ent.making_of.lotr",
     "any": ["lord of the rings", "lotr", "middle earth", "helm's deep", "helms deep", "mordor"],
     "also": [_HOW + ["battle*", "army", "armies", "orc*", "where", "new zealand"]],
     "not": _NOT + ["book", "books", "read", "trip", "visit", "tour*", "hobbiton"],
     "weight": 0.1,
     "answers": ["Peter Jackson shot all three films back to back in New Zealand, about 274 days of filming, using "
                 "the country's mountains and farmland as Middle-earth. Weta built huge, detailed miniatures they "
                 "called 'bigatures', used forced perspective to shrink the hobbits, and wrote software called "
                 "MASSIVE so thousands of digital orcs and soldiers could fight on their own in battles like Helm's "
                 "Deep; Gollum was Andy Serkis in a motion-capture suit."],
     "ask": ""},
    {"id": "ent.making_of.top_gun",
     "any": ["top gun", "top gun maverick"],
     "also": [_HOW + ["fly", "flying", "flew", "jet", "jets", "plane", "planes", "cockpit", "pilot", "pilots",
                      "g force*", "g forces"]],
     "not": _NOT + ["volleyball", "bar", "jacket*", "costume*", "quote*"],
     "weight": 0.2,
     "answers": ["Mostly yes: the cast rode in the back seats of real two-seat F/A-18F Super Hornets flown by Navy "
                 "pilots, with six IMAX-quality cameras mounted in the cockpit, and they pulled real G-forces after a "
                 "months-long flight training course Tom Cruise designed for them. The actors didn't fly the jets "
                 "themselves, though Cruise, a licensed pilot, flew his own P-51 Mustang, and the enemy fighters were "
                 "added digitally."],
     "ask": ""},
    {"id": "ent.making_of.oppenheimer",
     "any": ["oppenheimer", "trinity test", "trinity explosion", "trinity scene", "trinity blast"],
     "also": [_FILM_FX + _seen("oppenheimer") + ["nolan", "cillian murphy"], _HOW],
     "not": _NOT + ["documentary", "history class", "essay", "who was", "biography", "book"],
     "weight": 0.2,
     "answers": ["The Trinity blast was done without computer-generated explosions: Christopher Nolan's effects team "
                 "set off real explosions of gasoline, propane, aluminum powder and magnesium, combined with "
                 "miniatures and forced perspective, and filmed them up close in IMAX so they looked enormous. The "
                 "whole film was shot on IMAX film, and Kodak even created the first black-and-white IMAX film stock "
                 "for its black-and-white scenes."],
     "ask": ""},
    {"id": "ent.making_of.titanic",
     "any": ["titanic"],
     "also": [_FILM_FX + _seen("titanic") + ["cameron", "leonardo", "dicaprio", "kate winslet", "jack and rose"], _HOW],
     "not": _NOT + ["documentary", "ballard", "survivor*", "museum", "artifact*", "1912", "history", "wreck found",
                    "find the wreck", "found the wreck", "find", "found", "discover*", "exhibit*"],
     "weight": 0.2,
     "answers": ["For the 1997 film, James Cameron built a nearly full-size replica of the ship, about 775 feet "
                 "long, beside a huge seawater tank at a new studio in Rosarito, Mexico, and sank sections of it "
                 "with hydraulics, tilting decks and millions of gallons of water. Wide shots mixed in detailed "
                 "miniatures and digital "
                 "passengers, and the real wreck footage came from Cameron's own dives to the bottom of the "
                 "Atlantic."],
     "ask": ""},
    {"id": "ent.making_of.inception",
     "any": ["inception", "rotating hallway", "spinning hallway", "hallway fight", "rotating corridor",
             "spinning corridor", "hallway scene"],
     "also": [_HOW + ["hallway", "corridor", "spin*", "rotat*", "paris", "fold*", "zero gravity", "gravity",
                      "fight scene"]],
     "not": _NOT + ["since its inception", "since inception", "company", "business", "ending", "top fall*",
                    "totem", "meaning", "explain the plot"],
     "weight": 0.2,
     "answers": ["The spinning hallway fight was real: Christopher Nolan had a 100-foot hotel corridor built inside a "
                 "giant rotating rig in an old airship hangar in England, and it turned like a hamster wheel while "
                 "Joseph Gordon-Levitt and stunt performers fought along the walls and ceiling. The zero-gravity "
                 "scenes used wires, and the folding Paris street was the film's big digital effect."],
     "ask": ""},
    {"id": "ent.making_of.fury_road",
     "any": ["fury road*", "mad max"],
     "also": [_HOW + ["stunt", "stunts", "crash*", "car", "cars", "truck*", "vehicle*", "war rig", "pole", "poles",
                      "explosion*", "desert"]],
     "not": _NOT,
     "weight": 0.2,
     "answers": ["Mostly real: George Miller's crew built dozens of working vehicles, including the War Rig, and shot "
                 "the chases for months in the Namibian desert, with stunt performers swinging on poles above moving "
                 "trucks and real cars crashing. Computers mostly erased safety rigs, darkened skies, built the giant "
                 "sandstorm and removed Charlize Theron's left arm for Furiosa."],
     "ask": ""},
    {"id": "ent.making_of.gravity",
     "any": ["gravity"],
     "also": [_FILM + _seen("gravity") + ["sandra bullock", "bullock", "george clooney", "clooney", "cuaron"],
              ["float*", "space", "weightless*", "zero gravity", "drift*", "spin*", "how did they", "how do they",
               "filmed", "made", "real", "really", "cgi", "effects"]],
     "not": _NOT + ["inception", "interstellar", "apollo", "astronaut*", "science class", "without gravity",
                    "zero gravity", "no gravity", "low gravity", "microgravity"],
     "weight": 0.2,
     "answers": ["Almost everything except the actors' faces was digital. Sandra Bullock and George Clooney spent most "
                 "of the shoot inside a 'light box', a cube of LED panels that lit them with the movie's space "
                 "scenery, hanging from wire rigs or strapped into seats while robot arms built for car factories "
                 "swung the cameras around them, so they seem to drift. Framestore built the suits, stations and "
                 "Earth around them in computers."],
     "ask": ""},
    {"id": "ent.making_of.zero_gravity",
     "any": ["zero gravity", "zero g", "weightless*", "float in space", "floating in space", "float around",
             "floating around", "vomit comet"],
     "also": [["movie", "movies", "film", "films", "filmed", "filming", "scene", "scenes", "show", "tv", "actor",
               "actors"], ["how", "made", "make", "fake", "real", "really", "done", "filmed", "film"]],
     "not": ["inception", "gravity movie", "astronaut*", "nasa", "iss", "space station"],
     "answers": ["Mostly with wires and rigs: actors hang in harnesses or sit on hidden seats and poles that tilt and "
                 "turn them, moving slowly as if weightless, with the rigs painted out later. Apollo 13 filmed real "
                 "weightlessness aboard NASA's 'vomit comet' plane, in bursts of about 25 seconds per dive, and "
                 "Gravity put its actors in a box of LED screens with robot-arm cameras."],
     "ask": ""},
    {"id": "ent.making_of.jaws",
     "any": ["jaws"],
     "also": [_FILM + _seen("jaws") + ["bruce", "spielberg", "mechanical shark", "fake shark",
                                             "shark in jaws", "jaws shark"], _HOW],
     "not": _NOT + ["jaw", "teeth", "tooth", "dentist", "tmj", "clench*", "hurt*", "pain", "shark jaws",
                    "sharks jaws", "their jaws", "its jaws", "crocodile*", "alligator*", "snake*", "bite"],
     "weight": 0.2,
     "answers": ["The shark was three mechanical models nicknamed Bruce, after Steven Spielberg's lawyer, run by "
                 "pneumatic rigs on an underwater platform off Martha's Vineyard, and they kept breaking down in the "
                 "salt water. So Spielberg showed the shark far less than planned, using yellow barrels, the "
                 "shark's-eye camera and John Williams' two-note theme instead, which is a big part of why the film is "
                 "so scary."],
     "ask": ""},
    {"id": "ent.making_of.lightsabers",
     "any": ["lightsaber*", "light saber*"],
     "also": [_HOW + ["glow*", "sound", "sounds", "noise", "hum", "light up", "lit up"]],
     "not": _NOT + ["buy", "toy*", "replica*", "build my own", "make my own", "costume*", "galaxy's edge",
                    "galaxys edge"],
     "weight": 0.2,
     "answers": ["In the original films the glow was painted on by hand: the actors fought with prop sticks, and "
                 "effects artists rotoscoped every frame, drawing the glowing blade over the prop so it shines and "
                 "flickers. The famous hum is sound designer Ben Burtt's mix of an idling film projector motor and the "
                 "buzz a TV set made in his microphone cable, and the swoosh came from waving a microphone past a "
                 "speaker playing it."],
     "ask": ""},
    {"id": "ent.making_of.star_wars",
     "any": ["star wars", "millennium falcon", "death star", "x wing*", "yoda", "chewbacca", "chewie"],
     "also": [_HOW + ["spaceship*", "ships", "space battle*", "puppet", "costume", "suit"]],
     "not": _NOT + ["lightsaber*", "light saber*", "lego", "toy*", "build my own", "galaxy's edge", "galaxys edge",
                    "cosplay", "halloween", "food", "decorat*"],
     "weight": 0.15,
     "answers": ["George Lucas founded Industrial Light & Magic to make it: the spaceships were detailed models filmed "
                 "with the Dykstraflex, a computer-controlled camera that could repeat a move exactly, so separate "
                 "passes of ships, engines and stars could be combined. Yoda was a puppet performed by Frank Oz, "
                 "Chewbacca was the 7-foot-plus Peter Mayhew in a yak-hair suit, and Tatooine was the real desert of "
                 "Tunisia."],
     "ask": ""},
    {"id": "ent.making_of.interstellar",
     "any": ["interstellar"],
     "also": [_FILM + _seen("interstellar") + ["nolan", "mcconaughey", "gargantua",
               "tesseract", "cornfield", "corn field", "wave planet"], _HOW],
     "not": _NOT + ["interstellar travel", "interstellar space", "probe", "voyager", "light years", "possible",
                    "object*", "comet*", "asteroid*", "oumuamua"],
     "weight": 0.2,
     "answers": ["Christopher Nolan avoided green screen wherever he could: the spacecraft were large, detailed "
                 "miniatures and full-size sets, with space footage projected outside the windows so the actors could "
                 "see it, and he really planted about 500 acres of corn for the farm. The black hole Gargantua was "
                 "rendered by DNEG from physicist Kip Thorne's equations, accurately enough to appear in scientific "
                 "papers."],
     "ask": ""},
    {"id": "ent.making_of.space_odyssey",
     "any": ["space odyssey", "a space odyssey", "hal 9000"],
     "also": [_HOW + ["spinning", "rotating", "stargate", "star gate", "apes", "monolith"]],
     "not": _NOT,
     "weight": 0.2,
     "answers": ["Stanley Kubrick did it without computers: the spaceships were big, detailed models, the spinning "
                 "ship's interior was a 30-ton rotating centrifuge set that turned around the actors, and the Dawn of "
                 "Man landscapes were photos of Africa front-projected behind actors in ape suits on a stage near "
                 "London. The Stargate trip came from a slit-scan camera rig, and the film won Kubrick his only Oscar, "
                 "for visual effects."],
     "ask": ""},
    {"id": "ent.making_of.one_take",
     "any": ["1917", "one take", "single take", "one continuous shot", "one long shot", "continuous take",
             "continuous shot", "one shot", "single shot", "long take", "long takes", "oner", "no cuts",
             "without cuts", "without cutting"],
     "also": [["movie", "movies", "film", "films", "filmed", "filming", "shoot", "shot", "shooting", "watched",
               "saw", "scene", "scenes", "mendes", "deakins", "camera", "1917", "director"],
              _HOW + ["look like", "looks like", "seem*"]],
     "not": _NOT + ["revolution", "russia*", "lenin", "tsar", "czar", "born in", "photo*", "picture*", "espresso",
                    "vaccine", "dose", "basketball", "golf", "pool", "tiktok", "selfie*"],
     "weight": 0.15,
     "answers": ["1917 was filmed as a series of long takes, some around eight minutes, then stitched together with "
                 "hidden cuts as the camera passes behind a wall, a tree or into darkness, so it plays as one or two "
                 "continuous shots. Sam Mendes rehearsed every move for months and dug the trenches to the exact "
                 "length of each scene, and Roger Deakins won the Oscar for its cinematography."],
     "ask": ""},
    {"id": "ent.making_of.pixar_time",
     "any": ["pixar", "toy story", "animated movie", "animated movies", "animated film", "animated films",
             "cartoon movie*", "disney movie*", "disney film*"],
     "also": [["how long", "how many years", "how much time", "take to make", "takes to make", "time to make",
               "long to make", "years to make", "to make one", "to make a"]],
     "not": ["watch", "runtime", "run time", "minutes long", "how long is", "how long are", "make my own",
             "my own animated", "learn", "for school", "school project", "we want to make", "i want to make", "my kid",
             "my son", "my daughter", "class"],
     "weight": 0.2,
     "answers": ["A Pixar film usually takes about four to five years: a year or more building the story from "
                 "thousands of storyboard sketches, then two to three years of modeling, animating, lighting and "
                 "rendering, where a single frame can take many hours on the studio's computers. Toy Story, the first "
                 "fully computer-animated feature, took about four years and came out in 1995."],
     "ask": ""},
    {"id": "ent.making_of.toy_story",
     "any": ["toy story", "pixar"],
     "also": [["how did they", "how do they", "how was it", "how were", "made", "make", "created", "animate*",
               "render*", "computer*", "first computer", "cgi"]],
     "not": _NOT + ["how long", "how many years", "toys", "my toy", "ride", "land", "park", "disneyland",
                    "disney world", "watch", "recommend*", "suggest*", "movie night", "which", "best", "favorite*",
                    "job", "work at", "intern*", "career"],
     "weight": 0.1,
     "answers": ["Toy Story, from 1995, was the first feature made entirely with computer animation: Pixar's artists "
                 "built every character as a 3D model, animated them pose by pose, and a farm of over a hundred "
                 "computers rendered the roughly 114,000 frames, some taking hours each. Pixar chose toys partly "
                 "because their smooth plastic surfaces were easier to make look real than skin or fur back then."],
     "ask": ""},
    {"id": "ent.making_of.broadway_voice",
     "any": ["broadway", "musical", "musicals", "stage actor*", "theater actor*", "theatre actor*", "west end",
             "eight shows", "8 shows"],
     "also": [["voice", "voices", "vocal*", "throat", "lose their voice", "losing their voice", "sing every",
               "singing every", "stamina", "energy"],
              ["how", "keep", "protect", "stay", "do they", "manage", "not lose", "avoid", "ever", "lose", "losing",
               "lost", "sick", "hoarse", "rest", "tired", "strain*", "every night", "a week"]],
     "not": ["audition*", "lessons", "my voice", "my throat", "my daughter", "my son", "voice actor*"],
     "weight": 0.2,
     "answers": ["They treat their voices like athletes treat their bodies: warming up before every show, steaming and "
                 "drinking lots of water, sleeping a lot and skipping alcohol and loud bars, and many go on vocal rest "
                 "during the day, barely talking between shows. Good technique matters most, singing on breath support "
                 "instead of throat strain, and when someone is sick or hoarse an understudy or swing goes on so they "
                 "can recover."],
     "ask": ""},
    {"id": "ent.making_of.dark_knight",
     "any": ["dark knight", "truck flip*", "flip the truck", "flipped the truck", "flip a truck", "flipped a truck",
             "flip that truck"],
     "also": [_HOW + ["truck", "flip*", "hospital", "explosion", "explode*", "imax", "joker"]],
     "not": _NOT + ["dark knight rises", "batman begins"],
     "weight": 0.2,
     "answers": ["Yes, the truck flip was real: Christopher Nolan's crew flipped a full-size 18-wheeler end over end "
                 "down LaSalle Street in Chicago with a steel piston rig built into the trailer, and got it in one "
                 "take. The hospital explosion was real too, filmed by blowing up an old Chicago candy factory that "
                 "was due to be demolished, and several big scenes were shot with IMAX cameras."],
     "ask": ""},
    {"id": "ent.making_of.superhero_flying",
     "any": ["fly", "flying", "flies", "flew", "float*", "levitat*", "swing*", "web sling*"],
     "also": [["superhero*", "super hero*", "superman", "iron man", "thor", "supergirl", "captain marvel", "marvel",
               "peter pan", "mary poppins", "broom*", "quidditch", "spider man", "spiderman", "wizard*",
               "witch*"],
              ["movie", "movies", "film", "films", "filmed", "scene", "scenes", "actor", "actors", "how do they",
               "how did they", "made", "make", "real", "cgi", "effects", "wires"]],
     "not": ["costume*", "cosplay", "halloween", "comic book*", "drone*", "kite*", "plane", "flight", "airline*",
             "kid wants to", "fly fishing", "golf swing*", "swing set*", "mood swing*", "flying to", "fly to",
             "flew to", "flying with", "fly with", "flying from", "flew from", "flying out", "fly out",
             "wizarding world", "universal", "orlando", "theme park*", "ride", "rides", "studio tour"],
     "weight": 0.2,
     "answers": ["Actors 'fly' on wires and harnesses, or lie on padded rigs and robot arms that tilt and swoop them, "
                 "usually in front of a green or blue screen or an LED wall, with big fans for the wind. The sky, the "
                 "city below and a digital double for the fastest moves are added later. Christopher Reeve sold it in "
                 "1978's Superman by hanging on wires in front of projected skies, under the tagline 'You'll believe a "
                 "man can fly.'"],
     "ask": ""},
    {"id": "ent.making_of.hulk",
     "any": ["hulk", "groot", "rocket raccoon", "smart hulk"],
     "also": [_HOW + ["green", "big", "giant", "huge", "ruffalo", "mark ruffalo"]],
     "not": _NOT + ["costume*", "cosplay", "halloween", "toy*", "comic*", "hulk hogan", "wrestl*", "smash"],
     "weight": 0.2,
     "answers": ["Mark Ruffalo plays the Hulk himself: he performs in a motion-capture suit with dots on his face and a "
                 "head-mounted camera, and ILM maps every expression onto the giant green character, sometimes with a "
                 "tall stand-in on set for the other actors to look up at. Thanos was made the same way with Josh "
                 "Brolin, and Groot is voiced by Vin Diesel but fully animated."],
     "ask": ""},
    {"id": "ent.making_of.harry_potter",
     "any": ["hagrid", "harry potter", "quidditch", "hogwarts"],
     "also": [_HOW + ["big", "giant", "tall", "size", "huge", "broom*", "fly", "flying"]],
     "not": _NOT + ["book", "books", "read", "studio tour", "tour", "theme park", "universal", "wizarding world",
                    "costume*", "halloween", "house quiz", "which house", "sorted", "sorting", "food", "snack*",
                    "butterbeer", "decorat*"],
     "weight": 0.15,
     "answers": ["Hagrid was made giant with forced perspective and scenes built twice at different scales, plus a "
                 "6-foot-10 former rugby player, Martin Bayfield, wearing an animatronic Hagrid head for wide shots. "
                 "Quidditch was shot with the actors on broomstick rigs in front of blue and green screens, with the "
                 "stadium and the flying added digitally, and Hogwarts itself was a detailed model you can still see "
                 "at the London studio tour."],
     "ask": ""},
    {"id": "ent.making_of.wizard_of_oz",
     "any": ["wizard of oz"],
     "also": [_HOW + ["tornado", "twister", "melt*", "flying monkeys", "munchkin*", "color", "colour", "technicolor",
                      "sepia", "black and white"]],
     "not": _NOT + ["book", "books", "musical", "wicked", "dress up", "outfit*"],
     "weight": 0.2,
     "answers": ["The tornado was a 35-foot muslin stocking spun on a moving rig over a miniature Kansas, with dust "
                 "blown around it, and the switch to color came from painting the farmhouse set sepia and having a "
                 "stand-in in a sepia dress open the door onto the Technicolor Munchkinland. The Wicked Witch "
                 "'melted' by sinking through a trapdoor while dry-ice fog rose around her."],
     "ask": ""},
    {"id": "ent.making_of.barbie",
     "any": ["barbie", "barbieland", "barbie land"],
     "also": [_FILM + _seen("barbie") + ["greta gerwig", "gerwig",
               "margot robbie", "ryan gosling"],
              ["dreamhouse", "dream house", "set", "sets", "real", "really", "built", "build", "made", "pink", "paint",
               "how did they", "cgi", "filmed"]],
     "not": _NOT + ["doll", "dolls", "toy*", "birthday", "party", "costume*", "outfit*", "halloween", "gift", "store",
                    "shop*", "buy", "price", "christmas"],
     "weight": 0.2,
     "answers": ["Yes, Barbie Land was built for real on soundstages at Warner Bros. Leavesden near London: life-size "
                 "Dreamhouses with no walls, painted backdrops instead of green screen, and so much of Rosco's "
                 "fluorescent pink paint that it caused a worldwide shortage. Greta Gerwig wanted it to feel like a "
                 "real toy world you could step into."],
     "ask": ""},
    {"id": "ent.making_of.dune",
     "any": ["dune", "dune part two", "dune 2", "sandworm*", "sand worm*", "ornithopter*"],
     "also": [["films"] + _FILM + _seen("dune") + ["villeneuve", "chalamet",
               "timothee", "zendaya", "sandworm*", "sand worm*", "ornithopter*"], _HOW],
     "not": _NOT + ["book", "books", "read", "sand dune*", "dunes", "beach", "sandboard*", "climb", "buggy"],
     "weight": 0.2,
     "answers": ["Denis Villeneuve shot Dune in the real deserts of Jordan and Abu Dhabi and used sand-colored screens "
                 "instead of green ones, so the light bouncing onto the actors matched the desert and the backgrounds "
                 "were easy to replace. The sandworms and giant ships were digital, made by DNEG, but the ornithopters "
                 "were full-size builds the actors could sit in."],
     "ask": ""},
    {"id": "ent.making_of.mandalorian",
     "any": ["mandalorian", "stagecraft", "virtual production"],
     "also": [_HOW + ["background*", "screen*", "set", "sets", "planet*", "green"]],
     "not": _NOT + ["costume*", "cosplay", "helmet", "baby yoda", "grogu", "watch party", "tv for", "buy",
                    "gaming", "monitor"],
     "weight": 0.2,
     "answers": ["Much of The Mandalorian was shot inside 'the Volume', a curved wall and ceiling of giant LED screens "
                 "showing digital landscapes built in a video-game engine, which shift perspective as the camera moves, "
                 "so the actors see the world around them and it reflects off Mando's shiny armor. ILM calls it "
                 "StageCraft, and many big shows and films now use it instead of green screen."],
     "ask": ""},
    {"id": "ent.making_of.own_stunts",
     "any": ["own stunts", "stunts themselves", "do it themselves", "own stunt", "real stunts", "stunt double*",
             "use doubles", "use a double"],
     "also": [["actor", "actors", "actress", "actresses", "star", "stars", "celebrit*", "tom cruise", "cruise",
               "jackie chan", "keanu", "keanu reeves", "movie*", "film*", "hollywood", "action"]],
     "not": ["bike*", "bmx", "skate*", "scooter*", "my kid", "my son", "my daughter", "become a", "career", "school",
             "tiktok", "dating", "date"],
     "weight": 0.2,
     "answers": ["Some do, but most use stunt doubles for anything risky, partly because an injured star can shut down "
                 "a production that costs a fortune each day, so insurers and studios limit it. Tom Cruise is the "
                 "famous exception, really climbing the Burj Khalifa and hanging off a plane during takeoff for "
                 "Mission: Impossible, and Jackie Chan and Keanu Reeves do much of their own fighting, though doubles "
                 "still take the worst falls."],
     "ask": ""},
    {"id": "ent.making_of.cry_on_cue",
     "any": ["cry on cue", "cry on command", "cry on demand", "cry on the spot", "cry so easily", "cry so realistically",
             "fake cry*", "fake tears", "fake crying", "actors cry", "actor cry", "actresses cry", "cry in movies",
             "cry in scenes", "cry in a scene", "make themselves cry", "make yourself cry"],
     "not": ["baby", "toddler", "my kid", "my son", "my daughter", "dog", "puppy", "cat", "kitten", "sad movie*",
             "makes me cry", "make me cry"],
     "weight": 0.2,
     "answers": ["Most actors cry for real by focusing on something genuinely sad, a painful memory or simply what the "
                 "character is going through, and staying in that feeling until the tears come, which takes practice. "
                 "When that won't hold up over many takes, the makeup team uses a menthol tear stick or a menthol spray "
                 "blown near the eyes, or paints glycerin drops on the cheeks."],
     "ask": ""},
    {"id": "ent.making_of.foley",
     "any": ["sound effect*", "foley", "movie sounds", "sounds in movies", "film sounds", "sounds in films",
             "sound designer*", "sound design", "sounds of footsteps", "sound of footsteps", "footstep sounds",
             "sounds of punches", "punch sounds"],
     "also": [["movie*", "film*", "tv", "show*", "hollywood", "scene*", "foley"],
              ["how", "made", "make", "created", "done", "recorded", "real", "really", "who"]],
     "not": ["my video*", "my youtube", "youtube video*", "podcast*", "tiktok", "app", "apps", "download*", "free",
             "my game", "game dev*", "doorbell", "ringtone*", "career", "become a", "school", "course*",
             "home movie*", "my movie", "my film", "add sound", "adding sound", "edit*"],
     "weight": 0.2,
     "answers": ["Most everyday movie sounds are recreated after filming by Foley artists, who watch the scene and "
                 "perform footsteps, rustling clothes and punches in sync on a studio stage full of props: snapping "
                 "celery for breaking bones, squeezing cornstarch for footsteps in snow, coconut shells for hooves. "
                 "Bigger sounds are designed by mixing recordings, like Jurassic Park's T. rex roar, built from a baby "
                 "elephant, a tiger and an alligator."],
     "ask": ""},
    {"id": "ent.making_of.voice_acting",
     "any": ["voice actor*", "voice actress*", "voice acting", "voice cast", "voice the characters", "do the voices",
             "record their voices", "record the voices", "record their lines"],
     "also": [["animated", "animation", "cartoon*", "pixar", "disney", "dreamworks", "anime", "movie*", "film*",
               "characters"],
              ["how", "record", "recorded", "recording", "do they", "together", "same room", "booth", "work"]],
     "not": ["become a", "career", "get into", "job*", "audition*", "classes", "course*", "my voice", "pay", "paid",
             "salary", "earn*", "dub", "dubbed", "subtitles", "reading", "read aloud", "bedtime", "story", "stories",
             "book", "books"],
     "weight": 0.2,
     "answers": ["Voice actors usually record before the animation is finished, often alone in a booth, reading each "
                 "line several different ways while the director coaches them, over many short sessions spread across "
                 "two or three years. The animators then build the performance around the recording, and studios "
                 "often film the actors' faces in the booth so their expressions can inspire the character's."],
     "ask": ""},
    {"id": "ent.making_of.de_aging",
     "any": ["de age*", "de aging", "deage*", "deaging", "look younger", "looked younger", "looks younger",
             "younger version", "younger self", "young again", "the irishman"],
     "also": [["movie*", "film*", "actor*", "actress*", "irishman", "de niro", "harrison ford", "indiana jones",
               "marvel", "samuel l jackson", "scene*", "cgi", "watched", "saw", "flashback*"],
              ["how", "made", "make", "did they", "cgi", "effects", "digital*", "computer*", "real", "makeup"]],
     "not": ["skin", "skincare", "cream*", "wrinkle*", "haircut", "hair", "clothes", "outfit*", "botox", "myself",
             "my face", "my mom", "my dad"],
     "weight": 0.2,
     "answers": ["It's digital de-aging: the actor performs normally, and visual-effects artists rebuild a younger face "
                 "over theirs shot by shot, using old films and photos of them as reference. For The Irishman, ILM "
                 "built a three-camera rig so Robert De Niro, Al Pacino and Joe Pesci needed no face markers, and "
                 "Marvel de-aged Samuel L. Jackson by about 25 years for all of Captain Marvel."],
     "ask": ""},
    {"id": "ent.making_of.car_chases",
     "any": ["car chase*", "chase scene*", "chase sequence*", "car stunt*", "car crash* in movies", "fast and furious",
             "fast furious", "crash cars", "crash the cars", "crashing cars"],
     "also": [_HOW + ["safe", "safely", "hurt", "anyone", "drive", "driving", "drivers"]],
     "not": _NOT + ["insurance", "accident", "my car", "police chase", "dashcam"],
     "weight": 0.2,
     "answers": ["Car chases are shot on closed-off roads by professional stunt drivers, with the camera often on a "
                 "crane arm mounted on a fast chase car, and the star's car is frequently a 'pod car', where a stunt "
                 "driver steers from a hidden seat on the roof while the actor pretends to drive. Every move is "
                 "rehearsed, crash cars get roll cages, and camera angles and editing make it all look faster than it "
                 "was."],
     "ask": ""},
    {"id": "ent.making_of.fight_scenes",
     "any": ["fight scene*", "fight sequence*", "fight choreograph*", "stage fight*", "screen fight*", "fake punch*",
             "punches in movies", "fights in movies", "movie fights", "movie fight*", "punching each other",
             "punch each other", "hitting each other", "hit each other", "really punching", "really hitting",
             "stage combat", "fake fight*"],
     "also": [_HOW + ["safe", "safely", "hurt", "hit", "punch*", "practice", "rehears*"]],
     "not": _NOT + ["my kids fight", "siblings", "argument*", "boxing class*", "self defense"],
     "weight": 0.2,
     "answers": ["Fight scenes are choreographed like dances by a stunt coordinator and rehearsed for weeks, so every "
                 "punch and fall is planned. Punches miss by a few inches, with the camera placed where the gap is "
                 "hidden, and the actor's reaction, quick editing and punch sounds added later sell the hit, while "
                 "stunt doubles take the hardest falls onto hidden mats."],
     "ask": ""},
    # Production asks: how a film or show gets made beyond one title.
    {"id": "ent.making_of.method_acting",
     "any": ["stay in character", "staying in character", "stays in character", "stayed in character",
             "method acting", "method actor*", "break character", "breaking character"],
     "not": ["game", "games", "roleplay*", "role play*", "d&d", "dungeons", "cosplay", "halloween", "my kid",
             "my son", "my daughter", "school play", "dnd", "d d", "dungeon master", "larp*"],
     "weight": 0.2,
     "answers": ["Most actors don't stay in character all day: they get into it before each take, thinking through "
                 "what the character wants and feels, and drop it between takes. Method actors like Daniel Day-Lewis "
                 "stay in character for the whole shoot, famously staying in a wheelchair between takes of My Left "
                 "Foot so the crew had to carry him, but many actors find that exhausting and unnecessary."],
     "ask": ""},
    {"id": "ent.making_of.casting",
     "any": ["cast", "casting", "casted", "pick the actors", "pick actors", "choose the actors", "choose actors",
             "picked for the role", "get the role", "get roles", "get the part", "chosen for"],
     "also": [["movie*", "film*", "show", "shows", "tv", "series", "hollywood", "role", "roles", "actor", "actors",
               "actress*", "part"],
              ["how do they", "how did they", "how does", "how are", "who decides", "who picks", "who chooses",
               "decide", "decided", "pick", "picked", "choose", "chosen", "how do actors", "how did he", "how did she"]],
     "not": ["fishing", "cast iron", "broken arm", "plaster", "arm cast", "leg cast", "podcast*", "forecast*",
             "broadcast*", "chromecast", "cast on", "knit*", "cast a spell", "spell*", "vote", "ballot", "die",
             "dice", "my kid", "my son", "my daughter", "audition tips", "for my audition", "school play",
             "community theater", "community theatre", "who is in the cast", "who was in the cast"],
     "weight": 0.1,
     "answers": ["A casting director reads the script, draws up lists of actors for each role and runs auditions, "
                 "these days often self-taped first, then callbacks and 'chemistry reads' with the other leads; the "
                 "director and producers make the final pick. For big parts, studios also weigh star power, since a "
                 "famous name helps sell the film, and small roles often go to actors the casting director already "
                 "trusts."],
     "ask": ""},
    {"id": "ent.making_of.ratings_board",
     "any": ["rating", "ratings", "rated", "pg 13", "pg13", "r rating", "r rated", "nc 17", "age rating*", "12a",
             "certificate"],
     "also": [["movie*", "film*", "mpaa", "mpa", "bbfc", "hollywood"],
              ["who decides", "who decide", "how do they", "how does", "how is", "how are", "decide", "decided",
               "determine*", "get a", "gets a", "get an", "gets an", "make a movie", "what makes", "makes a"]],
     "not": ["rotten tomatoes", "imdb", "letterboxd", "review*", "critic*", "stars out of", "my kid", "my son",
             "my daughter", "should i let", "can my", "is it okay", "appropriate for", "too young", "credit",
             "app", "uber", "seller", "restaurant", "hotel", "book", "books", "game", "games", "esrb"],
     "weight": 0.2,
     "answers": ["In the US, a board of about 8 to 13 parents run by the Motion Picture Association watches each film and "
                 "votes on G, PG, PG-13, R or NC-17, weighing violence, language, sex and drug use; for instance, more "
                 "than one use of the harshest swear word usually means an R. Studios can trim scenes and resubmit or "
                 "appeal. In the UK, the BBFC gives U, PG, 12A, 15 and 18 certificates the same way."],
     "ask": ""},
    {"id": "ent.making_of.trailers_before",
     "any": ["trailers", "previews", "ads before", "commercials before", "adverts before"],
     "also": [["movie*", "film*", "cinema*", "theater", "theaters", "theatre", "theatres", "showtime*"],
              ["why", "how long", "so many", "so long", "before the movie", "before the film", "before it starts",
               "skip", "late"]],
     "not": ["make a trailer", "making a trailer", "how do they make", "how are trailers made", "edit*", "my trailer",
             "camper", "rv", "hitch*", "tow*", "youtube", "game trailer*", "watch trailers online"],
     "weight": 0.2,
     "answers": ["Cinemas show about 15 to 20 minutes of trailers and ads because studios use them to sell upcoming "
                 "films to exactly the right audience, and the ad money matters to theaters, which keep only part of "
                 "each ticket, often half or less in a film's first weeks. The listed showtime includes them, so you "
                 "can usually walk in 10 to 15 minutes late and still catch the opening."],
     "ask": ""},
    {"id": "ent.making_of.nature_documentary",
     "any": ["nature documentar*", "wildlife documentar*", "planet earth", "blue planet", "our planet",
             "david attenborough", "attenborough", "wildlife film*", "nature film*", "nature shows", "wildlife shows"],
     "also": [["how do they", "how did they", "how are", "how were", "filmed", "film", "filming", "shot", "shoot",
               "camera*", "get so close", "get close", "footage", "made", "make"]],
     "not": ["recommend*", "suggest*", "should i watch", "where can i watch", "stream*", "netflix", "best", "space",
             "satellite*", "astronaut*", "moon", "orbit", "nasa", "pictures of", "photo*"],
     "weight": 0.2,
     "answers": ["Patience and clever gear: crews spend weeks or months in hides waiting for one behavior, filming "
                 "with long telephoto lenses so the animals aren't disturbed, plus drones, stabilized helicopter "
                 "cameras, infrared for night scenes, time-lapse for plants and remote 'spy cams' disguised as rocks "
                 "or animals. Planet Earth II alone took more than three years of filming in about 40 countries."],
     "ask": ""},
    {"id": "ent.making_of.animal_actors",
     "any": ["animals for movies", "animals in movies", "animals in films", "animal actor*", "movie animals",
             "movie dog*", "dogs in movies", "dogs in films", "cats in movies", "horses in movies",
             "animals were harmed", "animals harmed", "no animals"],
     "also": [["how do they", "how did they", "how are", "train*", "trained", "trainer*", "hurt", "harmed", "safe",
               "real", "made", "get them", "make them", "act"]],
     "not": ["my dog", "my cat", "my puppy", "my horse", "recommend*", "suggest*", "kids", "watch with", "sad",
             "cry", "dies", "die"],
     "weight": 0.2,
     "answers": ["Animal actors are taught by professional trainers for weeks or months with treats and clicker "
                 "training, learning specific behaviors like going to a mark, barking or lying still, and often "
                 "several look-alike animals share one role, each doing the tricks it's best at. In the US, American "
                 "Humane monitors many sets for its 'No Animals Were Harmed' credit, and risky moments use "
                 "animatronics or CGI."],
     "ask": ""},
    {"id": "ent.making_of.movie_weather",
     "any": ["rain", "raining", "snow", "snowing", "storm*", "wind"],
     "also": [["movie*", "film*", "on set", "film set", "movie set", "tv show*", "scene", "scenes", "hollywood",
               "filming"],
              ["how do they", "how did they", "how do movies", "how do films", "fake", "make it", "made", "real"]],
     "not": ["concert*", "stage", "festival*", "drive in", "cancel*", "weather forecast", "umbrella", "my car",
             "rain check", "walk", "commute", "outdoor movie*", "movie night", "go to the movies", "rainy day",
             "snow day", "snowed in"],
     "weight": 0.2,
     "answers": ["Movie rain comes from rain towers, sprinkler bars and hoses on cranes fed by water trucks, because real "
                 "rain barely shows on camera and can't be controlled, and it's lit from behind so the drops stand out. "
                 "Fake snow is usually paper, plastic flakes, foam or potato starch blown by fans, with real snow and "
                 "digital flakes mixed in for wide shots, and big wind machines do the storms."],
     "ask": ""},
    {"id": "ent.making_of.stage_fog",
     "any": ["fog", "haze", "dry ice", "fog machine*", "smoke machine*", "haze machine*", "smoke on stage",
             "stage smoke", "smoke effect*"],
     "also": [["concert*", "stage", "show", "shows", "gig*", "theater", "theatre", "musical*", "broadway", "band*",
               "tour", "club", "nightclub", "dance floor", "movie", "movies", "film", "films", "on set"],
              ["how do they", "how did they", "how is", "how does", "what is", "made", "make", "safe", "breathe",
               "breathing", "harmful", "toxic", "real", "why"]],
     "not": ["vape*", "smoking", "cigarette*", "fire alarm", "wildfire*", "allerg*", "my house", "in my car",
             "weather", "morning fog"],
     "weight": 0.2,
     "answers": ["Stage and movie fog comes from fog and haze machines that heat a water-based glycol or glycerin fluid into a fine "
                 "mist, and the haze hangs in the air so the lighting beams show up. The thick fog that rolls low "
                 "along the floor is made with dry ice or a chilled 'low fogger'. It's generally safe to breathe at "
                 "show levels, though it can dry or irritate some people's throats."],
     "ask": ""},
    {"id": "ent.making_of.pyrotechnics",
     "any": ["pyro", "pyrotechnic*", "flames", "fire", "fireballs", "flame*", "explosions"],
     "also": [["concert*", "stage", "show", "shows", "gig*", "tour", "band*", "rammstein", "arena", "stadium"],
              ["how do they", "how did they", "how does", "how is", "how are", "safe", "safely", "burn*", "hurt",
               "real", "work", "works"]],
     "not": ["fire alarm", "fire exit*", "fire code", "evacuat*", "fire marshal", "4th of july", "fourth of july",
             "new year*", "backyard", "my house", "fired", "fire someone", "fire my", "wildfire*", "campfire*",
             "festival camping", "fire pit"],
     "weight": 0.2,
     "answers": ["Concert pyro is run by licensed pyrotechnicians from a control desk, using stage-safe effects like "
                 "propane flame projectors, sparkle fountains called gerbs, and cold-spark machines, each placed a "
                 "measured distance from the performers and armed only once everyone is on their marks. The local fire "
                 "marshal inspects the setup at each venue, and the band rehearses exactly where to stand."],
     "ask": ""},
    {"id": "ent.making_of.soundcheck",
     "any": ["soundcheck*", "sound check*", "line check*"],
     "also": [["what", "what is", "what happens", "how", "why", "how long", "watch", "do they"]],
     "not": ["my band", "our band", "my gig", "our gig", "my mic", "zoom", "teams", "video call*", "podcast*"],
     "weight": 0.2,
     "answers": ["At a soundcheck, the band plays a few songs on the empty stage hours before doors open, while the "
                 "front-of-house engineer balances every instrument and mic for the room and the monitor engineer "
                 "sets what each musician hears in their wedges or in-ear monitors. On big tours the crew often does "
                 "a 'line check' instead, and some VIP packages let fans watch it."],
     "ask": ""},
    {"id": "ent.making_of.stop_motion",
     "any": ["stop motion", "claymation", "wallace and gromit", "coraline", "nightmare before christmas",
             "aardman"],
     "also": [["how do they", "how did they", "how is", "how are", "how was", "how long", "made", "make", "making",
               "filmed", "animat*", "work", "works", "done"]],
     "not": ["my own", "with my phone", "app", "apps", "my kid", "my son", "my daughter", "for school", "class",
             "project", "lego"],
     "weight": 0.2,
     "answers": ["Stop motion is filmed one frame at a time: animators move a puppet or clay figure a tiny bit, take a "
                 "photo, and repeat, 24 frames for each second of film. It's so slow that one animator often finishes "
                 "only a few seconds a day, which is why films like Coraline and Wallace & Gromit take years, with "
                 "dozens of animators working on separate miniature sets at once."],
     "ask": ""},
    {"id": "ent.making_of.dubbing",
     "any": ["dubbed", "dubbing"],
     "also": [["movie*", "film*", "show", "shows", "anime", "series", "language*", "english", "voice*", "actors"],
              ["how do they", "how did they", "how is", "how are", "how does", "made", "done", "work", "works",
               "match", "lips", "mouth*"]],
     "not": ["dubstep", "music", "remix*", "dj", "subbed or dubbed", "sub or dub", "better", "prefer", "should i"],
     "weight": 0.2,
     "answers": ["A translator first adapts the script so the new lines fit the timing and, where possible, the actors' "
                 "lip movements, then local voice actors record them in a studio while watching the scene, line by "
                 "line, with a dubbing director guiding the performance. The new voices are mixed with the original "
                 "music and sound effects, which studios deliver as a separate track for exactly this."],
     "ask": ""},
]
