"""Instrument gear asks the glossary and hobby_talk rows leave open: whether a MIDI keyboard makes
sound by itself, quiet drum practice at home, how many keys a keyboard needs, weighted keys,
instruments for small hands, analog vs digital synths and a first synth. Definitions ("What is
MIDI?") stay with glossary/music_terms.py; learning routines with hobbies/instruments.py."""

_DRUMS = ["drum", "drums", "drummer", "drumming", "percussion", "drumstick*", "snare", "drum kit*", "drum set*",
          "drumkit*"]
_SYNTH = ["synth", "synths", "synthesizer*", "synthesiser*"]

ENTRIES = [
    {"id": "music.gear.midi_sound",
     "any": ["midi keyboard*", "midi controller*", "midi"],
     "also": [["sound", "sounds", "on its own", "by itself", "speaker*", "make noise", "makes noise", "plug* in",
               "plug* it", "need a computer", "computer", "laptop", "ipad", "tablet", "what does it do",
               "what do they do", "work", "works", "working", "headphone*", "silent", "noise", "broken"]],
     # Hooking one up is midi_connect; which software to use is the music software rows'.
     "not": ["file", "files", "convert*", "cable* for", "port", "connect*", "hook* up", "hook* it up", "software",
             "daw", "daws", "program", "programs", "make beats", "making beats", "produce", "producing"],
     "ask": "",
     "answers": ["No, a MIDI keyboard is a controller, silent by itself. Each key press sends a message, which note "
                 "and how hard, over USB to a laptop, tablet or sound module, and the app there turns it into a "
                 "piano, strings or any synth sound you choose, through speakers or headphones."]},
    {"id": "music.gear.midi_connect",
     "any": ["midi keyboard*", "midi controller*", "midi"],
     "also": [["connect*", "hook* up", "hook* it up", "set it up", "set up", "setting up", "plug it in", "plug in",
               "plug* it into", "usb", "cable", "cables", "pair*", "bluetooth", "recogni*", "detect*"]],
     "not": ["file", "files", "convert*", "make beats", "making beats", "which software", "what software",
             "best software"],
     "ask": "",
     "answers": ["Plug it into the laptop with a USB cable, which usually powers it too, then open a music app such as "
                 "GarageBand on a Mac or the free Cakewalk or BandLab on Windows; it should detect the keyboard "
                 "by itself. Create a software instrument track, pick a piano or synth sound, and the keys play it "
                 "through your speakers or headphones."]},
    {"id": "music.gear.quiet_drums",
     "any": ["practice pad*", "quiet", "quieter", "quietly", "silent", "apartment", "flat", "neighbor*",
             "neighbour*", "noise", "noisy", "too loud", "headphones"],
     "also": [_DRUMS,
              ["practice", "practise", "practicing", "practising", "play", "playing", "learn*", "lessons", "start*",
               "at home"]],
     "not": ["neighbor plays", "neighbour plays", "neighbors play", "neighbours play", "next door plays",
             "upstairs plays", "ear*", "tinnitus", "rain"],
     "ask": "",
     "answers": ["Get a drum practice pad: a rubber-topped disc, about $20 to $40, that sits on a table or snare stand "
                 "and is quiet enough for an apartment while a beginner builds stick control with a metronome. "
                 "Later, an electronic kit with mesh heads and headphones allows full beats without bothering "
                 "anyone."]},
    {"id": "music.gear.keyboard_keys",
     "any": ["how many keys", "number of keys", "61 key*", "88 key*", "76 key*", "49 key*", "66 key*", "full size*",
             "full sized", "what size keyboard", "what size piano", "size keyboard", "keys should"],
     "also": [["keyboard*", "piano*", "keys"]],
     "not": ["computer", "typing", "laptop", "mechanical", "ipad", "car key*", "house key*"],
     "ask": "",
     "answers": ["A full 88-key keyboard is best for lessons, since that's the range of an acoustic piano, and 61 "
                 "keys is the smallest that works for most beginner books. The feel counts just as much: "
                 "hammer-action or weighted keys train the fingers properly, so a later move to a real piano is "
                 "painless."]},
    {"id": "music.gear.weighted_keys",
     "any": ["weighted", "semi weighted", "hammer action", "touch sensitive", "velocity sensitive"],
     "also": [["keyboard*", "piano*", "keys"]],
     "not": ["computer", "typing", "laptop", "mechanical", "blanket*", "vest*"],
     "ask": "",
     "answers": ["Weighted keys aren't essential for the first few months, but they matter if lessons are the plan: "
                 "they feel like a real piano's, build finger strength and give control over loud and soft playing. "
                 "Touch-sensitive, unweighted keys are fine for chords and pop songs; for classical piano, get 88 "
                 "weighted or hammer-action keys."]},
    {"id": "music.gear.small_hands",
     "any": ["small", "little", "tiny", "short", "petite", "smaller"],
     "also": [["hand", "hands", "finger", "fingers"],
              ["instrument*", "guitar*", "piano*", "violin*", "play", "playing", "learn*", "ukulele*", "bass",
               "cello*", "keyboard*", "flute*", "saxophone*", "trumpet*"]],
     "not": ["arthritis", "injur*", "pain", "hurt*", "sore", "callus*", "knit*", "crochet*", "sew*", "glove*", "ring",
             "rings", "nail*", "bowling", "basketball", "football", "ball", "golf", "tennis", "short notice"],
     "ask": "",
     "answers": ["Plenty of instruments suit small hands: the ukulele, trumpet, flute and clarinet need little "
                 "stretch, and the violin comes in fractional sizes. For guitar, look at 3/4-size or short-scale "
                 "models with slim necks, and on piano, technique and wrist movement matter far more than span."]},
    {"id": "music.gear.synth_analog_digital",
     "any": ["analog", "analogue"],
     "also": [_SYNTH + ["oscillator*"], ["digital", "difference", "different", "vs", "versus", "better", "or"]],
     "ask": "",
     "answers": ["An analog synth makes its sound with real circuits, oscillators and filters run on voltage, which "
                 "gives a warm, slightly unpredictable tone, like a Moog or Korg Minilogue. A digital synth builds the "
                 "sound in code on a chip, so it's cheaper, holds more sounds and never drifts out of tune, like the "
                 "Yamaha DX7 or a software synth. Both sound great."]},
    {"id": "music.gear.first_synth",
     "any": _SYNTH,
     "also": [["beginner*", "first", "starter", "start*", "good", "recommend*", "best", "buy", "buying", "cheap*",
               "affordable", "budget"]],
     "not": ["pop", "band", "bands", "song", "songs", "album*", "artist*", "wave", "synthwave", "punk", "analog",
             "analogue", "voice", "musician", "musicians", "invent*", "history", "pioneer*", "popular*"],
     "not_qtypes": ["definition"],
     "ask": "",
     "answers": ["Good first synths are the Arturia MicroFreak or Korg Minilogue XD, or a Korg Volca for under $200. "
                 "Software synths cost even less: Vital is free and Serum is a producer favorite, played from a small "
                 "MIDI keyboard like the Arturia MiniLab or Akai MPK Mini."]},
]
