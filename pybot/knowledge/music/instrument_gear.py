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
     "answers": ["Most MIDI keyboards make no sound on their own. They send note data, which keys you press and how "
                 "hard, over USB to a computer, tablet or synth, and that device makes the sound. Plugged into a laptop "
                 "or iPad with GarageBand or another music app, one can sound like a piano, strings or any synth."]},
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
     "answers": ["A practice pad is the classic answer: a small rubber pad for a table or stand that costs about $20 "
                 "to $40 and lets a drummer work on stick technique almost silently. When it's time for a full kit, an "
                 "electronic drum set with mesh heads, played through headphones, keeps the neighbors happy."]},
    {"id": "music.gear.keyboard_keys",
     "any": ["how many keys", "number of keys", "61 key*", "88 key*", "76 key*", "49 key*", "66 key*", "full size*",
             "full sized", "what size keyboard", "what size piano", "size keyboard", "keys should"],
     "also": [["keyboard*", "piano*", "keys"]],
     "not": ["computer", "typing", "laptop", "mechanical", "ipad", "car key*", "house key*"],
     "ask": "",
     "answers": ["Aim for 88 keys if you can, the full range of a real piano, or at least 61, which covers most "
                 "beginner pieces. Weighted or semi-weighted keys matter as much as the count: they build finger "
                 "strength and make switching to an acoustic piano easy."]},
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
     "answers": ["Small hands are rarely a problem. The flute, clarinet, ukulele, violin and trumpet all suit them, and "
                 "string instruments come in smaller sizes. For guitar, try a 3/4-size or short-scale model with a "
                 "narrow neck; on piano, good technique matters far more than stretch."]},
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
             "analogue", "voice"],
     "not_qtypes": ["definition"],
     "ask": "",
     "answers": ["Good first synths are the Arturia MicroFreak or Korg Minilogue XD, or a Korg Volca for under $200. "
                 "Software synths cost even less: Vital is free and Serum is a producer favorite, played from a small "
                 "MIDI keyboard like the Arturia MiniLab or Akai MPK Mini."]},
]
