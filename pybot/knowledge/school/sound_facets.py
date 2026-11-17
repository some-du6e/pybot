"""Sound asks the basics miss: what happens when sound hits a wall, what absorbs it, why empty
rooms echo, what sets pitch, how bats use echoes, hearing around corners, how sound travels, can
it go through water, and solids vs liquids vs gases. sound_light_basics.py has hearing, speed,
loudness, space and instruments; the glossary defines echo, pitch, frequency and echolocation."""

_SOUND = ["sound", "sounds", "sound wave", "sound waves", "noise", "noises", "echo", "echoes"]

ENTRIES = [
    {"id": "school.sound.reflection",
     "any": ["hits a wall", "hit a wall", "hits the wall", "hits walls", "hit walls", "hits a surface",
             "hits something", "hit something", "hit a hard surface", "hits a hard surface", "hit a surface",
             "hit hard surfaces", "hit an object", "hits an object", "when they hit", "when it hits", "bounces off", "bounce off", "bouncing off", "bounces back",
             "bounce back", "reflect*", "reflection", "strikes a wall", "meets a wall"],
     "also": [_SOUND],
     "not": ["light", "mirror*", "ball", "balls", "soundproof*", "neighbor*", "neighbour*", "light wave*"],
     "answers": ["When sound hits a wall, some of it bounces back, which is called reflection, and the rest is "
                 "absorbed or passes through. Hard, smooth surfaces like tile, concrete and glass reflect the most, "
                 "which is why empty halls and canyons echo, while soft things like curtains and carpet soak sound "
                 "up."]},
    {"id": "school.sound.absorb",
     "any": ["absorb sound", "absorbs sound", "absorbing sound", "absorb sounds", "absorb noise", "absorbs noise",
             "absorb the sound", "sound absorb*", "soak up sound", "soaks up sound", "muffle sound", "muffles sound",
             "dampen sound", "sound absorption", "absorb sound waves", "absorbs sound waves"],
     "not": ["soundproof*", "neighbor*", "neighbour*", "apartment", "studio", "car", "headphones", "buy",
             "recommend*"],
     "answers": ["Soft, porous and fluffy materials absorb sound best: carpet, curtains, foam, felt, cork, cushions "
                 "and even clothes. Their tiny air pockets and fibers trap the vibrations and turn them into a little "
                 "heat instead of bouncing them back, which is why recording studios line their walls with foam."]},
    {"id": "school.sound.empty_room_echo",
     "any": ["empty room", "empty rooms", "empty house", "empty hall", "empty halls", "empty gym", "empty apartment",
             "big room", "large room", "big rooms", "large rooms", "bare room", "canyon", "canyons", "cave", "caves",
             "tunnel", "tunnels", "mountains"],
     "also": [["echo", "echoes", "echoing", "echoey", "echoy", "echos", "echo back"]],
     "not": ["alexa", "amazon echo", "echo dot"],
     "answers": ["Hard, bare walls, floors and ceilings bounce sound back instead of soaking it up, so in an empty "
                 "room or a canyon the reflected sound reaches you a moment after the original, and you hear an "
                 "echo. Furniture, rugs, curtains and even people absorb and scatter sound, so once a room is "
                 "furnished the echo mostly disappears."]},
    {"id": "school.sound.pitch_cause",
     "any": ["high pitch", "high pitched", "low pitch", "low pitched", "higher pitch", "lower pitch",
             "high sound", "high sounds", "low sound", "low sounds", "deep sound", "deep sounds", "higher sound*",
             "lower sound*", "deeper sound*", "high notes", "low notes", "high note", "low note",
             "determines pitch", "determines the pitch", "affects pitch", "affects the pitch", "affect pitch",
             "changes the pitch", "change the pitch", "controls pitch", "pitch of a sound", "pitch of sound",
             "pitch higher", "pitch lower", "higher or lower", "high or low", "higher than others",
             "lower than others", "sounds higher", "sound higher", "sounds lower", "sound lower", "higher note",
             "lower note", "deeper note", "deeper notes"],
     "also": [["what makes", "why", "what determines", "what affects", "what causes", "what changes",
               "how come", "how do", "how does", "make", "makes", "cause", "causes"],
              ["sound", "sounds", "pitch", "note", "notes", "drum", "drums", "string", "strings", "bell", "bells",
               "instrument*", "vibrat*"]],
     "not": ["voice", "voices", "my voice", "singing", "sing", "singer", "dog", "dogs", "cat", "cats", "bird",
             "birds", "ear", "ears", "ringing", "tinnitus", "car", "engine", "fridge", "laptop", "fan", "noise from",
             "whine", "whining", "tire", "tires", "brakes", "phone", "computer", "speaker", "speakers"],
     "answers": ["Pitch depends on how fast something vibrates: fast vibrations make high sounds and slow ones make "
                 "low sounds. Small, short, thin or tight things vibrate faster, so a tiny bell or a short, tight "
                 "string sounds high, while a big drum, a long thick string or a tuba sounds low."]},
    {"id": "school.sound.bats_echoes",
     "any": ["bat", "bats", "dolphin", "dolphins", "whale", "whales"],
     "also": [["echo", "echoes", "echolocat*", "sound waves", "squeak*", "clicks", "in the dark", "see in the dark",
               "sonar"]],
     "not": ["baseball", "cricket", "softball", "swing", "vampire*", "mitzvah", "whale watching", "tour", "trip"],
     "answers": ["Bats use echolocation: they send out high-pitched squeaks, mostly too high for us to hear, and "
                 "listen for the echoes that bounce back off insects, trees and walls. How long each echo takes "
                 "tells them where things are, even in total darkness. Dolphins and some whales do the same with "
                 "clicks underwater."]},
    {"id": "school.sound.around_corners",
     "any": ["around a corner", "around corners", "round a corner", "round corners", "around the corner",
             "around walls", "around obstacles", "bend around", "bends around", "through a doorway",
             "through the open door", "through an open door", "doorway", "doorways",
             "diffraction", "diffract*"],
     "also": [["sound", "sounds", "hear", "heard", "voice", "voices", "noise", "talking", "sound waves"],
              ["why", "how", "how come", "what lets", "what allows", "can"]],
     "not": ["construction", "driving me", "annoying", "neighbor*", "neighbour*", "bar", "club", "party", "store",
             "shop", "restaurant", "what can i do", "how do i", "light"],
     "answers": ["Sound waves spread out and bend around corners and through doorways, which is called diffraction. "
                 "Sound waves are long, about the size of a doorway, so they curve around obstacles easily, while "
                 "light waves are tiny and travel in straight lines. That's why you can hear someone around a "
                 "corner but can't see them."]},
    {"id": "school.sound.how_it_travels",
     "any": ["sound travel", "sound travels", "sound move", "sound moves", "sound get from", "sound waves travel",
             "sound waves move", "sound reach our ears", "sound reach your ears", "sound get to our ears",
             "sound get to your ears", "sound carried", "sound carry", "sound carries", "sound spread",
             "sound spreads", "how sound travels", "sound waves spread", "sound go from"],
     "also": [["how", "what", "explain", "describe"]],
     "not": ["fast", "faster", "fastest", "speed", "quick", "quickly", "far", "space", "vacuum", "water",
             "underwater", "solid", "solids", "liquid", "liquids", "gas", "gases", "wall", "walls", "slower",
             "metal", "night", "neighbor*", "neighbour*", "apartment", "per second"],
     "answers": ["Sound travels as vibrations passed from particle to particle. A vibrating object, like a drum skin "
                 "or your vocal cords, pushes on the air next to it, those air particles bump the next ones, and "
                 "the wave spreads out in all directions until it reaches your ear. It needs a material to move "
                 "through, so it can't cross empty space."]},
    {"id": "school.sound.through_materials",
     "any": ["can sound travel through", "does sound travel through", "can sound go through", "can sound move through",
             "does sound go through", "can sound pass through", "can sound travel in", "does sound travel in",
             "can sound travel underwater", "does sound travel underwater", "can you hear underwater",
             "can we hear underwater", "can fish hear", "hear sounds underwater"],
     "not": ["space", "vacuum", "wall", "walls", "door", "doors", "floor", "floors", "ceiling", "faster", "slower",
             "fastest"],
     "answers": ["Yes. Sound can travel through solids, liquids and gases, anything with particles to pass the "
                 "vibrations along, and it moves about four times faster in water than in air. The only place it "
                 "can't go is a vacuum, like outer space, where there's nothing to carry it."]},
    {"id": "school.sound.speed_by_medium",
     "any": ["faster in", "slower in", "fastest in", "slowest in", "faster through", "slower through",
             "fastest through", "travel fastest", "travels fastest", "travel faster", "travels faster",
             "move faster", "moves faster", "travel slowest", "travels slowest"],
     "also": [["sound", "sounds", "sound wave", "sound waves"],
              ["solid", "solids", "liquid", "liquids", "gas", "gases", "air", "water", "metal", "steel", "wood"]],
     "not": ["light", "space", "vacuum"],
     "answers": ["Sound travels fastest through solids, slower through liquids and slowest through gases: about "
                 "5,960 meters per second in steel, 1,480 in water and 343 in air. The particles in a solid are "
                 "packed tightly together, so each one passes the vibration to the next more quickly."]},
]
