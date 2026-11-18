"""Other aspects of the light, sound, energy, heat and color topics (task #13).

Asks that come with a setup ("My kid asked...", "I'm painting my room..."): shadows from a lamp or from
several lights, sundials, why glass is see-through, prisms, plants and light (artificial light, a dark
closet, window direction, hours of light, leaning toward the window), voice pitch, singing in the
shower, the range of hearing, sirens changing pitch, helium voices, seeing the flash before the bang,
wind power on calm days, why predators are fewer than prey, why blankets keep you warm, dark colors and
metal in the sun, balls rolling farther on smooth floors, color schemes and room color and mood,
colors for focus, "feeling blue", shadows on cloudy days, sound speed and temperature, singers
breaking glass, violin sizes, decomposers and producers, cold-water laundry, warm chargers, and hot
sand next to cool water. Answer first, one everyday example, two to four sentences.
"""

_PLANT = ["plant", "plants", "houseplant", "houseplants", "house plant", "house plants", "indoor plant",
          "indoor plants", "seedling", "seedlings", "pothos", "succulent", "succulents", "cactus", "cacti", "fern",
          "ferns", "monstera", "snake plant", "orchid", "orchids", "herbs", "basil", "sunflower", "sunflowers",
          "bean plant", "bean plants", "sprout", "sprouts", "philodendron", "peace lily", "parlor palm",
          "parlour palm", "areca palm", "kentia palm", "majesty palm", "palm plant", "palm plants", "fiddle leaf fig",
          "ficus", "rubber plant", "zz plant", "spider plant", "spider plants", "aloe", "aloe vera", "jade plant",
          "begonia", "begonias", "calathea", "dracaena", "ivy", "bonsai", "african violet", "african violets",
          "geranium", "geraniums", "microgreens", "peperomia", "hoya", "anthurium", "alocasia", "air plant",
          "air plants", "lettuce", "mint", "rosemary", "parsley", "cilantro", "chives"]

_LIGHT_WORDS = ["light", "window", "windows", "sun", "sunlight", "lamp", "sunny", "windowsill"]

_WHY = ["why", "how come", "what makes", "what causes", "cause", "causes", "reason", "explain"]

_COLOR_WORDS = ["color", "colors", "colour", "colours", "color wheel", "colour wheel", "scheme", "schemes", "palette",
                "palettes", "paint", "painting", "art", "design"]

_SEVERAL_SHADOWS = ["two shadows", "2 shadows", "three shadows", "four shadows", "multiple shadows",
                    "several shadows", "more than one shadow", "double shadow", "double shadows", "many shadows",
                    "extra shadow", "second shadow"]


def _sundial(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("make", "build", "diy", "craft", "homemade")):
        return ("Push a pencil or straight stick upright through the middle of a paper plate and set it somewhere "
                "that gets sun all day. Every hour, mark where the shadow falls and write the time beside it; on "
                "the next sunny day your sundial tells the time, as long as you put it back in the same spot "
                "facing the same way.")
    return ("A sundial tells time with a shadow. Its slanted pointer, the gnomon, blocks the sunlight, and as the "
            "Sun crosses the sky from east to west the shadow sweeps around the hour marks like a clock hand. It "
            "only works in sunshine, and it shows sun time, which can be up to about 15 minutes off clock time, "
            "or an hour during daylight saving.")


def _lean(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("sunflower", "sunflowers")) and not words.isdisjoint(
            ("follow", "follows", "following", "track", "tracks", "turn", "turns", "face", "faces", "facing")):
        return ("Young sunflowers really do follow the Sun: by day the east side of the stem grows faster, tipping "
                "the bud west as the Sun moves, and at night the west side catches up, so it faces east again by "
                "dawn. Once the flower opens it stops moving and stays facing east, which warms it in the morning "
                "and draws more bees.")
    return ("Plants bend toward light to catch more of it, a response called phototropism. A growth hormone called "
            "auxin builds up on the shady side of the stem and makes those cells stretch longer, so the stem curves "
            "toward the window. Give the pot a quarter turn every week or so and it will grow straight and even.")


_GROW_LIGHT = ("grow light", "grow lights", "grow lamp", "grow lamps", "grow bulb", "grow bulbs")
_ORDINARY_LIGHT = ("desk lamp", "lamp", "lamps", "regular", "normal", "ordinary", "ceiling light", "ceiling lights",
                   "light bulb", "light bulbs", "overhead light", "overhead lights", "room light", "room lights",
                   "office light", "office lights", "office lighting")


def _artificial(turn, ctx):
    padded = " %s " % turn.text
    grow = any(" %s " % g in padded for g in _GROW_LIGHT)
    if not grow and any(" %s " % o in padded for o in _ORDINARY_LIGHT):
        return ("An ordinary LED lamp does help shade-tolerant plants like pothos, snake plants and ZZ plants, but "
                "only up close: within about 30 centimeters and switched on for 12 hours or more a day. Across a "
                "room its light is too weak to count, so for herbs, succulents or a really dim room, a "
                "full-spectrum LED grow light is the better buy.")
    return ("Yes, plants can grow under artificial light alone, as long as it's bright enough and on long enough. A "
            "full-spectrum LED grow light 15 to 30 centimeters above the leaves for 12 to 16 hours a day keeps most "
            "houseplants, herbs and seedlings healthy, and growers raise whole crops of lettuce indoors this way.")


def _voice(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("morning", "mornings", "woke", "wake", "waking")):
        return ("Your voice is deepest right after you wake up because your vocal folds have rested all night: "
                "they're a little swollen and relaxed, and mucus has settled on them, so they vibrate more slowly. "
                "Talking, a warm drink and moving around bring them back to their usual pitch within an hour or so.")
    return ("Voice pitch comes from the vocal folds: long, thick folds vibrate slowly and sound deep, like a guitar's "
            "fat low strings, while short, thin ones vibrate fast and sound high. Men's folds buzz about 100 to 120 "
            "times a second and women's about 200, because at puberty testosterone makes a boy's voice box grow and "
            "his folds lengthen, so his voice cracks and drops in his early teens.")


def _helium(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("safe", "dangerous", "danger", "harmful", "harm", "bad", "die", "kill", "risk",
                             "risky", "unsafe", "pass")):
        return ("A single breath from a party balloon is usually harmless, but helium pushes oxygen out of your "
                "lungs, so breathing it again and again, or straight from a pressurized tank, can make you pass out "
                "within seconds, and people have died that way. It's a trick best skipped, especially by kids.")
    return ("Sound travels almost three times faster through helium than through air, because helium is so light. "
            "Your vocal cords still buzz at the same rate, but the faster sound shifts which tones your throat and "
            "mouth boost toward the high end, so you come out squeaky, like a cartoon chipmunk. A few breaths of "
            "normal air and your voice is back.")


def _see_before_hear(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("firework", "fireworks")):
        return ("Light is almost a million times faster than sound. The flash of a firework reaches you almost "
                "instantly, while its bang travels at about 343 meters a second, roughly a kilometer every 3 "
                "seconds, so from far away you see the burst a second or more before you hear it.")
    return ("Light is almost a million times faster than sound. The flash reaches you almost instantly, at about "
            "300,000 kilometers a second, while thunder plods along at about 343 meters a second, roughly a "
            "kilometer every 3 seconds. So the farther away the storm, the longer the gap between seeing the flash "
            "and hearing the boom.")


_PREDATORS = ["lions", "tigers", "wolves", "hawks", "eagles", "owls", "sharks", "foxes", "cheetahs", "leopards",
              "bears", "polar bears", "orcas", "killer whales", "snakes", "crocodiles", "jaguars", "hyenas",
              "coyotes", "big cats"]
_PREDATOR_KINDS = ["predators", "carnivores", "meat eaters", "top predators", "hunters"]
_PREY = ["zebras", "gazelles", "antelopes", "antelope", "deer", "rabbits", "mice", "fish", "seals", "sheep",
         "wildebeest", "insects", "plants", "grass", "buffalo", "hares", "squirrels", "frogs", "krill", "caribou",
         "elk", "moose", "lemmings", "bugs", "worms"]
_PREY_KINDS = ["prey", "herbivores", "plant eaters"]


def _fewer_predators(turn, ctx):
    padded = " %s " % turn.text
    pred = next((p for p in _PREDATORS if " %s " % p in padded), "predators")
    prey = next((q for q in _PREY if " %s " % q in padded), "plant eaters")
    return ("Because energy runs out as it moves up a food chain. A predator gets only about a tenth of the energy "
            "stored in the animals it eats; the rest was used by the prey to move, grow and keep warm, or lost as "
            "heat. So the land that feeds plenty of %s can only support a few %s, and every ecosystem ends up with "
            "far fewer hunters than hunted." % (prey, pred))


ENTRIES = [
    # ----- light and shadows -----
    {"id": "school.light.shadow_near_light",
     "any": ["shadow", "shadows"],
     "also": [["lamp", "lamps", "flashlight", "flashlights", "torch", "candle", "candles", "projector", "light bulb",
               "bulb", "porch light", "night light", "nightlight", "spotlight", "the light"],
              ["closer", "nearer", "farther", "further", "away", "toward", "towards", "walk", "walks", "move", "moves",
               "moving", "bigger", "larger", "smaller", "grow", "grows", "shrink", "shrinks", "size", "huge", "giant"]],
     "not": _SEVERAL_SHADOWS + ["eyeshadow", "eye shadow", "makeup", "game", "games", "movie", "film", "anime",
                                "lung", "lungs", "x ray", "xray", "streetlight", "streetlights", "street light",
                                "street lights", "street lamp", "street lamps", "lamppost", "lampposts", "buy"],
     "weight": 0.1,
     "answers": ["The closer you get to a lamp, the bigger your shadow grows. Light spreads out from the bulb in "
                 "straight lines, so up close your body blocks a wide cone of it and throws a giant shadow on the "
                 "wall; step back toward the wall and the shadow shrinks to about your real size, with sharper "
                 "edges. Shadow puppet shows use this trick."]},
    {"id": "school.light.several_shadows",
     "any": _SEVERAL_SHADOWS,
     "not": ["eyeshadow", "game", "games", "movie", "film", "anime", "book", "novel", "episode", "show"],
     "weight": 0.15,
     "answers": ["Every light makes its own shadow. Standing between two streetlights, your body blocks light from "
                 "both, so you get two shadows, each pointing away from its lamp, darkest where they overlap. "
                 "Stadium floodlights on all sides give players four faint shadows, while the Sun, one faraway "
                 "light, only ever gives you one."]},
    {"id": "school.light.sundial",
     "any": ["sundial", "sundials", "sun dial", "sun dials", "shadow clock", "shadow clocks"],
     "not": ["buy", "price", "cost", "for sale", "tattoo"],
     "weight": 0.2,
     "answers": [_sundial]},
    {"id": "school.light.see_through_why",
     "any": ["see through", "see thru", "glass transparent", "glass is transparent", "glass so clear", "glass is clear",
             "glass clear", "window transparent", "windows transparent"],
     "also": [["glass", "window", "windows", "windshield", "water", "plastic wrap", "cling film", "air", "wood",
               "wooden", "door", "doors", "wall", "walls", "metal", "brick", "bricks", "cardboard", "ice", "diamond",
               "crystal", "plastic", "paper", "rock", "stone"],
              ["why", "how come", "what makes", "how is it", "what lets", "what allows", "explain"]],
     "not": ["leggings", "shirt", "shirts", "dress", "pants", "skirt", "fabric", "clothes", "swimsuit", "bra",
             "tights", "curtain*", "blind*", "privacy", "tint*", "x ray", "xray", "superman", "skin", "ghost*", "fog*",
             "cloudy", "streak*", "dirty", "frost*", "condensation", "steam*", "scratch*", "lie", "lies", "lying",
             "excuse", "excuses", "boss", "friend"],
     "weight": 0.1,
     "answers": ["Clear things like glass and water are transparent: light passes straight through them without "
                 "being absorbed or scattered, so light from whatever is behind reaches your eyes in order and you "
                 "see a sharp picture. Wood, metal and brick are opaque: they soak up or bounce back all the light "
                 "that hits them, so none gets through and they cast solid shadows."]},
    {"id": "school.light.prism",
     "any": ["prism", "prisms"],
     "also": [["light", "rainbow", "rainbows", "color", "colors", "colour", "colours", "sunlight", "white light",
               "spectrum", "split", "splits", "bend", "bends", "refract*"]],
     "not": ["triangular", "rectangular", "pentagonal", "hexagonal", "faces", "edges", "vertices", "volume",
             "surface area", "shape", "shapes", "3d", "net", "cube", "pyramid", "glasses", "lens", "lenses",
             "prescription", "double vision", "eye", "eyes", "pink floyd", "album", "prison"],
     "weight": 0.05,
     "answers": ["A prism splits white light into a rainbow. Light slows down and bends as it passes into and out of "
                 "the glass, and each color bends by a slightly different amount, violet the most and red the "
                 "least, so the colors fan out from red through orange, yellow, green and blue to violet. Raindrops "
                 "do the same to sunlight to make a rainbow."]},
    # ----- plants and light -----
    {"id": "school.plants.lean_toward_light",
     "any": ["lean", "leans", "leaning", "bend", "bends", "bending", "tilt", "tilts", "tilting", "crooked", "lopsided",
             "grow toward", "grows toward", "growing toward", "grow towards", "grows towards", "growing towards",
             "turn toward", "turns toward", "turning toward", "reach toward", "reaching toward", "reaching for",
             "stretch toward", "stretches toward", "stretching toward", "phototropism", "follow the sun",
             "follows the sun", "following the sun", "face the sun", "faces the sun", "facing the sun",
             "track the sun", "tracks the sun"],
     "also": [_PLANT, _LIGHT_WORDS + ["phototropism"]],
     "not": ["fence", "posture", "back", "neck", "wind", "windy", "storm", "repot*", "stake", "stakes", "pot is"],
     "weight": 0.1,
     "answers": [_lean]},
    {"id": "school.plants.artificial_light",
     "any": ["artificial light", "artificial lights", "artificial lighting", "grow light", "grow lights", "grow lamp",
             "grow lamps", "grow bulb", "grow bulbs", "led light", "led lights", "led lamp", "led bulb", "led bulbs",
             "desk lamp", "lamp", "lamps", "light bulb", "light bulbs", "fluorescent light", "fluorescent lights",
             "ceiling light", "ceiling lights", "overhead light", "overhead lights", "indoor lighting", "room light",
             "room lights", "office light", "office lights", "office lighting", "under lights"],
     "also": [_PLANT],
     "not": ["aquarium", "fish", "tank", "reptile*", "lizard*", "gecko*", "chick", "chicks", "chicken*", "camera",
             "photo*", "bill", "christmas", "fairy lights", "string lights", "lamp oil", "heat lamp", "power plant*",
             "plant based", "nuclear plant*", "lava lamp"],
     "weight": 0.1,
     "answers": [_artificial]},
    {"id": "school.plants.kept_in_dark",
     "any": ["in the dark", "in darkness", "no light", "without light", "without any light", "without sunlight",
             "without any sunlight", "without sun", "no sunlight", "no sun", "dark closet", "dark room",
             "dark cupboard", "dark bathroom", "dark corner", "dark hallway", "dark office", "dark apartment",
             "windowless", "no window", "no windows", "in a closet", "in the closet", "in a cupboard", "in a box",
             "in the basement",
             "in a basement", "never gets sun", "never gets light", "never gets sunlight", "gets no light",
             "gets no sun", "lack of light", "not enough light", "not enough sun", "not enough sunlight",
             "too little light"],
     "also": [_PLANT, ["happen*", "survive", "survives", "live", "last", "die", "dies", "dying", "grow", "grows",
                       "pale", "yellow", "white", "leggy", "long", "stretch*", "what if", "sign", "signs",
                       "symptom*", "look like"]],
     "not": ["seed", "seeds", "germinat*", "mushroom*", "fungus", "glow*", "grow light*", "grow lamp*", "lamp",
             "lamps", "led", "artificial", "bulb", "bulbs", "which plant*", "what plant*", "best plant*",
             "plants that", "plants for", "recommend*", "good plant*", "list", "night", "nighttime", "at night"],
     "not_qtypes": ["ideas"],
     "weight": 0.05,
     "answers": ["A plant can't make food without light, so in the dark it lives off the sugar stored in its leaves, "
                 "stems and roots. Within a week or two its leaves turn pale yellow as the green chlorophyll breaks "
                 "down, and new stems grow long, thin and floppy as they stretch to find light. A few days of "
                 "darkness does little harm, but weeks of it starve most plants."]},
    {"id": "school.plants.window_direction",
     "any": ["south facing", "north facing", "east facing", "west facing", "which window", "what window",
             "which windows", "window direction", "which direction", "what direction", "facing window",
             "facing windows", "north window", "south window", "east window", "west window", "north windows",
             "south windows", "east windows", "west windows"],
     "also": [_PLANT],
     "not": ["solar panel*", "garden bed*", "vegetable garden", "lawn", "grass", "tent", "bed", "desk", "mirror",
             "feng shui"],
     "weight": 0.1,
     "answers": ["North of the equator, a south-facing window gets the most sun, bright for most of the day, which "
                 "cacti, succulents and herbs love. East windows get gentle morning sun that suits most houseplants, "
                 "west windows get hot afternoon sun, and north windows stay dim, so they're best for pothos, snake "
                 "plants and ferns. South of the equator, swap north and south."]},
    {"id": "school.plants.how_much_light",
     "any": ["hours of light", "hours of sunlight", "hours of sun", "hours of direct sun", "hours of direct sunlight",
             "how much light", "how much sunlight", "how much sun", "enough light", "enough sunlight", "enough sun"],
     "also": [["houseplant", "houseplants", "house plant", "house plants", "indoor plant", "indoor plants", "plant",
               "plants", "succulent", "succulents", "cactus", "cacti", "pothos", "fern", "ferns", "monstera",
               "orchid", "orchids", "herbs", "snake plant"]],
     "not": ["tomato*", "pepper*", "vegetable*", "lawn", "grass", "garden bed*", "fruit tree*", "rose", "roses",
             "solar panel*", "chicken*", "baby", "babies", "vitamin d", "skin", "tan", "tanning", "sunburn",
             "not enough"],
     "weight": 0.05,
     "answers": ["Most houseplants want about 6 hours or more of bright, indirect light a day, like a spot near a "
                 "window where harsh midday sun doesn't hit the leaves. Cacti, succulents and herbs want 6 or more "
                 "hours of direct sun, while pothos, snake plants and ZZ plants manage on much less. Under a grow "
                 "light, aim for 12 to 16 hours."]},
    # ----- sound -----
    {"id": "school.sound.voice_pitch",
     "any": ["deeper", "deep", "lower", "low", "higher", "high", "squeaky", "crack", "cracks", "cracking", "cracked",
             "break", "breaks", "breaking", "drop", "drops", "dropped", "pitch", "pitched"],
     "also": [["voice", "voices"],
              _WHY + ["when", "men", "women", "boys", "girls", "puberty", "man", "woman", "morning", "mornings",
                      "teen", "teens", "teenager", "teenagers"]],
     "not": ["how do i", "how can i", "how to", "make my voice", "exercise*", "lesson*", "hoarse", "sore throat",
             "cold", "flu", "laryngitis", "sick", "lost my voice", "phone", "record*", "app", "changer", "filter",
             "mic", "microphone", "singer", "singers", "singing", "sing", "song", "songs", "actor", "anime",
             "character", "dog", "dogs", "cat", "cats", "bird", "birds", "nervous", "anxious", "anxiety", "scared",
             "cry*", "emotional", "upset", "excited", "helium", "voice mail", "voicemail", "alexa", "siri",
             "assistant", "volume", "speaker*", "shout*", "yell*", "scream*", "concert", "cheer*", "strain*",
             "notes", "note", "karaoke", "choir", "range", "practice", "practise"],
     "answers": [_voice]},
    {"id": "school.sound.shower_singing",
     "any": ["in the shower", "in the bathroom", "in a bathroom", "in a stairwell", "in the stairwell",
             "shower singing", "singing in the shower"],
     "also": [["sing", "singing", "sings", "sang", "singer", "voice", "voices", "sound better", "sounds better",
               "sound so good", "sounds so good", "sound good", "sounds good", "sound louder", "sounds louder",
               "sound fuller", "sounds fuller", "echo", "echoes", "echoey", "acoustic*", "reverb"]],
     "not": ["speaker*", "radio", "phone", "podcast*", "music while", "mold", "mould", "fan", "drain", "pipe*",
             "leak*", "toilet", "plumb*", "baby", "dog", "cat", "faucet", "water heater", "shower head", "showerhead",
             "practice", "practise", "how can i", "how do i", "tips", "lesson*", "warm up", "exercise*"],
     "weight": 0.1,
     "answers": ["A bathroom is small and lined with hard tile, glass and porcelain, which bounce your voice around "
                 "instead of soaking it up. Those quick reflections add a natural echo, or reverb, that blends your "
                 "notes and hides small wobbles, and the little room boosts some low notes, so you sound fuller and "
                 "louder. The warm, steamy air keeps your vocal cords moist too."]},
    {"id": "school.sound.hearing_range",
     "any": ["frequencies can humans hear", "frequency can humans hear", "frequencies can we hear",
             "frequencies can people hear", "frequencies do humans hear", "frequencies humans can hear",
             "frequencies we can hear", "hearing range", "range of hearing", "range of human hearing",
             "human hearing range", "how high can humans hear", "how high can we hear", "how high can people hear",
             "how low can humans hear", "how low can we hear", "highest sound humans can hear",
             "highest pitch humans can hear", "highest frequency humans can hear", "lowest sound humans can hear",
             "highest sound we can hear", "highest pitch we can hear", "lowest sound we can hear",
             "sounds humans can not hear", "sounds we can not hear", "sounds people can not hear", "too high to hear",
             "too high for us to hear", "too low to hear", "too low for us to hear", "mosquito tone",
             "mosquito sound", "only kids can hear", "only teenagers can hear", "only young people can hear",
             "only teens can hear", "hear high frequencies", "hear high pitches", "hear high pitched sounds"],
     "not": ["dog", "dogs", "cat", "cats", "bat", "bats", "whale*", "elephant*", "dolphin*", "bird*", "insect*",
             "tinnitus", "ringing", "hearing aid*"],
     "weight": 0.1,
     "answers": ["People hear from about 20 hertz, a deep rumble, up to about 20,000 hertz, a thin, high whine; "
                 "hertz means vibrations per second. The top end slips with age, so many adults can't hear above "
                 "15,000 to 17,000 hertz, which is why some tones only teenagers notice. Lower sounds are "
                 "infrasound, used by elephants and whales, and higher ones are ultrasound, used by bats."]},
    {"id": "school.sound.doppler",
     "any": ["doppler", "siren", "sirens", "ambulance", "ambulances", "fire truck", "fire trucks", "fire engine",
             "fire engines", "police car", "police cars", "train horn", "train whistle", "race car", "race cars",
             "car horn", "motorcycle", "motorcycles"],
     # the sound itself has to change: "why do motorcycles pass so close" is not the Doppler effect
     "also": [["pitch", "tone", "note", "sound", "sounds", "noise", "noises"],
              ["change", "changes", "changing", "different", "drop", "drops", "higher", "lower", "deeper", "shift",
               "shifts", "goes down", "go down", "bend", "bends", "neeeow"],
              _WHY],
     "not": ["pull over", "what should i do", "what do i do", "yield", "right of way", "move over", "complaint",
             "insurance", "radar", "weather", "ultrasound", "pregnan*", "baby", "heartbeat", "fetal", "cost", "bill",
             "ride", "license", "licence", "exam", "test"],
     "weight": 0.1,
     "answers": ["That's the Doppler effect. As the siren races toward you, each sound wave is sent out a little "
                 "closer to you than the last, so the waves bunch up and arrive more often, which you hear as a "
                 "higher pitch. Once it passes, the waves stretch out behind it and the pitch drops, even though the "
                 "siren itself never changed its note."]},
    {"id": "school.sound.helium_voice",
     "any": ["helium"],
     "also": [["voice", "voices", "squeaky", "squeak", "high pitched", "higher", "funny", "chipmunk", "talk",
               "talking", "sound", "sounds", "speak", "speaking", "inhale", "inhaling", "breathe", "breathing",
               "suck", "sucking"]],
     "not": ["tank rental", "price", "cost", "buy", "shortage", "mri", "float", "floats", "floating", "deflate*",
             "last", "lasts", "balloon arch", "leak*"],
     "weight": 0.1,
     "answers": [_helium]},
    {"id": "school.sound.see_before_hear",
     "any": ["see lightning before", "see the lightning before", "see the flash before", "lightning before we hear",
             "lightning before you hear", "lightning before i hear", "before we hear it", "before you hear it",
             "before i hear it", "before hearing it", "before we hear the", "before you hear the",
             "before i hear the", "see it before", "see the flash first", "see lightning first",
             "see the lightning first", "hear it after", "hear the boom after", "hear the bang after",
             "hear it later"],
     "also": [["lightning", "flash", "flashes", "firework", "fireworks", "explosion", "explosions", "thunder", "storm",
               "storms", "bang", "boom"]],
     "not": ["photo*", "camera", "video", "tv", "stream*", "lag", "bluetooth", "headphones", "airpods", "speaker*",
             "movie", "game"],
     "weight": 0.1,
     "answers": [_see_before_hear]},
    # ----- energy -----
    {"id": "school.energy.wind_calm_days",
     "any": ["wind stops", "wind does not blow", "wind is not blowing", "wind does not", "no wind", "not windy",
             "calm day", "calm days", "still day", "still days", "wind dies down", "wind drops", "reliable",
             "unreliable", "reliability", "intermittent", "backup", "when there is no wind", "wind is calm",
             "without wind", "low wind"],
     "also": [["wind power", "wind energy", "wind turbine", "wind turbines", "wind farm", "wind farms", "windmill",
               "windmills"]],
     "not": ["car", "cars", "boat", "sail*", "kite*", "phone", "internet"],
     "weight": 0.05,
     "answers": ["A single turbine is only as steady as the weather: it starts turning at about 12 km/h of wind and "
                 "shuts down in storms above about 90 km/h. Power grids make wind dependable by spreading wind farms "
                 "over wide areas, since it's usually blowing somewhere, and by balancing them with solar, hydro, "
                 "gas plants and big batteries that store spare power for calm spells."]},
    {"id": "school.food_chain.fewer_predators",
     "any": (["fewer " + p for p in _PREDATORS + _PREDATOR_KINDS] + ["so few " + p for p in _PREDATORS + _PREDATOR_KINDS]
             + ["less " + p for p in _PREDATORS + _PREDATOR_KINDS]
             + ["more %s than" % q for q in _PREY + _PREY_KINDS if q not in ("fish", "plants", "grass")]),
     "also": [["than", "compared to", "compared with", "food chain", "food chains", "food web", "food webs",
               "ecosystem", "ecosystems", "energy", "pyramid", "top of", "wild", "savanna", "savannah"]],
     "not": ["zoo", "my area", "my yard", "my neighborhood", "near me", "hunting season", "poach*", "extinct*",
             "endangered", "decline*", "climate change", "than before", "used to", "anymore", "these days",
             "disappear*", "losing", "pet", "pets"],
     "weight": 0.1,
     "answers": [_fewer_predators]},
    # ----- heat -----
    {"id": "school.heat.blanket_warmth",
     "any": ["blanket", "blankets", "coat", "coats", "jacket", "jackets", "sweater", "sweaters", "mittens", "gloves",
             "sleeping bag", "sleeping bags", "duvet", "duvets", "comforter", "quilt", "wool", "fur", "feathers",
             "layers", "igloo", "igloos", "scarf"],
     "also": [["keep you warm", "keeps you warm", "keep us warm", "keeps us warm", "keep me warm", "keeps me warm",
               "keep people warm", "keeps people warm", "keep them warm", "keeps them warm", "keep it warm",
               "keeps it warm", "keep animals warm", "keeps animals warm", "keep warm", "make heat", "makes heat",
               "produce heat", "produces heat", "create heat", "creates heat", "give off heat", "gives off heat",
               "generate heat", "generates heat", "warm you up", "warms you up", "insulat*", "trap heat",
               "traps heat", "trapping heat", "hold heat", "holds heat"],
              # an explanation ask, not "how should I layer to keep warm on a hike"
              _WHY + ["make heat", "makes heat", "produce heat", "produces heat", "create heat", "creates heat",
                      "generate heat", "generates heat", "give off heat", "gives off heat", "science", "actually"]],
     "not": ["baby", "infant", "newborn", "dog", "dogs", "cat", "cats", "puppy", "kitten", "wash*", "dry*", "buy",
             "best", "recommend*", "brand*", "size", "fit", "store", "electric blanket*", "weighted blanket*",
             "heated", "battery", "sids", "safe", "safety", "car seat", "how many", "what temperature", "tog",
             "which", "warmest", "what kind", "what type", "should i get", "should i buy", "should i wear",
             "what to wear"],
     "weight": 0.1,
     "answers": ["Blankets and coats don't make any heat; they trap the heat your body already makes. Their fibers "
                 "hold lots of tiny pockets of still air, and still air is a poor conductor, so your warmth leaks "
                 "away much more slowly. That's also why wrapping an ice cube in a blanket keeps it frozen longer: "
                 "insulation slows heat moving either way."]},
    {"id": "school.heat.dark_colors_hot",
     "any": ["dark colors", "dark colours", "dark color", "dark colour", "darker colors", "darker colours", "black",
             "dark clothes", "dark clothing", "dark seats", "dark car", "dark cars", "dark shirt", "dark shirts",
             "dark surfaces", "dark surface", "dark objects", "dark things", "black things", "black objects"],
     "also": [["absorb", "absorbs", "absorbing", "hotter", "heat up", "heats up", "get hot", "gets hot", "get so hot",
               "gets so hot", "warmer", "more heat", "soak up", "soaks up", "attract heat", "attracts heat"],
              _WHY + ["is it true", "really", "do", "does"]],
     "not": ["hair", "dye", "skin", "mold", "mould", "spot", "spots", "stool", "poop", "pee", "urine", "tongue",
             "nails", "leaves", "black hole*", "black ice", "black friday", "screen", "phone", "laptop", "led",
             "paint my", "walls", "wall", "room", "pan", "pans", "cast iron", "oven", "bake*", "baking", "cookie*",
             "toast", "coffee", "tea", "dog", "dogs", "cat", "cats", "fur", "horse", "tint"],
     "weight": 0.1,
     "answers": ["Dark colors absorb most of the sunlight that hits them and turn it into heat, while light colors "
                 "reflect most of it away. Black absorbs nearly all of it, so black car seats, asphalt and T-shirts "
                 "get much hotter in the sun than white ones, often 10 °C or more hotter to the touch. That's why "
                 "light-colored clothes keep you cooler on sunny days."]},
    {"id": "school.heat.metal_hot_in_sun",
     "any": ["metal"],
     "also": [["hot", "hotter", "heat up", "heats up", "burn", "burns", "burning", "scalding", "too hot"],
              ["sun", "sunny", "summer", "sunshine", "outside", "outdoors", "playground", "slide", "slides", "bench",
               "benches", "seatbelt", "seat belt", "buckle", "railing", "plastic", "wood", "wooden"]],
     "not": ["pan", "pans", "pot", "pots", "microwave", "oven", "stove", "grill", "cook*", "bake*", "heavy metal",
             "metal music", "band", "jewelry", "jewellery", "allergy", "allergic", "rash", "fever", "roof*",
             "detector", "spoon", "spoons", "soup", "tea", "coffee", "mug", "bottle", "straw", "phone", "laptop",
             "case", "should i", "which", "buy", "better"],
     "weight": 0.1,
     "answers": ["Metal is a great conductor of heat, so when you touch a sun-baked metal slide it pours its heat "
                 "into your skin fast. Plastic and wood pass heat along slowly, so even at the same temperature they "
                 "feel much milder. On a summer day a metal slide can pass 60 °C, hot enough to burn, so test it "
                 "with the back of your hand first."]},
    # ----- forces -----
    {"id": "school.forces.roll_farther",
     "any": ["roll farther", "rolls farther", "roll further", "rolls further", "go farther", "goes farther",
             "go further", "goes further", "slide farther", "slides farther", "slide further", "slides further",
             "roll longer", "rolls longer", "travel farther", "travels farther", "travel further", "travels further"],
     "also": [["ball", "balls", "marble", "marbles", "toy car", "toy cars", "skateboard", "wheel", "wheels", "puck",
               "cart", "block", "box", "hockey puck"],
              ["carpet", "grass", "smooth", "rough", "ice", "friction", "sand", "surface", "surfaces", "floor",
               "floors", "rug", "tile", "concrete", "road"]],
     "not": ["golf", "bowling", "gas", "fuel", "mileage", "mpg", "battery", "highway", "electric"],
     "weight": 0.1,
     "answers": ["Friction is what slows a rolling ball, and rough surfaces make much more of it. Carpet fibers "
                 "squash and drag against the ball, turning its motion energy into heat with every turn, while a "
                 "smooth floor barely grips it, so it rolls much farther. On ice there's even less friction, and "
                 "with none at all, Newton's first law says it would keep rolling forever."]},
    # ----- color schemes and rooms -----
    {"id": "school.colors.analogous",
     "any": ["analogous"],
     "also": [_COLOR_WORDS],
     "not": ["structure*", "homologous", "organ*", "evolution", "biology"],
     "weight": 0.15,
     "answers": ["Analogous colors are neighbors on the color wheel, usually three in a row, like yellow, "
                 "yellow-orange and orange, or blue, blue-green and green. Because they share a base color they "
                 "blend smoothly and feel calm and harmonious, so they suit restful rooms, outfits and artwork, with "
                 "one color leading and the others as accents."]},
    {"id": "school.colors.triadic",
     "any": ["triadic", "triad", "triads"],
     "also": [_COLOR_WORDS],
     "not": ["chord*", "music", "guitar", "piano", "major", "minor"],
     "weight": 0.15,
     "answers": ["A triadic color scheme uses three colors spaced evenly around the color wheel, like red, yellow and "
                 "blue, or orange, green and purple. It looks bright and balanced, which is why it's popular in "
                 "kids' rooms, logos and cartoons; it works best when one color dominates and the other two appear "
                 "in smaller doses."]},
    {"id": "school.colors.split_complementary",
     "any": ["split complementary", "split complement", "split complementaries"],
     "weight": 0.15,
     "answers": ["A split-complementary scheme pairs one color with the two colors on either side of its opposite on "
                 "the color wheel, like blue with red-orange and yellow-orange. You keep most of the punch of "
                 "complementary colors with less clash, which makes it an easy, eye-catching choice for beginners."]},
    {"id": "school.colors.room_mood",
     "any": ["affect your mood", "affect my mood", "affect our mood", "affect mood", "affects mood",
             "affects your mood", "affects my mood", "affect how you feel", "affect how we feel", "affect how i feel",
             "affects how you feel", "change your mood", "change my mood", "influence your mood", "influence mood",
             "influences mood", "impact your mood", "impact mood", "impacts mood", "mood booster", "boost your mood",
             "boost my mood", "effect on mood", "effect on your mood", "affect your emotions", "affect emotions",
             "make you feel", "make me feel", "makes you feel", "makes me feel", "make people feel",
             "makes people feel"],
     "also": [["color", "colors", "colour", "colours", "paint", "wall color", "wall colors"],
              ["room", "rooms", "bedroom", "walls", "wall", "office", "kitchen", "living room", "classroom", "home",
               "house", "space"]],
     "not": ["logo", "brand*", "website", "marketing", "clothes", "outfit", "wear", "wearing", "hair", "food", "plate",
             "lighting", "light bulb*", "led", "screen"],
     "weight": 0.1,
     "answers": ["Wall colors do nudge your mood, though only a little: soft blues and greens make a room feel calm "
                 "and restful, warm yellows and oranges feel cheerful and sociable, and strong reds energize but can "
                 "feel too intense in a bedroom. Light shades also make a space feel bigger and airier, while deep "
                 "ones feel cozy, so pick shades you enjoy being around."]},
    {"id": "school.colors.focus_study",
     "any": ["focus", "concentrate", "concentration", "studying", "productive", "productivity"],
     "also": [["color", "colors", "colour", "colours"],
              ["help", "helps", "helped", "best", "good", "better", "improve", "improves", "boost", "boosts",
               "increase", "increases"]],
     "not": ["focus group", "camera", "lens", "photo*", "hair", "outfit", "wear", "clothes", "logo", "brand*", "font",
             "eye", "eyes", "color blind*", "colorblind", "screen", "display", "printer", "highlighter*", "pen",
             "pens", "notes", "flashcard*", "flash card*", "code", "coding"],
     "weight": 0.1,
     "answers": ["Blues and greens are the colors most often linked with focus: they feel calm and steady, so they "
                 "suit a study corner or home office, and green is easy on the eyes over long stretches. Small "
                 "touches of yellow or orange add energy without distracting, while big areas of bright red tend to "
                 "feel restless. A tidy desk and good light matter even more than the wall color."]},
    {"id": "school.colors.feeling_blue_idiom",
     "any": ["feeling blue", "feel blue", "feels blue", "felt blue", "blue mean sad", "blue means sad",
             "blue for sad", "blue mean sadness", "blue with sadness", "blue linked to sadness", "blue and sadness",
             "blue mean depressed", "blue is sad", "blue a sad color", "blue the color of sadness"],
     "also": [["why", "how come", "where", "origin", "come from", "comes from", "mean", "means", "say", "saying",
               "phrase", "expression", "idiom", "associate*"]],
     "not": ["music", "guitar", "song", "songs", "band", "blues scale", "festival", "i feel", "i am feeling",
             "i have been feeling", "i get", "i always", "i keep", "make me", "tips", "help me", "winter", "lately",
             "today", "this week"],
     "weight": 0.15,
     "answers": ["Blue has meant sad in English since the late 1300s, and in the 1700s gloomy moods were blamed on "
                 "\"the blue devils.\" By the 1800s \"feeling blue\" was an everyday phrase, and blues music later "
                 "took its name from the same idea. Blue may have stuck because it's the color of rain, tears and "
                 "cold, dim days."]},
    # ----- more light, sound, energy and heat -----
    {"id": "school.light.cloudy_shadows",
     "any": ["shadow", "shadows"],
     "also": [["cloudy", "clouds", "cloud", "overcast", "gray day", "grey day", "fog", "foggy"]],
     "not": ["eyeshadow", "game", "games", "movie", "film", "anime", "lung", "x ray", "mood", "depression", "photo*",
             "picture*", "camera"],
     "weight": 0.15,
     "answers": ["On a cloudy day the clouds scatter sunlight in every direction, so light reaches you from the whole "
                 "sky instead of from one bright spot. With light coming from all sides, there's no single direction "
                 "for your body to block, so your shadow fades to a faint blur or disappears. As soon as the Sun "
                 "breaks through, a sharp shadow snaps back."]},
    {"id": "school.sound.speed_temperature",
     "any": ["hot day", "hot days", "cold day", "cold days", "warm day", "warm days", "hot air", "cold air", "warm air",
             "warmer air", "colder air", "temperature", "temperatures", "summer", "winter", "warmer", "colder",
             "altitude", "high up", "humid", "humidity", "cold nights", "cold night"],
     "also": [["sound", "sounds", "speed of sound", "sound waves", "sound wave"],
              ["faster", "slower", "speed", "travel", "travels", "fast", "quicker", "carry", "carries", "farther",
               "further"]],
     "not": ["phone", "speaker*", "internet", "wifi", "car", "engine", "music", "song", "voice", "hearing aid*",
             "guitar", "piano", "tires", "house", "pipes", "floor*", "roof", "fridge", "furnace", "ac", "heater"],
     "weight": 0.1,
     "answers": ["Yes, sound travels faster in warm air: about 331 meters per second at 0 °C, rising roughly 0.6 m/s "
                 "for every degree warmer, so about 343 m/s at 20 °C and 349 at 30 °C. Warmer air molecules move "
                 "faster and pass the vibration along sooner. It's also why sounds carry oddly far on cold, still "
                 "nights, when warmer air above bends sound back down."]},
    {"id": "school.sound.break_glass",
     "any": ["break a glass", "break glass", "breaks glass", "breaking glass", "shatter a glass", "shatter glass",
             "shatters glass", "shattering glass", "break a wine glass", "shatter a wine glass", "crack a glass",
             "crack glass", "break a window", "shatter a window", "break windows", "shatter windows",
             "breaks a glass", "shatters a glass"],
     "also": [["voice", "voices", "singer", "singers", "sing", "singing", "sound", "sounds", "note", "notes",
               "scream", "screaming", "high note", "opera", "pitch", "loud", "noise", "sonic"]],
     "not": ["dishwasher", "oven", "microwave", "freezer", "hot water", "cold water", "temperature", "heat", "drop",
             "dropped", "insurance", "clean up", "cleanup", "vacuum", "cut", "cuts", "hammer", "emergency"],
     "weight": 0.15,
     "answers": ["It can be done, though it's rare. Every wine glass has a natural note it rings at when you tap it, "
                 "and if a singer holds exactly that note loud enough, usually above 100 decibels, each sound wave "
                 "pushes the glass in step with its own vibration, a build-up called resonance. The rim wobbles more "
                 "and more until the glass cracks, and thin crystal with a tiny flaw goes first."]},
    {"id": "school.sound.violin_size",
     "any": ["violin size", "violin sizes", "size violin", "sized violin", "size of violin", "size of a violin",
             "size for a violin", "violin for a child", "violin for my child", "violin for my son",
             "violin for my daughter", "violin for a kid", "violin for my kid", "fractional violin",
             "half size violin", "quarter size violin", "full size violin"],
     "also": [["size", "sizes", "sized", "fit", "fits", "big", "small", "rent", "buy", "get", "need", "which", "what",
               "how"]],
     "weight": 0.15,
     "answers": ["Kids' violins come in fractional sizes matched to arm length more than age, but roughly: 1/16 or "
                 "1/10 for ages 3 to 4, 1/8 for 4 to 5, 1/4 for 5 to 7, 1/2 for 7 to 9, 3/4 for 9 to 11, and full "
                 "size from about 11 or 12, so most six-year-olds play a 1/4. With the arm stretched out, the palm "
                 "should cup the scroll comfortably; a teacher or violin shop can check in a minute."]},
    {"id": "school.food_chain.decomposers_energy",
     "any": ["decomposer", "decomposers"],
     "also": [["energy"]],
     "not": ["compost bin", "buy", "worm farm"],
     "weight": 0.1,
     "answers": ["Decomposers like fungi, bacteria and earthworms get their energy by breaking down dead plants, "
                 "animals and waste. As they feed they use up the last energy stored in those remains, giving it off "
                 "as heat, and they return nutrients like nitrogen to the soil so plants can grow again. Without "
                 "them, energy and nutrients would stay locked up in dead matter."]},
    {"id": "school.food_chain.why_producers",
     "any": ["called producers", "called a producer", "called the producers", "plants producers",
             "plants are producers", "plant a producer", "plants considered producers", "producers in a food chain",
             "producers in the food chain", "role of producers", "producers do", "producers important",
             "why are producers", "what makes plants producers", "what makes a plant a producer"],
     "weight": 0.1,
     "answers": ["Plants are called producers because they make, or produce, their own food. Using sunlight, water "
                 "and carbon dioxide, they build sugar by photosynthesis, capturing the Sun's energy in a form other "
                 "living things can eat. Every food chain starts with them: plant eaters get their energy from "
                 "plants, and meat eaters get theirs from the plant eaters."]},
    {"id": "school.energy.cold_water_wash",
     "any": ["cold water", "cold wash", "cold cycle", "wash cold", "washing in cold", "wash in cold", "hot water",
             "warm water", "hot wash", "hot cycle"],
     "also": [["wash", "washing", "laundry", "clothes", "washer", "washing machine", "load", "loads"],
              ["save", "saves", "saving", "energy", "electricity", "money", "bill", "bills", "cheaper", "cost",
               "costs", "efficient"]],
     "not": ["dishes", "dishwasher", "shower", "showers", "bath", "baths", "face", "hair", "hand", "hands", "baby",
             "bottle", "bottles", "water heater", "tank", "pipes", "plumb*", "car", "dog", "dogs"],
     "weight": 0.1,
     "answers": ["Yes, it's one of the easiest energy savers at home: about 90% of the energy a washing machine uses "
                 "goes into heating the water. Switching from hot to cold cuts most of that, and modern detergents "
                 "clean well in cold water, so save hot washes for greasy stains, towels and bedding after "
                 "someone's been sick."]},
    {"id": "school.electricity.charger_warm",
     "any": ["charger", "chargers", "charging brick", "power adapter", "power brick", "laptop charger",
             "phone charger", "wall adapter", "ac adapter"],
     "also": [["warm", "hot", "heat up", "heats up", "get warm", "gets warm", "get hot", "gets hot", "warmer",
               "hotter", "heat"]],
     "not": ["car charger", "ev", "electric car", "tesla", "buy", "which", "best", "recommend*", "wireless charger*",
             "battery health"],
     "weight": 0.1,
     "answers": ["A charger gets warm because it turns the high-voltage alternating current from the wall into the "
                 "low-voltage direct current your phone uses, and that conversion always wastes a little energy as "
                 "heat; fast chargers make more. Warm is normal, but if it's too hot to hold, smells burnt, buzzes "
                 "or is a cheap knock-off, unplug it and replace it."]},
    {"id": "school.heat.sand_vs_water",
     "any": ["sand"],
     "also": [["hot", "hotter", "heat up", "heats up", "warm", "warmer", "burn", "burns", "burning", "scorching",
               "cooler", "cold", "colder"],
              ["water", "sea", "ocean", "lake", "pool"]],
     "not": ["sandpaper", "sand dollar*", "sandbox", "castle*", "clean", "remove", "get rid", "car", "shoes", "flea*",
             "crabs", "pack", "packing", "aquarium", "fish tank", "cement", "concrete", "mix", "filter", "dog",
             "dogs"],
     "weight": 0.1,
     "answers": ["Water takes about four to five times more energy than sand to warm up by the same amount, and waves "
                 "and currents keep mixing the warmed surface water with cooler water below. Sand soaks up sunlight "
                 "in a thin top layer with nowhere to spread it, so by afternoon it can top 50 °C while the sea is "
                 "still refreshing. At night it flips: the sand cools fast while the water stays mild."]},
]
