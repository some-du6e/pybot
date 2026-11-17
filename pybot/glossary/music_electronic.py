"""Electronic instruments and studio gear: "I'm interested in electronic instruments. What's a theremin?",
"What is a drum machine?", "What's a loop pedal?". The synthesizer, keyboard, DAW and Auto-Tune are in
music_arts.py and culture_media.py, MIDI, amps and audio interfaces in music_terms.py (task #185: these
got the instrument families or the drum kit text)."""

_SOUND = ["music", "musical", "musician", "musicians", "song", "songs", "band", "bands", "guitar", "guitars",
          "bass", "instrument", "instruments", "electronic", "beats", "beat", "producer", "producing", "production",
          "record", "recording", "studio", "audio", "sound", "sounds", "speaker", "speakers", "stereo", "concert",
          "dj", "djs", "synth", "synthesizer", "keyboard", "vocals", "microphone", "mic", "hip hop", "edm"]

TERMS = [
    {"term": "electronic instrument", "aka": ["electronic musical instrument", "electronic music instrument"],
     "def": "An electronic instrument makes its sound with circuits or software rather than vibrating strings, reeds "
            "or drumheads: the synthesizer, theremin, drum machine, sampler and electric piano are classic examples, "
            "and most play through an amp, speakers or headphones."},
    {"term": "theremin", "aka": ["thereminvox"],
     "def": "A theremin is an electronic instrument you play without touching it: one hand moves near an antenna to "
            "change the pitch and the other near a loop to change the volume, making an eerie, wavering sound. Leon "
            "Theremin invented it in 1920, and it gave 1950s sci-fi films like The Day the Earth Stood Still their "
            "spooky soundtracks."},
    {"term": "drum machine", "aka": ["beat machine", "rhythm machine"],
     "use": "A drum machine is used to program and play drum beats without a drummer: producers build hip-hop, pop and dance tracks on it, and songwriters use it as a practice partner.",
     "def": "A drum machine is an electronic instrument that plays programmed drum beats from synthesized or recorded "
            "sounds, so you can build a rhythm without a drummer. The Roland TR-808 and TR-909 shaped hip-hop and "
            "dance music."},
    {"term": "sampler", "aka": ["music sampler"],
     "sense": _SOUND + ["samples", "sample", "pads", "mpc"],
     "use": "A sampler is used to chop up and replay recorded sounds, like a drum hit, a vocal line or a loop from an old record, as the building blocks of a new track.",
     "def": "A sampler is an instrument or app that records short sounds, called samples, and lets you play them back "
            "from keys or pads, like a drum hit, a vocal snippet or a loop from an old record. The Akai MPC made "
            "sampling the heart of hip-hop production."},
    {"term": "loop pedal", "aka": ["looper", "looper pedal", "loop station", "looping pedal"],
     "use": "A loop pedal is used to record a phrase and repeat it while you play or sing over it, so one person can sound like a whole band, or practice solos over their own chords.",
     "def": "A loop pedal, or looper, records a short phrase you play and repeats it, so you can layer part after "
            "part on top of it live. Ed Sheeran builds whole songs on stage this way."},
    {"term": "vocoder",
     "def": "A vocoder is an effect that blends your voice with a synthesizer, so what you sing or say comes out as a "
            "robotic, musical voice. Kraftwerk, Herbie Hancock and Daft Punk made it famous."},
    {"term": "talk box", "aka": ["talkbox"],
     "def": "A talk box sends a guitar or synth sound up a plastic tube into the player's mouth, so they can shape it "
            "into words, as on Peter Frampton's Show Me the Way and Bon Jovi's Livin' on a Prayer."},
    {"term": "effects pedal", "aka": ["guitar pedal", "effect pedal", "stompbox", "stomp box", "distortion pedal",
                                      "pedalboard", "guitar effects pedal"],
     "def": "An effects pedal is a small box on the floor that a guitarist switches on with a foot to change the "
            "sound: distortion for a gritty rock tone, delay for echoes, reverb for space or wah for a vocal sweep. "
            "Players chain several together on a pedalboard."},
    {"term": "keytar",
     "def": "A keytar is a light keyboard worn on a strap like a guitar, so the player can move around the stage. It "
            "was a favorite of 80s synth-pop bands."},
    {"term": "electronic drum kit", "aka": ["electronic drums", "electronic drum set", "electric drums", "e drums",
                                            "digital drums", "electronic drum kits"],
     "def": "An electronic drum kit has rubber or mesh pads that trigger recorded drum sounds from a small module, so "
            "you can practice quietly through headphones and change kits at the touch of a button. Roland and Alesis "
            "make popular beginner kits."},
    {"term": "digital piano", "aka": ["electric piano", "digital pianos", "electronic piano"],
     "def": "A digital piano is an electronic piano, usually with 88 weighted keys that feel like an acoustic's, that "
            "plays recorded piano sounds through speakers or headphones. It never needs tuning and is lighter, "
            "quieter and cheaper than an acoustic; Yamaha, Roland and Casio make popular models."},
    {"term": "electric violin", "aka": ["electronic violin"],
     "def": "An electric violin uses a pickup instead of a hollow wooden body, so it plays through an amp or "
            "headphones, which makes it good for silent practice and for rock or pop on stage."},
    {"term": "dj controller", "aka": ["dj deck", "dj decks", "dj mixer controller"],
     "def": "A DJ controller is a deck with two jog wheels, a mixer and pads that plugs into a laptop running software "
            "like rekordbox or Serato, so you can mix, loop and scratch digital music. It's the usual first setup "
            "for beginner DJs."},
    {"term": "mixing desk", "aka": ["mixing board", "mixing console", "sound board", "soundboard", "audio mixer",
                                    "sound mixer"],
     "def": "A mixing desk combines many audio signals, like microphones and instruments, and lets you set each one's "
            "volume, tone and effects before the blend goes to the speakers or a recording. Sound engineers run one "
            "at every concert."},
    {"term": "modular synth", "aka": ["modular synthesizer", "modular synthesiser", "eurorack", "modular synthesizers"],
     "def": "A modular synth is a synthesizer split into separate modules, like oscillators, filters, envelopes and "
            "sequencers, that you wire together with patch cables to build your own sounds. Moog and Buchla "
            "pioneered them in the 1960s, and today most people collect Eurorack modules one at a time."},
]
