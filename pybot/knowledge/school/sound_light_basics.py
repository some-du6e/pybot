"""Grade-school sound and light: how and why questions the glossary's "what is X" can't answer.

Each entry answers one fact in its first sentence. Triggers need the subject word plus an ask
word, so a passing mention ("my neighbor is loud") does not fire."""

_WHY = ["why", "how", "what makes", "what causes", "cause", "causes", "reason", "how come", "explain"]

ENTRIES = [
    # ---- sound ----
    {"id": "school.sound.how_we_hear",
     "any": ["how do we hear", "how do you hear", "how do people hear", "how do humans hear", "how we hear",
             "how does hearing work", "how hearing works", "how do ears work", "how do our ears", "how do your ears",
             "how does the ear work", "how does your ear", "how does our ear", "how the ear works", "how ears work",
             "how ears hear", "ears hear", "ear hears", "ears detect sound", "ear detect sound", "parts of the ear"],
     "answers": ["Sound waves travel into your ear canal and make your eardrum vibrate. Three tiny bones in the "
                 "middle ear, the hammer, anvil and stirrup, pass the vibrations to the fluid-filled cochlea, where "
                 "thousands of hair cells turn them into nerve signals that your brain hears as sound."]},
    {"id": "school.sound.faster_in_water",
     "any": ["faster in water", "faster through water", "faster in solids", "faster through solids", "faster in a solid",
             "faster in liquids", "faster underwater", "travel fastest", "travels fastest", "fastest through",
             "fastest in", "faster in air", "slower in air", "faster in metal", "faster through metal",
             "faster in steel", "travel in water", "travels in water", "travel underwater", "travels underwater",
             "travel through water", "travels through water", "travel through solids", "travel through a solid"],
     "also": [["sound", "sounds", "sound wave", "sound waves"]],
     "answers": ["Sound travels faster in water and solids because their particles are packed much closer "
                 "together than in air, so each vibration passes to the next particle more quickly. It moves at "
                 "about 343 meters per second in air, about 1,480 in water and around 5,000 in steel."]},
    {"id": "school.sound.no_sound_in_space",
     "any": ["in space", "through space", "outer space", "in a vacuum", "through a vacuum", "empty space",
             "space silent", "space is silent", "space quiet", "space is quiet"],
     "also": [["sound", "sounds", "hear", "heard", "noise", "noises", "silent", "quiet", "scream", "explosion*"]],
     "not": ["vacuum cleaner*", "storage", "parking", "headphone*"],
     "answers": ["Sound can't travel through space because it needs particles, like air, water or rock, to "
                 "vibrate and pass the wave along, and space is an almost empty vacuum. That's why astronauts talk "
                 "by radio on spacewalks, and why explosions in space would be completely silent."]},
    {"id": "school.sound.loudness",
     "any": ["loud or quiet", "loud or soft", "loud and quiet", "loud and soft", "louder", "loudness", "quieter",
             "how loud", "volume of a sound", "volume of sound", "measure sound", "measure loud*", "unit for sound",
             "unit of sound", "units of sound", "measure noise", "sound level*", "noise level*"],
     "also": [["sound", "sounds", "noise", "noises", "loud", "loudness", "louder", "decibel*", "volume"]],
     "not": ["neighbor*", "neighbour*", "snor*", "headphone*", "speaker*", "tv", "phone", "ringtone", "car",
             "music louder", "turn up", "turn down", "dog", "cat", "baby", "kid", "kids"],
     "answers": ["A sound is louder when its vibrations are bigger: hitting a drum harder makes it vibrate with more "
                 "energy (a larger amplitude), so it pushes the air harder. Loudness is measured in decibels (dB): "
                 "a whisper is about 30 dB, talking about 60 dB and a rock concert about 110 dB."]},
    {"id": "school.sound.speed",
     "any": ["speed of sound", "sound travel*", "fast is sound", "fast does sound", "fast can sound", "sound speed",
             "sound move*", "fast do sound waves"],
     "also": [["fast", "speed", "quick", "quickly", "per second", "mph", "km h", "how far"]],
     "answers": ["Sound travels at about 343 meters per second (1,235 km/h or 767 mph) in air at room temperature, "
                 "so it takes about 3 seconds to go 1 kilometer. It moves about four times faster in water and "
                 "faster still through solids like steel, and it can't travel through empty space at all."]},
    {"id": "school.sound.thunder_after_lightning",
     "any": ["thunder"],
     "also": [["lightning"], ["after", "before", "delay", "first", "later", "seconds", "count", "far away", "distance",
                              "gap", "then", "same time"]],
     "answers": ["Lightning and thunder happen at the same moment, but light reaches you almost instantly while "
                 "sound travels only about 343 meters per second. Count the seconds between the flash and the boom "
                 "and divide by 3 for the distance in kilometers, or by 5 for miles."]},
    {"id": "school.sound.thunder_cause",
     "any": ["thunder"],
     "also": [["cause*", "makes", "make", "made", "why", "how", "rumble*", "boom", "loud", "come from", "comes from",
               "happen*", "sound"]],
     "not": ["thunderstorm*", "thunder bay", "oklahoma", "okc", "nba", "tampa", "lightning bolt", "dog", "dogs", "cat",
             "cats", "pet", "pets", "puppy", "afraid", "scared", "anxiety"],
     "answers": ["Thunder is the sound lightning makes. A lightning bolt heats the air around it to about 30,000 C, "
                 "five times hotter than the surface of the Sun, so the air expands so fast that it bursts outward "
                 "in a shock wave, which we hear as a sharp crack or a long rumble."]},
    {"id": "school.sound.instruments",
     "any": ["make sound", "makes sound", "make a sound", "makes a sound", "make sounds", "makes sounds", "produce sound",
             "produces sound", "produce a sound", "create sound", "creates sound", "make their sound", "make noise",
             "makes noise", "make different notes", "make notes", "high and low notes", "higher notes", "lower notes"],
     "also": [["instrument*", "guitar*", "drum*", "violin*", "piano*", "flute*", "trumpet*", "strings", "string",
               "xylophone*", "recorder*", "harp*", "cello*"], _WHY],
     "answers": ["Every musical instrument makes sound by making something vibrate: the strings of a guitar or "
                 "violin, the stretched skin of a drum, or a column of air inside a flute or trumpet. Shorter, "
                 "tighter or thinner parts vibrate faster and give higher notes, and the hollow body makes the "
                 "sound louder."]},

    # ---- light and color ----
    {"id": "school.light.shadows",
     "any": ["shadow", "shadows"],
     "also": [["how", "why", "made", "make", "form*", "cause*", "change*", "longer", "shorter", "longest", "shortest",
               "move*", "what is"]],
     "not": ["eye shadow*", "shadow work", "shadow box*", "shadow puppet*", "shadow of a doubt", "groundhog",
             "shadow the hedgehog", "game", "movie"],
     "answers": ["A shadow forms when an opaque object blocks light, leaving a dark area behind it where the light "
                 "can't reach, because light travels in straight lines. Outdoors, shadows are longest in the "
                 "morning and evening when the Sun is low, and shortest around midday when it's high."]},
    {"id": "school.light.bent_straw",
     "any": ["bent", "broken", "bend", "bends", "shallower", "look bigger", "looks bigger", "look closer",
             "looks closer"],
     "also": [["straw", "straws", "pencil", "pencils", "spoon", "stick", "pool", "underwater", "in water",
               "glass of water"], ["look", "looks", "appear*", "seem*", "why"]],
     "not": ["knee*", "elbow*", "finger*", "fork", "pan"],
     "answers": ["That's refraction: light bends as it passes from water into air because it travels at a "
                 "different speed in each. Your eyes assume light moves in straight lines, so the underwater part "
                 "of the straw seems shifted and looks bent or broken right at the surface."]},
    {"id": "school.light.sunset_colors",
     "any": ["sunset*", "sunrise*", "sun sets", "sun rises", "setting sun", "rising sun", "sky at sunset",
             "sky at night", "evening sky", "sky turn*", "sky red", "red sky"],
     "also": [["red", "orange", "pink", "purple", "colors", "colours", "color", "colour", "golden"],
              ["why", "how", "what makes", "what causes", "cause", "causes", "how come"]],
     "not": ["wedding", "paint*", "photo*", "picture*", "theme", "dress"],
     "answers": ["At sunrise and sunset, sunlight has to pass through much more air to reach you because the Sun "
                 "is low in the sky. Along the way the air scatters most of the blue light out of the beam, so "
                 "mainly the reds, oranges and pinks get through, and dust or smoke makes them even stronger."]},
    {"id": "school.light.seeing_color",
     "any": ["see color", "see colors", "see colour", "see colours", "see in color", "see in colour",
             "see different colors", "see different colours", "have color", "have colors", "have colour",
             "have colours", "have different colors", "have different colours", "objects have", "things have",
             "where do colors come from", "where do colours come from", "how color works", "how colors work",
             "how do colors work", "how colour works", "what gives things", "what gives objects", "colors exist",
             "colours exist", "objects look", "things look"],
     "also": [["color", "colors", "colour", "colours", "red", "green", "blue"],
              ["why", "how", "what makes", "what gives", "where", "eye", "eyes"]],
     "not": ["fall color*", "autumn color*", "fall colour*", "autumn colour*", "foliage", "dog*", "cat*", "paint*",
             "hair", "wear", "outfit*", "room", "wall*", "tv", "screen", "photo*", "camera", "colorblind*",
             "color blind*"],
     "answers": ["We see color because objects absorb some colors of light and reflect others into our eyes: a red "
                 "apple reflects red light and absorbs the rest, white things reflect all colors, and black things "
                 "absorb nearly all of them. Cone cells in your eyes sense red, green and blue light, and your brain "
                 "mixes their signals into every color you see."]},
    {"id": "school.light.green_plants",
     "any": ["green"],
     "also": [["plant", "plants", "leaf", "leaves", "grass", "tree", "trees"],
              ["why", "what makes", "how come", "reason"]],
     "not": ["turn*", "change*", "autumn", "fall", "yellow", "brown", "red", "not green", "dying", "dead", "patch*",
             "lawn", "thumb", "tea", "smoothie", "salad", "energy", "jobs", "building*"],
     "answers": ["Plants are green because their leaves are full of chlorophyll, the pigment they use for "
                 "photosynthesis. Chlorophyll soaks up red and blue light for energy but reflects green light, so "
                 "green is the color that bounces back to our eyes."]},
    {"id": "school.light.speed",
     "any": ["speed of light", "light travel*", "fast is light", "fast does light", "fast can light", "light speed",
             "lightspeed", "light move*"],
     "also": [["fast", "speed", "quick", "quickly", "per second", "how long", "mph", "how far"]],
     "not": ["light sleeper", "travel light", "traveling light", "travelling light", "pack light", "packing light",
             "light luggage", "light rail"],
     "answers": ["Light travels at about 300,000 kilometers (186,000 miles) per second in empty space, the fastest "
                 "speed there is. At that speed sunlight takes about 8 minutes to reach Earth, and light from the "
                 "Moon a little over a second."]},
    {"id": "school.light.mirror",
     "any": ["mirror", "mirrors"],
     "also": [["how", "why"], ["work", "works", "reflect*", "see ourselves", "see yourself", "see myself",
                               "backwards", "backward", "reversed", "flip*", "image", "made"]],
     "not": ["hang", "hanging", "decor*", "bathroom", "fog*", "clean*", "streak*", "feng shui", "car", "side mirror",
             "rearview", "selfie", "camera", "phone"],
     "answers": ["A mirror is a sheet of glass with a thin, shiny metal coating, usually aluminum or silver, on the "
                 "back. Its surface is so smooth that light bounces off at the same angle it arrives, keeping the "
                 "rays in order, so you see a clear image of yourself, reversed front to back."]},
    {"id": "school.light.main_source",
     "any": ["main source of light", "main light source", "biggest source of light", "natural source of light",
             "where does light come from", "where does our light come from", "most of our light",
             "source of light on earth", "source of all light"],
     "answers": ["The Sun is our main source of light: it makes its own light by fusing hydrogen into helium, and "
                 "its light reaches Earth in about 8 minutes. Other natural light sources include stars, lightning, "
                 "fire and glowing animals like fireflies, while the Moon only reflects sunlight."]},
    {"id": "school.sound.recorded_voice",
     "any": ["voice sound different", "voice sounds different", "voice sound weird", "voice sounds weird",
             "voice sound strange", "voice sounds strange", "hate the sound of my voice", "voice on a recording",
             "voice on recordings", "voice in a recording", "voice in recordings", "recorded voice", "voice recorded",
             "recording of my voice", "voice on video", "voice in videos", "voice sound so different",
             "voice sounds so different", "voice sound higher", "voice sounds higher", "voice sound so weird"],
     "also": [["recording", "recordings", "recorded", "record", "video", "videos", "voicemail", "playback", "tape",
               "played back", "on camera", "voice memo"]],
     "not": ["hoarse", "lost my voice", "losing my voice", "sore throat", "cold", "laryngitis", "puberty",
             "crack*", "singing lessons", "microphone for", "mic for", "best microphone", "app", "software"],
     "answers": ["Your voice sounds different on a recording because you normally hear yourself two ways: through the "
                 "air, like everyone else, and through the bones of your skull, which carry and boost the low tones. "
                 "A recording only catches the sound that travels through the air, so it seems higher and thinner "
                 "to you, but that's how you sound to other people."]},
]
