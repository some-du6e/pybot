"""How everyday sound works: speakers and headphones, sound through walls, and how our voice
makes sounds. The glossary defines vocal cords, sonic booms, ultrasound and the Doppler effect;
sound_light_basics.py has hearing, echoes, pitch and a recorded voice."""

ENTRIES = [
    {"id": "school.sound.speakers",
     "any": ["speakers work", "speaker work", "speakers make sound", "speaker make sound", "loudspeakers work",
             "loudspeaker work", "how do speakers", "how does a speaker", "headphones make sound",
             "speakers produce sound", "speaker produce sound"],
     "not": ["bluetooth", "pair", "connect", "buy", "best", "recommend*", "brand", "sonos", "alexa", "echo",
             "public speaker", "guest speaker", "keynote", "speaker at", "speakers at", "fix", "broken",
             "not working", "crackling", "buzzing", "noise cancel*", "native speaker*"],
     "answers": ["A speaker turns electrical signals into sound. The signal runs through a coil of wire fixed to a cone, "
                 "and a magnet behind it pushes and pulls the coil back and forth thousands of times a second. The cone "
                 "shakes the air with it, sending out sound waves to your ears; headphones work the same way in "
                 "miniature."]},
    {"id": "school.sound.through_walls",
     "any": ["sound travel through walls", "sound through walls", "sound go through walls", "sound travel through solids",
             "noise through walls", "sound pass through walls", "sound travel through doors", "sound travel through a wall",
             "sound go through a wall", "sound passes through walls"],
     "not": ["soundproof*", "neighbor*", "neighbour*", "block", "reduce", "stop", "apartment", "noisy"],
     "answers": ["Yes, sound can travel through walls, because it moves as vibrations, and solids pass vibrations along "
                 "well. Sound shakes one side of the wall, the wall carries the vibration through, and the other side "
                 "shakes the air again. Thin or hollow walls let more through, while thick, heavy or insulated ones "
                 "absorb more, and low bass notes are the hardest to block."]},
    {"id": "school.sound.voice_how",
     "any": ["make sounds with our voice", "make sound with our voice", "make sounds with our voices", "voice work",
             "voices work", "how do we talk", "how do we speak", "how do we make sounds", "how do humans make sounds",
             "how do people make sounds", "make our voice", "how do we sing", "voice box", "larynx", "how do we make noise",
             "produce our voice", "how is our voice made", "how is the voice made"],
     "not": ["hoarse", "lost my voice", "losing my voice", "sore", "singing lessons", "improve my voice", "deeper voice",
             "puberty", "assistant", "alexa", "siri", "google", "voice mail", "voicemail", "voice actor", "dog", "cat",
             "baby", "toddler", "language", "spanish", "french", "public"],
     "answers": ["We make sounds with our voice box, or larynx, in the throat. Air pushed up from the lungs makes the two "
                 "vocal cords inside it vibrate, and tightening or loosening them changes the pitch, like tuning a "
                 "guitar string. The throat, tongue, lips and teeth then shape that buzz into words."]},
]
