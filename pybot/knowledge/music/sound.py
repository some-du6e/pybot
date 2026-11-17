"""The physics and maths of music that school.sound.* leaves open: why instruments sound different,
why bigger instruments sound lower, how wind instruments work, and how music and maths connect.
How instruments make sound in general and what pitch is are school.sound.* and the glossary."""

ENTRIES = [
    {"id": "music.sound.timbre",
     "any": ["sound different", "sounds different", "sound so different", "sound unique", "sound the same",
             "different sounds", "unique sound", "own sound"],
     "also": [["instrument*", "guitar*", "piano*", "violin*", "flute*", "trumpet*", "voices", "same note",
               "each instrument"]],
     "not": ["my guitar", "my piano", "my violin", "broken", "out of tune", "tuning", "strings old", "recording"],
     "ask": "",
     "answers": ["Instruments sound different because each makes its own mix of vibrations: besides the main note, "
                 "every instrument adds a set of quieter, higher notes called overtones, and its own way of starting "
                 "and fading. That mix, called timbre or tone color, is why a flute and a violin playing the same note "
                 "never sound alike."]},
    {"id": "music.sound.size_pitch",
     "any": ["bigger instrument*", "larger instrument*", "big instrument*", "smaller instrument*", "small instrument*",
             "longer string*", "shorter string*", "thicker string*", "thinner string*", "bigger drum*", "larger drum*",
             "smaller drum*", "longer pipe*", "shorter pipe*", "longer tube*", "shorter tube*", "bigger bell*",
             "size of an instrument", "size of the instrument", "tighter string*", "looser string*"],
     "also": [["lower", "higher", "deeper", "pitch", "sound", "notes", "low", "high"]],
     "ask": "",
     "answers": ["Bigger instruments sound lower because larger, longer or heavier parts vibrate more slowly, and "
                 "slower vibrations mean a lower pitch. That's why a cello sounds deeper than a violin and a tuba "
                 "deeper than a trumpet, while tightening a string makes it vibrate faster and sound higher."]},
    {"id": "music.sound.wind",
     "any": ["flute", "flutes", "trumpet", "trumpets", "clarinet", "clarinets", "saxophone", "saxophones", "recorder",
             "wind instrument*", "brass instrument*", "woodwind*", "tuba", "trombone", "oboe", "horn", "bagpipe*"],
     "also": [["make sound", "make a sound", "makes sound", "makes a sound", "make music", "makes music",
               "produce sound", "produces sound", "create sound", "its sound", "their sound", "make noise",
               "makes noise", "how does a", "how do wind", "how do brass", "how does the"]],
     "not": ["teacher", "job", "lesson*", "learn*", "beginner*", "practic*", "buy*", "cost", "invent*", "history",
             "quiet*", "clean*", "neighbors", "recorder app", "voice recorder", "tape recorder"],
     "ask": "",
     "answers": ["Wind instruments make sound by making a column of air vibrate inside a tube: on a flute you blow "
                 "across a hole, on a clarinet or saxophone a reed vibrates, and on brass like the trumpet your "
                 "buzzing lips do it. Keys and valves change the length of the tube, and a shorter tube gives a "
                 "higher note."]},
    {"id": "music.sound.math",
     "any": ["music and math", "math and music", "music and maths", "maths and music", "math in music",
             "maths in music", "mathematics and music", "music and mathematics", "math behind music",
             "maths behind music", "music related to math", "music connected to math", "music is math"],
     "weight": 0.2,  # over the teach-kids-math tips (0.67), which the word math reaches
     "ask": "",
     "answers": ["Music is full of math: rhythm divides time into fractions (whole, half, quarter and eighth notes), "
                 "an octave doubles a note's frequency, and pleasing intervals like the fifth come from simple ratios "
                 "such as 3:2, which Pythagoras found with vibrating strings. Composers like Bach built whole pieces "
                 "on patterns and symmetry."]},
]
