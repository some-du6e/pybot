"""Sound asks the basics miss: what happens when sound hits a wall, what absorbs it, why empty
rooms echo, what sets pitch, hearing around corners, how sound travels, can
it go through water, and solids vs liquids vs gases. sound_light_basics.py has hearing, speed,
loudness, space and instruments; the glossary defines echo, pitch, frequency and echolocation."""

_SOUND = ["sound", "sounds", "sound wave", "sound waves", "noise", "noises", "echo", "echoes"]

import re

_PITCH_BASE = ("Pitch depends on how fast something vibrates: fast vibrations make high sounds and slow ones make "
               "low sounds.")
# (words in the ask, the sentence that leads the answer)
_PITCH_LEADS = [
    (("tight", "tighter", "tighten", "tightening", "tension", "loose", "looser", "loosen", "tune", "tuning"),
     "Tightening a string makes it snap back faster, so it vibrates more times each second, and more vibrations "
     "per second (a higher frequency) is what we hear as a higher note. Loosening it lowers the pitch, which is "
     "how a guitar is tuned."),
    (("short", "shorter", "long", "longer", "length", "fret", "frets"),
     "A shorter string or air column vibrates faster, so it sounds higher, and a longer one vibrates more slowly "
     "and sounds lower. That's why pressing a guitar string against a fret raises the note."),
    (("thick", "thicker", "thin", "thinner", "heavy", "heavier"),
     "A thin, light string vibrates faster and sounds higher, while a thick, heavy one vibrates more slowly and "
     "sounds lower, which is why a guitar's bass strings are the fat ones."),
    (("bottle", "bottles", "glass", "glasses", "water"),
     "In a bottle or glass, the more water there is, the shorter the air space above it: blowing across it makes "
     "a higher note, while tapping it makes a lower one, because the water itself slows the glass's vibrations."),
    (("big", "bigger", "small", "smaller", "large", "larger", "size", "tiny", "huge", "drum", "drums"),
     "Big things vibrate more slowly than small ones, so a big drum or a large bell makes a low, deep sound, "
     "while a small drum or a tiny bell sounds high."),
]


def _pitch(turn, ctx):
    words = set(turn.text.split())
    for cues, lead in _PITCH_LEADS:
        if not words.isdisjoint(cues):
            return lead
    return (_PITCH_BASE + " Small, short, thin or tight things vibrate faster, so a tiny bell or a short, tight "
            "string sounds high, while a big drum, a long thick string or a tuba sounds low.")


_NUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
        "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16,
        "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20, "thirty": 30}
_SECONDS_RX = re.compile(r"\b(\d{1,2}|" + "|".join(_NUM) + r")(?: whole| full)? (?:seconds?|secs?|mississippi)\b"
                         r"|count(?:ed|ing)? (?:to |up to )?(\d{1,2}|" + "|".join(_NUM) + r")\b")


def _thunder_distance(turn, ctx):
    """Divide the counted seconds by 3 for kilometers and by 5 for miles."""
    m = _SECONDS_RX.search(turn.text)
    rule = ("The flash reaches you almost instantly, but thunder is slow: it needs roughly 3 seconds to cross each "
            "kilometer and 5 for each mile, so divide your count by 3 for kilometers or by 5 for miles.")
    if not m:
        return rule
    raw = m.group(1) or m.group(2)
    n = int(raw) if raw.isdigit() else _NUM[raw]
    if not 0 < n <= 60:
        return rule
    km, mi = n / 3.0, n / 5.0
    k, m_ = _round(km), _round(mi)
    out = "That storm was about %s kilometer%s (%s mile%s) away. %s" % (k, "" if k == "1" else "s", m_,
                                                                       "" if m_ == "1" else "s", rule)
    if n < 30:
        out += " Under 30 seconds means it's close enough to strike, so head indoors."
    return out


def _round(x):
    return ("%.1f" % x).rstrip("0").rstrip(".") if x < 10 else "%d" % round(x)


ENTRIES = [
    {"id": "school.sound.thunder_distance",
     "any": ["thunder"],
     "also": [["lightning", "flash"], ["seconds", "second", "counted", "count", "counting", "mississippi"],
              ["how far", "how close", "far away", "distance", "how many miles", "how many kilometers",
               "how many km", "how near", "away"]],
     "weight": 0.05,
     "answers": [_thunder_distance]},
    {"id": "school.sound.reflection",
     "any": ["hits a wall", "hit a wall", "hits the wall", "hits walls", "hit walls", "hits a surface",
             "hits something", "hit something", "hit a hard surface", "hits a hard surface", "hit a surface",
             "hit hard surfaces", "hit an object", "hits an object", "when they hit", "when it hits", "bounces off", "bounce off", "bouncing off", "bounces back",
             "bounce back", "reflect*", "reflection", "strikes a wall", "meets a wall"],
     "also": [_SOUND],
     "not": ["light", "mirror*", "ball", "balls", "soundproof*", "neighbor*", "neighbour*", "light wave*"],
     "answers": ["When sound reaches a wall, part of it bounces back toward you (that's reflection) and the rest is "
                 "soaked up by the wall or passes through it. Hard, smooth surfaces like tile, concrete and glass reflect the most, "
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
             "tunnel", "tunnels", "mountains", "bare floors", "bare floor", "bare walls", "no furniture",
             "hardwood floors", "hard floors", "tile floors", "high ceilings", "new apartment", "new house",
             "so echoey", "super echoey", "really echoey", "very echoey", "echoes so much", "echoes a lot"],
     "also": [["echo", "echoes", "echoing", "echoey", "echoy", "echos", "echo back"]],
     "not": ["alexa", "amazon echo", "echo dot"],
     "answers": ["Hard, bare walls, floors and ceilings bounce sound back instead of soaking it up, so in an empty "
                 "room or a canyon the reflected sound reaches you a moment after the original, and you hear an "
                 "echo. Soft furnishings like a sofa, a big rug, heavy curtains and full bookshelves absorb and "
                 "scatter sound, so furnishing even part of a room makes it much less echoey."]},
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
     "answers": [_pitch]},
    {"id": "school.sound.around_corners",
     "any": ["around a corner", "around corners", "round a corner", "round corners", "around walls", "around obstacles", "bend around", "bends around", "through a doorway",
             "through the open door", "through an open door", "doorway", "doorways",
             "diffraction", "diffract*"],
     # "Talking" alone is not hearing ("everyone keeps talking about fusion like it's right around the
     # corner"), and "just/right around the corner" means "soon".
     "also": [["sound", "sounds", "hear", "heard", "hearing", "voice", "voices", "noise", "sound waves"],
              ["why", "how", "how come", "what lets", "what allows", "can"]],
     "not": ["construction", "driving me", "annoying", "neighbor*", "neighbour*", "bar", "club", "party", "store",
             "shop", "restaurant", "what can i do", "how do i", "light", "right around the corner",
             "just around the corner", "is around the corner", "are around the corner"],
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
