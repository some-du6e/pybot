"""Making music as a hobby, beyond instruments and software: making songs with someone who lives far away,
and making home recordings sound less echoey and thin. Instrument starts are instruments.py's; beginner
software is the music modules'. Also writing a chord progression."""

_MUSIC = ["music", "song", "songs", "jam", "jamming", "band", "bandmate*", "record", "recording", "recordings",
          "collaborat*", "make music", "making music", "write songs", "writing songs", "songwriting", "duet*",
          "cover*", "track", "tracks", "beats", "guitar", "sing", "sings", "singer", "singing", "vocals", "piano",
          "drums", "rap", "produce", "producing"]


def _recording(turn, ctx):
    words = turn.wordset
    if words & {"guitar", "guitars", "ukulele", "violin", "cello", "mandolin", "banjo"}:
        mic = ("Point the mic at the 12th fret from 6 to 12 inches away rather than at the soundhole, which "
               "sounds boomy.")
    elif words & {"podcast", "podcasts", "voice", "voiceover", "voiceovers", "talking", "speaking", "narration"}:
        mic = "Speak about a hand's width from the mic, slightly off to one side, with a pop filter in front."
    else:
        mic = ("Get the mic close, about 6 to 12 inches from the instrument or a hand's width from your mouth with a "
               "pop filter, so it hears more of you and less of the room.")
    return ("Bare walls cause the echo, so record in the smallest, most furnished room you have (a closet full of "
            "clothes works wonders) and drape thick blankets or duvets behind and around you. " + mic + " Taming "
            "the room does more than any plugin or new gear.")


ENTRIES = [
    {"id": "hobbies.music_making.remote_collab",
     "any": ["online", "remotely", "remote", "long distance", "different cities", "different city",
             "different states", "different countries", "different towns", "far apart", "far away", "live far",
             "over the internet", "across the country", "another city", "another country", "another state",
             "not in the same", "same room"],
     "also": [_MUSIC,
              ["together", "collaborat*", "with my friend", "with a friend", "with friends", "bandmate*", "my friend",
               "my band", "our band", "each other", "duet*", "jam", "jamming", "with someone", "with others",
               "partner"]],
     "not": ["lessons", "lesson", "teacher*", "teach*", "course*", "learn", "learning", "class", "classes", "concert*", "stream a concert",
             "livestream*", "watch", "listen", "listening", "spotify", "playlist*", "buy", "sell", "selling",
             "promote", "distribute", "upload my music", "royalt*", "copyright", "game", "games", "gaming"],
     "answers": ["BandLab (free) and Soundtrap are online studios built for this: each of you records your own parts "
                 "at home and they stack up in one shared project, or you can trade stems over Google Drive or "
                 "Dropbox and mix in any recording app. For real-time jamming, JamKazam, Jamulus or SonoBus keep the "
                 "delay low enough to play together if you're both on wired internet with headphones."],
     "ask": "What kind of songs are you two making?"},
    {"id": "hobbies.music_making.recording_room",
     "any": ["echo", "echoes", "echoey", "echoy", "echoing", "echo*", "reverb", "roomy", "hollow", "thin", "tinny",
             "boomy", "muddy", "sounds bad", "sound bad", "sound better", "sounds better", "sound more professional",
             "sound professional", "sound good", "sounds amateur", "sound amateur", "acoustic treatment",
             "treat my room", "treat the room", "acoustic panels", "foam panels"],
     "also": [["record", "recording", "recordings", "recorded", "mic", "mics", "microphone*", "home studio",
               "bedroom studio", "podcast*", "vocals", "voiceover*", "demo", "demos", "audio"],
              ["guitar", "guitars", "vocals", "voice", "singing", "sing", "podcast*", "music", "song", "songs",
               "piano", "ukulele", "violin", "instrument*", "bedroom", "room", "home", "studio", "closet",
               "apartment", "voiceover*"]],
     "not": ["phone call*", "zoom call*", "video call*", "meeting*", "speakers", "headphones", "earbuds", "car",
             "tv", "soundbar", "concert*", "church", "hall", "gym", "hearing", "ears", "tinnitus", "cave", "canyon",
             "neighbor*", "neighbour*", "noise from", "soundproof*", "block noise", "keep noise", "home theater",
             "home theatre", "surround", "receiver", "subwoofer*", "stereo", "sound system", "bluetooth", "zoom",
             "teams", "discord", "webcam"],
     "answers": [_recording],
     "ask": "What are you recording with right now?"},
    {"id": "hobbies.music_making.chord_progression",
     "any": ["chord progression*", "progression of chords", "chords together", "chords that go together",
             "chords sound good together", "which chords go", "what chords go", "pick chords", "choose chords",
             "chords for my song", "chords for a song"],
     "also": [["write", "writing", "make", "create", "come up", "pick", "choose", "build", "how", "what", "which",
               "good", "common", "go together", "sound good", "song", "songs"]],
     "not": ["learn the chords", "chord chart for", "tab*", "tabs for"],
     "answers": ["Pick a key, then build from its chords numbered I to VI. In C major that's C (I), Dm (ii), Em (iii), F "
                 "(IV), G (V) and Am (vi). The most-used progression is I-V-vi-IV (C-G-Am-F), behind hundreds of pop "
                 "songs; I-IV-V suits rock and blues, and ii-V-I is the jazz staple. Play one over a simple strum or "
                 "loop and hum a melody until something sticks."],
     "ask": ""},
]
